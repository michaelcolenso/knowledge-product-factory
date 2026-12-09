from __future__ import annotations

import json
import zipfile
from pathlib import Path

from typer.testing import CliRunner

from kpf.main import app
from kpf.storage.memory_store import load_memory, update_memory_from_run
from kpf.utils.files import write_text
from kpf.utils.json_io import read_json, write_json

runner = CliRunner()


def test_cli_init_inspect_and_index_isolated(tmp_path: Path) -> None:
    runs_dir = tmp_path / "runs"
    result = runner.invoke(
        app,
        [
            "init",
            "validate",
            "--niche",
            "Therapist Insurance Credentialing",
            "--audience",
            "Private practice therapists",
            "--runs-dir",
            str(runs_dir),
        ],
    )
    assert result.exit_code == 0, result.output

    created = [p for p in runs_dir.iterdir() if p.is_dir()]
    assert len(created) == 1
    run_dir = created[0]
    assert (run_dir / "run_config.json").is_file()
    assert (run_dir / "process_state.md").is_file()
    assert (runs_dir / "index.json").is_file()

    index = read_json(runs_dir / "index.json")
    assert len(index) == 1
    assert index[0]["run_id"] == run_dir.name

    inspect_res = runner.invoke(app, ["inspect", str(run_dir)])
    assert inspect_res.exit_code == 0
    assert "run_config.json" in inspect_res.output


def test_cli_export_zip_html_and_markdown(tmp_path: Path) -> None:
    run_dir = tmp_path / "run_export"
    write_json(
        run_dir / "product_brief.json",
        {
            "opportunity_name": "Credentialing Playbook",
            "target_user": "Therapists",
            "format": "playbook",
            "core_promise": "Submit clean applications in 14 days",
            "price": 99,
            "price_justification": "Cheaper than $1,500 agencies",
            "differentiator": "End-to-end DIY",
            "deliverables": ["Playbook", "Checklist"],
            "distribution_channels": ["Gumroad"],
        },
    )
    write_text(run_dir / "draft_product.md", "# Credentialing Playbook\n\n## Step 1\nDo prep.\n")
    write_text(run_dir / "artifacts" / "checklist.md", "# Checklist\n- Item 1\n")
    write_text(run_dir / "launch_assets" / "sales_page.md", "# Sales Page\n")
    write_json(
        run_dir / "artifact_manifest.json",
        {
            "items": [
                {
                    "name": "Checklist",
                    "file_name": "artifacts/checklist.md",
                    "purpose": "Step verification",
                    "format": "markdown",
                }
            ]
        },
    )

    html_res = runner.invoke(app, ["export", str(run_dir), "--format", "html"])
    assert html_res.exit_code == 0, html_res.output
    html_file = run_dir / "exports" / "credentialing-playbook.html"
    assert html_file.is_file()
    html_text = html_file.read_text(encoding="utf-8")
    # Cover header shows title once; duplicate leading H1 stripped from body
    assert html_text.count("<h1>Credentialing Playbook</h1>") == 1

    md_res = runner.invoke(app, ["export", str(run_dir), "--format", "md"])
    assert md_res.exit_code == 0, md_res.output
    md_file = run_dir / "exports" / "credentialing-playbook.md"
    assert "artifacts/checklist.md" in md_file.read_text(encoding="utf-8")

    zip_res = runner.invoke(app, ["export", str(run_dir), "--format", "zip", "--include-launch"])
    assert zip_res.exit_code == 0, zip_res.output
    zip_file = run_dir / "exports" / "credentialing-playbook_bundle.zip"
    assert zip_file.is_file()
    with zipfile.ZipFile(zip_file) as zf:
        names = set(zf.namelist())
        assert "START_HERE.html" in names
        assert "README.md" in names
        assert "playbook/draft_product.md" in names
        assert "playbook/credentialing-playbook.html" in names
        assert "artifacts/checklist.md" in names
        assert "printable/checklist.html" in names
        assert "launch_assets/sales_page.md" in names
        # Internal manifest must NOT leak into buyer ZIP by default
        assert "package_manifest.json" not in names


def test_cli_export_tier_filtering_prevents_pro_leakage(tmp_path: Path) -> None:
    run_dir = tmp_path / "run_tiered"
    write_text(run_dir / "draft_product.md", "# Ops Playbook\n\n## Core\nContent.\n")
    write_text(run_dir / "artifacts" / "sop.md", "# SOP\nSteps.\n")
    write_text(run_dir / "artifacts" / "prompts.md", "# Pro Prompts\nPrompt 1.\n")
    write_json(
        run_dir / "artifact_manifest.json",
        {
            "items": [
                {
                    "name": "Core SOP",
                    "file_name": "artifacts/sop.md",
                    "purpose": "Standard process",
                    "format": "markdown",
                },
                {
                    "name": "Pro Prompts",
                    "file_name": "artifacts/prompts.md",
                    "purpose": "AI add-on",
                    "format": "markdown",
                },
            ]
        },
    )
    write_json(
        run_dir / "package_manifest.json",
        {
            "product_name": "Ops Playbook",
            "version": "1.0.0",
            "tiers": [
                {
                    "name": "Basic",
                    "tier": "basic",
                    "price_usd": 79,
                    "included_files": ["draft_product.md", "artifacts/sop.md"],
                },
                {
                    "name": "Pro",
                    "tier": "pro",
                    "price_usd": 99,
                    "included_files": [
                        "draft_product.md",
                        "artifacts/sop.md",
                        "artifacts/prompts.md",
                    ],
                },
            ],
        },
    )

    basic_res = runner.invoke(app, ["export", str(run_dir), "--format", "zip", "--tier", "basic"])
    assert basic_res.exit_code == 0, basic_res.output
    basic_zip = run_dir / "exports" / "ops-playbook-basic_bundle.zip"
    with zipfile.ZipFile(basic_zip) as zf:
        names = set(zf.namelist())
        assert "artifacts/sop.md" in names
        assert "artifacts/prompts.md" not in names
        assert "printable/prompts.html" not in names
        assert "prompts.md" not in zf.read("START_HERE.html").decode("utf-8")
        assert "prompts.md" not in zf.read("playbook/ops-playbook.html").decode("utf-8")


def test_slugify_trims_at_word_boundary() -> None:
    from kpf.utils.slug import slugify

    assert (
        slugify("The IEP Meeting Playbook: Walk In Prepared, Walk Out Ready", max_length=40)
        == "the-iep-meeting-playbook-walk-in"
    )


def test_memory_update_deduplicates_and_ignores_unscored_launch_runs(tmp_path: Path) -> None:
    memory_dir = tmp_path / "memory"

    # 1. Launch-only run with no score must NOT be logged to failed_niches.json
    launch_run = tmp_path / "2026-05-05_launch-only"
    write_json(launch_run / "run_config.json", {"mode": "launch", "niche": "existing product"})
    update_memory_from_run(launch_run, memory_dir=memory_dir)
    mem = load_memory(memory_dir)
    assert mem["winning_niches.json"] == []
    assert mem["failed_niches.json"] == []

    # 2. Winning run updates winning_niches, format_performance, search_patterns and deduplicates
    win_run = tmp_path / "2026-05-05_winner"
    write_json(win_run / "run_config.json", {"run_id": "run-win-1", "mode": "full", "niche": "IEP"})
    write_json(
        win_run / "opportunity_score.json",
        {
            "niche": "IEP",
            "scores": {
                "spending_clarity": 5,
                "information_gap": 5,
                "urgency": 4,
                "create_feasibility": 5,
                "ai_multiplier": 4,
            },
            "total": 23,
            "decision": "CREATE",
        },
    )
    write_json(
        win_run / "product_brief.json",
        {
            "opportunity_name": "IEP Playbook",
            "target_user": "Parents",
            "format": "playbook",
            "core_promise": "Prepared meetings",
            "price": 99,
            "price_justification": "Value",
            "differentiator": "Scripts",
            "deliverables": ["Playbook"],
            "distribution_channels": ["Gumroad"],
        },
    )
    write_json(
        win_run / "postmortem.json",
        {
            "run_id": "run-win-1",
            "completion_date": "2026-05-05",
            "niche": "IEP",
            "mode": "full",
            "final_status": "SUCCESS",
            "opportunity_score": 23,
            "decision": "CREATE",
            "memory_updates": {"search_patterns": ["[niche] advocate cost per hour"]},
        },
    )

    update_memory_from_run(win_run, memory_dir=memory_dir)
    update_memory_from_run(win_run, memory_dir=memory_dir)  # idempotent upsert
    mem = load_memory(memory_dir)
    assert len(mem["winning_niches.json"]) == 1
    assert len(mem["format_performance.json"]) == 1
    assert len(mem["search_patterns.json"]) == 1
    assert mem["failed_niches.json"] == []


def test_cli_schemas_command(tmp_path: Path) -> None:
    res_one = runner.invoke(app, ["schemas", "--name", "opportunity_score"])
    assert res_one.exit_code == 0
    parsed = json.loads(res_one.output)
    assert parsed["title"] == "OpportunityScore"

    out_dir = tmp_path / "schemas_out"
    res_all = runner.invoke(app, ["schemas", "--out", str(out_dir)])
    assert res_all.exit_code == 0
    assert len(list(out_dir.glob("*.schema.json"))) == 15
