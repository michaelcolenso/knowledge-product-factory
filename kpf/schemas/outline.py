from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class OutlineSection(BaseModel):
    model_config = ConfigDict(extra="allow")

    title: str = Field(min_length=1)
    goal: str | None = None
    bullets: list[str] = Field(min_length=1)
    artifacts_referenced: list[str] = Field(default_factory=list)


class Outline(BaseModel):
    model_config = ConfigDict(extra="allow")

    product_title: str = Field(min_length=1)
    subtitle: str | None = None
    sections: list[OutlineSection] = Field(min_length=1)
    estimated_pages: int | None = Field(default=None, ge=1)
    estimated_templates: int | None = Field(default=None, ge=0)
    estimated_checklists: int | None = Field(default=None, ge=0)
    creation_timeline: str | None = None
