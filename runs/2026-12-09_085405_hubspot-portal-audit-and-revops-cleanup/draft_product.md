# The HubSpot Portal Audit & Safe Cleanup System

> **Independent Operational Guide:** This system is an independent RevOps playbook and toolkit. It is not affiliated with, endorsed by, or sponsored by HubSpot, Inc. HubSpot is a registered trademark of HubSpot, Inc. Feature availability varies by HubSpot subscription tier (Free, Starter, Professional, Enterprise, and Data Hub); tier requirements are noted throughout. Always run a verified backup before modifying production CRM data.

---

## Chapter 0: Start Here — Pick Your Track

You opened this playbook for one of three reasons. Do not read linearly if you have a fire burning today—use the decision tree below to jump straight to the right track.

### Quick-Start Decision Tree

| Your Situation Today | Start Here | Time Required | Primary Files Used |
|---|---|---|---|
| **Track A: Pre-Renewal Billing Fire** (HubSpot invoice spiked, renewal is within 60 days, or marketing contacts are near your tier limit) | Jump straight to **Chapter 3** | 90 minutes | `artifacts/checklist_billing_audit.md`, `artifacts/hubspot_audit_and_billing_workbook.xlsx` (Tab 4) |
| **Track B: Inherited Messy Portal** (New RevOps/Marketing Ops hire, nobody trusts dashboards, fear of breaking undocumented workflows) | Read **Chapter 1 → Chapter 2 → Chapter 4 → Chapter 5** | 48-hour audit + 30-day sprint | `artifacts/sop_backup_and_rollback.md`, `artifacts/template_stakeholder_discovery.md`, `artifacts/hubspot_audit_and_billing_workbook.xlsx` |
| **Track C: Freelance Consultant / Agency Audit** (Delivering a paid $1,500–$5,000 fixed-price client portal audit) | Read **Chapter 1 → Chapter 2 → Chapter 8** | 3–5 billable days | Consultant Edition files (`.docx` + `.md`): `consultant_scoping_and_proposal`, `consultant_executive_readout`, `consultant_cleanup_handoff_kit` |

### Clean in Place vs. Start Over (Rebuild Decision Matrix)

When teams inherit a messy portal, someone inevitably asks: *"Should we just buy a fresh HubSpot portal and start over?"* Almost always, the answer is **no**. Rebuilds typically take 3–9 months, lose historical email/call engagement timelines, break inbound URL/form embeds, and recreate the exact same mess 6 months later if governance never changes.

| Signal | Clean in Place (This Playbook) | Consider Fresh Portal Rebuild |
|---|---|---|
| Hundreds of empty/duplicate custom properties | **Yes** — archive in dependency order | No |
| Bloated marketing contact tier or unused seats | **Yes** — fix before next update date | No |
| Undocumented legacy workflows | **Yes** — 30-day Quarantine Protocol | No |
| Broken lifecycle stages / untrusted dashboards | **Yes** — standardize definitions & rebuild reports | No |
| Core object architecture fundamentally inverted (e.g., Deals used as Projects across multiple merged companies with irreconcilable legal/entity splits) | Rarely | **Yes** — after architectural redesign |

### Complete Kit Map (Across Both Editions)

Below is the complete kit map across both editions (your ZIP contains the exact files for the edition you purchased):

**Included in Both Editions (In-House Ops $79 & Consultant White-Label $149):**

1. **Main Playbook** (`playbook/the-hubspot-portal-audit-safe-cleanup.html` & `playbook/draft_product.md`) — Chapters 0–8.
2. **8-Tab Audit & Billing Workbook** (`artifacts/hubspot_audit_and_billing_workbook.xlsx`) — Weighted 6-Pillar Scorecard (42 checks), Executive Dashboard, Marketing-Contact & Seat Billing Calculator, Property Retirement Log, Workflow Quarantine Log, 30-Day Cleanup Sprint Tracker, and a separate Fictional Demo tab (`Example_Scored_Audit`).
3. **Pre-Cleanup Backup & Rollback SOP** (`artifacts/sop_backup_and_rollback.md`) — Step-by-step export & snapshot checklist.
4. **Stakeholder Discovery Interview Script** (`artifacts/template_stakeholder_discovery.md`) — 30-minute discovery guide for Sales, Marketing, CS, and Finance leads.
5. **Marketing Contacts & Seat Billing Audit Checklist** (`artifacts/checklist_billing_audit.md`) — Pre-update-date & pre-renewal cost-reduction playbook.
6. **Dependency-Order Cleanup Runbook** (`artifacts/sop_dependency_cleanup.md`) — Exact 6-stage sequencing so cleanup never breaks live processes.
7. **Property & Schema Naming Governance Standard** (`artifacts/template_naming_governance.md`) — Standard naming rules, permissions matrix, and property-request intake form.
8. **Workflow Quarantine & Dependency Checklist** (`artifacts/checklist_workflow_quarantine.md`) — Safe 30-day pause-before-delete workflow checklist.
9. **Duplicate Merge Safety Protocol** (`artifacts/sop_duplicate_merge_safety.md`) — Irreversible-merge protection rules and small-batch testing workflow.
10. **Zero-PII Metadata AI Prompt Pack** (`artifacts/ai_metadata_prompts.md`) — 8 self-contained prompts operating strictly on structural metadata exports (zero customer PII).

**Additional Files Exclusive to the Consultant / Agency White-Label Edition ($149) — Delivered in Brandable `.docx` (Word / Google Docs), Printable HTML, & Markdown:**

11. **White-Label Executive Readout Report Template** (`artifacts/consultant_executive_readout.docx` & `.md`) — Client-ready audit report structure for CRO/VP sign-off.
12. **Client Audit Scoping & Fixed-Price Proposal Kit** (`artifacts/consultant_scoping_and_proposal.docx` & `.md`) — Tiered audit pricing guide, discovery agenda, and proposal template.
13. **30-Day Cleanup Handoff & Retainer SOW Template** (`artifacts/consultant_cleanup_handoff_kit.docx` & `.md`) — Transition an audit into a scoped cleanup sprint or monthly RevOps retainer.

*(Note: If you purchased the In-House Ops Edition, files 1–10 are included and fully self-contained; files 11–13 are commercial white-label deliverables bundled exclusively in the Consultant / Agency Edition.)*

---

## Chapter 1: Pre-Flight Safety — Backups, Read-Only Rules & Stakeholder Discovery

The single biggest mistake RevOps operators make when inheriting a messy HubSpot portal is opening Settings on Day 1 and deleting "obviously unused" properties or workflows. Before you change a single toggle, complete three non-negotiable pre-flight steps.

### 1.1 Understand What HubSpot Backups Do (and Do Not) Cover

HubSpot's native CSV/XLSX exports are a **safety net, not a one-click undo button**:

- **Records export (`CRM > Contacts / Companies / Deals / Tickets > Export` or `Actions > Export`):** Select **All properties on records** and include **all email addresses and associated record IDs**. Remember two limits: (1) re-importing a CSV **does not automatically reconstruct full engagement activity timelines** (logged emails, calls, meeting notes) or complex multi-object associations without careful ID mapping; and (2) **HubSpot CSV imports skip blank cells by default**—so if a bad cleanup writes garbage into previously blank fields, restoring requires a **Clear property value** workflow rather than a plain CSV re-import.
- **Merged records cannot be unmerged:** HubSpot explicitly warns that once two contacts or companies are merged, **the merge cannot be reverted**.
- **Properties metadata export (`Settings > Properties > Export all properties`):** Exports an `.xlsx` workbook with **one worksheet tab per CRM object** (Contacts, Companies, Deals, Tickets, etc.), showing each property's `Name` (label), `Internal Name`, `Type`, `Group`, `Fill Rate`, `Usages` count, and (for standard objects) last updated time and update source. This file is pure gold—and contains **zero customer PII**.
- **Deleted workflows:** HubSpot retains deleted workflows in a restore bin for **90 days** before permanent deletion. Still, pausing into a Quarantine folder beats deleting every time.

> **Action:** Run every step in `artifacts/sop_backup_and_rollback.md` and save your dated snapshot folder (`YYYY-MM-DD_hubspot-pre-audit-backup/`) outside HubSpot before touching live settings.

### 1.2 Why Read-Only Manual Audits Beat Broad-Scope OAuth Scanners

Automated HubSpot audit apps ($490/portal one-time scanners or $79–$399/mo SaaS tools) have two blind spots:

1. **Security pushback:** Many cleanup scanners request broad write, archive, and delete OAuth scopes that B2B IT/Security teams block during vendor review.
2. **Zero business context:** An API scanner can tell you a custom property has a 6% fill rate—it cannot tell you that those 6% are your 40 largest Enterprise accounts synced to NetSuite for annual invoicing.

### 1.3 Run Stakeholder Discovery First (30 Minutes Each)

A 30-minute interview with four stakeholders before you touch the portal saves days of wasted cleanup and prevents political blowback. Use `artifacts/template_stakeholder_discovery.md` to interview:

1. **Sales Leader / CRO:** Which pipeline reports do you actually trust? Where do reps bypass HubSpot and track deals in spreadsheets? Which lead-routing delays hurt speed-to-lead?
2. **Marketing Lead:** Which forms, campaigns, and nurture sequences are actively driving pipeline right now? Are you approaching your marketing-contact tier ceiling?
3. **Customer Success / Ops Lead:** Which post-sale handoff workflows, ticket pipelines, or renewal alerts trigger automatically from Closed-Won deals?
4. **Finance / IT Owner:** When is the HubSpot annual renewal date? Which external tools (ERP, billing, Stripe, Salesforce, n8n, Zapier, Slack) read from or write to HubSpot?

---

## Chapter 2: The 6-Pillar HubSpot Portal Health Audit (42 Checks)

Open `artifacts/hubspot_audit_and_billing_workbook.xlsx`. Review the clearly labeled **`Example_Scored_Audit`** tab first to see how a completed audit looks for a fictional 35-person B2B SaaS company (*Acme B2B Cloud*), then enter your own portal's scores on **`6_Pillar_Audit_Scorecard`**.

Every check is scored **0 (Critical Failure), 1 (Partial / Needs Work), or 2 (Healthy / Documented)** and automatically rolls up into a weighted **0–100 Portal Health Score** on the **`Executive_Dashboard`** tab:

| Pillar | Weight | Checks | What It Catches |
|---|---:|---:|---|
| **1. Data Model, Associations & Duplicate Hygiene** | 20% | 8 | Orphaned contacts/deals, duplicate rates, missing lifecycle/owner governance, broken company-contact auto-association |
| **2. Properties & Schema Sprawl** | 15% | 7 | Empty custom properties (<5% fill rate), duplicate synonyms (`Lead Source` vs `Lead_Source_2`), free-text fields breaking reports, missing descriptions |
| **3. Workflows, Lists & Automation Integrity** | 20% | 8 | Workflows with errors, zombie workflows with hidden downstream references, conflicting property overwrites, bloated active lists |
| **4. Marketing Contacts & Seat Billing Efficiency** | 20% | 7 | Unsubscribed/bounced contacts burning paid marketing tiers, no max-contact cap, forms auto-marking junk leads as marketing, dormant paid seats |
| **5. Pipelines, Lifecycle Stages & Reporting Trust** | 15% | 6 | Deals stuck in stale stages >90 days, inconsistent stage exit criteria, skipped lifecycle stages, unused/broken executive dashboards |
| **6. Integrations, Sync Conflicts & Permissions** | 10% | 6 | Broken connected apps, bi-directional sync loops overwriting truth, too many Super Admins, unrestricted property-creation rights |
| **TOTAL** | **100%** | **42** | **Weighted 0–100 Health Index + Risk Tier** |

### Interpreting Your Executive Dashboard Score

- **80–100 (Healthy — Governance Mode):** No emergency cleanup needed. Maintain with the 45-minute monthly billing check and quarterly mini-audit (Chapter 7).
- **60–79 (Drifting — Targeted 14-Day Tune-Up):** Focus immediately on Pillar 4 (Billing Stops) and the highest-impact red checks (score = 0).
- **Below 60 (High Debt — Full 30-Day Safe Cleanup Sprint):** Execute the strict 6-stage dependency cleanup runbook in Chapter 4 before adding new hubs, integrations, or AI tools.

---

## Chapter 3: Stopping Billing Bleed — Marketing Contacts & Seat Audits

On bloated Professional and Enterprise portals, this chapter alone commonly surfaces **$2,400–$12,000+/year** in recoverable HubSpot spend ahead of renewal—often making it the fastest executive win of any audit.

### 3.1 Know the Exact HubSpot Marketing Contacts Billing Rules

Misunderstanding how HubSpot bills marketing contacts causes most surprise invoice spikes:

1. **The 1-Contact Auto-Upgrade Trap:** If your plan includes 10,000 marketing contacts and a form import or integration flips contact #10,001 to marketing status, **HubSpot automatically upgrades you to the next contact tier**.
2. **Peak-Usage Billing:** Billing reflects the **highest** number of marketing contacts during the billing period—not just the count on the last day of the month.
3. **The Monthly Update Date Rule:** Marking contacts as **non-marketing does NOT take effect immediately**. HubSpot flags them `Marketing contact until next update = Yes` and flips them to non-marketing on your account's monthly **update date**:
    - **Annual subscriptions:** 1st day of every month.
    - **Monthly subscriptions:** Same calendar day of the month as your purchase/renewal date.
4. **Renewal-Only Tier Downgrades:** Cleaning contacts mid-term stops *future* overage upgrades, but **lowering your contracted contact tier typically takes effect only at renewal upon request**. Therefore, run your cleanup at least **30–60 days before renewal** (and before the 1st of the renewal month!).

### 3.2 Five-Step Billing Bleed Stop (60–90 Minutes)

Follow `artifacts/checklist_billing_audit.md` and plug your numbers into Tab 4 (`Billing_Waste_Calculator`) of the Excel workbook:

1. **Clean up non-marketable contacts first:** Navigate to **Account name (top right) > Account & Billing > Marketing Contacts > Clean up contacts** (also reachable via **Account & Billing > Usage & Limits** depending on portal navigation). HubSpot surfaces **unsubscribed** and **hard-bounced** marketing contacts by default. Add segments for contacts with zero email opens/clicks or site visits in 12+ months (**always include `Create date is more than 365 days ago`** so brand-new leads are never swept in!), plus internal employees, test records, competitors, and closed-lost junk domains. Click **Schedule changes** *before* your monthly update date.
2. **Set a Maximum Marketing Contacts Cap:** On the same **Account & Billing > Marketing Contacts** screen, set a **Maximum marketing contacts** ceiling equal to (or slightly below) your contracted tier. Once reached, excess new contacts default to non-marketing instead of silently triggering a tier upgrade.
3. **Shut off silent marketing-contact faucets:** Audit:
    - **Forms (`Marketing > Forms`):** Check whether support, career, or internal forms default submissions to *Marketing contact*. Turn that off for non-marketing forms.
    - **Integrations (`Settings > Integrations > Connected Apps`):** Check Zapier, n8n, Typeform, Calendly, and webinar syncs—configure them to sync as **non-marketing** by default, then promote intentionally via a gated workflow.
    - **Workflows:** Search workflows for the action **"Set marketing contact status"** and verify none blindly mark every imported or created contact as marketing.
4. **Lock down permissions:** Under **Settings > Users & Teams**, restrict *Set marketing contact status* permission to RevOps / Marketing Ops leads only.
5. **Audit Paid Seats (Above Your Bundled Minimum):** Export your user list (**Settings > Users & Teams**). Check **Last login** dates for every paid **Core Seat** (~$15–$20/mo on Starter; $50–$75/mo on Pro/Enterprise) and **Sales/Service Seat** (~$15–$20/mo on Starter; $100–$150/mo on Pro/Enterprise). **Important HubSpot billing rule:** Pro and Enterprise plans include **bundled minimum seats** that cannot be removed below the contracted minimum at renewal—only *additional* paid seats above your plan minimum reduce your renewal invoice. Before downgrading departed employees or 60+ day inactive users to **View-Only**, reassign their active sequences, meeting links, and workflow notification alerts so nothing breaks.

### Worked Billing-Savings Example (Illustrative Fictional Scenario)

*Fictional illustration for a 40-person B2B SaaS company on Marketing Hub Professional (10,000 base tier) with 11,400 marketing contacts (triggering one extra 5,000-contact add-on tier at $250/mo) plus 4 unused above-minimum Sales Hub Pro seats ($100/mo each):*

- **2,950 marketing contacts** were unsubscribed, hard-bounced, or inactive >18 months → scheduled as non-marketing 45 days before renewal, dropping active marketing contacts to **8,450** and eliminating the extra tier add-on (**$250/mo = $3,000/yr** saved at renewal).
- **4 unused above-minimum Sales Pro seats** downgraded to View-Only → **$400/mo ($4,800/yr)** saved at renewal.
- **Total quantified annual savings:** **$7,800/yr** ($3,000 contact tier + $4,800 seats) from a 90-minute audit.

---

## Chapter 4: Dependency-Safe Cleanup Order

Random cleanup breaks live revenue. Always execute HubSpot remediation in **strict dependency order**—documented step-by-step in `artifacts/sop_dependency_cleanup.md`:

```text
Stage 1: Full Backup & Metadata Snapshot
   ↓
Stage 2: Billing Stops (Non-Marketing Cleanup + Contact Cap + Seat Downgrades)
   ↓
Stage 3: Data Model & Lifecycle Governance (Pipelines, Stages, Source-of-Truth Rules)
   ↓
Stage 4: Workflow Quarantine (Pause 30 Days & Map Dependencies — Do NOT Delete Yet)
   ↓
Stage 5: Property Consolidation & Archival (Only Properties with Usages = 0)
   ↓
Stage 6: Small-Batch Deduplication & Reporting Rebuild
```

### Why This Exact Order Matters (Real Failure Patterns)

- **Failure Pattern 1 — Deleting a "0-Enrollment" Workflow Too Early:** A workflow shows 0 enrollments in the last 90 days, so an admin deletes it. Two weeks later, a quarterly renewal workflow fails because it used *"Enroll in another workflow"* or checked *"Has completed workflow X"*, or an external webhook still targets it. **Fix:** Always run Stage 4 (**30-Day Quarantine**) before deletion.
- **Failure Pattern 2 — Archiving a Property Still Used by an Integration:** A custom field has a 3% fill rate, so it looks useless. In reality, a Stripe or NetSuite sync maps to its internal name for enterprise invoices. **Fix:** Always verify both HubSpot's **Usages ("Used In")** column *and* your Stage 1 integration map before archiving.
- **Failure Pattern 3 — Merging Duplicates Before Fixing Sync Rules:** You spend 10 hours manually merging 800 duplicate contacts. That night, a misconfigured Salesforce/Zapier integration recreates 400 of them because it matches on name instead of email/domain. **Fix:** Lock down sync source-of-truth rules in Stage 3 *before* running Stage 6 deduplication.

### The 50-Record Pilot Rule

Before running *any* bulk property update, bulk workflow enrollment, or bulk duplicate merge:

1. Build a static test list of **50–100 representative records**.
2. Export that test list as a CSV snapshot.
3. Run your action on the pilot batch only.
4. Spot-check 10 records manually (properties, associations, workflow history, and downstream reports).
5. Only scale to the full database once the pilot passes with zero unexpected side effects.

---

## Chapter 5: Property Sprawl, Workflow Quarantine & Irreversible Merge Safety

### 5.1 Property Sprawl Cleanup (Using `Export all properties`)

1. Go to **Settings (gear icon) > Properties > Export all properties** (upper right). Select Contacts, Companies, Deals, and Tickets. Export as `.xlsx` (each object appears on its own worksheet tab with `Name`, `Internal Name`, `Type`, `Group`, `Fill Rate`, and `Usages`).
2. Copy the custom properties into Tab 5 (`Property_Retirement_Log`) of `artifacts/hubspot_audit_and_billing_workbook.xlsx`.
3. Sort by **Usages = 0** and **Fill Rate < 5%**.
4. Apply the 3-bucket decision rule:
    - **KEEP:** Fill rate >= 15%, or actively used in live pipelines, billing, routing, or mandatory compliance/reporting. Add a clear **Description** and move into a standardized Property Group (`artifacts/template_naming_governance.md`).
    - **CONSOLIDATE:** Synonyms (e.g., `Industry (Legacy)`, `Vertical`, `Company Sector`). Pick one canonical target property, backfill missing values from legacy fields via a tested 50-record pilot workflow/import, update all referencing lists/workflows/reports, then archive the legacy property.
    - **ARCHIVE:** `Usages = 0`, zero external integration mapping, and either `Fill Rate = 0%` or confirmed obsolete by stakeholders. Archive first (do not permanently delete immediately—archived properties stay recoverable for 90 days).

### 5.2 The 30-Day Workflow Quarantine Protocol

Use `artifacts/checklist_workflow_quarantine.md` and Tab 6 (`Workflow_Quarantine_Log`) of the workbook:

1. Navigate to **Automation > Workflows**. Check the built-in **Unused workflows** tab first, then filter all workflows by **Errors > 0** and **Enrolled (last 90 days) = 0**.
2. Create a folder named **`[QUARANTINE - DO NOT ENABLE]`**.
3. For every candidate workflow:
    - Check its **Used in** dependencies (lists, other workflows, reports, campaigns).
    - Check whether it triggers external webhooks or syncs with Zapier/Make/n8n/ERP.
    - Record its owner, last enrolled date, and dependency notes in `Workflow_Quarantine_Log`.
4. **Turn OFF** the workflow (do **not** delete yet), prepend `[QUARANTINE YYYY-MM-DD]` to the name, and move it into `[QUARANTINE - DO NOT ENABLE]`.
5. Wait **30 calendar days** (covering a full monthly reporting & billing cycle). If zero alarms fire, delete the workflow (HubSpot still retains deleted workflows for **90 days** for emergency restore).

### 5.3 Duplicate Merge Safety Protocol

Use `artifacts/sop_duplicate_merge_safety.md`:

- **Where to run:** **Data Management > Data Quality > Manage Duplicates** (or **CRM > Contacts/Companies > Actions > Manage duplicates**). Note: HubSpot's native Manage Duplicates tool requires a **Professional or Enterprise** subscription and surfaces up to **10,000 duplicate pairs**. Custom duplicate rules, daily alerts, and merge-history audit logs require **Data Hub Professional or Enterprise**.
- **Irreversible warning:** **Merged records cannot be reverted.** Before merging:
    1. Export a full backup CSV of the object including Record IDs, all properties, and associated Deal/Company IDs.
    2. Click **Set properties to review** to inspect Deal count, Lifecycle Stage, Owner, and Original Source before choosing the primary record.
    3. **Never bulk-merge Contacts that have active Open Deals on both records** without reviewing associations first—merge those manually so revenue attribution stays intact.
    4. If a pair is *not* a duplicate, click **Reject** (rejections can be undone within **14 days** via View History).

---

## Chapter 6: Zero-PII AI Analysis Using HubSpot Metadata Exports

LLMs are extraordinarily useful for HubSpot cleanup—*if* you obey one strict data-privacy boundary.

### The Zero-PII Golden Rule

- **ALLOWED inputs:** Structural **metadata** only — property names, internal names, field types, fill-rate percentages, usages counts (from `Settings > Properties > Export all properties`), anonymized workflow names/folders/descriptions, deal stage names, and aggregate counts.
- **STRICTLY PROHIBITED inputs:** Never paste customer contact rows, email addresses, phone numbers, personal employee names, confidential client names, company revenue notes, support tickets, or individual deal transcripts into any public/consumer LLM.
- **Mandatory Tool Hygiene:** Before pasting even internal schema metadata into ChatGPT, Claude, or Gemini, turn **OFF** model training / chat-history training (or use **Temporary Chat** / an Enterprise zero-data-retention workspace). Note that an in-prompt refusal guardrail helps catch mistakes *after* submission, but does not prevent your browser from transmitting pasted text—always scrub PII locally first.

### The 8 Self-Contained Metadata Prompts (`artifacts/ai_metadata_prompts.md`)

Every prompt in `artifacts/ai_metadata_prompts.md` is **100% self-contained** (no double copy-paste preamble friction) and includes its own inline zero-PII guardrail:

1. **Duplicate & Redundant Property Clusterer** — Finds synonym fields across your exported property schema (includes a worked input/output example).
2. **Property Naming Convention Standardizer** — Maps messy property labels to clean RevOps naming rules.
3. **Workflow Naming & Folder Taxonomy Organizer** — Groups chaotic workflow lists into clean lifecycle folders.
4. **Hidden Dependency Risk Flagger** — Scans workflow titles/descriptions to flag high-risk routing, billing, and integration dependencies before quarantine.
5. **Lifecycle & Deal Stage Gate Auditor** — Spots overlapping, vague, or backward-moving pipeline stages (supports standard, custom, and renewal pipelines).
6. **30-Day Cleanup Sprint Ticket Generator** — Converts your audit workbook findings into ready-to-paste Jira/Asana/Linear tickets in dependency order.
7. **Executive Summary Drafter** — Turns your 6-Pillar Health Score and Billing Calculator numbers into a tight 1-page memo for your CRO/VP.
8. **HubSpot Governance Policy Drafter** — Generates a tailored 1-page internal "Rules of the Portal" SOP for your sales and marketing team.

---

## Chapter 7: Governance & Keeping the Portal Clean

A clean portal decays back into chaos in 6 months without lightweight governance. Implement three permanent habits using `artifacts/template_naming_governance.md`:

1. **Standard Naming Convention:**
    - **Workflows:** `[HUB] | [OBJECT] | [TRIGGER/PURPOSE] | [STATUS]` (e.g., `MKT | Contact | Webinar Lead Scoring | LIVE`).
    - **Lists/Segments:** `[TEAM] - [TYPE] - [PURPOSE]` (e.g., `OPS - Billing - Non-Marketing Cleanup Queue`).
    - **Custom Properties:** Never create a property without a filled **Description** and assigned **Property Group**.
2. **Permission Guardrails:**
    - Limit **Super Admins** to 2–3 named owners.
    - Restrict **Edit property settings**, **Import/Export**, **Bulk Delete**, and **Set marketing contact status** to RevOps/Admin roles.
    - Route new custom property requests through the 5-question intake form in `artifacts/template_naming_governance.md`.
3. **Recurring Operating Cadence:**
    - **Monthly (30–45 min, 5 days BEFORE your update date):** Run the Marketing Contacts Cleanup queue and verify you have >=10% headroom under your Maximum Marketing Contacts cap.
    - **Quarterly (2 hours):** Re-run the 42-check scorecard in `hubspot_audit_and_billing_workbook.xlsx`, review the `[QUARANTINE - DO NOT ENABLE]` folder for safe deletion, and audit inactive paid seats.

---

## Chapter 8: Presenting Findings & Running Paid Client Audits

Whether you are an in-house RevOps leader presenting to your CRO or a freelance consultant delivering a paid $1,500–$5,000 portal audit, executives do not care that you found *"272 empty contact properties."* They care about three numbers:

1. **Hard Dollars Recoverable:** Annual marketing-contact tier + above-minimum unused seat savings before renewal.
2. **Revenue Risk Eliminated:** Broken lead-routing workflows, duplicate deals inflating pipeline forecasts, and silent attribution leaks.
3. **Time to Fix (Without Disruption):** A crisp 30-day dependency-ordered sprint plan with zero sales downtime.

### Structure Every Executive Readout Around 4 Sections

1. **Portal Health Score (0–100) & Top 3 Business Risks** (pulled directly from Tab 2 of your Excel workbook).
2. **Immediate Cash Recovery** (exact marketing-contact & seat savings + renewal deadline from Tab 4).
3. **30-Day Dependency-Safe Cleanup Plan** (Week 1 Quick Wins → Week 2–3 Structural Fixes → Week 4 Governance).
4. **Clear Decision Ask** (approve non-marketing cleanup date, approve 30-day workflow quarantine, approve permission lock-down).

### For Consultant / Agency White-Label Edition Buyers

If you purchased the **Consultant / Agency White-Label Edition ($149)**, open these three ready-to-brand deliverables in `artifacts/` (supplied as editable Word/Google Docs `.docx`, browser-printable HTML, and Markdown):

- `artifacts/consultant_scoping_and_proposal.docx` (and `.md`) — Fixed-price audit tier templates (Lite / Standard / Enterprise), discovery checklist, and client proposal copy.
- `artifacts/consultant_executive_readout.docx` (and `.md`) — Full client-facing executive audit report template with placeholders for your agency branding, scorecard summary, and prioritized remediation table.
- `artifacts/consultant_cleanup_handoff_kit.docx` (and `.md`) — 30-day cleanup sprint Statement of Work (SOW) and monthly RevOps retainer conversion guide.

---

*The HubSpot Portal Audit & Safe Cleanup System v1.0.0 — Independent operational RevOps toolkit. Not affiliated with or endorsed by HubSpot, Inc.*
