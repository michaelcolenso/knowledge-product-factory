from __future__ import annotations

from pathlib import Path
from typing import Any

from kpf.schemas import OpportunityScore, Postmortem, ProductBrief, RunConfig
from kpf.settings import get_settings
from kpf.utils.dates import now_iso
from kpf.utils.json_io import read_json, write_json

DEFAULT_FILES = (
    "winning_niches.json",
    "failed_niches.json",
    "search_patterns.json",
    "format_performance.json",
)


def initialize_memory(root: Path | None = None) -> Path:
    target_root = root if root is not None else get_settings().memory_dir
    target_root.mkdir(parents=True, exist_ok=True)
    for filename in DEFAULT_FILES:
        path = target_root / filename
        if not path.exists():
            write_json(path, [])
    return target_root


def load_memory(root: Path | None = None) -> dict[str, list[dict[str, Any]]]:
    target_root = initialize_memory(root)
    result: dict[str, list[dict[str, Any]]] = {}
    for filename in DEFAULT_FILES:
        data = read_json(target_root / filename)
        result[filename] = data if isinstance(data, list) else []
    return result


def upsert_record(
    root: Path,
    filename: str,
    item: dict[str, Any],
    *,
    key_field: str = "run_id",
) -> None:
    """Append or update a memory entry deduplicated by `key_field`."""
    initialize_memory(root)
    path = root / filename
    loaded = read_json(path)
    records: list[dict[str, Any]] = loaded if isinstance(loaded, list) else []

    key_val = item.get(key_field)
    if key_val is not None:
        for idx, existing in enumerate(records):
            if isinstance(existing, dict) and existing.get(key_field) == key_val:
                records[idx] = item
                write_json(path, records)
                return

    records.append(item)
    write_json(path, records)


def update_memory_from_run(
    run_dir: Path,
    *,
    memory_dir: Path | None = None,
    min_score: int | None = None,
) -> dict[str, list[str]]:
    """Extract learnings from a run directory into memory files without false-failure logging."""
    cfg = get_settings()
    root = initialize_memory(memory_dir if memory_dir is not None else cfg.memory_dir)
    threshold = min_score if min_score is not None else cfg.min_score

    updated: dict[str, list[str]] = {
        "winning_niches.json": [],
        "failed_niches.json": [],
        "search_patterns.json": [],
        "format_performance.json": [],
    }

    run_config: RunConfig | None = None
    if (run_dir / "run_config.json").exists():
        run_config = RunConfig.model_validate(read_json(run_dir / "run_config.json"))

    score_model: OpportunityScore | None = None
    if (run_dir / "opportunity_score.json").exists():
        score_model = OpportunityScore.model_validate(read_json(run_dir / "opportunity_score.json"))

    brief_model: ProductBrief | None = None
    if (run_dir / "product_brief.json").exists():
        brief_model = ProductBrief.model_validate(read_json(run_dir / "product_brief.json"))

    postmortem: Postmortem | None = None
    if (run_dir / "postmortem.json").exists():
        postmortem = Postmortem.model_validate(read_json(run_dir / "postmortem.json"))

    run_id = (run_config.run_id if run_config and run_config.run_id else None) or run_dir.name
    niche = (
        (postmortem.niche if postmortem else None)
        or (score_model.niche if score_model else None)
        or (run_config.niche if run_config else None)
        or run_dir.name
    )

    score_val = (
        score_model.total
        if score_model is not None
        else (postmortem.opportunity_score if postmortem else None)
    )
    decision = (
        score_model.decision
        if score_model is not None
        else (postmortem.decision if postmortem else None)
    )

    # Only classify into winning/failed when a score or explicit decision exists.
    # Avoids logging launch-only or discover-only runs as failed niches.
    if score_val is not None or decision is not None:
        is_winner = (
            decision == "CREATE"
            and (score_val is None or score_val >= threshold)
        )
        target = "winning_niches.json" if is_winner else "failed_niches.json"
        record: dict[str, Any] = {
            "run_id": run_id,
            "niche": niche,
            "score": score_val,
            "decision": decision,
            "format": brief_model.format if brief_model else None,
            "price_usd": brief_model.price if brief_model else None,
            "recorded_at": now_iso(),
        }
        upsert_record(root, target, record, key_field="run_id")
        updated[target].append(niche)

    if brief_model is not None and score_val is not None:
        fmt_entry: dict[str, Any] = {
            "run_id": run_id,
            "format": brief_model.format,
            "niche": niche,
            "price_usd": brief_model.price,
            "opportunity_score": score_val,
            "recorded_at": now_iso(),
        }
        upsert_record(root, "format_performance.json", fmt_entry, key_field="run_id")
        updated["format_performance.json"].append(brief_model.format)

    if postmortem is not None:
        raw_patterns = postmortem.memory_updates.get("search_patterns", [])
        if isinstance(raw_patterns, list):
            for pattern in raw_patterns:
                if isinstance(pattern, str) and pattern.strip():
                    upsert_record(
                        root,
                        "search_patterns.json",
                        {"pattern": pattern.strip(), "run_id": run_id, "niche": niche},
                        key_field="pattern",
                    )
                    updated["search_patterns.json"].append(pattern.strip())
                elif isinstance(pattern, dict) and pattern.get("pattern"):
                    entry = dict(pattern)
                    entry.setdefault("run_id", run_id)
                    upsert_record(root, "search_patterns.json", entry, key_field="pattern")
                    updated["search_patterns.json"].append(str(entry["pattern"]))

    return updated
