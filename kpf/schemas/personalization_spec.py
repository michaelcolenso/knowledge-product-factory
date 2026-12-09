from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class InputField(BaseModel):
    model_config = ConfigDict(extra="allow")

    name: str = Field(min_length=1)
    type: str = Field(default="string")
    required: bool = True
    use: str | None = None
    redaction: str | None = None


class PersonalizationSpec(BaseModel):
    model_config = ConfigDict(extra="allow")

    product: str | None = None
    summary: str | None = None
    input_fields: list[InputField] = Field(min_length=1)
    generation_logic: str | dict[str, Any]
    outputs: list[str] = Field(min_length=1)
    update_strategy: str | dict[str, Any] | None = None
