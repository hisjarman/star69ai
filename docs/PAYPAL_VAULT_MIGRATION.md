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
- Approved commercial rules: $69.69 one-time setup; Starter $99/400 minutes, Growth $249/1,000, Scale $499/2,000; custom Minute Vault quantity at $0.33/base minute, +10% for 600+ base minutes; purchased minutes never expire; monthly included minutes reset; 5,000-minute total commitment ceiling.
- No production D1 migration, Worker deployment, PayPal transaction or live customer payment was performed in this continuation.

## 2026-12-09 continuation — canonical Minute Vault quote helper

- Added `quoteMinuteVaultPurchase(baseMinutes, committedMinutes)` to the existing Worker. It accepts any positive whole-minute quantity, prices at 33 cents per base minute, awards a floored 10% bonus at 600+ base minutes, and rejects a purchase if base + bonus would exceed the 5,000-minute customer commitment ceiling.
- This is a calculation/validation primitive only. It is not yet connected to a customer checkout route, does not create PayPal orders, and does not credit minutes. The production billing gate remains closed.
- The next required work is wiring this quote to a customer-authenticated PayPal Orders flow and provider-neutral payment attempt, then completing monthly PayPal Subscriptions and verified webhook reconciliation.


## 2026-12-09 session continuity update — PR #500

- Active branch: `billing/paypal-only-completion-2026-12-09`; this branch is the existing-Worker continuation, not a replacement Worker.
- README and `project-context/PROJECT_HANDOFF.md` have now been updated on this branch to identify PR #500, the exact completed foundation, the remaining lifecycle blockers, the closed launch-gate state and the required session-start/session-end documentation discipline.
- Current source state remains incomplete: no authenticated customer PayPal Orders flow, provider-neutral payment attempt integration, secure vault-token lifecycle, recurring PayPal Subscriptions, entitlement-changing webhook reconciliation, renewals, refunds/reversals or full acceptance suite.
- Next implementation target: connect a customer-authenticated PayPal Orders flow to the existing billing intent/ledger model without routing any new payment to Stripe. Keep production checkout closed while building and testing this path.
- Documentation changes do not change production D1, Worker settings, secrets, payment records or deployment state.


## Critical route audit — 2026-12-09

- The current public route table explicitly returns HTTP 410 for `POST /api/public/checkout/start`, `POST /api/public/checkout/capture`, `POST /api/public/checkout/resume` and `GET /api/public/checkout/status`. Therefore the public checkout journey is intentionally unavailable.
- The source contains `startPublicCheckout`, `createPublicPaypalOrder` and `capturePublicSetup` helper functions, but a repository-wide source scan found definitions only and no active route call sites. They are not a functioning PayPal checkout flow.
- The dormant `startPublicCheckout` helper still requires Stripe credentials, reads and verifies a Stripe catalog price, assigns `paymentProvider="stripe"`, and writes Stripe as the onboarding payment provider. It must not simply be re-enabled or reused as-is.
- Authenticated customer-controlled checkout and add-on routes call code guarded by `rejectNewStripeBilling()`; that guard correctly blocks new Stripe billing but there is no corresponding PayPal replacement route yet.
- The PayPal webhook currently verifies the PayPal signature and records event IDs only. It deliberately does not reconcile orders, captures, subscriptions, invoices, memberships or minute credits.
- **Conclusion:** PR #500 is a useful foundation, not a completed billing migration. The next implementation must add reachable PayPal-specific routes and wire the customer UI to them, using Clerk-derived customer identity for dashboard purchases and the existing signed onboarding token for public onboarding. All provider-returned amounts, currencies, order/capture IDs, customer references, purposes and final statuses must be reconciled server-side before any entitlement change. Keep all production launch gates closed.
