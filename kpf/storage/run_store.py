from __future__ import annotations

from pathlib import Path
from typing import Any

from kpf.schemas.run_config import RunConfig
from kpf.settings import get_settings
from kpf.utils.dates import now_iso
from kpf.utils.json_io import read_json, write_json


def get_index_path(runs_dir: Path | None = None) -> Path:
    root = runs_dir if runs_dir is not None else get_settings().runs_dir
    return root / "index.json"


def upsert_run_record(
    run_dir: Path,
    config: RunConfig,
    *,
    status: str = "initialized",
    runs_dir: Path | None = None,
) -> Path:
    """Create or update the run entry in `<runs_dir>/index.json` without duplicating run_id."""
    index_path = get_index_path(runs_dir if runs_dir is not None else run_dir.parent)
    records: list[dict[str, Any]] = []
    if index_path.exists():
        loaded = read_json(index_path)
        if isinstance(loaded, list):
            records = loaded

    run_id = config.run_id or run_dir.name
    entry: dict[str, Any] = {
        "run_id": run_id,
        "mode": config.mode,
        "niche": config.niche,
        "status": status,
        "path": str(run_dir),
        "updated_at": now_iso(),
    }

    for idx, existing in enumerate(records):
        if isinstance(existing, dict) and existing.get("run_id") == run_id:
            records[idx] = entry
            break
    else:
        records.append(entry)

    write_json(index_path, records)
    return index_path
