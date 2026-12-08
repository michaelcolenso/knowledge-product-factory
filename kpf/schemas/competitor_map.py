from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class CompetitorAlternative(BaseModel):
    model_config = ConfigDict(extra="allow")

    name: str = Field(min_length=1)
    category: str = Field(min_length=1)
    price: str = Field(min_length=1)
    weaknesses: list[str] = Field(default_factory=list)
    url: str | None = None


class CompetitorMap(BaseModel):
    model_config = ConfigDict(extra="allow")

    niche: str = Field(min_length=1)
    alternatives: list[CompetitorAlternative] = Field(min_length=1)
    market_gap_summary: str = Field(min_length=1)
    switching_reason: str = Field(min_length=1)
