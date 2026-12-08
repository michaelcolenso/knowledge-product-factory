# Knowledge Product Factory (KPF)

An **agentic-first** workflow for researching, validating, building, and packaging digital knowledge products—backed by a deterministic Python CLI (`kpf`) for run scaffolding, schema validation, 5-gate enforcement, cross-run memory, and buyer-ready exports.

## Architecture

KPF splits responsibilities cleanly between **judgment** and **verification**:

| Layer | Owner | Responsibility |
|---|---|---|
| **Research, Writing & Judgment** | AI Agent (Claude Code, Codex, etc.) | Live web search, competitor analysis, drafting playbooks, templates, and launch copy following [WORKFLOW.md](WORKFLOW.md). |
| **Enforcement & Packaging** | `kpf` CLI ([`kpf/`](kpf/)) | Run scaffolding (`kpf init`), Pydantic schema validation & 5-gate enforcement (`kpf check`), cross-run memory updates (`kpf memory`), and buyer deliverables (`kpf export`). |

## Installation

Python 3.12+ required:

```bash
pip install -e ".[dev]"
```

## Quickstart

```bash
# 1. Scaffold a new run directory
kpf init validate --niche "therapist insurance credentialing" --audience "private practice therapists"

# 2. Execute research & writing phases per WORKFLOW.md, saving artifacts into runs/<run_id>/

# 3. Deterministically validate all JSON schemas and enforce Gates 1–5
kpf check runs/<run_id> --strict

# 4. Inspect phase progress or print an executive review
kpf inspect runs/<run_id>
kpf review runs/<run_id>

# 5. Export buyer-ready deliverables (ZIP bundle, print-to-PDF HTML, or compiled Markdown)
kpf export runs/<run_id> --format zip
kpf export runs/<run_id> --format html

# 6. Persist learnings to kpf/memory/
kpf memory update runs/<run_id>
kpf memory show

# 7. Emit machine-readable JSON Schemas from Pydantic models
kpf schemas --name opportunity_score.json
```

## Documentation Map

| File | Purpose |
|---|---|
| [WORKFLOW.md](WORKFLOW.md) | Canonical 16-phase workflow, 5 modes, 5 gates, `/25` scoring rubric, search templates, and safety guidelines |
| [SCHEMAS.md](SCHEMAS.md) | Artifact JSON contracts and copy-paste Markdown/CSV templates (synced with `kpf/schemas/`) |
| [CLAUDE.md](CLAUDE.md) | Concise operating instructions and dev commands for AI coding agents |

## Repository Structure

```text
.
├── README.md                  # Project overview & quickstart
├── WORKFLOW.md                # Canonical 16-phase Agentic KPF workflow
├── SCHEMAS.md                 # Artifact schemas & launch copy templates
├── CLAUDE.md                  # AI coding agent instructions
├── pyproject.toml             # Package & tooling config
├── .env.example               # Configurable paths & gate thresholds
├── kpf/
│   ├── main.py                # Typer CLI entry point
│   ├── gates.py               # Schema validation + 5-gate enforcement engine
│   ├── exporter.py            # ZIP, print-ready HTML, and Markdown exporters
│   ├── settings.py            # .env loader and dynamic settings
│   ├── paths.py               # Run directory creation and slugging
│   ├── cli/                   # CLI commands (init, check, inspect, review, export, memory, schemas)
│   ├── schemas/               # Pydantic v2 models for all 15 JSON artifacts
│   ├── storage/               # Run index and deduplicated memory store
│   ├── templates/             # Jinja2 templates (process_state.md, product_print.html)
│   └── memory/                # Cross-run learning store (winning/failed niches, patterns, formats)
├── runs/                      # Run artifacts (recommended: keep production runs on a separate branch)
└── tests/                     # Isolated pytest suite
```

## Development Checks

```bash
ruff check .
mypy kpf
pytest
```
