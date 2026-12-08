from __future__ import annotations

import pytest
from pydantic import ValidationError

from kpf.schemas import (
    ARTIFACT_SCHEMAS,
    DiscoveryReport,
    OpportunityScore,
    PackageManifest,
    RunConfig,
    RunConstraints,
    ScoreBreakdown,
    SpendingSignal,
    SpendingSignalsReport,
)


def test_registry_has_all_15_artifacts() -> None:
    assert len(ARTIFACT_SCHEMAS) == 15
    assert "run_config.json" in ARTIFACT_SCHEMAS
    assert "postmortem.json" in ARTIFACT_SCHEMAS


def test_run_config_price_band_validation() -> None:
    cfg = RunConfig(mode="validate", niche="therapist credentialing")
    assert cfg.constraints.price_floor == 79
    assert cfg.constraints.price_ceiling == 199

    with pytest.raises(ValidationError):
        RunConstraints(price_floor=250, price_ceiling=199)


def test_discovery_report_supports_both_modes() -> None:
    discover_mode = DiscoveryReport(
        niches=[
            {
                "name": "therapist credentialing",
                "audience": "private practice therapists",
                "problem_summary": "90-day delays",
                "format_fit": "playbook",
                "feasible_in_weeks": 3,
            }
        ]
    )
    assert len(discover_mode.niches) == 1

    deep_mode = DiscoveryReport(
        niche="DIY IEP advocacy",
        key_insights=["Bimodal pricing gap"],
    )
    assert deep_mode.niche == "DIY IEP advocacy"

    with pytest.raises(ValidationError):
        DiscoveryReport()


def test_opportunity_score_enforces_5_dim_sum_and_bounds() -> None:
    valid = OpportunityScore(
        niche="DIY IEP advocacy",
        scores=ScoreBreakdown(
            spending_clarity=5,
            information_gap=5,
            urgency=4,
            create_feasibility=5,
            ai_multiplier=4,
        ),
        total=23,
        decision="CREATE",
    )
    assert valid.total == 23

    # Accepts `total_score` alias too
    aliased = OpportunityScore.model_validate(
        {
            "niche": "test",
            "scores": {
                "spending_clarity": 4,
                "information_gap": 4,
                "urgency": 4,
                "create_feasibility": 4,
                "ai_multiplier": 4,
            },
            "total_score": 20,
            "decision": "CREATE",
        }
    )
    assert aliased.total == 20

    # Dimension > 5 fails
    with pytest.raises(ValidationError):
        ScoreBreakdown(
            spending_clarity=6,
            information_gap=4,
            urgency=4,
            create_feasibility=4,
            ai_multiplier=4,
        )

    # Sum mismatch fails
    with pytest.raises(ValidationError):
        OpportunityScore(
            scores=ScoreBreakdown(
                spending_clarity=5,
                information_gap=5,
                urgency=4,
                create_feasibility=5,
                ai_multiplier=4,
            ),
            total=20,
            decision="CREATE",
        )


def test_spending_signal_quantification_and_url_helpers() -> None:
    s1 = SpendingSignal(
        quote="Paid $500",
        source="reddit",
        url="https://example.com/1",
        amount_usd=500,
    )
    s2 = SpendingSignal(quote="Spent 30 hours", source="forum", time_cost="30 hours")
    s3 = SpendingSignal(quote="Seems useful", source="forum")

    report = SpendingSignalsReport(niche="test", signals=[s1, s2, s3])
    assert report.actual_signal_count == 3
    assert report.actual_quantified_count == 2
    assert report.cited_url_count == 1


def test_package_manifest_accepts_flat_or_tiered() -> None:
    flat = PackageManifest(product_name="Playbook", included_files=["draft_product.md"])
    assert flat.all_declared_files() == ["draft_product.md"]

    tiered = PackageManifest(
        product_name="Playbook",
        tiers=[
            {"name": "Basic", "price_usd": 79, "included_files": ["draft_product.md"]},
            {"name": "Pro", "price_usd": 99, "included_files": ["artifacts/prompts.md"]},
        ],
    )
    assert len(tiered.all_declared_files()) == 2

    with pytest.raises(ValidationError):
        PackageManifest(product_name="Empty")
