# Star69AI Fair Pricing & Customer Control — Launch Plan

# Founder-approved commercial direction — 2026-12-01

> This addendum supersedes conflicting candidate figures and policy assumptions elsewhere in this planning document. The older candidate analysis remains historical context, not the current price sheet.

- **Memberships:** Essential $39/month; Growth $89/month; Professional $149/month; Enterprise custom quote.
- **Separate voice-minute bundles:** 50/$25; 100/$45; 300/$110; 600/$160; 1,200/$250; 2,500/$475. The $0.19/minute large-bundle floor requires validation against actual voice/model/telephony configuration costs and must not subsidize premium configurations.
- **Setup:** $0 standard onboarding/setup target. Memberships include no voice minutes.
- **Prepayment:** 6 months = pay for 5; 12 months = pay for 10. Applies to membership only, not voice-minute bundles. No stacking with partner or promotional discounts unless explicitly stated in the written offer. Totals: Essential $195/$390; Growth $445/$890; Professional $745/$1,490 (6/12 months).
- **Minute Vault:** Purchased minutes accumulate without a cap and do not expire with time. They are service capacity, not cash or transferable value. Cancellation treatment remains an explicit order-term/release decision; do not infer it from the no-time-expiration promise.
- **Fair use:** Essential 30 minutes/month; Growth 90 minutes/month; Professional has broader fair-use scope and priority, but no fixed three-hour allowance is promised until capacity is validated; Enterprise is custom. Unused allowance resets monthly and does not roll over. Routine support, onboarding, maintenance and Star69AI-caused corrections are not chargeable custom work. Excess or out-of-scope work requires written scope, estimated engineering hours, deliverables, timeline, a separate quote and affirmative written approval before work begins. No universal public hourly rate is approved.
- **Usage:** No automatic top-up or automatic overage by default. Planned behavior at zero purchased minutes is a safe stop for new AI calls, followed by customer-directed purchase.
- **Optional services:** SMS, number rental, premium voice/model options, additional agents/knowledge bases, CRM integrations, outbound campaigns and custom automation remain separately disclosed and gated by actual provider costs, capability verification, margin and customer approval.
- **Release boundary:** These are announced target terms, not active checkout prices. Keep the current live pricing and legacy customer orders in force until billing, ledger, dashboard, legal terms, customer notices and migration tests are complete. No silent migration or reduction of legacy balances.

---


**Status:** Planning / founder pricing approval required  
**Prepared:** 2026-11-30  
**Scope:** Public pricing, checkout, Stripe billing, minute accounting, client dashboard, phone-number and agent controls, customer terms, SEO  
**Production status:** No production code, Stripe products, Cloudflare Worker, D1 data, phone numbers, subscriptions, or customer records changed by this planning document.

## Executive recommendation

Move Star69AI from bundled subscription plans to a transparent two-part model:

1. **Managed Service Membership** — recurring charge for Star69AI's ongoing configuration, monitoring, maintenance, support, and agreed service scope.
2. **Minute Bundles** — customer-selected usage capacity purchased separately, either as a one-time purchase or an explicitly opted-in recurring bundle.

Do not enable pay-as-you-go fallback by default. Any fallback must be a separately disclosed, explicitly authorized option with a customer-set spending cap. Default behavior when the minute balance is exhausted should be to stop accepting new AI calls safely, not to create an unapproved charge.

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

- Purchased bundle minutes roll over while the customer's membership is active and paid; there is no monthly expiration during eligible active service.
- Keep a transaction-level credit ledger, not just a mutable balance.
- Consume the oldest eligible paid bundle credits first (FIFO); identify promotional credits separately and disclose any different rules before award.
- Show current purchased balance, promotional balance, total available, purchases, usage, reversals and adjustments.
- A temporary pause must be distinguished from cancellation. If the customer pauses membership under an approved pause policy, preserve eligible balances during the pause and disclose any number-hosting charges separately.
- On effective cancellation/termination, unused minute credits are forfeited after a clear pre-confirmation disclosure, subject to applicable law and any mandatory refund rights. No cash redemption, resale or transfer.
- Never forfeit credits because of a provider outage, billing-sync failure or administrative error; correct the ledger and preserve the customer's service entitlement.
- Clearly distinguish service-use minutes from cash, monetary wallet credit, refunds or transferable value. Obtain legal review of the final structure and terms.

### Membership and bundle controls

- Membership: upgrade, downgrade, pause, resume and cancel online.
- Minute bundle: purchase once, opt into recurring renewal, change future recurring quantity, or turn renewal off.
- No recurring bundle renewal unless the customer affirmatively enables it.
- Display the next charge date and exact amount before confirmation.
- Membership pause stops membership renewal and new call answering under a clearly defined pause agreement. Preserve agent configuration and eligible minute balances during the agreed pause window. Any number-hosting/carrier charge continues only if the customer explicitly elects to retain the number and sees its price.
- Cancellation stops future membership and bundle renewals. Clearly warn that remaining minutes will be forfeited on the effective cancellation date, subject to applicable law. Already-incurred usage and explicitly retained third-party charges remain payable.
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

**Founder direction — 2026-11-30:** Publish the customer-first pricing philosophy early as a crawlable public explainer, before the longer billing implementation is complete. The explainer must clearly distinguish the planned membership + minute-bundle model from the current production offer, link to the current pricing page, and state that the new model is not yet available for purchase. Do not publish unapproved candidate prices or claim that the Minute Vault, no-default-overage behavior, online pause/cancel, agent controls or number controls are live. This early educational page is separate from publishing a new price catalog.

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
- Publish the new live price catalog and operational pricing terms only after product behavior and legal terms are live and verified. The early fair-pricing explainer may be published separately with its planned/not-yet-live disclosure and without unapproved price amounts.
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
- The public fair-pricing explainer was merged to `main` in PR #353; GitHub Pages deployment workflow run `46562583538` succeeded. Direct external HTTP/browser QA remains outstanding.
- Implementation is in isolated branch `feature/customer-controlled-membership-minute-vault-2026-12-01`; see `docs/implementation/customer-controlled-billing-technical-design.md`.
- Added migration `cloudflare/migrations/20261201_customer_controlled_billing_foundation.sql` and SQLite smoke tests. Migration is not applied. All catalog seeds are draft, hidden, and have no approved amounts or Stripe IDs.
- Read-only production audit found existing legacy billing/50%-rollover vault structures and active customer data. No existing customer is enrolled or changed.
- Stripe connected account is test mode; existing Starter/Growth/Pro products/prices remain the legacy catalog. No new Stripe products/prices created.
- Seconds-based metering is the technical direction; reconcile actual Retell invoice/event billing before finalizing customer terms.
- Current partner schedule remains 10% / 15% / 20%; new commission basis is membership revenue only. No rate changes activated.
- No Worker deployed, D1 migration applied, customer balance altered, live price activated or production billing behavior changed. PR review, CI, test-mode end-to-end tests and founder approval are required before deployment.


## Custom work, implementation services and add-on pricing framework — PROPOSED

**Policy objective:** Customers should not pay extra for ordinary service delivery, routine maintenance or reasonable small changes. Additional charges apply only to separately scoped work, extra capacity, third-party pass-through costs or ongoing optional services. Every charge must be disclosed and approved before work or recurring billing begins.

All prices below are **founder-review candidates**, not approved public prices, Stripe products or live entitlements. Validate labor capacity, actual vendor costs, tax treatment and contribution margin before publication.

### A. Included in every managed membership

Include the following as part of the defined monthly managed service, with the exact scope stated in each membership:

- Initial standard onboarding for one business/location and one receptionist workflow: intake, business profile, standard greeting, business hours, FAQ/knowledge setup from customer-supplied material, standard call routing, test calls and launch checklist.
- Routine maintenance of the configured receptionist and supported provider settings.
- Minor copy, greeting, business-hour, FAQ and routing adjustments within the existing approved workflow.
- Monitoring of service health and standard troubleshooting.
- Standard call summaries and the reporting expressly listed for that membership.
- Standard email support, with a published reasonable response target rather than an unconditional 24/7 promise.

**Fair-use boundary:** Do not charge for correcting Star69AI's own errors, fixing a defect, restoring a configuration Star69AI broke, applying routine security/provider compatibility updates, or making a small correction needed to keep the agreed service working. Do not use vague “fair use” wording to bill ordinary customer support.

### B. Fixed-price optional services

| Service | Candidate one-time price | Scope / boundary |
|---|---:|---|
| Additional business location onboarding | $149 | One additional location, one standard workflow, customer-supplied facts |
| Additional receptionist/department workflow | $99 | One additional standard call path/department under the same account |
| Simple custom call flow | $99 | One bounded flow, up to 5 decision steps, one revision |
| Advanced call flow | $249 | Multi-branch workflow, up to 15 decision steps, two revisions |
| Complex workflow design | From $499 | Multiple systems, complex routing or substantial exception handling; written quote |
| Knowledge-base cleanup/import | $99 | One supplied source set, up to 2 hours of structured cleanup |
| Larger knowledge-base build | From $199 | Multiple documents, normalization, deduplication or complex taxonomy; quote by scope |
| Standard CRM integration setup | From $299 | Only for a supported connector/API and defined fields/actions; confirm vendor capability first |
| Custom API integration | From $750 | Discovery, authentication, mapping, error handling and test plan; milestone quote |
| Data migration/import | From $149 | Structured CSV or agreed export, one mapping pass; custom migration quoted |
| Custom report/dashboard | From $199 | One agreed report and data definition; ongoing hosting/maintenance priced separately |
| Staff training session | $99 | One remote session up to 60 minutes |
| Additional training session | $79 | Remote session up to 60 minutes |
| Custom voice/persona design | From $149 | Voice selection, tone guide and bounded prompt/call-flow adjustments; voice licensing costs extra if applicable |
| Custom testing / acceptance test pack | From $149 | Documented scenarios and results for a separately scoped workflow |

For fixed-price work, define deliverables, assumptions, customer dependencies, number of revisions, delivery window and acceptance criteria. Anything outside scope requires a written change order.

### C. Hourly and project work

Use hourly billing only when scope genuinely cannot be priced reliably in advance:

- Standard technical configuration / consulting: **$95 per hour**, billed in 30-minute increments after a written estimate.
- Complex engineering / custom API work: **$125 per hour**, only after written approval.
- Urgent out-of-scope work requested with less than two business days' notice: quote a **25% rush premium** on the approved labor estimate; never apply it automatically.
- Minimum billable unit for approved hourly work: 30 minutes. Provide a not-to-exceed estimate and obtain approval before exceeding it.

Prefer fixed quotes for predictable work. Do not bill hourly for normal membership support or defects.

### D. Recurring optional service add-ons

| Add-on | Candidate recurring price | Billing and safeguards |
|---|---:|---|
| SMS enablement / management | $10 per account/month | Management fee only; message credits and carrier/provider fees are separate |
| Additional phone number administration | $5 per number/month plus verified carrier rental | Only if provider supports it; disclose pass-through cost separately |
| Additional location management | From $29 per location/month | In addition to one-time onboarding; define included call flows and support |
| Advanced analytics/reporting | $19 per account/month | Only if it creates incremental provider or service cost beyond included reporting |
| CRM integration maintenance | From $29 per integration/month | Only after integration is implemented and supported; excludes third-party SaaS fees |
| Priority support | $49 per account/month | Defined business-hour response target; no promise of 24/7 unless staffed |
| Additional managed workflow | $19 per workflow/month | Applies only to workflows beyond the membership's included count |
| Additional agent management | From $19 per agent/month | Provider/number usage charges separate; do not charge if agent count is already included |

Do not sell an add-on until its operational entitlement, provider capability, vendor cost, cancellation behavior and support owner are documented. Avoid charging both an additional-location fee and an additional-agent fee for the same capacity unless the customer sees and approves both distinct services.

### E. Usage-based add-ons and pass-through costs

- SMS: sell prepaid message/segment packs or a metered plan with explicit consent and a hard customer-set cap. Candidate packs for margin testing: 100 segments $3; 250 $6; 500 $10; 1,000 $18. These are not approved until actual Retell/Twilio/carrier fees, encoding, multipart segments, destination and registration charges are verified.
- Additional numbers, carrier registration, A2P/brand/campaign fees, toll-free verification, call forwarding, transfer legs, recording/transcription, outbound dialing and other provider-metered features: disclose actual applicable cost and any clearly stated Star69AI administration margin before activation.
- Third-party software subscriptions or paid API plans: customer either supplies/pays the vendor account directly, or approves a separately itemized pass-through charge. Never mark up a vendor charge invisibly.
- Usage is stopped or blocked at the customer's selected cap unless the customer has explicitly authorized another action.

Do not claim Retell's published unit price is the customer's full delivered cost. Validate account-specific plan fees, carrier costs, message segments and other charges from invoices before setting retail rates.

### F. Custom project workflow and payment terms

1. Customer selects “Request custom work” in the client console and describes the desired outcome.
2. Star69AI classifies it as included support, a fixed-price service, a recurring add-on, usage-based pass-through or custom project.
3. Provide a written scope: deliverables, exclusions, dependencies, estimated schedule, one-time price, recurring price if any, third-party charges, revision count and acceptance criteria.
4. Customer affirmatively approves the quote and any recurring payment authorization before work starts.
5. For projects over $500, candidate payment terms are 50% upfront and 50% on acceptance; for projects over $2,000, use milestone billing. Do not start unpaid custom work unless explicitly approved as a goodwill exception.
6. Scope changes require a change order and customer approval before extra work.
7. Provide a completion summary and record the approval, invoice, work status and entitlement changes in the customer account.
8. Recurring add-ons can be cancelled online; explain whether access continues through the paid period and whether any third-party contract remains.
9. No automatic renewal of one-time projects, no surprise overage, and no recurring add-on activation from a support request alone.

### G. Client console storefront and Stripe catalog requirements

- Create Stripe Products/Prices only after founder approves the catalog and tax treatment. Use distinct products for membership tiers, minute bundles, recurring add-ons, one-time fixed-price services, and custom quotes where appropriate.
- Do not create a Stripe Product for each arbitrary hourly estimate. Use an approved quote/invoice or one-time price flow with a clear description.
- Each catalog entry must have stable internal SKU, product type, currency, amount, interval (if recurring), tax behavior, entitlement key, provider-cost mapping, active/inactive status and version.
- Client console should show “Included,” “Optional add-on,” “One-time service,” “Usage-based” and “Custom quote” distinctly.
- Customers can purchase eligible catalog items directly; custom work begins only after quote approval.
- Stripe webhook confirmation, not browser state, grants paid entitlements. D1 records invoice/payment IDs and immutable entitlement/usage events.
- The console must show current add-ons, price, renewal date, usage/cap, cancellation control and invoices.
- Do not expose internal provider wholesale prices or secrets; show customers the final price and any clearly identified pass-through charge.
- Admins can create a quote from approved price-book items, add scoped line items, set milestones and send it for customer approval. Custom quote approval must be auditable.

### H. Pricing guardrails and review

- Maintain a target contribution margin per add-on and project after provider cost, carrier charges, payment fees, support labor and expected rework. Founder/finance must approve the margin floor.
- Review actual cost quarterly and whenever Retell, Twilio or another provider changes rates.
- Never price an add-on solely by copying a competitor's retail price or a vendor's headline unit price.
- If a service's cost cannot be measured, sell it as a quote with an explicit ceiling or do not offer it yet.
- No add-on or custom service is live until the matching Stripe catalog entry (where applicable), Worker entitlement, D1 record, console UI, cancellation path, receipts and tests exist.

## Updated commercial policy decisions to carry through implementation

- Standard onboarding: $0, limited to the documented standard onboarding scope in the selected membership.
- Custom onboarding, integrations, additional locations, complex workflows and work beyond the defined included scope: separately quoted using this price book.
- No mandatory setup fee for standard customers. Do not silently add a setup fee at checkout.
- Minute credits: non-cash, non-transferable and non-resalable; unused purchased credits roll over only while membership is active and paid, and are forfeited on effective cancellation after clear disclosure, subject to applicable law.
- One-time minute bundle purchases are available. Recurring bundles, add-ons and usage-based billing require explicit opt-in.
- Do not automatically charge for overages, SMS or other usage beyond the customer's chosen cap.
- Any changes to this policy require an updated price book, checkout disclosure, terms, Stripe catalog and client console before publication.
