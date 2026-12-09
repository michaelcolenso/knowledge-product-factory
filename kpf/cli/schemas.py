from __future__ import annotations

import json
from pathlib import Path
from typing import Annotated

import typer

from kpf.logger import console
from kpf.schemas import ARTIFACT_SCHEMAS
from kpf.utils.json_io import write_json

app = typer.Typer(help="Emit canonical JSON Schemas from KPF Pydantic models")


@app.command("schemas")
def emit_schemas(
    name: str | None = typer.Option(
        None,
        "--name",
        "-n",
        help="Artifact filename (e.g., opportunity_score.json) to print a single JSON Schema",
    ),
    out: Annotated[
        Path | None,
        typer.Option("--out", "-o", help="Write all JSON Schema files into a directory"),
    ] = None,
) -> None:
    """Print or export machine-readable JSON Schemas derived directly from kpf/schemas/."""
    if name is not None:
        key = name if name.endswith(".json") else f"{name}.json"
        if key not in ARTIFACT_SCHEMAS:
            console.print(
                f"[red]Unknown artifact '{name}'. Available: {', '.join(ARTIFACT_SCHEMAS)}[/red]"
            )
            raise typer.Exit(code=2)
        typer.echo(json.dumps(ARTIFACT_SCHEMAS[key].model_json_schema(), indent=2))
        return

    if out is not None:
        out.mkdir(parents=True, exist_ok=True)
        for filename, model_cls in ARTIFACT_SCHEMAS.items():
            schema_file = out / filename.replace(".json", ".schema.json")
            write_json(schema_file, model_cls.model_json_schema())
        console.print(f"[green]Wrote {len(ARTIFACT_SCHEMAS)} JSON Schemas to {out}[/green]")
        return

    for filename, model_cls in ARTIFACT_SCHEMAS.items():
        console.print(f"- [cyan]{filename}[/cyan] ({model_cls.__name__})")
