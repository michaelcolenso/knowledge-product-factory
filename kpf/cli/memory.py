from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer
from rich.table import Table

from kpf.logger import console
from kpf.storage.memory_store import load_memory, update_memory_from_run

app = typer.Typer(help="Manage cross-run KPF learning memory")


@app.command("show")
def show_memory(
    memory_dir: Annotated[
        Path | None,
        typer.Option("--memory-dir", help="Override memory directory"),
    ] = None,
) -> None:
    """Show counts and entries across KPF persistent memory files."""
    data = load_memory(memory_dir)
    table = Table(title="KPF Memory Store")
    table.add_column("File", style="cyan")
    table.add_column("Entries", justify="right")
    table.add_column("Highlights")

    for filename, entries in data.items():
        highlights = ", ".join(
            str(item.get("niche") or item.get("pattern") or item.get("format") or "entry")
            for item in entries[-3:]
            if isinstance(item, dict)
        )
        table.add_row(filename, str(len(entries)), highlights or "—")

    console.print(table)


@app.command("update")
def update_memory(
    run_path: Annotated[Path, typer.Argument(exists=True, file_okay=False, dir_okay=True)],
    memory_dir: Annotated[
        Path | None,
        typer.Option("--memory-dir", help="Override memory directory"),
    ] = None,
) -> None:
    """Update KPF memory files deterministically from a completed or scored run."""
    updated = update_memory_from_run(run_path, memory_dir=memory_dir)
    any_updated = False
    for filename, items in updated.items():
        if items:
            any_updated = True
            console.print(f"[green]Updated {filename}:[/green] {', '.join(items)}")
    if not any_updated:
        console.print("[yellow]No score, brief, or postmortem updates found in run.[/yellow]")
