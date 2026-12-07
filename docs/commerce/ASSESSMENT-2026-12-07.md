# Star69AI Commerce & Fulfillment Assessment — 2026-12-07

**Scope:** Read-only assessment of customer commerce and fulfillment. This document is a plan only. No application code, customer data, D1 state, Stripe/PayPal configuration, Retell resources, or production settings were changed. No merge or deployment is authorized.

## Executive status

The approved commercial baseline is represented in current main repository copy and portions of the Worker, but a production-ready, end-to-end customer purchase journey is **not demonstrated by repository evidence alone**. The newest commerce implementation was PR [#463](https://github.com/hisjarman/star69ai/pull/463), branch `fix/400-minute-expiry-2026-12-06`; GitHub now reports it merged to `main` at `47743d0636c40d1c4829834b2d556c3b33b50771` on 2026-12-07. It adds the 400-minute allowance, revised bundle catalog groundwork, and auto-top-up schema groundwork. Its migration deliberately clears bundle Stripe IDs and keeps entries draft/non-public. The latest handoff text still describes the work as branch-only, which is stale relative to GitHub's merged PR state. No independent evidence in this assessment proves the production D1 migration, Stripe product/price creation, or Worker deployment occurred.

No dated commerce verification report was found in the repository paths/search results inspected for this run. No PR explicitly titled as a Builder commerce verification was found. PR #463 is the latest identified commerce implementation PR and is now merged; its implementation and the main Worker/schema were inspected directly. Do not treat its test summaries as proof of production readiness.

## Repository baseline inspected

- Main branch head: `58478af5720afc7a657e770cd938c51a88af00e6` — “Fix checkout legal-version gate and admin allowance label” (2026-12-07).
- Repository default branch: `main`; repository is `hisjarman/star69ai`.
- Required governing docs read: [Project Handoff](../../project-context/PROJECT_HANDOFF.md) and [Design & Content Standards](../STAR69AI_DESIGN_CONTENT_STANDARDS.md).
- Main Worker source: `cloudflare/platform-worker.js`.
- Main schema snapshot: `cloudflare/schema.sql`.
- Latest commerce branch migration inspected: `cloudflare/migrations/20261206_minute_bundle_prices_auto_topup.sql` on PR #463 branch.
- PR #463 references related migrations: `20261206_400_minute_expiring_allowance.sql`, `20261206_minute_bundle_only_billing.sql`, `20261206_customer_courtesy_buffer.sql`, and `20261206_minute_bundle_prices_auto_topup.sql`.
- PR #463 workflow references: `tests/unified-99-membership-billing-schema.test.py`, `tests/unified-99-public-checkout.test.py`, `tests/call-data-privacy.test.py`, and `.github/workflows/unified-99-membership-billing-validation.yml`.
- The current Worker contains a $99 / 400-minute `planInfo` entry, returns zero for the legacy subscription overage cap, and contains a fail-closed customer-controlled billing launch gate requiring both `CUSTOMER_CONTROLLED_BILLING_ENABLED` and `CUSTOMER_CONTROLLED_BILLING_LAUNCH_APPROVED`. It contains Stripe subscription price lookup and a monthly Stripe checkout path; this source inspection does not prove the required production secrets, provider objects, webhook event handling, or customer journey are live.
- Main D1 production state was not queried. The schema snapshot is not proof that migrations have been applied to database `avr-trust-lab`.

## Requirement assessment

| Requirement | Status | Evidence / gap |
|---|---|---|
| $99/month membership with 400 included minutes | **Production catalog verified; fulfillment partial** | Current production D1 shows an active/public $99 recurring membership with 400 included minutes and Stripe product/price references. No authenticated production checkout, invoice, renewal or entitlement journey was exercised. |
| Included minutes consumed first; expire at paid period end | **Partial** | Merged PR #463 adds the allowance/expiry migrations and included-first reservation path; the handoff's branch-only wording is stale. Verify paid-period boundaries, renewals, cancellation, timezone handling and webhook replay in an integrated test and production D1 before claiming live. |
| Purchased Minute Vault bundles 100/$49, 300/$129, 600/$234; never expire | **Partial / blocked for public sale** | PR #463 migration sets these values but deliberately clears Stripe Product/Price IDs and sets rows draft/non-public. The handoff says provider price setup remains pending. Verify catalog rows and actual Stripe products/prices before enabling checkout. |
| No per-minute overage | **Implemented in inspected Worker logic; live-verified: no** | `subscriptionOverageCap()` returns 0 and comments identify minute-bundle-only billing. Confirm every legacy and customer-controlled path, customer-facing legal terms, and provider-call ceiling agree. |
| Optional auto-top-up: explicit consent, saved card, selected package/threshold, 10% bonus after successful payment, monthly cap, failure controls | **Missing (schema groundwork only)** | Migration creates disabled-by-default `avr_customer_auto_topup_settings` and `avr_customer_auto_topup_attempts`; PR/handoff explicitly states orchestration and dashboard controls are not implemented. No PaymentIntent lifecycle or bonus-credit success path is established by that migration. |
| $69 one-time setup via PayPal | **Partial** | PR #463 describes PayPal setup and Worker checkout logic supports monthly Stripe checkout only; PR branch describes setup as PayPal. Verify exact PayPal order/capture/webhook/idempotency and setup-to-membership sequencing. |
| Stripe membership checkout and recurring billing | **Partial** | Worker has Stripe monthly checkout and subscription-price lookup. Customer-controlled launch requires two explicit environment gates. No production secret/config inspection, live checkout, invoice, renewal, cancellation, or webhook reconciliation evidence. |
| Stripe bundles/add-ons; recurring add-ons itemized on existing subscription | **Partial / unverified** | Catalog schema supports recurring add-ons and Stripe IDs, but PR #463's new bundle rows are draft. Need verified Stripe subscription item attach/update/remove flows, proration policy, invoice display and webhook reconciliation. |
| PayPal restricted to setup and explicitly approved prepaid checkout | **Partial** | PR #463 rejects non-monthly Stripe cadence with the message that prepaid terms are paid in full through PayPal. Prepaid products remain draft per branch history. Verify only approved PayPal paths exist and no unintended PayPal membership renewal path is exposed. |
| Retell-only phone-number order/provisioning | **Partial** | PR #463 validation summary references Retell phone-order workflow; latest Worker source includes Retell routing/protection logic. End-to-end customer order, inventory availability, purchase, assignment, failure compensation and tenant isolation are not established as live by source summaries. Do not add another carrier. |
| Call reservation, settlement, courtesy reserve and reconciliation | **Partial** | PR #463 documents a 300-second shared company-funded courtesy pool and fail-closed reservation logic. It also documents stale reservations held for reconciliation when `call_ended` is missing, and explicitly calls for an admin reconciliation workflow. |
| Customer dashboard usage / Minute Vault visibility | **Partial** | Open PR #441 proposes authenticated `GET /api/client/usage-summary` and 30-second refresh; PR is unmerged and its own description says no authenticated customer/provider test. Check merge state and deployed route before depending on it. |
| Fulfillment and onboarding acceptance | **Partial** | PR #297 describes quote acceptance and D1 evidence, with authenticated browser/API and cross-customer tests outstanding. PR #463 references checkout acceptance gates not passed. |
| Production migration and deployment | **Missing evidence** | The PR/handoff record says no production D1 migration or Worker deployment was performed as part of that work; current production state was later inspected read-only and now confirms the relevant schema/catalog rows and a live Worker deployment. Main commit title “Release” is not itself proof of Cloudflare production rollout or applied migration. |
| End-to-end live verification | **Missing** | No dated verification report was located; no authenticated customer journey, Stripe/PayPal test transaction, D1 migration state, Retell number purchase/assignment or post-payment entitlement was independently verified in this assessment. |

## Prioritized implementation plan

### P0 — Establish a trustworthy release gate

1. **Reconcile main vs PR #463 before implementation.** Compare current main with PR #463 head and inspect every changed billing, checkout, terms, Worker, migration and test file. Do not cherry-pick or merge blindly. The latest main commits already contain some 400-minute/copy corrections, while PR #463's history includes stale pricing/prepaid copy in earlier diffs.
2. **Resolve migration sequencing.** Produce a reviewed migration manifest for all four 2026-12-06 migrations and their prerequisites. Apply only to an isolated disposable D1 clone first. Capture pre/post schema, row counts and catalog rows. Do not apply to production until founder approval and tested backup/restore.
3. **Verify Stripe catalog.** Create/verify the approved $99 recurring membership and 100/$49, 300/$129, 600/$234 one-time bundle Product/Price objects in the intended Stripe mode. Store only verified IDs in the protected Worker configuration/database through the approved process. Never expose draft catalog rows publicly.
4. **Complete checkout-to-entitlement lifecycle.** Verify customer identity resolution, legal acceptance evidence, idempotent checkout, provider success/failure/cancel, webhook signature and event replay, exactly-once entitlement, refund/dispute reversal, duplicate subscription prevention and customer notification.
5. **Verify PayPal setup separately.** Require the $69 setup payment before monthly Stripe membership checkout, with idempotent order creation/capture, verified webhook/capture state and a recoverable interrupted flow. Keep PayPal out of monthly recurring membership and minute bundle checkout unless a prepaid offer is expressly re-approved.
6. **Production evidence pack.** After staging acceptance and founder authorization, perform one controlled end-to-end purchase with a designated test account and record sanitized request IDs, provider references, D1 evidence rows and resulting entitlement. Never use a real customer as a test.

### P1 — Finish optional auto-top-up before exposing it

1. Add explicit customer-facing saved-card setup and consent version/timestamp capture. Confirm off-session capability before enabling.
2. Implement balance-threshold trigger with customer-selected bundle and threshold, per-customer concurrency lock, idempotency key and monthly spend-cap enforcement in the same atomic decision.
3. Create Stripe off-session PaymentIntent; credit base and 10% bonus minutes **only after verified successful payment**. Handle integer rounding consistently and document it.
4. Handle `requires_action`, declined, network timeout, duplicate webhook, retry, cancellation and stale attempt states without double charging or crediting. Send receipt/notification only after authoritative success.
5. Add customer enable/disable and configuration controls, spending-limit visibility and an immutable consent/payment audit trail. Default off; never infer consent from a saved card.
6. Add replay and concurrency tests, including cap boundary races and webhook reordering. Keep the UI disabled until every acceptance criterion passes.

### P1 — Close usage and call-fulfillment safety gaps

1. Test included-first consumption, period rollover, included-minute expiry, permanent purchased credits, concurrent calls and exact-second settlement across all supported billing models.
2. Implement the admin reconciliation workflow for held reservations; only release/settle against verified provider call evidence. Do not auto-release a stale reservation merely because the provider end event is missing.
3. Validate the 300-second courtesy reserve as a shared customer-period pool, not a per-call/per-number entitlement. Test concurrent reservations, partial usage, late provider events and exhaustion.
4. Verify customer usage-summary API tenant isolation and refresh behavior after PR #441 is reviewed/merged; never display estimated balances as authoritative.

### P2 — Add-on and phone-number fulfillment

1. Verify recurring add-on catalog activation and Stripe subscription-item lifecycle: add, update, remove, proration, invoice itemization, cancellation and webhook replay.
2. Verify provider-metered add-ons use the approved cost disclosure and are never silently activated.
3. Complete Retell-only phone ordering: eligible inventory, quote/price disclosure, customer approval, payment, Retell purchase, assignment to the correct customer/agent, webhook reconciliation and compensation on partial failure. Never promise inventory before Retell confirms it.
4. Test provider failure, duplicate order, number already assigned, porting/eligibility, customer cancellation and number release/retention policies. Preserve tenant boundaries.

## Acceptance criteria

- Public pricing, Terms, checkout summary, order snapshot and provider invoice agree on $99/month, 400 included minutes per paid period, included-first use, period-end expiry, and no overage.
- Purchased bundles are exactly 100/$49, 300/$129, 600/$234; manual bundle credits never expire and manual purchases receive no 10% bonus.
- Bundle checkout is unavailable until matching live-mode Stripe Price IDs are verified and active catalog rows are safely published.
- Setup is exactly $69 one-time and charged through PayPal only; membership and bundles use Stripe.
- No customer is activated until required setup and membership payment success, accepted terms evidence and server-side entitlement checks are all present.
- Duplicate/replayed webhooks produce no duplicate customer, subscription, payment, minutes, bonus, or number assignment.
- Auto-top-up remains absent/disabled until saved-card consent, package/threshold, spend cap, PaymentIntent, success-only bonus, notifications, failure/requires-action handling, disable control and concurrency/replay tests all pass.
- Included minutes expire at the correct paid-period end; purchased credits persist without expiry. No overage charge can be created by any call path.
- Retell is the only number provider; no number is assigned before provider confirmation and successful customer authorization/payment.
- All customer-facing state is tenant-scoped and reconciles to authoritative D1/provider records.
- CI, CodeQL, migration smoke tests, authenticated API/browser checks and mobile/desktop checkout tests pass. Production evidence is recorded separately from source-level test results.

## Suggested test commands

Run from repository root after reviewing package scripts/workflow definitions; use the exact commands wired by the workflow if they differ:

```bash
python3 tests/unified-99-membership-billing-schema.test.py
python3 tests/unified-99-public-checkout.test.py
python3 tests/call-data-privacy.test.py
```

Also run the workflow `.github/workflows/unified-99-membership-billing-validation.yml`, repository-wide CI, CodeQL, and the relevant Retell phone-order, Stripe webhook, PayPal capture, admin/customer API, legal/pricing consistency and Pages static-site checks. These commands are recommendations from the PR's referenced test inventory; this assessment did not execute them.

## Dependencies and founder-only blockers

- Founder authorization is required before any merge to main, production D1 migration, Worker deployment, live Stripe/PayPal catalog/configuration change, Retell number purchase, or production transaction.
- Stripe account access and verified Product/Price IDs in the correct mode are required; the PR migration intentionally clears the IDs.
- PayPal account/webhook access and a verified $69 setup order/capture lifecycle are required.
- Cloudflare production D1 migration state, backup/restore proof and isolated staging database are required; none was queried or changed here.
- Retell account access, number inventory/eligibility and controlled test number are required for full phone fulfillment verification.
- A current authenticated test customer/workspace and safe provider test-mode setup are required for the complete journey.
- Confirm whether the newest approved commercial baseline has any founder-approved amendments before release. This plan preserves the $99/400, 100/$49, 300/$129, 600/$234, $69 setup, Stripe/PayPal split and Retell-only number flow; it does not revive old prepaid discounts.

## Production release and rollback procedure

1. Freeze commerce changes and review the exact main-to-release diff, migration order, provider IDs, terms snapshot and rollback plan.
2. Back up production D1 and verify restore in an isolated database. Record migration checksums and current catalog/customer counts.
3. Run all migrations on disposable staging D1; execute schema, tenant-isolation, webhook replay, billing, PayPal, Retell and browser acceptance suites.
4. Founder explicitly approves the exact migration, Stripe/PayPal configuration, Worker deployment and controlled production transaction.
5. Apply additive/approved migrations, verify schema and catalog, deploy Worker code, then verify health and authenticated checkout/fulfillment with the designated test account.
6. If any check fails, disable new checkout/auto-top-up/number-order entry points using the reviewed feature gates, preserve customer evidence and provider events, and roll back the Worker to the last known-good version. Do not blindly reverse destructive migrations or delete payment/customer records; use a forward corrective migration and reconcile provider state.
7. Confirm customer balances, subscriptions, setup payments, number assignments and webhook queues reconcile before reopening sales. Record a dated verification report with concrete provider references and screenshots/log evidence.

## Explicit non-claims

This assessment does not establish that checkout is live, migrations are applied, Stripe prices exist, PayPal setup capture works, auto-top-up works, Retell number ordering is fully operational, or customer usage balances are production-verified. It does not authorize merge, deployment, production writes or customer charges.


## Current production evidence refresh — 2026-12-07

The separate Builder/assessment branch `plan/star69ai-commerce-autonomy-2026-12-07` was inspected, including its dated `docs/STAR69AI_COMMERCE_IMPLEMENTATION_PLAN_2026-12-07.md` (blob SHA `22e86e304d56e648394b7efa52216f31edd7d019`) and branch handoff (blob SHA `76525fd62e6f1eda2edcc7c707944d54922b9d29`). That report is useful evidence but was based on main `754ad878...` and incorrectly says PR #463 is still open/branch-only. GitHub now reports PR #463 merged to main at `47743d0636c40d1c4829834b2d556c3b33b50771`. Its production observations were rechecked read-only in this run rather than accepted on trust.

### Cloudflare observations

- Account connection returned the account containing Worker `avr-platform-api` and D1 `avr-trust-lab` (database ID `6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`).
- Latest listed Worker deployment: `903f1c0d-3bb3-4615-acc2-c6c62ee5b46c`, created `2026-12-07T12:42:40.583312Z`, with version `4490fd11-5319-43c2-9f62-5ad2584f6745` receiving 100% traffic. Deployment annotation references the current main commit's checkout/legal-version correction.
- Read-only D1 `sqlite_master` inspection confirms `avr_billing_catalog`, `avr_customer_auto_topup_settings`, `avr_customer_auto_topup_attempts`, `avr_phone_number_orders`, and billing/checkout tables exist.
- Read-only production catalog query confirms active/public rows and Stripe product/price references for `membership_standard` ($99 recurring, 400 minutes), `minutes_100` ($49/100), `minutes_300` ($129/300), and `minutes_600` ($234/600).
- `membership_prepaid_6` ($495) and `membership_prepaid_12` ($990) remain draft/private with no Stripe IDs. They are not public catalog offers. Their PayPal capture/term lifecycle remains unverified.
- Retired `minutes_50`, `minutes_1200`, and `minutes_2500` remain retired/private.
- Aggregate read-only counts: auto-top-up settings 0; auto-top-up attempts 0; phone-number orders 0; prepaid membership terms 0. No customer-level rows or personal data were queried. Cloudflare D1 reported zero rows written for the inspected SELECT queries.
- Worker script-settings metadata returned only observability/logpush-related settings; it did not expose the named customer-controlled billing launch flags. This is not evidence that those flags are absent from all runtime bindings/secrets. No secret values were read.
- The Cloudflare read-only inspection did not execute a customer checkout, create provider objects, change flags, or alter any production resource.

### Updated assessment consequences

| Area | Updated status | What is actually proven |
|---|---|---|
| Membership and three manual bundles | **Production catalog verified** | Active/public D1 rows plus non-null Stripe product and price references. Successful customer payment, webhook crediting, renewal and refund paths remain unverified. |
| Auto-top-up | **Missing / not operational** | Tables exist but zero settings/attempts. No customer-facing configuration or complete off-session payment lifecycle was evidenced. |
| Prepaid | **Partial / unavailable for purchase** | D1 entries remain draft/private and have no Stripe IDs; PayPal lifecycle and term ledger are not proven by the catalog. |
| Add-ons | **Missing from production catalog** | Current production query returned no recurring add-on catalog rows. A branch report describes a draft add-on branch; do not merge wholesale. |
| Phone ordering | **Partial / manual** | Production order table exists but has zero rows. The Builder report identifies request/quote/approval and manual fulfillment; the Worker admin transition verifies a supplied E.164 number through Retell GET rather than purchasing via Retell POST. |
| Worker deployment | **Live deployment verified** | The latest deployment is serving 100% traffic. This proves deployment routing, not end-to-end commerce correctness. |

### Builder coordination and conflicts

The Builder plan branch is a documentation-only assessment branch, not an application implementation branch. Its dated plan was read and reconciled against live D1 and current GitHub state. Its key production findings (catalog active, no auto-top-up settings/attempts, no add-on rows, manual phone fulfillment) were confirmed or qualified above. Its statement that PR #463 remained open is stale. No dedicated commerce Builder implementation PR or independent dated verification report was located beyond this planning branch. PR #469 is a dashboard layout PR and is outside this commerce assessment.

**Important policy reconciliation:** the Builder branch describes six- and twelve-month prepaid offers ($495/$990). These remain draft/private in production D1. They are not treated as available or newly approved by this assessment; founder confirmation is required before any checkout/publication work.

