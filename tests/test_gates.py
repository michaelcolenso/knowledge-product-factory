from __future__ import annotations

from pathlib import Path

from kpf.gates import check_run
from kpf.utils.files import write_text
from kpf.utils.json_io import write_json


def _create_full_passing_run(run_dir: Path) -> None:
    write_json(
        run_dir / "run_config.json",
        {
            "run_id": run_dir.name,
            "mode": "full",
            "niche": "DIY IEP advocacy for parents",
            "target_audience": "US parents of K-12 children",
            "min_score": 18,
        },
    )
    write_json(
        run_dir / "discovery_report.json",
        {
            "niche": "DIY IEP advocacy for parents",
            "key_insights": ["Bimodal pricing gap"],
        },
    )
    write_json(
        run_dir / "spending_signals.json",
        {
            "niche": "DIY IEP advocacy for parents",
            "signals": [
                {
                    "quote": "Typical advocacy costs $1,500-$2,250",
                    "source": "Find Parent Advocates",
                    "url": "https://example.com/1",
                    "amount_usd": 1875,
                },
                {
                    "quote": "Retainer is $2,000 upfront",
                    "source": "Law Group",
                    "url": "https://example.com/2",
                    "amount_usd": 2000,
                },
                {
                    "quote": "Spent 30 hours preparing binder",
                    "source": "Parent Forum",
                    "url": "https://example.com/3",
                    "time_cost": "30 hours",
                },
            ],
        },
    )
    write_json(
        run_dir / "pain_map.json",
        {
            "niche": "DIY IEP advocacy for parents",
            "core_question": "How do I get my child services without spending $2,000+?",
            "patterns": [
                {
                    "type": "information_gap",
                    "quote": "Schools rarely offer PWN unless asked",
                    "source": "Advocacy Blog",
                    "url": "https://example.com/pwn",
                }
            ],
            "current_workarounds": ["Hiring $150/hr advocates", "Generic Etsy binders"],
            "time_wasted": "20-40 hours",
            "money_risked": "$1,500-$5,000",
        },
    )
    write_json(
        run_dir / "competitor_map.json",
        {
            "niche": "DIY IEP advocacy for parents",
            "alternatives": [
                {
                    "name": "Local Advocate",
                    "category": "service",
                    "price": "$175/hr",
                    "weaknesses": ["Expensive"],
                }
            ],
            "market_gap_summary": "No middle-tier DIY toolkit",
            "switching_reason": "Actionable letters and scripts at $99",
        },
    )
    write_json(
        run_dir / "opportunity_score.json",
        {
            "niche": "DIY IEP advocacy for parents",
            "scores": {
                "spending_clarity": 5,
                "information_gap": 5,
                "urgency": 4,
                "create_feasibility": 5,
                "ai_multiplier": 4,
            },
            "total": 23,
            "decision": "CREATE",
            "confidence": "high",
        },
    )
    write_json(
        run_dir / "product_brief.json",
        {
            "opportunity_name": "The IEP Meeting Playbook",
            "target_user": "US parents of K-12 students",
            "format": "playbook",
            "core_promise": "Walk in prepared and get commitments in writing",
            "price": 99,
            "price_justification": "Sits below $1,500 advocates",
            "differentiator": "Plain-English scripts + 14 letters",
            "deliverables": ["Playbook", "Letters", "Checklists"],
            "distribution_channels": ["Gumroad", "Parent communities"],
        },
    )
    write_text(run_dir / "draft_product.md", "# The IEP Meeting Playbook\n\nChapter 1 content.\n")
    write_text(run_dir / "artifacts" / "letter_1.md", "# Eval Request\n")
    write_text(run_dir / "artifacts" / "checklist_1.md", "# Red Flags\n")
    write_text(run_dir / "artifacts" / "tracker.csv", "date,event\n")
    write_json(
        run_dir / "artifact_manifest.json",
        {
            "items": [
                {
                    "name": "Eval Request",
                    "file_name": "artifacts/letter_1.md",
                    "purpose": "Request eval",
                    "format": "markdown",
                },
                {
                    "name": "Red Flags",
                    "file_name": "artifacts/checklist_1.md",
                    "purpose": "Review IEP",
                    "format": "markdown",
                },
                {
                    "name": "Tracker",
                    "file_name": "artifacts/tracker.csv",
                    "purpose": "Track dates",
                    "format": "csv",
                },
            ]
        },
    )
    write_json(
        run_dir / "package_manifest.json",
        {
            "product_name": "The IEP Meeting Playbook",
            "version": "1.0.0",
            "included_files": [
                "draft_product.md",
                "artifacts/letter_1.md",
                "artifacts/checklist_1.md",
                "artifacts/tracker.csv",
            ],
        },
    )
    write_json(
        run_dir / "launch_assets.json",
        {
            "product": "The IEP Meeting Playbook",
            "audience": "US parents",
            "channels": ["Gumroad", "Reddit"],
            "pricing": {"pro_usd": 99},
        },
    )
    write_text(run_dir / "launch_assets" / "sales_page.md", "# Sales Page\nBuy now.\n")
    write_text(run_dir / "launch_assets" / "faq.md", "# FAQ\nQ: What is included?\n")
    write_text(run_dir / "launch_assets" / "launch_posts.md", "# Launch Posts\nPost 1.\n")
    write_json(
        run_dir / "validation_report.json",
        {
            "status": "PASS",
            "ready_to_ship": True,
            "recommendation": "PROCEED TO LAUNCH",
        },
    )


def test_full_run_passes_all_five_gates_strict(tmp_path: Path) -> None:
    run_dir = tmp_path / "2026-05-04_iep-advocacy"
    _create_full_passing_run(run_dir)

    report = check_run(run_dir, strict=True)
    assert report.passed
    assert len(report.gates) == 5
    assert all(g.passed for g in report.gates)


def test_gate_1_fails_on_too_few_quantified_or_missing_url_strict(tmp_path: Path) -> None:
    run_dir = tmp_path / "run_g1"
    write_json(run_dir / "run_config.json", {"mode": "validate", "niche": "test"})
    write_json(
        run_dir / "spending_signals.json",
        {
            "niche": "test",
            "signals": [
                {"quote": "Paid $100", "source": "forum", "amount_usd": 100},
                {"quote": "Paid $200", "source": "forum", "amount_usd": 200},
                {"quote": "Interested", "source": "forum"},
            ],
        },
    )

    non_strict = check_run(run_dir, strict=False)
    g1 = next(g for g in non_strict.gates if g.gate_id == "gate_1_spending")
    assert g1.passed
    assert g1.warnings

    strict = check_run(run_dir, strict=True)
    g1_strict = next(g for g in strict.gates if g.gate_id == "gate_1_spending")
    assert not g1_strict.passed


def test_gate_2_fails_when_workaround_or_cost_missing(tmp_path: Path) -> None:
    run_dir = tmp_path / "run_g2"
    write_json(run_dir / "run_config.json", {"mode": "validate", "niche": "test"})
    write_json(
        run_dir / "pain_map.json",
        {
            "niche": "test",
            "core_question": "How do I do X?",
            "current_workarounds": [],
        },
    )
    report = check_run(run_dir)
    g2 = next(g for g in report.gates if g.gate_id == "gate_2_pain")
    assert not g2.passed
    assert len(g2.issues) == 2


def test_gate_3_fails_under_threshold_or_pivot_decision(tmp_path: Path) -> None:
    run_dir = tmp_path / "run_g3"
    write_json(run_dir / "run_config.json", {"mode": "validate", "niche": "test", "min_score": 18})
    write_json(
        run_dir / "opportunity_score.json",
        {
            "niche": "test",
            "scores": {
                "spending_clarity": 3,
                "information_gap": 3,
                "urgency": 3,
                "create_feasibility": 3,
                "ai_multiplier": 3,
            },
            "total": 15,
            "decision": "PIVOT",
        },
    )
    report = check_run(run_dir)
    g3 = next(g for g in report.gates if g.gate_id == "gate_3_score")
    assert not g3.passed


def test_gate_4_detects_missing_artifact_file_on_disk(tmp_path: Path) -> None:
    run_dir = tmp_path / "run_g4"
    _create_full_passing_run(run_dir)
    (run_dir / "artifacts" / "tracker.csv").unlink()

    report = check_run(run_dir)
    g4 = next(g for g in report.gates if g.gate_id == "gate_4_artifacts")
    assert not g4.passed
    assert any("tracker.csv" in issue for issue in g4.issues)


def test_existing_bootstrap_discovery_run_passes() -> None:
    bootstrap = Path(__file__).resolve().parents[1] / "runs" / "2026-03-06_kpf-discovery-bootstrap"
    report = check_run(bootstrap)
    assert report.passed
    assert report.mode == "discover"


def test_gate_5_flags_placeholders_and_unverified_social_proof(tmp_path: Path) -> None:
    run_dir = tmp_path / "run_g5_hygiene"
    _create_full_passing_run(run_dir)
    write_text(
        run_dir / "launch_assets" / "sales_page.md",
        "# Sales Page\nPro (most popular)\nContact [support@]\n",
    )

    non_strict = check_run(run_dir, strict=False)
    g5 = next(g for g in non_strict.gates if g.gate_id == "gate_5_launch")
    assert g5.passed
    assert any("[support@]" in w for w in g5.warnings)
    assert any("most popular" in w for w in g5.warnings)

    strict = check_run(run_dir, strict=True)
    g5_strict = next(g for g in strict.gates if g.gate_id == "gate_5_launch")
    assert not g5_strict.passed
    assert any("[support@]" in i for i in g5_strict.issues)


def test_empty_scaffolded_launch_dir_does_not_trigger_gate_5(tmp_path: Path) -> None:
    run_dir = tmp_path / "run_discover_init"
    (run_dir / "artifacts").mkdir(parents=True)
    (run_dir / "launch_assets").mkdir(parents=True)
    write_json(run_dir / "run_config.json", {"mode": "discover"})
    write_json(
        run_dir / "discovery_report.json",
        {"niche": "test", "key_insights": ["Insight"]},
    )

    report = check_run(run_dir, strict=True)
    assert report.passed
    assert report.gates == []


