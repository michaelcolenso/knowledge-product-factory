from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class ArtifactItem(BaseModel):
    model_config = ConfigDict(extra="allow")

    name: str = Field(min_length=1)
    file_name: str = Field(min_length=1)
    purpose: str = Field(min_length=1)
    format: str = Field(default="markdown")
    category: str | None = None


class ArtifactManifest(BaseModel):
    model_config = ConfigDict(extra="allow")

    items: list[ArtifactItem] = Field(min_length=1)
    total_count: int | None = None
    categories: dict[str, int] = Field(default_factory=dict)
