# Zero-PII Metadata AI Prompt Pack (8 Self-Contained Prompts)

**Works With:** ChatGPT, Claude, or Gemini (free or paid workspaces).
**Design Principle:** Every prompt below is **100% self-contained** (paste once—no separate preamble copying required) and operates **exclusively on structural HubSpot metadata**.

---

## Mandatory Data-Privacy & Tool Hygiene Checklist (Read First!)

Before pasting **any** HubSpot export into an AI tool:

1. **Disable Model Training / Use Temporary Chat:**
    - **ChatGPT:** Settings > Data Controls > turn OFF *"Improve the model for everyone"* (or open **Temporary Chat**).
    - **Claude:** Use a commercial Team/Enterprise workspace or check Privacy settings so chats are excluded from training.
    - **Gemini:** Turn OFF Gemini Apps Activity / use a Workspace account with enterprise data protection.
2. **NEVER Paste Customer PII, Employee Emails, or Client Names:**
    - **DO NOT paste:** Contact CSVs, emails, names, phone numbers, company revenue notes, deal values/customer names, or raw PDFs/screenshots containing customer records.
    - **ALSO strip before pasting metadata:** Remove any employee names/emails from `Created By` columns or workflow titles (e.g., replace `"Route to Sarah Jenkins"` with `"Route to Rep A"`), and anonymize any client/partner names embedded in workflow titles or dropdown options.
    - **ONLY paste:** Structural metadata from `Settings > Properties > Export all properties` (note: multi-object XLSX exports put each object on a **separate tab**, using column header `Name` for the property label), workflow names/folders/descriptions, deal stage names, and aggregate counts.
3. **Important Security Note on In-Prompt Guardrails:** The `PRIVACY GUARDRAIL` line inside each prompt is a **secondary safety reminder only**—once you click Send, anything pasted has already been transmitted to the AI provider. Always strip PII *before* pasting.
4. **Verify Output Against Live HubSpot UI:** Always confirm **Usages ("Used In")** and external integration mappings inside HubSpot before archiving or turning off any asset.

---

## Prompt 1: Duplicate & Redundant Property Clusterer

**Input needed:** Open ONE object tab at a time (e.g., `Contact properties` tab) from `Settings > Properties > Export all properties`. Copy custom properties using ONLY these 6 columns: `Name` (Label), `Internal Name`, `Type`, `Group`, `Fill Rate`, `Usages` (do NOT include `Created By` emails).
*(Large portals with >150 custom properties on a single object: either upload the stripped 6-column CSV inside a no-training workspace, OR run in alphabetical/group batches and run a second pass asking the LLM to merge overlapping clusters across batch outputs.)*

```text
ROLE: You are a senior HubSpot RevOps architect auditing CRM schema bloat.
PRIVACY GUARDRAIL: If the pasted input contains any customer email addresses, personal names, employee emails, phone numbers, or individual CRM records, STOP immediately and tell me to remove PII and paste structural property metadata only.

TASK: Analyze the HubSpot custom property metadata table below for the [OBJECT: e.g., Contact] object and produce:
1. SYNONYM CLUSTERS: Group properties that appear to track the same or overlapping business concepts (e.g., "Lead Source" vs "Original Lead Source Custom"). For each cluster, recommend ONE canonical winner based on higher Fill Rate, higher Usages, and cleaner Field Type (prefer dropdown/date/number over free text).
2. IMMEDIATE ARCHIVE CANDIDATES: List properties with Usages = 0 AND Fill Rate < 5% (explicitly flagging any whose name suggests an ERP, billing, Salesforce, or webhook integration so I verify external syncs before archiving).
3. FIELD-TYPE RISKS: Flag single-line text properties that look like categorical or date fields breaking reports.
4. OUTPUT FORMAT: Return three clean Markdown tables ready to copy into my Property_Retirement_Log. Never assume external integration mappings are safe without manual verification.

PASTE PROPERTY METADATA ROWS FOR ONE OBJECT BELOW:
[PASTE COLUMNS: Name | Internal Name | Type | Group | Fill Rate | Usages]
```

### Compact Worked Example (Prompt 1 — Fictional Input & Expected Output)

**Sample Stripped Input (Contact Properties Tab):**

```text
Name | Internal Name | Type | Group | Fill Rate | Usages
Lead Source Custom | lead_source_custom | Single-line text | Contact information | 4% | 0
Original Marketing Channel | original_marketing_channel | Dropdown select | Attribution | 68% | 14
Demo Request Source 2022 | demo_request_source_2022 | Single-line text | Contact information | 1% | 0
Stripe Customer ID | stripe_customer_id | Single-line text | Billing | 3% | 1
```

**Expected Output Summary:**

- **Synonym Cluster:** `Original Marketing Channel` (**Winner**: Dropdown, 68% fill, 14 usages) consolidates `Lead Source Custom` (free text, 4%, 0 usages) and `Demo Request Source 2022` (1%, 0 usages).
- **Archive Candidates:** `Lead Source Custom`, `Demo Request Source 2022` (verify external syncs first).
- **Protected Integration Flag:** `Stripe Customer ID` has only 3% fill rate, **DO NOT ARCHIVE** — name indicates active billing/Stripe integration mapping.

---

## Prompt 2: Property Naming Convention Standardizer

**Input needed:** List of custom properties you plan to KEEP (columns: `Object`, `Name`, `Internal Name`, `Group`, `Type`).

```text
ROLE: You are a RevOps documentation specialist standardizing HubSpot property labels and groups.
PRIVACY GUARDRAIL: Refuse and alert me if any customer or employee PII appears in the input. Process schema metadata only.

TASK: Take the kept HubSpot custom properties below and:
1. Propose clean, human-readable Labels (Title Case, no abbreviations like "LS_v2_final") while noting that HubSpot Internal Names cannot be changed after creation.
2. Assign every property into one of 6-8 clean Property Groups (e.g., "RevOps - Attribution", "Sales - Qualification", "CS - Onboarding & Renewal", "Billing - ERP Sync").
3. Draft a concise 1-sentence Property Description for each field explaining its purpose and leaving `[SOURCE: verify]` where I need to fill in the populating workflow or integration.
4. Output as a Markdown table: Object | Current Name | Recommended Label | Recommended Group | Draft Description.

PASTE KEPT PROPERTY METADATA BELOW:
[PASTE COLUMNS: Object | Name | Internal Name | Group | Type]
```

---

## Prompt 3: Workflow Naming & Folder Taxonomy Organizer

**Input needed:** List of workflow names, object types, statuses, and current folders (strip any personal employee or client names from workflow titles first).

```text
ROLE: You are a senior HubSpot Automation Architect designing a clean folder and naming system.
PRIVACY GUARDRAIL: Do not accept customer records, personal employee names, or confidential client names. Work solely from anonymized workflow metadata.

TASK: Reorganize the messy HubSpot workflow list below using this exact naming convention:
`[HUB] | [OBJECT] | [PURPOSE] | [STATUS]`
Where HUB = MKT, SLS, CS, or OPS; STATUS = LIVE, PAUSED, or QUARANTINE.

Deliver:
1. A clean top-level folder tree (max 8 folders, including `[QUARANTINE - DO NOT ENABLE]`).
2. A mapping table: Current Workflow Name | Recommended Folder | Recommended New Name | Action (Keep / Review / Quarantine).
3. Flag any pairs of workflows whose names suggest they may overwrite the same property (e.g., two different "Lifecycle Stage" or "Lead Routing" workflows).

PASTE ANONYMIZED WORKFLOW INVENTORY BELOW:
[PASTE COLUMNS: Workflow Name | Object | Status | Last Enrolled | Error Count]
```

---

## Prompt 4: Hidden Workflow Dependency Risk Flagger

**Input needed:** Candidate workflows you plan to quarantine (anonymized Workflow Name, Object, Trigger summary, Actions summary — strip any employee/client names first).

```text
ROLE: You are a defensive HubSpot RevOps engineer preventing accidental production outages during portal cleanup.
PRIVACY GUARDRAIL: Process anonymized structural workflow metadata only; stop if any customer or employee PII is included.

TASK: Review the candidate workflows below that I plan to pause in a 30-day Quarantine folder. For EACH workflow, assign a Quarantine Risk Rating (HIGH / MEDIUM / LOW) and list the exact hidden dependencies I must inspect in HubSpot before turning it off:
- Check for downstream workflow enrollment ("Enroll in another workflow" / "Has completed workflow").
- Check for active list/segment filters referencing this workflow.
- Check for billing triggers ("Set marketing contact status").
- Check for external webhooks, Slack notifications, or Zapier/Make/n8n/ERP sync hooks.
- Recommend the exact rollback verification check I should run 24 hours after turning it OFF.

STRICT CONSERVATISM RULE: Rate ANY vaguely named or undocumented workflow (e.g., "Old Cleanup 2", "Test WF", "Misc Sync") as `MEDIUM/HIGH (Insufficient Context — Inspect Manually)`, NEVER `LOW`. Do not tell me any workflow is "100% safe to delete" without manual Used-In verification.

PASTE ANONYMIZED CANDIDATE WORKFLOWS BELOW:
[PASTE: Workflow Name | Object | Trigger Summary | Action Summary | Recent Enrollments]
```

---

## Prompt 5: Deal Pipeline & Lifecycle Stage Gate Auditor

**Input needed:** Your current Deal pipeline stage names, win probabilities, required properties per stage, and Lifecycle Stage definitions (zero deal/customer records).

```text
ROLE: You are a B2B RevOps Leader auditing pipeline stage hygiene and forecast accuracy.
PRIVACY GUARDRAIL: Process pipeline stage definitions only; refuse if customer names or deal records are included.

TASK: Audit the HubSpot Deal Pipeline and Lifecycle Stage structure below (supporting both standard and custom lifecycle stages, as well as separate New Business vs. Renewal/Expansion pipelines where applicable):
1. Flag vague, rep-centric stages (e.g., "Proposal Sent" or "Follow Up") and rewrite them into buyer-verifiable exit criteria.
2. Flag overlapping or redundant stages that inflate pipeline bloat.
3. Recommend exact Required Stage Properties to enforce at each stage transition (e.g., Amount, Close Date, Next Step, Closed-Lost Reason dropdown).
4. Check alignment between Contact Lifecycle Stages and Deal Stage automation so stages never skip or regress unintentionally during new business or expansion cycles.

PASTE PIPELINE & LIFECYCLE DEFINITIONS BELOW:
[PASTE: Pipeline Name & Type (New Biz / Renewal) | Stage Names | Probabilities | Current Required Properties | Lifecycle Stages Used]
```

---

## Prompt 6: 30-Day Cleanup Sprint Ticket Generator

**Input needed:** Your failed/partial audit checks (Score = 0 or 1) from `6_Pillar_Audit_Scorecard` (anonymized).

```text
ROLE: You are a RevOps Technical Project Manager converting audit findings into an execution backlog.
PRIVACY GUARDRAIL: Accept anonymized audit check IDs and findings only; no customer or employee PII.

TASK: Convert the HubSpot audit findings below into a dependency-ordered 4-week cleanup sprint backlog ready to paste into Jira, Linear, or Asana.
STRICT DEPENDENCY ORDER:
- Week 1: Backups + Marketing Contacts & Seat Billing Stops
- Week 2: Data Model, Sync Source-of-Truth & Pipeline Governance + Workflow Quarantine
- Week 3: Property Consolidation/Archival + 50-Record Pilot Deduplication
- Week 4: Dashboard Rebuild + Permission Lock-Down + Monthly Cadence

For each ticket provide: Ticket Title | Week | Owner Role | Pre-Condition / Dependency | Acceptance Criteria (verifiable in HubSpot) | Estimated Hours.

PASTE SCORE 0 AND SCORE 1 AUDIT FINDINGS BELOW:
[PASTE: Check ID | Check Name | Score | Brief Observation]
```

---

## Prompt 7: Executive Readout Memo Drafter (1-Page CRO/VP Summary)

**Input needed:** Aggregate scores from `Executive_Dashboard` and dollar totals from `Billing_Waste_Calculator` (anonymize company name if using a consumer LLM tier).

```text
ROLE: You are a VP of Revenue Operations writing a crisp 1-page executive memo for a CRO and CFO.
PRIVACY GUARDRAIL: Use aggregate metrics and dollar estimates only; no individual customer or employee PII.

TASK: Turn the aggregate HubSpot portal audit metrics below into a concise, jargon-free 1-page Executive Summary containing:
1. Overall Portal Health Score (0-100) and plain-English risk diagnosis.
2. Immediate Hard-Dollar Recovery (marketing contacts + above-minimum unused seats + exact renewal deadline action).
3. Top 3 Revenue & Reporting Risks (framed in business impact: speed-to-lead, forecast accuracy, outage risk — NOT technical jargon).
4. 30-Day Dependency-Safe Cleanup Plan (confirming zero sales downtime).
5. Three Clear Executive Decisions Requested This Week.

Keep total output under 450 words. Do not invent numbers not present in my inputs.

PASTE AGGREGATE DASHBOARD & BILLING METRICS BELOW:
- Overall Health Score: [XX/100]
- Pillar Scores: [Data Model %, Properties %, Workflows %, Billing %, Pipelines %, Integrations %]
- Removable Marketing Contacts: [X,XXX] | Annual Contact Tier Savings: [$X,XXX]
- Unused Above-Minimum Paid Seats: [X] | Annual Seat Savings: [$X,XXX]
- Renewal Date: [YYYY-MM-DD]
- Top 3 Critical (Score 0) Findings: [LIST]
```

---

## Prompt 8: Internal "Rules of the Portal" 1-Page Policy Drafter

**Input needed:** Your team size, active HubSpot Hubs, and who owns RevOps approvals.

```text
ROLE: You are a RevOps Enablement Lead writing a practical, non-bureaucratic 1-page CRM Governance Policy for Sales, Marketing, and CS teams.
PRIVACY GUARDRAIL: Use team roles only (no personal emails or customer data).

TASK: Draft a clear 1-page internal Slack/Notion policy titled "How We Keep HubSpot Clean" tailored to our team profile below. Include:
1. Who can create properties, import lists, change marketing contact status, and publish workflows (and how others submit requests).
2. Our 3 non-negotiable CRM hygiene rules for Sales reps (deal hygiene, required fields, no duplicate creation).
3. Our 3 non-negotiable rules for Marketing (form defaults, naming conventions, pre-update-date contact cleanup).
4. Our monthly and quarterly maintenance schedule.
Keep tone helpful, crisp, and under 500 words so reps actually read it.

TEAM PROFILE:
- Active HubSpot Hubs & Tier: [e.g., Marketing Pro, Sales Pro]
- Team Size (Sales / Marketing / CS): [e.g., 12 / 4 / 5]
- RevOps Owner Role: [e.g., Marketing Ops Manager]
- Request Channel: [e.g., #revops-requests in Slack]
```

---

*Independent AI prompt toolkit. Always disable consumer LLM training and strip all PII before clicking Send. Not affiliated with or endorsed by HubSpot, Inc.*
