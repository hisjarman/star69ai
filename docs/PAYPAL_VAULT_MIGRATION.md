# PayPal vault migration — implementation sequence

**Status:** Phase 1 schema foundation; source-only and not production-applied.

The merged Worker already exposes `POST /api/paypal/webhook`, verifies PayPal transmission headers and the complete event through PayPal's signature-verification API, and records verified event IDs idempotently. It does not yet reconcile entitlements or activate billing.

## Existing Codex foundation
- PR #486 merged signed PayPal webhook verification into the current platform Worker.
- PR #487 contains the additive provider-neutral billing ledger, consent evidence, vaulted payment-method references, recurring agreements, payment attempts, migration contract test and this migration guide. This completion branch carries those artifacts forward onto current `main` rather than merging its stale branch history.

## Required implementation phases
1. Customer-present PayPal approval for the exact plan, setup fee and recurring terms; record immutable consent and PayPal vault token securely.
2. Encrypt vault tokens at rest with a Worker secret-managed key; retain keyed fingerprints only for deduplication. Never store PAN/CVV.
3. Reconcile signed webhooks against server-side PayPal order/capture/subscription state before membership activation or minute credit.
4. Implement recurring renewals, retries, dunning, cancellation and reversal/refund handling with idempotency.
5. Route manual minute top-ups through PayPal; automatic top-ups remain off until vault permission and explicit customer consent are verified.
6. Validate complete lifecycle and operational recovery before enabling production checkout.

No production D1 migration, live transaction, charge, refund, subscription or token operation is performed by this source-only foundation.

## 2026-12-09 continuation — public checkout remains fail-closed

- The public onboarding resume handler no longer invokes the legacy Stripe Checkout session path. If setup or membership payment is still outstanding, it returns `paypal_onboarding_checkout_not_ready`; it does not create a Stripe session or mark the onboarding paid.
- Existing authenticated customer-controlled checkout and add-on entry points retain their explicit `rejectNewStripeBilling()` guard. The underlying Stripe webhook and historical identifiers are retained for reconciliation of legacy records only.
- The PayPal webhook still performs signature verification and event de-duplication only. It does **not** activate memberships or grant minutes. This is intentional until amount/customer/intent reconciliation, renewal handling, refunds/reversals and minute-cap enforcement are implemented and tested.
- PayPal setup-order helper code exists, but the full customer-facing setup + membership flow is not yet wired end-to-end. Do not treat helper presence as launch readiness.
- Approved commercial rules: $69.69 one-time setup; Apollo Launch $49/200 minutes, Solaris Growth $99/400, Atlas Scale $249/1,000, Olympus Enterprise $499/2,000; custom Minute Vault quantity at $0.33/base minute, +10% only for purchases 600 or more base minutes; purchased minutes never expire; monthly included minutes reset; 5,000-minute total commitment ceiling.
- No production D1 migration, Worker deployment, PayPal transaction or live customer payment was performed in this continuation.

## 2026-12-09 continuation — canonical Minute Vault quote helper

- Added `quoteMinuteVaultPurchase(baseMinutes, committedMinutes)` to the existing Worker. It accepts any positive whole-minute quantity, prices at 33 cents per base minute, awards a floored 10% bonus when base minutes are 600 or more, and rejects a purchase if base + bonus would exceed the 5,000-minute customer commitment ceiling.
- This is a calculation/validation primitive only. It is not yet connected to a customer checkout route, does not create PayPal orders, and does not credit minutes. The production billing gate remains closed.
- The existing customer-authenticated PayPal Orders flow now supports one-time custom Minute Vault top-ups for active customer-controlled memberships, with customer/intent, completed capture, USD and exact-amount verification before idempotent credit. The next required work is initial membership + setup-fee checkout, recurring PayPal Subscriptions, vault consent/token handling and verified webhook reconciliation.


## 2026-12-09 session continuity update — PR #500

- Active branch: `billing/paypal-only-completion-2026-12-09`; this branch is the existing-Worker continuation, not a replacement Worker.
- README and `project-context/PROJECT_HANDOFF.md` have now been updated on this branch to identify PR #500, the exact completed foundation, the remaining lifecycle blockers, the closed launch-gate state and the required session-start/session-end documentation discipline.
- Current source state remains incomplete: initial membership + setup-fee checkout, secure vault-token lifecycle, recurring PayPal Subscriptions, entitlement-changing webhook reconciliation, renewals, refunds/reversals and full PayPal Sandbox/D1 acceptance suite.
- Next implementation target: connect a customer-authenticated PayPal Orders flow to the existing billing intent/ledger model without routing any new payment to Stripe. Keep production checkout closed while building and testing this path.
- Documentation changes do not change production D1, Worker settings, secrets, payment records or deployment state.


## Critical route audit — 2026-12-09

- Public onboarding checkout endpoints remain retired (HTTP 410); the public journey cannot yet collect the initial setup fee plus first monthly membership payment.
- The Worker contains PayPal Orders/capture source code for an existing-member Minute Vault top-up, but `createCustomerControlledCheckout()` starts with an unconditional `rejectNewStripeBilling()` guard and a customer-controlled billing feature gate. No customer checkout route is currently reachable and no order is created; this is not a usable purchase flow.
- The client portal contains a PayPal return handler and the Worker contains authenticated capture code that checks customer, intent, completed capture, USD and exact amount before credit. Those handlers are currently unreachable from checkout; no real Sandbox end-to-end test is claimed.
- Initial membership checkout remains fail-closed; the dormant Stripe onboarding helper must not be re-enabled. Legacy Stripe checkout/add-on paths remain blocked.
- The PayPal webhook verifies signatures and de-duplicates event IDs only. It does not reconcile entitlements, membership activation, renewals, refunds, reversals or minutes.
- **Conclusion:** the branch has guarded PayPal top-up source code, not a reachable purchase flow or a full PayPal migration. Remaining blockers are initial membership + $69.69 setup checkout, recurring PayPal Subscriptions, secure vault consent/token handling, webhook lifecycle reconciliation and complete Sandbox tests. Keep all production launch gates closed.


## 2026-12-09 billing hardening pass

- Unified the selected PayPal environment so credentials, API base URL and webhook ID come from the same live/sandbox configuration. Invalid mode and mismatched webhook certificate host fail closed.
- Server-side membership prices/allowances are checked against the approved four-plan map. Minute Vault quote uses $0.33/base minute and awards the floored 10% bonus starting at 600 base minutes. Existing D1 commitment triggers remain the concurrency-safe final cap enforcement.
- Added focused mocked tests and a PR-only test workflow. Source-level helper and mocked webhook checks passed in the execution harness; the GitHub Actions result and real PayPal Sandbox lifecycle remain unverified.
- **Still blocked:** monthly membership + setup checkout, PayPal recurring subscription/vault consent, verified entitlement-changing webhook processing, renewals, payment failures/retries, cancellation and refunds. The webhook currently verifies and records only; it does not grant minutes or activate memberships.
- **Schema incompatibility found:** current catalog/membership DDL requires Stripe identifiers for active/public memberships, while the Apollo PayPal catalog migration inserts a public active row with null Stripe identifiers. Correct this with a reviewed provider-neutral schema/membership path before any new membership checkout. No production D1 migration or setting change was performed.
- Checkout remains closed; legacy Stripe agreements and reconciliation remain preserved.

The Apollo Launch catalog migration is deliberately draft/private with null Stripe identifiers. It passes the existing catalog CHECK constraints and cannot be used for customer checkout. A provider-neutral catalog and membership schema is still required before activating PayPal recurring plans.
