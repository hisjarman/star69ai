# Star69AI Launch Readiness Assessment — 2026-12-09

**Assessment status: NOT READY FOR CUSTOMER BILLING / NOT LAUNCH-READY.**  
**Scope:** read-only source, deployment and production-D1 assessment. No application code, customer data, billing settings, secrets, Retell resources, production configuration, merge or deployment was changed.

## Executive decision

The website and existing platform Worker are deployed, and the new PayPal-only transition has been deployed to production. However, PayPal checkout is not complete: the latest open PR explicitly lists the missing order/capture, subscription, vault-token, webhook, renewal, refund and acceptance-test work. New customer billing must remain closed.

There is also a critical commercial-source conflict. This assessment follows the latest founder-approved requirements supplied for this launch review:
- Starter $99/month / 400 minutes; Growth $249/month / 1,000; Scale $499/month / 2,000.
- Setup $69.69 once.
- Fixed Minute Vault packs: 100/$49, 300/$129, 600/$234; 600+ receives 10% bonus.
- Monthly included minutes reset and do not roll over; purchased and bonus minutes never expire.
- Automatic top-up is off by default, explicitly authorized, and only credits after successful payment.
- PayPal is the intended sole customer-facing processor after full capability verification. Keep Stripe private only for legacy reconciliation/rollback until PayPal is proven and cutover approved.
- Retell connected paid calls strictly below $0.15/minute; public demos strictly below $0.10/minute.

The current main handoff, README, live D1 catalog, and PR #500 instead describe custom-minute pricing at $0.33/base minute. Production D1 also still has active membership and minute catalog rows with Stripe product/price IDs. This is not aligned with the founder-approved bundle schedule or the PayPal-only destination. Treat it as a launch-blocking source-of-truth/catalog migration, not as proof that a customer can pay.

## Evidence snapshot

### Git / source
- Repository: `hisjarman/star69ai`; default branch `main`.
- Main commit: `9ae06960bea94fffbcb40b394618a84564004aba` (2026-12-09 02:30:34Z), “Prepare PayPal-only billing transition and site cleanup”.
- Required standards read: `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md`. Its pre-publish gate requires real responsive, accessibility, form, content, legal and regression checks; it explicitly says not to mark unperformed checks passed.
- Required handoff read: `project-context/PROJECT_HANDOFF.md`. Its opening 2026-12-08 section is labelled authoritative within that document but conflicts with the latest founder requirements in this assessment. Older historical sections contain further conflicting prices and provider instructions. This needs a deliberate reconciliation rather than selectively copying old notes.

### Production deployment — directly checked in Cloudflare
- Cloudflare Pages project `star69ai-web` is connected to GitHub `hisjarman/star69ai`, production branch `main`, root directory `/`; custom domains `star69ai.com` and `www.star69ai.com` are attached.
- Canonical production Pages deployment `c8e9a897-8d47-4319-83bd-f1b210716fdd` succeeded at 2026-12-09 02:30:50Z from main commit `9ae06960bea94fffbcb40b394618a84564004aba`. This verifies the current main site release, not PayPal checkout.
- Current Pages “latest deployment” is a skipped preview for branch `billing/paypal-only-completion-2026-12-09`, commit `18e180d832455ad0100f2af67bf3ce180eb9bf3d`; it is not a production release.
- Production Worker `avr-platform-api` latest deployment `df2d1da8-5017-49b1-9e8f-65316e5a2804`, version `efe75ad0-45c6-4406-a3df-0b0130af05fe`, 100% traffic, created 2026-12-09 02:30:44Z. Worker settings annotate source commit `9ae06960bea94fffbcb40b394618a84564004aba`.
- Existing Workers also include `avr-trust-lab-api`, `star69ai-concierge`, and `star69ai-dev-agent`. Do not replace or disable any Worker as part of this assessment.
- The Worker settings expose PayPal client ID, secret and webhook ID bindings, but presence of bindings is not proof that credentials are valid or that payment lifecycle endpoints work. The production Worker also retains Stripe secret/webhook bindings and Stripe product/price identifiers in D1. No secret values were read.

### Production D1 — read-only queries against `avr-trust-lab`
Database ID: `6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`. Read-only SQL returned `changed_db=false`, `rows_written=0`.

- 74 tables exist. Billing structures include catalog, checkout intents, consent events, customer billing profiles, membership and included-minute ledgers, vault purchase/adjustment/reservation tables, auto-top-up settings/attempts/events, setup-fee payments, PayPal onboarding records and webhook deduplication.
- Catalog currently has Starter $99/400, Growth $249/1,000 and Scale $499/2,000 marked active/public, but each membership still carries Stripe product/price IDs.
- `custom_minutes` is active/public at 33 cents per minute and still has Stripe product/price IDs. This directly conflicts with the approved fixed bundle schedule ($49/$129/$234).
- Fixed historical rows `minutes_100`, `minutes_300`, `minutes_600` and other quantities are retired, hidden, zero-priced and have null Stripe IDs. Their retirement is safer than accidental sale but they are not the approved current catalog.
- Membership schema still requires non-null `stripe_customer_id`, `stripe_subscription_id` and `stripe_price_id` for active/trialing membership rows. Vault purchase, auto-top-up attempt, recurring bundle subscription and overage ledgers also retain Stripe-specific columns/source types. The provider-neutral ledger PR is therefore only a partial migration until the production schema and all code paths can support PayPal without those constraints.
- Setup-fee ledger accepts historical 6900 and current 6969 cents, and stores PayPal order/capture IDs. This is schema capability only, not proof of a successful $69.69 capture.
- Customer snapshot: 1 customer row, 0 active memberships, 0 setup-fee payment rows, 0 vault purchase rows, 0 auto-top-up settings rows. This reduces migration risk but does not prove there are no legacy agreements outside these queried tables.

### Open PRs / active billing work
- [PR #500 — Carry Codex PayPal billing foundation onto current main](https://github.com/hisjarman/star69ai/pull/500), branch `billing/paypal-only-completion-2026-12-09`, head `18e180d832455ad0100f2af67bf3ce180eb9bf3d`, open and unmerged at assessment. It carries the provider-neutral ledger/schema contract, removes legacy Stripe Checkout from public onboarding resume, retains `rejectNewStripeBilling()` guards and adds a quote helper. It explicitly says the following are still missing: authenticated PayPal Orders checkout/capture, customer-present approval and vault-token lifecycle, subscription creation, signed webhook reconciliation, membership activation/renewal/retry/dunning/cancellation, minute crediting, setup-fee integration, refunds/reversals/idempotent recovery and sandbox end-to-end tests. It states no production migration/deployment/payment was performed.
- [PR #493 — Open membership checkout while keeping unverified billing extras locked](https://github.com/hisjarman/star69ai/pull/493) is open. Do not interpret the title as proof that checkout is safe or that all provider paths work; verify the latest diff and deployment before any release.
- [PR #487 — Provider-neutral billing ledger](https://github.com/hisjarman/star69ai/pull/487) is open/previously listed as an active migration step. Verify its exact latest head and checks before relying on it.
- [PR #482 — Retell cost ceiling](https://github.com/hisjarman/star69ai/pull/482) remains draft, open and dirty/unmergeable in the observed GitHub response. It describes a fail-closed pre-activation design, but has not been merged or deployed. Claimed planning estimates are $0.093/min paid and $0.0866/min public demo before add-ons; they are not provider-billed runtime measurements. The draft notes account-wide concurrency, extra knowledge-base and external SIP carrier costs are not allocated by the per-agent gate.
- Additional older open PRs exist. Review only those touching the launch-critical surface; do not close, overwrite or merge unrelated work.

## Status by launch control

| Area | Status | Evidence / reason |
|---|---|---|
| Main source and design standards | **implemented** | Required handoff and design standard read; main SHA recorded. |
| Production Pages | **live-verified** | Cloudflare canonical production deployment succeeded from main SHA; domains attached. |
| Production platform Worker | **live-verified** | Worker deployment/version and 100% traffic directly read from Cloudflare. |
| Approved three membership prices | **partial** | D1 amounts/minutes match; catalog still Stripe-bound; PayPal recurring path unproven. |
| $69.69 setup fee | **partial** | D1 schema accepts amount and PayPal order/capture references; no payment record or end-to-end capture evidence. |
| Minute Vault approved fixed packs | **broken** | Production active catalog remains custom $0.33/min; approved $49/$129/$234 packs are retired/absent from active catalog. |
| 600+ 10% bonus and non-expiry | **partial** | Existing handoff/PR quote helper describes 600+ bonus and non-expiry, but approved pack pricing, PayPal capture/credit/reversal and end-to-end reconciliation remain unverified. |
| 5,000-minute cap | **implemented / deployment evidence recorded** | Handoff records PR #495, migration `20261208_customer_minute_balance_cap_5000.sql`, eight enforcement triggers and successful production Worker/Pages runs. Current assessment did not independently rerun all trigger edge cases. |
| PayPal one-time checkout | **missing** | PR #500 explicitly says authenticated Orders checkout/capture integration remains incomplete. |
| PayPal recurring memberships | **missing** | Subscription creation, activation, renewal, retry/dunning/cancellation and signed webhook reconciliation remain incomplete per PR #500. |
| PayPal vault / saved payment | **missing** | Customer-present approval and secure vault token lifecycle remain incomplete; no automatic top-up settings exist for current customer. |
| Automatic top-up consent and safeguards | **partial** | Schema defaults disabled and requires catalog, monthly cap and consent evidence; provider authorization/charge/credit success path not proven and current table is Stripe-specific. |
| Stripe removal from new customer paths | **partial** | Main commit and PR #500 block selected legacy Stripe checkout paths; production retains Stripe bindings, IDs and Stripe-specific schema. Do not treat retained legacy support as new-customer authorization. |
| Retell paid cost ceiling | **partial** | PR #482 draft contains a pre-activation gate design and policy tests; not merged/deployed/live-verified. |
| Retell public demo ceiling | **partial** | PR #482 draft says per-call live configuration read and fail-closed threshold; not merged/deployed/live-verified. |
| Retell actual cost / account-wide costs | **missing** | No live provider cost measurement or complete allocation evidence; extra concurrency/KB/SIP costs excluded in draft. |
| Full customer journey | **partial** | Public site deployed and dashboard preview exists per handoff, but no verified PayPal onboarding → setup capture → membership → provisioning → vault purchase → renewal/cancel journey. |
| Authenticated browser, demo and role QA | **missing** | Handoff says Crew audit and actual browser/microphone demo remain unperformed; current run did not execute authenticated UI. |
| Production release approval | **missing** | Payment and Retell blockers remain; billing launch gate must remain closed. |

## Exact next work and acceptance criteria

### Priority 1 — reconcile commercial source of truth (no release until done)
1. Update the current handoff's top-level commercial source section, README, customer pricing UI/legal terms, Worker quote logic, tests and catalog migration to the founder-approved fixed bundles: 100/$49, 300/$129, 600/$234; 600+ gets 10% bonus; purchased/bonus minutes never expire.
2. Remove the $0.33 custom-minute quote path from customer-facing and backend checkout. Do not reactivate legacy zero-priced rows until a migration defines the approved fixed-pack records and PayPal product/amount mapping.
3. Acceptance: automated tests assert exact cents/minutes for all three packs, the bonus boundary (599 vs 600), expiry behavior, 5,000 committed-minute capacity including bonus, and reject all stale custom-price requests. Public pricing, checkout quote, D1 catalog and accepted order snapshot must agree byte-for-byte on values.

### Priority 2 — complete PayPal in the existing Worker
1. Finish authenticated PayPal Orders create/approve/capture for $69.69 setup and one-time vault packs; bind every order to server-derived customer identity, immutable price snapshot, idempotency key and capacity reservation.
2. Implement PayPal Subscriptions for Starter/Growth/Scale; signed webhook verification, event deduplication, out-of-order/replay handling, renewal grants/reset, payment failures/retries/dunning, cancellation and refunds/reversals.
3. Replace Stripe-only membership/vault/auto-top-up schema constraints with provider-neutral references while retaining legacy Stripe history for reconciliation. Do not delete legacy records.
4. Implement customer-present PayPal Vault consent/tokenization for optional automatic top-ups. Off by default; explicit separate consent, threshold, monthly cap and 5,000-minute cap; credit base+bonus only after confirmed capture. Failed, pending, disputed, replayed or mismatched payment must not credit.
5. Acceptance: PayPal sandbox test suite passes successful/declined/canceled/expired/mismatched amount/customer/replayed/out-of-order webhook, duplicate capture, refund, dispute, subscription renewal/failure/cancel, token revoke and cap-boundary cases. No real charge. Independently reconcile provider events, D1 ledger and customer-visible balance.

### Priority 3 — Retell safeguards
1. Resolve PR #482 conflicts, review every supported paid/demo agent configuration, and merge only after checks and founder approval.
2. Prove fail-closed pre-activation and per-demo-call checks, unknown configuration rejection, add-on/phone-number cost allocation and no bypass via alternate agent provisioning or webhook paths.
3. Acceptance: paid connected estimate strictly less than $0.15/min and demo strictly less than $0.10/min for every permitted configuration; at/above thresholds and unknown prices rejected. Measure real provider invoice/usage samples and account-wide fees before enabling paid/demo traffic.

### Priority 4 — full journey and regression
- Test discovery inquiry (not account/payment authorization), demo consent/disclosure and live call, approved agent handoff, setup payment, membership activation, phone-number provisioning, customer dashboard, one-time vault pack, optional top-up consent, usage debit, renewal reset, cancellation, refund/dispute and admin support.
- Test tenant isolation, webhook replay/idempotency, rate limits, mobile/tablet/desktop at 360/768/1280, accessibility, SEO, legal copy and rollback. No real charges; use PayPal sandbox and isolated D1.

### Priority 5 — release gate
- Keep billing launch flag closed until PayPal and Retell acceptance evidence is attached, production catalog is verified, and founder explicitly approves release.
- Deploy only through the existing Worker `avr-platform-api` and Pages `star69ai-web` pipeline after reviewed PRs and approved change window. No replacement Worker is indicated by current evidence.
- After deployment, independently verify Cloudflare Worker version/traffic, Pages canonical production deployment/commit/domains, production D1 read-back, and authenticated customer journey. A merged PR or successful CI alone is not deployment proof.

## Founder decisions / approvals still required

- Confirm this assessment's fixed-pack pricing schedule is the governing current commercial model over the conflicting 2026-12-08 handoff/README $0.33 custom-minute model. This assessment uses the fixed-pack schedule because it is the explicit current launch instruction.
- Approve the final PayPal-only migration/cutover only after all sandbox acceptance criteria pass; do not expose Stripe as a customer option.
- Approve Retell cost-gate merge/deployment after tests and account-wide cost allocation are evidenced.
- Approve production billing gate opening only after all above evidence is recorded.

## Assessment limitations

- No application files were modified, no D1 write/migration was executed, no provider credentials were tested, no PayPal sandbox transaction was run, no Retell agent was changed/called, and no authenticated browser QA was performed.
- Production Worker settings expose the presence of secret bindings but not their values or validity.
- This report is a readiness assessment, not a launch approval.
