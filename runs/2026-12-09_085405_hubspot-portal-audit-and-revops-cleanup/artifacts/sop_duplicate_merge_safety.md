# SOP: Duplicate Merge Safety Protocol

**Where in HubSpot:** `Data Management > Data Quality > Manage Duplicates` (or `CRM > Contacts / Companies > Actions > Manage duplicates`).
**Subscription Note:** HubSpot's native Manage Duplicates tool requires a **Professional or Enterprise** plan (surfaces up to 10,000 pairs). Custom matching rules, daily duplicate alerts, and merge-history audit logs require **Data Hub Professional or Enterprise**.

> **Irreversible Action Warning:** Once two HubSpot records are merged, **the merge cannot be reverted**. Always complete Step 1 before clicking Merge.

---

## Step 1: Mandatory Pre-Merge Safety Checks

- ☐ Confirm **Stage 3 (Sync Source-of-Truth)** is complete — do not merge duplicates if a misconfigured Salesforce, ERP, or Zapier sync will recreate them tonight.
- ☐ Export a fresh full backup CSV of **Contacts**, **Companies**, and **Deals** (all properties + associated Record IDs).
- ☐ Pause any aggressive enrollment workflows that trigger on *"Contact/Company property updated"* if bulk merging could accidentally re-trigger outreach sequences.

---

## Step 2: Configure Review Columns Before Merging

1. Open **Data Management > Data Quality > Manage Duplicates**.
2. Click **Review** on a pair → click **Set properties to review**.
3. Display these high-signal tie-breaker fields side by side:
    - **Contacts:** Email, Additional Emails, Lifecycle Stage, Contact Owner, Number of Associated Deals, Original Source, Marketing Contact Status, Last Activity Date.
    - **Companies:** Company Domain Name, Company Owner, Number of Associated Deals, Lifecycle Stage, Annual Revenue / ERP ID, Last Activity Date.

---

## Step 3: Primary-Record Selection Rules (Which Record Wins?)

When choosing the Primary (surviving) record, apply these rules in strict order:

1. **Active Revenue Wins:** Keep the record associated with **Open or Closed-Won Deals** and an external **ERP/Billing ID**.
2. **Richer Engagement Wins:** Keep the record with the most recent logged sales calls/emails and assigned active Owner.
3. **Original Attribution Wins:** Preserve the earlier **Create Date** and valid **Original Source** where possible.
4. **Never Bulk-Merge Open-Deal Conflicts:** If *both* records in a duplicate pair have active Open Deals or different active Owners, **skip bulk merge** and merge manually after confirming with the deal owners.

---

## Step 4: Execute the 50-Pair Pilot First

- ☐ Review and merge **50 high-confidence pairs** (identical normalized email or exact company domain, zero conflicting open deals).
- ☐ Spot-check 10 merged records:
    - ☐ Primary email & secondary email preserved?
    - ☐ Associated Companies and Deals intact?
    - ☐ Correct Owner and Lifecycle Stage retained?
    - ☐ No unintended marketing/sales workflows triggered?
- ☐ For false-positive pairs (e.g., two franchises sharing a parent domain), click **Reject** (note: rejections can be undone within **14 days** via View History).
- ☐ Scale remaining clean batches in increments of 100–250 pairs.

---

## Step 5: Post-Merge Verification

- ☐ Export merge history audit log (Data Hub Pro/Enterprise: **Manage Duplicates > Actions > Export merge history**) and save to your backup folder.
- ☐ Re-check Executive Pipeline Dashboard deal totals (confirm no double-counted deals or dropped associations).

---

*Independent operational SOP. Verified against HubSpot Knowledge Base duplicate-management mechanics. Not affiliated with or endorsed by HubSpot, Inc.*
