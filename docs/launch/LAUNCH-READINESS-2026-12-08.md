# Star69AI Launch Readiness Assessment — 2026-12-08

**Assessment stage:** Day 2 — PayPal membership checkout, vault and renewal gaps (Day 1 baseline refreshed against current main and production)
**Repository:** `hisjarman/star69ai`
**Base branch / commit:** `main` / `bf5b73669c1c1523b960c77944a1a9792cd8ae22`
**Assessment branch:** `automation/launch-assessment-2026-12-08`
**Scope:** Read-only assessment. No application code, customer/payment records, production D1, provider configuration, secrets, Retell resources, merges or deployments changed by this assessment.

## Executive decision

**NOT LAUNCH READY.** The public-facing processor wording was neutralized, but production still uses Stripe for recurring membership and Minute Vault billing. PayPal's signed webhook receiver is deployed, but the current handler only verifies and records webhook events; it does not reconcile captures, grant memberships, credit minutes, renew agreements, or process refunds/reversals. The new provider-neutral PayPal ledger is a source-only open PR and is not applied to production. PayPal customer approval, risk-data capture, vaulted token encryption, recurring agreement creation and merchant-initiated renewal remain unimplemented.

A second independent blocker is that the production Minute Vault catalog conflicts with the latest founder-approved prices. Production currently exposes 100/$33, 300/$99, and 600/$198 plus a custom $0.33/minute entry. The approved offer is 100/$49, 300/$129, 600/$234; purchases of 600+ receive 10% bonus; purchased and bonus minutes never expire. The live minute-batch schema/code and legacy expiry handling must be reconciled before release. Do not revive the retired 6-/12-month prepaid catalog entries.

## 1. Current source, branch and deployment evidence

| Check | Status | Evidence |
|---|---|---|
| Project handoff read | **REVIEWED** | `project-context/PROJECT_HANDOFF.md`; historical sections conflict and must not be treated as current truth without source/deployment verification. |
| Design/content standards read | **REVIEWED** | `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md`. |
| Current main | **LIVE-VERIFIED** | `bf5b73669c1c1523b960c77944a1a9792cd8ae22`, commit message “Record Star Crew rate limiting and Worker version 147”; parent `b8b894ad8618f83fb81ca82ecbefc4113ad7bf55`. |
| Production Worker | **LIVE-VERIFIED** | Cloudflare `avr-platform-api`; latest deployment `e6c50061-2ad6-47df-8adf-6b425477b958`, version `64e2f480-f516-4a01-988d-d2dc8d43874b`, 100% traffic, deployed 2026-12-08T11:38:24Z. Annotation: rate-limit Star Crew AI assistant requests. |
| Production Pages | **LIVE-VERIFIED** | Project `star69ai-web`; deployment `22d24b10-1324-4d2a-9436-4babd81f8745`, success, production/main, commit `bf5b73669c1c1523b960c77944a1a9792cd8ae22`; aliases star69ai.com and www.star69ai.com. |
| Latest Pages commit alignment | **LIVE-VERIFIED** | Deployment trigger commit equals current main `bf5b73669c1c1523b960c77944a1a9792cd8ae22`. |
| Staging preview | **PARTIAL / NOT AVAILABLE** | Recent preview deployments for PR branches were skipped because `preview_deployments_disabled`; do not use production preview URLs for payment testing. |
| Latest dated launch assessment | **REVIEWED / STALE BASE** | `docs/launch/LAUNCH-READINESS-2026-12-07.md` exists on `automation/launch-assessment-2026-12-07` based on earlier main `5b5079467f845c9d44ae4613186df804b74eb52c`. This report refreshes it against current main and current production. |
| Active PayPal implementation work | **PARTIAL / OPEN PR** | PR #487, `billing/paypal-provider-neutral-ledger-2026-12-08`, head `6bff98b86f5498b6087672a31bb7127ed7b1ca23`; source-only migration foundation, not merged into current main or deployed. |
| PayPal migration design | **REVIEWED** | PR #481 / `docs/PAYPAL_ONLY_BILLING_MIGRATION.md` is referenced in the PR description; confirm exact current path before relying on it. |
| Latest PayPal webhook receiver | **LIVE-VERIFIED AS DEPLOYED; FUNCTIONALLY PARTIAL** | PR #486 and Worker deployment `a3ef2935-42b5-4b75-93c5-885fddbe7688` version `e8e96178-c36f-40a1-9ebb-451c17acd896`; superseded by current Worker version 147. |
| Webhook reconciliation | **MISSING** | `tests/paypal-webhook-verification.test.py` explicitly asserts signature verification, event recording and `processed:false`; it explicitly notes no membership activation or minute credit. |

## 2. Authoritative commercial contract

Use the latest founder-approved terms for all implementation and acceptance work:

| Offer | Approved terms |
|---|---|
| Starter | $99/month; 400 included minutes |
| Growth | $249/month; 1,000 included minutes |
| Scale | $499/month; 2,000 included minutes |
| Setup | $69.69 one-time |
| Included minutes | Reset at each paid renewal; no rollover |
| Minute Vault | 100/$49; 300/$129; 600/$234 |
| 600+ bundle | 10% bonus minutes after successful payment |
| Purchased/bonus minutes | Never expire |
| Automatic top-up | Customer-controlled, off by default, explicit authorization, selected bundle/threshold, monthly spend cap, failure safeguards; 10% bonus only after successful payment |
| Overage | No per-minute overage |
| Payment presentation | No customer-facing Stripe branding. PayPal intended as sole customer-facing processor only after complete capability verification and founder-approved cutover. Stripe remains private rollback until then. |
| Retell cost guardrails | Paid connected calls below $0.15/minute; public demo calls below $0.10/minute. |

Do not use retired $69 setup, $99/200 or single-plan-only wording, $0.33/$0.39 per-minute prices, 12-month expiry, prepaid discounts or retired prepaid plans.

## 3. PayPal capability assessment

| Requirement | Status | Evidence / gap |
|---|---|---|
| Customer-facing neutral payment-provider copy | **LIVE-VERIFIED / PARTIAL** | PR #484, commit `76bec69afdb8b37a9362e6ce7e0f8bcbd368917e`, Pages deployment `7f58f93f-2bfb-44ce-af6c-65d6516ba2ea`; neutral copy is deployed. Hosted checkout may still display provider branding. |
| PayPal one-time setup order/capture verification | **PARTIAL** | Historical PayPal setup route/schema exists; current $69.69 is reflected in latest handoff and migration compatibility, but do not assume this alone proves a customer journey. Verify route, capture lookup and idempotent ledger reconciliation before release. |
| PayPal membership approval UI | **MISSING** | PR #487 explicitly excludes customer-present approval UI and required PayPal risk-data libraries. |
| PayPal vaulted payment token | **MISSING** | PR #487 adds schema only. No production migration; no token creation/persistence flow. |
| Token encryption / fingerprint key lifecycle | **MISSING** | Migration has `provider_token_ciphertext` and `provider_token_fingerprint`, but Worker-side authenticated encryption, keyed HMAC, secret management, rotation/recovery and tests are not implemented by the schema. |
| Immutable billing consent | **PARTIAL** | PR #487 adds append-only consent table and contract tests; source-only and not production-applied. UI consent capture and persisted exact terms hash remain to be wired and verified. |
| Signed PayPal webhook receiver | **LIVE-VERIFIED / PARTIAL** | `POST /api/paypal/webhook` deployed. Test `tests/paypal-webhook-verification.test.py` verifies PayPal verification API signature checks and duplicate-event insert guard. |
| Webhook event → payment reconciliation | **MISSING** | Current handler records verified events with `processed:false`; it does not independently verify/capture/order lookup or reconcile entitlement changes. |
| PayPal initial monthly membership | **MISSING** | No customer-approved vaulted recurring agreement or PayPal membership entitlement path. |
| PayPal recurring renewals | **MISSING** | PR #487 adds agreement/attempt schema only; no merchant-initiated charge scheduler, stored-credential metadata, retry/dunning or cancellation lifecycle. |
| PayPal manual Minute Vault checkout | **MISSING** | Current active bundle catalog and checkout references remain Stripe-based and prices conflict with approved baseline. |
| PayPal automatic top-up | **MISSING** | Current D1 has Stripe-specific auto-top-up settings/attempts. No PayPal vaulted-token charge path or success-only bonus reconciliation. |
| Refunds, disputes and reversals | **MISSING** | Provider-neutral attempt schema includes statuses/purpose, but end-to-end webhook reconciliation and ledger reversal behavior are absent. |
| PayPal Sandbox lifecycle suite | **MISSING** | PR #487 expressly excludes full Sandbox lifecycle validation. No live charges/tokens should be used as a substitute. |
| Stripe rollback path | **IMPLEMENTED / PRESERVE** | Stripe remains current recurring membership and bundle processor; keep all secrets, products, prices, webhooks and ledger references intact until PayPal cutover is accepted. |

### PR #487 source review

PR #487 adds `cloudflare/migrations/20261208_provider_neutral_billing_ledger.sql` and `tests/provider-neutral-billing-ledger.test.py`. New tables include:
- `avr_billing_consents` (append-only consent evidence)
- `avr_billing_payment_methods` (provider token ciphertext/fingerprint)
- `avr_billing_agreements` (recurring agreement schedule/status)
- `avr_billing_payment_attempts` (idempotent payment lifecycle)

Its tests exercise SQLite foreign keys, unique token fingerprints, allowed providers, payment-attempt uniqueness and immutable consent. This is useful schema groundwork, not a working payment integration. The migration is not applied to production.

## 4. Production D1 evidence — read-only

Database: `avr-trust-lab`, ID `6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`, production, 74 tables, region ENAM.

Read-only catalog query against `avr_billing_catalog` returned:

| Catalog key | Amount | Minutes | Status | Finding |
|---|---:|---:|---|---|
| `membership_starter` | $99/month | 400 | active/public | Matches approved price/allowance |
| `membership_growth` | $249/month | 1,000 | active/public | Matches |
| `membership_scale` | $499/month | 2,000 | active/public | Matches |
| `minutes_100` | $33 | 100 | active/public | **Broken vs $49** |
| `minutes_300` | $99 | 300 | active/public | **Broken vs $129** |
| `minutes_600` | $198 | 600 | active/public | **Broken vs $234** |
| `custom_minutes` | $0.33/min | 1 | active/public | **Broken: retire from new sales; no per-minute offer** |
| `membership_prepaid_6` | $495 | 400 | retired/private | Keep retired; do not revive |
| `membership_prepaid_12` | $990 | 400 | retired/private | Keep retired; do not revive |
| `membership_standard` | $99/month | 400 | retired/private | Historical row only |

Relevant production tables found include `avr_customer_memberships`, `avr_customer_setup_fee_payments`, `avr_minute_bundle_purchases`, `avr_minute_ledger`, `avr_minute_vault_periods`, `avr_customer_auto_topup_settings`, `avr_customer_auto_topup_attempts`, `avr_customer_auto_topup_events`, `avr_billing_checkout_intents`, and `avr_billing_events`.

The production schema still contains Stripe-specific fields and tables (for example `stripe_subscription_id`, `stripe_checkout_session_id`, `stripe_payment_intent_id`). That is acceptable during the rollback period, but a provider-neutral ledger must be made authoritative for new PayPal transactions without corrupting historical Stripe records.

A read-only count confirmed one existing `avr_customers` row. No customer/payment data was changed. Do not infer a successful payment test from the low customer count or empty transaction tables.

**Minute expiry conflict:** the production minute-bundle purchase schema and prior handoff describe batch expiry/12-month expiry. The approved no-expiry rule requires a carefully staged forward-only migration and changes to every consumer/expiry path. Merely changing catalog prices is insufficient.

## 5. Highest-priority implementation sequence

### P0 — Correct source-of-truth contract and catalog
1. Reconcile current main, the dated launch assessment and the newest founder-approved commercial requirements. Remove contradictory historical instructions from active implementation docs without deleting audit history.
2. Replace active Minute Vault catalog amounts with $49/$129/$234; remove the active custom-minute $0.33 offer from new customer paths.
3. Implement the 10% bonus only for successful 600+ minute purchases; store base and bonus separately and ensure idempotent crediting.
4. Remove expiry from purchased/bonus credits; make scheduled expiry target monthly included-minute periods only. Monthly included allowance expires at the paid cycle end.
5. Preserve Stripe historical rows and existing customer entitlements; do not bulk-edit customer balances.

**Acceptance:** D1 migration smoke test against a copy containing historical rows; catalog read-back shows exact approved amounts; tests prove 600-minute purchase yields 660 total, failed/pending payment yields zero credit, duplicate webhook yields one credit, purchased/bonus batches have no expiry, and monthly included minutes expire/reset only at renewal.

### P1 — PayPal approval, token and consent
1. Build a customer-present PayPal approval flow that displays the exact $69.69 setup charge, plan amount/cadence, renewal terms and selected optional top-up consent separately.
2. Integrate PayPal-required risk-data acquisition (FraudNet/Magnes) at the customer-present transaction point.
3. Persist provider token only after PayPal confirms approval; encrypt token using Worker-side authenticated encryption and a dedicated secret-managed key; store keyed fingerprint only for deduplication.
4. Record immutable consent: customer, provider, terms version/hash, exact plan/amount/cadence, top-up authorization/cap, affirmative action, timestamp and actor. Do not bundle top-up consent into membership consent by default.

**Acceptance:** mocked and Sandbox tests prove no token or agreement without explicit customer approval; no plaintext token/PAN/CVV stored; key rotation/recovery procedure tested; changed terms require new consent; consent rows cannot update/delete.

### P2 — Reconciliation and renewal engine
1. Verify webhook signature and deduplicate event ID.
2. Fetch authoritative PayPal order/capture/agreement state server-side; never trust browser return or webhook payload alone as payment proof.
3. Reconcile successful capture atomically with payment attempt, membership state and entitlements; pending, failed, ambiguous, refunded or disputed payments never grant service/minutes.
4. Implement monthly merchant-initiated renewal against the approved vaulted token with stored-credential metadata, exact amount/currency, idempotency, bounded retries, dunning, pause/cancel and failed-payment behavior.
5. Implement refund/dispute/reversal logic that reverses the correct original ledger credit without negative/duplicate entitlements.

**Acceptance:** replay, out-of-order, duplicate, timeout, partial capture, failed capture, refund, dispute and retry fixtures; exactly-once entitlement behavior; renewal clock anchored to verified paid period; no renewal/setup double-charge.

### P3 — Manual and automatic Minute Vault via PayPal
1. Manual bundle purchase uses exact approved package price and server-side product snapshot.
2. Automatic top-up off by default; customer selects package and threshold; explicit saved-token authorization and monthly spend cap required.
3. Credit 10% bonus only after successful verified capture and only for packages at/above 600 base minutes.
4. Failure, authentication-required or cap-exceeded attempts stop safely and do not credit minutes.

**Acceptance:** success/failure/duplicate/decline/reversal/cap-exceeded tests; successful 600 bundle credits 660; 100/300 have no bonus; no payment attempt when disabled; customer can revoke authorization.

### P4 — PayPal cutover and rollback
1. Run the full PayPal Sandbox lifecycle for setup, membership initial approval, renewal, manual bundle, automatic top-up, cancellation, refund, dispute and webhook replay.
2. Run static, Worker unit/integration, migration, security and authenticated customer browser tests.
3. Confirm PayPal Live account/webhook configuration only through read-only verification until founder authorizes cutover.
4. Keep Stripe operational and hidden from customer-facing copy until founder approves PayPal cutover after all gates pass.
5. Cut over new sales only with an approved migration/rollback plan; existing Stripe subscriptions must continue servicing/canceling correctly. Do not migrate existing mandates/tokens implicitly.

**Acceptance:** all test evidence recorded with commit, workflow run, Sandbox event/capture IDs, and D1 test fixture results; zero unresolved reconciliation mismatches; founder explicitly approves cutover. No live payment test charge is authorized by this assessment.

## 6. Test commands and dependencies

Run in the repository after the corresponding implementation exists:

```bash
python tests/paypal-webhook-verification.test.py
python tests/provider-neutral-billing-ledger.test.py
python tests/three-tier-managed-billing-contract.test.py
python tests/combined-stripe-setup-checkout.test.py
```

Also required before release:
- Full repository CI and CodeQL on the exact PR head and merge candidate.
- Disposable SQLite migration tests with legacy Stripe memberships, historical setup fees, purchases, refunds and expiry batches.
- Worker route tests for PayPal Orders v2, vault token, webhook verification/reconciliation and renewal scheduler.
- Authenticated browser acceptance using isolated PayPal Sandbox and dedicated staging D1/Worker/Clerk; no production checkout.
- PayPal developer account/app/webhook configuration and approved risk-data library integration.
- Dedicated Worker secrets for token encryption/HMAC fingerprinting and rotation; do not put secrets in source or assessment docs.

## 7. Other launch gates still open

| Area | Status | Required evidence |
|---|---|---|
| Retell paid-call cost below $0.15/min | **PARTIAL / NOT LIVE-VERIFIED** | Inspect `billing/retell-cost-ceiling-2026-12-07` and PR/workflow; source/CI alone is not production proof. Verify actual provider cost telemetry, reservations and hard stop against paid-call ceiling. |
| Public demo below $0.10/min | **PARTIAL / NOT LIVE-VERIFIED** | Require demo-specific per-call budget, concurrency/rate cap and verified provider cost measurement; fail closed when cost data unavailable. |
| Retell number purchasing/provisioning | **PARTIAL** | Retell-only number flow is required; complete authenticated order, assignment, cancellation/refund and idempotency acceptance before launch. |
| Customer onboarding → receptionist LIVE | **PARTIAL / NOT E2E VERIFIED** | First payment, paid setup, managed configuration, Retell number assignment, test call, admin LIVE activation and billing anchor need one controlled end-to-end staging pass. |
| Customer dashboard billing | **PARTIAL** | Must accurately display three plans, included-minute reset, purchased-credit non-expiry, bundle prices, payment status, cancellation and provider-neutral payment method without Stripe branding. |
| Staging isolation | **BLOCKED** | PR #399 reports separate Pages/D1 resources but no deployed staging Worker/Pages customer journey; preview deployments disabled. Need secure staging credentials/config and isolated deployment. |
| Authenticated customer tests | **MISSING** | No complete authenticated paid customer journey has been performed. No live charges are authorized merely to test. |

## 8. Risks and rollback / production release steps

**Risks**
- Double charging or duplicate entitlements if Stripe and PayPal webhooks both reconcile the same business event.
- Granting minutes from unverified browser returns or unsigned/duplicate/out-of-order events.
- Token leakage if encrypted storage is added without proper authenticated encryption, key isolation and rotation.
- Existing Stripe subscriptions may be disrupted by premature removal of Stripe secrets, routes or webhook handling.
- Legacy expiry code may delete approved non-expiring Minute Vault credits.
- Customer-visible checkout may still show provider branding even when local UI copy is neutral.
- A production D1 migration could break existing Stripe-specific queries if it is not additive and backward-compatible.

**Rollback plan (only after a separately approved release)**
1. Capture a production D1 time-travel bookmark and export the relevant schema/catalog/ledger evidence.
2. Deploy additive schema first; verify indexes, triggers and foreign keys before routing traffic.
3. Keep Stripe checkout/webhooks and historical subscription handling intact during PayPal pilot.
4. Enable PayPal for a controlled allowlist only after founder approval; keep an immediate feature-flag rollback to Stripe for new checkout.
5. On mismatch, disable new PayPal checkout/renewal attempts, preserve verified provider event/payment records, reconcile each attempt, and do not issue duplicate charges or credits.
6. Never restore a D1 snapshot over new customer transactions without a ledger reconciliation plan.
7. Full Stripe retirement requires a separate founder-approved decision after all customers/mandates are migrated or otherwise resolved.

## 9. Founder-only approvals / blockers

- Approve the final PayPal Live customer approval UX, recurring agreement terms and required risk-data collection.
- Approve the exact no-expiry Minute Vault migration semantics and the handling of existing expiring batches.
- Provide/confirm the secure PayPal token-encryption key lifecycle and staging credentials through protected settings, not chat or source.
- Approve any production migration, provider routing change, PayPal Live webhook change, customer pilot or cutover.
- Approve the final PayPal-only cutover only after full Sandbox lifecycle evidence and rollback review.
- Approve any real customer charge; this assessment does not authorize test charges.

## 10. Immediate next tasks

1. Complete PayPal customer-present approval + required risk data + encrypted token storage + immutable consent on a focused Builder branch.
2. Implement webhook reconciliation and agreement renewal lifecycle; do not merely record events.
3. Fix the active production catalog to the approved Minute Vault prices and eliminate active per-minute offer in a reviewed additive migration.
4. Reconcile non-expiring purchased/bonus credits with all existing expiry and ledger paths.
5. Implement PayPal manual/automatic top-up and exactly-once bonus crediting.
6. Deploy and validate isolated staging, then run the full Sandbox lifecycle.
7. Reassess Retell cost guards and complete customer journey before any launch decision.

**Launch decision:** NO-GO. Source and deployment are current, but PayPal membership/renewal/vault capabilities are not implemented, Minute Vault catalog prices are wrong, purchased-minute expiry conflicts with the approved contract, and full staging/customer acceptance remains incomplete.
