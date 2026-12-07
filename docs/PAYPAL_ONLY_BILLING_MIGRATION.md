# PayPal-only billing migration — architecture and release plan

**Status:** Design approved for implementation work; Live-only operation requested by founder; not deployed.  
**Branch:** billing/paypal-only-architecture-2026-12-07  
**Date:** 2026-12-07

## Objective

Move all new Star69AI customer payments to PayPal as the sole payment processor, including monthly memberships, the one-time $69.69 managed setup fee, one-time Minute Vault purchases, and optional customer-authorized automatic top-ups. Keep existing Stripe records and integrations available for historical customers and reconciliation until a separately reviewed retirement plan is approved. Do not disable or remove Stripe from production during this migration.

## Important provider distinction

Stripe's PayPal payment-method eligibility is not the same as PayPal's own merchant eligibility. PayPal's current developer documentation describes subscriptions, setup fees, Orders v2 checkout, saved payment methods, and recurring/unscheduled merchant-initiated charges for US merchants.

Primary references:
- PayPal Subscriptions: https://developer.paypal.com/platforms/subscriptions/
- PayPal setup fee: https://developer.paypal.com/platforms/subscriptions/customize/one-time-fee
- PayPal save payment methods for recurring payments: https://developer.paypal.com/platforms/checkout/standard/customize/save-payment-methods-for-recurring-payments/
- PayPal vaulting account setup and RDA requirements: https://developer.paypal.com/platforms/checkout/save-payment-methods/
- PayPal webhooks: https://developer.paypal.com/api/rest/webhooks/
- PayPal subscription webhooks: https://developer.paypal.com/docs/subscriptions/reference/webhooks/

## Proposed payment model

Use PayPal Orders v2 + PayPal Payment Method Tokens (Vault) as the payment rail, with Star69AI's Cloudflare Worker and D1 remaining the billing system of record. Do not use Stripe Billing for new subscriptions. A custom D1 billing scheduler is preferred over relying on a provider-managed subscription clock because Star69AI collects the first month immediately but intentionally starts the next billing interval 30 days after the receptionist is actually marked LIVE.

### Initial monthly membership checkout

1. Customer chooses Starter ($99 / 400 minutes), Growth ($249 / 1,000 minutes), or Scale ($499 / 2,000 minutes).
2. Show one exact amount due now: selected first month + $69.69 one-time managed setup fee (Starter $168.69, Growth $318.69, Scale $568.69), before any optional one-time Minute Vault purchase.
3. Use PayPal Checkout / Orders v2 with a customer-visible recurring billing agreement (RBA) plan description and the one-time setup fee. Save a PayPal payment token only when the customer explicitly consents and the payment succeeds.
4. Store the PayPal order ID, capture ID, payer/customer references, vault token ID (encrypted at rest / protected as a secret), currency, exact amount, billing authorization, terms version, and idempotency key. Never trust the browser return URL as proof of payment.
5. Verify the order/capture server-side and process a signed/verified PayPal webhook before marking payment and setup paid or provisioning any paid entitlement.
6. Keep the account in managed onboarding. The first monthly payment is already collected. When an administrator marks the receptionist LIVE, set the first renewal due date to exactly 30 days after the LIVE timestamp.

PayPal's RBA metadata supports one billing-plan item, regular billing cycles, and one-time charges such as setup fees. If the plan starts at checkout, its first plan charge must be included in the initial order total. The checkout must make the total and future recurring amount clear to the buyer.

### Recurring membership renewals

- Use the saved PayPal vault token to create a merchant-initiated Orders v2 charge for the current plan amount when D1 says the renewal is due.
- Send the correct stored-credential indicators (payment_initiator=MERCHANT, usage=SUBSEQUENT, and the agreed recurring usage_pattern).
- Process only one renewal per membership period. Use deterministic idempotency keys, a durable payment-attempt ledger, and unique provider-reference constraints.
- Credit the next period's included minutes only after verified successful capture.
- On failure, do not grant new included minutes or enable calls beyond the already-paid period. Apply a documented retry/dunning policy, customer notices, and a safe pause state.
- Keep plan changes support-assisted initially. Charge a confirmed upgrade proration as a separate PayPal one-time order; schedule downgrades for the next renewal. Do not promise self-service plan changes until tested.

### One-time Minute Vault purchases

- Use PayPal Orders v2 for manual purchases at $0.33 per base minute.
- A single purchase of 600 or more base minutes earns the approved 10% bonus.
- Credit minutes only after verified successful capture; enforce idempotency and customer/order association.
- Purchased and bonus batches retain the current approved 12-month expiry policy. Monthly included minutes expire at renewal and are consumed first.

### Optional automatic top-ups

- Off by default; customer must explicitly opt in.
- Customer selects low-balance threshold, package size, and monthly spend cap.
- Use a PayPal vault token and merchant-initiated unscheduled-prepaid transaction indicators.
- Enforce atomic cap reservations, one in-flight attempt per customer, deterministic idempotency, signed webhook verification, and a durable attempt/consent audit ledger.
- A successful 600+ minute purchase receives the same 10% bonus. Failed, pending, reversed, or disputed transactions never add wallet credit. Authentication-required failures disable future automatic attempts and prompt the customer to reauthorize.
- Provide clear customer-visible history and a one-click disable control. A charge already submitted to PayPal may still complete.

## PayPal capabilities and prerequisites to verify

PayPal's documentation confirms US availability for vaulting, but production use requires account-level enablement and risk controls. Before production cutover, the owner must verify in the PayPal Developer Dashboard for the production REST app:

1. Save payment methods / Vault is enabled.
2. PayPal (and Venmo if desired) vaulting is enabled.
3. Advanced Credit and Debit Card Payments is approved/enabled if Star69AI wants embedded card fields or card vaulting. This capability is subject to PayPal underwriting; do not assume approval.
4. PayPal Risk Data Acquisition (RDA) is implemented for customer-initiated transactions using payment tokens, including required FraudNet and Magnes data collection where applicable.
5. Production REST app credentials and webhook configuration are available. Store all secrets only as Cloudflare Worker secrets.
6. Founder explicitly directed that Star69AI will use the PayPal Live app only; no Sandbox app will be configured. Validate without creating charges using static/unit tests, mocked PayPal API responses, webhook signature fixtures, and read-only Live API checks. The first real customer may be the first live payment, only after all release gates pass.

PayPal standard Checkout may expose PayPal-supported guest/card options depending on the merchant account, buyer, and transaction. Do not promise every card brand or a custom card form until production account eligibility is confirmed.

## Webhook and payment integrity

- Register and verify the PayPal webhook ID against the production REST app.
- Verify every webhook using PayPal's verify-webhook-signature endpoint or an equivalent documented cryptographic validation. Never accept unverified payloads.
- Handle at least payment capture completed/pending/denied, refunds, reversals, disputes, and vault lifecycle events as applicable.
- Persist provider event IDs and enforce idempotency before any account, membership, or minute-balance mutation.
- Reconcile pending payments against the PayPal Orders/Captures API; browser redirects are informational only.
- Never provision paid service on an order approval alone. Wait for capture completion.

## Migration and compatibility

- Existing Stripe subscriptions, customer IDs, invoices, refunds, disputes, and historic payment references remain untouched.
- New checkout paths must create PayPal billing records and must not create Stripe customers, Checkout Sessions, PaymentIntents, or subscriptions.
- Preserve Stripe webhook verification and historical event processing during the migration. Do not delete Stripe secrets, products, prices, webhook endpoints, customer portal configuration, or historical columns in this change.
- Add provider-neutral billing references where needed, with PayPal IDs stored in dedicated fields or a normalized provider-reference table. Do not overload Stripe ID columns with PayPal identifiers.
- Update public pricing, checkout, terms, FAQs, receipts, support instructions, admin views, and customer Mission Control together only after the PayPal path is implemented and tested.
- Do not apply a production D1 migration, create live PayPal charges, alter customer billing rows, or deploy the new billing Worker as part of the initial implementation branch.

## Required pre-live validation matrix

1. Starter, Growth, and Scale initial checkout totals and setup fee charged once.
2. Buyer approval without capture does not provision service.
3. Capture success and duplicate webhook delivery provision exactly once.
4. Invalid webhook signature is rejected.
5. Cancelled checkout leaves no paid membership or setup-fee flag.
6. LIVE action sets renewal due exactly 30 days later and does not charge a second setup fee.
7. Renewal success grants exactly one monthly allowance.
8. Renewal pending/declined/failed/reversed/refunded/disputed events never create duplicate or unearned allowance.
9. Upgrade proration and next-renewal downgrade behavior.
10. Manual 100/300/600+ minute purchases and 10% bonus; duplicate webhook does not duplicate credits.
11. Auto-top-up opt-in, threshold, selected amount, monthly cap under concurrent triggers, idempotency, success, failure, authentication-required, reversal, disable, and audit history.
12. Cancellation/reactivation preserves purchased Minute Vault batches and their original expiry.
13. Tenant isolation: no customer can read or mutate another customer's payment references or wallet.
14. Currency and amount mismatches are rejected.
15. Verify Live app capability flags and available funding sources without initiating a charge; disclose that guest card availability depends on PayPal account eligibility.

## Release gates

- Keep Stripe configured as a rollback/historical path until static and mocked validation passes, PayPal Live account capabilities are verified, production webhooks are registered and verified, and the owner explicitly approves cutover. Do not create a PayPal Live test charge.
- Use a dedicated feature branch and PR. No merge to main without explicit founder approval.
- Before production cutover, export/verify a D1 time-travel bookmark and review the migration with a rollback plan.
- Run CI, CodeQL, billing regression, static site, privacy, admin, and tenant-isolation checks.
- Do not create a live charge just to test. Validate the first production payment with the first real customer only after all release gates are green.


## Founder decision — Live-only operation (2026-12-07)

The founder confirmed that only the PayPal Live app/credentials are available and directed Star69AI to use Live only. Do not require or create a Sandbox app. The founder is willing to resolve onboarding exceptions manually.

Operational safeguards for manual recovery:
- A pending, failed, unverified, or ambiguous PayPal transaction must never be marked paid, grant minutes, create an active membership, or activate the receptionist.
- Admin recovery is permitted only after independently confirming the exact transaction in the PayPal Business account / PayPal API, matching payer/customer, currency, amount, capture ID, and transaction status.
- Record the admin actor, timestamp, provider transaction ID, reason, and before/after state for every manual reconciliation.
- Never ask the customer to retry a payment while the original transaction is pending or ambiguous; reconcile first to prevent duplicate charges.
- A successful first payment may complete onboarding only after server-side capture verification and verified webhook or explicit reconciliation.
- Do not expose a manual mark-paid control that bypasses provider verification. Admin can retry verification, attach a verified capture reference, or escalate an exception.
- Live API smoke checks must be read-only (OAuth token acquisition and permitted account/capability lookups). Do not create an Order, Capture, Subscription, Vault token, or charge for testing.
- If PayPal Live account capabilities are insufficient, pause new PayPal checkout and retain the current Stripe path until the founder chooses an approved fallback; do not silently route or double-charge.
