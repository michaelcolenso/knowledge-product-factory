from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class PainPattern(BaseModel):
    model_config = ConfigDict(extra="allow")

    type: str = Field(min_length=1)
    quote: str = Field(min_length=1)
    source: str = Field(min_length=1)
    url: str | None = None
    frequency_estimate: int | None = Field(default=None, ge=1, le=100)


class PainMap(BaseModel):
    model_config = ConfigDict(extra="allow")

    niche: str = Field(min_length=1)
    core_question: str = Field(min_length=1)
    patterns: list[PainPattern] = Field(default_factory=list)
    current_workarounds: list[str] = Field(default_factory=list)
    time_wasted: str | None = None
    money_risked: str | None = None
    emotional_state: str | None = None
    ideal_solution_language: str | None = None

    @property
    def has_quantified_cost(self) -> bool:
        return bool(
            (self.time_wasted and self.time_wasted.strip())
            or (self.money_risked and self.money_risked.strip())
        )
