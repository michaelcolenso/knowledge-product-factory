from __future__ import annotations

from pathlib import Path
from typing import Annotated, cast

import typer

from kpf.exporter import render_process_state
from kpf.logger import console
from kpf.paths import create_run_dir
from kpf.schemas.run_config import RunConfig, RunConstraints, RunMode
from kpf.storage.run_store import upsert_run_record
from kpf.utils.dates import now_iso
from kpf.utils.files import write_text
from kpf.utils.json_io import write_json

VALID_MODES: tuple[str, ...] = ("discover", "validate", "build", "launch", "full")

app = typer.Typer(help="Initialize a new KPF run directory")


@app.command("init")
def init_run(
    mode: str = typer.Argument(
        "validate",
        help="Execution mode: discover | validate | build | launch | full",
    ),
    niche: str | None = typer.Option(None, "--niche", "-n", help="Target niche"),
    audience: str | None = typer.Option(None, "--audience", "-a", help="Target audience"),
    max_weeks: int = typer.Option(3, "--max-weeks", min=1, max=8),
    price_floor: int = typer.Option(79, "--price-floor", min=1),
    price_ceiling: int = typer.Option(199, "--price-ceiling", min=1),
    min_score: int = typer.Option(18, "--min-score", min=5, max=25),
    with_personalization: bool = typer.Option(False, "--with-personalization"),
    runs_dir: Annotated[
        Path | None,
        typer.Option("--runs-dir", help="Override runs directory"),
    ] = None,
) -> None:
    """Scaffold a new KPF run directory with run_config.json and process_state.md."""
    if mode not in VALID_MODES:
        console.print(f"[red]Invalid mode '{mode}'. Choose from: {', '.join(VALID_MODES)}[/red]")
        raise typer.Exit(code=2)

    if mode != "discover" and not niche:
        console.print(f"[red]Mode '{mode}' requires --niche.[/red]")
        raise typer.Exit(code=2)

    run_dir = create_run_dir(mode, niche, runs_dir=runs_dir)
    (run_dir / "artifacts").mkdir(exist_ok=True)
    (run_dir / "launch_assets").mkdir(exist_ok=True)

    config = RunConfig(
        run_id=run_dir.name,
        mode=cast(RunMode, mode),
        niche=niche,
        target_audience=audience,
        constraints=RunConstraints(
            max_creation_weeks=max_weeks,
            price_floor=price_floor,
            price_ceiling=price_ceiling,
        ),
        min_score=min_score,
        with_personalization=with_personalization,
        created_at=now_iso(),
    )

    write_json(run_dir / "run_config.json", config.model_dump(mode="json"))
    state_md = render_process_state(
        run_id=run_dir.name,
        mode=mode,
        niche=niche or "(discover)",
        target_audience=audience or "(to be defined)",
        max_weeks=max_weeks,
        price_floor=price_floor,
        price_ceiling=price_ceiling,
    )
    write_text(run_dir / "process_state.md", state_md)
    upsert_run_record(run_dir, config, status="initialized", runs_dir=runs_dir)

    console.print(f"[green]Initialized KPF run:[/green] {run_dir}")
