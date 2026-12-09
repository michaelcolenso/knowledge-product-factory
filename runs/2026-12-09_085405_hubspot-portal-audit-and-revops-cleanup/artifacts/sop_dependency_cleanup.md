# Runbook: Dependency-Safe HubSpot Cleanup Order (6 Stages)

**Core Principle:** Never delete or merge in arbitrary order. Every stage below depends on the stability of the stage before it.

```text
Stage 1: Backup & Discovery
  -> Stage 2: Billing Stops
    -> Stage 3: Data Model, Pipelines & Sync Truth
      -> Stage 4: Workflow Quarantine (30 Days)
        -> Stage 5: Property Consolidation & Archival
          -> Stage 6: Small-Batch Deduplication & Reporting Rebuild
```

---

## Stage 1: Full Backup & Stakeholder Discovery (Days 1–2)
- Execute `artifacts/sop_backup_and_rollback.md`.
- Complete 30-minute interviews using `artifacts/template_stakeholder_discovery.md`.
- **Gate to proceed:** Dated backup folder verified outside HubSpot + list of "Do Not Break" live revenue assets signed off.

## Stage 2: Billing Stops (Days 2–3)
- Execute `artifacts/checklist_billing_audit.md`.
- Schedule non-marketing contact cleanup *before* your monthly update date.
- Activate **Maximum Marketing Contacts** cap.
- Downgrade inactive/departed paid seats to View-Only.
- **Gate to proceed:** Billing waste quantified in `Billing_Waste_Calculator` tab; renewal downgrade reminder scheduled.

## Stage 3: Data Model, Pipelines & Sync Source-of-Truth (Days 4–7)
- Resolve external integration conflicts *before* cleaning records (otherwise syncs overwrite your cleanup overnight).
- Document system-of-record per object (e.g., HubSpot owns Leads/Deals; ERP owns Billing Status).
- Standardize Deal pipeline stages, written exit criteria, required stage properties (`Amount`, `Close Date`, `Next Step`), and dropdown `Closed-Lost Reason`.
- Align Lifecycle Stage definitions (`Subscriber -> Lead -> MQL -> SQL -> Opportunity -> Customer`).
- **Gate to proceed:** Sales & Marketing leads sign off on stage definitions and sync ownership.

## Stage 4: Workflow Quarantine (Days 8–12)
- Execute `artifacts/checklist_workflow_quarantine.md`.
- Fix errors on live revenue-critical workflows first (lead routing, MQL handoff, Closed-Won alerts).
- For every zero-enrollment or legacy workflow, check downstream references (**Used in** + external webhooks), log in `Workflow_Quarantine_Log`, turn **OFF**, rename `[QUARANTINE YYYY-MM-DD] ...`, and move to `[QUARANTINE - DO NOT ENABLE]`.
- **Do NOT delete yet** — hold for 30 days across a full monthly business cycle.
- **Gate to proceed:** Zero critical workflow errors; all suspect workflows safely quarantined (not deleted).

## Stage 5: Property Consolidation & Archival (Days 13–19)
- Populate `Property_Retirement_Log` from `Settings > Properties > Export all properties`.
- Identify duplicate/synonym fields (`Lead Source` vs `Lead_Source_Old`).
- For consolidations:
    1. Pick one canonical property.
    2. Run a **50-record static pilot** backfilling missing values from the legacy field into the canonical field.
    3. Spot-check 10 pilot records, then scale to all records.
    4. Repoint every referencing list, workflow, form, and report to the canonical field.
    5. Confirm legacy property shows **Usages = 0** AND zero external API mappings → **Archive** (recoverable for 90 days).
- Archive confirmed obsolete `Usages = 0` / `Fill Rate = 0%` custom properties.
- **Gate to proceed:** Every archived property has `Usages = 0` and zero external sync references.

## Stage 6: Small-Batch Deduplication & Executive Reporting Rebuild (Days 20–30)
- Execute `artifacts/sop_duplicate_merge_safety.md`.
- Export fresh pre-merge backups for Contacts and Companies.
- Pilot merge 50 high-confidence duplicate pairs; manually review any pair where both records carry open deals.
- Rebuild core executive dashboards (Pipeline Health, Funnel Conversion, Source Attribution, Marketing Contact Headroom) using clean canonical properties.
- Lock down permissions & publish `artifacts/template_naming_governance.md`.
- **Gate to close:** Duplicate rate < 3%, leadership dashboard reconciled, monthly governance cadence on the calendar.

---

*Independent operational runbook. Not affiliated with or endorsed by HubSpot, Inc.*
