# Checklist: HubSpot Marketing Contacts & Paid Seat Billing Audit

**Run Cadence:** Immediately during audit, 45–60 days before annual renewal, and monthly (5 days before your monthly update date).
**Companion Tool:** `artifacts/hubspot_audit_and_billing_workbook.xlsx` (Tab 4: `Billing_Waste_Calculator`).

---

## Part 1: Verify Your Exact Billing Dates & Limits

- ☐ Navigate to **Account name (top right) > Account & Billing > Subscriptions** (or **Usage & Limits** depending on portal navigation).
- ☐ Record your **Annual Renewal Date**: `YYYY-MM-DD`
- ☐ Set a calendar reminder **60 days prior to renewal** (HubSpot tier downgrades generally take effect only at renewal upon request).
- ☐ Navigate to **Account & Billing > Marketing Contacts** and record:
    - Contracted Marketing Contact Tier: `[e.g., 10,000]`
    - Current Peak Marketing Contacts: `[e.g., 11,400]`
    - Monthly **Update Date**: `1st of month` (Annual plans) OR `day [X] of month` (Monthly plans).

---

## Part 2: Schedule Non-Marketing Cleanup BEFORE Your Update Date

> **Remember:** Marking contacts as non-marketing does **not** take effect immediately. HubSpot flags them `Marketing contact until next update = Yes` and flips them on your next monthly update date.

- ☐ Go to **Account & Billing > Marketing Contacts > Clean up contacts**.
- ☐ Select **Unsubscribed** contacts (shown by default) → schedule as non-marketing.
- ☐ Select **Bounced** (hard-bounced) contacts (shown by default) → schedule as non-marketing.
- ☐ Build and select a Segment for **12+ Months Zero Engagement** (include `Create date` so brand-new leads are NEVER swept in):
    - `Marketing contact status` is `Marketing contact`
    - **AND `Create date` is more than 365 days ago** *(critical safeguard so recent imports/registrations are excluded)*
    - AND `Marketing emails delivered` is greater than or equal to `1` *(optional extra safeguard)*
    - AND `Last marketing email open date` is unknown OR more than 365 days ago *(note: Apple Mail Privacy Protection can inflate open dates, so prioritize clicks/sessions when deciding)*
    - AND `Last marketing email click date` is unknown OR more than 365 days ago
    - AND `Time of last session` is unknown OR more than 365 days ago
    - AND `Lifecycle stage` is none of `Opportunity, Customer` (unless CS confirms they do not receive marketing emails)
- ☐ Build and select a Segment for **Non-Buyer Noise**: internal company email domains, test records (`test@`, `example.com`), job applicants, competitors, and spam form fills.
- ☐ Click **Review changes** → confirm the effective **update date** → click **Schedule changes**.
- ☐ Screenshot the confirmation and log total removed contacts in Tab 4 (`Billing_Waste_Calculator`).

---

## Part 3: Stop Future Auto-Upgrades (Close the Faucets)

- ☐ **Set a Maximum Marketing Contacts Cap:** Under **Account & Billing > Marketing Contacts**, configure a **Maximum marketing contacts** ceiling at or slightly below your contracted tier so excess contacts default to non-marketing instead of silently upgrading your subscription.
- ☐ **Audit Forms (`Marketing > Forms`):** Review every active form. Disable *"Set contacts created as marketing contacts"* on support forms, career/recruiting forms, partner/vendor forms, and internal request forms.
- ☐ **Audit Connected Apps (`Settings > Integrations > Connected Apps`):** Confirm Zapier, Make, n8n, Calendly, event apps, and support tools sync new contacts as **non-marketing** by default.
- ☐ **Audit Workflows (`Automation > Workflows`):** Search for workflows using the **"Set marketing contact status"** action. Confirm none blindly set all imported or created contacts to marketing.
- ☐ **Restrict Permissions (`Settings > Users & Teams`):** Remove *Set marketing contact status* permissions from sales reps and general users; restrict to RevOps / Marketing Ops leads.

---

## Part 4: Unused Paid Seat Audit (Sales, Service & Core Seats)

> **Bundled Minimum Seat Rule:** HubSpot Professional and Enterprise base subscriptions include **bundled minimum seats** (for example, Marketing Hub Pro includes 3 Core Seats; Enterprise includes 5). Downgrading a user to View-Only frees an assignable seat, **but only additional paid seats ABOVE your plan's bundled minimum can be removed at renewal to reduce your invoice.** Check your contract order form before promising seat savings to Finance. (Typical seat rates: Starter Core seats ~$15–$20/mo; Pro/Enterprise Core seats ~$50–$75/mo; Sales/Service Pro/Enterprise seats ~$100–$150/mo.)

- ☐ Go to **Settings > Users & Teams** → export full user list.
- ☐ Filter for every user holding a paid **Sales Seat**, **Service Seat**, or **Core Seat** and compare total assigned seats against your contracted **bundled minimum**.
- ☐ Flag all users who:
    - Have left the company (reassign open deals, contacts, active **Sales Sequences**, **Meeting Links**, and **workflow notification recipients** before deactivating).
    - Have **Last Login > 60 days ago**.
    - Only log in to view dashboards or read emailed PDFs (eligible for **View-Only** seats).
- ☐ Downgrade flagged seats to **View-Only** and document exact *above-minimum* seat counts to remove at renewal in Tab 4 (`Billing_Waste_Calculator`).

---

## Pre-Renewal Downgrade Request Email Snippet (Send 45–60 Days Before Renewal)

```text
Subject: Renewal Review — Marketing Contact Tier & Seat Adjustment ([Portal ID])

Hi [HubSpot Account Manager],

Ahead of our upcoming renewal on [Renewal Date], we completed a portal billing audit and cleaned up our unsubscribed, bounced, and inactive marketing contacts ahead of our [Update Date] update cycle.

Our active marketing contact count is now [X,XXX], well below the [Target Tier] tier, and we have unallocated [N] additional paid [Sales/Service/Core] seats above our base plan minimum.

Please send an updated renewal order reflecting:
1. Marketing Contact tier adjusted to [Target Tier]
2. Paid seat count adjusted to [Target Seat Count]

Thank you,
[Your Name]
```

---

*Independent operational checklist. Verified against HubSpot Knowledge Base marketing-contacts billing mechanics. Not affiliated with or endorsed by HubSpot, Inc.*
