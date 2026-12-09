# Checklist: 30-Day Workflow Quarantine & Dependency Audit

**Why Quarantine Beats Deleting:** A workflow showing 0 recent enrollments can still be referenced by another workflow (*"Enroll in workflow"* or *"Has completed workflow"*), an active list, a campaign attribution report, or an external webhook/n8n/Zapier trigger. Turning off and quarantining for 30 days eliminates surprise outages while preserving instant rollback.

**Companion Tool:** `artifacts/hubspot_audit_and_billing_workbook.xlsx` (Tab 6: `Workflow_Quarantine_Log`).

---

## Step 1: Prepare Quarantine Infrastructure

- ☐ Navigate to **Automation > Workflows**.
- ☐ Create a top-level folder named **`[QUARANTINE - DO NOT ENABLE]`**.
- ☐ Open the built-in **Unused workflows** tab and review every listed workflow.
- ☐ Also filter **All workflows** for:
    - ☐ Active workflows with **Errors > 0** (triage & repair critical revenue workflows first).
    - ☐ Active workflows with **0 enrollments in the last 90 days**.
    - ☐ Draft / Off workflows older than 6 months.

---

## Step 2: Mandatory 5-Point Dependency Check (Per Candidate Workflow)

Before turning off *any* workflow, check all five dependencies and log findings in `Workflow_Quarantine_Log`:

1. ☐ **Downstream Workflow References:** Does any other active workflow use *"Enroll in another workflow"* or branch on *"Workflow status / Has completed [this workflow]"*?
2. ☐ **List / Segment Dependencies:** Is any active list or suppression segment filtering on enrollment/completion of this workflow?
3. ☐ **Reporting & Attribution:** Does any executive dashboard or campaign report pull conversion metrics from this workflow?
4. ☐ **Property Ownership:** Does this workflow set critical fields (`Lifecycle Stage`, `Lead Status`, `Contact Owner`, `Marketing Contact Status`) that no other workflow maintains?
5. ☐ **External Webhooks & Middleware:** Does this workflow fire a custom webhook, Slack alert, Zapier/Make/n8n scenario, or ERP/billing sync?

---

## Step 3: Execute Quarantine (Do NOT Delete on Day 1)

- ☐ Export/screenshot the workflow canvas if it contains complex branching logic.
- ☐ Turn the workflow **OFF**.
- ☐ Prepend `[QUARANTINE YYYY-MM-DD]` to the workflow name.
- ☐ Move it into the **`[QUARANTINE - DO NOT ENABLE]`** folder.
- ☐ Log `Quarantine Start` date and `Rollback Owner` in Tab 6 (`Workflow_Quarantine_Log`) — the sheet auto-calculates `Safe Delete Date (+30d)` (if quarantining more than 30 workflows, drag the `+30d` formula in column I down past Row 30).

---

## Step 4: Day-30 Final Retirement

- ☐ Wait **30 full calendar days** (covering a monthly reporting & billing cycle).
- ☐ Confirm zero stakeholder escalations, broken reports, or integration alerts occurred.
- ☐ Select cleared workflows in `[QUARANTINE - DO NOT ENABLE]` → click **Delete**.
- ☐ Note: HubSpot retains deleted workflows in the **Deleted** tab for **90 days** for emergency restore before permanent removal.

---

*Independent operational checklist. Verified against HubSpot Knowledge Base workflow management rules (90-day deleted restore window). Not affiliated with or endorsed by HubSpot, Inc.*
