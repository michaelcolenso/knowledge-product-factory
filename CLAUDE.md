# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Has Two Parallel Implementations

This is intentional — both target the same domain (researching, validating, and producing knowledge products) but are not interchangeable. Identify which one a task touches before editing.

1. **Software KPF** — the `kpf/` Python package: a Typer CLI plus a deterministic multi-agent pipeline. Currently runs against `MockAdapter`, so end-to-end runs produce realistic-shaped artifacts but synthetic content. Real adapters (`openai_adapter.py`, `anthropic_adapter.py`, `gemini_adapter.py`) exist as stubs and are not wired into `BaseAgent` (which hard-codes `MockAdapter`).
2. **Agentic KPF** — the top-level `AGENTIC_*.md`, `START_HERE.md`, `PROMPTS.md`, `TEMPLATE_LIBRARY.md`, `SAMPLE_RUN_WALKTHROUGH.md`, `QUICK_REFERENCE_CARD.md`, `AGENT_IMPLEMENTATION_GUIDE.md`. These describe a 16-phase workflow meant to be executed by an LLM agent using its own tools (web search, file write, reasoning) — there is no code that runs them. Edits here are documentation/process changes, not code changes.

`AGENTIC_README.md` calls `kpf/` "the original software implementation (reference only)". Treat the two tracks as independent unless a task explicitly bridges them.

## Common Commands

Python 3.12+ required. Install with extras:

```bash
pip install -e ".[dev]"                       # tests + ruff + mypy
pip install -e ".[dev,openai,anthropic,gemini]"  # plus model SDKs
```

CLI (registered as `kpf` via `[project.scripts]`):

```bash
kpf run discover --max-weeks 3
kpf run validate --niche "therapist insurance credentialing" --min-score 18
kpf run build --brief briefs/some_brief.json --with-personalization
kpf run launch --product products/foo --niche foo
kpf run full --niche "therapist insurance credentialing" --with-personalization
kpf review <run_path>                         # prints validation_report.json
kpf inspect <run_path>                        # lists files in a run
kpf export <run_path> --format pdf            # writes a stub export file
```

All `run` subcommands accept `--model mock|openai|anthropic|gemini`, but only `mock` is functional today.

Tests / lint / types:

```bash
pytest                                        # full suite (tests/ on path via conftest.py)
pytest tests/test_orchestrator.py             # one file
pytest tests/test_gates.py::test_score_gate_fails_under_threshold  # one test
ruff check .
mypy kpf
```

## Architecture

### Pipeline shape (`kpf/orchestrator/engine.py`)

`run_pipeline(RunConfig)` is the single entry point. It:
1. Calls `initialize_state` → creates `runs/<UTC-timestamp>_<niche-slug>/`, writes `run_config.json`, returns an `OrchestratorState`.
2. Runs agents in a fixed order, branching on `config.mode` (`discover` | `validate` | `build` | `launch` | `full`). Each mode is a *prefix* of `full` and exits early with `append_run_record(state)`.
3. After designated agents, calls `enforce_gate(name, state)` which raises `GateFailure` if the gate's invariant fails. Gates are checked at: `spending`, `pain`, `score`, `validation`.

Mode → stops after:
- `discover` → discovery
- `validate` → scoring (after gates 1–3)
- `build` → validation (after gate 4)
- `launch` / `full` → retrospective

### Agent contract (`kpf/agents/base.py`)

Every agent subclasses `BaseAgent`, sets `name = "<phase>"`, and implements `run(state) -> state`. Conventions enforced by existing agents:
- Read upstream data via `state.require("<key>")` (raises if missing — this is how missing dependencies surface).
- Write a Pydantic model into `state.data["<key>"]` and persist its `model_dump()` to `state.run_dir / "<key>.json"` via `kpf.utils.json_io.write_json`.
- Call `state.register_artifact("<key>", path)` so the run index records it.
- Prompts live in `kpf/prompts/<agent_name>/*.md` and are loaded via `self._load_prompt(name)`.
- `parse_with_repair(raw, schema)` does a one-shot validator pass through the adapter when JSON validation fails.

`BaseAgent.__init__` instantiates `MockAdapter()` directly. To wire a real provider you must change this (or inject the adapter) — there is currently no factory keyed on `RunConfig.model_provider`, despite the CLI accepting `--model`.

### Routing & registration

Adding a new phase requires three coordinated edits:
1. New agent class in `kpf/agents/`.
2. Entry in `kpf/orchestrator/router.py::get_agent` (a flat dict — no auto-discovery).
3. An explicit `_run("name", state)` call in `engine.run_pipeline` at the right mode branch (and a gate in `gates.py` if it needs one).

### Schemas (`kpf/schemas/`)

Pydantic v2 models. Each agent's output has a dedicated schema file. Filenames mirror artifact JSON filenames written into the run dir (e.g. `spending_signal.py` → `spending_signals.json`). Tests in `test_schemas.py` and `test_orchestrator.py` assert these files appear after a `full` run — keep that list in sync when changing artifacts.

### State, paths, settings

- `OrchestratorState` (`kpf/orchestrator/state.py`) is a plain dataclass with `data`, `artifacts`, `gate_results`. There is no persistence between runs other than `runs/index.json` (appended by `kpf/storage/run_store.py`) and JSON files in `kpf/memory/`.
- `kpf/paths.py::create_run_dir` slugifies the niche and stamps UTC time. Slug is truncated to 40 chars.
- `kpf/settings.py` is the only place env vars are read. Overrides: `KPF_MODEL_PROVIDER`, `KPF_RUNS_DIR`, `KPF_MIN_SPENDING_SIGNALS`, `KPF_MIN_PAIN_POINTS`, `KPF_MIN_SCORE`, etc. (see `.env.example`). Gates read thresholds from `settings`, except the score gate which reads `state.config.min_score` (CLI flag) — don't unify these without checking callers.

### Templates

`kpf/templates/*.j2` are Jinja2 templates rendered by the packaging/launch agents into the run dir (e.g. `runs/.../launch/sales_page.md`).

## Working Notes

- The `MockAdapter` (`kpf/models/mock_adapter.py`) returns canned JSON keyed off substrings in the prompt (e.g. `"discovery"` → a fixed niche). Tests rely on this; changing it will break `test_orchestrator.py`.
- `runs/index.json` is appended on every successful run. Tests don't clean it up — expect it to grow during local dev.
- The `briefs/` and `products/` directories are empty placeholders referenced by `kpf run build --brief` and `kpf run launch --product`.
- When editing Agentic-track docs, `DOCUMENTATION_INDEX.md` is the canonical map of which doc covers what; update it if you add/rename a top-level markdown file.
