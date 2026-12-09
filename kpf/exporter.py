from __future__ import annotations

import re
import zipfile
from pathlib import Path
from typing import Any

import markdown
from jinja2 import Environment, FileSystemLoader, select_autoescape

from kpf.gates import find_artifact_manifest_path, find_launch_dir, resolve_artifact_file
from kpf.schemas import ArtifactManifest, PackageManifest, ProductBrief
from kpf.utils.json_io import read_json
from kpf.utils.slug import slugify

TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"


def _jinja_env() -> Environment:
    return Environment(
        loader=FileSystemLoader(str(TEMPLATES_DIR)),
        autoescape=select_autoescape(enabled_extensions=("html", "j2")),
    )


def _read_product_meta(run_dir: Path) -> tuple[str, str]:
    title = run_dir.name
    subtitle = ""
    if (run_dir / "package_manifest.json").exists():
        pkg = PackageManifest.model_validate(read_json(run_dir / "package_manifest.json"))
        title = pkg.product_name
    if (run_dir / "product_brief.json").exists():
        brief = ProductBrief.model_validate(read_json(run_dir / "product_brief.json"))
        if title == run_dir.name:
            title = brief.opportunity_name
        subtitle = brief.core_promise
    return title, subtitle


def _strip_duplicate_leading_heading(raw_md: str, title: str) -> str:
    """Remove a leading H1 if it duplicates the cover header title."""
    lines = raw_md.splitlines()
    idx = 0
    while idx < len(lines) and not lines[idx].strip():
        idx += 1
    if idx < len(lines) and lines[idx].startswith("# "):
        h1_text = lines[idx][2:].strip().lower()
        if h1_text == title.strip().lower() or title.strip().lower().startswith(h1_text):
            idx += 1
            while idx < len(lines) and not lines[idx].strip():
                idx += 1
            return "\n".join(lines[idx:])
    return raw_md


def _resolve_tier_filter(run_dir: Path, tier: str | None) -> set[Path] | None:
    """Resolve allowed artifact paths for a named tier in package_manifest.json."""
    if tier is None:
        return None
    pkg_path = run_dir / "package_manifest.json"
    if not pkg_path.exists():
        raise FileNotFoundError(f"Tier '{tier}' requested, but {pkg_path} does not exist")
    pkg = PackageManifest.model_validate(read_json(pkg_path))
    target = tier.strip().lower()
    matched = None
    for candidate in pkg.tiers:
        if (candidate.tier and candidate.tier.lower() == target) or (
            candidate.name.lower() == target
        ):
            matched = candidate
            break
    if matched is None:
        available = [t.tier or t.name for t in pkg.tiers]
        raise ValueError(f"Unknown tier '{tier}'. Available tiers: {', '.join(available)}")

    allowed: set[Path] = set()
    for entry in matched.included_files:
        resolved = resolve_artifact_file(run_dir, entry)
        if resolved is not None:
            allowed.add(resolved.resolve())
    return allowed


def _collect_support_files(run_dir: Path, tier_filter: set[Path] | None = None) -> list[Path]:
    artifacts_dir = run_dir / "artifacts"
    if not artifacts_dir.is_dir():
        return []
    files = sorted(
        f for f in artifacts_dir.rglob("*") if f.is_file() and f.name != "artifact_manifest.json"
    )
    if tier_filter is not None:
        files = [f for f in files if f.resolve() in tier_filter]
    return files


def _load_manifest_items(
    run_dir: Path,
    tier_filter: set[Path] | None = None,
) -> list[dict[str, Any]]:
    manifest_path = find_artifact_manifest_path(run_dir)
    if manifest_path is None:
        return []
    manifest = ArtifactManifest.model_validate(read_json(manifest_path))
    items: list[dict[str, Any]] = []
    for item in manifest.items:
        resolved = resolve_artifact_file(run_dir, item.file_name)
        if tier_filter is not None and (resolved is None or resolved.resolve() not in tier_filter):
            continue
        items.append(item.model_dump())
    return items


def render_process_state(
    *,
    run_id: str,
    mode: str,
    niche: str,
    target_audience: str,
    max_weeks: int,
    price_floor: int,
    price_ceiling: int,
) -> str:
    env = _jinja_env()
    template = env.get_template("process_state.md.j2")
    return template.render(
        run_id=run_id,
        mode=mode,
        niche=niche,
        target_audience=target_audience,
        max_weeks=max_weeks,
        price_floor=price_floor,
        price_ceiling=price_ceiling,
    )


def _render_markdown_to_html(
    *,
    title: str,
    subtitle: str,
    raw_md: str,
    artifacts: list[dict[str, Any]] | None = None,
) -> str:
    cleaned_md = _strip_duplicate_leading_heading(raw_md, title)
    body_html = markdown.markdown(
        cleaned_md,
        extensions=["tables", "fenced_code", "toc", "sane_lists"],
    )
    env = _jinja_env()
    template = env.get_template("product_print.html.j2")
    return template.render(
        title=title,
        subtitle=subtitle,
        body_html=body_html,
        artifacts=artifacts or [],
    )


def export_html(
    run_dir: Path,
    output_path: Path | None = None,
    *,
    tier: str | None = None,
) -> Path:
    """Compile draft_product.md into a styled, print-to-PDF ready HTML document."""
    draft_path = run_dir / "draft_product.md"
    if not draft_path.is_file():
        raise FileNotFoundError(f"Cannot export HTML: missing {draft_path}")

    tier_filter = _resolve_tier_filter(run_dir, tier)
    title, subtitle = _read_product_meta(run_dir)
    raw_md = draft_path.read_text(encoding="utf-8")
    artifacts = _load_manifest_items(run_dir, tier_filter=tier_filter)

    rendered = _render_markdown_to_html(
        title=title,
        subtitle=subtitle,
        raw_md=raw_md,
        artifacts=artifacts,
    )

    slug = slugify(title, max_length=40)
    suffix = f"-{slugify(tier, max_length=16)}" if tier else ""
    target = output_path or (run_dir / "exports" / f"{slug}{suffix}.html")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(rendered, encoding="utf-8")
    return target


def export_markdown(
    run_dir: Path,
    output_path: Path | None = None,
    *,
    tier: str | None = None,
) -> Path:
    """Compile draft_product.md plus an appendix index of included support artifacts."""
    draft_path = run_dir / "draft_product.md"
    if not draft_path.is_file():
        raise FileNotFoundError(f"Cannot export Markdown: missing {draft_path}")

    tier_filter = _resolve_tier_filter(run_dir, tier)
    title, _ = _read_product_meta(run_dir)
    parts = [draft_path.read_text(encoding="utf-8").rstrip(), ""]

    support_files = _collect_support_files(run_dir, tier_filter=tier_filter)
    if support_files:
        parts.append("---")
        parts.append("")
        parts.append("## Included Support Artifacts")
        parts.append("")
        for sf in support_files:
            rel = sf.relative_to(run_dir).as_posix()
            parts.append(f"- `{rel}`")
        parts.append("")

    slug = slugify(title, max_length=40)
    suffix = f"-{slugify(tier, max_length=16)}" if tier else ""
    target = output_path or (run_dir / "exports" / f"{slug}{suffix}.md")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(parts), encoding="utf-8")
    return target


def _friendly_title(filename: str) -> str:
    stem = Path(filename).stem
    return re.sub(r"[_-]+", " ", stem).title()


def export_zip(
    run_dir: Path,
    output_path: Path | None = None,
    *,
    tier: str | None = None,
    include_launch: bool = False,
    include_manifest: bool = False,
) -> Path:
    """Bundle buyer-ready product deliverables with START_HERE.html and printable HTML tools."""
    draft_path = run_dir / "draft_product.md"
    if not draft_path.is_file():
        raise FileNotFoundError(f"Cannot export ZIP: missing {draft_path}")

    tier_filter = _resolve_tier_filter(run_dir, tier)
    title, subtitle = _read_product_meta(run_dir)
    slug = slugify(title, max_length=40)
    suffix = f"-{slugify(tier, max_length=16)}" if tier else ""
    target = output_path or (run_dir / "exports" / f"{slug}{suffix}_bundle.zip")
    target.parent.mkdir(parents=True, exist_ok=True)

    playbook_html_rel = f"playbook/{slug}.html"
    playbook_md_rel = "playbook/draft_product.md"
    manifest_items = _load_manifest_items(run_dir, tier_filter=tier_filter)
    purpose_by_rel = {
        item["file_name"]: (item.get("name", ""), item.get("purpose", ""))
        for item in manifest_items
    }

    playbook_html_content = _render_markdown_to_html(
        title=title,
        subtitle=subtitle,
        raw_md=draft_path.read_text(encoding="utf-8"),
        artifacts=manifest_items,
    )

    support_files = _collect_support_files(run_dir, tier_filter=tier_filter)
    start_here_rows: list[dict[str, str]] = []
    printable_artifacts: list[tuple[str, str]] = []

    for sf in support_files:
        rel = sf.relative_to(run_dir).as_posix()
        meta_name, meta_purpose = purpose_by_rel.get(rel, (_friendly_title(sf.name), ""))
        printable_href = ""
        if sf.suffix.lower() == ".md":
            printable_rel = f"printable/{sf.stem}.html"
            rendered_art = _render_markdown_to_html(
                title=meta_name or _friendly_title(sf.name),
                subtitle=meta_purpose,
                raw_md=sf.read_text(encoding="utf-8"),
            )
            printable_artifacts.append((printable_rel, rendered_art))
            printable_href = printable_rel
        start_here_rows.append(
            {
                "name": meta_name or _friendly_title(sf.name),
                "printable_href": printable_href,
                "source_href": rel,
                "source_label": sf.name,
                "purpose": meta_purpose or "Support resource",
            }
        )

    env = _jinja_env()
    start_here_html = env.get_template("start_here.html.j2").render(
        title=title,
        subtitle=subtitle,
        playbook_html_href=playbook_html_rel,
        playbook_md_href=playbook_md_rel,
        artifacts=start_here_rows,
    )

    readme_lines = [
        f"# {title}",
        "",
        subtitle if subtitle else "Digital knowledge product package.",
        "",
        "## Quick Start",
        "1. Double-click `START_HERE.html` to open the visual index in any web browser.",
        f"2. Open `{playbook_html_rel}` (or Print -> Save as PDF for a formatted PDF copy).",
        "3. Use `printable/` for browser-printable templates or `artifacts/` for editable sources.",
        "",
        "## Included Files",
        "- `START_HERE.html`",
        f"- `{playbook_html_rel}`",
        f"- `{playbook_md_rel}`",
    ]
    for sf in support_files:
        readme_lines.append(f"- `{sf.relative_to(run_dir).as_posix()}`")

    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("START_HERE.html", start_here_html)
        zf.writestr("README.md", "\n".join(readme_lines) + "\n")
        zf.writestr(playbook_html_rel, playbook_html_content)
        zf.write(draft_path, playbook_md_rel)
        for sf in support_files:
            zf.write(sf, sf.relative_to(run_dir).as_posix())
        for printable_rel, rendered_art in printable_artifacts:
            zf.writestr(printable_rel, rendered_art)
        if include_manifest and (run_dir / "package_manifest.json").is_file():
            zf.write(run_dir / "package_manifest.json", "package_manifest.json")
        if include_launch:
            launch_dir = find_launch_dir(run_dir)
            if launch_dir is not None:
                for lf in sorted(launch_dir.rglob("*")):
                    if lf.is_file():
                        zf.write(lf, lf.relative_to(run_dir).as_posix())

    return target
