from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer

from kpf.exporter import export_html, export_markdown, export_zip
from kpf.logger import console

app = typer.Typer(help="Export buyer-ready deliverables from a KPF run")


@app.command("export")
def export_run(
    run_path: Annotated[Path, typer.Argument(exists=True, file_okay=False, dir_okay=True)],
    fmt: str = typer.Option(
        "zip",
        "--format",
        "-f",
        help="Export format: zip | html | md",
    ),
    tier: Annotated[
        str | None,
        typer.Option("--tier", "-t", help="Optional package tier name (e.g., basic, pro)"),
    ] = None,
    output: Annotated[
        Path | None,
        typer.Option("--output", "-o", help="Custom output file path"),
    ] = None,
    include_launch: bool = typer.Option(
        False,
        "--include-launch",
        help="Include launch_assets/ inside ZIP export",
    ),
    include_manifest: bool = typer.Option(
        False,
        "--include-manifest",
        help="Include internal package_manifest.json in ZIP (debug only; omitted by default)",
    ),
) -> None:
    """Build a buyer-ready ZIP bundle, print-ready HTML playbook, or compiled Markdown file."""
    fmt_lower = fmt.lower()
    try:
        if fmt_lower == "zip":
            out = export_zip(
                run_path,
                output,
                tier=tier,
                include_launch=include_launch,
                include_manifest=include_manifest,
            )
        elif fmt_lower == "html":
            out = export_html(run_path, output, tier=tier)
        elif fmt_lower in {"md", "markdown"}:
            out = export_markdown(run_path, output, tier=tier)
        else:
            console.print(f"[red]Unsupported format '{fmt}'. Use zip, html, or md.[/red]")
            raise typer.Exit(code=2)
    except (FileNotFoundError, ValueError) as exc:
        console.print(f"[red]{exc}[/red]")
        raise typer.Exit(code=1) from exc

    console.print(f"[green]Exported {fmt_lower.upper()}:[/green] {out}")
