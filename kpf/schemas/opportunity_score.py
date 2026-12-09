from __future__ import annotations

from typing import Literal

from pydantic import AliasChoices, BaseModel, ConfigDict, Field, model_validator


class ScoreBreakdown(BaseModel):
    spending_clarity: int = Field(ge=1, le=5)
    information_gap: int = Field(ge=1, le=5)
    urgency: int = Field(ge=1, le=5)
    create_feasibility: int = Field(ge=1, le=5)
    ai_multiplier: int = Field(ge=1, le=5)

    @property
    def computed_total(self) -> int:
        return (
            self.spending_clarity
            + self.information_gap
            + self.urgency
            + self.create_feasibility
            + self.ai_multiplier
        )


class OpportunityScore(BaseModel):
    model_config = ConfigDict(extra="allow", populate_by_name=True)

    niche: str | None = None
    scores: ScoreBreakdown
    total: int = Field(
        ge=5,
        le=25,
        validation_alias=AliasChoices("total", "total_score"),
    )
    decision: Literal["CREATE", "PIVOT", "REJECT"]
    confidence: Literal["low", "medium", "high"] = "medium"
    justification: dict[str, str] = Field(default_factory=dict)
    rationale: str | None = None
    key_insights: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_score_sum(self) -> OpportunityScore:
        expected = self.scores.computed_total
        if self.total != expected:
            raise ValueError(f"total ({self.total}) does not match sum of scores ({expected})")
        return self
