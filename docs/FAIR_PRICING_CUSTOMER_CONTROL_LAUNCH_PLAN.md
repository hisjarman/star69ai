# Star69AI Fair Pricing & Customer Control — Launch Plan

**Status:** Planning / founder pricing approval required  
**Prepared:** 2026-11-30  
**Scope:** Public pricing, checkout, Stripe billing, minute accounting, client dashboard, phone-number and agent controls, customer terms, SEO  
**Production status:** No production code, Stripe products, Cloudflare Worker, D1 data, phone numbers, subscriptions, or customer records changed by this planning document.

## Executive recommendation

Move Star69AI from bundled subscription plans to a transparent two-part model:

1. **Managed Service Membership** — recurring charge for Star69AI's ongoing configuration, monitoring, maintenance, support, and agreed service scope.
2. **Minute Bundles** — customer-selected usage capacity purchased separately, either as a one-time purchase or an explicitly opted-in recurring bundle.

Keep pay-as-you-go as an optional, explicitly authorized fallback with a customer-set spending cap. Default behavior when the minute balance is exhausted should be to stop accepting new AI calls safely, not to create an unapproved charge.

The differentiator is customer control: customers choose their service level and minute capacity independently; see every charge and minute transaction; retain unused purchased service minutes; and can change, pause, deactivate, port out, release, or cancel without a support-call obstacle.

## Current production baseline discovered on main

The existing public offer and implementation are not yet this model:

- Starter: $149/month with 300 included AI minutes; $0.55/min advertised overage.
- Growth: $249/month with 600 included minutes; $0.45/min advertised overage.
- Pro: $399/month with 1,200 included minutes; $0.36/min advertised overage.
- Flex: no membership; $0.65 per started minute from a prepaid PayPal wallet.
- Monthly customers have a separate $99 setup fee; six- and twelve-month prepaid offers have separate discount and setup-waiver rules.
- Existing Minute Vault banks 50% of unused included minutes, consumes current-month allowance first and older Vault lots FIFO, and deletes remaining Vault periods on subscription cancellation.
- Subscription calls have a 75% overage ceiling; overage billing is separately authorized and current automatic usage collection is not to be represented as fully metered/verified until its release gates pass.
- The client portal has a Stripe Billing Portal link and read-only displays of agents and phone numbers. It does not yet provide the complete customer-controlled pause, agent deactivation, number release/port-out, and Vault-preservation experience proposed here.
- The Worker stores plan prices/minute entitlements in `planInfo`; checkout, webhook plan mapping, usage reservations, overage, D1 and dashboard copy are coupled to those values.

**Do not mix the new model with the existing one in public copy.** The old prices and terms remain the source of truth until a complete migration is approved, implemented, tested and released.

## Preferred candidate price architecture — NOT APPROVED FOR PUBLICATION

This is a coherent candidate because it can preserve the current familiar combined monthly totals while separating service from usage. These numbers are discussion candidates only; they are not approved Stripe prices or confirmed profitable rates.

### Managed Service Membership candidates

| Membership | Candidate monthly fee | Intended scope |
|---|---:|---|
| Essential | $39 | One managed receptionist, business knowledge, standard call flow, lead/message capture, summaries, monitoring and standard support |
| Growth | $89 | Essential plus advanced lead qualification, tailored call flows, supported appointment/estimate-request workflows, Call Shield and priority support |
| Professional | $149 | Growth plus advanced routing/escalation, additional departments/call paths, richer reporting and higher support priority |
| Enterprise | From $199 / custom quote | Multi-location, complex routing, custom service levels and individually scoped integrations |

Define hard entitlements before checkout. Do not imply unlimited agents, locations, integrations, support labor or third-party usage.

### Minute Bundle candidates

| Bundle | Candidate one-time or recurring price | Candidate effective rate |
|---|---:|---:|
| 50 minutes | $25 | $0.50/min |
| 100 minutes | $45 | $0.45/min |
| 300 minutes | $110 | $0.37/min |
| 600 minutes | $160 | $0.27/min |
| 1,200 minutes | $250 | $0.21/min |
| 2,500 minutes | $475 | $0.19/min |

The 2,500-minute and 1,200-minute rates are especially sensitive to real voice/telephony cost. The existing unit-economics document uses an illustrative $0.17/min cost, not a verified current invoice rate; at that assumed cost, the $0.19/min tier leaves too little contribution after card fees and before support, phone-number rental, refunds, tax and overhead. Do not publish or create Stripe Prices for this table until actual account invoices and per-configuration costs have been measured. Consider removing the largest bundle or pricing it higher if the margin floor is not met.

### Why these combinations are attractive

The proposed membership + bundle combinations preserve current familiar entry points:

- Essential $39 + 300-minute bundle $110 = $149.
- Growth $89 + 600-minute bundle $160 = $249.
- Professional $149 + 1,200-minute bundle $250 = $399.

This is a transition-friendly story: the old combined price points remain possible, but customers can choose smaller or larger minute purchases independently. This does not mean the candidate prices have passed margin review.

### Flex / pay-as-you-go

Retain Flex only as a separate optional usage choice after membership is active. The current $0.65/min prepaid-wallet price is the existing published baseline. Any new $0.55/min post-bundle fallback is only a candidate and must be costed. Require explicit opt-in, a monthly dollar cap, low-balance alerts, and clear call-stop behavior. Never enable automatic fallback by default.

## Proposed customer-fairness rules

### Minute Vault

- Purchased bundle minutes carry forward without monthly expiry.
- Keep a transaction-level credit ledger, not just a mutable balance.
- Consume the oldest paid bundle credits first (FIFO); identify promotional credits separately and disclose any different rules before award.
- Show current purchased balance, promotional balance, total available, purchases, usage, reversals and adjustments.
- Preserve balances through membership pause, plan changes and cancellation. A dormant balance can be used again if the customer reactivates an eligible membership.
- Do not delete or silently expire purchased balances on cancellation.
- Clearly distinguish service-use minutes from cash, monetary wallet credit, refunds or transferable value. Obtain legal review of the final structure and terms.

### Membership and bundle controls

- Membership: upgrade, downgrade, pause, resume and cancel online.
- Minute bundle: purchase once, opt into recurring renewal, change future recurring quantity, or turn renewal off.
- No recurring bundle renewal unless the customer affirmatively enables it.
- Display the next charge date and exact amount before confirmation.
- Membership pause stops membership renewal and new call answering. Preserve agent configuration and minute balances. Any number-hosting/carrier charge continues only if the customer explicitly elects to retain the number and sees its price.
- Cancellation stops future membership and bundle renewals; already-incurred usage and explicitly retained third-party charges remain payable.
- Do not charge a reactivation fee for a simple pause/reactivation. Quote substantial reconfiguration work before it begins.

### Agent and phone-number controls

- Agent can be deactivated/reactivated independently; deactivation stops new AI call answering and preserves configuration unless the customer separately requests deletion.
- Number can be retained, ported out, or released as distinct actions.
- Number release requires an explicit irreversible-action warning and confirmation. Explain that recovery may not be possible.
- Number port-out requires clear instructions and any required account/PIN/porting details; do not imply the number is customer-owned unless provider records establish that.
- Identify the actual number provider, rental costs, port-out workflow, and API support before implementation. Do not assume Retell owns or releases every number.
- Show number rental/carrier costs separately from Star69AI membership and minute bundles.

## Billing and entitlement architecture

1. Replace plan-only Stripe catalog assumptions with separate recurring membership Prices and one-time/recurring minute-bundle Prices. Maintain server-side catalog mapping and validate active Price IDs, currency, amount and interval.
2. Checkout must show recurring membership, any recurring bundle, one-time bundle, setup/onboarding fee, phone-number/provider charges (if known), taxes, and first/next charge dates as distinct line items.
3. Record the customer's explicit choices and accepted price snapshot in the existing append-only checkout evidence pattern.
4. Build an append-only D1 minute ledger with idempotent provider event IDs, bundle purchase lots, credit grants, usage reservations/settlements, reversals/refunds, promotional credits and audited admin adjustments.
5. Ensure concurrent calls cannot reserve more minutes than the available balance. Reconcile reservations against authoritative voice-provider call events and documented rounding rules.
6. Do not charge an overage unless the customer explicitly enables the feature and sets a spending cap. Otherwise stop new calls safely when the purchased balance is exhausted.
7. Keep Stripe webhook processing idempotent and reconcile invoice/payment failures, refunds, chargebacks, subscription pauses, cancellations and reactivations.
8. Separate service status from billing status, agent status and phone-number status. A single customer status field must not be used to represent all four.
9. Provide a customer-visible audit trail and confirmation email for each billing or service-control action.

## Existing-customer migration and grandfathering

This is a critical fairness and safety requirement:

- Do not reduce, delete or silently reclassify any customer's currently displayed Minute Vault balance.
- Snapshot each customer's current Vault balance before migration and carry it into the new ledger as a protected legacy service-minute grant.
- Decide whether the remaining current-period included allowance also converts to a protected credit at cutover; recommended customer-friendly default is to preserve the unused remainder, but model the cost before approving.
- Give existing customers advance notice and a clear explanation of the new recurring membership + bundle structure.
- Do not silently increase an existing customer's recurring total or force a new bundle renewal. Obtain affirmative consent to any changed recurring amount.
- Provide a grandfathered transition path so existing customers can keep their accepted arrangement until they choose the new model or an agreed renewal date.
- Keep an auditable migration reconciliation report with old balance, new opening balance, customer ID and migration event ID.

## Website, SEO and content plan

After implementation and factual verification:

- Add a permanent `fair-pricing.html` page explaining managed membership vs. minute bundles, Minute Vault, customer control, billing transparency, cancellation and number portability.
- Update `pricing.html` as the canonical price catalog; avoid duplicate conflicting price tables.
- Update `checkout.html` and `checkout.js` to let customers choose membership and minute bundle separately, with clear recurring vs. one-time consent.
- Add contextual links from homepage, pricing, managed-service, FAQ, relevant Insights articles and footer.
- Add the fair-pricing page to `sitemap.xml`; use a unique title, accurate meta description, canonical URL, one H1, descriptive H2s, internal links and visible FAQ content. Add structured data only for visible, accurate page content.
- Build a calculator using user-entered current costs and Star69AI's verified prices; do not invent competitor costs or guarantee savings.
- Create supporting educational articles about minute expiration, subscription vs. pay-as-you-go, avoiding unused-minute waste, cancellation and AI receptionist total cost.
- Do not claim Google ranking improvements are guaranteed. The SEO value comes from useful original content, crawlable structure, accurate pricing and demonstrated product truth.

## Legal, promotions and partner economics

- Review Terms of Service, accepted order, checkout disclosure, privacy notice (if data flow changes), and cancellation/renewal terms before release.
- Explain billable-minute measurement, rounding, failed calls, transfers, hold time and provider reconciliation exactly as implemented.
- Revisit the $99 setup fee and existing six-/twelve-month prepay offers; do not copy them forward automatically.
- Re-map partner discounts and commissions to clearly defined eligible membership revenue. Do not pay commission on minute bundles, setup, taxes or third-party pass-through unless the signed partner agreement explicitly says otherwise.
- Re-map AI Challenge and Secret Mission rewards; discounts should not be applied to bundle credits unless deliberately approved.
- Do not call minute bundles “stored cash,” “money,” or refundable account credit. Obtain qualified legal review for prepaid service-credit and expiration language.

## Required launch sequence

### Phase 0 — Commercial approval
- Obtain current Retell and telephony invoices and identify cost by model, voice, region, call direction, recording/transcription and carrier.
- Confirm Stripe fees, phone-number monthly rental, support labor and average configuration/maintenance time.
- Model conservative high-usage, low-usage, dormant-balance and partner-discount scenarios.
- Set minimum gross-contribution floors and finalize membership entitlements, bundle rates, setup fee, Flex rate, promotions and existing-customer transition.
- Founder approves the complete public price sheet.

### Phase 1 — Product and technical design
- Audit actual provider number ownership and agent lifecycle APIs.
- Finalize D1 ledger schema, migration and rollback/reconciliation plan.
- Define Stripe products/prices, webhook state machine, pause/resume semantics and failure recovery.
- Write API contracts and customer-facing state transitions before coding.

### Phase 2 — Build in isolated branches
- Worker + D1: catalog validation, purchase/credit ledger, usage reservations, pause/resume/cancel, agent and number actions, audit records.
- Client portal: customer control center, billing breakdown, Minute Vault ledger, spending cap, number and agent actions.
- Checkout: independent membership and bundle selections, clear payment authorization and receipts.
- Public website: canonical pricing page, fair-pricing page, FAQ and sitemap updates.
- Legal: updated Terms and order disclosures.

### Phase 3 — Test
- Stripe test-mode checkout for every membership/bundle combination and recurring/one-time choice.
- Duplicate/out-of-order webhook, failed payment, refund, chargeback and cancellation tests.
- Minute balance FIFO, concurrency, rounding, reservation expiry, call settlement and zero-balance call-stop tests.
- Pause/resume with retained/released number; cancellation and reactivation; agent off/on; port-out/release confirmation.
- Tenant isolation, authorization, audit-log integrity and account export/deletion checks.
- Legacy migration rehearsal against a copy/snapshot; reconcile every balance.
- Mobile/tablet/desktop accessibility and SEO checks at 360px, 768px and 1280px.

### Phase 4 — Controlled launch
- Test with internal/founder account first.
- Pilot with a small number of consenting customers; do not migrate active customers silently.
- Verify actual Stripe invoices, provider invoices, D1 ledger and dashboard totals match.
- Send customer notices and offer an informed transition.
- Publish public pricing and fair-pricing SEO page only after product behavior and legal terms are live and verified.
- Deploy Worker and apply D1 migration only with explicit founder approval and a rollback plan. Merge PRs to main only with explicit founder approval.

## Launch blockers / founder decisions

1. Approve the membership names, entitlements and final prices.
2. Approve minute bundle sizes/prices after real cost review.
3. Decide whether the $99 setup fee remains, changes by membership, or is replaced by an onboarding charge.
4. Decide the policy for existing monthly customers and unused current-period allowance.
5. Approve whether Flex remains $0.65/min or is re-priced, and whether any post-bundle fallback is offered.
6. Approve whether phone-number rental is pass-through at verified cost and the exact customer retention/port-out policy.
7. Approve promotion and partner commission treatment under the new revenue split.
8. Approve the final Minute Vault legal terms after legal review.

## Current work status

- This document is a planning artifact only.
- A dedicated branch is used to preserve the proposal for founder review.
- No public price page, checkout, Stripe catalog, Cloudflare Worker, D1 migration, client dashboard, phone number or customer account has been changed.
- PR review is required; do not merge or deploy without founder approval.
