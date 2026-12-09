# Standard: HubSpot Property, Workflow & Permissions Governance

**Purpose:** Prevent a freshly cleaned HubSpot portal from decaying back into chaos over the next 6–12 months. Adopt as your internal "Rules of the Portal."

---

## 1. Naming Conventions

### Workflows
Format: `[HUB] | [OBJECT] | [PURPOSE] | [STATUS]`

| Prefix | Meaning | Example |
|---|---|---|
| `MKT` | Marketing Hub (leads, forms, nurture, billing) | `MKT \| Contact \| Demo Form MQL Routing \| LIVE` |
| `SLS` | Sales Hub (deals, pipeline, rep alerts) | `SLS \| Deal \| Stale Deal 14-Day Alert \| LIVE` |
| `CS` | Service / Customer Success (onboarding, renewals) | `CS \| Deal \| Closed-Won Onboarding Ticket \| LIVE` |
| `OPS` | RevOps / Data Hygiene / Sync / Billing | `OPS \| Contact \| Non-Marketing Cleanup Queue \| LIVE` |
| `QUARANTINE` | Paused awaiting Day-30 deletion | `[QUARANTINE 2026-12-09] Legacy Webinar Sync` |

### Lists / Segments
Format: `[TEAM] - [TYPE] - [PURPOSE]`

- `OPS - Billing - Unsubscribed & Bounced Marketing Contacts`
- `MKT - Suppression - Active Customers & Open Opportunities`
- `SLS - View - Inbound Leads Unworked > 24h`

### Custom Properties
- **Mandatory Description:** Every custom property MUST include: (1) who owns it, (2) what populates it (Form, Workflow, Integration, Manual), and (3) which dashboard or process depends on it.
- **Field Type Rule:** Never create a Single-Line Text field for anything that will be grouped on a dashboard (use Dropdown Select, Multiple Checkboxes, Number, or Date Picker).
- **Group Hygiene:** Assign every custom property to an intentional Property Group (`RevOps - Attribution`, `Sales - Qualification`, `Billing - ERP Sync`)—never dump fields into default catch-all groups.

---

## 2. Role & Permission Guardrails (`Settings > Users & Teams`)

| Permission | Super Admin (2–3 Max) | RevOps / Ops Admin | Sales / Marketing Manager | Standard Rep / User |
|---|---|---|---|---|
| **Super Admin** | Allowed | No | No | No |
| **Edit Property Settings** | Allowed | Allowed | No (use intake form) | No |
| **Set Marketing Contact Status** | Allowed | Allowed | Restricted / Ops only | No |
| **Bulk Delete CRM Records** | Allowed | Allowed (with backup) | No | No |
| **Export Full CRM Database** | Allowed | Allowed | Scoped team view | No |
| **Create / Edit Live Workflows** | Allowed | Allowed | Sandbox / Review | No |
| **Connect Apps / Private Apps** | Allowed | Allowed (with IT sign-off) | No | No |

---

## 3. New Custom Property Intake Request (5-Question Form)

Require team members to answer these 5 questions (via Slack form, Jira, or HubSpot ticket) before RevOps creates any new custom property:

1. **Business Question:** What specific decision, routing rule, or report cannot be answered with an existing HubSpot property?
2. **Existing Property Check:** Did you check `Settings > Properties` to verify a similar field does not already exist?
3. **Object & Field Type:** Contact, Company, Deal, or Ticket? Dropdown, Number, Date, or Text? (If Dropdown, list exact options.)
4. **How Will It Be Populated?** Form, Workflow, External Integration, or Manual Rep Entry?
5. **Owner:** Who owns auditing this field's fill rate during our quarterly review?

---

## 4. Permanent Operating Cadence

- **Monthly (30 min — 5 days before your monthly update date):** Run `artifacts/checklist_billing_audit.md`, schedule non-marketing cleanups, and check headroom under your Maximum Marketing Contacts cap.
- **Quarterly (2 hours):** Re-score `hubspot_audit_and_billing_workbook.xlsx`, clear 30-day quarantined workflows, archive `Usages = 0` properties, and audit paid seat logins.

---

*Independent governance standard. Not affiliated with or endorsed by HubSpot, Inc.*
