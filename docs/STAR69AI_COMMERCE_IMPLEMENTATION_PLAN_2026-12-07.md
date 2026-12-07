# Star69AI Commerce & Fulfillment — Rolling Assessment

**Assessment refreshed:** 2026-12-07  
**Repository:** `hisjarman/star69ai`  
**Assessment branch:** `plan/star69ai-commerce-autonomy-2026-12-07`  
**Main commit inspected:** `754ad878b158baf779a0364e8d12c22597c6bbe0`  
**Production Worker:** `avr-platform-api`  
**Production D1:** `avr-trust-lab` (`6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`)  
**Status:** Assessment only. No code, database, payment, provider, secret, or production setting was changed.

## 1. Executive assessment

The production database now confirms that the core monthly membership and three approved one-time minute bundles are present in the active catalog with Stripe product/price references. That is stronger evidence than repository copy alone. It does **not** establish that the complete customer purchase journey is live or that checkout and service activation have been independently exercised.

The full commerce system is still incomplete. Automatic-top-up schema exists but no customer has configured it and the Worker has no complete customer-facing off-session top-up lifecycle. Prepaid catalog entries are draft and unpriced in Stripe. No add-on entries are present in production D1. The add-on checkout implementation creates a separate Stripe subscription for each individual add-on, rather than one consolidated recurring add-on subscription containing multiple itemized products. The phone-number workflow is still manual after customer approval.

**Release position:** do not enable automatic top-up, prepaid self-checkout, recurring add-on self-checkout, or automated number fulfillment until their complete purchase → payment → entitlement → fulfillment → cancellation/reconciliation journeys pass isolated staging acceptance. Do not change existing customers, agreements, balances, or legacy plan entitlements.

## 2. Approved commercial policy

These are the current recorded commercial rules. Do not silently alter them.

- Monthly managed membership: **$99/month, 400 included voice minutes per paid monthly period**.
- Included minutes are consumed first and expire at the end of the paid period.
- Purchased Minute Vault credits never expire: **100 minutes/$49; 300 minutes/$129; 600 minutes/$234**.
- No automatic overage and no recurring minute-bundle renewal.
- Automatic top-up is a separate optional feature, off by default. It must award a 10% minute bonus only after a successful automatic bundle payment. Manual bundle purchases receive no bonus.
- One-time setup: **$69 through PayPal only**. Monthly Stripe membership checkout is permitted only after server-side verification of the setup capture. Setup fee must not be charged again through Stripe.
- Prepaid memberships are PayPal one-time payments, with setup waived. Current recorded offers are **$495 for six months (one month free)** and **$990 for twelve months (two months free)**. Reconfirm against the latest founder-approved policy before publishing checkout; never convert prepaid into a Stripe recurring membership.
- Stripe handles monthly membership, minute bundles, and recurring add-ons. PayPal handles the $69 setup and prepaid membership payments.
- Retell is the only phone-number/voice provider integration. Do not add a separate Twilio integration or silently fall back to another provider.
- No numeric recurring add-on prices are approved except where a later founder-approved catalog/PR establishes a specific price. Keep unpriced items quote-only/draft.
- The first standard local number is intended to be included in membership. Do not bill a recurring number add-on until the included-number entitlement is used or the customer explicitly orders an additional/premium number.

## 3. Fresh production read-only findings

Cloudflare account inspection found the production Worker `avr-platform-api` and D1 database `avr-trust-lab`. The latest listed Worker deployment was created **2026-12-07 02:35 UTC** with one version receiving 100% traffic. The script settings read did not return the two customer-controlled launch flag variables by those names; confirm exact production launch configuration with the deployed Worker settings/API before changing anything. No secret values were read.

### Production D1 catalog snapshot

| Catalog key | Current D1 status | Price | Entitlement | Stripe product/price refs |
|---|---|---:|---:|---|
| `membership_standard` | active, public | $99/month | 400 included minutes | Present |
| `minutes_100` | active, public | $49 one-time | 100 purchased minutes | Present |
| `minutes_300` | active, public | $129 one-time | 300 purchased minutes | Present |
| `minutes_600` | active, public | $234 one-time | 600 purchased minutes | Present |
| `membership_prepaid_6` | draft, private | $495 / 6 months | 400 per paid month | Missing |
| `membership_prepaid_12` | draft, private | $990 / 12 months | 400 per paid month | Missing |
| legacy `minutes_50`, `minutes_1200`, `minutes_2500` | retired, private | legacy | legacy | Missing |

The production D1 catalog contains no recurring add-on rows. Counts from read-only aggregate queries: automatic-top-up settings **0**, automatic-top-up attempts **0**, phone-number orders **0**, prepaid membership terms **0**. The production D1 schema includes `avr_customer_auto_topup_settings`, `avr_customer_auto_topup_attempts`, `avr_customer_addon_entitlements`, and `avr_phone_number_orders`. The top-up settings table includes package key, threshold, monthly limit, 10% bonus percent, consent version and consent timestamp; the attempt table includes payment intent, idempotency key, base/bonus/total minutes, amount, period and status. These are schema foundations, not proof of a working payment process.

No customer-specific rows or personal data were inspected. The above counts and catalog rows were read-only; D1 reported zero rows written.

## 4. Status by feature

| Feature | Status | Evidence / remaining gap |
|---|---|---|
| $99 / 400-minute monthly offer | **Production catalog verified** | Active/public D1 catalog row and Stripe references. Must still verify full live customer checkout and billing-cycle entitlement. |
| 100 / $49, 300 / $129, 600 / $234 bundles | **Production catalog verified** | Active/public D1 rows and Stripe references. Must still verify payment webhook, exactly-once credit, refunds/disputes and expiry behavior end to end. |
| Included-minute expiry and source-priority wallet | **Partially implemented / PR review** | PR #463 contains expiring included-period ledger, included-first reservations, purchased-credit separation, five-minute company-funded courtesy buffer, and fail-closed Retell inbound controls. PR #463 remains open and branch-only per its handoff; staging and real inbound acceptance remain outstanding. |
| Automatic top-up | **Schema foundation only; not operational** | Production tables exist, but no settings or attempts. Main Worker has no complete off-session top-up settings/trigger/payment/reconciliation routes. Main handoff explicitly disables auto bundle renewal and overage. |
| Prepaid six-/twelve-month membership | **Draft / not purchasable** | D1 rows $495/$990 are draft/private without Stripe IDs (PayPal does not require Stripe IDs, but public status is still draft). PayPal capture/entitlement code exists; zero terms in D1. Need test sandbox verification and term-end lifecycle. |
| Add-on catalog | **Not present in production D1** | Separate branch seeds 13 recurring and 12 quote-only catalog records, all draft/private and unpriced. Branch is 28 commits ahead and 94 behind main; do not merge wholesale. |
| Add-on customer UI | **Partially implemented / disconnected** | Client JS fetches catalog and filters recurring add-ons, but Worker catalog route returns only active public membership and one-time minute bundles. Therefore recurring add-ons are not returned to the marketplace. |
| Recurring add-on billing | **Partially implemented, wrong subscription model for requested UX** | `createCustomerControlledAddonCheckout` at `POST /api/client/billing/customer-controlled/addon-checkout` creates a Stripe Checkout Session with `mode=subscription` for each add-on. It can create a new subscription per item. This is not a single consolidated add-on subscription with multiple line items. |
| Add-on entitlements/webhook | **Foundation exists** | `avr_customer_addon_entitlements` stores Stripe subscription and subscription-item IDs; webhook maps add-on key and subscription items. Needs consolidation, idempotency, cancellation and fulfillment state verification. |
| Phone number order request/quote | **Partially implemented** | Client routes `GET/POST /api/client/phone-number-orders`; admin `GET /api/admin/phone-number-orders` and `PATCH /api/admin/phone-number-orders/:id`. Customer approval endpoint exists. |
| Phone number provider fulfillment | **Manual; not automated** | Admin `purchased` transition requires manually supplied E.164 number and verifies with Retell `GET /get-phone-number/{number}`. It does not call Retell `POST /create-phone-number`. |
| Phone number recurring rental billing/release | **Not implemented end-to-end** | Order table stores provider/retail monthly cents and billing timestamp, but there is no complete recurring subscription-item lifecycle and release/cancel reconciliation. |
| Setup fee and monthly onboarding sequence | **Code path present; staging acceptance not proven** | Current customer-controlled Stripe checkout sets setup fee to zero and requires a paid PayPal setup record before initial monthly membership checkout. Onboarding UI describes the PayPal-first sequence. Keep legacy checkout paths from bypassing this requirement. |
| Production checkout live status | **Not fully live-verified** | Worker is deployed and production catalog rows are active, but launch flags were not present in the inspected script-settings vars response; no authenticated customer checkout was performed. Do not equate catalog status with a successful end-to-end customer purchase. |

## 5. Repository / branch / PR coordination

### Current main
- Inspected main at `754ad878b158baf779a0364e8d12c22597c6bbe0`.
- Read `project-context/PROJECT_HANDOFF.md`, `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md`, `client/client.js`, `client/index.html`, `cloudflare/platform-worker.js`, and `tests/unified-99-membership-billing-schema.test.py`.

### Existing work to reuse, not blindly merge
- **PR #463** — `fix/400-minute-expiry-2026-12-06`: open. Compared with main: 114 commits ahead, 3 behind. Contains the core 400-minute expiry, Minute Vault, minute-only billing and call reservation improvements plus migrations/tests. Reconcile its divergence and inspect latest CI/head before any merge; do not merge stale side branches into it without conflict analysis.
- **Branch `feat/400-minute-bundles-auto-topup-2026-12-06`**: 31 commits ahead, 3 behind and divergent. Its current Worker/client contain stale 200-minute assumptions; it must not be merged or cherry-picked as a unit. The auto-top-up migration is a foundation, not a complete feature. Port only individually reviewed schema ideas/tests after rebasing and reconciling the 400-minute policy.
- **Branch `feature/retell-optional-addons-catalog-2026-12-02`**: 28 ahead, 94 behind; contains a migration seeding 13 recurring and 12 quote-only items, all draft/private/unpriced. Do not merge wholesale. Reuse only catalog keys and scope descriptions after rebasing and reviewing dependencies.
- **PR #466**: open proposal for Retell Verified Phone Number protection at $11.50/month per eligible U.S. number (based on cited $10 provider reference cost plus 15%). No number enrollment, Worker, Stripe, D1 or provider changes. Treat as a proposed item, not a live offering.
- **Branch `feat/client-live-catalog-retell-number-orders-2026-12-07`**: one commit ahead of main; client quote/approval UI only. Worker fulfillment remains manual. No PR identified in this inspection.
- **Assessment branch**: this branch, two commits ahead of main before this refresh.
- No dedicated `commerce-builder` or `commerce-verification` branch was present at this inspection. Scheduled Builder/Verification tasks have not yet published branch commits or handoff notes. Do not invent progress; read their branches/PRs again on the next assessment.

## 6. Priority implementation plan and acceptance criteria

### P0 — Freeze one consistent commercial source and protect launch

**Files / areas**
- `docs/UNIFIED_99_MEMBERSHIP_BILLING_IMPLEMENTATION.md`
- `cloudflare/platform-worker.js`
- `cloudflare/migrations/*`
- `checkout.html`, `client/index.html`, `client/client.js`, `pricing.html`, `terms.html`
- `project-context/PROJECT_HANDOFF.md`
- `.github/workflows/unified-99-membership-billing-validation.yml`

**Work**
1. Reconcile PR #463 with current main; preserve 400-minute and bundle prices; preserve existing legacy agreements.
2. Ensure public pricing, checkout, Worker catalog, D1 catalog, terms and onboarding all agree.
3. Verify server-side PayPal $69 setup capture before monthly Stripe membership; setup line item in Stripe must remain $0. Prepaid uses PayPal one-time payment and setup waived.
4. Keep dual launch guard `CUSTOMER_CONTROLLED_BILLING_ENABLED` + `CUSTOMER_CONTROLLED_BILLING_LAUNCH_APPROVED` fail-closed. Do not change flags during assessment.
5. Complete staging isolation: staging Worker, D1, Clerk, Stripe test mode, PayPal sandbox and Retell mock/test account. PR #399 documents incomplete staging Worker/secrets.
6. Make checkout success page and customer dashboard show payment verification vs actual service activation separately.

**Acceptance**
- Test customer monthly path: demo approval → PayPal $69 capture → server verifies capture → Stripe $99 monthly checkout → signed webhook grants exactly 400 included minutes and activates correct paid period.
- Test prepaid path: PayPal one-time $495/$990 capture, setup waived, no Stripe subscription, correct 6/12-month term and 400 included minutes per paid month.
- Replayed or mismatched payment events do not duplicate membership, invoices, setup capture or minute grants.
- Existing customer records, agreements and Minute Vault balances remain unchanged.

### P1 — Complete Minute Vault and automatic top-up

**Files / areas**
- `cloudflare/platform-worker.js`
- `cloudflare/schema.sql`
- Existing `20261206_400_minute_auto_topup_foundation.sql` (branch-only; review/rebase before reuse)
- `20261206_minute_bundle_only_billing.sql`
- New additive migration for any missing payment method/attempt/consent/recovery fields
- `client/index.html`, `client/client.js`, `admin/index.html`, `admin/admin.js`
- `tests/unified-99-membership-billing-schema.test.py`, `tests/unified-99-public-checkout.test.py`, new automatic-top-up workflow tests and CI workflow

**Routes to add/complete**
- Customer settings read/update for automatic top-up (e.g. `GET/PUT /api/client/billing/customer-controlled/auto-topup`).
- Secure SetupIntent/PaymentMethod authorization path using Stripe SetupIntent or an equivalent Stripe-supported off-session consent flow; never store raw card data.
- Internal trigger/queue/cron path that atomically reserves one attempt when purchased+included available balance crosses the selected threshold.
- Stripe off-session PaymentIntent creation with deterministic idempotency key; webhook processing for success, processing, requires_action, decline, refund/dispute and replay.
- Customer attempt history and admin reconciliation view.

**Required behavior**
- Off by default. Customer chooses 100/$49, 300/$129 or 600/$234 package and a threshold; customer explicitly authorizes off-session charges and sees the 10% bonus and monthly spend limit.
- Monthly limit is customer-selected or a safe explicit preset with a hard maximum; do not invent a default dollar limit without founder approval.
- On successful payment only, credit purchased base minutes plus exactly 10% bonus as a separate auditable credit component. Define rounding once (integer seconds/minutes) and test all bundles.
- Pending/requires-action/failed payments grant zero minutes. Do not endlessly retry or create negative balance.
- Concurrency, duplicate triggers and webhook retries cannot create duplicate PaymentIntents or credits. Monthly cap must be enforced atomically.
- Disable switch stops future attempts immediately; in-flight attempts reconcile without duplicate charge.
- Manual one-time bundle purchase never earns automatic bonus. No automatic overage and no automatic recurring bundle renewal.

**Acceptance**
- Tests for opt-in consent snapshot/version, saved payment method ownership, SCA/3DS-required, decline, expired card, provider timeout, duplicate webhook, concurrency, threshold crossing, cap reset by billing period, refund/dispute and disable behavior.
- Customer dashboard displays enabled state, selected package, threshold, cap/spend, last attempt, next action and failure message.
- No real charge in tests; use Stripe test mode and mocked webhook replay.

### P2 — Prepaid membership

**Files / areas**
- `cloudflare/platform-worker.js` PayPal order creation/capture and `recordCustomerControlledPrepaidMembership`
- `avr_billing_catalog` migration / seed
- `checkout.html`, `client/client.js`, `client/index.html`
- prepaid tests and staging workflow

**Work**
1. Validate $495/6-month and $990/12-month current approval, one-month/two-month free math and waived $69 setup.
2. Move prepaid catalog entries from draft to public only after PayPal sandbox tests, legal copy and end-of-term behavior are accepted. Stripe product/price IDs are not required for PayPal prepaid if the code uses server-owned catalog amount validation.
3. Ensure PayPal order/capture amount, currency, customer, cadence and catalog key are checked server-side; persist immutable payment references.
4. Ensure exact term starts after successful capture, with 400 included minutes per paid month and correct expiry at each paid period boundary.
5. At term end, stop included service unless renewed; preserve purchased Minute Vault credits and require an active paid entitlement to use them.

**Acceptance**
- Sandbox test of both cadences, capture replay, wrong amount/currency, abandoned order, refund/dispute, webhook delay, term boundary, no Stripe subscription and no setup charge.
- Dashboard clearly displays paid-through date, monthly included-minute expiry, renewal status and receipt.

### P3 — Build the consolidated recurring add-on subscription and catalog

**Billing design**
Create **one dedicated Star69AI Add-ons subscription per customer** in Stripe, separate from the base membership. Each recurring add-on is a separate Stripe Subscription Item on that single add-ons subscription. This matches the requested itemized recurring add-on bill and also supports prepaid customers who have no Stripe membership subscription. Never create one subscription per add-on. If a customer has several add-ons, their invoice shows each item separately under the single add-ons subscription.

**Files / routes**
- `cloudflare/platform-worker.js`: replace per-item Checkout Session subscription creation in `createCustomerControlledAddonCheckout`; introduce add-on subscription create/update/cancel helpers and safe subscription-item add/remove.
- Existing `POST /api/client/billing/customer-controlled/addon-checkout` can become an authenticated request/confirmation path, or add a dedicated add-on subscription-item endpoint. Keep customer consent and price snapshot.
- Update `GET /api/client/billing/customer-controlled/catalog` to return active/public fixed-price recurring add-ons and quote-only entries separately, but only once fully published. Do not expose draft rows.
- Stripe webhook: map the single add-ons subscription and every subscription item to the right customer entitlements; reconcile item additions, removals, invoices, payment failure, pause and cancellation.
- D1 additive migration: customer-level add-on subscription ID/status/billing anchor and item-level idempotency/fulfillment/cancellation/reconciliation fields. Existing `avr_customer_addon_entitlements` already has subscription ID, subscription item ID and price ID; evolve it additively.
- Client UI: `client/index.html`, `client/client.js`, styling under existing Mission Control standards. Admin: `admin/index.html`, `admin/admin.js`.

**Candidate catalog (13 recurring, currently draft/unpriced)**
1. SMS Automation — fixed management fee plus separately disclosed/metered SMS provider usage; no unmetered SMS promise.
2. Website AI Chat — defined conversation cap and measured AI usage.
3. Additional Phone Number — one additional Retell number; provider/carrier rental and porting confirmed before purchase. First standard local number remains included.
4. Additional Concurrent Call — additional capacity above included allowance; verify actual Retell capacity/cost.
5. Additional Knowledge Base — beyond the included allowance; verify current provider limits and actual costs.
6. Additional AI Receptionist — managed extra agent; separately disclose number/provider resource costs.
7. Additional Business Location — location-specific hours, routing and knowledge.
8. Calendar & Appointment Integration — one supported connector; no booking promise before real availability integration test.
9. CRM Integration — supported connector and defined field mapping; custom API work quoted separately.
10. Intelligent Directory Operator — directory source, freshness and call usage boundaries defined.
11. Advanced Intelligence Reports — defined metrics/frequency and any Retell QA usage measured.
12. Payment-Link Workflow — customer-owned processor connection; payment processing fees remain with that provider.
13. Outbound Follow-Up Management — consent, eligible call types, dialing/carrier charges and usage caps explicitly defined.

**Quote-only one-time services (12 draft entries)**
- Custom Voice Clone (rights/consent verification).
- Custom AI Workflow.
- Custom Business Integration.
- Multi-Location Routing Setup.
- Advanced Retell Usage Features (provider availability/cost and billing basis first).
- Restaurant Reservation Integration (supported provider API only).
- Custom API Integration.
- Additional Call Flows & Departments.
- Dedicated AI Automation Worker.
- Custom Analytics & Reporting.
- Custom Website Chat Experience.
- Priority Support Arrangement (no SLA promise until approved).

**Pricing policy**
- Do not invent numeric prices. Draft catalog entries currently have `amount_cents=NULL`, `status='draft'`, `is_public=0`.
- Verify provider invoices/usage exports and define fixed management fee plus actual attributable provider cost + 15% where the approved policy calls for provider usage markup.
- Existing pricing guidance says absorb incidental provider costs of $2/month or less and disclose/obtain approval for verified provider costs above $2 where outside membership. Confirm this still applies before publishing.
- Fixed recurring fee, included limits, excluded usage, one-time setup, cancellation effective date and refund treatment must be customer-visible before consent.
- PR #466's proposed $11.50/month Retell Verified Phone Number Protection is a separate proposed add-on; it is not in production catalog and must be validated before listing.

**Acceptance**
- One customer with 3 recurring add-ons has exactly one add-ons Stripe subscription and 3 separately itemized subscription items; adding/removing one item does not disturb the others or the base membership.
- Invoice totals and effective dates are shown before consent; test proration policy is explicit and consistent.
- Webhook retries cannot duplicate entitlements. Payment failure pauses/marks past_due without claiming active service.
- Each catalog item has owner, prerequisites, fulfillment checklist, provisioning state, verification test, support path, cancellation and provider cleanup.

### P4 — Fulfillment engine and operations

**Data model**
Create or extend a fulfillment job/order record with: customer, catalog key, order/entitlement ID, requested scope, status, owner, dependencies, provider references (non-secret), due date, customer-visible status, fulfillment evidence, health-check timestamp, cancellation request/effective date, retry/idempotency key, error state and audit events.

**Lifecycle**
1. Customer sees scope, price, included/excluded features, provider usage and billing cadence.
2. Customer affirmatively accepts order and recurring billing where applicable.
3. Payment is verified and entitlement is created as `pending_fulfillment`, not active.
4. Mission Control and Command Center show a fulfillment ticket with owner, checklist, dependencies and progress.
5. Crew or approved automation provisions the service and records evidence.
6. Automated/manual smoke test confirms the service works for the correct customer and receptionist.
7. Mark active only after evidence and customer notification.
8. On cancellation, stop renewal/remove Stripe item at the agreed effective date, revoke entitlements, release provider resources where safe, preserve customer data/records per retention policy, and reconcile provider billing.
9. Failed provisioning must trigger retry/compensation/refund review without leaving an unfulfilled paid entitlement silently active.

**Add-on fulfillment mapping**
- SMS: verify sender/number registration and consent templates; configure provider, usage meter/cap, opt-out and sample inbound/outbound test.
- Website chat: install approved widget, verify domain, knowledge access, privacy notice, cap/usage meter and test conversations.
- Phone number: check whether included number entitlement is already consumed; customer quote approval; Retell-only provision; verify provider response; map number to customer/agent; attach recurring rental billing; inbound test; release and remove billing on cancellation.
- Concurrency: confirm provider plan/capacity, change concurrency limit, run controlled simultaneous-call test, revert on failure.
- Knowledge base: create/assign correct tenant KB, verify access isolation, content sync and retrieval tests.
- Additional agent: create agent under customer workspace, apply prompt/knowledge, assign number/routing, test and provide customer access.
- Location: configure location hours, routing, knowledge and transfer rules; test each location.
- Calendar: OAuth/permissions, calendar mapping, timezone, conflict prevention, real availability and confirmed booking test; if unsupported, quote/record request only.
- CRM: OAuth/API scope, field mapping, duplicate handling, write-back test and revocation.
- Directory: approved data source, lookup quality, update cadence, access controls and sample-call test.
- Advanced reports: data source/metrics, privacy/redaction, report schedule, dashboard visibility and QA sample.
- Payment links: connect business processor, confirm merchant owns account, safe link generation, no card data handled by Star69AI, test sandbox payment link.
- Outbound follow-up: legal consent evidence, DNC suppression, allowed time windows, verified caller ID, per-campaign cap and manual approval; never activate batch outbound without separate approval and legal review.
- Quote-only services: scope/quote acceptance, deposit/payment policy, project milestones, deliverables, change requests, handoff and maintenance agreement.

### P5 — Retell phone-number automation and rental billing

**Current routes**
- Customer: `GET/POST /api/client/phone-number-orders`.
- Customer quote approval: `POST /api/client/phone-number-orders/:id/approve`.
- Admin: `GET /api/admin/phone-number-orders`, `PATCH /api/admin/phone-number-orders/:id`.
- Current migration: `cloudflare/migrations/20261203_global_phone_marketplace_manual_fulfillment.sql`.

**Work**
1. Keep request → quote → customer approval → explicit admin fulfillment authorization.
2. Use documented Retell `POST /create-phone-number` only after approved quote and admin fulfillment action. Do not rely on undocumented number-inventory endpoints. If Retell cannot offer preview inventory, show area code/type and confirmed recurring rental quote before purchase; actual number appears after provision.
3. Do not silently fall back to Twilio. Verify the configured Retell provider mode; if Telnyx is not available for the account, stop and report the provider limitation.
4. Persist provisioning intent/idempotency key before provider call; recover safely if provider succeeds but D1 write fails.
5. Verify returned number using Retell `GET /get-phone-number/{number}`; assign to correct customer and approved agent.
6. Create/update the single Star69AI add-ons subscription item for rental if it is not the included first standard local number. Avoid charge until customer accepted exact recurring price.
7. Activate only after billing item exists, number ownership is verified, inbound webhook protection is synced and inbound test passes.
8. On cancellation/release, remove recurring item at the correct billing boundary, unassign number/agent, release Retell resource, verify provider release and reconcile billing. No charge remains after release.

**Acceptance**
- Mocked Retell create success, duplicate retry, provider timeout after success, malformed response, unavailable number, wrong customer assignment, Stripe item failure, inbound test failure, release failure and safe recovery.
- No real number purchases in tests.

### P6 — Customer and admin experience

**Client Mission Control**
- Billing & Usage: membership status/period, included minutes remaining and expiry, purchased Minute Vault balance and never-expire label, receipts/invoices, payment methods via Stripe-hosted flow.
- Minute Vault: three fixed-price bundles and one-time checkout.
- Automatic top-up: clear opt-in/out, package, threshold, monthly limit, bonus explanation, saved card authorization and attempt history (only after P1 complete).
- Prepaid: six/twelve-month offers, paid-through date and no setup fee (only after P2 complete).
- Add-ons: separate recurring and quote-only sections; itemized monthly add-ons, service scope, limits, usage charges, pending/active/past_due/cancelled state, cancellation control and fulfillment status.
- Phone Numbers: included-number status, request form, approved quote, purchase/provision status, assigned number and recurring rental itemization.
- Never show "active" until verified fulfillment. Never expose draft catalog entries.

**Command Center**
- Catalog price/scope publish controls with guardrails and audit log.
- Fulfillment queue, owner, checklist, customer messages, failed provisioning/retry.
- Reconciliation view for Stripe subscription items/invoices, PayPal captures/prepaid terms, D1 entitlements/ledger, Retell numbers and provider costs.
- Refund/dispute, cancellation and service release review.

## 7. Security, data integrity and financial risks

- All customer APIs derive customer ID from verified Clerk identity and enforce tenant ownership. Never trust customer IDs in request bodies.
- Stripe secret keys and PayPal credentials remain server-side; never store raw card data. Use Stripe SetupIntent/PaymentMethod references and explicit off-session mandate.
- Stripe webhook signatures and PayPal capture verification must be validated. Every payment and provider action is idempotent and replay-safe.
- Preserve append-only minute ledgers; no direct balance overwrite. Included and purchased minute sources stay separate; no expiration of purchased credits.
- Prevent race conditions across concurrent call reservations, top-up triggers, monthly caps, checkout intents and subscription item mutations.
- Do not create duplicate Stripe subscriptions for every add-on. Maintain one add-ons subscription per customer with item-level idempotency and entitlement mapping.
- Reconcile provider resource ownership and customer ID before provisioning, assigning or releasing.
- Do not claim integrations, booking, SMS, outbound or payment processing are active without end-to-end provider tests.
- Keep tax behavior aligned with the approved no-tax customer-facing policy only after accounting/legal validation; do not enable unexpected tax collection.
- Preserve existing customer records and accepted agreements. Do not delete or silently migrate legacy data.
- No customer balance, real payment, live Retell resource or production config mutation during automated assessment/build/verification.

## 8. Required test matrix and release sequence

### Automated tests
- `tests/unified-99-membership-billing-schema.test.py`
- `tests/unified-99-public-checkout.test.py`
- `tests/retell-phone-number-orders.test.py`
- `tests/optional-retell-addons-catalog.test.py`
- `tests/call-data-privacy.test.py`
- `tests/staging-isolation.test.py` (confirm actual filename in repo before invoking)
- `.github/workflows/unified-99-membership-billing-validation.yml`
- Add dedicated auto-top-up, consolidated add-on subscription, prepaid PayPal and fulfillment lifecycle tests.
- Execute SQL migrations in in-memory SQLite and isolated staging D1; verify migration order and idempotency.
- Test two or more tenants, multiple numbers/agents, concurrent requests, webhook replay, payment failure, refund/dispute, provider outage and recovery.
- Browser QA at 360px, 768px and 1280px, including all Mission Control navigation pages and billing/add-on controls.

### Release gates
1. Branch-level static tests and security analysis pass.
2. Independent Verification task signs off each acceptance criterion and checks actual diffs.
3. Staging Worker/D1/Pages are isolated from production credentials and customer records; Stripe test mode, PayPal sandbox and Retell mocks/test resources only.
4. D1 migration backup/export and ordered migration plan are prepared; migration has been applied and smoke-tested in staging.
5. End-to-end test customer journeys pass; no duplicate invoices, subscriptions, credits or provider resources.
6. Founder separately authorizes production merge/deploy, migration and any live Stripe catalog changes/Retell purchase.
7. Deploy Worker/Pages and apply migrations in controlled order; perform read-only live health/catalog checks and a controlled non-customer smoke test.
8. Rollback plan: restore prior Worker version; disable customer commerce launch flags; revert Pages assets; use additive forward-fix for D1 (never destructive rollback that drops customer ledger rows); cancel/refund only after reconciliation and explicit approval.

## 9. Next work selection for Builder

1. **First:** reconcile PR #463 and current main; produce a clean, current 400-minute billing branch with no stale 200-minute assumptions. Do not merge automatically.
2. **Second:** implement the complete automatic top-up lifecycle using the existing production schema foundation, first in tests/staging only.
3. **Third:** correct add-on billing architecture to one consolidated recurring add-ons subscription per customer and expose only published fixed-price products.
4. **Fourth:** complete prepaid PayPal sandbox lifecycle and term expiry.
5. **Fifth:** add fulfillment jobs and service-specific provisioners, then automate Retell phone provisioning and rental billing.
6. **Sixth:** customer/admin dashboard, reconciliation and operational alerts.

## 10. Continuous assessment loop

- Assessment task: refresh main, PRs, branches, Worker deployments, safe D1 aggregates/catalog state, and the latest Builder/Verification handoff entries; update this document and the plan-branch handoff.
- Builder task: implement one bounded, approved vertical slice on an isolated branch with tests; no real payments, provider purchases or production changes.
- Verification task: independently inspect builder commit and tests, report pass/fail, create regression tests/fix branch where safe, and feed the next assessment cycle.
- A branch is not a deployment; a successful CI run is not a live customer journey; a deployed Worker is not proof that payment fulfillment is working.
- Do not claim "done" until the actual acceptance criteria pass with recorded evidence.

## 11. Founder decisions / external blockers

Already recorded; do not ask again unless conflicting evidence emerges:
- $99/month and 400 included minutes.
- Included minutes expire at paid period end; purchased credits never expire.
- Bundles 100/$49, 300/$129, 600/$234.
- No overage.
- 10% bonus only on successful automatic top-ups.
- $69 one-time setup through PayPal.
- Prepaid $495/6 months and $990/12 months with setup waived, subject to final current policy confirmation before publication.
- Retell only for phone-number provider integration.
- The first standard local number is included.
- User wants recurring add-ons itemized together in a separate add-ons subscription rather than a separate subscription for every add-on.

Founder-only/external blockers:
1. Final retail prices and launch shortlist for recurring add-ons. Draft entries have no approved amounts.
2. Monthly auto-top-up spend limit default/maximum and rounding rule for 10% bonus credit.
3. Confirm production staging credentials and isolated Retell test workspace; PR #399 says staging Worker/provider secrets remain incomplete.
4. Confirm Retell account's supported number provider setting before automated number provisioning; do not fall back to Twilio.
5. Explicit production release approval for PR merge, Worker deploy, D1 migration, Stripe catalog mutations or real Retell purchases.

## 12. Evidence references

- Main commit inspected: `754ad878b158baf779a0364e8d12c22597c6bbe0`.
- Current main `project-context/PROJECT_HANDOFF.md` and `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md`.
- Main source: `cloudflare/platform-worker.js`, `client/client.js`, `client/index.html`, `tests/unified-99-membership-billing-schema.test.py`.
- Production read-only Cloudflare inspection: Worker `avr-platform-api`, latest listed deployment `9ff8a320-0c37-4661-bd8a-f769ef6a604e` (100% version allocation); D1 `avr-trust-lab`.
- PR #463, open: `https://github.com/hisjarman/star69ai/pull/463`.
- PR #466, open proposal: `https://github.com/hisjarman/star69ai/pull/466`.
- Branches: `fix/400-minute-expiry-2026-12-06`, `feat/400-minute-bundles-auto-topup-2026-12-06`, `feature/retell-optional-addons-catalog-2026-12-02`, `feat/client-live-catalog-retell-number-orders-2026-12-07`.
