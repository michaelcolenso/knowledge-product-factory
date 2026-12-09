from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class LaunchAssetItem(BaseModel):
    model_config = ConfigDict(extra="allow")

    name: str = Field(min_length=1)
    path: str = Field(min_length=1)


class LaunchAssets(BaseModel):
    model_config = ConfigDict(extra="allow")

    product: str = Field(min_length=1)
    audience: str = Field(min_length=1)
    channels: list[str] = Field(min_length=1)
    pricing: dict[str, Any] = Field(default_factory=dict)
    assets: list[LaunchAssetItem] = Field(default_factory=list)
    lead_magnet: dict[str, Any] | str | None = None
    first_30_days_plan: list[str] = Field(default_factory=list)
