# Agentic KPF Workflow

Single source of truth for executing the **Knowledge Product Factory (KPF)**. An AI agent with web search, browsing, and file tools runs the workflow; the [`kpf`](README.md) CLI enforces schemas, gates, memory updates, and exports.

## Core Principles

1. **Evidence > Opinion** — Every spending claim, pain quote, and competitor price must come from live web research with a source URL. Never fabricate quotes or prices.
2. **Gates Stop Bad Products Early** — Run `kpf check <run_dir> --strict` at every gate. If a gate fails, stop and report honestly rather than inflating scores.
3. **Save After Every Phase** — Persist artifacts to disk immediately as each phase finishes.
4. **Educational Framing for Regulated Domains** — For legal, medical, tax, or compliance niches, frame products as educational toolkits with explicit disclaimers, never professional advice.

---

## Execution Modes

| Mode | Stops After | Required Gates | Use When |
|---|---|---|---|
| `discover` | Phase 2 (`discovery_report.json`) | None | Exploring candidate niches before committing |
| `validate` | Phase 6 (`opportunity_score.json`) | Gates 1–3 | Proving demand, pain, and gap before writing |
| `build` | Phase 13 (`package_manifest.json`) | Gates 1–4 | Creating the playbook, artifacts, and package stack |
| `launch` | Phase 15 (`validation_report.json`) | Gates 4–5 | Writing sales/launch copy and running final QA |
| `full` | Phase 16 (`postmortem.json`) | Gates 1–5 | Complete end-to-end execution |

Start every run with:

```bash
kpf init <mode> --niche "<niche>" --audience "<target audience>"
```

---

## The 16 Phases

| # | Phase | Output File(s) | Gate |
|---|---|---|---|
| 1 | **Intake** | `run_config.json`, `process_state.md` | — |
| 2 | **Discovery** | `discovery_report.json` | — |
| 3 | **Spending Analysis** | `spending_signals.json` | **Gate 1** |
| 4 | **Pain Mapping** | `pain_map.json` | **Gate 2** |
| 5 | **Competitive Analysis** | `competitor_map.json` | — |
| 6 | **Opportunity Scoring** | `opportunity_score.json` | **Gate 3** |
| 7 | **Strategy** | `product_brief.json` | — |
| 8 | **Outline** | `outline.json` | — |
| 9 | **Synthesis** | `knowledge_base.json` | — |
| 10 | **Drafting** | `draft_product.md` | — |
| 11 | **Artifacts** | `artifact_manifest.json`, `artifacts/*` | — |
| 12 | **Personalization** *(opt.)* | `personalization_spec.json` | — |
| 13 | **Packaging** | `package_manifest.json` | **Gate 4** |
| 14 | **Launch Assets** | `launch_assets.json`, `launch_assets/*.md` | — |
| 15 | **Validation** | `validation_report.json` | **Gate 5** |
| 16 | **Retrospective** | `postmortem.json` + `kpf memory update` | — |

---

## Phase Playbook

### Phase 1 — Intake
Run `kpf init`. Reject overly broad niches (e.g., *"productivity"*) and narrow to a concrete buyer + bottleneck (e.g., *"therapist insurance credentialing"* or *"DIY IEP advocacy for parents"*). Default constraints: 3-week build ceiling, `$79–$199` price band.

### Phase 2 — Discovery
Search live communities, spending proof, and recurring frustration. In `discover` mode, compare 3–5 candidate niches and check for recent regulatory or market changes that could kill demand overnight.
- **Community queries:** `"[niche] reddit"`, `"[niche] forum"`, `"[niche] facebook group"`, `"[niche] community"`
- **Spending queries:** `"[niche] paid $"`, `"[niche] cost"`, `"[niche] price"`, `"[niche] worth it"`, `"hired [niche]"`
- **Pain queries:** `"how do I [niche]"`, `"[niche] frustrated"`, `"[niche] struggling"`, `"[niche] problem"`
- **Tip:** If `site:reddit.com` returns sparse results in your search tool, search niche blogs, advocacy orgs, Etsy/Gumroad listings, and specialist forums directly.

### Phase 3 — Spending Analysis (**Gate 1**)
Extract concrete quotes proving buyers already spend money or significant hours on this bottleneck. Look for **bimodal markets** (cheap `$5–$25` organizers at the bottom + expensive `$500–$5,000` services at the top with no `$79–$199` DIY toolkit in the middle).
- **Gate 1 PASS criteria:** `>= 3` spending signals, `>= 2` quantified (`amount_usd`, `amount_range`, or `time_cost`), with source URLs (`--strict` enforces URLs on every signal).
- **If FAIL:** Stop and report insufficient spending evidence.

### Phase 4 — Pain Mapping (**Gate 2**)
Distill the single recurring **core question** buyers ask, exact quotes in their own words, their **current workarounds**, and the **quantified cost** of inaction (`time_wasted` and/or `money_risked`).
- **Gate 2 PASS criteria:** Specific `core_question` + `>= 1` documented `current_workarounds` + quantified time or money cost.
- **If FAIL:** Stop and report that pain is too vague.

### Phase 5 — Competitive Analysis
Map direct and indirect alternatives across categories (`free`, `course`, `consultant`, `service`, `software`, `template`, `book`, `community`). Visit live sales pages when possible to verify current pricing and concrete weaknesses. Articulate `market_gap_summary` and `switching_reason`.

### Phase 6 — Opportunity Scoring (**Gate 3**)
Score 1–5 on each of 5 dimensions (**max 25**):

| Score | Spending Clarity | Information Gap | Urgency | Create Feasibility | AI Multiplier |
|---|---|---|---|---|---|
| **5** | Multiple `$500+` anchors | Recurring confusion, no good DIY solution | Revenue/deadline-critical, urgent | Clear scope, highly templatable (<= 3 wks) | Strong grounded personalization/generation |
| **4** | Clear `$200–$500` anchors | Clear recurring questions, partial solutions | High business/life impact | Well-defined, moderate complexity | Solid optional AI enhancement |
| **3** | `$50–$200` anchors | Some questions, decent existing options | Moderate impact | Moderate complexity | Minor AI leverage |
| **2** | Weak/indirect spending | Most info freely accessible | Nice-to-have | Hard to scope cleanly | Minimal AI value |
| **1** | No spending evidence | Solved / commodity info | Low priority | Too vague or complex | No AI leverage |

- **Decision thresholds:** `>= 18` → **CREATE** | `14–17` → **PIVOT** | `< 14` → **REJECT**
- **Gate 3 PASS criteria:** `sum(scores) == total`, `total >= 18` (or `run_config.min_score`), and `decision == "CREATE"`.
- Run `kpf check <run_dir> --strict` before proceeding to Phase 7.

### Phase 7 — Strategy (`product_brief.json`)
Define `opportunity_name`, `target_user`, `format` (`playbook`, `template_library`, `notion_system`, `sop`, `checklist_pack`, `decision_framework`, `research_brief`), `core_promise`, `price` (anchored below expensive services and above DIY opportunity cost, default `$79–$199`), `differentiator`, `deliverables`, `distribution_channels`, and `success_metrics`.

### Phase 8 — Outline (`outline.json`)
Structure chapters/sections with clear goals, actionable bullets, and explicit references to support artifacts. Keep scope buildable within `constraints.max_creation_weeks`.

### Phase 9 — Synthesis (`knowledge_base.json`)
Compile verified facts with supporting sources/URLs, confidence levels (`low | medium | high`), key decisions, buyer pitfalls, and resolved contradictions before drafting.

### Phase 10 — Drafting (`draft_product.md`)
Write the full product following `outline.json`. Lead with orientation ("Read This First"), use the buyer's exact language from `pain_map.json`, prioritize step-by-step instructions, scripts, and concrete examples over fluff, and include scope disclaimers where appropriate.

### Phase 11 — Support Artifacts (`artifact_manifest.json` + `artifacts/`)
Build **at least 3** immediately usable support artifacts: fill-in-the-blank letter/email templates, checklists, decision trees, CSV trackers, scripts, or grounded prompt packs. Register every file in `artifact_manifest.json` with exact relative paths.

### Phase 12 — Personalization *(Optional)* (`personalization_spec.json`)
If `with_personalization` is true (or `ai_multiplier >= 4`), define user `input_fields` (with PII redaction rules), model-neutral `generation_logic` (including safety guardrails/refusal rules), concrete `outputs`, and `update_strategy`.

### Phase 13 — Packaging (`package_manifest.json`) (**Gate 4**)
Define buyer-facing stack (single-tier `included_files` or multi-tier `tiers`, e.g., Basic / Pro / Complete), delivery method, bonuses, version, and refund guarantee.
- **Gate 4 PASS criteria:** Non-empty `draft_product.md` + `>= 3` existing non-empty support files referenced in `artifact_manifest.json` + valid `package_manifest.json`.
- Run `kpf check <run_dir>` and `kpf export <run_dir> --format zip` to verify packaging.

### Phase 14 — Launch Assets (`launch_assets.json` + `launch_assets/`)
Create `launch_assets.json` (audience, pricing, channels, asset manifest, lead magnet, first-30-days plan) plus buyer-facing Markdown copy in `launch_assets/`:
- `sales_page.md`
- `gumroad_listing.md`
- `lead_magnet.md`
- `launch_posts.md` (3–5 sequential posts: problem awareness, solution reveal, proof/value, urgency, final call)
- `faq.md`
- `objection_handling.md`

### Phase 15 — Validation (`validation_report.json`) (**Gate 5**)
Verify all 5 gates end-to-end and write `validation_report.json` with explicit `gate_verification`, honest `issues` (e.g., missing real testimonials, cover art, or external reviews needed before public launch), and `recommendation` (`PROCEED TO LAUNCH | NEEDS REVISION | DO NOT LAUNCH`).
- **Gate 5 PASS criteria:** Audience, pricing, and channels defined + `sales_page.md`, `faq.md`, and `launch_posts.md` present on disk + `validation_report.json` valid with `status == "PASS"`.
- Run `kpf check <run_dir> --strict`.

### Phase 16 — Retrospective (`postmortem.json`)
Write `postmortem.json` capturing `what_worked`, `what_didnt_work`, `surprises`, `lessons_learned`, `memory_updates`, and `recommendations_for_future`. Then update cross-run memory deterministically:

```bash
kpf memory update runs/<run_id>
```

---

## Gate Decision Reporting Format

Log every gate explicitly in your response and `process_state.md`:

```text
=== GATE X: [NAME] ===
Criteria: [Threshold]
Evidence: [Concrete findings & counts]
Decision: [PASS | FAIL | REVISE]
Reasoning: [Why]
Next Action: [Proceed | Stop | Revise]
```

## Emergency Stop Criteria

Stop immediately and report to the user if:
- Any required gate fails with no honest recovery path.
- Opportunity score is `< 14` (`REJECT`).
- Live searches after 3+ distinct query angles still show no real buyer spending.

---

## Adversarial Pre-Launch Guardrails (Lessons from Memory)

Before shipping any product above `$49`, run an independent **adversarial audit** covering:

1. **Avoid UPL / 50-State Statutory / Clinical Landmines:** Unless a licensed subject-matter attorney/clinician is reviewing and signing off on the product, **do not score `create_feasibility >= 4`** on legal-procedural, medical, or tax-filing niches. Prefer **B2B operational, software/RevOps, financial/estimating spreadsheet, and agency/freelancer workflow niches** where buyers pay on a company card for speed and structure.
2. **Prove Self-Serve Digital Spend (Not Just Human Services):** A bimodal gap (`$15` organizer vs. `$2,000` human service) is *not* enough on its own—buyers may be paying for human presence, not static templates. Verify at least **2 direct self-serve digital product comps** selling in the `$49–$299` band AND honestly map **free direct competitors** (blogs, templates, official docs).
3. **Zero Phantom Cross-References & Zero Tier Leakage:** Every template, checklist, or track mentioned in `draft_product.md` or `faq.md` must exist in `artifacts/`. Export separate tier bundles (`kpf export --format zip --tier basic` / `--tier pro`) so lower tiers never advertise higher-tier add-ons as included.
4. **Non-Technical Buyer Packaging:** Ship `START_HERE.html` + formatted print/PDF-ready HTML (`kpf export --format zip`) and clean spreadsheets/templates; never leak internal `package_manifest.json` into buyer ZIPs.
5. **No Pre-Launch Fake Social Proof:** Never write `"most popular"` or `"Most buyers choose..."` before real unit sales exist.
6. **AI Prompt Pack Safety:** Every prompt pack must include a full PII redaction checklist, an explicit warning to disable model training / never upload raw sensitive PDFs, and self-contained prompts (no double copy-paste friction).

