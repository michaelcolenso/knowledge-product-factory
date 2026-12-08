from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class NicheCandidate(BaseModel):
    model_config = ConfigDict(extra="allow")

    name: str = Field(min_length=1)
    audience: str = Field(min_length=1)
    problem_summary: str = Field(min_length=1)
    format_fit: str = Field(min_length=1)
    feasible_in_weeks: int = Field(ge=1, le=8)


class Community(BaseModel):
    model_config = ConfigDict(extra="allow")

    name: str = Field(min_length=1)
    type: str = Field(default="other")
    member_count: int | None = None
    relevance: str = Field(default="Medium")


class DiscoverySpendingSignal(BaseModel):
    model_config = ConfigDict(extra="allow")

    quote: str = Field(min_length=1)
    source: str = Field(min_length=1)
    url: str | None = None
    amount_usd: float | None = None
    amount_range: str | None = None
    time_cost: str | None = None
    purchase_type: str | None = None
    job_to_be_done: str | None = None
    satisfaction: str | None = None


class DiscoveryPainPattern(BaseModel):
    model_config = ConfigDict(extra="allow")

    type: str = Field(min_length=1)
    quote: str = Field(min_length=1)
    source: str = Field(min_length=1)
    url: str | None = None
    frequency_estimate: int | None = Field(default=None, ge=1, le=100)


class DiscoveryReport(BaseModel):
    """Supports both multi-niche discover mode (`niches`) and single-niche deep discovery."""

    model_config = ConfigDict(extra="allow")

    run_id: str | None = None
    niche: str | None = None
    discovery_date: str | None = None
    summary: str | None = None
    niches: list[NicheCandidate] = Field(default_factory=list)
    communities: list[Community] = Field(default_factory=list)
    spending_signals_found: list[DiscoverySpendingSignal] = Field(default_factory=list)
    pain_patterns_found: list[DiscoveryPainPattern] = Field(default_factory=list)
    key_insights: list[str] = Field(default_factory=list)
    initial_confidence: Literal["low", "medium", "high"] | None = None

    @model_validator(mode="after")
    def validate_has_findings(self) -> DiscoveryReport:
        has_candidates = len(self.niches) > 0
        has_niche_research = bool(self.niche) and (
            len(self.communities) > 0
            or len(self.spending_signals_found) > 0
            or len(self.pain_patterns_found) > 0
            or len(self.key_insights) > 0
        )
        if not has_candidates and not has_niche_research:
            raise ValueError(
                "DiscoveryReport must include either `niches` candidates or single-niche findings"
            )
        return self
