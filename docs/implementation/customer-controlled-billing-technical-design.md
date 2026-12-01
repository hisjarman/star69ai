# Customer-controlled membership and Minute Vault — technical design

**Status:** implementation foundation in review branch; no production activation  
**Branch:** `feature/customer-controlled-membership-minute-vault-2026-12-01`  
**Governing commercial source:** `docs/FAIR_PRICING_CUSTOMER_CONTROL_LAUNCH_PLAN.md`

## 1. What is approved versus still pending

The founder approved publishing the customer-first pricing philosophy and building the underlying system. The architecture separates a recurring managed-service membership from separately purchased voice-minute bundles. Purchased service time is retained in a Minute Vault while the eligible membership remains active and paid. Default automatic overage is off; exhausted balances stop new calls safely. Recurring bundle renewals and any optional overage require separate affirmative consent.

Final membership prices, minute-bundle prices, setup/onboarding treatment, tax treatment, final membership entitlements, recurring bundle prices, and partner commission changes remain subject to commercial approval. The candidate price examples are not Stripe prices or production catalog entries.

## 2. Production baseline audited read-only

- Existing production remains GitHub Pages + Cloudflare Worker + D1 + Clerk + Stripe + PayPal + Retell. No Render migration.
- Current D1 database: `avr-trust-lab`. A read-only schema check confirmed the legacy customer, subscription, PayPal wallet, add-on request, partner attribution, partner commission and 50%-rollover Minute Vault tables already exist.
- A read-only aggregate snapshot found one active customer row, no legacy minute-vault period rows at the time checked, and three add-on request records. No customer PII was copied into this document. Existing customer records remain legacy until an affirmative migration.
- The legacy vault is not the new purchased-minute ledger: it is derived from monthly plan allowances and the existing 50% rollover policy. Do not repurpose or delete its tables.
- The connected Stripe account is test mode. Its existing Starter/Growth/Pro products and prices are the legacy minute-inclusive catalog. No new membership or bundle products/prices have been created.
- The connected Stripe integration planner selected Stripe-hosted Checkout for subscription collection, Stripe Billing Customer Portal for standard self-service lifecycle actions, and signed webhooks for entitlements. The existing Worker implementation and webhook flow must be extended without replacing legacy checkout.
- The private D1 cost worksheet is explicitly a research draft. It says the latest actual Retell invoice and usage export have not been reconciled; public list prices are not invoice proof.

## 3. Metering unit: store seconds, display minutes

Retell's public pricing page states connected-call usage is tracked to the nearest second and accumulated, without rounding each call up to a whole minute. It also describes additional LLM billing adjustments for some short dynamic greetings and very large prompts. Star69AI should therefore store customer service usage as integer seconds and display the balance in minutes (and seconds where useful), rather than rounding each call up to a whole minute.

Customer-facing usage should be based on the actual connected AI-agent call duration received in the signed Retell webhook, rounded to the nearest second. Provider-specific invoice adjustments are a Star69AI cost-control/reconciliation concern, not an undisclosed per-call customer surcharge. The exact billable-duration source and treatment of transfers, hold time, failed calls and agent handoff must be validated against real Retell events and invoices before the terms are finalized.

## 4. Data model

- `avr_billing_catalog`: single internal catalog for membership, minute bundle, recurring add-on and one-time/quote services. Draft rows have no amount or Stripe IDs and cannot be public.
- `avr_customer_billing_profiles`: explicit enrollment and service controls. Existing customers without a row remain on legacy billing.
- `avr_customer_memberships`: Stripe subscription identity, status, accepted price snapshot and current period. Historical canceled memberships remain auditable.
- `avr_billing_checkout_intents`: idempotent record of membership/bundle/add-on selections, accepted price snapshot and affirmative consent before redirecting to Checkout.
- `avr_minute_bundle_purchases`: provider invoice-line purchase records, including one-time and opted-in recurring bundle renewals.
- `avr_minute_balances`: cached available, reserved and disputed seconds; all changes must be paired atomically with append-only ledger events.
- `avr_minute_ledger`: immutable seconds credit/debit journal with unique idempotency keys and balance snapshots.
- `avr_minute_reservations`: per-call reservation state to prevent concurrent calls from spending the same seconds.
- `avr_customer_addon_entitlements`: active/past-due/canceled optional service entitlements.
- `avr_billing_consent_events`: append-only record of explicit membership, bundle-renewal, overage, cap, pause, cancellation, agent and phone-number decisions.
- `partner_commissions`: add explicit commission basis and eligible revenue columns while retaining all historical commission records.

## 5. Metering and call-control rules

1. A signed inbound Retell webhook maps the dialed number to a customer and checks customer-controlled membership/service status.
2. The Worker atomically reserves a bounded number of available seconds for the call, subject to Call Shield's maximum call duration.
3. If there is no active membership, no spendable balance, a disputed balance, a disabled service control or a past-due membership, reject the new call.
4. On signed `call_ended`, settle actual connected AI-agent seconds once, release unused reserved seconds and record the immutable ledger event.
5. Duplicate/out-of-order events must not double-debit. A reservation expires and is released if the provider never delivers a terminal event.
6. No automatic overage, card charge or bundle renewal is permitted without separate affirmative consent and an auditable cap/price snapshot.
7. Refunds/chargebacks reverse the associated grant; if already-consumed seconds cannot be recovered from the available balance, mark a disputed balance and stop new calls pending resolution rather than silently charging money.

## 6. Stripe design

- Keep the legacy Starter/Growth/Pro products and prices active for existing customers.
- Create separate products only after founder approval of the complete price sheet and tax handling.
- Use hosted Checkout for membership subscriptions; one-time bundles may be included in the initial subscription Checkout invoice, while recurring bundles are a separate recurring line item only after explicit opt-in.
- Use invoice-line identity plus Stripe event ID/idempotency key to grant seconds once. The browser success redirect never grants access or credits.
- Use Customer Portal for payment-method changes, invoice history and ordinary membership cancellation/plan management; keep Star69AI-specific Minute Vault, agent, number and service controls in the authenticated client console.
- Process subscription updates, invoice paid/failed, refunds and disputes with signed, idempotent webhooks.
- Current Stripe connection is test mode only. Do not create products/prices until commercial and tax decisions are confirmed.

## 7. Partner commission treatment

The current partner schedule remains 10% / 15% / 20% based on active referred customers unless the founder approves a replacement. Under the new model, eligible commission revenue is the collected membership subscription line after discounts. Minute bundles, add-ons, custom work, setup, taxes and third-party pass-through charges are excluded. Historical commissions remain unchanged. A new commission rate proposal must not be activated by this schema migration.

## 8. Migration and release safety

- No production D1 migration has been applied.
- No Stripe product/price has been created or changed.
- No Worker has been deployed or changed in production.
- No existing customer has been enrolled, migrated, charged or had their balance changed.
- Existing customers remain legacy until explicit notice, consent and a reconciliation report preserve their accepted terms and any displayed minute balance.
- Before any live migration: take/verify a D1 backup or Time Travel bookmark, rehearse against a copy, compare every customer balance, test rollback and require explicit founder approval.
- This branch is a development/review branch only. Do not merge or deploy without founder approval.

## 9. Next implementation phases

1. Complete the additive schema migration and SQLite/D1 smoke tests.
2. Implement Worker catalog reads, membership/bundle Checkout intents, Stripe webhook entitlements and membership lifecycle state.
3. Implement atomic second-based reservations and settlements in Retell inbound/call-ended webhooks.
4. Add authenticated client Minute Vault, purchase history, balance alerts and service controls.
5. Integrate optional add-ons and the custom quote workflow without double-billing included features.
6. Rework partner commission eligibility to membership-only revenue while preserving the existing 10/15/20 schedule unless changed by the founder.
7. Complete Stripe test-mode end-to-end, webhook replay, concurrency, tenant-isolation, refunds/disputes, customer-console and responsive tests.
8. Update legal terms, customer notices and public live pricing only after cost validation and approval.
9. Present a review PR. No merge, D1 apply, Worker deployment or live price activation without explicit founder approval.
