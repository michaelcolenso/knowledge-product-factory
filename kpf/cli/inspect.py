from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer
from rich.table import Table

from kpf.gates import summarize_run_artifacts
from kpf.logger import console

app = typer.Typer(help="Inspect run progress and artifacts")


@app.command("inspect")
def inspect_run(
    run_path: Annotated[Path, typer.Argument(exists=True, file_okay=False, dir_okay=True)],
) -> None:
    """Display phase progress and all files inside RUN_PATH."""
    phases = summarize_run_artifacts(run_path)

    table = Table(title=f"Run Progress: {run_path.name}")
    table.add_column("Phase", style="cyan")
    table.add_column("Status")

    completed = 0
    for phase_key, present in phases.items():
        if present:
            completed += 1
        label = phase_key.replace("_", " ").title()
        status = "[green]DONE[/green]" if present else "[dim]pending[/dim]"
        table.add_row(label, status)

    console.print(table)
    console.print(f"[bold]Phases with artifacts:[/bold] {completed}/{len(phases)}")

    files = sorted(f for f in run_path.rglob("*") if f.is_file())
    console.print(f"[bold]Files ({len(files)}):[/bold]")
    for f in files:
        console.print(f"  - {f.relative_to(run_path).as_posix()}")
