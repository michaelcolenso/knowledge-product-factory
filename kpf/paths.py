from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

from kpf.settings import get_settings
from kpf.utils.slug import slugify


def ensure_path(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def get_runs_root(runs_dir: Path | None = None) -> Path:
    root = runs_dir if runs_dir is not None else get_settings().runs_dir
    return ensure_path(root)


def create_run_dir(
    mode: str,
    niche: str | None = None,
    runs_dir: Path | None = None,
) -> Path:
    """Create a collision-safe UTC-stamped run directory."""
    slug = slugify(niche or mode, max_length=48)
    root = get_runs_root(runs_dir)
    stamp = datetime.now(UTC).strftime("%Y-%m-%d_%H%M%S")
    candidate = root / f"{stamp}_{slug}"
    if candidate.exists():
        micro = datetime.now(UTC).strftime("%f")
        candidate = root / f"{stamp}_{micro}_{slug}"
    return ensure_path(candidate)
