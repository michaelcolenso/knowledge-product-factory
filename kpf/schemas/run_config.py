from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

RunMode = Literal["discover", "validate", "build", "launch", "full"]


class RunConstraints(BaseModel):
    model_config = ConfigDict(extra="allow")

    max_creation_weeks: int = Field(default=3, ge=1, le=8)
    allowed_formats: list[str] = Field(
        default_factory=lambda: [
            "playbook",
            "template_library",
            "notion_system",
            "checklist_pack",
        ]
    )
    price_floor: int = Field(default=79, ge=1)
    price_ceiling: int = Field(default=199, ge=1)

    @model_validator(mode="after")
    def validate_price_band(self) -> RunConstraints:
        if self.price_floor > self.price_ceiling:
            raise ValueError("price_floor must be <= price_ceiling")
        return self


class RunConfig(BaseModel):
    model_config = ConfigDict(extra="allow")

    run_id: str | None = None
    mode: RunMode
    niche: str | None = None
    target_audience: str | None = None
    constraints: RunConstraints = Field(default_factory=RunConstraints)
    min_score: int = Field(default=18, ge=5, le=25)
    strict_mode: bool = True
    with_personalization: bool = False
    created_at: str | None = None
