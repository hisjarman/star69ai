# Customer-controlled membership and Minute Vault — technical design

**Status:** Worker, Stripe Checkout/webhook and client-console foundations implemented in review branch; latest CI/code review and launch blockers remain; no production activation  
**Branch:** `feature/customer-controlled-membership-minute-vault-2026-12-01`  
**Governing commercial source:** `docs/FAIR_PRICING_CUSTOMER_CONTROL_LAUNCH_PLAN.md`

## Implementation progress — 2026-12-01

The following is implemented on the review branch, not deployed:

- Additive D1 migration and mirrored schema for the 24-item draft catalog, membership, checkout intents, one-time and recurring bundle purchases, second-based balance/ledger/reservations, add-on entitlements, append-only consent, idempotency and pending-checkout uniqueness.
- Authenticated Worker reads for catalog, customer Minute Vault, purchases, ledger and add-on entitlements; customer call pause/resume control; Checkout creation for initial membership + one-time bundle, one-time top-ups, explicitly opted-in recurring bundles and recurring add-ons.
- Signed Stripe webhook routing for checkout completion/expiry/failure, subscription lifecycle, invoice paid/failed, bundle credits, out-of-order subscription linkage recovery, duplicate current-membership conflict detection, membership-only partner commission basis and cancellation handling.
- Retell inbound call gating with bounded seconds reservations; call-ended settlement debits actual seconds once, releases unused reserved seconds and records excess duration as disputed seconds, blocking new calls pending review.
- Client dashboard Minute Vault overview, billing controls, purchase/ledger history and optional recurring add-on marketplace. UI remains feature-flagged and only displays catalog items marked active/public. An admin-only Billing Catalog page and API can list draft catalog entries and, after founder-approved tax/pricing setup, create inactive Stripe test products/prices and explicitly activate or hide eligible fixed-price entries; quote-only and metered-usage entries are excluded from fixed-price activation.
- Partner commission percentages remain 10% / 15% / 20%; the new basis excludes bundles, add-ons, custom work and pass-through charges.

Validation so far: a temporary D1 simulation passed for bundle credit, call reservation, settlement and cancellation forfeiture; the temporary database was deleted. The latest GitHub Actions migration smoke test and Node Worker/client syntax checks passed at commit `3c8a85e83469f492795401d71a568b8c8fc48014`. CodeQL analysis for that commit is pending.

**Still blocking activation:** no Stripe product or price IDs exist; all 24 catalog items remain draft/unpriced. Tax treatment and final prices are not approved. Refund/dispute reconciliation, admin catalog/product-price management, verified provider invoice/duration reconciliation, partner discount coupons, SMS usage metering, phone-number provisioning, quote acceptance integration and legacy-customer migration remain incomplete. Keep `CUSTOMER_CONTROLLED_BILLING_ENABLED`, `CUSTOMER_CONTROLLED_CATALOG_ADMIN_ENABLED` and `CUSTOMER_CONTROLLED_TAX_CONFIGURED` false/unset. Do not apply the D1 migration to production, deploy the Worker, activate catalog items, create live products/prices or migrate existing customers without founder approval.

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

## 9. Remaining implementation phases

1. Confirm the latest expanded CI run and complete Worker/client code review; preserve the current PR as review-only.
2. Implement refund/dispute reconciliation and admin balance/catalog reconciliation with immutable audit events.
3. Confirm tax collection jurisdictions/treatment and approve the final membership, minute-bundle and add-on price/entitlement matrix.
4. Create test-mode Stripe products/prices, activate only approved catalog entries, and run end-to-end hosted Checkout, webhook, refund, cancellation, Retell call, zero-balance and add-on tests.
5. Complete provider invoice/duration reconciliation (including transfers, failed calls and LLM/telephony adjustments), SMS usage metering and phone-number costs.
6. Integrate quote-based custom work from open PR #297 without overwriting it; complete partner membership-only discount handling and legacy customer migration/consent design.
7. Update legal terms, customer notices and support procedures; rehearse production D1 migration and rollback; require explicit founder approval before any deployment or customer migration.
