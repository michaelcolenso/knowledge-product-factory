# SOP: Pre-Cleanup HubSpot Backup & Rollback Protocol

**Use Before:** Any bulk edit, property archival, duplicate merge, or workflow retirement.
**Estimated Time:** 30–45 minutes.

> **Critical Warning:** HubSpot's native CSV exports are a **safety net, not a one-click undo button**. Re-importing a CSV restores non-blank record property values, but does **not** automatically restore full logged activity timelines (emails, calls, notes) or complex multi-object associations without careful Record ID mapping—and **standard CSV imports skip blank cells** (they will not wipe out values accidentally populated into previously blank fields). Merged duplicates **cannot be unmerged**.

---

## Step 1: Create Your External Dated Snapshot Folder

Create a folder outside HubSpot (Google Drive, SharePoint, or encrypted local drive):

```text
YYYY-MM-DD_hubspot-pre-audit-backup/
├── 01_crm_records/
├── 02_property_schemas/
├── 03_workflows_and_lists/
├── 04_billing_and_users/
└── 05_integrations_inventory/
```

---

## Step 2: Export Core CRM Objects (`01_crm_records/`)

Repeat for **Contacts**, **Companies**, **Deals**, and **Tickets** (plus any Custom Objects):

1. Navigate to **CRM > [Object]** (e.g., `CRM > Contacts`).
2. Clear all active filters so **All records** are visible.
3. Click **Export** (top right; in some views under **Actions > Export**) → select **CSV** or **XLSX**.
4. Choose **Include all properties on records**.
5. Check **Include all email addresses** (for Contacts) and **Include associated record IDs** for Contacts, Companies, Deals, and Tickets.
6. Download the emailed archive into `01_crm_records/` and verify row counts match the index view.

---

## Step 3: Export Complete Property Metadata (`02_property_schemas/`)

*(Zero customer PII — structural schema only)*

1. Click **Settings (gear icon)** → **Properties**.
2. Click **Export all properties** (upper right).
3. Select **Contacts, Companies, Deals, Tickets** (and Custom Objects).
4. Export as **XLSX** and save to `02_property_schemas/`.
5. Note on file format: HubSpot exports multi-object XLSX property exports with **one worksheet tab per object** (Contacts tab, Companies tab, Deals tab, Tickets tab). Columns include `Name` (property label), `Internal Name`, `Type`, `Description`, `Group`, `Options`, `Created By`, `Usages`, `Fill Rate`, plus `Last Updated` and `Update Source` for standard objects.

---

## Step 4: Snapshot Workflows, Lists & Pipelines (`03_workflows_and_lists/`)

1. **Workflows:** Navigate to **Automation > Workflows**. Export the workflow list (or screenshot/copy all workflow names, folders, status, and error counts) into Tab 6 (`Workflow_Quarantine_Log`) of your Excel workbook.
2. **Critical Workflow Logic:** For any revenue-critical workflow (lead routing, MQL/SQL lifecycle, deal creation, billing webhooks), export an image/PDF of the workflow canvas before touching it.
3. **Pipelines:** Screenshot every Deal and Ticket pipeline under **Settings > Objects > Deals/Tickets > Pipelines** (capturing stage names, probabilities, and required stage properties).

---

## Step 5: Snapshot Billing, Marketing Contacts & Seats (`04_billing_and_users/`)

1. Navigate to **Account name (top right) > Account & Billing > Subscriptions** (or **Usage & Limits**) — record renewal date, contracted marketing contact tier, bundled minimum seat counts, and additional paid seat counts.
2. Navigate to **Account & Billing > Marketing Contacts** — screenshot current active marketing contacts, monthly update date, and Maximum Marketing Contacts cap.
3. Navigate to **Settings > Users & Teams** — click **Export users** (captures roles, seat types, and Last Login dates).

---

## Step 6: Document Connected Apps & Sync Ownership (`05_integrations_inventory/`)

1. Navigate to **Settings > Integrations > Connected Apps** and **Private Apps**.
2. Screenshot or list every connected integration (Salesforce, NetSuite, Stripe, Zapier, Make, n8n, Slack, Calendly, webinar tools) and note:
    - Who internally owns it?
    - Does it read from HubSpot, write to HubSpot, or sync bi-directionally?
    - Does it create Contacts as **Marketing** or **Non-Marketing**?

---

## Rollback Reference (If Something Breaks During Cleanup)

| Incident | Immediate Rollback Action | Recovery Window |
|---|---|---|
| Accidentally deleted a workflow | **Automation > Workflows > Deleted tab** → click **Restore** | **90 days** |
| Paused workflow broke downstream routing | Move workflow out of `[QUARANTINE - DO NOT ENABLE]` and turn back **ON** | Immediate |
| Archived property needed back | **Settings > Properties > Archived tab** → click **Restore** | **90 days** |
| Bulk update overwrote existing non-blank values | Re-import pre-edit pilot/object CSV matched strictly on **Record ID** (map ONLY the affected column) | Immediate (requires Step 2 backup) |
| Bulk update accidentally wrote garbage into previously **blank** cells | Standard CSV import skips blank cells—filter records that were blank in your Step 2 CSV and clear them via a HubSpot Workflow **`Clear property value`** action (or API) | Immediate (requires Step 2 backup) |
| Merged two records incorrectly | **Cannot be unmerged** — manually recreate secondary record from Step 2 CSV backup | Prevention only |

---

*Independent operational SOP. Not affiliated with or endorsed by HubSpot, Inc.*
