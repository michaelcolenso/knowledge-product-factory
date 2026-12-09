from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class SuccessMetrics(BaseModel):
    model_config = ConfigDict(extra="allow")

    user_goal: str = Field(min_length=1)
    financial_goal: str | None = None
    impact_goal: str | None = None


class ProductBrief(BaseModel):
    model_config = ConfigDict(extra="allow")

    opportunity_name: str = Field(min_length=1)
    target_user: str = Field(min_length=1)
    format: str = Field(min_length=1)
    core_promise: str = Field(min_length=1)
    price: float = Field(gt=0)
    price_justification: str = Field(min_length=1)
    ai_leverage: str | None = None
    differentiator: str = Field(min_length=1)
    deliverables: list[str] = Field(min_length=1)
    distribution_channels: list[str] = Field(min_length=1)
    success_metrics: SuccessMetrics | None = None
