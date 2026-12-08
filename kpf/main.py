from __future__ import annotations

import typer

from kpf.cli.check import app as check_app
from kpf.cli.export import app as export_app
from kpf.cli.init import app as init_app
from kpf.cli.inspect import app as inspect_app
from kpf.cli.memory import app as memory_app
from kpf.cli.review import app as review_app
from kpf.cli.schemas import app as schemas_app

app = typer.Typer(
    help="Knowledge Product Factory (KPF) — Agentic workflow scaffolder, validator, and packager",
    no_args_is_help=True,
)
app.add_typer(init_app)
app.add_typer(check_app)
app.add_typer(inspect_app)
app.add_typer(review_app)
app.add_typer(export_app)
app.add_typer(memory_app, name="memory")
app.add_typer(schemas_app)


if __name__ == "__main__":
    app()
