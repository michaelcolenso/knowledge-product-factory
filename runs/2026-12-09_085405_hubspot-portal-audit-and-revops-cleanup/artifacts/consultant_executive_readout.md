# [YOUR AGENCY / CONSULTANT NAME]
## HubSpot Portal Health Audit & 30-Day Safe Cleanup Readout

**Prepared For:** `[Client Company Name]` (`Portal ID: [XXXXXX]`)
**Prepared By:** `[Your Name / Firm Name]`
**Audit Date:** `[YYYY-MM-DD]` | **Read-Only Assessment (Zero Production Changes Made)**

---

## 1. Executive Summary

We audited `[Client Company Name]`'s HubSpot portal across 6 operational pillars (42 checks) using read-only inspection and stakeholder interviews with `[Sales / Marketing / CS / Finance]`.

- **Overall Portal Health Score:** **`[XX] / 100`** (`[Healthy / Drifting / High Debt]`)
- **Critical (Score 0) Findings:** **`[N]`**
- **Recoverable Annual HubSpot Billing Waste:** **`$[X,XXX] / year`** (Marketing contact tier + unused paid seats)
- **Next Contract Renewal Date:** **`[YYYY-MM-DD]`** *(Action required by `[Renewal - 45 days]`)*

### Bottom-Line Diagnosis
`[2–3 sentences translating technical findings into business terms: e.g., "Your portal does NOT need a costly rebuild. However, 3,200 unsubscribed/inactive marketing contacts and 4 unused Sales seats are inflating annual SaaS spend by ~$7,800/yr, while 19 workflows with active errors and 240 empty custom properties are eroding leadership trust in pipeline dashboards."]`

---

## 2. Six-Pillar Health Scorecard

*(Copy exact rollup values from Tab 2 `Executive_Dashboard` of `hubspot_audit_and_billing_workbook.xlsx`)*

| Pillar | Weight | Pillar Score (%) | Status | Primary Business Impact |
|---|---:|---:|---|---|
| 1. Data Model, Associations & Duplicates | 20% | `[XX]%` | `[Red/Amber/Green]` | `[e.g., 11% duplicate contacts inflating MQL count]` |
| 2. Properties & Schema Sprawl | 15% | `[XX]%` | `[Red/Amber/Green]` | `[e.g., 210 custom fields at <2% fill rate]` |
| 3. Workflows & Automation Integrity | 20% | `[XX]%` | `[Red/Amber/Green]` | `[e.g., 14 error workflows; 2 conflicting lead routers]` |
| 4. Marketing Contacts & Seat Billing | 20% | `[XX]%` | `[Red/Amber/Green]` | `[e.g., No max cap; 2,800 bounced/unsub contacts billed]` |
| 5. Pipelines, Lifecycle & Reporting | 15% | `[XX]%` | `[Red/Amber/Green]` | `[e.g., 38% open deals have past-due close dates]` |
| 6. Integrations & Permissions | 10% | `[XX]%` | `[Red/Amber/Green]` | `[e.g., 9 Super Admins; unrestricted property creation]` |
| **OVERALL WEIGHTED SCORE** | **100%** | **`[XX.X] / 100`** | **`[Status]`** | **Clean in Place Recommended (30-Day Sprint)** |

---

## 3. Immediate Cash Recovery (Billing & Seat Audit)

| Savings Lever | Current State | Recommended Action | Est. Monthly Savings | Est. Annual Savings |
|---|---|---|---:|---:|
| Marketing Contacts Tier | `[X,XXX]` billed (`[Y,YYY]` unsub/bounced/inactive) | Schedule non-marketing cleanup before `[Update Date]` + request tier downgrade before `[Renewal Date]` | `$[XXX]` | `$[X,XXX]` |
| Unused Paid Seats | `[N]` Sales/Core seats inactive >60d | Downgrade to View-Only & remove at renewal | `$[XXX]` | `$[X,XXX]` |
| **TOTAL ESTIMATED SAVINGS** | — | — | **`$[XXX]/mo`** | **`$[X,XXX]/yr`** |

---

## 4. Top 5 Prioritized Risks & Remediation Plan

| Priority | Finding | Business Risk | Safe Fix (Dependency Order) | Est. Effort |
|---|---|---|---|---|
| **P1** | `[e.g., No Max Marketing Contact Cap + 2,800 dead contacts]` | Automatic tier overage charge | Schedule non-marketing cleanup + enable cap (Stage 2) | 2 hrs |
| **P1** | `[e.g., 2 workflows overwriting Lead Status]` | Broken speed-to-lead & rep distrust | Map dependencies, quarantine legacy WF for 30d (Stage 4) | 4 hrs |
| **P1** | `[e.g., Missing ERP/HubSpot source-of-truth]` | Sync loops overwriting customer status | Lock field-level sync authority before deduping (Stage 3) | 4 hrs |
| **P2** | `[e.g., 185 custom properties with Usages = 0]` | Cluttered rep UI & broken reporting | Archive `Usages = 0` after integration check (Stage 5) | 6 hrs |
| **P2** | `[e.g., 1,200 duplicate contact pairs]` | Inflated attribution & double outreach | Export backup, pilot 50 pairs, merge cleanly (Stage 6) | 6 hrs |

---

## 5. Proposed 30-Day Dependency-Safe Cleanup Roadmap

- **Week 1 (Backup & Billing Stops):** Full object + schema backup; non-marketing cleanup scheduled; seat downgrades; Max Marketing Contacts cap enabled.
- **Week 2 (Data Model & Workflow Quarantine):** Sync source-of-truth locked; deal stage exit criteria enforced; error workflows repaired; unused workflows moved to 30-day Quarantine folder.
- **Week 3 (Properties & Safe Deduplication):** Synonym properties consolidated via 50-record pilot; `Usages = 0` properties archived; safe duplicate merges executed.
- **Week 4 (Reporting & Governance Handover):** Executive dashboards rebuilt; permissions locked down; naming standard & monthly billing SOP handed off to internal team.

---

## 6. Decisions Needed to Kick Off Cleanup

1. Approve scheduling `[Y,YYY]` unsubscribed/bounced/inactive contacts as non-marketing ahead of `[Update Date]`.
2. Approve 30-day Workflow Quarantine for `[N]` zero-enrollment legacy workflows.
3. Confirm whether `[Client Company Name]` will execute the 30-day cleanup in-house using this roadmap or engage `[Your Agency Name]` under the attached fixed-price Cleanup Sprint SOW.

---

*White-label consultant template from The HubSpot Portal Audit & Safe Cleanup System. Customize with your firm's branding and exact portal findings. Not affiliated with HubSpot, Inc.*
