from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class GateVerification(BaseModel):
    model_config = ConfigDict(extra="allow")

    passed: bool
    criteria: str = Field(min_length=1)
    evidence: str = Field(min_length=1)


class ValidationReport(BaseModel):
    model_config = ConfigDict(extra="allow")

    status: Literal["PASS", "REVISE", "FAIL"]
    checks: dict[str, bool] = Field(default_factory=dict)
    gate_verification: dict[str, GateVerification] = Field(default_factory=dict)
    ready_to_ship: bool | None = None
    issues: list[str] = Field(default_factory=list)
    required_revisions: list[str] = Field(default_factory=list)
    overall_assessment: str | None = None
    confidence: Literal["low", "medium", "high"] = "medium"
    recommendation: str | None = None
