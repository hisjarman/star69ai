# Star69AI Independent Commerce Verification — 2026-12-07

**Role:** Independent QA only  
**Repository:** `hisjarman/star69ai`  
**Base:** `main` (latest main commit observed during this run: `76bec69afdb8b37a9362e6ce7e0f8bcbd368917e`)  
**Verification branch:** `automation/commerce-verification-2026-12-07`  
**Scope:** Read-only commerce/fulfillment review. No merge, deployment, provider mutation, payment, phone-number purchase, or customer-data mutation performed.

## Executive result

**NOT LAUNCH-READY / NOT END-TO-END VERIFIED.**

A substantial set of source-contract and CI checks passes on the newest relevant Builder implementation PR, #482, but those checks are predominantly static assertions. They do not demonstrate provider-side payment settlement, webhook authenticity/replay under real retries, concurrent ledger safety, tenant isolation under authenticated requests, or a completed customer fulfillment journey.

The newest commerce implementation change identified is PR [#482 — Retell cost ceiling](https://github.com/hisjarman/star69ai/pull/482), branch `billing/retell-cost-ceiling-2026-12-07`, head `408a2b740e0f2370fbc286086da1f65605fc4847`. Its diff adds Retell cost estimation/activation controls and a dedicated static test/workflow; it does not implement the PayPal membership migration. PR [#481 — PayPal-only billing migration design](https://github.com/hisjarman/star69ai/pull/481) is architecture/documentation only, not a PayPal implementation. PR #482 has 9 successful workflow runs, including CodeQL, but it remains open and is not in main. The current Builder automation is paused; no new PayPal implementation commit was found.

No prior dated `docs/commerce/VERIFICATION-YYYY-MM-DD.md` was found on main or in the inspected verification branch search. The latest assessment is available on branch `automation/commerce-assessment-2026-12-07`, file `docs/commerce/ASSESSMENT-2026-12-07.md`; it is not present on main.

## Governing documents and baseline reconciliation

Read:
- `project-context/PROJECT_HANDOFF.md` on main.
- `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md` on main.
- `docs/STAR69AI_BRAND_LANGUAGE_GUIDE.md` on main.

The current handoff explicitly supersedes several values in the original QA prompt. For this verification, the current dated handoff and merged implementation are treated as the repository's current intended state; differences from the older baseline are recorded below rather than silently treated as defects.

| Commercial item | Current repository/handoff state | QA result |
|---|---|---|
| Starter membership | $99/month, 400 included minutes; included allowance expires at paid-period end | **PASS — source/CI contract only; live customer fulfillment not tested** |
| Additional plans | Growth $249/month / 1,000 minutes; Scale $499/month / 2,000 minutes | **PASS — current handoff and merged pricing release; no real checkout** |
| Purchased Minute Vault | Current handoff describes $0.33 per base minute; 600+ single purchase gets 10% bonus; purchased/bonus batches expire after 12 months | **PASS for current documented implementation; differs from older never-expire $49/$129/$234 requirement** |
| Original bundle baseline | 100/$49, 300/$129, 600/$234 and never expire | **SUPERSEDED / CONFLICT** — not the current documented production offer. The older migration `20261206_minute_bundle_prices_auto_topup.sql` sets those amounts but leaves rows draft/non-public and clears provider IDs; later handoff/release records describe $0.33/minute and 12-month expiry. |
| Overage | Customer-controlled subscription overage is disabled; legacy Flex-specific rate constant remains in Worker | **PARTIAL / NEEDS PRODUCT CLARITY** — no automatic overage should be advertised; the legacy Flex path needs explicit lifecycle and sales-surface isolation. |
| Automatic top-up | Off by default; explicit consent, selected package/threshold, saved payment method, 10% bonus on qualifying successful purchase, monthly cap, failure handling and dashboard controls are represented in current implementation/contract tests | **PARTIAL — static contracts pass; actual off-session payment, provider webhook and concurrency behavior not independently exercised** |
| Setup fee | Current handoff says $69.69 for new customers, not $69 | **PASS against latest handoff; CONFLICT with older $69 QA baseline** |
| Membership processor | Stripe remains current working membership processor and rollback path; PayPal-only monthly billing is design-only and not deployed | **FAIL against PayPal-only target; current Stripe implementation is documented and in use** |
| PayPal | PayPal setup/prepaid/wallet-related code exists; PayPal Live vault/RDA/webhook/recurring membership path is not implemented end-to-end | **PARTIAL / NOT READY for PayPal-only** |
| Recurring add-ons | Catalog supports recurring add-on concepts; no integrated itemization/update/proration/rollback evidence obtained in this run | **NOT TESTED / PARTIAL** |
| Phone numbers | Retell is the intended sole number provider; source and contract test exist | **PASS for static contract only; actual order/provision/assignment/release not tested** |

## Builder change review — actual diff, not narrative

### PR #482 — Retell cost ceiling

Changed files in the inspected patch:
- `.github/workflows/retell-cost-control-validation.yml`
- `cloudflare/platform-worker.js`
- `docs/RETELL_COST_CONTROL_POLICY.md`
- `project-context/PROJECT_HANDOFF.md`
- `tests/retell-cost-ceiling.test.py`

Actual code changes include:
- Defines per-minute cost assumptions and a strict paid-agent ceiling of less than $0.15/minute and public-demo ceiling of less than $0.10/minute.
- Adds model/tier, voice-provider and add-on allowlists; unknown rates and non-standard tiers fail closed.
- Uses GPT-5 mini standard for new paid onboarding and GPT-5 nano standard for public demos.
- Checks the current Retell agent/LLM configuration before admin LIVE activation.
- Stores a cost estimate on synced agent data and attaches an estimated cost to call-ended metadata.
- Adds a static source-contract test and dedicated workflow.

**QA finding:** the cost calculation is a planning estimate, not a provider invoice or fully reconciled unit-cost ledger. The handoff itself says fixed monthly extra concurrency/knowledge-base charges, event-based outbound/SMS/Branded Caller ID costs, and external SIP carrier charges are not fully allocated. The code's cost policy includes a $0.015 telephony allowance even for browser demo calls, conservatively, but actual provider invoice treatment remains unverified. Do not interpret this check as proof of gross margin or full cost ceiling compliance for every account-level expense.

PR #482 is not merged. No change from this PR is assumed to be live in main or production.

### PR #481 — PayPal-only billing migration design

Actual diff is documentation-only:
- Adds `docs/PAYPAL_ONLY_BILLING_MIGRATION.md`.
- Adds a handoff entry describing PayPal Orders v2 + vault tokens, D1-led renewal scheduling, signed webhooks, RDA/FraudNet/Magnes requirements, retry/idempotency, and cutover gates.

It does not add PayPal recurring membership code, token storage, webhook handlers, renewal scheduler, payment-attempt ledger, or customer dashboard controls. It explicitly says not deployed. **Do not mark PayPal-only membership implemented.**

## CI evidence and exact commands / outputs

PR #482 head: `408a2b740e0f2370fbc286086da1f65605fc4847`.

GitHub Actions runs associated with that PR head: 9 completed, all with conclusion `success`. Relevant retrieved job log evidence:

1. **Retell cost ceiling validation**
   - Command: `node --input-type=module --check < cloudflare/platform-worker.js`
   - Result: step completed successfully.
   - Command: `python tests/retell-cost-ceiling.test.py`
   - Output: `PASS: Retell defaults, pricing arithmetic, fail-closed model/tier checks, LIVE gate ordering and per-call cost telemetry.`
   - [Workflow run](https://github.com/hisjarman/star69ai/actions/runs/47929526645)

2. **Unified membership billing validation**
   - Commands shown in workflow steps include JavaScript syntax checks, additive migration/draft catalog validation, three-tier checkout/onboarding alignment, combined Stripe setup checkout validation, privacy validation and automatic top-up contract validation.
   - Retrieved output includes:
     - `PASS failed payments disable auto top-up`
     - `PASS payment success credits through the Minute Vault ledger`
     - `PASS payment failure and authentication events are handled`
     - `PASS auto top-up checks after settled call usage`
     - `PASS customer can disable auto top-up`
     - `PASS dashboard has customer authorization controls`
     - `PASS dashboard loads and saves customer settings`
     - `PASS settings table is represented in schema`
     - `PASS attempt ledger is represented in migration`
     - `PASS consent audit ledger is represented in migration`
     - `PASS consent audit is append-only`
     - `PASS exact authorization is retained`
     - `PASS flat bundle rate and live Stripe prices are migrated`
     - `PASS 600-minute bundle grants the 10 percent bonus`
     - `PASS all 23 automatic top-up contract checks`
   - [Workflow run](https://github.com/hisjarman/star69ai/actions/runs/47929526386)

3. **Minute Vault and Call Shield validation**
   - Command: `python tests/combined-stripe-setup-checkout.test.py`
   - Output: `PASS: one Stripe Checkout collects the $69 setup fee and first recurring plan invoice; LIVE starts the next renewal clock.`
   - Note: this is the PR test's historical $69 assertion; current main handoff/release has since changed new setup fee to $69.69. The later setup-fee release has its own migration and CI, but no integrated real checkout was run here.
   - [Workflow run](https://github.com/hisjarman/star69ai/actions/runs/47929526420)

4. **Staging isolation checks**
   - Command: `node scripts/build-staging-site.mjs`
   - Output: `Isolated staging site built; production endpoints, keys, CNAME and sitemap checks passed.`
   - Staging configuration assertions checked the dedicated D1 database ID, `PAYPAL_MODE = "sandbox"`, launch approval false, and absence of provider secret names from staging config.
   - [Workflow run](https://github.com/hisjarman/star69ai/actions/runs/47929526619)

5. **Retell phone-order workflow validation**
   - Command: `python tests/retell-phone-number-orders.test.py`
   - Output: `PASS: phone order schema, request constraints, worker safety guards, and bounded Retell demo inbound allowlist.`
   - [Workflow run](https://github.com/hisjarman/star69ai/actions/runs/47929526317)

6. **Admin console validation**, **Call data privacy validation**, **Flex prepaid pricing validation**, and **CodeQL Security Analysis** also completed successfully. Their job-level conclusion was `success`; this is static/CI evidence, not a substitute for authenticated integration testing.

Warnings observed in job logs: Node `punycode` deprecation and GitHub Actions warning that some actions still target Node.js 20 while runners are forcing Node.js 24. These are maintenance warnings, not reported job failures.

## Requirement-by-requirement QA matrix

| Criterion | Result | Evidence / reason |
|---|---|---|
| Migration order and SQL correctness | **PARTIAL** | Main contains additive migrations for 400-minute expiry, minute-bundle-only billing, courtesy reserve and bundle/auto-top-up schema. PR #482's CI validates additive migration/catalog contracts, but no disposable D1 database was provisioned by this QA run and no ordered migration replay/rollback was executed here. |
| Migration idempotency / rerun safety | **NOT TESTED** | No database replay run. `CREATE TABLE IF NOT EXISTS` exists in the auto-top-up migration; this alone does not establish full migration rerun safety, particularly `ALTER TABLE ADD COLUMN` operations. |
| Webhook signature verification | **NOT TESTED** | Source includes Stripe/PayPal/Retell webhook routes, but no signed provider fixture suite or provider-side signature verification request was executed in this run. |
| Webhook idempotency / duplicate delivery / retries | **PARTIAL** | Static contract tests assert wallet success/failure behavior and idempotency-related schema. No replayed real or mocked webhook sequence was run by QA; out-of-order and duplicate delivery remain unproven. |
| Concurrent top-up triggers / monthly-cap races | **NOT TESTED** | Static checks do not prove atomic reservation under concurrent D1 requests or exactly one in-flight attempt per customer. |
| Tenant authorization / cross-tenant isolation | **NOT TESTED** | No authenticated two-tenant API test or browser session was executed. Staging workflow confirms configuration isolation only, not tenant-level authorization. |
| Ledger invariants / double credit / reversal | **PARTIAL** | Attempt and consent ledger schema and static contract assertions pass. No transactional D1 replay covering success, refund, dispute, reversal and duplicate event sequences was executed. |
| Included-first consumption | **PARTIAL** | Main/PR history describes included allowance consumed before purchased batches; CI checks allowance and Minute Vault contract. Concurrent call reservations and settlement edge cases were not exercised. |
| Included balance expiry at paid-period boundary | **PARTIAL** | Expiry contract and scheduled Worker handler are present in handoff/source history; no controlled clock test around exact renewal boundary or production Cron readback was executed by this QA run. |
| Purchased-balance expiry | **PASS for current 12-month policy in source/CI; CONFLICT with old never-expire baseline** | PR #471 and PR #482 validate 12-month expiry. The current handoff explicitly supersedes never-expire purchased credits. |
| Top-up success credits exactly once | **PARTIAL** | CI says successful payment credits through Minute Vault and 23 contract checks pass. No webhook replay or D1 before/after evidence collected. |
| Top-up failure / requires-action / authentication | **PARTIAL** | Static tests assert failure disables auto top-up and authentication events are handled. Actual off-session PaymentIntent lifecycle was not executed. |
| 10% bonus only after successful payment | **PARTIAL** | Static test asserts 600-minute bundle bonus and payment success ledger path. No independent provider event lifecycle or rounding boundary test executed. |
| Customer-selected package / threshold / monthly cap | **PARTIAL** | Settings schema and dashboard contract assertions exist. No real authenticated settings round-trip or simultaneous cap-boundary test. |
| Saved-card authorization and revocation | **PARTIAL** | Consent version, timestamp, append-only audit, and explicit authorization assertions exist. No provider-side saved payment method test or revocation/off-session denial test. |
| Receipts / notifications | **NOT TESTED** | No test email or provider receipt was triggered; no delivery logs inspected. |
| Dashboard enable/disable controls | **PARTIAL** | CI asserts customer authorization controls and settings load/save. Visual keyboard/mobile/error-state inspection and authenticated browser testing not performed. |
| Stripe subscription itemization / no duplicate subscriptions | **PARTIAL** | Combined first-payment CI confirms a single subscription Checkout with one-time setup line item. No Stripe test-mode customer/session/subscription was created; add-on itemization, upgrades/downgrades, proration and duplicate checkout races remain untested. |
| PayPal one-time setup behavior | **PARTIAL / NOT LIVE VERIFIED** | PayPal code and migration design exist; current production handoff says PayPal-only membership is not implemented. No PayPal Live API read-only verification or order/capture test was performed. No live test charge was made. |
| PayPal membership recurring renewal | **FAIL / MISSING** | PR #481 is design-only. Handoff explicitly states monthly membership checkout and recurring renewal still rely on Stripe. |
| Retell-only phone-number ordering | **PARTIAL** | Static phone-order schema/request/guard test passes. No Retell Live inventory request, number purchase, assignment, cancellation or release was performed. |
| Retell agent lifecycle / cost gate | **PARTIAL** | PR #482 adds cost gate and CI passes. PR remains unmerged; no live Retell configuration was read and no real agent was activated or changed. |
| Cancellation / release / preserved balances | **NOT TESTED** | Handoff documents cancellation protection, but no isolated customer state transition was run to confirm call disablement, number release, subscription cancellation and purchased-balance retention. |
| Admin/customer visibility and accessibility | **PARTIAL** | Admin API/UI static contracts pass. No authenticated screen reader/keyboard/contrast or 360/768/1280px viewport inspection performed in this run. |
| Error states and retry safety | **PARTIAL** | Contract checks include failed and authentication-required top-up cases. No live or isolated fault-injection test for provider timeout, delayed webhook, rate limit, stale attempt or partial database failure. |
| Production deployment and real customer journey | **NOT TESTED / NO READINESS CLAIM** | This QA run did not access production D1, create a test checkout, inspect provider configuration, or perform authenticated production HTTP requests. No customer charge or data mutation was attempted. |

## Reproducible defects / risk findings

### P0 — PayPal-only membership is not implemented
**Severity:** Critical for any launch promise that PayPal is the sole payment processor.  
**Evidence:** Main handoff explicitly says the Worker still uses Stripe monthly membership checkout and that PayPal vault/RDA/webhook/renewal is unfinished. PR #481 adds architecture only.  
**Reproduction:** Inspect main `cloudflare/platform-worker.js` for Stripe subscription checkout and the handoff section dated 2026-12-07 describing PayPal-only migration. Inspect PR #481 diff: documentation file and handoff only; no billing Worker implementation.  
**Impact:** Do not represent monthly memberships, saved-token renewals, or auto-top-ups as PayPal-only or fully migrated.

### P1 — Current commercial catalog differs from original requested QA baseline
**Severity:** High if old pricing/expiry promise remains in any customer agreement or public copy.  
**Evidence:** Current handoff/release records show Starter/Growth/Scale, $69.69 setup, $0.33/base-minute purchased credits, 10% bonus for 600+ single purchase and 12-month purchased-batch expiry. The earlier $49/$129/$234 migration sets those rows draft and clears Stripe price IDs; it is not evidence that those old values are the current public catalog.  
**Impact:** All public terms, D1 catalog, Stripe Price IDs and dashboard purchase labels must be reconciled to one signed-off baseline before further sale. Keep historical entitlements intact.

### P1 — Auto-top-up is supported by static contracts, not proven end-to-end
**Severity:** High for any decision to enable it for customers.  
**Evidence:** 23 static contract checks pass, including failure disablement, success credit path, consent audit, customer controls and bonus assertions. No actual off-session payment, verified webhook replay, concurrent trigger or monthly cap race test was run.  
**Impact:** Keep customer-controlled billing launch gate off until an isolated integration test demonstrates exactly-once payment and credit, including requires-action, failure, retry, duplicate and concurrent cases.

### P1 — Retell cost ceiling is incomplete for account-wide costs
**Severity:** High for margin protection; not a reason to claim the new guard is ineffective, but it is not a full-cost guarantee.  
**Evidence:** PR #482 policy/handoff explicitly excludes full allocation of extra concurrency, extra knowledge bases, outbound/SMS/Branded Caller ID and external SIP carrier costs.  
**Impact:** Maintain these features within included allowances or disabled; add account-level cost telemetry/reconciliation before exceeding allowances.

### P2 — Legacy Flex rate path requires clear retirement or isolation
**Severity:** Medium.  
**Evidence:** Main Worker begins with `FLEX_RATE_CENTS_PER_MINUTE=49` and has a `reserveFlexCall` path for `isFlexCustomer`. The approved current membership flow is minute-bundle based and has no overage.  
**Impact:** Confirm no current customer can enter the Flex route accidentally, and that no UI or public contract describes this as per-minute overage. Preserve any historical Flex accounts without exposing the retired flow to new sales.

### P2 — Assessment and verification record continuity is incomplete
**Severity:** Medium (auditability).  
**Evidence:** Latest assessment exists on its automation branch, but no previous dated verification report was found in main or the searched verification branches.  
**Impact:** Keep this report as the first verified record in the dated sequence; ensure the next Assessment run consumes this report from the branch or after an authorized integration process.

## Live HTTP evidence

Read-only GET attempts:
- `https://star69ai.com/pricing.html` — inaccessible from the available web fetch environment (internal fetch error).
- `https://star69ai.com/client/` — inaccessible from the available web fetch environment (internal fetch error).
- `https://star69ai.com/api/health` — inaccessible from the available web fetch environment (internal fetch error).

These are tool-access failures, not proof the site is down. No production HTTP response, status code, body, or cache header was obtained. No production API mutation was attempted.

## Next recommended priorities for the next Assessment run

1. Make PayPal membership migration a real implementation plan with acceptance gates for Orders v2, vault token consent/storage, RDA, webhook signature verification, idempotent captures, D1 renewal scheduler, failure/dunning and receipts. Keep Stripe intact until the PayPal path passes and founder authorizes cutover.
2. Establish one authoritative commercial baseline and reconcile the public site, terms, D1 catalog, Stripe objects, dashboard and handoff. Specifically resolve $69.69 vs $69, three-tier membership vs single membership, $0.33/minute vs fixed bundles, and 12-month expiry vs never-expire language.
3. Run isolated D1 migration replay and transactional tests for minute reservations, included-first consumption, paid-period expiry, purchased batch expiry, cancellation preservation and concurrent calls.
4. Run mocked/test-mode top-up lifecycle tests with provider event signatures, duplicate/out-of-order webhook replay, requires-action, payment failure, refund/reversal, cap-boundary races, monthly reset and one-credit-only invariants. Keep launch gate off until complete.
5. Verify tenant isolation with two isolated test tenants across customer billing, usage, top-up settings, phone-number order, call history and admin actions.
6. Add integration coverage for Stripe existing-subscription add-on itemization and no duplicate subscriptions; preserve customer-visible invoice clarity and safe proration.
7. Extend Retell cost accounting to fixed account-level and event-based costs before enabling paid add-ons or premium capacity outside included allowances.
8. Confirm legacy Flex route is inaccessible to new memberships and does not surface as overage; define a safe historical-customer retirement/migration policy.
9. After code-level gates pass, perform only approved read-only production configuration checks and a controlled first-customer journey. Do not create test charges or mutate production data.

## Scope and safety statement

This report is the only file created/updated by this verification run. No application code, billing configuration, customer record, balance, payment provider object, phone number, Worker, D1 production database, DNS, or deployment was changed. No PR was created and no merge/deploy was performed.

**Verification conclusion:** CI evidence is encouraging for static contract consistency, but live payment fulfillment, PayPal-only membership, concurrent ledger integrity, tenant isolation, and complete Retell cost allocation remain unverified or incomplete. Do not claim commerce launch readiness.
