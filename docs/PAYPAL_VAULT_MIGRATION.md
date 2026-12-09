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
