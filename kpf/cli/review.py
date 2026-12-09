from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer
from rich.panel import Panel
from rich.table import Table

from kpf.gates import check_run
from kpf.logger import console
from kpf.schemas import OpportunityScore, ProductBrief, RunConfig, ValidationReport
from kpf.utils.json_io import read_json

app = typer.Typer(help="Review an executive summary of a KPF run")


@app.command("review")
def review_run(
    run_path: Annotated[Path, typer.Argument(exists=True, file_okay=False, dir_okay=True)],
) -> None:
    """Render an executive review of RUN_PATH including scores, gates, and readiness."""
    niche = run_path.name
    mode = "unknown"
    if (run_path / "run_config.json").exists():
        cfg = RunConfig.model_validate(read_json(run_path / "run_config.json"))
        niche = cfg.niche or run_path.name
        mode = cfg.mode

    lines = [
        f"[bold]Run:[/bold] {run_path.name}",
        f"[bold]Mode:[/bold] {mode}",
        f"[bold]Niche:[/bold] {niche}",
    ]

    if (run_path / "product_brief.json").exists():
        brief = ProductBrief.model_validate(read_json(run_path / "product_brief.json"))
        lines.append(
            f"[bold]Product:[/bold] {brief.opportunity_name} "
            f"(${brief.price:g}, {brief.format})"
        )
        lines.append(f"[bold]Promise:[/bold] {brief.core_promise}")

    console.print(Panel("\n".join(lines), title="KPF Run Review", border_style="blue"))

    if (run_path / "opportunity_score.json").exists():
        score = OpportunityScore.model_validate(read_json(run_path / "opportunity_score.json"))
        score_table = Table(title=f"Opportunity Score: {score.total}/25 ({score.decision})")
        score_table.add_column("Dimension", style="cyan")
        score_table.add_column("Score", justify="right")
        score_table.add_column("Justification")
        for dim, val in score.scores.model_dump().items():
            score_table.add_row(dim, f"{val}/5", score.justification.get(dim, "—"))
        console.print(score_table)

    report = check_run(run_path)
    if report.gates:
        gate_table = Table(title="Live Gate Verification")
        gate_table.add_column("Gate", style="cyan")
        gate_table.add_column("Status")
        gate_table.add_column("Evidence")
        for g in report.gates:
            status = "[green]PASS[/green]" if g.passed else "[red]FAIL[/red]"
            gate_table.add_row(g.name, status, g.evidence)
        console.print(gate_table)

    if (run_path / "validation_report.json").exists():
        vr = ValidationReport.model_validate(read_json(run_path / "validation_report.json"))
        console.print(
            f"[bold]Validation Report:[/bold] status={vr.status}, "
            f"recommendation={vr.recommendation or 'N/A'}"
        )
        if vr.issues:
            console.print("[yellow]Recorded issues:[/yellow]")
            for issue in vr.issues:
                console.print(f"  - {issue}")
