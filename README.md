# Star69AI

**Star69AI — Communications, Evolved.**

Star69AI is a managed AI receptionist service for U.S.-based local service businesses. We configure, customise, test, monitor and improve AI phone receptionists, with a human in the loop for review, exceptions and production-critical decisions. Customers do not have to build prompts or manage the underlying voice platform.

- Website: https://star69ai.com
- Demo request: https://star69ai.com/get-started.html
- Repository: https://github.com/hisjarman/star69ai
- Operator / invoicing name: SIMIAPP CLOUD
- Founder: Solomon Jarman

## Current commercial source of truth — 2026-12-10

This section reflects the founder-confirmed offer. The dated commercial section at the top of `project-context/PROJECT_HANDOFF.md` is authoritative if this README and another document ever disagree.

| Membership | Monthly price | Included voice minutes |
|---|---:|---:|
| Apollo · Launch | $49 | 200 |
| Solaris · Growth | $99 | 400 |
| Atlas · Scale | $249 | 1,000 |
| Olympus · Enterprise | $499 | 2,000 |

- No setup fee. Standard onboarding and initial configuration are included.
- One standard business phone number is included with each paid membership. Its provider cost is tracked internally and is not billed a second time as a separate line item.
- Included minutes reset at paid renewal and do not roll over. Consume included minutes first, then Minute Vault minutes.
- Minute Vault: any positive whole-minute quantity at $0.33 per base minute. A single purchase of 600 or more base minutes receives a 10% bonus. Purchased and bonus minutes do not expire.
- Maximum committed customer balance: 5,000 minutes, including pending and reserved minutes.
- Customers can request plan changes through Star69AI support; any change is confirmed before it takes effect.
- Eligible, separately billable telecommunications costs are based on provider-confirmed actuals and calculated at actual cost plus a 15% markup. This is a 15% markup, not a 15% gross margin.
- The first standard number and provider costs covered by the included membership allowance are not billed again.
- Manual top-up is the default. Additional metered usage requires affirmative opt-in and a customer-set monthly cap; when the allowance or cap is exhausted, the configured fallback applies.
- Stripe is the approved customer billing processor. The intended invoice presentation separates **Managed AI Receptionist Service** from **Voice & Telecommunications**. No fixed recurring price allocation between those components has been approved; do not invent one.
- No live checkout, automatic overage, telecom usage invoice creation, production migration or billing launch gate is enabled by this release.

## Service scope

Depending on membership, customer configuration and provider availability, Star69AI can configure:
- A receptionist with approved business FAQs and caller/lead capture.
- Call summaries, transcripts and email lead notifications where enabled and authorised.
- Business-hours handling, routing and escalation rules.
- Calendar, CRM and workflow integrations within the selected membership.
- Launch testing, routine health monitoring, review of flagged exceptions and agreed improvements.

“Human in the loop” means Star69AI configures approved call flows, tests representative conversations, monitors available health signals, reviews reported or flagged exceptions, and applies improvements within scope. It does not mean a live human answers every call or that a 24/7 staffed response desk is included.

The initial onboarding focus is U.S.-based local service businesses such as roofing, plumbing, HVAC, cleaning, landscaping, moving, junk removal and basic automotive services. Healthcare is excluded from the initial service scope. Capabilities depend on customer configuration, written scope and third-party provider availability.

## Billing implementation status

Customer checkout and billing automation remain closed until the complete payment and provider-cost lifecycle is tested.

- Stripe remains the approved processor, but new membership checkout is fail-closed.
- PayPal setup/membership checkout is retired and is not the customer billing path.
- The core telecom ledger and number-inventory migrations have been applied only to isolated staging D1. The separate call-cost snapshots migration is added in this branch and remains unapplied pending staging acceptance tests; no production migration has been applied.
- Retell call-cost snapshot capture is implemented behind the Worker variable `TELECOM_COST_CAPTURE_ENABLED=true`; the feature is disabled unless explicitly enabled after the migration and staging verification.
- Captured Retell cost snapshots are internal provider-cost evidence only. They do not create invoice items, debit a wallet, charge a customer or classify a call as billable.
- Transferred calls can accrue additional telephony cost after `call_ended` and `call_analyzed`. The later `transfer_ended` cost snapshot is retained separately; snapshots must never be summed. Reconciliation must use the latest provider-confirmed cumulative snapshot for the call.
- The Retell `transfer_ended` event is not in the default event list. Agent webhook configuration still needs a separately reviewed rollout before final transferred-call reconciliation can be considered complete.
- Stripe invoice-item creation, provider invoice reconciliation, consent/cap enforcement for variable telecom charges, and staging acceptance tests remain unfinished.
- Never describe estimates as actual provider costs. Never create a usage charge until the source event, provider-confirmed amount, customer eligibility, included allowance, consent and cap have been reconciled.

## Architecture

| Component | Responsibility |
|---|---|
| Cloudflare Pages | Public website, customer portal and admin frontend |
| Cloudflare Workers | Server-side API and provider integrations |
| Cloudflare D1 | Application, customer, call, support and billing records |
| Clerk | Customer and administrator authentication |
| Retell AI | Voice agents, call events, phone-number and usage infrastructure |
| Stripe | Approved customer billing processor; new checkout remains gated |
| Resend | Branded transactional email |
| Formspree | Backup processing for public discovery intake |

The public website is deployed from the repository root through Cloudflare Pages. The platform API Worker is `avr-platform-api`. The separate Trust Lab Worker remains independent. Do not introduce Render or restore obsolete Manus deployment paths.

## Repository guide

- Root HTML/CSS/JavaScript — public website and content.
- `client/` — customer portal frontend.
- `admin/` — agency administration frontend.
- `cloudflare/platform-worker.js` — customer/admin API, authentication, billing and voice-provider integration.
- `cloudflare/telecom-cost-ledger.mjs` — pure Retell cost snapshot normalisation and webhook idempotency helpers.
- `cloudflare/migrations/` — additive D1 migrations. SQL migrations are separate operations and are never applied automatically by a site or Worker deployment.
- `docs/` — implementation notes and technical standards.
- `project-context/PROJECT_HANDOFF.md` — current product decisions, architecture notes, release gates and known limitations.

## Development and release rules

1. Read `project-context/PROJECT_HANDOFF.md`, `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md`, and this README before substantial changes.
2. Work on a dedicated feature branch. Inspect the diff and run relevant tests before opening a PR.
3. Do not merge to `main` without the founder's explicit approval.
4. Keep secrets out of source control. Use Cloudflare Worker secrets and environment-specific bindings.
5. Keep staging isolated from production Clerk, Stripe, Retell and D1 resources.
6. A Pages or Worker deployment does not apply a D1 migration.
7. Keep billing launch gates closed until subscription lifecycle, provider cost reconciliation, invoice itemisation, duplicate-event protection, consent/cap enforcement, number assignment, fallback, refunds/credits and tenant isolation pass staging acceptance.
8. Never describe a capability as live, billable or production-ready unless deployment and end-to-end behaviour have been verified.

## Quality and content standards

All new pages and material edits must follow:
- `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md`
- `docs/STAR69AI_BRAND_LANGUAGE_GUIDE.md`

Public legal pages must describe actual product behaviour and must not imply that optional recording, transcription, SMS, automatic overage or a provider integration is active for every customer. Do not claim legal compliance, certification, guaranteed uptime or guaranteed response times without verified evidence.
