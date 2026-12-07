# Star69AI Commerce & Fulfillment — Assessment and Implementation Plan

**Assessment date:** 2026-12-07  
**Repository:** `hisjarman/star69ai`  
**Assessment branch:** `plan/star69ai-commerce-autonomy-2026-12-07`  
**Status:** Evidence-based plan; not a production release  
**Owner:** Star69AI Commerce Assessment Lead

## Executive assessment

Star69AI has a meaningful amount of customer-controlled billing foundation, but it is not yet a complete customer commerce and fulfillment system. The customer dashboard has a Billing & Usage page and an Upgrades page, and the Worker contains catalog, checkout, subscription, entitlement, prepaid and phone-order code. However, the commercial experience is fragmented across open PRs and draft branches. Several critical features are disabled, draft-only, manually fulfilled, or explicitly absent. The most important risks are inconsistent setup-fee payment ordering, incomplete automatic top-up, unpublished/unpriced add-ons, and missing provider fulfillment/lifecycle automation.

**Do not advertise the complete commerce system as available until the end-to-end acceptance criteria below pass.** Existing customer agreements, balances, and entitlements must remain intact. No production customer data, payment, Retell resource, D1 data, or configuration was changed during this assessment.

## Governing commercial rules to preserve

- Monthly membership: **$99/month, 400 included voice minutes per paid billing period**.
- Included minutes are consumed before purchased minutes and **expire at the end of their paid billing period**.
- Purchased Minute Vault bundles never expire: **100 minutes/$49, 300 minutes/$129, 600 minutes/$234**.
- No automatic overage and no recurring minute-bundle renewal.
- Automatic top-up is optional, off by default, and must award **10% bonus minutes only after a successful automatic bundle payment**. Manual purchases do not receive this bonus.
- Monthly setup fee: **$69 one-time through PayPal only**.
- Six-month and twelve-month prepaid options are PayPal one-time purchases. Current handoff records $495 for six months (one month free) and $990 for twelve months (two months free), with setup waived. Verify current approval and implementation before exposing checkout.
- Monthly membership, manual minute bundles, and recurring add-ons use Stripe.
- Retell is the phone-number/voice provider integration. Do not introduce a separate Twilio integration or silently fall back to another provider.
- Do not invent add-on prices, provider capabilities, discounts, or inventory. Unapproved catalog entries remain draft/hidden.

## Current evidence and status

| Area | Evidence found | Assessment |
|---|---|---|
| Dashboard navigation | `client/index.html` includes Billing & Usage and Upgrades pages. | Present, but visible UI is not proof of purchasability or fulfillment. |
| Monthly membership and bundles | Open PR #463 and its handoff define $99/400 and bundles 100/$49, 300/$129, 600/$234. The branch says production checkout remains gated pending acceptance. | Branch implementation; not confirmed live. |
| Included-minute expiry | PR #463 adds the 400-minute expiring allowance migration and call-reservation source split. | Requires merge, ordered D1 rollout and isolated multi-customer/concurrency acceptance. |
| Manual bundle checkout | Stripe one-time bundle flow is present in the customer-controlled billing work. | Needs end-to-end test-mode checkout, webhook, credit-ledger and refund/dispute verification. |
| Automatic top-up | PR #463 title includes “auto-top-up foundation,” but current handoff explicitly says automatic top-up is off and not implemented; a separate migration updates profiles to automatic bundle renewal disabled. Worker source does not expose the saved-card/bonus workflow as a completed feature. | **Not operational.** Requires a distinct, consent-based payment and ledger workflow. |
| Prepaid | Handoff/PR #463 lists six-month $495 and twelve-month $990 offers, one month/two months free, setup waived; catalog items remain draft. | Terms recorded; checkout availability and PayPal fulfillment remain unverified. |
| Add-on catalog | Branch `feature/retell-optional-addons-catalog-2026-12-02` adds 13 recurring add-on entries and 12 quote-only services, all `draft`, `is_public=0`, with no Stripe price IDs. Migration is not applied to production. | Catalog proposal exists, not purchasable. Candidate prices are not approved. |
| Recurring add-on billing | Worker has recurring add-on Stripe checkout and subscription webhook/entitlement reconciliation paths for active memberships. | Foundation exists; confirm add-ons are added as itemized subscription items to the existing membership subscription, not duplicate subscriptions. Test multiple simultaneous add-ons and cancellation. |
| Add-on fulfillment | Draft catalog descriptions exist, but not every add-on has a provisioner, fulfillment checklist, owner, status transitions, health check, rollback, or cancellation/release path. | Incomplete. A paid entitlement must not be marked active until fulfillment is verified. |
| Phone number orders | Branch `feat/client-live-catalog-retell-number-orders-2026-12-07` has customer quote/approval and admin status workflow. Admin purchase currently requires manually entering a purchased E.164 number and checking it with Retell; it does not call Retell create-number. Recurring Stripe rental item and safe release are missing. | Partial/manual. Not a complete automated purchase-to-activation flow. |
| Setup fee payment split | Add-on handoff documents a critical discrepancy: one customer-controlled Stripe checkout adds the $69 setup fee as a Stripe line item, while legacy onboarding starts Stripe membership before PayPal setup and the PayPal setup route requires a paid plan and hardcodes $99. | **Critical blocker** to reconcile before enabling new-customer checkout. |
| Production status | Main handoff and open PRs say launch flags remain off and production Worker/D1/payment configuration was not changed by these branches. | No evidence in this assessment that the new complete model is live. |

## Existing work to reuse — avoid parallel rewrites

- **PR #463 — Enforce 400-minute membership, revised bundles, and auto-top-up foundation.** Reuse its expiring included-minute ledger, source-split call reservations, courtesy buffer and updated one-time bundle catalog. Its handoff explicitly says automatic top-up remains off/not implemented and customer checkout remains gated. Review latest PR head and CI before extending.
- **PR #440 — Managed Service Capability Blueprint.** Reuse its lifecycle and capability definitions rather than creating a competing product spec.
- **PR #441 — Live customer usage summary.** Reuse the customer usage-summary endpoint/UI foundation; independently confirm whether its branch is still needed or already superseded by PR #463.
- **Branch `feature/retell-optional-addons-catalog-2026-12-02`.** Reuse the 13 recurring and 12 quote-only draft catalog keys/descriptions. Do not copy draft prices into production or treat draft catalog entries as approved.
- **Branch `feat/client-live-catalog-retell-number-orders-2026-12-07`.** Reuse customer quote/approval and admin order-state workflow; complete provider provisioning and subscription billing rather than replacing the whole workflow.
- **PR #399 — isolated staging foundation.** It documents a separate staging Pages project and D1, but no staging Worker is deployed and secrets/provider sandbox credentials remain blockers. Do not use production-connected Pages previews for payment/customer testing.

## Prioritized implementation sequence

### P0 — Establish a single source of truth and unblock safe testing

1. Reconcile open PRs/branches touching billing, pricing, client dashboard and Worker. Compare latest heads and avoid overlapping edits.
2. Consolidate commercial policy in one versioned billing specification and ensure public pricing, dashboard copy, Worker catalog and legal copy all agree.
3. Fix PayPal/Stripe setup order:
   - Monthly: PayPal captures exactly $69 setup fee; server verifies payment before unlocking Stripe $99/month subscription checkout.
   - Prepaid: PayPal collects the approved prepaid total; setup is waived; no Stripe subscription is created.
   - Never put the $69 setup fee on Stripe.
   - Webhook replay, payment cancellation, duplicate payment, wrong amount/currency, and delayed PayPal verification must fail safely.
4. Complete isolated staging prerequisites from PR #399: staging Worker deployment, staging-only Clerk, Stripe test mode, PayPal sandbox and isolated Retell test workspace or mocks. Production secrets and customer records must never be copied to staging.
5. Add one documented release gate and feature-flag policy. Public catalog and checkout stay unavailable until all P0/P1 acceptance checks pass.

**Acceptance:** a fresh test customer can complete the correct PayPal setup/prepaid step; monthly Stripe checkout unlocks only after verified setup; prepaid never creates a Stripe subscription; no live credentials or customer records enter staging.

### P1 — Finish membership, Minute Vault, and automatic top-up

1. Integrate PR #463's 400-minute monthly allowance and one-time bundle prices without losing historical balances.
2. Ensure membership allowance resets/expirs by paid billing period, including proration, renewal failure, pause, cancellation, refund and dispute handling.
3. Ensure bundle purchases credit exactly once, only after verified Stripe payment, with no expiry and auditable ledger entries.
4. Build automatic top-up as a separate explicit opt-in:
   - Customer chooses one of the approved bundles and a balance threshold.
   - Customer authorizes off-session use of a saved payment method and sees the exact price, 10% bonus rule and monthly spending cap.
   - Charge only when balance crosses threshold and no equivalent top-up is pending.
   - Grant bundle minutes plus 10% bonus only after confirmed successful payment; never on an attempted/failed/processing charge.
   - Enforce monthly cap atomically across concurrent triggers.
   - Use Stripe idempotency keys and durable top-up attempt states; recover from webhook delays without duplicate charges/credits.
   - On failure, do not credit minutes; notify customer; respect retry limits; do not repeatedly retry or create debt.
   - Provide dashboard enable/disable, package, threshold, cap, payment-method and recent-attempt controls.
   - Receipts and notifications must distinguish purchased minutes from bonus minutes.
5. Remove any misleading copy saying automatic top-up is active until the complete path passes.

**Acceptance:** deterministic test suite covers consent, off-session authorization, threshold crossing, concurrent calls, monthly cap, 3DS/decline/expired card, webhook retries, refunds/disputes, cancellation, and exactly-once 10% bonus crediting. Manual bundle purchases never receive bonus.

### P2 — Complete prepaid options

1. Confirm current approved $495/six-month and $990/twelve-month offer, one-month/two-month free treatment, setup waiver and exact term dates against latest founder-approved handoff.
2. Build PayPal one-time checkout only; do not create Stripe subscriptions for prepaid memberships.
3. Store PayPal order/capture IDs, term start/end, paid status and entitlement state with webhook idempotency.
4. Define renewal/expiry behavior and customer notices. At term end, stop included membership access unless a new paid term is confirmed; preserve purchased Minute Vault credits.
5. Ensure no $69 setup payment or setup invoice is created for prepaid customers.
6. Customer dashboard shows plan, term dates, included-minute expiration, renewal options and payment receipt.

**Acceptance:** test sandbox verifies correct price, no Stripe subscription, setup waived, term duration correct, one-time capture only, replay-safe webhook and end-of-term handling.

### P3 — Publish and operationalize the add-on marketplace

1. Reuse the draft catalog entries but split them into:
   - Fixed recurring services with approved Stripe monthly price and a deterministic provisioner.
   - One-time fixed-price services only after fulfillment scope and refund rules are defined.
   - Quote-only services with no self-checkout.
   - Usage-based services only after metering, customer caps, provider cost reconciliation and invoice disclosure are implemented.
2. For every public item, record: customer-facing name, plain-language benefit, included scope, exclusions, prerequisites, fixed recurring/one-time/usage basis, price, provider dependencies, setup lead time, support/maintenance scope, cancellation behavior, refund treatment, fulfillment checklist, test and health check.
3. Validate unit economics. Candidate draft prices are not approved and some may be below actual provider cost. Apply the founder's provider-cost-plus-15% rule only to actual provider usage costs where that policy applies; do not conflate it with fixed management fees.
4. Stripe billing model: add each recurring add-on as a separate item on the customer's existing active membership subscription, producing an itemized invoice. Avoid creating a separate subscription per add-on. Use idempotent subscription-item create/update/delete, clear effective-date/proration disclosure, and webhook reconciliation. If a customer has no compatible active Stripe subscription (e.g. prepaid PayPal membership), do not silently create another subscription; define and disclose the correct billing path first.
5. Dashboard marketplace: show available catalog, price and cadence, inclusions/exclusions, current entitlements, pending fulfillment, and cancellation controls. Draft/quote-only entries must not display a Buy button.
6. Create admin fulfillment queue with states such as requested, payment_pending, paid, queued, provisioning, verification, active, blocked, cancel_requested, releasing, cancelled, failed. Each transition needs audit history, owner, timestamps, customer message and retry/recovery behavior.
7. Only mark active after provider configuration/read-back and an end-to-end smoke test. Payment success alone is not fulfillment success.

**Proposed draft recurring categories (not price-approved):** SMS Automation; Website AI Chat; Additional Phone Number; Additional Concurrent Call; Additional Knowledge Base; Additional AI Receptionist; Additional Business Location; Calendar & Appointment Integration; CRM Integration; Intelligent Directory Operator; Advanced Intelligence Reports; Payment-Link Workflow; Outbound Follow-Up Management.

**Quote-only categories:** Custom Voice Clone; Custom AI Workflow; Custom Business Integration; Multi-Location Routing; Advanced Retell Usage Features; Restaurant Reservation Integration; Custom API Integration; Additional Call Flows/Departments; Dedicated AI Automation Worker; Custom Analytics; Custom Website Chat; Priority Support.

**Acceptance:** each published fixed-price add-on has working test checkout, subscription item, entitlement, fulfillment, verification, customer visibility, cancellation and billing removal. Unavailable or quote-only entries cannot be purchased. No double billing.

### P4 — Finish Retell phone-number order lifecycle

1. Keep customer request → Star69AI quote → customer approval → explicit admin fulfillment trigger.
2. Do not promise live inventory search; public Retell API documentation supports create-number but not an available-unpurchased inventory list.
3. At fulfillment, create the number through the documented Retell API only after approval. Verify the configured provider (no silent Twilio fallback; use only an explicitly approved provider supported by the account).
4. Persist provisioning idempotency and provider identifiers before retrying. If Retell purchase succeeds but Stripe item creation fails, retain the purchased number/order state and recover billing without buying a duplicate.
5. First eligible standard local number remains included in the $99 membership. Additional numbers have an explicitly approved recurring monthly rental, added as an itemized subscription item to the existing monthly Stripe subscription. Do not charge the included first number.
6. Assign number to correct customer and receptionist; configure inbound webhook and fail-closed protections; read back Retell configuration and run a controlled inbound test.
7. Cancellation: stop future recurring rental, safely release/deactivate number in Retell, clear assignment, verify provider state and retain audit records. Do not remove billing before a safe release/transfer plan exists.

**Acceptance:** quote, consent, provider create, persistence, Stripe line item, assignment, Retell read-back, controlled inbound test, invoice, cancellation and release all pass with no duplicate number/charge. Test runs use mocks/sandbox only.

### P5 — Customer/admin experience, observability, and launch

- Billing dashboard: membership and next renewal, included/purchased balances, bundle purchase, automatic top-up settings, prepaid term, payment method/receipts, itemized recurring add-ons, upcoming invoice estimate and cancellation controls.
- Add-on page becomes a genuine catalog and active-service management page, not a custom-work request form.
- Admin Command Center shows payment/fulfillment queues, failed webhooks, provider provisioning failures, billing reconciliation and manual retry controls with audit logs.
- Notifications for purchases, top-ups, add-on activation, failures, cancellation and number release.
- Responsive and accessible tests at 360px, 768px and 1280px; keyboard/focus/contrast and authenticated customer/admin walkthroughs.
- Production release requires explicit launch approval, tested D1 migration order, backup/rollback, feature flag check, Worker deploy, Pages deploy, read-only live verification and controlled post-deploy smoke test. No live charge or Retell purchase is part of automated tests.

## Cross-cutting engineering requirements

- Tenant isolation: every customer API derives customer identity server-side; test cross-tenant reads/writes.
- Idempotency: Stripe checkout/webhooks, off-session top-ups, PayPal captures, Retell number creation, fulfillment transitions and cancellation.
- Ledger integrity: immutable entries, no negative balance, no duplicate grants, monthly included allowance source separate from purchased credits, expiration by billing period.
- Reconciliation: compare Stripe subscription items/invoices, PayPal captures, D1 memberships/entitlements and Retell resources; surface drift and require safe retry.
- Security: explicit customer consent, verified payment status, server-side authorization, no secret exposure, audit logs, rate limits and safe error messages.
- Data preservation: no destructive cleanup or silent legacy migration; grandfather accepted terms and preserve all balances.
- No public promise until provider capability, costs, scope, support burden and fulfillment have been validated.

## Required continuous loop

1. **Assessment (daily):** refresh evidence, reconcile branches/PRs, select the next bounded work item, and update this plan.
2. **Build (daily):** implement one approved vertical slice on an isolated feature branch, add tests, update handoff, and open/update a reviewable PR.
3. **Independent verification (daily):** inspect latest builder changes, run tests, review security/data integrity and customer journey, report pass/fail, and feed the next priority into the next assessment.
4. Repeat until every acceptance criterion is either passed with evidence or explicitly blocked by a founder/provider decision. A task run is not a deployment; a PR is not production; a passing source test is not a live customer journey.

## Founder-only decisions / external blockers

- Confirm the final public add-on prices and the exact services that should be included in the first launch catalog. Existing candidate prices are draft only.
- Confirm any price/term change beyond the approved membership and bundle prices; do not silently infer discounts.
- Provide/verify isolated staging provider credentials and Retell test workspace if not already configured. PR #399 records that staging Worker/Pages deployment and provider secrets are not complete.
- Production launch, applying D1 migrations, enabling checkout flags, creating live Stripe prices, charging customers, or purchasing live Retell numbers require a separately controlled release authorization and evidence. Never spend or provision real resources as part of scheduled QA.

## Assessment references

- Main `project-context/PROJECT_HANDOFF.md` (read 2026-12-07).
- `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md` (read 2026-12-07).
- PR #463, “Enforce 400-minute membership, revised bundles, and auto-top-up foundation.”
- PR #440, “Define complete Star69AI managed-service capability blueprint.”
- PR #441, “Add live customer usage and Minute Vault balance updates.”
- PR #399, “feat: add isolated Cloudflare staging deployment path.”
- Draft branch `feature/retell-optional-addons-catalog-2026-12-02`.
- Phone order branch `feat/client-live-catalog-retell-number-orders-2026-12-07`.
