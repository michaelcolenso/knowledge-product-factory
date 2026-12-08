# CLAUDE.md

Guidance for AI coding agents working in `knowledge-product-factory`.

## Architecture: Single Unified Agentic-First System

KPF uses **one** architecture:
- **You (the AI agent)** execute the 16-phase workflow in [WORKFLOW.md](WORKFLOW.md) using your live web search, browsing, reasoning, and file tools, following the contracts in [SCHEMAS.md](SCHEMAS.md).
- **The `kpf` Python CLI (`kpf/`)** is a deterministic harness for scaffolding runs, validating artifact JSON against Pydantic v2 schemas, enforcing all 5 gates mathematically, updating cross-run memory, and exporting buyer-ready deliverables (ZIP, print-ready HTML, compiled Markdown).

There are no mock LLM agents or hardcoded niche stubs in `kpf/`.

## Common Commands

Python 3.12+ required:

```bash
pip install -e ".[dev]"
```

KPF CLI (`kpf`):

```bash
kpf init validate --niche "therapist insurance credentialing" --audience "private practice therapists"
kpf init full --niche "DIY IEP advocacy for parents" --with-personalization
kpf check runs/<run_id>               # validate all JSON schemas + Gates 1–5
kpf check runs/<run_id> --strict      # also require http(s):// URLs on spending signals & pain quotes
kpf check runs/<run_id> --json        # machine-readable check output
kpf inspect runs/<run_id>             # 16-phase progress table + file listing
kpf review runs/<run_id>              # executive review (score breakdown + live gate verification)
kpf export runs/<run_id> --format zip # buyer-ready ZIP bundle (HTML + MD playbook + artifacts)
kpf export runs/<run_id> --format html
kpf export runs/<run_id> --format md
kpf memory show                       # inspect persistent memory store
kpf memory update runs/<run_id>       # deduplicated memory update from scored/completed run
kpf schemas                           # list canonical schemas
kpf schemas --name opportunity_score  # print JSON Schema from Pydantic model
```

Code quality & tests:

```bash
ruff check .
mypy kpf
pytest
```

## Key Implementation Details

- **Schemas (`kpf/schemas/`):** 15 Pydantic v2 models registered in `kpf/schemas/__init__.py::ARTIFACT_SCHEMAS`. `OpportunityScore` enforces the 5-dimension `/25` rubric (`sum(scores) == total`).
- **Gates (`kpf/gates.py`):** Deterministic evaluator for all 5 gates (`gate_1_spending`, `gate_2_pain`, `gate_3_score`, `gate_4_artifacts`, `gate_5_launch`). Resolves both `launch_assets/` and `launch/` directories and verifies referenced artifact files actually exist and are non-empty on disk.
- **Exporter (`kpf/exporter.py`):** Uses `markdown` and Jinja2 (`kpf/templates/product_print.html.j2`) to build real print-to-PDF HTML, compiled Markdown, and ZIP buyer bundles.
- **Storage (`kpf/storage/`):** `run_store.py` upserts into `<runs_dir>/index.json`; `memory_store.py` deduplicates by `run_id`/`pattern` and only writes to `winning_niches.json`/`failed_niches.json` when a score or decision exists.
- **Settings (`kpf/settings.py`):** Loads `.env` via `python-dotenv` and reads env overrides dynamically via `get_settings()` (`KPF_RUNS_DIR`, `KPF_MEMORY_DIR`, `KPF_MIN_SPENDING_SIGNALS`, `KPF_MIN_QUANTIFIED_SIGNALS`, `KPF_MIN_SUPPORT_ARTIFACTS`, `KPF_MIN_SCORE`).
- **Tests (`tests/`):** Fully isolated using `tmp_path` — running `pytest` must never modify tracked files in `runs/` or `kpf/memory/`.
- **Branch hygiene for product runs:** Keep large generated product runs under `runs/` on a dedicated branch (or external output repo) rather than cluttering `main`.
