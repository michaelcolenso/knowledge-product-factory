from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from pydantic import BaseModel, ValidationError

from kpf.schemas import (
    ARTIFACT_SCHEMAS,
    ArtifactManifest,
    LaunchAssets,
    OpportunityScore,
    PackageManifest,
    PainMap,
    ProductBrief,
    RunConfig,
    SpendingSignalsReport,
    ValidationReport,
)
from kpf.settings import Settings, get_settings
from kpf.utils.json_io import read_json


class GateFailureError(RuntimeError):
    """Raised when one or more required KPF gates fail."""


@dataclass
class SchemaCheckResult:
    file_name: str
    valid: bool
    errors: list[str] = field(default_factory=list)


@dataclass
class GateCheckResult:
    gate_id: str
    name: str
    passed: bool
    criteria: str
    evidence: str
    issues: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


@dataclass
class RunCheckReport:
    run_dir: Path
    mode: str
    schemas: list[SchemaCheckResult] = field(default_factory=list)
    gates: list[GateCheckResult] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        schemas_ok = all(s.valid for s in self.schemas)
        gates_ok = all(g.passed for g in self.gates)
        return schemas_ok and gates_ok


def _load_model[T: BaseModel](path: Path, model_cls: type[T]) -> tuple[T | None, list[str]]:
    if not path.exists():
        return None, [f"Missing file: {path.name}"]
    try:
        raw = read_json(path)
    except Exception as exc:
        return None, [f"Invalid JSON in {path.name}: {exc}"]
    try:
        return model_cls.model_validate(raw), []
    except ValidationError as exc:
        errs = [
            f"{'.'.join(str(part) for part in e['loc'])}: {e['msg']}" for e in exc.errors()
        ]
        return None, errs


def find_artifact_manifest_path(run_dir: Path) -> Path | None:
    candidates = (
        run_dir / "artifact_manifest.json",
        run_dir / "artifacts" / "artifact_manifest.json",
    )
    for candidate in candidates:
        if candidate.exists():
            return candidate
    return None


def find_launch_dir(run_dir: Path) -> Path | None:
    for candidate in (run_dir / "launch_assets", run_dir / "launch"):
        if candidate.is_dir():
            return candidate
    return None


def resolve_artifact_file(run_dir: Path, file_name: str) -> Path | None:
    cleaned = file_name.split("  (")[0].strip()
    for candidate in (run_dir / cleaned, run_dir / "artifacts" / cleaned):
        if candidate.is_file():
            return candidate
    return None


def evaluate_gate_1_spending(
    run_dir: Path,
    cfg: Settings,
    *,
    strict: bool = False,
) -> GateCheckResult:
    criteria = (
        f">= {cfg.min_spending_signals} spending signals, "
        f">= {cfg.min_quantified_signals} quantified ($ or time)"
    )
    report, errs = _load_model(run_dir / "spending_signals.json", SpendingSignalsReport)
    if report is None:
        return GateCheckResult(
            gate_id="gate_1_spending",
            name="Spending Evidence",
            passed=False,
            criteria=criteria,
            evidence="spending_signals.json missing or invalid",
            issues=errs,
        )

    issues: list[str] = []
    warnings: list[str] = []
    total = report.actual_signal_count
    quantified = report.actual_quantified_count
    cited = report.cited_url_count

    if total < cfg.min_spending_signals:
        issues.append(f"Found {total} spending signals; need >= {cfg.min_spending_signals}")
    if quantified < cfg.min_quantified_signals:
        issues.append(
            f"Found {quantified} quantified signals; need >= {cfg.min_quantified_signals}"
        )
    if cited < total:
        msg = f"{total - cited} of {total} spending signals lack an http(s):// source URL"
        if strict:
            issues.append(msg)
        else:
            warnings.append(msg)

    evidence = f"{total} signals ({quantified} quantified, {cited} with URLs)"
    return GateCheckResult(
        gate_id="gate_1_spending",
        name="Spending Evidence",
        passed=not issues,
        criteria=criteria,
        evidence=evidence,
        issues=issues,
        warnings=warnings,
    )


def evaluate_gate_2_pain(run_dir: Path, *, strict: bool = False) -> GateCheckResult:
    criteria = "Specific recurring core question + documented workaround + quantified cost"
    pain, errs = _load_model(run_dir / "pain_map.json", PainMap)
    if pain is None:
        return GateCheckResult(
            gate_id="gate_2_pain",
            name="Pain Specificity",
            passed=False,
            criteria=criteria,
            evidence="pain_map.json missing or invalid",
            issues=errs,
        )

    issues: list[str] = []
    warnings: list[str] = []
    if not pain.core_question.strip():
        issues.append("Missing specific core_question")
    if not pain.current_workarounds:
        issues.append("No current_workarounds documented")
    if not pain.has_quantified_cost:
        issues.append("Neither time_wasted nor money_risked is documented")
    if strict and not pain.patterns:
        issues.append("Strict mode requires at least 1 sourced pain pattern quote")
    elif not pain.patterns:
        warnings.append("No individual pain pattern quotes recorded")

    costs = [c for c in (pain.time_wasted, pain.money_risked) if c and c.strip()]
    evidence = (
        f"core_question set, {len(pain.current_workarounds)} workarounds, "
        f"costs: {'; '.join(costs) if costs else 'none'}"
    )
    return GateCheckResult(
        gate_id="gate_2_pain",
        name="Pain Specificity",
        passed=not issues,
        criteria=criteria,
        evidence=evidence,
        issues=issues,
        warnings=warnings,
    )


def evaluate_gate_3_score(run_dir: Path, min_score: int) -> GateCheckResult:
    criteria = f"5-dimension score sum >= {min_score}/25 and decision == CREATE"
    score, errs = _load_model(run_dir / "opportunity_score.json", OpportunityScore)
    if score is None:
        return GateCheckResult(
            gate_id="gate_3_score",
            name="Opportunity Score",
            passed=False,
            criteria=criteria,
            evidence="opportunity_score.json missing or invalid",
            issues=errs,
        )

    issues: list[str] = []
    if score.total < min_score:
        issues.append(f"Score {score.total}/25 is below threshold {min_score}")
    if score.decision != "CREATE":
        issues.append(f"Decision is {score.decision}; must be CREATE to proceed")

    evidence = f"{score.total}/25 (decision={score.decision}, confidence={score.confidence})"
    return GateCheckResult(
        gate_id="gate_3_score",
        name="Opportunity Score",
        passed=not issues,
        criteria=criteria,
        evidence=evidence,
        issues=issues,
    )


def evaluate_gate_4_artifacts(run_dir: Path, cfg: Settings) -> GateCheckResult:
    criteria = (
        f"Non-empty draft_product.md + >= {cfg.min_support_artifacts} existing support "
        "artifacts + valid package_manifest.json"
    )
    issues: list[str] = []

    draft_path = run_dir / "draft_product.md"
    draft_words = 0
    if not draft_path.is_file():
        issues.append("Missing draft_product.md")
    else:
        draft_text = draft_path.read_text(encoding="utf-8").strip()
        draft_words = len(draft_text.split())
        if draft_words == 0:
            issues.append("draft_product.md is empty")

    manifest_path = find_artifact_manifest_path(run_dir)
    existing_artifacts = 0
    if manifest_path is None:
        issues.append("Missing artifact_manifest.json")
    else:
        manifest, m_errs = _load_model(manifest_path, ArtifactManifest)
        if manifest is None:
            issues.extend(m_errs)
        else:
            missing_files: list[str] = []
            for item in manifest.items:
                resolved = resolve_artifact_file(run_dir, item.file_name)
                if resolved is not None and resolved.stat().st_size > 0:
                    existing_artifacts += 1
                else:
                    missing_files.append(item.file_name)
            if existing_artifacts < cfg.min_support_artifacts:
                issues.append(
                    f"Only {existing_artifacts} support artifacts found on disk; "
                    f"need >= {cfg.min_support_artifacts}"
                )
            if missing_files:
                issues.append(
                    f"Manifest references missing/empty files: {', '.join(missing_files)}"
                )

    pkg, p_errs = _load_model(run_dir / "package_manifest.json", PackageManifest)
    if pkg is None:
        issues.extend(p_errs)

    evidence = (
        f"draft={draft_words} words, {existing_artifacts} support artifacts on disk, "
        f"package_manifest={'valid' if pkg is not None else 'missing/invalid'}"
    )
    return GateCheckResult(
        gate_id="gate_4_artifacts",
        name="Artifact Completeness",
        passed=not issues,
        criteria=criteria,
        evidence=evidence,
        issues=issues,
    )


def evaluate_gate_5_launch(run_dir: Path, *, strict: bool = False) -> GateCheckResult:
    criteria = (
        "Target audience, pricing, and channels defined + launch assets (sales page, FAQ, "
        "launch posts) on disk + passing validation report (if present)"
    )
    issues: list[str] = []
    warnings: list[str] = []

    launch_assets_model: LaunchAssets | None = None
    if (run_dir / "launch_assets.json").exists():
        launch_assets_model, la_errs = _load_model(run_dir / "launch_assets.json", LaunchAssets)
        if launch_assets_model is None:
            issues.extend(la_errs)

    brief_model: ProductBrief | None = None
    if (run_dir / "product_brief.json").exists():
        brief_model, _ = _load_model(run_dir / "product_brief.json", ProductBrief)

    has_audience = bool(
        (launch_assets_model and launch_assets_model.audience)
        or (brief_model and brief_model.target_user)
    )
    has_channels = bool(
        (launch_assets_model and launch_assets_model.channels)
        or (brief_model and brief_model.distribution_channels)
    )
    has_pricing = bool(
        (launch_assets_model and launch_assets_model.pricing)
        or (brief_model and brief_model.price > 0)
    )
    if not has_audience:
        issues.append("Target audience not defined in launch_assets.json or product_brief.json")
    if not has_channels:
        issues.append(
            "Distribution channels not defined in launch_assets.json or product_brief.json"
        )
    if not has_pricing:
        issues.append("Pricing not defined in launch_assets.json or product_brief.json")

    launch_dir = find_launch_dir(run_dir)
    md_files: list[Path] = []
    placeholder_tokens = ("[support@]", "TODO:", "TBD", "[INSERT ")
    social_proof_phrases = ("most popular", "most buyers choose")
    if launch_dir is None:
        issues.append("Missing launch_assets/ (or launch/) directory")
    else:
        md_files = [
            f for f in sorted(launch_dir.glob("*.md")) if f.is_file() and f.stat().st_size > 0
        ]
        names = [f.name.lower() for f in md_files]
        if not any("sales_page" in n for n in names):
            issues.append(f"Missing sales_page.md in {launch_dir.name}/")
        if not any("faq" in n for n in names):
            issues.append(f"Missing faq.md in {launch_dir.name}/")
        if not any("launch_post" in n for n in names):
            issues.append(f"Missing launch_posts.md in {launch_dir.name}/")

        for mf in md_files:
            content = mf.read_text(encoding="utf-8")
            for token in placeholder_tokens:
                if token in content:
                    msg = f"Unresolved placeholder '{token}' in {launch_dir.name}/{mf.name}"
                    if strict:
                        issues.append(msg)
                    else:
                        warnings.append(msg)
            lowered = content.lower()
            for phrase in social_proof_phrases:
                if phrase in lowered:
                    warnings.append(
                        f"Verify pre-launch social proof '{phrase}' in "
                        f"{launch_dir.name}/{mf.name} (remove if 0 units sold)"
                    )

    val_path = run_dir / "validation_report.json"
    if val_path.exists():
        val_report, v_errs = _load_model(val_path, ValidationReport)
        if val_report is None:
            issues.extend(v_errs)
        else:
            if val_report.status != "PASS":
                issues.append(
                    f"validation_report.json status is {val_report.status}, expected PASS"
                )
            if val_report.ready_to_ship is False:
                issues.append("validation_report.json marks ready_to_ship=false")
    else:
        warnings.append("validation_report.json not yet written")

    evidence = (
        f"audience={has_audience}, channels={has_channels}, pricing={has_pricing}, "
        f"launch_md_files={len(md_files)}"
    )
    return GateCheckResult(
        gate_id="gate_5_launch",
        name="Launch Readiness",
        passed=not issues,
        criteria=criteria,
        evidence=evidence,
        issues=issues,
        warnings=warnings,
    )


def _gates_for_mode(mode: str, run_dir: Path) -> list[int]:
    required_by_mode: dict[str, list[int]] = {
        "discover": [],
        "validate": [1, 2, 3],
        "build": [1, 2, 3, 4],
        "launch": [4, 5],
        "full": [1, 2, 3, 4, 5],
    }
    gates = list(required_by_mode.get(mode, []))
    # Also evaluate any gate whose primary artifact is already present
    if 1 not in gates and (run_dir / "spending_signals.json").exists():
        gates.append(1)
    if 2 not in gates and (run_dir / "pain_map.json").exists():
        gates.append(2)
    if 3 not in gates and (run_dir / "opportunity_score.json").exists():
        gates.append(3)
    if 4 not in gates and (run_dir / "package_manifest.json").exists():
        gates.append(4)
    launch_dir = find_launch_dir(run_dir)
    has_launch_files = launch_dir is not None and any(launch_dir.iterdir())
    if 5 not in gates and (has_launch_files or (run_dir / "launch_assets.json").exists()):
        gates.append(5)
    return sorted(set(gates))


def check_run(
    run_dir: Path,
    *,
    strict: bool = False,
    settings_override: Settings | None = None,
) -> RunCheckReport:
    """Validate all present JSON artifacts against Pydantic schemas and evaluate KPF gates."""
    cfg = settings_override if settings_override is not None else get_settings()

    config_model, _ = _load_model(run_dir / "run_config.json", RunConfig)
    mode = config_model.mode if config_model is not None else "full"
    min_score = config_model.min_score if config_model is not None else cfg.min_score

    report = RunCheckReport(run_dir=run_dir, mode=mode)

    # 1. Validate every known JSON artifact present in the run directory
    for filename, schema_cls in ARTIFACT_SCHEMAS.items():
        target = (
            find_artifact_manifest_path(run_dir)
            if filename == "artifact_manifest.json"
            else run_dir / filename
        )
        if target is None or not target.exists():
            continue
        model, errs = _load_model(target, schema_cls)
        report.schemas.append(
            SchemaCheckResult(file_name=filename, valid=model is not None, errors=errs)
        )

    # 2. Evaluate all applicable gates
    for gate_num in _gates_for_mode(mode, run_dir):
        if gate_num == 1:
            report.gates.append(evaluate_gate_1_spending(run_dir, cfg, strict=strict))
        elif gate_num == 2:
            report.gates.append(evaluate_gate_2_pain(run_dir, strict=strict))
        elif gate_num == 3:
            report.gates.append(evaluate_gate_3_score(run_dir, min_score))
        elif gate_num == 4:
            report.gates.append(evaluate_gate_4_artifacts(run_dir, cfg))
        elif gate_num == 5:
            report.gates.append(evaluate_gate_5_launch(run_dir, strict=strict))

    return report


def summarize_run_artifacts(run_dir: Path) -> dict[str, Any]:
    """Return a phase-by-phase presence map for inspect/review commands."""
    launch_dir = find_launch_dir(run_dir)
    manifest_path = find_artifact_manifest_path(run_dir)
    return {
        "1_intake": (run_dir / "run_config.json").exists(),
        "2_discovery": (run_dir / "discovery_report.json").exists(),
        "3_spending": (run_dir / "spending_signals.json").exists(),
        "4_pain": (run_dir / "pain_map.json").exists(),
        "5_competitors": (run_dir / "competitor_map.json").exists(),
        "6_scoring": (run_dir / "opportunity_score.json").exists(),
        "7_strategy": (run_dir / "product_brief.json").exists(),
        "8_outline": (run_dir / "outline.json").exists(),
        "9_synthesis": (run_dir / "knowledge_base.json").exists(),
        "10_drafting": (run_dir / "draft_product.md").exists(),
        "11_artifacts": manifest_path is not None,
        "12_personalization": (run_dir / "personalization_spec.json").exists(),
        "13_packaging": (run_dir / "package_manifest.json").exists(),
        "14_launch": launch_dir is not None and any(launch_dir.glob("*.md")),
        "15_validation": (run_dir / "validation_report.json").exists(),
        "16_retrospective": (run_dir / "postmortem.json").exists(),
    }
