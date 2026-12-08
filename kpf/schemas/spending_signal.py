from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class SpendingSignal(BaseModel):
    model_config = ConfigDict(extra="allow")

    quote: str = Field(min_length=1)
    source: str = Field(min_length=1)
    url: str | None = None
    community: str | None = None
    purchase_type: str | None = None
    amount_usd: float | None = Field(default=None, ge=0)
    amount_range: str | None = None
    time_cost: str | None = None
    job_to_be_done: str | None = None
    satisfaction: str | None = None
    date: str | None = None

    @property
    def is_quantified(self) -> bool:
        return (
            self.amount_usd is not None
            or bool(self.amount_range and self.amount_range.strip())
            or bool(self.time_cost and self.time_cost.strip())
        )

    @property
    def has_url(self) -> bool:
        return bool(self.url and self.url.strip().startswith(("http://", "https://")))


class SpendingSignalsReport(BaseModel):
    model_config = ConfigDict(extra="allow")

    niche: str = Field(min_length=1)
    signals: list[SpendingSignal] = Field(default_factory=list)
    signal_count: int | None = None
    quantified_count: int | None = None
    passes_threshold: bool | None = None
    price_range: str | None = None
    key_insight: str | None = None

    @property
    def actual_signal_count(self) -> int:
        return len(self.signals)

    @property
    def actual_quantified_count(self) -> int:
        return sum(1 for s in self.signals if s.is_quantified)

    @property
    def cited_url_count(self) -> int:
        return sum(1 for s in self.signals if s.has_url)
