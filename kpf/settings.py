from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    runs_dir: Path
    memory_dir: Path
    min_spending_signals: int
    min_quantified_signals: int
    min_support_artifacts: int
    min_score: int


def get_settings() -> Settings:
    """Load KPF settings from environment variables with Agentic KPF defaults."""
    return Settings(
        runs_dir=Path(os.getenv("KPF_RUNS_DIR", "runs")),
        memory_dir=Path(os.getenv("KPF_MEMORY_DIR", "kpf/memory")),
        min_spending_signals=int(os.getenv("KPF_MIN_SPENDING_SIGNALS", "3")),
        min_quantified_signals=int(os.getenv("KPF_MIN_QUANTIFIED_SIGNALS", "2")),
        min_support_artifacts=int(os.getenv("KPF_MIN_SUPPORT_ARTIFACTS", "3")),
        min_score=int(os.getenv("KPF_MIN_SCORE", "18")),
    )


settings = get_settings()
