# Star69AI Independent Launch Verification — 2026-12-08

**Role:** Independent launch QA only  
**Repository:** `hisjarman/star69ai`  
**Base:** `main` at `200389fb903859a398e87d459a8d8f967bc92422`  
**Verification branch:** `automation/launch-verification-2026-12-08`  
**Scope:** Read-only source, Builder-diff, CI and documented deployment evidence review. No merge, deployment, production mutation, payment, number purchase, or customer-data change.

## Executive decision

**NOT LAUNCH READY.** The main branch still has material conflicts with the authoritative commercial requirements. In particular, the live source retains the older two-flag billing gate, the active Minute Vault implementation still contains $0.33/minute pricing and 12-month expiry language, and PayPal is not a complete membership or vault processor. The newest membership-only gate implementation is PR #493, but it is open and not merged. Its CI is green; this does not make its behavior live.

No new launch-verification report was found from the prior run. The prior commerce verification report was available on its dedicated branch and was reviewed as supporting context. No assessment file exists on main; the latest launch assessment is on `automation/launch-assessment-2026-12-08`.

## Source and Builder review

### Current main

- Main ref observed: `200389fb903859a398e87d459a8d8f967bc92422`.
- Main's latest commit changes only `project-context/PROJECT_HANDOFF.md`; no application-code change was introduced by that commit.
- Required project handoff and `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md` were read.
- Latest assessment reviewed: [LAUNCH-READINESS-2026-12-08.md](https://github.com/hisjarman/star69ai/blob/automation/launch-assessment-2026-12-08/docs/launch/LAUNCH-READINESS-2026-12-08.md).
- Previous launch verification `docs/launch/VERIFICATION-2026-12-07.md` was not found on the inspected branch/ref. The prior commerce report `docs/commerce/VERIFICATION-2026-12-07.md` was read from `automation/commerce-verification-2026-12-07`.

### Latest relevant Builder changes

**PR #493 — Membership-only billing launch gate**
- Branch: `fix/membership-only-checkout-launch-2026-12-08`
- Head: `5eb93bce8de34c65f15d968f8d1a067989312cd1`
- State at verification: OPEN, NOT MERGED.
- Actual changed files: workflow, `client/client.js`, `cloudflare/platform-worker.js`, combined Stripe setup test, new membership launch test, Retell phone-order test, setup-fee test.
- Actual diff introduces a separate membership gate and optional-extras gate; hides automatic top-up and add-on UI while extras are disabled; blocks bundle checkout when extras gate is closed; adds a shared paid-setup-fee check; and adds Node source-contract tests.
- The diff still uses Stripe for membership checkout. It does not complete PayPal migration, reconcile catalog prices, remove purchased-minute expiry, or verify provider settlement.
- This is a meaningful fail-closed improvement, but it is branch evidence only.

**PR #497 — Live AI assistant acceptance audit**
- Merged as `25162b30cf6e479acfd277eabfcb2e372d9f2685`.
- The actual diff adds admin-only Workers AI inference checks and read-only Retell agent configuration checks, a fallback model, and a Dental demo retirement migration. It does not implement commerce or unblock billing.
- The handoff records production Worker/Pages deployment for this commit. The handoff also states the authenticated admin audit and browser/microphone demo test remain outstanding.

## Acceptance matrix

| Criterion | Result | Evidence / limitation |
|---|---|---|
| Starter $99/month / 400 minutes | **PASS — source/documented** | Three-plan catalog and pricing source contain Starter. No customer checkout or renewal was exercised. |
| Growth $249/month / 1,000 minutes | **PASS — source/documented** | Three-plan catalog and pricing source contain Growth. No live fulfillment tested. |
| Scale $499/month / 2,000 minutes | **PASS — source/documented** | Three-plan catalog and pricing source contain Scale. No live fulfillment tested. |
| $69.69 one-time setup | **PASS — source contract; E2E NOT TESTED** | PR #493 adds a shared historical paid-setup lookup before adding setup fee. Branch-only. Current main has older logic. |
| Included minutes expire at paid cycle end / no rollover | **PARTIAL** | Main has included-period expiry/reset functions and public copy; full renewal/period boundary behavior not exercised end-to-end. |
| Minute Vault 100/$49, 300/$129, 600/$234 | **FAIL** | Latest assessment and handoff read-back report active production catalog at $33/$99/$198 plus custom $0.33/minute. Current main source/tests still encode $0.33/minute. |
| 10% bonus for single 600+ purchase | **PARTIAL** | Source contract encodes 10% at 600+; no settled payment/webhook test independently proved one-time credit or replay safety. |
| Purchased/bonus minutes never expire | **FAIL** | Main worker and public pricing contain “12 months after purchase”; test `three-tier-managed-billing-contract.test.py` explicitly expects 12-month expiry. Conflicts with approved requirement. |
| No overage | **PARTIAL** | Pricing copy says no overage; legacy Flex rate constant and legacy usage paths remain in Worker. Need prove those paths cannot bill a customer under the current product. |
| Automatic top-up off by default | **PARTIAL** | Source contract checks settings and explicit consent. No isolated end-to-end payment simulation was executed in this run. |
| Explicit consent / selected package and threshold | **PARTIAL** | Static test checks consent controls, allowed packages and thresholds; no browser/session acceptance or immutable consent replay test. |
| Monthly spend cap and failure protection | **PARTIAL** | Static assertions for cap, saved default card, ambiguous payment reservation and disabling on failure. No concurrent payment/retry simulation. |
| Bonus only after successful payment | **PARTIAL** | Static source checks payment-intent success handling; no provider-signed event fixture replayed against a D1 test DB in this run. |
| PayPal sole customer-facing processor after full verification | **FAIL / NOT IMPLEMENTED** | Main retains Stripe checkout/webhook and membership flow. PayPal webhook receiver verifies and records events only; no entitlement reconciliation, recurring agreement, vault, renewal, refund or reversal lifecycle. |
| Stripe private rollback only after founder-approved PayPal cutover | **FAIL against target state** | Stripe remains the current implemented membership processor, not merely an unused private rollback. Do not remove Stripe while PayPal is incomplete. |
| Recurring add-ons itemized on existing subscription | **NOT TESTED / GATED** | PR #493 keeps add-ons hidden behind extras gate; no itemization/update/proration lifecycle evidence. |
| Retell-only number ordering/provisioning | **PARTIAL** | Retell number-order validation workflow exists; no isolated purchase/provision/assignment/release test was run. No number was purchased. |
| Retell paid calls below $0.15/minute | **PARTIAL** | Prior commerce verification inspected static cost-control PR #482; estimates do not equal provider invoices and exclude some account-level costs. No fresh cost telemetry/invoice reconciliation. |
| Retell public demos below $0.10/minute | **PARTIAL** | Static allowlist/rate assumptions only; no fresh per-demo usage-cost reconciliation. |
| Migrations / SQL safety | **PARTIAL** | The 5,000-minute cap migration has a SQLite test; provider-neutral PayPal ledger migration remains branch-only per assessment. No full migration sequence was run against a historical fixture set in this run. |
| Webhook signature, idempotency and retries | **PARTIAL** | PayPal receiver signature verification and duplicate-event guard have static test; handler explicitly returns `processed:false`. No actual PayPal Sandbox webhook retry/replay lifecycle. Stripe end-to-end webhook replay not exercised. |
| Race conditions / ledger invariants | **NOT TESTED** | No concurrent D1 or SQLite race harness run in this verification. |
| Tenant authorization / isolation | **PARTIAL** | Existing customer-scoped APIs and staging isolation workflow exist; no authenticated multi-tenant adversarial test performed. |
| Cancellation / release / customer-admin visibility | **PARTIAL** | Source contracts and dashboard paths exist; no complete cancellation, entitlement freeze, Retell release, and dual-view acceptance scenario run. |
| Dashboard accessibility / mobile / error states | **NOT TESTED** | No authenticated browser/device visual session performed. |
| Production HTTP checkout / fulfillment | **NOT TESTED** | No read-only live HTTP checks were performed in this run; no live checkout or payment attempted. |

## CI evidence and exact commands

### PR #493 branch CI

GitHub Actions returned **11 completed runs, all conclusion `success`**, for head `5eb93bce8de34c65f15d968f8d1a067989312cd1`. Relevant workflow names included Membership-only billing launch gate, Unified membership billing validation, Cloudflare Pages static-site validation, Admin console validation, Retell phone-order workflow validation, Minute Vault and Call Shield validation, Staging isolation checks, and CodeQL Security Analysis.

- Workflow command: `node --test tests/customer-controlled-membership-launch.test.mjs`
- Observed result: workflow run `Membership-only billing launch gate`, run #4, completed with `success`.
- CodeQL: run #1098, completed with `success`.
- The GitHub workflow result confirms the command job succeeded; raw test stdout was not retrieved in this run, so no individual TAP assertion count is claimed.
- These are PR-branch checks, not main or production evidence.

### Existing main regression tests inspected (not executed in this environment)

Commands available for a reproducible local run from repository root:

```bash
python tests/customer-auto-topup-contract.test.py
python tests/customer-minute-balance-cap.test.py
python tests/three-tier-managed-billing-contract.test.py
python tests/paypal-webhook-verification.test.py
node --test tests/customer-controlled-membership-launch.test.mjs
```

**Execution status:** NOT RUN here. The GitHub connector provided source files and CI metadata, not a checked-out repository/runtime in which to execute these commands. Do not treat the commands above as passed.

## Reproducible defects / severity

### P0 — Minute Vault price mismatch
- **Evidence:** Current main Worker/catalog code and tests retain `baseMinutes*33`; latest assessment reports active production prices $33/$99/$198 and custom $0.33/minute.
- **Expected:** 100/$49, 300/$129, 600/$234; no custom per-minute offer.
- **Impact:** Customers can be offered/charged amounts that conflict with approved pricing.
- **Reproduction:** Read current main `cloudflare/platform-worker.js`, `pricing.html`, and `tests/three-tier-managed-billing-contract.test.py`; inspect catalog via read-only admin/DB evidence in the latest assessment.
- **Required fix:** Forward-only catalog + provider-price mapping migration and server-side checkout validation. Do not edit only browser copy.

### P0 — Purchased-credit expiry conflict
- **Evidence:** Main Worker text and pricing copy say purchased/bonus credits expire 12 months after purchase; test explicitly asserts that behavior.
- **Expected:** Purchased and bonus minutes never expire.
- **Impact:** Incorrect credit forfeiture and customer-facing policy conflict.
- **Required fix:** Migrate all expiry/consumption/refund/cancellation paths so only included monthly minutes expire at the paid cycle end; preserve purchased/bonus balances and historical audit records.

### P0 — PayPal recurring and vault fulfillment incomplete
- **Evidence:** PayPal webhook receiver records verified events with `processed:false`; provider-neutral ledger PR #487 is source-only and explicitly excludes customer approval, token vaulting, renewals, top-ups, and full Sandbox lifecycle.
- **Impact:** PayPal cannot yet fulfill the promised membership/vault lifecycle.
- **Required fix:** Customer-present approval + risk-data capture, encrypted vault token, immutable consent, signed event reconciliation, recurring agreement/renewal/retry/cancel, Minute Vault capture/credit/refund/reversal and Sandbox lifecycle.

### P1 — Membership-only gate improvement not in main
- **Evidence:** PR #493 head is green but OPEN. Main still contains the older single `customerControlledBillingEnabled` requiring both existing flags; PR #493 adds independent membership/extras gates.
- **Impact:** The safe staged membership-only activation design is not deployed.
- **Required fix:** Review actual diff and preserve closed extras gate until catalog/ledger acceptance is complete. This QA report does not merge or deploy it.

### P1 — Retell cost is estimate, not reconciled unit economics
- **Evidence:** Prior cost-ceiling review shows estimates and incomplete allocation for concurrency, knowledge-base, telephony and other account-level charges.
- **Impact:** Per-minute target compliance and margin are not proven.
- **Required fix:** Reconcile provider invoices and call-level usage, allocate fixed and variable costs, and demonstrate the thresholds using real read-only cost data.

## Deployment evidence

- Handoff reports Cloudflare Pages production deployment for PR #497 commit `25162b30cf6e479acfd277eabfcb2e372d9f2685`, deployment `21d12231-a1a7-464b-8427-184a0ad70cc2`.
- Handoff reports Worker deployment `ba5a3cd9-1dfe-4287-9428-4cc7d9c16da1`, version `d2973fcf-d579-41a0-baa2-869125c5e4d4`, 100% traffic.
- Those are repository handoff records; this run did not independently query Cloudflare or the live domains.
- PR #493 is not merged and has no production deployment evidence.
- Live HTTP evidence: **NOT CHECKED**.

## Next priorities for the next Assessment run

1. Reconcile and migrate active Minute Vault prices and Stripe Price IDs to $49/$129/$234; retire the $0.33 custom offer from new customer checkout.
2. Remove 12-month expiry from all purchased/bonus minute batches and expiry jobs; keep paid-cycle expiry for included minutes only.
3. Complete PayPal Sandbox membership, setup capture, token vault, renewals, Minute Vault, top-up, refunds, reversals and signed webhook reconciliation before any PayPal cutover.
4. Keep Stripe intact as rollback; do not claim PayPal sole-processor readiness.
5. Verify PR #493's membership gate with an isolated staging/mocked test, then require separate extras approval. No production gate opening based on CI alone.
6. Execute migration fixture tests, webhook retry/idempotency tests, concurrency tests, tenant-isolation tests, cancellation/release tests, and authenticated customer/admin browser checks.
7. Reconcile Retell call-level and account-level costs against provider billing before claiming the per-minute thresholds.

## Safety declaration

No charges, checkout sessions, refunds, phone-number purchases, production D1 writes, customer-record changes, provider-setting changes, secret reads, merges, or deployments were performed. No Builder code was modified.
