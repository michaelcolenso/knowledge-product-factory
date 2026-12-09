from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class KnowledgeFact(BaseModel):
    model_config = ConfigDict(extra="allow")

    claim: str = Field(min_length=1)
    support: str = Field(min_length=1)
    confidence: Literal["low", "medium", "high"] = "medium"
    urls: list[str] = Field(default_factory=list)


class Contradiction(BaseModel):
    model_config = ConfigDict(extra="allow")

    issue: str = Field(min_length=1)
    resolution: str = Field(min_length=1)


class KnowledgeBase(BaseModel):
    model_config = ConfigDict(extra="allow")

    niche: str = Field(min_length=1)
    facts: list[KnowledgeFact] = Field(min_length=1)
    decisions: list[str] = Field(default_factory=list)
    pitfalls: list[str] = Field(default_factory=list)
    contradictions: list[Contradiction] = Field(default_factory=list)
