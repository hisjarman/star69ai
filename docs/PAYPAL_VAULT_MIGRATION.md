# PayPal vault migration — implementation sequence

**Status:** Phase 1 schema foundation on branch; not production-applied and not active in checkout.

## Verified provider requirements

- PayPal supports US merchants and buyers for recurring payments through the Payment Method Tokens v3 API or Orders v2 save-during-purchase flow.
- A customer must approve the billing agreement and see the recurring amount/frequency before the merchant stores the payment token.
- Merchant-initiated subsequent charges use the vaulted token and stored-credential metadata. Customer-initiated PayPal-token transactions require PayPal Risk Data Acquisition (FraudNet and Magnes).
- Webhook signature verification is already implemented at `POST /api/paypal/webhook`, but the current handler only verifies and records events; it does not reconcile payments or entitlements.

## Phase 1 — additive ledger foundation

Migration `20261208_provider_neutral_billing_ledger.sql` adds provider-neutral records for:
- Immutable, versioned customer billing consent evidence (including terms hash, plan, amount, cadence and any top-up cap).
- Provider payment-method token references stored as encrypted ciphertext, with a keyed fingerprint for uniqueness (no PAN or CVV stored).
- Recurring billing agreements and their renewal/retry state.
- Idempotent payment attempts for initial membership, renewal, setup fee, manual top-up, automatic top-up and refunds.

It does not modify Stripe tables, Stripe IDs, customer membership state, minute balances, existing invoices, existing webhook rows or the current checkout path.

## Remaining phases before PayPal can replace Stripe

1. Add a customer-present PayPal approval flow that captures the exact plan, $69.69 setup fee and recurring terms, with PayPal's required risk-data libraries.
2. Store the approved PayPal vault token encrypted at rest (using a Worker secret-managed encryption key), retain only a keyed fingerprint for deduplication, and record immutable consent; never trust a browser return as proof of payment.
3. Implement signed-webhook reconciliation and server-side capture/order lookup before activating memberships or crediting minutes.
4. Implement merchant-initiated renewals using PayPal's vaulted token and stored-credential fields, including idempotency, retries, dunning, cancellation and reversal handling.
5. Route manual and automatic Minute Vault purchases through PayPal and reconcile each capture exactly once.
6. Test the full lifecycle in PayPal Sandbox. Keep Stripe operational until the founder approves the final customer-flow cutover and the complete acceptance suite passes.

## Safety

- Do not apply the migration to production D1 as part of this source-only phase.
- Do not create live orders, charges, refunds, subscriptions or token operations.
- Do not disable or delete Stripe secrets, products, prices, webhooks, records or code.
- No PayPal membership or Minute Vault flow should be advertised as live until the complete lifecycle is verified.
