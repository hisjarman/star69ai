# Admin Command Center — Current UI Inventory (Initial Source Review)

**Review date:** 2026-12-05  
**Source reviewed:** `admin/index.html` on `main`  
**Status:** Initial markup inventory; not a complete behavioral/API audit  
**Purpose:** Establish a no-regression baseline before navigation or visual changes.

This document records the visible structure found in the current Admin Console markup. It does not claim that every action is functional or has passed authenticated production testing. The next audit pass must inspect `admin/admin.js`, all Worker routes, CSS dependencies, permissions and actual browser behavior.

## 1. Current top-level structure

- Administrator sign-in screen using Clerk.
- Command Center overview with refresh action, platform-connections panel, Retell webhook details and six KPI cards.
- A 14-tab navigation bar.
- Separate Pricing Catalog page at `admin/billing-catalog.html`.
- Client Workspace modal with customer profile, service allowance, Call Shield, notification controls, assigned resources, requests and calls.
- Restricted-console footer with server-side authorization notice.

## 2. Existing tabs mapped to the approved six-workspace model

| Current tab / route key | Current visible label | Target workspace | Existing visible responsibility |
|---|---|---|---|
| `customers` | Customers | Customer Operations | Create pending workspace, search/filter customers, account status and allowance controls, workspace access |
| `demos` | Demo requests | Customer Operations | Review discovery requests, demo status and demo-agent workflow |
| `support` | Support inbox | Customer Operations | Client support tickets and replies |
| `addons` | Upgrade requests | Customer Operations | Custom work/upgrade requests and fulfillment status |
| `agent-requests` | Agent changes | Receptionist Management | Review agent configuration change requests and quote/approval workflow |
| `phone-orders` | Phone orders | Receptionist Management | Review phone-number requests and written quote approval |
| `resources` | Agents & numbers | Receptionist Management | Sync Retell agents/numbers, assign resources, prompt workbench |
| `calls` | All calls | Quality & Compliance | Cross-customer call metadata review |
| `billing` | Billing events | Billing & Minute Vault | Stripe webhook/billing events |
| `flex-wallets` | Flex wallets | Billing & Minute Vault | Read-only prepaid wallet balances and payment activity |
| `setup-invoices` | Setup payments | Billing & Minute Vault | Verified setup-payment status and historical invoice records |
| `account-lifecycle` | Account lifecycle | Quality & Compliance | Cancellation/deletion requests and provider/data cleanup tracking |
| `security` | Security & traffic | Quality & Compliance | Worker-observed security events and traffic telemetry |
| `marketing` | Marketing outreach | Founder Tools (separate from customer workflows; role audit still required) | Prospect records and individually reviewed Resend email outreach |

**Additional standalone route:** Pricing Catalog → Billing & Minute Vault.  
**Overview elements:** platform connections, Retell webhook endpoint, inbound protection endpoint, customer/active-client/subscription/call-minute metrics, open-support and pending-upgrade shortcuts.  
**Cross-cutting modal:** Client Workspace → Customer Operations, with Receptionist Management, Quality & Compliance and notification settings embedded.

The first implementation uses the six target workspaces plus a separate Founder Tools group for Marketing outreach. Its final visibility remains subject to role/permission audit. The static JavaScript/API route audit is documented separately; authenticated behavior, roles, dependencies and deep links still require testing. Do not move, rename or remove tabs solely from this table.

## 3. Initial usability and design observations

Observed directly in the current HTML:

1. All 14 tabs are presented in one long horizontal navigation row. This creates a high scanning burden and does not communicate the operator's workflow.
2. The overview starts with connections and KPI cards, but has no clearly prioritized “Needs attention” queue or operator checklist.
3. The platform connection copy describes “live status” but the operator manual correctly warns that configured credentials do not prove successful end-to-end transactions or calls. The UI needs explicit evidence labels and explanations.
4. The HTML loads `portal.css`, `readability.css` and extensive page-level inline styles. The stylesheet cascade and shared design-token usage need consolidation during the visual-foundation phase.
5. The current admin font import uses DM Sans and DM Mono. The approved Star69AI system is Manrope for interface text, Michroma for major headings and selective IBM Plex Mono for technical labels. Confirm shared font loading before replacing imports.
6. The header wordmark is rendered at a fixed 280px width (capped by viewport) and should be reviewed for a compact, responsive Command Center header.
7. The Customer Workspace modal combines profile, plan/allowance, Call Shield, notification settings, assigned resources, requests and calls. It needs clearer sections and contextual help, while preserving all fields and server behavior.
8. The current `main` markup contains a stale Flex label of **$0.65/minute** in the workspace allowance selector. PR #406 contains the approved source correction to **$0.49 per started minute**, but PR #406 is separate and must be reviewed/merged independently. Do not treat this inventory note as a price authority; use current approved pricing records and handoff.
9. The page contains extensive operational explanation in small helper copy. Keep the safety information, but move it into well-structured guidance, contextual help and expandable detail without making essential warnings hard to find.
10. The current page includes an automatic call-summary email toggle. The canonical manual and current privacy/retention rules must be reconciled before exposing or enabling any call-content feature; do not assume a UI toggle means the feature is approved or active.

## 4. Required next audit pass

Before implementation changes, inspect and record:

- Every tab-switching handler and direct-link behavior in `admin/admin.js`.
- Every fetch/API route called by each tab and its matching Cloudflare Worker route.
- All save, delete, provider-sync, email-send, prompt-test/publish and billing-related actions, including confirmation and authorization behavior.
- CSS files imported by `admin/index.html`, shared tokens, breakpoints, overrides and duplicate rules.
- Admin role enforcement, server-side authorization, tenant boundaries, audit/event logging and sensitive-data handling.
- Empty, loading, error, success, disabled and partial-failure states.
- Current responsive behavior at 360px, 768px and 1280px.
- Whether every procedure in the Admin Console Operations Manual matches the current controls.

Deliver an action-to-route matrix with evidence labels: source-verified, configured in production, tested end to end, not tested, or blocked. No visual reorganization should remove or silently change a current action.

## 5. No-change boundary for this inventory

This is a source-reading artifact only. No Admin Console application code, CSS, Worker, D1, customer data, billing, Retell agent, phone number, email or production setting was changed. Authenticated browser testing and provider end-to-end testing remain outstanding.
