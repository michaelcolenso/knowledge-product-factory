from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path
from typing import Annotated

import typer
from rich.table import Table

from kpf.gates import check_run
from kpf.logger import console

app = typer.Typer(help="Validate run schemas and enforce KPF gates")


@app.command("check")
def check_command(
    run_path: Annotated[Path, typer.Argument(exists=True, file_okay=False, dir_okay=True)],
    strict: bool = typer.Option(
        False,
        "--strict",
        help="Require URL citations on all spending signals and sourced quotes on pain map",
    ),
    as_json: bool = typer.Option(False, "--json", help="Emit machine-readable JSON report"),
) -> None:
    """Validate all JSON artifacts in RUN_PATH and evaluate all applicable KPF gates."""
    report = check_run(run_path, strict=strict)

    if as_json:
        payload = {
            "run_dir": str(report.run_dir),
            "mode": report.mode,
            "passed": report.passed,
            "schemas": [asdict(s) for s in report.schemas],
            "gates": [asdict(g) for g in report.gates],
        }
        typer.echo(json.dumps(payload, indent=2))
        if not report.passed:
            raise typer.Exit(code=1)
        return

    console.print(f"[bold]KPF Check:[/bold] {report.run_dir} (mode={report.mode})")

    schema_table = Table(title="Schema Validation")
    schema_table.add_column("Artifact", style="cyan")
    schema_table.add_column("Status")
    schema_table.add_column("Details")

    for s in report.schemas:
        status = "[green]PASS[/green]" if s.valid else "[red]FAIL[/red]"
        details = "OK" if s.valid else "; ".join(s.errors)
        schema_table.add_row(s.file_name, status, details)
    console.print(schema_table)

    if report.gates:
        gate_table = Table(title="Gate Evaluation")
        gate_table.add_column("Gate", style="cyan")
        gate_table.add_column("Decision")
        gate_table.add_column("Evidence")
        gate_table.add_column("Issues / Warnings")

        for g in report.gates:
            decision = "[green]PASS[/green]" if g.passed else "[red]FAIL[/red]"
            notes = list(g.issues) + [f"[yellow]WARN: {w}[/yellow]" for w in g.warnings]
            gate_table.add_row(g.name, decision, g.evidence, "\n".join(notes) or "—")
        console.print(gate_table)

    if report.passed:
        console.print("[bold green]ALL CHECKS PASSED[/bold green]")
    else:
        console.print("[bold red]CHECKS FAILED[/bold red]")
        raise typer.Exit(code=1)
