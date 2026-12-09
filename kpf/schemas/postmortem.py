from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from kpf.schemas.run_config import RunMode


class Postmortem(BaseModel):
    model_config = ConfigDict(extra="allow")

    run_id: str = Field(min_length=1)
    completion_date: str = Field(min_length=1)
    niche: str = Field(min_length=1)
    mode: RunMode
    final_status: Literal["SUCCESS", "PARTIAL", "FAILED"]
    opportunity_score: int | None = Field(default=None, ge=5, le=25)
    decision: Literal["CREATE", "PIVOT", "REJECT"] | None = None
    what_worked: list[str] = Field(default_factory=list)
    what_didnt_work: list[str] = Field(default_factory=list)
    surprises: list[str] = Field(default_factory=list)
    lessons_learned: list[str] = Field(default_factory=list)
    memory_updates: dict[str, Any] = Field(default_factory=dict)
    recommendations_for_future: list[str] = Field(default_factory=list)
