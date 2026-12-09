from __future__ import annotations

import zipfile
from pathlib import Path
from typing import Any

import markdown
from jinja2 import Environment, FileSystemLoader, select_autoescape

from kpf.gates import find_artifact_manifest_path, find_launch_dir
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
    if (run_dir / "product_brief.json").exists():
        brief = ProductBrief.model_validate(read_json(run_dir / "product_brief.json"))
        title = brief.opportunity_name
        subtitle = brief.core_promise
    elif (run_dir / "package_manifest.json").exists():
        pkg = PackageManifest.model_validate(read_json(run_dir / "package_manifest.json"))
        title = pkg.product_name
    return title, subtitle


def _collect_support_files(run_dir: Path) -> list[Path]:
    artifacts_dir = run_dir / "artifacts"
    if not artifacts_dir.is_dir():
        return []
    return sorted(
        f for f in artifacts_dir.rglob("*") if f.is_file() and f.name != "artifact_manifest.json"
    )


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


def export_html(run_dir: Path, output_path: Path | None = None) -> Path:
    """Compile draft_product.md into a styled, print-to-PDF ready HTML document."""
    draft_path = run_dir / "draft_product.md"
    if not draft_path.is_file():
        raise FileNotFoundError(f"Cannot export HTML: missing {draft_path}")

    title, subtitle = _read_product_meta(run_dir)
    raw_md = draft_path.read_text(encoding="utf-8")
    body_html = markdown.markdown(
        raw_md,
        extensions=["tables", "fenced_code", "toc", "sane_lists"],
    )

    artifacts: list[dict[str, Any]] = []
    manifest_path = find_artifact_manifest_path(run_dir)
    if manifest_path is not None:
        manifest = ArtifactManifest.model_validate(read_json(manifest_path))
        artifacts = [item.model_dump() for item in manifest.items]

    env = _jinja_env()
    template = env.get_template("product_print.html.j2")
    rendered = template.render(
        title=title,
        subtitle=subtitle,
        body_html=body_html,
        artifacts=artifacts,
    )

    target = output_path or (run_dir / "exports" / f"{slugify(title)}.html")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(rendered, encoding="utf-8")
    return target


def export_markdown(run_dir: Path, output_path: Path | None = None) -> Path:
    """Compile draft_product.md plus an appendix index of all support artifacts."""
    draft_path = run_dir / "draft_product.md"
    if not draft_path.is_file():
        raise FileNotFoundError(f"Cannot export Markdown: missing {draft_path}")

    title, _ = _read_product_meta(run_dir)
    parts = [draft_path.read_text(encoding="utf-8").rstrip(), ""]

    support_files = _collect_support_files(run_dir)
    if support_files:
        parts.append("---")
        parts.append("")
        parts.append("## Included Support Artifacts")
        parts.append("")
        for sf in support_files:
            rel = sf.relative_to(run_dir).as_posix()
            parts.append(f"- `{rel}`")
        parts.append("")

    target = output_path or (run_dir / "exports" / f"{slugify(title)}.md")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(parts), encoding="utf-8")
    return target


def export_zip(
    run_dir: Path,
    output_path: Path | None = None,
    *,
    include_launch: bool = False,
) -> Path:
    """Bundle buyer-ready product deliverables (HTML + MD playbook, artifacts, README) into ZIP."""
    draft_path = run_dir / "draft_product.md"
    if not draft_path.is_file():
        raise FileNotFoundError(f"Cannot export ZIP: missing {draft_path}")

    title, subtitle = _read_product_meta(run_dir)
    slug = slugify(title)
    target = output_path or (run_dir / "exports" / f"{slug}_bundle.zip")
    target.parent.mkdir(parents=True, exist_ok=True)

    # Also build print-ready HTML to include inside the buyer ZIP
    html_path = export_html(run_dir, run_dir / "exports" / f"{slug}.html")

    support_files = _collect_support_files(run_dir)
    readme_lines = [
        f"# {title}",
        "",
        subtitle if subtitle else "Digital knowledge product package.",
        "",
        "## What's Inside",
        f"- `playbook/{slug}.html` — Print/PDF-ready playbook (browser → Print → Save as PDF)",
        "- `playbook/draft_product.md` — Editable Markdown source",
    ]
    for sf in support_files:
        rel = sf.relative_to(run_dir).as_posix()
        readme_lines.append(f"- `{rel}`")

    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("README.md", "\n".join(readme_lines) + "\n")
        zf.write(draft_path, "playbook/draft_product.md")
        zf.write(html_path, f"playbook/{slug}.html")
        for sf in support_files:
            zf.write(sf, sf.relative_to(run_dir).as_posix())
        if (run_dir / "package_manifest.json").is_file():
            zf.write(run_dir / "package_manifest.json", "package_manifest.json")
        if include_launch:
            launch_dir = find_launch_dir(run_dir)
            if launch_dir is not None:
                for lf in sorted(launch_dir.rglob("*")):
                    if lf.is_file():
                        zf.write(lf, lf.relative_to(run_dir).as_posix())

    return target
