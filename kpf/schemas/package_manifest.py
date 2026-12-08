from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field, model_validator


class PackageTier(BaseModel):
    model_config = ConfigDict(extra="allow")

    name: str = Field(min_length=1)
    price_usd: float = Field(gt=0)
    tier: str | None = None
    included_files: list[str] = Field(min_length=1)
    delivery: str | None = None


class PackageManifest(BaseModel):
    """Supports both flat single-tier manifests (`included_files`) and multi-tier (`tiers`)."""

    model_config = ConfigDict(extra="allow")

    product_name: str = Field(min_length=1)
    version: str = Field(default="1.0.0", min_length=1)
    tier: str | None = None
    included_files: list[str] = Field(default_factory=list)
    tiers: list[PackageTier] = Field(default_factory=list)
    delivery_notes: list[str] = Field(default_factory=list)
    bonuses: list[str] = Field(default_factory=list)
    guarantee: str | None = None

    @model_validator(mode="after")
    def validate_files_or_tiers(self) -> PackageManifest:
        if not self.included_files and not self.tiers:
            raise ValueError("PackageManifest must specify either `included_files` or `tiers`")
        return self

    def all_declared_files(self) -> list[str]:
        files = list(self.included_files)
        for t in self.tiers:
            files.extend(t.included_files)
        return files
