# Star69AI Launch Readiness Assessment — 2026-12-07

**Assessment stage:** Day 1 — production and source audit  
**Repository:** `hisjarman/star69ai`  
**Base branch / commit:** `main` / `5b5079467f845c9d44ae4613186df804b74eb52c`  
**Assessment branch:** `automation/launch-assessment-2026-12-07`  
**Scope:** Read-only assessment. No application code, production data, billing configuration, secrets, Retell resources, D1 records, merges, or deployments changed by this assessment.

## Executive decision

**NOT LAUNCH READY.** The three monthly membership catalog entries and $69.69 setup fee are present in production. The production Pages deployment and Worker deployment are current through the PayPal webhook receiver commit. However, the live Minute Vault catalog still uses the old $0.33/minute pricing, and the production schema/previous handoff retain expiring purchased-minute batches, which conflict with the founder-approved $49/$129/$234 bundles and non-expiring purchased credits. PayPal recurring memberships, vault-token renewals, and payment reconciliation are not implemented. The PayPal webhook receiver is deployed but only verifies and records events; it does not grant entitlements. The Retell cost-control work has passing CI but remains a draft PR and is not deployed.

No customer membership or paid setup transaction was found in the production D1 read-only counts. Do not interpret that as a successful end-to-end checkout test.

## 1. Repository and release evidence

| Check | Status | Evidence |
|---|---|---|
| Project handoff read | **IMPLEMENTED / REVIEWED** | `project-context/PROJECT_HANDOFF.md`; contains historical sections that conflict and must be reconciled. |
| Design/content standards read | **IMPLEMENTED / REVIEWED** | `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md`. |
| Main commit | **LIVE-VERIFIED** | `5b5079467f845c9d44ae4613186df804b74eb52c`, merge of PR #486. |
| Production Pages | **LIVE-VERIFIED** | Cloudflare project `star69ai-web`; production deployment `716c0ff7-5715-49b3-979a-9b500bd7d5cb`, success, branch `main`, commit `5b5079467f845c9d44ae4613186df804b74eb52c`. Domains listed: `star69ai.com`, `www.star69ai.com`. |
| Production Worker | **LIVE-VERIFIED** | `avr-platform-api`; latest active deployment `a3ef2935-42b5-4b75-93c5-885fddbe7688`, 100% traffic to version `e8e96178-c36f-40a1-9ebb-451c17acd896`, annotation identifies PR #486 webhook receiver. |
| Worker scheduled trigger | **LIVE-VERIFIED** | Cron `17 6 * * *` is installed on `avr-platform-api`. |
| Pages staging | **PARTIAL / NOT VERIFIED** | Cloudflare staging project exists, but latest preview deployment is skipped because preview deployments are disabled. |
| Browser/authenticated visual QA | **NOT TESTED** | No authenticated browser session or responsive visual inspection performed in this assessment. |
| Public Worker health response | **NOT VERIFIED** | Cloudflare deployment metadata was inspected; direct HTTP health endpoint retrieval was unavailable through the connected read-only tools. |

**Open PRs of launch significance:**

- **#487 — Provider-neutral billing ledger:** open, non-draft; branch `billing/paypal-provider-neutral-ledger-2026-12-08`, head `6bff98b86f5498b6087672a31bb7127ed7b1ca23`. Adds schema foundation only. CI evidence: Minute Vault/Call Shield, staging isolation and CodeQL workflows completed successfully. No production D1 migration or checkout behavior change.
- **#481 — PayPal-only migration architecture:** open draft; documentation/design only. No PayPal recurring checkout, vault, renewal, or top-up implementation.
- **#482 — Retell cost ceiling:** open draft; head `408a2b740e0f2370fbc286086da1f65605fc4847`. Its Retell cost validation, related billing/staging checks and CodeQL workflows completed successfully on Dec 7, but the PR is not merged or deployed and is not mergeable against its recorded base. Treat it as branch-only.
- Other open PRs include customer usage UI, Retell number add-on, admin UI, staging path, Call Shield and cosmetic/navigation changes. They are not launch blockers unless they affect a required launch journey; avoid expanding scope into these.

## 2. Commercial source of truth vs production

Founder-approved requirements for this assessment:

- Starter $99/month / 400 included minutes.
- Growth $249/month / 1,000 included minutes.
- Scale $499/month / 2,000 included minutes.
- One-time setup $69.69.
- Included minutes reset at paid renewal and do not roll over.
- Minute Vault: 100/$49, 300/$129, 600/$234; 10% bonus on a single purchase of 600+ minutes; purchased and bonus minutes never expire.
- Customer-controlled automatic top-up, off by default, explicit authorization and spend safeguards; bonus only after successful payment.
- PayPal is the intended customer-facing processor only after all PayPal lifecycle functions are verified. Keep Stripe privately available as rollback until founder approves cutover.
- Retell ceilings: paid calls strictly below $0.15/connected minute; public demos strictly below $0.10/connected minute.

### Production D1 catalog read-back

Database: `avr-trust-lab`, ID `6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`.

| Catalog item | Production value | Required value | Status |
|---|---:|---:|---|
| Starter | $99 / 400 min | $99 / 400 min | **LIVE-VERIFIED** |
| Growth | $249 / 1,000 min | $249 / 1,000 min | **LIVE-VERIFIED** |
| Scale | $499 / 2,000 min | $499 / 2,000 min | **LIVE-VERIFIED** |
| Setup fee | $69.69 supported by production setup-payment schema and latest release handoff | $69.69 | **LIVE-VERIFIED** for release/migration evidence; no paid transaction observed |
| 100-minute bundle | $33 | $49 | **BROKEN / PRICE MISMATCH** |
| 300-minute bundle | $99 | $129 | **BROKEN / PRICE MISMATCH** |
| 600-minute bundle | $198 | $234 | **BROKEN / PRICE MISMATCH** |
| Custom minute purchase | $0.33/min | Not in approved current bundle offer | **CONFLICTING ACTIVE CATALOG ITEM**; hide/retire after safe migration planning |
| Purchased-minute expiry | `expires_at` column exists; daily expiry cron exists; handoff documents 12-month expiry | Never expire | **BROKEN / POLICY MISMATCH** |

Production D1 read-only counts: 1 customer row, 0 customer memberships, 0 setup-payment rows, 0 PayPal webhook events, and 0 pending checkout intents. The active customer row is not proof of a paid/activated customer. No records were changed.

### Important historical documentation conflicts

The top of `project-context/PROJECT_HANDOFF.md` correctly documents the three plans and $69.69 setup fee, but later historical sections still describe:
- $0.33 custom-minute pricing and 100/$33, 300/$99, 600/$198 bundles;
- purchased batches expiring after 12 months;
- prior single-plan and prepaid billing models.

Those are historical records, not current approval. They must be clearly marked superseded or reconciled in a focused documentation update. Do not copy obsolete values into new code or customer-facing copy.

## 3. PayPal payment readiness

| Capability | Status | Evidence / acceptance gap |
|---|---|---|
| PayPal webhook route | **IMPLEMENTED + DEPLOYED** | PR #486 merged in main commit `5b5079467f845c9d44ae4613186df804b74eb52c`; Worker deployment `a3ef2935-42b5-4b75-93c5-885fddbe7688`. Route is `POST /api/paypal/webhook`. |
| Webhook signature verification | **IMPLEMENTED; LIVE DELIVERY NOT TESTED** | Receiver calls PayPal `verify-webhook-signature`, rejects non-success verification, and stores provider-scoped event IDs with duplicate protection. No PayPal events are present in production D1; webhook simulator/real notification delivery not verified. |
| Webhook entitlement reconciliation | **MISSING** | Current handler explicitly records verified events only; it does not mark setup paid, activate membership, renew, credit minutes, or process refunds/reversals. |
| PayPal monthly membership checkout | **MISSING** | Main still uses Stripe membership checkout. |
| PayPal vault-token approval and secure token storage | **MISSING / PARTIAL FOUNDATION** | PR #487 proposes encrypted token references and consent schema but is not merged or applied to production D1. Customer approval UI and required RDA/FraudNet/Magnes are not implemented. |
| PayPal recurring renewals/retries/dunning | **MISSING** | No implemented renewal scheduler and verified payment-attempt reconciliation for PayPal. |
| PayPal manual/automatic Minute Vault top-ups | **MISSING** | Existing active top-up catalog and auto-top-up schema are Stripe-bound; no PayPal capture-to-credit flow. |
| PayPal Live webhook ID | **CONFIGURATION EVIDENCE ONLY** | The webhook receiver requires `PAYPAL_WEBHOOK_ID`; no secret values were read. The existence of a binding does not prove successful provider delivery. |
| Stripe fallback | **LIVE-VERIFIED** | Existing Stripe membership checkout, subscriptions, webhook and billing records remain in production. Keep intact until PayPal passes all acceptance gates and founder approves cutover. |

PayPal-only cutover is **not approved by technical readiness**. Do not remove Stripe secrets, prices, products, webhooks, or code. No live PayPal charges or test orders were made.

## 4. Minute Vault and automatic top-up

- Production schema has Minute Vault purchase, balance, reservation, adjustment, and automatic-top-up tables.
- Auto-top-up settings include enabled/off state, customer-selected catalog key and threshold, monthly spend limit, fixed 10% bonus, consent version and consent timestamp. This is a useful implementation foundation.
- The active production catalog values are wrong for the latest founder-approved bundle prices.
- Purchase rows contain `expires_at`; daily Worker expiry cron is live. Existing source-of-truth notes describe a 12-month expiry. This conflicts with never-expiring purchased/bonus credits.
- Current production purchase and auto-top-up tables are Stripe-oriented (Stripe checkout, invoice, payment intent and subscription IDs). PayPal provider-neutral foundation is branch-only.
- No active customer memberships, no setup payments and no PayPal webhook events were found. No end-to-end paid top-up or automatic top-up test has been performed.

**Acceptance criteria:** align catalog and checkout amounts to $49/$129/$234; ensure 600+ bonus is 10% and only posted after confirmed successful payment; remove expiry behavior for purchased/bonus batches while preserving monthly included-minute expiry; ensure customer authorization, opt-out, spend cap, duplicate-event idempotency, failure handling, receipts and dashboard balances; verify in isolated tests before any production migration.

## 5. Retell cost controls

- PR #482 defines the correct policy: paid customer agent estimate strictly below $0.15/minute and public demo estimate strictly below $0.10/minute.
- PR #482 includes static policy tests and CI workflow. Its latest observed Retell cost validation and CodeQL checks passed.
- PR #482 remains draft, is not merged, and has no production deployment. The policy document itself says implementation is in review/not deployed.
- Planning arithmetic in the PR: paid base estimate $0.093/minute; demo estimate $0.0866/minute before add-ons. These are planning estimates, not measured provider invoices.
- PR notes account-wide concurrency, external SIP carrier costs and certain account-wide add-ons are not yet fully allocated. These remain disabled/within included limits pending account-wide reporting.
- No live Retell agent configuration inspection, paid-agent activation test, demo-call test, or invoice reconciliation was performed.

**Acceptance criteria:** rebase/reconcile PR #482 against current main; review model/voice/add-on rates against current Retell account pricing; prove LIVE activation fails closed for unknown/over-ceiling configs; prove each demo call re-fetches live configuration and fails closed; verify per-call cost telemetry and account-wide charges; run tests; merge/deploy only after explicit founder approval; then conduct non-billable/configuration review and controlled calls only with approval.

## 6. Launch journey and release gates

| Journey stage | Status | Required proof |
|---|---|---|
| Public pricing shows all three plans | **PARTIAL / SOURCE + D1 VERIFIED** | Confirm rendered public pages and every checkout amount against production catalog. |
| Customer registration / authentication | **NOT TESTED HERE** | Authenticated browser test and tenant isolation. |
| One-time setup fee checkout | **PARTIAL** | $69.69 release and schema verified; no paid transaction/webhook lifecycle test. |
| Monthly membership checkout | **LIVE STRIPE PATH; END-TO-END NOT TESTED** | Do not imply PayPal is available for memberships. |
| PayPal webhook | **DEPLOYED; PROVIDER DELIVERY NOT TESTED** | PayPal simulator/fixture verification and duplicate/retry reconciliation. |
| Membership activation / onboarding | **NOT TESTED** | Isolated flow test; verify payment before entitlement and admin LIVE requirements. |
| Minute Vault purchase / credit | **BROKEN AGAINST APPROVED PRICE + EXPIRY POLICY** | Correct pricing, non-expiry, bonus and payment reconciliation. |
| Auto top-up | **PARTIAL / STRIPE-BOUND FOUNDATION** | Consent, caps, failure, success-only bonus and exact-once credit tests. |
| Retell paid agent / public demo | **PARTIAL / BRANCH ONLY** | Merge/deploy guarded implementation after review; verify live configuration and costs. |
| Admin / customer dashboard billing view | **NOT TESTED HERE** | Authenticated mobile/desktop browser acceptance, accurate plan/balance/receipts. |
| Legal and pricing consistency | **PARTIAL** | Update terms/order copy for current non-expiring purchased credits and exact bundle prices; legal review for material terms. |

## 7. Prioritized next tasks (continue in order)

### P0 — Day 1: lock the commercial source of truth
1. Mark obsolete pricing/expiry sections in `project-context/PROJECT_HANDOFF.md` as superseded; add a single current billing baseline with $49/$129/$234 bundles and never-expiring purchased credits.
2. Search all public pages, dashboard copy, Worker catalog, migrations, tests and legal terms for $0.33/$33/$99/$198 top-up pricing and 12-month expiry; produce a file-by-file reconciliation list.
3. Confirm setup fee $69.69 and plan first-payment totals ($168.69 / $318.69 / $568.69) consistently.
4. Do not alter production D1 or payment provider settings during assessment.

### P1 — Day 2: PayPal completion plan
1. Review PR #487 migration and test results; determine whether provider-neutral records cover setup fee, initial membership, renewal, manual top-up, automatic top-up, refunds and disputes.
2. Implement customer-present PayPal Live approval flow with exact plan/fee disclosure, explicit recurring and top-up consent, and required risk-data collection.
3. Implement encrypted vault token persistence and server-side order/capture verification.
4. Extend signed webhook reconciliation to exact-once payment/entitlement processing, refunds and reversals.
5. Implement renewals, retry/dunning/cancellation and manual/automatic top-ups.
6. Do not run live charges; founder has directed Live credentials only and no live test transactions.

### P2 — Day 3: Minute Vault and Retell safeguards
1. Correct top-up catalog to 100/$49, 300/$129, 600/$234; apply 10% bonus to single purchases of 600+ only after success.
2. Remove expiry of purchased and bonus minutes; keep included monthly minutes expiring at renewal.
3. Validate automatic top-up consent, customer thresholds, spend caps, disable-on-failure and exact-once credit.
4. Rebase/review PR #482 and verify paid/demo cost gates plus account-wide cost exposure.

### P3 — Day 4: customer journey regression
1. Run isolated tests for registration, setup fee, each plan, payment confirmation, activation, phone number assignment, first call, minute consumption, top-up, auto top-up, cancellation, renewal and refunds.
2. Test webhook signature failures, duplicate/replayed events, delayed events, race conditions, retries and tenant isolation.
3. Verify responsive/authenticated dashboard and all displayed balances/prices.
4. No live charges or customer data mutation.

### P4 — Day 5: production release decision
1. Review approved PRs and CI/CodeQL; capture D1 time-travel bookmark before any approved migration.
2. Verify Pages/Worker deployments and production D1 read-back after separately approved release.
3. Verify PayPal webhook delivery with provider simulator before enabling Live event delivery; no test charge.
4. Confirm Retell ceilings and no unapproved add-ons.
5. Founder explicitly approves production migration/deployment and PayPal cutover. Keep Stripe rollback path until PayPal lifecycle is proven.
6. Launch only after every P0/P1 acceptance criterion is verified. If blocked, continue with the next unfinished task on subsequent daily runs.

## 8. Founder approval / external dependencies

- Approval is required before merging protected production changes, applying production D1 migrations, deploying release changes, changing PayPal/Stripe live settings, or cutting over customer billing.
- PayPal account capability/approval for vaulting and required RDA libraries must be confirmed without creating live charges.
- Retell price assumptions and enabled account-wide add-ons must be checked against the current account and provider invoices.
- Legal wording for non-expiring purchased minutes and new bundle prices should be reviewed before publication.
- No customer payment or provider simulator evidence was created during this assessment.

## Evidence references

- Main commit: https://github.com/hisjarman/star69ai/commit/5b5079467f845c9d44ae4613186df804b74eb52c
- PayPal webhook PR #486: https://github.com/hisjarman/star69ai/pull/486
- PayPal ledger PR #487: https://github.com/hisjarman/star69ai/pull/487
- PayPal architecture PR #481: https://github.com/hisjarman/star69ai/pull/481
- Retell cost guard PR #482: https://github.com/hisjarman/star69ai/pull/482
- Retell validation workflow: https://github.com/hisjarman/star69ai/actions/runs/47929526645
- Retell CodeQL: https://github.com/hisjarman/star69ai/actions/runs/47929526233
- Ledger validation workflow: https://github.com/hisjarman/star69ai/actions/runs/47964220411
- Ledger CodeQL: https://github.com/hisjarman/star69ai/actions/runs/47964220317
- Production Pages deployment: https://716c0ff7.star69ai-web.pages.dev
- Cloudflare Worker active deployment ID: `a3ef2935-42b5-4b75-93c5-885fddbe7688`
- Production D1 database: `avr-trust-lab` / `6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`

---
**Assessment status:** Day 1 audit completed. Launch remains blocked by P0 commercial-policy reconciliation, P1 PayPal lifecycle implementation, P2 Minute Vault price/expiry mismatch, and production verification of Retell cost controls.
