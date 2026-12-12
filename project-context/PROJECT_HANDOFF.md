# CURRENT COMMERCIAL SOURCE OF TRUTH — 2026-12-12 — FOUNDER CONFIRMED
**This section supersedes every older conflicting price, setup-fee, processor, number-inclusion, overage, minute-expiry, top-up-price, refund, margin, and invoice instruction below. Do not revive historical PayPal-only instructions, Minute Vault pricing, fixed $0.33 top-ups, bonus minutes, or obsolete setup-fee amounts.**

## Memberships
- Apollo · Launch: **$69/month**, includes **200 voice minutes**.
- Solaris · Growth: **$99/month**, includes **400 voice minutes**.
- Orion · Scale: **$269/month**, includes **1,200 voice minutes**.
- Olympus · Enterprise: **$369/month**, includes **2,000 voice minutes**.
- **$69.69 one-time setup fee** for each new customer, charged once and not repeated on monthly renewals. Standard onboarding and initial configuration are included. Begin bespoke configuration only after the first membership payment is successful. Checkout remains fail-closed until Stripe setup-fee collection and subscription lifecycle are proven in isolated staging.
- **One standard business phone number is included** with every paid membership. The first standard number is not billed as a separate customer telecom line item. Record its real provider cost internally and include it in membership profitability. Additional numbers and premium/ported-number fees require disclosure and customer approval; bill eligible additional-number provider cost plus 15%.
- Included monthly minutes reset at each paid membership renewal and do not roll over. Purchased extra minutes never expire, are priced at the customer's current membership effective per-minute rate, and may be refunded on account closure. Consume current-period included minutes first, then purchased minutes.
- Apollo and Solaris include their defined core managed-receptionist scope only. Optional premium features, additional integrations/workflows and bespoke/custom development outside each tier allowance are separately scoped and quoted; no add-on or custom-work charge is incurred until the customer approves the written price and scope.
- Purchased extra minutes are any positive whole-minute quantity priced at the customer's current membership effective rate (monthly membership price divided by included monthly minutes). Purchased minutes never expire; no bonus minutes apply. Unused paid balances may be refunded on account closure. The 5,000-minute total commitment ceiling remains.

## Telecommunications billing and customer consent
- Star69AI records provider costs per customer, call, and assigned phone number. Cost categories include Retell voice infrastructure/platform, model usage, telephony/carrier charges, number rental, and other attributable provider fees.
- Apply a **15% markup** to every additional provider cost attributable to a customer, affirmatively authorised, and not already covered by the membership, regardless of provider billing unit. Formula: `customer charge = verified provider cost × 1.15`. This is a 15% markup, not a 15% gross margin.
- Provider estimates are not final billable actuals. Reconcile provider-confirmed costs before creating the final usage invoice item. Preserve source event IDs, cost evidence, calculation, and Stripe invoice references for audit.
- Costs associated with the one included standard number and included minutes are covered by the membership and must never be charged a second time. They remain visible in internal profitability reporting.
- **Manual top-up is the default.** If included and purchased minutes are exhausted, do not authorize additional metered calls unless the customer has opted into automatic overage. Use the customer's configured fallback (forwarding/voicemail/other approved route).
- Automatic overage is optional and requires affirmative, recorded consent plus a customer-set monthly spending cap. Bill eligible post-allowance actual provider costs plus 15%, never exceed the authorized cap, and stop/switch to fallback at the cap.
- Stripe is the approved customer billing processor. The invoice must clearly separate **Managed AI Receptionist Service** from **Voice & Telecommunications**. Any component split of the four fixed membership prices must sum exactly to the advertised membership total and be based on founder-approved allocations; do not invent component amounts or claim a component is actual provider cost.
- No checkout, overage, or usage invoicing launch gate may be enabled until staging acceptance tests prove subscription lifecycle, invoice itemization, call cost reconciliation, duplicate-event protection, consent/cap enforcement, number assignment, fallback, refunds/credits, and tenant isolation.
- Billing is customer-initiated/authorized only. No live charges, production D1 migrations, or production billing gate changes are included in this feature branch.

## Founder-approved provider-cost selection rule — 2026-12-11
- **Fixed base, variable options:** the four membership prices remain fixed. Customers may choose supported optional provider capabilities and their bill changes according to the provider costs they authorise and actually incur.
- **Universal 15% markup:** every incremental customer-attributable provider cost that is separately billable and not already covered by membership is charged at provider-confirmed cost × 1.15. This applies across native units: per minute, call, message, number, knowledge base, concurrency slot, monthly fee, or another provider-defined unit. It is a 15% markup, not a 15% gross margin.
- **No double billing:** costs for included minutes, the included standard number, and other explicit membership entitlements are absorbed by the fixed membership and remain internal profitability costs. Do not create a second customer charge for them.
- **Customer choice and transparency:** before enabling an option, show what it does, provider cost/rate, billing unit, 15% markup, resulting customer rate, recurring commitments, estimate assumptions and spending limits. Capture affirmative consent, effective date, rate version and any per-feature/aggregate cap. Do not silently enable paid capabilities.
- **Actuals and audit:** estimates are not final billable costs. Reconcile provider-confirmed actuals, retain immutable source evidence, calculate the markup exactly once, deduplicate retries, and create idempotent Stripe invoice items. Keep provider cost distinct from customer receivable.
- **Rate changes:** keep a versioned provider catalogue with source and last-verified time. Notify affected customers and obtain renewed approval before a materially higher recurring commitment or any increase beyond the customer's authorised rate/spending limit.
- **Retell-specific:** discover the available model, voice, telephony, knowledge, quality, safety, outbound, concurrency and other options that Star69AI can safely provision and meter. Retell prices and units are dynamic; verify current official rates and actual workspace billing. Do not treat shared workspace concurrency as a customer-dedicated resource unless reserved and measured.
- **Source of truth:** [Provider-Cost Pass-Through and Customer Controls](../docs/PROVIDER_COST_PASS_THROUGH_AND_CUSTOMER_CONTROLS.md). This is the approved target rule; it does not claim that customer controls, all cost mappings, reconciliation or automated billing are implemented/live.
- **Implementation sequence:** read-only integration inventory → provider catalogue/rate snapshots → tenant-scoped customer selections and consent → unit-aware usage ledger → customer portal controls/estimates → idempotent Stripe invoice items → signed staging end-to-end tests → founder approval before production migration, billing activation or deployment.
- Do not invent fixed managed-service/telecommunications allocations inside membership prices. Keep membership, optional provider services and eligible voice/telecommunications charges transparently itemised according to verified accounting and approved customer terms.

## Managed service scope by membership
- Apollo: one configured receptionist, knowledge base, caller/lead capture, summaries/transcripts, email lead notifications, business-hours handling, basic analytics, launch testing, routine health monitoring, human review of flagged issues, standard support.
- Solaris: Apollo plus one CRM integration, one calendar integration, appointment booking, lead qualification, up to two custom workflows, enhanced reporting, quarterly human optimization, priority support.
- Orion: Solaris plus up to three integrations total, two receptionist configurations, up to five workflows, multi-location/department routing, advanced qualification, supported API/webhook workflows, weekly summaries, monthly optimization, priority implementation/support.
- Olympus: Orion plus up to six integrations total, five receptionist configurations, custom CRM synchronization, custom API-connected workflows subject to technical assessment, advanced orchestration, tailored KPI reporting, dedicated implementation planning, monthly strategy, named account contact, priority incident handling.
- Human-in-the-loop means Star69AI configures approved call flows, tests representative conversations before launch, monitors available health signals, reviews reported/flagged exceptions, and applies agreed improvements within scope. It does not mean a live human answers every call or that a 24/7 staffed desk is included.
- Do not publish guaranteed response times or uptime until monitoring, staffing, escalation, incident tracking, and service-credit processes are implemented and verified.

## 2026-12-11 billing continuation update
- Draft PR #524, branch `billing/finish-catalog-and-reconciliation-2026-12-11`, targets the #522 integrated billing branch. It carries the corrected tenant-scoped reconciliation test from #523 and must not be merged until the remaining billing acceptance work is complete.
- The Worker now recognizes the four commercial entitlements: Apollo `apollo` (200 minutes), Solaris `starter` (400), Atlas `growth` (1,000), and Olympus `pro` (2,000). The admin plan filter displays the same four names.
- New additive migration `cloudflare/migrations/20261211_four_membership_catalog_alignment.sql` and regression test `tests/four-membership-billing-catalog.test.py` were added. The migration was applied only to isolated staging D1 `star69ai-staging-paypal-20261209` (database ID `cf4d4c73-9ca8-4db5-8374-0ad954be0e2b`). Staging now contains all four catalog rows at the founder-confirmed amounts/minutes; all four remain `draft` and non-public, with verified Stripe test-mode product/price IDs populated. The migration intentionally seeds null IDs on a fresh environment so historical/live IDs are never imported. No staging checkout is purchasable.
- GitHub Actions on PR #524 passed 12/12 checks at code head `5ede25a11c10a631c8ba692075087823063286af`. The dedicated four-membership catalog test verifies existing Stripe IDs are preserved when present and fresh catalogs seed draft-only rows without importing historical/live Stripe IDs.
- Post-review correction on 2026-12-11: the original alignment migration updated the three existing membership rows' prices/minutes but did not force their existing `status` and `is_public` values to draft/hidden. The migration now explicitly sets `status='draft', is_public=0` for Solaris, Atlas and Olympus as well as keeping Apollo draft-only. The catalog regression test now asserts all four rows are draft/non-public while preserving existing Stripe product/price IDs. GitHub Actions passed 12/12 checks on corrected head `13027000b40b4318c4746a6abac5d414939e33cc`. Staging D1 was independently queried read-only and currently confirms all four rows are `draft`, `is_public=0`, with the expected Stripe test-mode IDs. This does not validate signed webhook delivery or live Worker billing.
- Stripe test-mode catalog objects were created and verified for the isolated staging account `acct_1UNIUvHY3UnchZwd`; all four Stripe products are active **in test mode only**, and all four D1 catalog rows remain draft/non-public. IDs: Apollo product `prod_Vn3OacfmNJdKTI`, price `price_1UlTI9HY3UnchZwd8olxuHm6`; Solaris product `prod_Vn3PNmFsvHtffr`, price `price_1UlTIGHY3UnchZwdZRVHfeRH`; Atlas product `prod_Vn3PRT2nlKIWUF`, price `price_1UlTIIHY3UnchZwdib7dUI1K`; Olympus product `prod_Vn3PR7UK1GjKV5`, price `price_1UlTIJHY3UnchZwdkz0xuvhp`. Each price was retrieved and verified as USD, monthly, interval count 1, and the exact approved amount. No live-mode objects were created.
- Root cause investigation found the staging Worker `workers.dev` subdomain was disabled even though the Stripe endpoint targeted that host. Enabled the staging Worker subdomain (`avr-platform-api-staging.hisjarman.workers.dev`) with preview URLs still disabled, and enabled 100% staging Worker observability/log persistence. These settings apply only to staging.
- Created a replacement Stripe **test-mode** webhook endpoint `we_1UlTRjHY3UnchZwdQ1cBnHSg` pointing to the staging Worker with 34 billing lifecycle events (the previous endpoint `we_1UlHcNHY3UnchZwdHLt09LJ7` had only 18). The new endpoint's signing secret is write-only and has not yet been synchronized to Cloudflare's `STRIPE_WEBHOOK_SECRET`; both endpoints are currently enabled while this is resolved. Do not remove the old endpoint until the replacement receives a signed event and staging D1 records it.
- A test-only Stripe webhook probe was also created: test customer `cus_Vn3RTlP29rqH7e`, draft zero-value invoice `in_1UlTKUHY3UnchZwdqSOpU3mZ`, event `evt_1UlTKVHY3UnchZwdIcWkoalV` (`invoice.created`). The test webhook endpoint is enabled and points to the staging Worker, and the Worker has a `STRIPE_WEBHOOK_SECRET` binding, but the event still reports `pending_webhooks=1`; staging D1 `avr_webhook_events` contains no Stripe event. Therefore **signed webhook acceptance has not passed**. Do not enable staging checkout until endpoint delivery/signature verification is diagnosed and a real event is present in D1.
- No production D1 migration, Worker deployment, checkout activation, customer charge, or merge was performed.
- Still required before billing can be called complete: diagnose the failed signed webhook delivery and prove Stripe events are accepted into staging D1; activate the test catalog only after the staging checkout and entitlement acceptance tests pass; run signed Stripe and Retell events through the actual staging Worker; verify included-minute then purchased-minute debits, transfer final-cost selection, duplicate handling, failure/retry, invoice lifecycle, additional-number invoice items, tenant isolation, and configured fallback; implement and test customer-authored overage consent/cap and provider-cost invoice allocation; approve exact managed-service versus voice/telecommunications invoice allocations for each membership before displaying a split. Do not invent allocation values or use historical live Stripe IDs in staging.

## Implementation status
- Integrated review branch: `billing/retell-cost-integrated-2026-12-10` (based on the Retell reconciliation runtime branch and merged production commit `fc1cab263d42fd77b6b92ac2d8b24d9447033415`).
- Additive D1 migration `cloudflare/migrations/20261210_telecom_cost_ledger_and_consent.sql` creates per-customer phone-number inventory, append-only provider-cost events, overage consent/spending caps, and auditable Stripe telecom invoice batches.
- This branch adds Retell `call_ended` cost ingestion: it retrieves the canonical call through `GET /v2/get-call/{call_id}`, reads `call_cost.combined_cost` in cents, and writes one idempotent append-only ledger event. It stores operational cost metadata only (no transcript/recording content). Missing final costs return a retryable 503. All ingested call costs remain internal/non-billable (`customer_billable=0`) until allowance, paid-bundle, and consent allocation logic is implemented and tested.
- Added `cloudflare/migrations/20261210_phone_number_included_allocation.sql` and `20261210_phone_number_customer_price.sql`. The admin number-order flow identifies the first standard local number as included, records its verified Retell monthly cost internally, and calculates each additional or toll-free number at provider cost + 15%. The approved customer price is frozen in number inventory before activation; the customer portal displays the final price, not internal provider cost.
- Added Stripe `invoice.created` handling for active customer-controlled subscriptions. On a draft renewal invoice, the Worker records every active Retell number's monthly provider cost; the included standard number is internal/non-billable, while additional numbers receive a separate Stripe invoice item at the frozen, customer-approved provider-cost-plus-15% price, beginning on the next full membership billing cycle after activation (no partial-cycle rental charge). Invoice batches are idempotent and marked paid/void from later Stripe events. Stripe webhook processing errors return retryable 503 responses.
- The telecom ledger migration, phone-number-order base migration, included-number allocation migration, and approved customer-price migration have been applied only to isolated staging D1 `star69ai-staging-paypal-20261209`. No production D1 migration was applied.
- The integrated follow-on adds `cloudflare/telecom-cost-ledger.mjs` for fractional-cent normalisation, transfer-aware webhook event keys, and 15% arithmetic. Worker snapshots for `call_ended`, `call_analyzed`, and `transfer_ended` are opt-in through `TELECOM_COST_CAPTURE_ENABLED=true`; they are internal evidence only and do not create invoices or customer charges.
- Because the original telecom ledger migration was already applied in isolated staging, call-cost snapshots use a **separate additive migration**: `cloudflare/migrations/20261210_telecom_call_cost_snapshots.sql`. This migration has now been applied only to isolated staging D1 `star69ai-staging-paypal-20261209`; no production migration was applied.
- CI includes the original canonical `GET /v2/get-call/{call_id}` cost-ledger regression, fractional-cent/transfer snapshot unit tests, and SQLite tests for the new snapshot migration. These GitHub Actions checks and CodeQL passed on the integrated implementation. Keep `TELECOM_COST_CAPTURE_ENABLED` unset until signed staging webhook/tenant-isolation tests pass.
- Remaining: Retell's public create/list phone-number API responses do not expose a monthly rental price. Retell's public pricing page currently lists Retell-provisioned phone numbers at $2.00/month; the admin form pre-fills 200 cents for US Retell numbers, but the admin must verify that amount against the account's actual Retell billing before activation. Once verified and customer-approved, the recurring additional-number invoice item is automated at $2.30/month (provider cost + 15%) for the standard $2.00 rate. Imported/custom numbers and other regions require their own verified rate. Cloudflare staging Clerk configuration is now present: Pages Preview has `STAGING_CLERK_FRONTEND_API` and `STAGING_CLERK_PUBLISHABLE_KEY`; the Worker already had a `CLERK_ISSUER` plain-text binding matching the staging Clerk issuer. The Worker `CLERK_ISSUER` and `STAGING_CLERK_FRONTEND_API` bindings now use the full HTTPS issuer URL. The required Worker secret names `CLERK_SECRET_KEY`, `RETELL_API_KEY`, `STRIPE_SECRET_KEY`, and `STRIPE_WEBHOOK_SECRET` are present (values were not read). The isolated Pages Preview build succeeded at `https://efad2fa5.star69ai-staging.pages.dev` (deployment `efad2fa5-56b0-4980-bb94-70e108642303`). Call-level provider costs are captured internally but not yet allocated to post-allowance overage; customer-billable call allocation, automatic overage/spending-cap enforcement, and the split of the base membership subscription into managed-service and telecom recurring line items are not implemented. Production billing gates remain disabled and no live charge is created by this branch.
- Membership component price allocations remain unapproved. The earlier illustrative split ($22/$27, $47/$52, $122/$127, $247/$252) is not approved and must not be implemented as fact.
- Staging verification: integrated Worker deployed to `avr-platform-api-staging` at 100% traffic (version `8d0b5ffb-4725-498d-a0d3-7fbe50fdb700`); isolated Pages Preview build/deploy passed; the snapshots table, indexes and append-only triggers exist in staging D1. `STAR69AI_ENV=staging`, `PAYPAL_MODE=sandbox`, staging D1 binding verified, customer billing and Stripe live checkout disabled, Retell live calls disabled, and `TELECOM_COST_CAPTURE_ENABLED` remains off. Remaining acceptance tests: signed Stripe/Retell webhook fixtures, transfer lifecycle, retry/idempotency, and tenant isolation. Keep billing launch gates disabled until all required tests pass.

Pricing model version: `2026-12-10.1`.

---

# Staging Pages deployment and credential gate — 2026-12-09

- Cloudflare Pages project `star69ai-staging` is now configured with build command `node scripts/build-staging-site.mjs`, output `dist`, preview branch allowlist `staging`, and production deployments disabled. Preview builds use only `https://avr-platform-api-staging.hisjarman.workers.dev` for the API.
- Created Git branch `staging` from the current merged main commit `8fe214c9627e4d3a1c04e07c7ff10a364299eeef`; Pages received preview deployment `2e348ec2-e52b-4864-872d-630103c55ce0` and correctly blocked publication at the build guard because `STAGING_CLERK_FRONTEND_API` is not configured. No unisolated frontend was published.
- Copied the non-secret Sandbox PayPal Client ID and Sandbox Webhook ID from the production Worker's Sandbox bindings to `avr-platform-api-staging`. The Sandbox Client Secret cannot be read back from Cloudflare and must be entered directly as a Worker secret. No PayPal Live credentials were copied.
- Remaining credentials to add directly in Cloudflare: Worker secrets `PAYPAL_SANDBOX_CLIENT_SECRET`, `CLERK_SECRET_KEY`; Worker plain-text variable `CLERK_ISSUER` set to the Clerk development issuer host; Pages Preview variables `STAGING_CLERK_FRONTEND_API` (the isolated Clerk `*.clerk.accounts.dev` frontend host) and `STAGING_CLERK_PUBLISHABLE_KEY` (`pk_test_...`). Do not use production Clerk credentials.
- After those values are configured, retry the staging Pages build and test Clerk sign-in, PayPal Sandbox OAuth, webhook signature verification, and tenant isolation. Membership checkout remains disabled because recurring PayPal subscription lifecycle implementation and schema reconciliation are not yet complete.
- Staging D1 `star69ai-staging-paypal-20261209` is isolated and has 83 schema objects loaded. It is a compatibility snapshot containing legacy Stripe-named columns/check constraints; do not treat it as the final PayPal-native billing schema or seed active catalog rows until that migration is completed.

---

# Isolated PayPal Sandbox staging — 2026-12-09 — Worker deployed

- Deployed current `main` Worker source to the isolated Cloudflare Worker `avr-platform-api-staging` at `https://avr-platform-api-staging.hisjarman.workers.dev`.
- Created fresh D1 database `star69ai-staging-paypal-20261209` (`cf4d4c73-9ca8-4db5-8374-0ad954be0e2b`) and loaded the 83-object staging schema snapshot. The prior `star69ai-staging` D1 database (`8d360443-2052-459c-b12c-62e5998ba51f`) was preserved; it contains six legacy catalog rows and was not modified.
- Worker bindings are isolated: `STAR69AI_ENV=staging`, `PAYPAL_MODE=sandbox`, only the new staging D1 binding, allowed origin `https://star69ai-staging.pages.dev`; customer billing gates, Stripe checkout, and live Retell are disabled. No production credentials, production D1, or live payment bindings were copied.
- Cloudflare confirms Worker deployment `8b82720c-f409-4141-814a-bbbffbbe6b5a`, active version `24acdbf5-46f0-4491-aa3c-e58f850ba817`, 100% traffic.
- PayPal Sandbox secrets are not readable from the production Worker and have not been copied. Add `PAYPAL_SANDBOX_CLIENT_ID`, `PAYPAL_SANDBOX_CLIENT_SECRET`, and `PAYPAL_SANDBOX_WEBHOOK_ID` to the staging Worker only. Add isolated Clerk development issuer/secret and test publishable key before frontend auth testing. Do not copy production Clerk or PayPal Live credentials.
- The Pages project `star69ai-staging` currently has preview deployments disabled (`preview_deployment_setting=none`) and no `staging` Git branch exists. Its latest deployment was skipped, not published. Configure the staging build command and isolated Clerk test environment before enabling the staging branch deployment.
- The schema snapshot remains a compatibility schema with legacy Stripe-named columns/check constraints. No membership catalog rows were seeded, and no billing checkout was enabled. Replace/reconcile those schema constraints as part of PayPal recurring billing implementation before attempting payment lifecycle tests.
- No production Worker, production D1, production Pages project, customer payment, phone number, Retell agent, or live routing was modified.

---

# CURRENT COMMERCIAL SOURCE OF TRUTH — 2026-12-09 — OVERRIDES ALL HISTORICAL NOTES BELOW

**This section is authoritative. Every older price, plan name, bundle, expiry rule, processor direction, catalog mapping or payment instruction later in this handoff is historical only and must not be reused as a current requirement.**

- One-time setup fee: **$69.69**, charged once per new customer.
- **Voyager · Demo:** $0/month; 30 minutes of online live-agent demonstration time each month; no business phone number, no production business calls and no payment method. Demo minutes reset monthly; unused minutes expire and do not roll over.
- **First phone number:** one standard business phone number is included at no additional Star69AI charge with every paid membership (Apollo, Solaris, Atlas and Olympus). Additional numbers are provider cost +15%; disclose any separately metered carrier/porting/premium-number charges before approval.
- **Published managed-service benefits:** Apollo includes one configured receptionist, knowledge base, caller/lead capture, summaries/transcripts, email lead notifications, business-hours handling, basic analytics, launch testing, routine health monitoring, human review of flagged issues and standard support. Solaris adds one CRM integration, one calendar integration, appointment booking, lead qualification, up to two custom workflows, enhanced reporting, quarterly human optimization and priority support. Atlas adds up to three integrations total, two receptionist configurations, up to five workflows, multi-location/department routing, advanced qualification, supported API/webhook workflows, weekly summaries, monthly optimization and priority implementation/support. Olympus adds up to six integrations total, five receptionist configurations, custom CRM synchronization, custom API-connected workflows subject to technical assessment, advanced orchestration, tailored KPI reporting, dedicated implementation planning, monthly strategy, named account contact and priority incident handling.
- **Human oversight boundary:** Star69AI configures approved call flows, tests representative conversations before launch, monitors available service-health signals, reviews reported/flagged exceptions and applies agreed improvements within plan scope. Human oversight is not a promise that a live human answers every call or that a 24/7 staffed response desk is included. Do not publish guaranteed response times or uptime unless separately approved and operationally supported.
- Apollo · Launch: **$49/month**, 200 included voice minutes per monthly billing period. Built for solo operators and new businesses.
- Solaris · Growth: **$99/month**, 400 included voice minutes per monthly billing period. Designed for steady, expanding teams.
- Atlas · Scale: **$249/month**, 1,000 included voice minutes per monthly billing period. Engineered for high-volume operations and busy crews.
- Olympus · Enterprise: **$499/month**, 2,000 included voice minutes per monthly billing period. Tailored for multi-location businesses, custom workflows and priority support.
- Historical note superseded 2026-12-11: Apollo was revised to $69/month; Atlas to $269/month; Olympus to $369/month. Current source of truth is the opening commercial section and the latest founder-approved price revision below.
- Minute Vault purchases: **any positive whole-minute quantity**, priced at **$0.33 per base minute**. No fixed minute packages.
- Bonus: one purchase of **600 or more base minutes** earns **10% additional minutes**. Bonus minutes count toward the cap.
- Expiration: included monthly minutes reset at renewal and do not roll over. Purchased and bonus minutes **never expire**. Consume included minutes first, then purchased minutes.
- Hard ceiling: **5,000 total committed minutes per customer**, counting included, purchased, bonus, reserved, disputed, pending-checkout and pending-auto-top-up minutes. Check capacity before payment; do not partially grant a monthly allowance if the full grant would breach the cap.
- Payments: **PayPal only**. Stripe is not an approved processor or fallback for new customer payments. PayPal recurring subscriptions, verified webhook reconciliation, one-time captures, cancellation/refund handling and saved-payment authorization must all pass acceptance tests before customer checkout is enabled.
- Production D1 catalog was reconciled on 2026-12-08 for the prior three-plan model. The new Apollo catalog entry and all renamed plan-to-price/entitlement mappings still require backend reconciliation and acceptance testing. Do not enable checkout or claim billing readiness until production D1, Worker mappings, PayPal subscription plans and webhook reconciliation match these four memberships.
- Public-page changes must not be mistaken for a completed billing migration. Checkout remains closed until all PayPal lifecycle and catalog acceptance tests pass.
- Current pricing model version: `2026-12-09.1`. Update this section first whenever the founder explicitly changes pricing. Do not derive new pricing requirements from older notes below.
---

# AI assistant acceptance audit — 2026-12-08 — MERGED / PRODUCTION DEPLOYED

- PR #497 merged to `main` as `25162b30cf6e479acfd277eabfcb2e372d9f2685`. All required PR checks passed, including Star Crew AI validation, Cloudflare Pages static validation, admin console validation, staging isolation, billing regression checks and CodeQL.
- Production Cloudflare Worker `avr-platform-api` deployed successfully. Latest deployment `ba5a3cd9-1dfe-4287-9428-4cc7d9c16da1`, version `d2973fcf-d579-41a0-baa2-869125c5e4d4`, 100% traffic. The deployment includes the four-role Crew inference wrapper and two admin-only health endpoints.
- Cloudflare Pages `star69ai-web` production deployment `21d12231-a1a7-464b-8427-184a0ad70cc2` is active for merge commit `25162b30cf6e479acfd277eabfcb2e372d9f2685`; custom domains `star69ai.com` and `www.star69ai.com` remain attached.
- Crew AI now defaults to tested `@cf/ibm-granite/granite-4.0-h-micro` and automatically falls back to `@cf/meta/llama-3.3-70b-instruct-fp8-fast` on inference errors or empty final responses. Direct provider tests returned final responses for Eli, Dex, Guardian and Relay (4/4); Llama fallback also returned a valid response. GLM 4.7 Flash returned one empty final response in four tests, which motivated the fallback change.
- The nine current public demo profiles (roofing, plumbing, HVAC, pest control, locksmith, appliance repair, towing, moving, junk removal) are active in production D1 and have stored Retell read-back snapshots showing published status, configured voice and `retell-llm` response engine as of 2026-12-02. The newly deployed Command Center action `Run AI acceptance audit` performs fresh, read-only Retell `get-agent` checks for all nine and four live Workers AI role checks. The audit has not yet been run through a signed-in administrator session; do not claim fresh provider verification until its result is recorded.
- Production D1 Dental demo retirement migration was applied successfully: `dental.active=0`. The Retell resource and historical records were retained. No live demo calls were created during this audit.
- To complete the final authenticated check, sign in to `/admin/`, open Agents & numbers, and select `Run AI acceptance audit`. Record the four Crew results and nine Retell results here. The public demo call path still needs an actual browser/microphone conversation test; read-only provider health is not a substitute for a live voice call.
- Billing remains a separate launch blocker: the production billing gate must remain closed until the production catalog is reconciled with approved prices and the full payment/provider acceptance tests pass.

---

# 5,000-minute customer balance ceiling — deployed 2026-12-08

- Founder approved a hard maximum of **5,000 total committed minutes per client**. Count purchased Minute Vault minutes, 10% bonus minutes, current monthly included minutes, reserved call minutes, disputed minutes, pending checkouts and pending automatic top-ups. The 10% bonus is included in the cap (600 base minutes reserves 660).
- Custom purchases may be any positive whole-minute quantity that fits the customer's remaining capacity; there is no separate 10,000-minute transaction cap. Reject over-cap purchases before creating payment. D1 triggers provide the concurrency-safe final enforcement layer.
- Monthly included-minute grants must not push a client over the ceiling. If the database cap prevents a full included grant, no partial credit is issued; the Worker logs the blocked grant for review.
- Implementation merged in PR #495, commit `151797e4255a8d476548afd51606de340408b23b`.
- Production D1 migration `cloudflare/migrations/20261208_customer_minute_balance_cap_5000.sql` was applied successfully. Verified the commitment view and all eight insert/update enforcement triggers exist.
- Production Worker `avr-platform-api` deployed from the merged commit. GitHub Actions deployment run `48164054794` succeeded; Worker settings report the merged commit annotation. Existing secret/plain-text/AI/D1/rate-limit bindings were preserved.
- Cloudflare Pages build/deployment run `48164052942` succeeded for the same commit, including client-dashboard cap guidance.
- Pre-migration production audit found 1 customer record, 0 minute-balance rows, 0 active memberships, 0 pending checkouts and 0 pending auto-top-ups. No existing customer balances were modified.
- Superseded: purchased and bonus minutes do not expire under the 2026-12-08 pricing model.

---


# Client billing visibility and consent controls — 2026-12-08 — implementation update

- Current main has customer-controlled billing guarded by two independent Worker flags. Read-only inspection of the deployed Worker settings found `CUSTOMER_CONTROLLED_BILLING_ENABLED=true` but no `CUSTOMER_CONTROLLED_BILLING_LAUNCH_APPROVED` variable. Therefore the Worker correctly returns billing unavailable and refuses checkout. The second gate is intentionally not enabled by this UI change.
- Client dashboard now presents a clear billing activation state, explains that checkout is locked, preserves legacy-agreement support guidance, and hides minute purchases/automatic top-up controls while billing is gated. No payment can be initiated from this fallback state.
- Consent checkboxes are now presented as full-width, clearly selected/focused option cards with larger native controls and keyboard-visible focus. They remain checkboxes (not radio buttons) because each represents a separate affirmative consent.
- Production D1 catalog was reconciled on 2026-12-08: all fixed minute-bundle rows are retired/hidden and their amount_cents and Stripe product/price IDs are cleared. Only custom_minutes remains active/public at $0.33 per base minute. Any whole-minute quantity is allowed; 600+ receives 10% bonus. Purchased and bonus minutes never expire. No fixed bundle price schedule is authoritative.
- The Worker, D1 catalog, payment credentials, production billing flags and customer records were not changed. Do not enable the second billing launch flag until the independent launch checklist's provider acceptance tests, catalog verification, webhook/replay/refund/cancellation/renewal tests, and customer/admin acceptance checks are evidenced.
- Branch: `fix/client-billing-gate-and-consent-ui-2026-12-08`. Source changes require CI, CodeQL, merge, Pages deployment and live visual verification.

# Client dashboard preview and billing UI — 2026-12-08 — merged and deployed

- Branch: `fix/client-dashboard-preview-billing-ui-2026-12-08`. The client portal now offers an unauthenticated, clearly labelled interactive sample dashboard so visitors can explore Overview, Receptionist, Call activity and Billing without a linked customer workspace. All preview data is fictional; preview controls cannot submit payments or mutate accounts.
- Removed the redundant top-header Mission Control button; the sidebar remains the single dashboard home navigation control.
- Improved billing panel typography, responsive metric grids, wrapping and form layout. Customer guidance now states included minutes reset at renewal and purchased Minute Vault minutes never expire. The live catalog supports custom-quantity purchases at $0.33/base minute; fixed package choices are retired.
- PR #490 was merged to main as `5c515c14fca339d9992abe426f2dfb045ba07bf0`; Pages build/deployment run `48108548866` completed successfully. The authenticated customer workspace still requires a linked customer account; the preview is for exploration, not a replacement for account provisioning. This UI release did not change production D1, billing provider settings, secrets, customer records, Retell resources or payments.

---

# Star Crew role-based AI assistants — 2026-12-08 — merged and deployed

- Founder approved production deployment after CI and CodeQL. PR #488 merged to `main` as `1bc57ea18130f31d5d5b00aac0752d2c5ab897b9`.
- Cloudflare Worker `avr-platform-api` was first deployed as version 146 for PR #488, then hardened and redeployed as **version 147** from PR #489 merge commit `b8b894ad8618f83fb81ca82ecbefc4113ad7bf55`. Cloudflare reports version 147 at 100% production traffic. The existing `AI` Workers AI, `DB` D1 and `PUBLIC_WRITE_LIMITER` bindings were verified on version 147, along with existing Clerk, Retell, payment and email bindings.
- Cloudflare Pages production build/deployment succeeded for the same merge commit. Dashboard UI and Worker endpoint are published.
- Assistant-specific source/safety validation passed on PR #488 and PR #489, including the new check that rate limiting occurs before AI inference. CodeQL passed on both PR heads before merge. Post-merge CodeQL on the latest main commit was still in progress at the time of this handoff update. All other PR checks passed.
- Added authenticated `POST /api/client/crew/assistant`. It resolves the Clerk user and customer workspace server-side, validates the role and bounded alternating message history, and supplies only role-specific, tenant-scoped aggregate context from D1. It does not accept a customer ID from the browser, send call transcripts/recordings to the model, or write customer records.
- Eli/Navigator, Dex/Systems Analyst, Guardian/Security Officer and Relay/Communications Officer are distinct role profiles sharing the existing Workers AI service. All four are read-only: they cannot change receptionist configuration, Call Shield settings, phone routing, numbers, integrations, billing or subscriptions. Managed changes require Star69AI human review.
- No new D1 table/migration, Worker binding, provider secret, Retell agent, phone number, customer record or payment was created or changed. Assistant conversations are not persisted by this endpoint; bounded chat history is held in the signed-in browser session. The endpoint fails closed if Workers AI is unavailable.
- **Remaining validation:** production deployment is confirmed, but no authenticated end-to-end customer browser conversation has yet been completed for each role. Do not claim successful live conversations until each role is tested from an authenticated customer workspace and the results are recorded. Check Workers AI usage/cost and runtime errors after initial tests.
- Implementation branch: `feat/client-star-crew-ai-assistants-2026-12-08`; PR #488 merged. Rate-limit hardening branch: `fix/star-crew-ai-rate-limit-2026-12-08`; PR #489 merged. Do not change live assistant permissions or enable write actions without separate founder approval.

---

# Customer-facing payment-provider presentation — 2026-12-07 — LIVE

- Superseded by the 2026-12-08 founder directive: PayPal is the sole approved customer payment processor. Stripe is not a backup or fallback for new customer payments.
- PR #484 merged to `main` as `76bec69afdb8b37a9362e6ce7e0f8bcbd368917e`; Cloudflare Pages production deployment `7f58f93f-2bfb-44ce-af6c-65d6516ba2ea` succeeded and is aliased to https://star69ai.com and https://www.star69ai.com.
- Updated `pricing.html`, `client/index.html`, `client/client.js`, `terms.html`, and `faq.html` to use neutral customer-facing language. This is presentation-only; existing checkout routing, Stripe webhooks, subscription IDs, cancellation, portal access, and billing records remain unchanged.
- Do not tell customers that Stripe is a selectable payment method. The hosted payment page may still display processor branding according to the connected provider account's checkout configuration; this UI copy change does not rebrand or replace that hosted page.
- The PayPal-only migration is in progress. Do not route any new customer payment to Stripe. Remove Stripe checkout/customer/subscription/webhook/auto-charge dependencies as PayPal lifecycle acceptance is completed.

---

# Production release update — 2026-12-07 22:30 UTC — $69.69 setup fee deployed

- Founder approved immediate release of the updated one-time setup fee. PR #483 merged to main as b8a24c1f1874c1cb6220284f6ae397d7a04a3ff0 after all 13 required checks, including CodeQL, passed.
- Cloudflare Pages production deployment ff676f71-0efa-40ce-b191-9c994f193211 succeeded from that commit. The deployment is aliased to https://star69ai.com and https://www.star69ai.com.
- Cloudflare Worker avr-platform-api version 143 was successfully deployed from the same commit.
- Production D1 database avr-trust-lab (6cf68b12-2aa8-4ed4-9f92-8a7824520d1a): captured time-travel bookmark 00000270-00000000-0000513a-bbb30fcf329d191b500c8096e019bac3; applied cloudflare/migrations/20261207_setup_fee_6969.sql. Read-back confirms the setup-payment table permits historical 6,900-cent and new 6,969-cent records; the current ledger has zero rows; all three membership catalog entries specify setup_fee_cents=6969. No customer payments, balances, memberships, or customer rows were created or modified.
- New customers are now quoted a $69.69 one-time setup fee. First-payment totals are Starter $168.69, Growth $318.69 and Scale $568.69.
- Remaining PayPal-only migration gap: monthly subscriptions, verified event processing, purchase credits, refunds, cancellations and saved-payment authorization must pass sandbox/live acceptance. The legacy Stripe Worker code is still being removed; it is not an approved fallback. Keep the payment gate closed until the PayPal-only path is complete and verified.
- No live charges or test payments were created.

---

# Setup fee price correction — 2026-12-07 — implementation PR pending

- Founder changed the one-time managed setup fee from $69.00 to **$69.69 USD** for new customers. First payments are Starter $168.69, Growth $318.69 and Scale $568.69.
- Updated public pricing, homepage, discovery/checkout copy, FAQ, Terms, customer Mission Control billing copy, Worker checkout calculations and PayPal amount verification to use 6,969 cents.
- Existing completed $69.00 setup payments remain valid historical payments and are not charged again. Existing pending $69.00 active-account setup orders are canceled by the additive migration and must be recreated at $69.69.
- Added a forward-only D1 migration to preserve completed historical ledger rows while permitting the legacy $69.00 and new $69.69 ledger amounts; new Worker-created setup charges use only $69.69.
- Branch: billing/setup-fee-69-69-2026-12-07. No production D1 migration, Worker deployment, Pages deployment, live payment, or customer-record mutation was performed.
- Required before release: applicable CI and CodeQL, review of all payment paths, staging migration test with historical paid/pending ledger rows, and confirmation of first-payment totals. Do not claim the live website or checkout has changed until merged and Pages deployed.

---

# Production release status — 2026-12-07

## 2026-12-07 18:52 — Public pricing and membership-change release

- PR #478 merged as 91f01de4a28a074f283e8563f8cc276ceef4ca84. Production Pages deployment d253c789 completed successfully on star69ai.com. Cloudflare Worker avr-platform-api version 142 deployed from the same commit.
- PR #479 merged as fa1f44a0b8b5075213d96d4222a58d96daaa09ab. Production Pages deployment 6e67c253 completed successfully and is aliased to star69ai.com and www.star69ai.com.
- Public pricing now explains that Starter ($99/400), Growth ($249/1,000) and Scale ($499/2,000) all provide approximately $0.25 per included minute. Higher plans are for predictable monthly capacity, not a high-volume surcharge. Monthly included minutes reset at renewal; optional top-ups cost $0.33 per base minute, with 10% bonus on a single 600+ minute purchase; purchased and bonus minutes never expire.
- Growth and Scale have distinct Stripe Products and monthly Prices. Production D1 catalog mappings were updated for membership_growth and membership_scale; Starter remains on its existing product/price. The migration is cloudflare/migrations/20261207_membership_plan_change_catalog.sql.
- Worker subscription webhook now derives the membership tier from the active Stripe Price ID, synchronizes the customer plan/allowance, and adds only the incremental included minutes on an in-cycle upgrade.
- Important limitation: Stripe's customer-portal configuration API did not persist the required subscription_update.products array through the connected API. The default portal's plan-update feature is disabled; payment methods, invoices and cancellation remain available through Manage billing. Customers request plan upgrades/downgrades through support@star69ai.com. Upgrades are applied after the customer confirms the prorated amount; downgrades are scheduled for the next renewal. Do not describe plan switching as self-service until the Stripe portal product list is verified.
- No customer payment or test charge was created. One unbilled onboarding row remains in D1; there are no active customer memberships.

- Payment UX: one Stripe Checkout subscription session charges the selected first monthly plan and the $69 one-time managed setup fee together. First invoices: Starter $168, Growth $318, Scale $568, before optional top-ups. The setup line item is one-time; subsequent invoices contain only the recurring plan price.
- Payment method limitation: Star69AI is a US merchant. Stripe's current PayPal eligibility excludes US-based merchants, so the implementation leaves dynamic payment methods enabled and does not force PayPal. Card and any methods actually enabled by the Stripe account are used.
- Billing clock: first invoice is collected immediately. The Worker places the subscription in a long deferred trial guard during managed onboarding. Admin LIVE activation resets the next recurring charge to 30 days after the receptionist is marked LIVE. No second setup fee is charged at LIVE.
- Merged code: PR #476 (427cd8938f3830a9e8268edb3873b83cf5637ba0) and PR #477 (77cfac46946b51dc7c3a1f20aef3f74a19ffc9ab) are merged to main. All required CI checks and CodeQL passed for both.
- Production D1: migration applied. Verified lifecycle/setup-fee columns, three plan rows, $0.33 top-up catalog, and zero duplicate Stripe Price IDs. One unbilled customer row remains, with no membership, paid setup fee or paid onboarding; no payment data was changed.
- Cloudflare Worker: avr-platform-api deployed with commit annotation 427cd8938f3830a9e8268edb3873b83cf5637ba0. Script content contains the combined setup-fee line item, webhook setup flag update, retired separate setup endpoint, and scheduled expiry handler.
- Cron: Worker schedule 17 6 * * * verified (daily at 06:17 UTC).
- Cloudflare Pages: project star69ai-web production deployment aff93ace-4543-455f-bbd9-acc87d7485f1 succeeded on commit 104538c6198d1f32a188c4bea1b403091b56b5d2; custom domains remain star69ai.com and www.star69ai.com.
- Not yet proven: no live Stripe Checkout session or charge was created. Final end-to-end payment, webhook receipt, and admin LIVE activation require the first real customer transaction. Do not generate a live charge just to test.

---

# Combined Stripe first-payment checkout — 2026-12-07

- Founder-approved payment UX: one Stripe Checkout collects the one-time $69 managed setup fee plus the selected first monthly membership payment. The initial recurring invoice is paid immediately; there is no separate setup checkout.
- PayPal-in-Stripe was evaluated against current Stripe documentation. PayPal activation is restricted to eligible Stripe merchant countries in Europe/UK/CH/LI/NO and is not currently available for Star69AI's US merchant account. Do not force `paypal` in `payment_method_types`; leave dynamic payment methods enabled.
- The next renewal is delayed until 30 days after the administrator marks the configured receptionist LIVE. The initial payment is not charged again at LIVE.
- Updated `cloudflare/platform-worker.js`, `client/client.js`, `client/index.html`, public pricing/terms/FAQ/checkout-complete copy, and added `tests/combined-stripe-setup-checkout.test.py` to billing CI. The historical unified-billing spec is explicitly marked superseded.
- PR #476 merged as 427cd8938f3830a9e8268edb3873b83cf5637ba0; PR #477 migration uniqueness fix merged as 77cfac46946b51dc7c3a1f20aef3f74a19ffc9ab. Production Worker is deployed from 427cd8938f3830a9e8268edb3873b83cf5637ba0; Cloudflare Pages production deployment is successful on 104538c6198d1f32a188c4bea1b403091b56b5d2 at star69ai.com and www.star69ai.com. The daily Worker Cron Trigger 17 6 * * * is installed and verified. The D1 migration is applied and catalog/schema read-back passed. No live payment/checkout session was created and no charge was made; production payment completion still needs a real customer transaction to verify end to end.

---

# Three-tier managed billing engine and lifecycle safeguards — 2026-12-07 — PRODUCTION IMPLEMENTATION

- Production implementation is merged to main. PR #476 delivered the three-tier billing and combined Stripe first-payment Worker/client changes; PR #477 fixed the legacy unique Stripe Price ID mapping in the D1 migration. Production Worker is deployed from commit 427cd8938f3830a9e8268edb3873b83cf5637ba0 and Pages is deployed from commit 77cfac46946b51dc7c3a1f20aef3f74a19ffc9ab.
- Authoritative offer is defined in the top section of this handoff: Starter $99/400, Growth $249/1,000, Scale $499/2,000; $69.69 one-time setup; custom $0.33/base-minute purchases with 10% bonus at 600+; purchased and bonus minutes never expire.
- Historical Stripe price IDs and fixed minute-bundle mappings are retired and must not be reused. Only the three monthly plan amounts and custom $0.33/minute rule in the top section are current.
- Added `cloudflare/migrations/20261207_three_plan_deferred_go_live_billing.sql`: retires `membership_standard` for new sales without deleting historical rows, seeds the three active recurring plans, updates 100/300/600 bundle prices and adds custom-minute purchase catalog data. It adds `avr_customers.account_lifecycle_status`, `went_live_at`, and `setup_fee_paid`, plus membership billing-clock timestamps. Existing setup payment records backfill the paid flag. Production migration applied and verified 2026-12-07 after the retired legacy membership price mapping was cleared and preserved in metadata.
- Managed onboarding billing (updated 2026-12-07): a single Stripe Checkout `mode=subscription` session contains the selected recurring monthly plan price and a one-time $69 setup-fee line item. The initial invoice collects both immediately (Starter $168, Growth $318, Scale $568 before any optional top-up). The setup line item is charged once and appears only on the initial invoice; later invoices contain the recurring membership price only. The Worker uses inline one-time `price_data` for the $69 setup line item and leaves `payment_method_types` unset so Stripe applies enabled dynamic payment methods. Stripe's current PayPal eligibility excludes US-based merchants, so PayPal is not forced into Checkout; use Stripe-supported methods (currently card/any methods the account actually enables). On successful Checkout webhook, the Worker marks both `setup_status='paid'` and `avr_customers.setup_fee_paid=1`, then provisions the account. The first invoice is collected immediately; the subscription is held in a long trial guard during managed onboarding. The admin-only `POST /api/admin/customers/:id/go-live` action requires an active receptionist and assigned phone number, then sets the next renewal 30 days after the actual LIVE timestamp. Billing-period timestamps and included-minute grant anchor are set at LIVE. Stripe failure rolls the customer back to onboarding. Separate PayPal setup-fee endpoints and new prepaid PayPal membership checkout paths are retired.
Cancellation protection: membership cancellation preserves purchased-minute balances; they remain frozen while inactive and never expire.
Auto-recharge is disabled until PayPal Vault saved-payment authorization and payment verification are implemented; no Stripe off-session fallback is allowed.
- Added a daily Worker scheduled handler to expire Minute Vault and monthly included batches, and updated `.github/workflows/deploy-cloudflare-worker.yml` to configure Cloudflare Cron Trigger `17 6 * * *` (06:17 UTC daily) after successful Worker upload. The production Worker currently has no Cron Trigger; the deployment workflow must run after merge to install it.
- Historical minute-rate experiments are superseded. Current Minute Vault price is $0.33 per base minute for any whole-minute quantity; 600+ earns 10% bonus and purchased/bonus minutes never expire.
- Production D1 verification after migration: database avr-trust-lab (6cf68b12-2aa8-4ed4-9f92-8a7824520d1a) has one existing customer row, zero customer memberships, zero paid setup-fee rows, zero paid onboardings and zero pending checkout intents. The existing row remains status=active, has account_lifecycle_status=onboarding and setup_fee_paid=0; no payment or membership data was altered. The catalog now has active Starter/Growth/Scale plans, $0.33-minute top-ups, and no duplicate Stripe Price IDs. The retired membership_standard row remains for audit history with its original Price ID preserved in metadata and its unique catalog mapping cleared.
- Release verification: CI and CodeQL passed before merge; PR #476 and PR #477 are merged; D1 migration and catalog read-back are complete; Worker script annotations and combined-setup code are verified; daily Cron Trigger is present; Pages production deployment is successful. Remaining validation is a real customer checkout/payment followed by webhook confirmation and admin LIVE activation. Do not create a test charge or alter the preserved unbilled customer row.

---

# Founder-confirmed three-plan pricing and public-page alignment — 2026-12-07 — DEPLOYED TO PRODUCTION

- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- Current rule: any whole-minute Minute Vault top-up at $0.33 per base minute; a single purchase of 600+ base minutes earns 10% bonus; purchased and bonus minutes never expire. No fixed minute bundles.
- On cancellation, purchased batches are preserved but frozen until membership reactivation; their original expiration dates continue. Plan upgrades are immediate with a prorated difference and incremental current-cycle minutes; downgrades take effect at the end of the paid period. Optional auto-recharge remains off by default and requires explicit saved-payment authorization, a customer-selected threshold/amount and a monthly spending cap.
- Updated public pricing, homepage, demo/discovery forms, FAQ, fair-pricing guide and Terms copy on branch `feat/public-pricing-three-tier-033-2026-12-07-rebased`. Added `tests/public-three-tier-pricing.test.py` for the new public copy.
- Historical minute-rate experiments are superseded. Current Minute Vault price is $0.33 per base minute for any whole-minute quantity; 600+ earns 10% bonus and purchased/bonus minutes never expire.
- Do not merge or deploy these public pricing pages until the Worker catalog, D1 plan records/migrations, Stripe recurring prices and custom top-up checkout, customer dashboard, auto-recharge amount/price logic, webhook crediting and billing regression tests have been aligned and verified against the same approved model. Publishing the pages before that alignment would advertise prices and purchase rules that the live billing system cannot yet fulfill.
- No production website, Worker, payment provider, database or customer records were changed by this branch.

---

- Historical minute-rate experiments are superseded. Current Minute Vault price is $0.33 per base minute for any whole-minute quantity; 600+ earns 10% bonus and purchased/bonus minutes never expire.

- PR #473 merged to `main` as commit `085f768f78b5799f2bf4396f752ab4fec17a4551`. All required billing, security, privacy, legal, Pages, header-protection, Minute Vault, Retell and staging-isolation checks passed; CodeQL passed.
- Historical commercial offer only. Current offer is Starter $99/400, Growth $249/1,000 and Scale $499/2,000, with a $69.69 one-time setup fee and custom $0.33/base-minute top-ups.
- Customer-controlled auto top-up is live in Mission Control, off by default. Customers choose a 25/50/100/200-minute low-balance threshold, 100/300/600-minute purchase package, and $250/$500/$1,000/$2,000 monthly automatic spend cap. Requires an explicitly authorized saved default Stripe card. Customers can disable future attempts anytime; a payment already submitted to Stripe may still complete. Payment failure or authentication requirement disables auto top-up. Successful 600+ purchases receive the same 10% bonus. Stripe receipts are requested when the Stripe customer has an email address.
- Worker safeguards: per-attempt idempotency, monthly cap reservation, call-settlement trigger, immediate check when enabling below threshold, signed Stripe PaymentIntent success-webhook crediting only, failure/cancel/authentication webhook handling, no credit for failed payments, append-only consent audit events, and customer-visible attempt history.
- Production D1 database: `avr-trust-lab`, ID `6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`. Pre-migration time-travel bookmark: `00000266-00000000-0000513a-1aa97c83582dc9ac467cbf0da12aa355`. Applied `20261207_customer_auto_topup_enablement.sql` and `20261207_minute_bundle_flat_039_bonus.sql`; verified the consent-events table, append-only update/delete triggers, and 100/300/600 catalog values. Active public catalog contains exactly one membership (`membership_standard`, $99/400 minutes) and the three minute bundles. Auto-top-up settings: 0 rows; attempts: 0 rows; no customer billing profiles. One customer account record exists but no active billing profile; no customer or balance records were changed.
- Historical fixed-minute bundle prices and Stripe Price IDs have been retired; do not reuse any historical package schedule. Current pricing is custom quantity at $0.33/base minute with a 10% bonus at 600+.
- Stripe webhook endpoint `we_1UXkHiHY3UnchZwdkwxWfqQe` remains enabled and now includes `payment_intent.succeeded`, `payment_intent.payment_failed`, `payment_intent.canceled`, and `payment_intent.requires_action`, preserving all prior events.
- Cloudflare Worker `avr-platform-api`: active version 140, 100% traffic, D1 binding verified against the production database, Retell/Stripe bindings preserved. Version 139 carries merge commit annotation; version 140 is the same code with the launch-approval gate explicitly set. `CUSTOMER_CONTROLLED_BILLING_ENABLED` is true and the launch-approval secret binding is present.
- Cloudflare Pages project `star69ai-web`: canonical production deployment `2ef6bf78-4840-49b7-9816-668221f7904a` succeeded from merge commit `085f768f78b5799f2bf4396f752ab4fec17a4551`; domains `star69ai.com` and `www.star69ai.com` are attached. GitHub Actions Worker deploy run `47872476808` succeeded; automatic GitHub-to-Cloudflare Worker deployment is active.
- No live customer charges, test charges, subscription changes, wallet credits, or customer-data deletions were performed. Automatic top-up is available but no customer is opted in. Preserve the pre-migration bookmark and all existing billing history.

---
# Historical Minute Vault expiry implementation — superseded 2026-12-08

- Historical expiry rule from 2026-12-07; superseded 2026-12-08. Purchased and bonus Minute Vault credits now never expire.
- Fixed bundle schedules described in this historical release are retired. The current model permits any whole-minute quantity at $0.33/base minute.
- The public offer is one $99/month membership with a $69 one-time PayPal setup fee. Unlaunched prepaid membership offers are removed from public pricing and checkout. Do not delete historical payment, customer or audit records.
- Terms provide at least 30 days' advance notice of material membership, setup or bundle price changes. Membership changes apply only to future renewal periods, with no retroactive price changes; bundle price changes apply only to future purchases and do not alter already purchased credits.
- Added `cloudflare/migrations/20261207_minute_vault_12_month_expiry.sql` and Worker FIFO lot allocation, expiry ledger, reservation, settlement and release handling. Customer billing API and portal show purchase expiry and remaining lot balance.
- Retired the remaining legacy Flex PAYG wallet API routes: `/api/client/payg-wallet` and every child path return HTTP 410. The legacy Flex specification is marked retired. Historical PAYG tables and ledgers remain untouched for audit/reconciliation; no new PAYG wallet or capture records can be created.
- Production D1 migration applied 2026-12-07 before Worker deployment. It added per-purchase expiry/allocation columns and the FIFO reservation table, retired the two draft prepaid membership catalog entries, and updated the three active bundle descriptions. Production had zero bundle purchase rows, zero customer membership rows and zero customer-controlled billing profiles at migration time. The sole customer table row is an active account with no plan, Stripe subscription, membership, purchased bundles or billing profile; it was preserved. No customer or payment records were deleted.
- Legacy public checkout capture/status and Flex PAYG wallet API routes now return HTTP 410. The new customer-controlled setup-payment route remains separate and available.
- PR #471 merged to `main` as `2ed23a95cf7bfa88d5777d9e6186c8a310e3245f`. Cloudflare Worker `avr-platform-api` deployed with version `9e95b5cf-1e6e-4fe3-a0a6-dbc44b93d564` at 100% traffic. Cloudflare Pages production deployment from `main` succeeded at `https://466d0e0d.star69ai-web.pages.dev`; custom domains remain `star69ai.com` and `www.star69ai.com`.
- Historical Stripe catalog snapshot only. The current production D1 catalog has no active/public fixed minute bundles; only the custom-minute item is active/public.
- Removed nine obsolete Worker secret bindings for Starter/Growth/Pro monthly and 6-/12-month price IDs. `STRIPE_PRICE_MEMBERSHIP_MONTHLY` is the only remaining `STRIPE_PRICE_*` binding. Legacy coupon secrets remain for the game/other retained flows; do not revive old tier pricing.
- Cloudflare Pages project `star69ai-web` is production-branch `main`; preview deployments are disabled. The separate staging project was not deployed.
- Automatic top-up remains disabled and is not offered as operational; no automatic overage or recurring minute-bundle renewal is enabled. If later implemented, it must be customer-opt-in with saved-card authorization, a customer-selected threshold/package, a monthly spend cap, payment-failure protection and the approved 10% bonus policy.
- No customer, membership, subscription, purchase, wallet or payment records were deleted. The single unbilled active account row remains preserved.

---

# Unified client billing and legacy sales retirement — 2026-12-07 — BRANCH / PR REVIEW PENDING

- Working branch: `feat/unified-client-billing-no-legacy-2026-12-07`, based on main after PR #469 merge. No merge or production deployment is implied by this note.
- Client billing now uses the customer-controlled catalog as the only new-sale interface. Retired Starter/Growth/Pro plan buttons and the Flex wallet top-up panel have been removed from the customer portal. Existing Stripe subscription management remains available through the Billing Portal; historical agreements, payment records, balances and entitlements are not deleted or silently migrated.
- Monthly onboarding checkout now routes through `createCustomerControlledCheckout` using the active `membership_standard` catalog item after the approved demo and PayPal setup fee are confirmed. The checkout carries the paid-onboarding reference in Stripe metadata; the webhook records the successful membership payment and resumes the existing paid-onboarding fulfillment workflow. The old public resume and legacy plan checkout endpoints are retired; old Flex top-ups are retired.
- Customer-controlled billing eligibility supports an active account or a demo-approved onboarding record in its pending/paid setup phase. The $69 setup fee is still required for monthly membership and is verified from a paid PayPal onboarding record, a paid $69 setup invoice, or the dedicated active-account PayPal setup ledger. Active accounts without a paid-onboarding row can pay the setup fee from the Billing page; the new ledger enforces one pending order per customer and records a verified PayPal capture before Stripe checkout is enabled.
- The customer billing catalog API now returns active/public priced recurring add-ons as well as membership and one-time minute bundles. Curated draft/non-public add-on catalog entries are deliberately excluded from the customer marketplace. The Billing page now includes an add-on marketplace: priced recurring add-ons use Stripe Checkout with explicit recurring consent; custom work requests remain on the existing Upgrades & add-ons page and require written scope/price approval before any work or charge.
- Added a read-only health response field for Stripe mode and the customer-controlled billing launch gate, to verify the deployed Worker configuration without exposing secrets.
- Historical Stripe verification only. Stripe is not the approved payment provider for new customers; PayPal is the sole approved processor.
- Production D1 currently has the unified billing tables and the four active membership/bundle catalog rows. The optional quote-only add-on seed migration `20261206_optional_retell_addons_catalog.sql` was applied only to the non-production billing D1 database alongside the add-on-order table migration; it produced 25 draft/non-public entries. The new `20261207_customer_setup_fee_payments.sql` migration was also applied to non-production and its table/index schema verified. Neither migration is applied to production. Draft/non-public add-ons must not be exposed to customers until pricing, costs, tax treatment and release approval are complete. No fixed-price recurring add-ons are currently published.
- Production change already applied for this release: `20261207_customer_setup_fee_payments.sql` created the empty `avr_customer_setup_fee_payments` table and its two indexes in production D1 before Worker deployment. Schema and index names were read back successfully; row count is zero. No customer records, balances, subscriptions, payment methods, Retell agents/numbers, Stripe products/prices, or PayPal orders were changed. The Stripe webhook event subscription was updated to add the two missing checkout failure/expiry events; its endpoint URL and signing secret were not changed. No Worker secrets/bindings or production billing gate were changed. The Worker launch-approval secret value is not readable through configuration inspection; use the new `/health` response after deployment to verify its effective state.
- Validation still required before production activation: CodeQL and all required CI must pass; the quote-only catalog seed and add-on-order table have been applied to non-production D1 and 25 draft/non-public rows were verified; the customer setup-fee ledger was applied and verified in both non-production and production D1; verify the deployed Worker reports live Stripe and PayPal modes and the intended billing gate; complete authenticated customer acceptance for PayPal setup, Stripe membership, bundle purchase, published recurring add-on purchase, Billing Portal, webhook crediting, refund/dispute handling, cancellation and zero-balance call rejection. The live Stripe webhook endpoint was updated and read back successfully with `checkout.session.expired` and `checkout.session.async_payment_failed` added to the existing checkout, subscription, invoice, refund and dispute event subscriptions. No endpoint URL or signing secret was changed. Confirm Retell/telephony/provider costs and contribution margin before activating additional paid add-ons. Do not run live test charges or create real PayPal orders as a substitute for test-mode acceptance.
- Standing founder instruction: merge completed application PRs automatically only after required checks pass, CodeQL passes, the reviewed head SHA is unchanged and no merge conflicts/review requests remain. Verify the Pages and Worker deployments after merge.

---

# Checkout legal-version gate, admin allowance label and Retell test alignment — 2026-12-07 — branch-only / review pending

- Corrected the Worker checkout evidence gate to compare the live Terms page against `CHECKOUT_TERMS_VERSION=2026-12-06.2` and the live Privacy page against `CHECKOUT_PRIVACY_VERSION=2026-12-04.1`. The acceptance evidence now records the same current versions used by the gate. This removes the known deterministic mismatch that rejected checkout when the legal pages had advanced.
- Added regression assertions to `tests/unified-99-public-checkout.test.py` so the Worker constants and published document versions must remain aligned.
- Corrected the Admin workspace membership label from 200 to 400 minutes. This is a display-only correction; it does not modify stored customer entitlements, legacy agreements or billing.
- Corrected `tests/retell-phone-number-orders.test.py` to assert the exact current Admin success message, `Static inbound fallback cleared.`, rather than obsolete copy. The test now matches the actual implementation.
- Files changed: `cloudflare/platform-worker.js`, `admin/index.html`, `tests/retell-phone-number-orders.test.py`, `tests/unified-99-public-checkout.test.py`.
- Branch: `fix/checkout-legal-versions-admin-400-2026-12-07`. No merge, deployment, production D1 migration, payment-provider configuration, customer data, balances, Retell resources or live phone numbers were changed.
- Validation still required: run the Retell phone-order and unified public-checkout Python tests plus the full repository CI on this branch; confirm the checkout gate against the deployed legal pages after a separately approved Worker deployment. This source repair does not by itself deploy the Worker or prove checkout is operational end-to-end.
- Remaining commerce blockers are unchanged: the Dec 6 minute bundle catalog migration leaves the revised bundles draft/non-public until verified Stripe Price IDs are configured; the Dec 6 billing migrations/Worker changes are documented as not yet applied to production; automatic top-up is not offered in the current approved minute-only model and must not be implemented from older requirements; paid onboarding still requires end-to-end sandbox and authenticated acceptance tests.

---

# Admin console: 400-minute plan label and Retell fail-closed retry diagnostics — 2026-12-07 — review pending

- Corrected the administrator's current membership assignment label from 200 to **400 included minutes** at $99/month. Existing Starter, Growth and Pro choices remain explicitly labelled legacy so historical customer agreements are not silently overwritten.
- Added an explicit **Verify / retry inbound protection** action to the admin connection panel. The automatic sign-in sync remains in place; the new control lets the administrator retry after a provider/API error without signing out.
- Added per-number failure reporting from the existing Retell billing-protection sync endpoint. Admin now shows which eligible managed number failed and the returned provider/read-back error instead of only the generic `Some Retell numbers still need fail-closed inbound protection` message. Successful sync requires Retell read-back to confirm the Star69AI inbound webhook is set and both static inbound-agent fields are empty.
- This is an admin visibility/retry improvement only. It does not alter the inbound Worker gate, customer assignments, legacy customer agreements, D1 data, Retell numbers, Stripe/PayPal settings, or production configuration by itself. The Worker already rejects unknown Call Shield screening outcomes and rejects inbound webhook errors; each existing managed number still needs successful provider-side sync/read-back.
- Branch: `fix/admin-400-minutes-retell-protection-retry-2026-12-07`. Not merged or deployed.

---

# Minute-only billing and customer-scoped Retell call limits — 2026-12-06 — PR #463 updated / validation pending

- Confirmed commercial rules: the $99 monthly membership grants 400 included voice minutes per paid monthly period; unused included minutes expire at that period's end; purchased Minute Vault bundles never expire; included minutes are consumed before purchased minutes; no automatic overage, automatic top-up or recurring minute-bundle renewal is offered.
- Extended existing customer-controlled billing rather than creating a parallel wallet. Each customer has a separate D1 balance and call-reservation rows; all assigned numbers/agents for that customer draw from the same customer wallet. A call reserves included allowance first and purchased bundle seconds second.
- Hardened Retell inbound routing: each Star69AI-managed number recorded in D1 is configured with the Star69AI per-number webhook, an empty static `inbound_agents` list, and `inbound_agent_id:null`. This prevents Retell's static-agent fallback from bypassing minute authorization if the webhook fails; failed webhook authorization disconnects rather than allowing an unrestricted AI call. If Retell supplies its optional inbound agent ID, it must match the database-assigned agent; if omitted, the Worker uses the verified database assignment. The agent's customer owner must match the number's customer owner. The admin console automatically synchronizes and reads back this fail-closed configuration for all Star69AI-managed numbers recorded in D1, including demo numbers, and reports partial failures. The Worker reserves that customer's minutes before allowing the call and passes Retell a maximum call duration no greater than the reserved balance and configured Call Shield duration. Retell enforces a 60-second minimum for this override, so balances below one full minute do not start a call and are not reserved. Completed calls settle the reservation; unused seconds are restored only to still-active included periods or to purchased credits. Usage beyond a reservation is placed into the disputed balance and pauses subsequent calls pending reconciliation.
- Removed the automatic subscription-overage invoice and notification implementations; all legacy subscription call capacity is now limited to included and purchased minutes, and saved-card overage setup is disabled. Customer-controlled billing responses report overage and automatic bundle renewal as disabled.
- Restricted customer-visible minute-bundle catalog and checkout to one-time bundles. Recurring bundle checkout is rejected, and bundle crediting accepts only one-time catalog items. Existing bundle purchase flow remains Stripe-backed; the $69 setup payment remains PayPal-backed.
- Updated client usage copy to show included and purchased balances, remove automatic-overage consent/card setup messaging, and correct the Minute Vault expiry disclosure. No new recurring bundle opt-in is presented.
- Added migration `cloudflare/migrations/20261206_minute_bundle_only_billing.sql` to set customer-controlled billing profiles to overage disabled, zero overage cap and automatic bundle renewal disabled. Added this migration to the billing validation workflow and expanded schema/checkout regression assertions.
- Files changed in this continuation: `cloudflare/platform-worker.js`, `cloudflare/migrations/20261206_minute_bundle_only_billing.sql`, `.github/workflows/unified-99-membership-billing-validation.yml`, `client/index.html`, `client/client.js`, `admin/index.html`, `admin/admin.js`, `tests/unified-99-membership-billing-schema.test.py`, `tests/unified-99-public-checkout.test.py`, `tests/call-data-privacy.test.py`, `tests/retell-phone-number-orders.test.py`, and this handoff.
- This remains branch-only on `fix/400-minute-expiry-2026-12-06` under PR #463. No production Worker deployment, production D1 migration, live Stripe/PayPal catalog mutation, customer balance change, Retell configuration, phone-number routing or production settings were changed.
- Validation at latest PR head `4831229` (billing code unchanged since validated code head `8ab4db1`) after fail-closed inbound routing and provider read-back verification: unified billing/schema and checkout, Flex prepaid, Retell phone-order workflow, Cloudflare Pages static-site, call-data privacy, Minute Vault/Call Shield, staging-isolation, admin, legal and optional add-on catalog workflows all passed. CodeQL remains in progress. The protected homepage-shell workflow fails only on the known `main` branch `site-header.js` fingerprint mismatch; this PR does not modify that protected file or weaken its guard.
- Before production, still required: apply and smoke-test the D1 migration in staging; run authenticated tests with two separate customers and multiple assigned numbers; exercise concurrent reservations and duplicate webhooks; perform controlled Retell inbound calls to prove number/agent mapping, max-duration enforcement, zero-balance rejection and resumption after a one-time bundle purchase. Do not claim provider enforcement or production readiness until these are observed.

---

# Star69AI 400-minute membership allowance and expiry correction — 2026-12-06 — review branch only

- Founder confirmed the single $99/month managed membership includes **400 voice minutes per paid billing period**. Unused included minutes expire at that period's end and never roll over. Separately purchased Minute Vault credits remain non-expiring and are preserved after membership cancellation; active membership is required to use them.
- Corrected `cloudflare/platform-worker.js`: customer-controlled allowance grants now require 400 minutes from the catalog; the Worker expires available included seconds at the paid-period boundary and writes an append-only expiry ledger event; the old carry-forward helper and balance consolidation were removed.
- Preserved source priority: reserve current unexpired included minutes first, then purchased Minute Vault seconds. Reservations retain their original included-period reference. If a call crosses the boundary, already-reserved included seconds may settle against that original period, but unused reserved seconds released/settled after expiry are not restored to the expired allowance. Purchased-minute releases remain independent and are still restored correctly.
- Corrected the legacy $99 fallback path so 400-minute included allowances are not banked across periods. Admin membership edits, Stripe subscription updates, PayPal prepaid capture, automatic-overage exclusion and plan metadata now use 400 for the unified membership.
- Added additive migration `cloudflare/migrations/20261206_400_minute_expiring_allowance.sql` to update monthly and prepaid catalog entitlements to 400 minutes per paid month. It has **not** been applied to production D1.
- Updated customer-facing pricing, homepage, guided onboarding, checkout, client billing/knowledge content, fair-pricing guide, terms, README and the governing implementation specification to distinguish expiring included minutes from permanent purchased credits.
- Expanded `tests/unified-99-membership-billing-schema.test.py` with catalog, source-priority, expiry and cross-boundary reservation assertions; updated public checkout/onboarding assertions and the billing validation workflow to include the new migration.
- Work is isolated on `cleanup/remove-legacy-billing-2026-12-06`. No merge to `main`, production Worker deployment, production D1 migration, payment-provider catalog mutation, customer balance change, live checkout change or phone-routing change was performed. CI and full staging/production acceptance remain outstanding; do not describe the behavior as live until the reviewed change is merged, migrated and deployed through a separately approved release.

---

# Autonomous development agent — daily AI budget reserve and duplicate-task cleanup — 2026-12-06 — PR #460 MERGED / DEV WORKER DEPLOYED

- Confirmed the development Worker had consumed 7,058.41 recorded neurons on 2026-12-06 against its former 7,000-neuron internal ceiling. The final inference crossed the pre-call check by 58.41 neurons; this was an internal budget-boundary issue, not evidence that paid usage was authorized.
- PR #460 merged to `main` as `a3f0dddbd14cc398cb425fa3fcd00ea918d33552`. The development-agent daily ceiling is now 5,000 neurons, targeting a 5,000-neuron planning reserve within Cloudflare's 10,000-neuron Free allowance for customer-facing Crew tasks and other Workers AI use. Account-wide usage is shared; this reserve is a target, not a guaranteed available balance.
- Added a planner-level budget check before repository-context collection/inference. When the development ceiling is reached, the planner records a deferral until 00:05 UTC after the next daily reset; queued tasks remain safely queued. The one-minute Cron Trigger remains configured so work can resume automatically.
- The queued task “Update client dashboard usage display” was already implemented by merged PR #443 and present in `client/client.js` and `client/index.html`; its duplicate task entry was cancelled in the isolated development ledger with an audit event. The ledger now has no queued task from that duplicate item.
- Uploaded the merged `cloudflare/dev-agent-worker.js` source to isolated Worker `star69ai-dev-agent`: deployment `b0103a77-932f-41b2-9d8d-60a2757b21ba`, active version `47026064-9924-454e-8a0f-f7ec41af7a17`, 100% traffic. Read-back verified bindings `AI`, `TASKS_DB` (isolated development D1), `AGENT_API_TOKEN`, and `GITHUB_TOKEN`; secret values were not read or changed. Cron remains `*/1 * * * *`.
- Set `planner_idle_until=2026-12-07T00:05:00.000Z` in the isolated development ledger so the agent does not spend further inference today and resumes after the UTC reset. The next planner run and next code-generation/PR cycle have not yet been observed.
- Validation: Worker syntax, runner syntax, autonomous-agent static safety contract, Minute Vault/Call Shield checks, staging isolation checks, and CodeQL all passed on the validated source commit. Cloudflare Pages branch preview succeeded. No production API Worker, customer D1, customer records, billing, Retell, phone numbers, DNS, secrets, or paid services were changed by this repair.

---

# Client Mission Control layout and navigation correction — 2026-12-06 — PR pending

- Fixed malformed HTML in `client/index.html`: the Phone Numbers page had one extra closing `</div>` after the assigned-number list. That tag prematurely closed the shared client layout/content containers, leaving subsequent page panels outside their intended parent and causing the reported page/menu overlap and broken page rendering.
- Corrected the active client-navigation accent in `client/mission-control-cinematic.css`: the legacy desktop and mobile active-icon rules used green and overrode the newer blue/purple command-deck treatment. Active navigation markers/icons now use Star69AI blue; green remains reserved for positive/live status indicators.
- Bumped the cinematic stylesheet cache key in the client document so browsers request the corrected CSS.
- Source-level HTML nesting validation was run against the full client document before and after the correction: before, malformed nesting was detected at the Phone Numbers page; after, no misnested, unexpected, or unclosed structural tags remained.
- Scope is limited to client portal HTML structure and navigation presentation. No client JavaScript, navigation logic, authentication, authorization, APIs, tenant data, billing, D1, Workers, Retell, phone routing, secrets, or production settings changed.
- Required before claiming full acceptance: run repository CI and CodeQL; inspect the authenticated client portal at 360px, 768px and 1280px; open every client navigation page and verify content stays in the main content column below the global header; confirm active menu states are blue/purple and green appears only on positive/live indicators; verify no horizontal overflow. Do not claim browser QA or production deployment until observed.

---

# Pricing service-scope and billing readability — 2026-12-06

- Rebuilt the four dense service-scope and billing paragraphs on the pricing page as separate responsive command-deck panels: membership inclusions, provider-metered usage, custom projects, and payment/approval.
- Preserved the supplied service scope, 15% provider-cost markup, price-before-purchase disclosure, PayPal/Stripe split, and add-on checkout availability statement. Content is reorganized into readable headings, bullets and short paragraphs; no commercial terms were changed.
- Added high-contrast dark surfaces, white body text, readable 15.5–16px list/body copy, comfortable line-height and a single-column mobile layout.
- Files: pricing.html, pricing-sales.css, project-context/PROJECT_HANDOFF.md. Cache key bumped for pricing-sales.css.
- Presentation/content hierarchy only. No membership prices, minute bundles, payment logic, checkout, Worker, D1, customer data, or provider settings changed.
- Validate the four panels at 360px, 768px and 1280px, confirm all details remain visible, and check no horizontal overflow. Do not claim visual QA or production deployment until observed.

---

# Pricing page + homepage offer clarity — 2026-12-06 — PR pending

- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- Added a responsive, high-contrast pricing presentation layer with larger readable membership pricing, clearer included-service hierarchy and a visible billing-transparency note.
- Removed an obsolete page notice claiming checkout and minute-bundle purchases were not open; that notice contradicted the verified production launch state. The replacement explains that prices/terms are shown before authorization and optional add-ons require approval.
- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- Preserved existing membership and prepaid prices, minute-bundle prices, Minute Vault terms, payment-provider split, checkout flows, legal text, and protected homepage arrival/banner.
- Files: index.html, pricing.html, pricing-sales.css. No billing, Worker, D1, auth, payment, or customer data changes.
- Validate HTML/CSS and responsive presentation at 360px, 768px and 1280px; confirm price card remains visible and readable without crowding the hero, and ensure pricing CTA and all existing page anchors work. Do not claim production deployment until merged and Cloudflare Pages confirms it.

---

# Mission Control original artwork integrated — 2026-12-06

- Added all seven founder-supplied visual assets from the main repository assets directory to this implementation branch: four original crew portraits, empty spaceship deck background, desktop dashboard reference, and mobile dashboard reference.
- Replaced the temporary SVG roster portraits in client/index.html with the exact approved PNG artwork: Eli (female, blue), Dex (male, purple), Guardian (cyan), Relay (green). Kept the original names, roles, card order, accessible alt text and existing client workflows.
- Applied the empty spaceship-deck image as the authenticated Mission Control background with a dark readability overlay. On mobile (520px and below), the roster changes to the requested single-column stack in Eli → Dex → Guardian → Relay order.
- Desktop and mobile dashboard reference images are retained in assets/ as the approved visual references; they are not substituted for the functioning, responsive portal.
- Pricing, legal copy, authentication, tenant data, APIs, billing, D1, Workers, Retell and telephony behavior were not changed.
- Still required before merge/deploy: run repository checks and inspect authenticated portal at 360px, 768px and 1280px; verify original PNGs and background load, mobile drawer works, no horizontal overflow, and compare logo with Admin Command Center. Do not claim visual QA or production deployment until observed.

---

# Mission Control visual correction — 2026-12-06 — implementation PR in progress

- Founder approved a coordinated client/admin presentation correction after reporting mobile layout breakage, inconsistent client logo, persistent green interface color, incorrect crew portraits, and a client dashboard that did not match the approved starship command-deck concept.
- Recovered the four previously generated original Star Crew portraits from the Library: Eli, Dex, Guardian, and Relay. The original files were materialized and optimized locally, but still need to be added as binary repository assets before the avatar replacement can be considered complete. Keep the currently committed portrait paths until those assets are committed.
- Client header and sidebar brand asset now use the same `assets/main_logo.webp` lockup as the admin Command Center.
- Added a final unified client Mission Control visual layer: blue/purple primary controls and navigation, green reserved for positive/live status, starship-style roster cards, mobile header/slogan layout, responsive 2-column crew and metric grids, safe-area-aware navigation drawer, and content overflow protection.
- Removed a malformed literal `\n` sequence from the client document head and bumped the refit stylesheet cache version.
- Scope is presentation-only: no API, auth, tenant access, customer data, billing, D1, Worker, Retell, phone routing, or production settings changed.
- Required validation before merge/deploy: CI and CodeQL, browser checks at 360px, 768px, and 1280px, confirm the original avatar assets render, verify mobile drawer open/close and all dashboard modules remain below the persistent header, and compare client logo with admin logo.
- Do not claim mobile visual verification or production deployment until those checks are observed.

---



# Star Crew Mission Control visual redesign — 2026-12-06 — PR pending

- Added an at-a-glance four-card Star Crew roster to the top of the authenticated client Mission Control overview, using original vector portrait assets for Eli (Crew Guide), Dex (Intelligence), Guardian (Security), and Relay (Communications).
- Added the same portrait identities to the existing Crew Directory cards. Existing Crew descriptions, task actions, assistant entry points, navigation, data bindings and service behavior remain in place.
- Applied a cinematic deep-space command-deck surface, illuminated role-specific card borders, accessible labels/status text, and responsive 4/2-column reflow. Green is reserved for status; blue/purple remain interface accents.
- Clarified that the named Crew are specialist roles in Star69AI's managed service, not a claim that four independent autonomous agents operate each customer account.
- Changed files: `client/index.html`, `client/mission-control-command-refit.css`, `assets/crew/{eli,dex,guardian,relay}.svg`.
- This is a frontend-only change. No API, authentication, authorization, customer records, billing, D1, Worker, Retell, phone-number or production settings changed. Validate CI, 360/768/1280px visual behavior, and authenticated dashboard rendering before merge/deploy.
# Production deployment — live activation — 2026-12-06

- PR #442 merged as `9df85f103dc82267d0f2938cb6ec9aadc37c1c59`; isolated staging foundation and staging-only fail-closed guard are on main. Staging itself remains optional and is not a production launch prerequisite.
- PR #443 merged as `9d0d30aae988f9cd407d1d1b1471c86afaaea52c`; customer usage summary API and Mission Control usage/Minute Vault refresh are on main. All applicable repository validation workflows and CodeQL passed.
- Cloudflare Pages production deployment `841fd315-f4a7-4326-93de-a75397060e89` succeeded for commit `9d0d30aae988f9cd407d1d1b1471c86afaaea52c`; aliases include `star69ai.com` and `www.star69ai.com`.
- Cloudflare Worker `avr-platform-api` updated from the exact merged main Worker source (GitHub blob SHA `48d91e91baa75acf85b8e09d9dca92de54a1c91e`). Deployment version `ce136445-844b-46f1-84e3-7cbb3b8c58f5` is receiving 100% traffic.
- Customer-controlled billing launch approval secret was explicitly set to `true` at the user's request. Existing billing-enabled flag is true. Live Stripe membership price `price_1UiOscHY3UnchZwdx5vDRrPU` was verified active at USD $99/month in livemode. PayPal credentials are configured; with no PAYPAL_MODE override the Worker code selects PayPal production endpoints.
- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- Remaining acceptance evidence: no live customer payment has been completed, no end-to-end customer provisioning was performed, and no inbound customer call has been verified after this deployment. Do not represent these as passed. Perform the first controlled customer onboarding and call test, then monitor billing/webhook and usage records.
- No authentication, tenant isolation, payment verification, or call safety controls were removed. Public checkout gate was enabled only after the user explicitly requested live activation.

---

# Customer usage visibility — rebased implementation — 2026-12-06

- Ported the customer-usage work from PR #441 onto current main after the staging recovery merge advanced main.
- Added authenticated tenant-scoped `GET /api/client/usage-summary` in the current platform Worker; customer identity is resolved server-side.
- Mission Control displays monthly used minutes, total remaining, purchased Minute Vault, included balance and reserved minutes. Lightweight usage refresh runs every 30 seconds while signed in and when the tab becomes visible.
- Preserves legacy and Flex billing behavior. Does not enable checkout, alter payment flags, change production D1 data, or modify Retell configuration.
- This rebased PR supersedes the original PR #441 branch. Run all required CI and CodeQL before merge. Production Worker deployment and authenticated live customer verification remain separate release steps.

---

# Isolated staging recovery on current main — 2026-12-06

- The earlier staging PR #399 was 31 commits behind current main and diverged, so it is not safe to merge as-is. Its six validation workflows passed on its historical head, but that does not validate current main.
- Ported the staging-only workflows, static-site build guard, isolated D1 schema metadata, and staging Worker config onto a fresh branch from current main: `feat/isolated-staging-environments-rebased-2026-12-06`.
- Reapplied the staging Worker fail-closed guard to the current main Worker rather than replacing current production code with the older PR snapshot.
- Dedicated staging resources exist: Pages project `star69ai-staging` and D1 `star69ai-staging` (ID `8d360443-2052-459c-b12c-62e5998ba51f`). No staging Worker deployment or staging Pages deployment is verified yet.
- Required protected GitHub settings are still missing/unverified: `CLOUDFLARE_STAGING_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`, `STAGING_API_BASE`, `STAGING_CLERK_FRONTEND_API`, and `STAGING_CLERK_PUBLISHABLE_KEY`. Staging Worker secrets also require isolated Clerk development credentials, Stripe test secret/webhook secret, PayPal sandbox credentials, and a verified Retell test workspace.
- Do not copy production secrets into staging. Do not enable live checkout or Retell live routing in staging. Do not deploy or enable public onboarding until staging auth, tenant isolation, provisioning, controlled test calls, Call Shield, usage, and sandbox payment/webhook tests pass.
- This recovery is code/config only. It does not deploy the Worker/Pages staging environment or modify production settings.

---

# Autonomous development agent — queued-task recovery — 2026-12-06 — PR #438 MERGED / DEV WORKER DEPLOYED

- PR #438 merged to `main` as `db930aeb8dd94707f0d0802f5cc3baba35faafd3` after the autonomous-agent validation, CodeQL, JavaScript/TypeScript analysis, and Cloudflare Pages checks passed.
- Fixed a queue-recovery gap in `cloudflare/dev-agent-worker.js`: tasks are atomically claimed from `queued` to `planning`; the one-minute scheduled handler now resumes queued work and reclaims stale planning leases after 15 minutes; successful GitHub dispatch transitions the task to `running`.
- Authenticated task intake now uses the same atomic queue-claim path. Failed planning/dispatch is recorded as `blocked` with a task event instead of leaving an orphaned queue item.
- The queue processor checks the daily Workers AI budget before claiming work. If the 7,000-neuron daily limit has been reached, the task remains queued for the next UTC day; the cap was not raised or bypassed.
- Uploaded the merged Worker source to the isolated Cloudflare Worker `star69ai-dev-agent`: deployment `558b38e3-6df0-4d26-a1f0-048059ae7fe9`, active version `870b905a-d26c-43ce-b7a4-e39e683d7d85`, 100% traffic. Verified bindings `AI`, `TASKS_DB`, `AGENT_API_TOKEN`, and `GITHUB_TOKEN` remained present and the `*/1 * * * *` Cron Trigger remained configured.
- The live planner selected a real customer-facing task: display current minutes used and remaining balance in `client/client.js` and `client/index.html`. Its first dispatch attempt was blocked because Workers AI usage reached 7,058.41 neurons after the final call crossed the 7,000-neuron check. No product patch, branch, or PR was created for that task.
- Requeued that same task in the isolated development ledger after deploying queue recovery. It remains `queued` and will be retried after the next UTC daily budget reset; no AI budget override was made.
- This repair and requeue touched only the development agent Worker and its isolated D1 ledger. No production API Worker, production customer D1, customer data, billing/payment state, Retell agent, phone number, DNS, production secrets, or live call/SMS operation was changed.
- The autonomous agent still has not completed a customer-facing feature PR. The next acceptance milestone remains a successful code-generation, independent review, GitHub runner, PR checks, autonomous merge, and Pages deployment cycle for the dashboard usage feature.

---

# Autonomous development agent activation — 2026-12-05 — DEPLOYED / FIRST CYCLE PENDING

- PR #414 was merged to `main` after all applicable validation, CodeQL, and Cloudflare Pages checks passed. Merge commit: `b8c3fe602f70c0c2c998c034fb70d9c13f173d0a`.
- The dedicated Cloudflare Worker `star69ai-dev-agent` was uploaded from merged `cloudflare/dev-agent-worker.js` source. Initial deployment `181db750-21fe-4278-b724-193e0bcff971` was superseded by PR #416 deployment `9e1cf948-f667-48ea-9cf8-49fbb760da87` (version `d835650e-0095-4d57-8410-4fbd110baaeb`), then by PR #419 response-recovery deployment `c64bed47-c829-4b8f-b039-b9296012c2b5` (version `1cccec2d-6834-4be1-8d83-a36eb5f45a19`), and PR #422 JSON-mode/open-PR-scope deployment `e9a7af9f-8c99-4a4f-9401-33a2489dcea4` (active version `f46cc3ff-b3da-41a4-8034-682910547b28`; 100% traffic; merged commit `4219e1a4a52d8da0fb2538746407e9d8bf8a0ff0`).
- Verified that the existing Worker bindings were preserved: `AI`, `TASKS_DB`, `AGENT_API_TOKEN`, and `GITHUB_TOKEN`. The task ledger remains in its dedicated development D1 database, separate from production customer data. Existing secret values were not read or changed.
- PR #416 was merged as `3a286d67f60c759be1a2e19fbec6c545daef553e` and the development Worker was redeployed from that commit. Autonomous merges now require the exact task branch in this repository, `main` as the base, unchanged reviewed head and base SHAs, and a fresh PR metadata check immediately before merge.
- Configured and read-back-verified the one-minute Cron Trigger `* * * * *` on `star69ai-dev-agent`. The first scheduled AI planner invocation was observed at `2026-12-05T23:38:33.875Z` and consumed `223.57` neurons, proving live Workers AI execution. It returned `shouldWork:false`, so no task was created; that build did not persist the decision reason. PR #418 aligns all governing delegation documents, strengthens non-overlapping task selection, and persists planner decisions/errors. After merge/deploy, clear the stale idle cooldown and verify a real task is created, dispatched, reviewed, merged, and deployed before claiming the full autonomous loop is proven. The next planner attempt at `2026-12-05T23:44:34.763Z` returned `workers_ai_empty_response` after consuming another `197.35` neurons; PR #419 adds non-empty output extraction across supported response fields, one bounded retry, and sanitized result-shape diagnostics. Preserve the daily 7,000-neuron budget. The retry still received an empty `choices[0].message.content` string twice, using another `361.95` neurons; the response object included a `choices` array but no text. PR #421 isolates planner context to governing documents (no code payload), caps open-PR/task summaries, lowers planner output tokens, and records context size, message content length, and finish reason. PR #421 also added Gemma-specific thinking controls and completion-token settings while the model was still being diagnosed. PR #420 subsequently selected Llama 3.3 as the active model after a direct comparison showed Gemma returning no final content. PR #422 now replaces the Gemma-specific request settings with Workers AI JSON mode for the active Llama model, uses the tested `max_tokens` option, and retries one empty or malformed JSON response. The AI daily usage counter is approximately `782.87` neurons; preserve it when resetting planner cooldown.
- Hardened the GitHub Actions runner before merge: checkout no longer persists its write credential during AI-generated code execution; tests/build checks run through PR workflows; the write token is introduced only in the final trusted branch-push step. Temporary patch files are created in a private temporary directory.
- Added merge gates for completed successful check-runs, clean combined statuses, no unresolved review threads, no changes-requested reviews, and exact reviewed head SHA. The agent does not bypass GitHub protections.
- Updated the autonomous operating architecture to align all agents with the founder's delegation: application/website/admin/client/Worker-source PRs may be autonomously reviewed and merged after gates pass; the existing Cloudflare Pages Git integration may publish eligible merges. Live financial/provider operations, production D1 writes/migrations, DNS/secrets, production Cloudflare settings, legal/compliance representations, paid services, and direct production Worker deployments remain separately gated.
- Cloudflare Pages production deployment for merge commit `b8c3fe602f70c0c2c998c034fb70d9c13f173d0a` completed successfully. Production domains remain `star69ai.com` and `www.star69ai.com`.
- No production platform API Worker, production customer D1, billing/payment state, Retell agents, phone numbers, DNS, or production secrets were changed during agent activation.

---

All older handoff entries below this activation record are historical snapshots. Any older wording that limits autonomous merges to low-risk/documentation-only work or requires founder approval for every merge to `main` is superseded by the 2026-12-05 founder delegation and current autonomous operating architecture.

---

# Autonomous engineering agent — Workers AI task planner and guarded merge loop — 2026-12-05 — PR #414

- Expanded the isolated `star69ai-dev-agent` Worker from a fixed documentation-only test into a Workers AI engineering orchestrator. It reads the master directive, AGENTS.md, README, current handoff, design standards, autonomous-agent architecture and industry blueprint; selects one next unfinished task from the governing blueprint; and dispatches a bounded code-change task.
- Workers AI model: `@cf/google/gemma-4-26b-a4b-it`. The agent uses one AI planning call, a separate pre-execution patch review, and a post-PR diff review tied to the exact PR head SHA.
- GitHub Actions executes a unified diff on an isolated branch. The runner validates patch paths (including both source/target paths), rejects binary/symlink/secret/workflow/config targets, checks JS syntax and Python compilation, runs available npm tests/build, performs staged-diff checks, and pushes the branch. It has no Cloudflare or production provider secrets.
- The Worker reconciles branches, creates PRs, checks every GitHub check-run and legacy status context, and squash-merges only when the AI review approves the exact current head and all checks succeed. It records review, changed paths, head/base/merge SHAs and CI results in the isolated D1 ledger. Stalled tasks time out.
- Autonomous task selection is bounded to one active task, a 30-minute task cooldown, a six-hour idle/error backoff, a three-task daily cap and a 7,000-neuron daily agent budget. A persistent `dev_agent_state` row records the last planner attempt so an idle backlog does not trigger repeated inference. The isolated D1 table was created and verified. A five-minute Cron Trigger is required to run reconciliation and task selection; it has not yet been configured.
- Founder delegation amendment added to `STAR69AI_MASTER_DEVELOPMENT_DIRECTIVE.md`, `AGENTS.md`, and the autonomous-agent architecture: autonomous PR review/merge of application source and the resulting existing Cloudflare Pages Git deployment are authorized. Live payments/refunds/subscriptions, production D1 writes/migrations, DNS/secrets/bindings, paid services, phone purchases/assignments and live Retell/call/SMS actions remain separately approval-gated.
- PR #414 validation at head `766c91026be40a3763d6a7f9b830ebf8fd0685b6`: autonomous-agent validation passed; Minute Vault and Call Shield regression validation passed; CodeQL was still running at the time of this handoff update. Recheck the latest PR head and all checks before merge.
- Not yet deployed: source remains on the feature branch. After merge, upload `cloudflare/dev-agent-worker.js` to the separate `star69ai-dev-agent` Worker while preserving AI, D1 and secret bindings; configure a five-minute Cron Trigger; run one low-risk task generated by the autonomous planner; verify the D1 event trail, GitHub runner, PR checks, AI review, automatic merge and resulting Pages deployment.
- No production API Worker, production D1, customer record, billing, Retell/telephony, DNS, secrets or live provider operation was changed by this PR. No claim of active autonomous operation or production readiness is made until the end-to-end test passes.

---

# Workers AI autonomous engineering implementation — 2026-12-05 — PR IN REVIEW

- Added a general AI code-change path to the isolated development agent. Authenticated task intake now plans against repository context, asks Workers AI to generate a bounded file set, performs a separate AI review, and dispatches only an approved patch to the hosted GitHub Actions runner.
- The runner accepts only the `ai_code_change` task class, validates file paths and size limits, checks JavaScript syntax and Python compilation for changed files, runs `git diff --check`, and pushes an isolated feature branch. It does not receive or expose Cloudflare secrets.
- The Cloudflare orchestrator is designed to reconcile pushed branches, open PRs, independently review the resulting PR diff, and squash-merge only after GitHub checks and combined commit status are green.
- The development Worker uses its own isolated D1 ledger and existing Workers AI binding. The production API Worker, production D1, billing, customer onboarding, Retell/telephony and production secrets are not part of this implementation.
- Required activation steps after merge: deploy `cloudflare/dev-agent-worker.js` to the separate `star69ai-dev-agent` Worker while preserving its AI, D1 and secret bindings; configure a one-minute Cron Trigger for task/PR reconciliation; run a real low-risk AI-generated documentation task end-to-end; verify PR checks, AI review, auto-merge and D1 event history.
- Current limitation: this PR is source implementation, not proof of an active autonomous development loop. Do not claim automatic merging or recurring task execution until the end-to-end verification succeeds. AI output and runner path/size checks are not substitutes for CI, and the agent must record any acceptance checks it cannot perform.
- The agent does not deploy production Worker code directly. GitHub Actions and the existing Cloudflare Pages Git integration remain the deployment paths; the Worker deployment workflow still requires its documented GitHub Actions secrets.

---

# Founder pricing decision — 2026-12-05 — 50-minute bundle / REVIEW REQUIRED

- Founder approved aligning the 50-minute one-time bundle with the separately approved prepaid pay-as-you-go usage rate: **$0.49 per minute**, total **$24.50** for 50 minutes.
- Added a forward-only D1 migration to update the draft catalog row `minutes_50` to 2,450 cents. The existing catalog row remains draft and non-public; no Stripe product/Price ID is created or activated by this change.
- Updated the pricing planning document to mark only the 50-minute price as founder-approved; all other candidate bundle prices remain unapproved.
- This is a source change only. The migration has not been applied to production D1; no Stripe/PayPal product, checkout, customer balance, Worker, website production page, or live billing setting was changed.
- Review and test the PR, verify migration ordering and pricing/cost margins, then explicitly approve any production D1 migration or checkout activation separately.

---

# Cloudflare deployment automation — 2026-12-04 — BRANCH / PR REVIEW REQUIRED

- Verified live Cloudflare Pages project star69ai-web is connected to GitHub repository hisjarman/star69ai, production branch main, root directory /, and automatic production deployments are enabled. Latest production deployment was triggered by github:push on main and completed successfully.
- Verified Worker avr-platform-api has no Cloudflare Workers Builds Git configuration. Recent Worker versions were uploaded separately through the API, so Worker source changes were not yet automatically deployed from GitHub.
- Added .github/workflows/deploy-cloudflare-worker.yml on branch ops/cloudflare-worker-auto-deploy-2026-12-04. On a push to main that changes cloudflare/platform-worker.js, it validates module syntax and uploads the Worker through Cloudflare's multipart API.
- The upload explicitly uses keep_bindings for plain_text, secret_text, ai, d1, and ratelimit binding types to preserve existing Cloudflare-managed configuration and secret values. It does not print or transfer secret values.
- The workflow requires GitHub Actions repository secrets CLOUDFLARE_API_TOKEN (Cloudflare API token with permission to edit Workers scripts) and CLOUDFLARE_ACCOUNT_ID. These secrets cannot be created/read through the available GitHub connection and have NOT been assumed to exist. Add them in GitHub repository Settings → Secrets and variables → Actions before the first automated Worker deployment.
- D1 migrations intentionally remain manual/reviewed. No automatic schema mutation is introduced. Pages remains managed by its existing Cloudflare Git integration; no duplicate Pages deployment workflow was added.
- README deployment and architecture descriptions were corrected from obsolete GitHub Pages wording to Cloudflare Pages.
- Not active on production yet: this branch must pass CI and be explicitly approved/merged. Then add the two repository secrets and verify a Worker-source push deploys successfully while preserving all bindings. Do not claim Worker auto-deployment is active until that first production workflow run succeeds.
- No production Worker code, D1 data/schema, secrets, bindings, DNS, billing, customer records, Retell settings, or Pages project settings were changed by this branch.

---

# Admin Console production deployment — 2026-12-04

- PR #391 was merged to `main` with founder approval after all six PR checks passed, including CodeQL.
- Merge commit: `0096ff6d6be58581dfb4c35c0e06d23dbbb43f8a`.
- Cloudflare Pages production deployment for that exact commit completed successfully at 2026-12-04 21:30:57Z. Production domains remain `star69ai.com` and `www.star69ai.com`.
- Cloudflare Worker `avr-platform-api` was uploaded from the merged `cloudflare/platform-worker.js` source. Deployment `e766a4e2-bd64-4f94-8bb7-b9d542307a72`, version `2621ce35-0ab7-4254-b3b8-e44a35015e7c`, receives 100% traffic. The upload used `keep_bindings` for existing plain-text, secret-text, AI, D1 and rate-limit binding types; settings inspection confirmed the expected binding names/types remain attached. Cloudflare does not return secret values in the settings response.
- Production D1 was previously queried read-only to confirm the setup-payment SELECT statements are valid; no customer/payment data was changed.
- The admin UI/API source-contract workflow passed. PR CodeQL and post-merge CodeQL both passed.
- **Still required before calling the admin console fully accepted:** authenticated production browser sign-in walkthrough, each tab/action smoke test, live Clerk-to-Worker authorization check, and responsive QA on phone/tablet/desktop. Direct external HTTP/browser access was unavailable during this run, so these checks are not claimed as completed.
- No D1 migration, customer mutation, billing/payment change, Retell agent change, DNS change, or new secret value was performed.

---

# Admin Console functional-readiness hardening — 2026-12-04 — BRANCH / PR REVIEW REQUIRED

- Working branch: `fix/admin-console-functional-readiness-2026-12-04`, based on current `main`. Do not merge without the founder's explicit approval.
- Fixed the broken Setup Invoices panel contract: the current Worker had no `GET /api/admin/setup-invoices` route although the frontend called it. Added an administrator-authenticated, read-only endpoint returning current onboarding setup-payment status and historical manual invoice records. Removed all manual create/mark-sent/mark-paid controls because new monthly setup is $69 through verified PayPal checkout and prepaid setup is waived; payment status must not be manually asserted in the console.
- Removed the Paid Onboarding “Retry paid setup” button because its referenced Worker route did not exist and the provisioning helper is not proven safe against duplicate Retell agent creation after partial provider failure. Failed provisioning is now clearly routed to manual review rather than a dead/unsafe action.
- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- Added a 15-second Clerk initialization timeout and a visible reload/retry path so the session indicator cannot remain indefinitely at “Checking session” when Clerk initialization stalls.
- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- Added `tests/admin-console-contract.test.py` and `.github/workflows/admin-console-validation.yml` for UI/Worker route alignment, tab/DOM integrity, setup-payment read-only behavior, membership allowance mapping, Clerk timeout and current pricing disclosure. CI results must be checked on the PR before calling source validation passed.
- Production D1 read-only execution confirmed both new setup-payment SELECT queries are valid. At audit time, production contained 0 customer workspaces, 0 paid onboarding records and 0 historical setup invoice records.
- No production Worker deployment, D1 write/migration, customer mutation, payment, Stripe/PayPal change, Retell action, secret change, DNS change or Pages production deployment was performed by this branch.
- **Acceptance limitation:** signed-in Clerk browser walkthrough, authenticated endpoint execution, real Retell/provider flows and responsive visual QA at 360/768/1280 remain outstanding. A source-level fix and passing CI do not prove the production admin console is fully functional. Verify after approved merge/deployment before onboarding.

---

# Production D1 historical call-data cleanup — 2026-12-04 — COMPLETED

- Founder explicitly authorized export/backup followed by deletion of all unlinked historical call records and associated Retell webhook event records from production D1.
- Before deletion, Cloudflare D1 SQL export completed successfully for tables `avr_calls` and `avr_retell_events`, compatibility `d1`. Export filename: `6cf68b12-2aa8-4ed4-9f92-8a7824520d1a-00000233-00000000-00005137-0c8a55083aef5c403ce43bca314cddf8.sql`. Export bookmark: `00000233-00000000-00005137-0c8a55083aef5c403ce43bca314cddf8`. Cloudflare reported export status `complete`. The signed download URL is temporary; the export was not separately downloaded into the repository or committed.
- Pre-delete count rechecked immediately before mutation: 18 rows in `avr_calls WHERE customer_id IS NULL`; 51 rows in `avr_retell_events WHERE customer_id IS NULL`. No customer profiles or memberships existed in the inspected production database at that audit.
- Deleted 51 unlinked event rows first, then 18 unlinked call rows. Cloudflare D1 reported 51 and 18 rows changed respectively, with both statements successful.
- Immediate post-delete verification returned `avr_calls=0` rows and `avr_retell_events=0` rows; remaining unlinked rows in both tables = 0. Queries were read-only after deletion.
- This D1 cleanup does not delete recordings or transcripts retained by Retell or CloudFront/CDN, nor any external provider copies. Provider-side deletion and retention settings must be separately verified. No customer account, billing catalog, subscription, Stripe/PayPal state, phone assignment, DNS, Worker code or secret was changed by this cleanup.
- Production billing catalog remains draft/non-public. Do not activate checkout or optional recording/transcription/SMS/outbound calling based on this cleanup alone.
- A handoff-only PR records this operational change; do not merge it without founder approval.

---

# Privacy-first call-content retention — 2026-12-04 — PR #389 MERGED / WORKER DEPLOYED

- Founder approved the default: Star69AI must not retain call recordings or transcripts by default. Call-content AI analysis and automatic call-summary emails are also off unless a separate customer authorization and tested retention/deletion workflow exists.
- PR #389 merged to `main`: `58390d0ded82979f073cb0d90d7e7e12c89b7d1c`.
- Cloudflare Worker `avr-platform-api` deployed successfully from merged `cloudflare/platform-worker.js`; active deployment `1628ffbd-a613-4fe7-95fb-494288ff9882`, version `55872bfc-8e7b-467a-b896-730c91cf47d4`, version number 110, 100% traffic. Source file SHA: `c0470babe6cac306844d6671ef04d6d40c1d451e`.
- Deployment preserved the existing 41 bindings, including D1, Workers AI, Retell, Stripe, Clerk, PayPal, Resend, rate limiters and all 29 secret bindings. No secret values were read or changed.
- New customer-specific Retell voice agents are explicitly created with `data_storage_setting: "basic_attributes_only"`. The public demo agent path already used this setting.
- Retell's basic-attributes setting does not itself remove transcript/recording fields from webhook payloads. The Worker constructs a minimized metadata payload and does not persist transcript, recording URL, provider summary, sentiment, or raw webhook body into `avr_calls` or `avr_retell_events`.
- The Worker no longer invokes call-content intelligence analysis or automatic call-summary email from the Retell webhook. Call duration/timestamps/status and existing call-ended billing settlement, Minute Vault, Flex wallet and overage logic remain in place.
- This release does not provide a customer-facing opt-in workflow. Recording/transcription and content-based Intelligence Report/summary email must remain unavailable until explicit customer authorization, a defined retention period, scheduled deletion, provider controls, and caller-notice approval are implemented and tested.
- Historical production D1 call/event rows are not deleted or rewritten. No D1 migration/write, Retell account mutation, customer change, billing change or phone change was performed.
- Regression tests are in `tests/call-data-privacy.test.py`; dedicated validation and CodeQL passed before merge.

---



# Compliance disclosure correction — 2026-12-04 — PR #387 MERGED / PAGES DEPLOYED

- Corrected the Privacy Notice's stale public-hosting disclosure from GitHub Pages to Cloudflare Pages, matching the verified production project `star69ai-web` and attached custom domains.
- Updated the Privacy Notice effective date/version to 2026-12-04 / 2026-12-04.1 because the provider disclosure materially changed.
- Added `docs/COMPLIANCE_READINESS_REGISTER.md`, an internal control register; it is not a certification or legal opinion.
- PR #387 was merged after all three CI checks passed. Merge commit: `a61c085fb73ea68ae3a53c8ed469a8ab89821fde`. Cloudflare Pages deployment `1d3f404c-da4b-43ea-b6b8-2c8d5a998b41` completed successfully.
- No production billing, customer data, D1, DNS, phone provisioning, Retell settings, recording/SMS activation or Worker configuration changed.

# Strict analytics consent and communications audit — 2026-12-04 — PR #388 OPEN / NOT MERGED

- Created branch `fix/strict-analytics-consent-and-recording-gates-2026-12-04` and opened PR #388. PR remains open and unmerged pending final CodeQL status and owner approval.
- Audited all 66 repository HTML pages. Removed direct Google Tag Manager script loading and inline gtag bootstrap from every page that contained it. The protected `site-header.js` was restored unchanged. New `analytics-consent.js` defaults analytics/ad consent to denied, injects GTM only after explicit analytics opt-in, and adds a persistent Privacy choices link that resets the stored choice so visitors can withdraw/change consent; reject/essential choice does not load GTM.
- Added `tests/analytics-consent.test.py` and extended Cloudflare Pages validation to run it for HTML and shared-header changes. Automated source test and CI still need to run before merge.
- Audit found the customer paid-onboarding Retell `/create-agent` request omits `data_storage_setting` and `data_storage_retention_days`. Retell documents omitted defaults as storing everything and indefinite retention. The public demo-agent path uses `basic_attributes_only`. Worker webhook handling separately persists transcript, summary, recording URL and raw payload in D1, so provider settings alone do not govern Star69AI copies.
- No customer SMS-send/STOP/HELP route or outbound AI-call campaign route was found in the Worker route inventory. Discovery form fields only record requested use cases; they do not implement these features. Admin marketing workflow is email-only, with active-status suppression, a seven-day follow-up interval, daily cap and unsubscribe confirmation.
- **Do not activate paid customer agents, recording/transcription, SMS or outbound AI calling until per-customer consent, data retention/deletion, provider settings and caller notice controls are implemented and tested.** Keep billing fail-closed as already documented.
- No production Worker, D1, Retell account, customer data, billing, DNS or phone configuration changed in this branch.

---

# Production correction batch — 2026-12-04 — CLOUDFLARE PAGES LIVE / RETELL DEMO WORKER DEPLOYED

- **Frontend production state:** Cloudflare Pages project `star69ai-web`, GitHub source `hisjarman/star69ai`, production branch `main`; both `star69ai.com` and `www.star69ai.com` are attached and report domain status `active`. Latest verified Pages production deployment is `c327ace9-88c1-4abf-8028-e3fc92aca782`, triggered by main commit `f23b4b3434a5afe6947b73f4824f7f003bc2fe94`, successful at 2026-12-04 15:48 UTC. The preceding deployment `45008bde-64a2-444b-8584-19c0938435f4` also succeeded from merge commit `589f34c25b4825af5b8042452e76b5dc2103ab74`.
- **Website DNS:** apex and www CNAME records target `star69ai-web.pages.dev` (DNS-only). Existing mail MX/SPF, Clerk identity records and `api.star69ai.com` Worker record are separate and must not be changed during website work.
- **PR #386 merged and deployed:** merge commit `589f34c25b4825af5b8042452e76b5dc2103ab74`; head `20790034fbacfa756012d8fec1959839612e6e02`. Retell phone-order workflow validation, unified membership billing validation and CodeQL all passed.
- **Production Worker deployment:** Worker `avr-platform-api` now serves version `74311335-b339-40f0-bca2-16b72d18f3b4`, deployment `28ed96ec-98f2-41bd-a4ee-30fa5082bfce`, with 100% traffic. Source was deployed from `main` commit above using the content-only endpoint. Post-deploy inspection confirmed all existing bindings remain present, including D1, AI, secrets, rate limiters and provider settings.
- **Retell demo correction now live:** exact allowlist for `+14698193737` and its mapped Retell agent; incoming agent and stored D1 mapping must match; call ID and caller number required; caller and line both rate-limited by existing 5-per-60-second limiter; demo calls capped at 180 seconds. Normal customer inbound checks, Call Shield, membership checks, usage reservations, Minute Vault and fail-closed behavior remain unchanged. A real external inbound call is still required to certify call completion end-to-end.
- **Billing remains fail-closed:** all customer-controlled billing paths require BOTH `CUSTOMER_CONTROLLED_BILLING_ENABLED=true` and `CUSTOMER_CONTROLLED_BILLING_LAUNCH_APPROVED=true`. The second approval binding is absent in production, so customer-controlled billing remains disabled despite the legacy flag being true. Do not publish the draft catalog or enable checkout. Eight catalog entries remain draft/non-public; no customer, billing-profile or membership records were found in the production audit.
- **Production safety:** no D1 data write, DNS edit, customer mutation, payment, phone purchase or assignment was performed in this correction. Stripe live catalog prices were previously verified against the approved $99 membership and minute-bundle schedule; PayPal sandbox end-to-end acceptance, authenticated customer/admin walkthrough, phone-order tenant isolation/manual fulfillment, payment/webhook/refund/dispute/replay, entitlement/ledger reconciliation, concurrency, 1,200-minute bundle margin approval and responsive browser QA remain launch gates.
- **External smoke test limitation:** the web inspection service could not access `https://api.star69ai.com/health`, and this execution environment could not resolve external DNS for a direct HTTP check; neither result proves the endpoint is down. The Worker route is present in deployed source, but HTTP health response remains unverified. A real browser/direct HTTP check and real inbound call are still required for certification.

---




# Mission Control command-center foundation — 2026-12-03 — IN REVIEW

- Founder authorized building and deploying the safe portions of a Retell-inspired customer command center.
- Added a five-group navigation structure (Build, Deploy, Data, Monitor, System) using existing working destinations only. Existing pages are relabeled/grouped; no unimplemented Live Monitoring, AI QA, Alerts, Contacts, Chat History, customer API or Webhook controls are presented as live.
- Added a dedicated Phone Numbers page that displays the existing tenant-assigned number list and explains the future purchase/assignment flow. It explicitly states self-service number purchasing is not enabled; no payment, Retell purchase, D1 write or routing change is initiated from this page.
- Added docs/COMMAND_CENTER_FEATURE_PARITY_ROADMAP.md with verified current capability inventory, desired navigation, provider/billing architecture, phone provisioning workflow, safety gates and phased roadmap.
- No Worker code, D1 schema/data, Stripe catalog/checkout, PayPal, Retell provider account, secrets, customer accounts, subscriptions, phone numbers or call routing were changed.
- Production billing gates from the 2026-12-03 sitewide pricing handoff remain in force. Do not enable customer checkout or number provisioning until end-to-end Stripe/PayPal, webhook replay/refund/dispute, entitlement, concurrency, tenant-isolation, legal, margin and authenticated browser QA pass.
- PR and CI status must be recorded after branch publication. Responsive browser QA and production UI verification remain outstanding.

---
# Site-wide pricing cleanup follow-up — 2026-12-03 — PR #380 MERGED / PAGES DEPLOYED

- Founder asked for a full production-readiness check and authorized proceeding. PR #379 was safely merged to publish the new public pricing explanation while explicitly keeping checkout closed.
- Follow-up audit found additional stale pricing copy not covered by PR #379: the customer-controlled pricing Insights article still described $39/$89/$149 memberships and no included minutes; capabilities footer still said $99 setup; client portal's legacy plan panel was missing the DOM ID that its JavaScript expected, so retired Starter/Growth/Pro choices could remain visible; the AI-versus-human Insights article and Learning Center billing guide repeated retired plan prices and old Minute Vault/overage rules; the managed-service footer retained the $99 setup fee and former AIVirtualReceptionist brand; partner portal described a $99 setup and legacy discount as if it applied to the new offer.
- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- No Worker code, D1 rows, catalog visibility, Stripe products/prices/webhooks, PayPal settings, customer data, subscriptions or call routing were changed in this follow-up. Production D1 also contains 17 unlinked call rows and 48 unlinked Retell event rows; the 48 events correspond to 16 public demo calls, with one additional older unlinked call row. These were preserved as demo history; no customer_id is attached.
- Current production D1 read-only check: eight catalog entries, all `status='draft'` and `is_public=0`; zero customer profiles, billing profiles, memberships, paid onboarding records and account-deletion requests. Six live Stripe price mappings are configured; the two PayPal prepaid catalog rows correctly have no Stripe price IDs. The 1,200-minute bundle still has margin review pending.
- Current production Worker `avr-platform-api`: version `2058fee4-438a-48ad-883d-020122b6e6f5`, deployment `cd12ce4d-3f70-404c-b277-b090a13b8143`, serving 100% traffic. Live setting `CUSTOMER_CONTROLLED_BILLING_ENABLED=true` is present; catalog draft/non-public checks still reject new catalog purchases. The governing implementation spec says the feature flag must remain OFF until all billing gates pass; reconcile this discrepancy before any catalog activation.
- Live Stripe read-only check: $99 monthly membership and five one-time bundle prices are active and match D1 amounts; live webhook is enabled and includes refund/dispute events; zero live subscriptions and no live payments were found.
- Stripe test mode has matching new-model products/prices, but no test webhook endpoint and no completed end-to-end test checkout/webhook lifecycle were found. PayPal sandbox checkout/capture/webhook and prepaid renewal/cancellation tests remain unverified.
- Activation blockers remain: Stripe/PayPal test-mode checkout and webhook delivery; refund/dispute/replay idempotency; monthly included-minute grants and prepaid monthly grants; bundle ledger and entitlement reconciliation; reservation concurrency; tenant isolation; legal cancellation treatment; 1,200-minute unit-cost/margin review; authenticated client/admin QA; responsive and measured contrast QA. Do not publish catalog rows or enable checkout until these pass.
- PR #380 merged to `main` by squash at `c77f6f903bcf654b38320280ae442665c72095ed`. GitHub Pages deployment run `47210562581` completed successfully. PR unified membership validation and legal readability checks passed; CodeQL on the merged main commit `c77f6f9` completed successfully. The subsequent handoff-only commit changed no application code. No production billing activation, catalog publication, Worker deployment, D1 write, customer migration, live payment or subscription change was authorized by this site-copy follow-up.

---

# Unified pricing website alignment — 2026-12-03 — PR #379 MERGED / PAGES DEPLOYED

- Founder requested the approved $99/month membership and optional minute-bundle model be aligned across the public pricing page, repository README and client Mission Control knowledge base.
- Historical fixed-minute bundle prices and Stripe Price IDs have been retired; do not reuse any historical package schedule. Current pricing is custom quantity at $0.33/base minute with a 10% bonus at 600+.
- Updated `pricing.html` to label the new prices as announced/not yet open for checkout while payment-provider, entitlement, refund/dispute and customer/admin QA gates remain incomplete. Changed minute-bundle CTAs from purchase links to demo-request links so visitors are not directed into an unpublished catalog.
- Updated `client/index.html` knowledge content to explain the new membership, setup and prepaid terms, no automatic overage/top-ups, included-minute reset, and the distinction between new-model terms and historical legacy customer agreements. Legacy-specific usage rules are explicitly labeled as legacy.
- Production D1 read-only verification: all eight catalog rows remain `status='draft'` and `is_public=0`. Six live Stripe mappings exist for the monthly membership and one-time bundles; the two PayPal prepaid rows have no Stripe price IDs. The 1,200-minute bundle metadata still marks margin review pending. No catalog row was published or changed.
- **Activation is intentionally blocked:** the governing unified membership specification still requires test-mode end-to-end Stripe/PayPal checkout and webhook tests, refund/dispute/replay checks, prepaid monthly allowance tests, purchase/entitlement reconciliation, concurrency and tenant-isolation tests, legal/cancellation treatment review, and authenticated client/admin QA. The $250 / 1,200-minute bundle also needs verified unit-cost/margin review. Do not set catalog rows public/active, enable checkout, deploy billing changes, or describe the model as purchasable until those gates pass.
- PR #379 merged to `main` by squash at `281b49bba74e9d9ff361abfc922d49bf8b61964f`. The merge changes only README, pricing page, client knowledge copy and this handoff; it does not change Worker code, D1, Stripe, PayPal, customer records or phone routing. GitHub Pages deployment run `47208729749` completed successfully; CodeQL run `47208731648` also completed successfully.
- Automated source-level assertions and browser/provider checks must be recorded after the PR is opened; responsive visual QA and real checkout tests remain outstanding.

---

# Billing checkout correction — 2026-12-03 — DUPLICATE SETUP CHARGE BLOCKED

- Found a critical mismatch in the customer-controlled initial membership Stripe Checkout: it was adding a $69 Stripe setup line item even though the approved flow collects the setup fee separately through PayPal first.
- Corrected `cloudflare/platform-worker.js`: initial monthly membership checkout now requires a matching paid PayPal setup onboarding record with a non-null capture ID; Stripe checkout setup fee is zero and no setup line item is created.
- Added regression assertions to `tests/unified-99-public-checkout.test.py` to prevent the duplicate charge from returning.
- GitHub Actions after the correction: unified billing validation passed (JavaScript syntax, D1 migration/catalog smoke test and public checkout assertions); optional add-on catalog validation passed; protected homepage shell passed; legal readability passed. CodeQL was cancelled by workflow concurrency and has been re-run; confirm its new result before considering checks complete.
- Production Cloudflare Worker settings were inspected read-only. They still lack `STRIPE_PRICE_MEMBERSHIP_MONTHLY` and `CUSTOMER_CONTROLLED_BILLING_ENABLED`. Existing Stripe secret bindings are present but their values are intentionally not readable. PayPal client ID/secret bindings are present, but no test-mode PayPal lifecycle has been executed.
- Do not enable checkout, publish catalog rows, deploy this branch, or claim production-ready until test-mode Stripe and PayPal checkout/webhook/refund/dispute/replay tests, prepaid monthly grant tests, and authenticated client/admin QA pass. Production live catalog remains mapped but draft/non-public; legacy customers and routing remain untouched.
- Commit sequence: Worker correction `dc51f906b772bb97f6c81f4eb36f3d5bea75d9a9`; regression tests `7076ab5caa10e301f5711405c28536fd50808589`.

---

# Billing launch work — 2026-12-03 — provider prep completed, activation still gated

- Created six NEW Stripe TEST-MODE products with default prices matching the approved model. These are test-only and must never be copied into production D1:
- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
  - 50 minutes/$25: product `prod_Vk4IYjeQswzvF2`, price `price_1Uia9tHY3UnchZwdzJOQBPeg`.
- Historical fixed-minute bundle prices and Stripe Price IDs have been retired; do not reuse any historical package schedule. Current pricing is custom quantity at $0.33/base minute with a 10% bonus at 600+.
  - Historical fixed-bundle catalog ID retained for audit only; retired and must not be reused.
  - Historical fixed-bundle catalog ID retained for audit only; retired and must not be reused.
  - 1,200 minutes/$250: product `prod_Vk4IkdbcOPERgv`, price `price_1UiaA0HY3UnchZwdIw4GZRk9`.
- Updated existing LIVE Stripe webhook `we_1UXkHiHY3UnchZwdkwxWfqQe` at the existing production Worker URL, preserving its event list and adding `charge.refunded`, `charge.dispute.created`, and `charge.dispute.closed`. Endpoint remains enabled.
- No live price/product/customer/subscription/payment was created or changed. No test price IDs were written into production D1. No checkout feature flag was enabled and no Worker deployment/merge occurred.
- Remaining launch gates are real: the production Worker currently lacks the `STRIPE_PRICE_MEMBERSHIP_MONTHLY` secret binding expected by the public onboarding checkout path; customer-controlled billing feature flag is not present in production settings; test-mode provider prices have not yet been exercised through actual Checkout and webhook deliveries; PayPal test credentials/webhook capture and complete prepaid flow have not been verified; refund/dispute event delivery must be tested; minute-bundle cancellation treatment and final customer-facing terms are unresolved in the implementation spec. The spec explicitly prohibits activation until these gates pass.
- Do not enable production checkout or activate the catalog while the feature flag and the full end-to-end acceptance tests remain incomplete.

---

# Live Stripe catalog reconciliation — 2026-12-03 — MAPPED / BILLING STILL GATED

- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- Verified all six live Stripe prices are active, USD, and match the catalog amount; the membership is monthly recurring and the five bundles are one-time. Product metadata confirms no automatic bundle replenishment.
- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- Live Stripe currently reports zero subscriptions. The six mapped prices are live-mode objects; test-mode prices currently returned by Stripe are still the retired Starter/Growth/Pro catalog and do not validate the new $99 model.
- Production Worker settings currently do not include `STRIPE_PRICE_MEMBERSHIP_MONTHLY`, which PR #377's monthly onboarding checkout expects. Existing legacy price bindings are present but their secret values are not readable through the Cloudflare settings API. Do not assume the new membership checkout can work until the correct test/live binding is configured and verified.
- The production Stripe webhook is enabled, but its subscribed events do not include `charge.refunded`, `charge.dispute.created`, or `charge.dispute.closed`; PR #377 contains refund/dispute reconciliation code that will not receive those events until webhook configuration is updated and tested.
- `CUSTOMER_CONTROLLED_BILLING_ENABLED` remains OFF, all catalog items remain draft/non-public, and public onboarding remains demo-first. No production checkout activation, Worker deployment, webhook change, PayPal payment, customer migration or live subscription was performed.
- Next gates: create/verify new-model Stripe test-mode prices; configure the test Worker with the membership price binding; test PayPal setup-first and 6-/12-month prepaid capture; exercise Stripe subscription and one-time bundle checkout, webhooks, duplicate/replay, refunds/disputes, entitlement ledger, cancellation and tenant isolation; then review live secrets/webhook events and do separate production acceptance. Do not publish catalog rows or enable the feature flag until all gates pass.

---

# Public pricing and legal alignment — 2026-12-02 — REVIEW REQUIRED

- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- Public copy now states that included monthly minutes reset and do not roll over; prepaid terms grant 200 minutes each paid month rather than all term minutes upfront; additional bundles are one-time customer-initiated purchases; no automatic top-ups, recurring minute-bundle renewals or overage charges; calls stop when available minutes are exhausted.
- Removed expired 3FORFREE, old 25%/35% prepaid discount, old 5/10/15% AI Challenge discount and partner-discount claims from the FAQ/Terms disclosures. The AI Challenge is described as a learning game only.
- Preserved the legacy client dashboard's old plan and overage interface for existing customers with historical agreements. The customer-controlled billing panel remains the new-model interface; when the API reports it available, client JavaScript hides legacy usage/billing UI. This avoids rewriting legacy customer agreements while the new billing feature flag remains disabled.
- The approved homepage header/banner/navigation fingerprints were not changed; the protected-shell workflow passed. Legal readability checks passed.
- Unified membership validation workflow run 98 (`47028835757`) passed, including JavaScript syntax, migration/catalog smoke checks, prepaid and refund/dispute schema checks, and public pricing assertions. Legal readability workflow run 517 (`47028835755`) passed. Homepage protected-shell workflow run 168 (`47028835816`) passed. Optional add-on catalog validation run 47 (`47028835791`) passed. CodeQL run 307 (`47028835808`) was canceled during initialization; obtain a fresh completed CodeQL result before merge.
- Latest code/test checkpoint: `63b77b2e20570b1ed4995e6307a7bbecab28d7d6`; latest handoff update checkpoint: `0bf5e934d9bf82b6e6fa5e2c1c498dbfbc7f64c9`; implementation documentation update: `d0727411ff1514d1f794c45415cf81f9bcbe84b9`.
- No production Worker deploy, D1 migration, Stripe webhook configuration change, feature-flag activation, catalog publication, live payment, customer migration, PR merge or main-branch modification performed.
- Still not launch-ready: purchase-specific minute-lot accounting is required before automatic minute reversal on bundle refunds; refund cases are safely suspended for manual reconciliation in the meantime. Test-mode PayPal and Stripe end-to-end lifecycle tests, Stripe webhook event enablement, full-schema staging migration tests, Worker price binding/catalog mapping, prepaid period/entitlement tests against staging, service activation controls, browser/tenant-isolation/concurrency QA and unit-economics validation remain required.

---

# Stripe bundle refund and dispute handling — 2026-12-02 — REVIEW REQUIRED

- Added additive migration `cloudflare/migrations/20261208_stripe_bundle_payment_adjustments.sql` for idempotent minute-bundle refund adjustments and Stripe dispute case state.
- Added `charge.refunded` handling for customer-controlled charges. A refund is recorded against the matching minute-bundle purchase when available, the affected customer-controlled service is suspended, and the case is marked for manual reconciliation. The Worker deliberately does NOT debit the aggregate minute balance automatically because the current ledger does not yet track purchase-specific minute lots; subtracting from the aggregate could incorrectly consume minutes bought in a different transaction. Duplicate Stripe events are guarded by unique source-event/idempotency keys.
- Added `charge.dispute.created` and `charge.dispute.closed` handling. An open dispute suspends customer-controlled service and records the previous service/call state. A won dispute restores the prior state only if membership is still valid and the customer did not subsequently disable calls. A lost or unmatched dispute remains suspended/needs-review for manual reconciliation; it does not silently re-enable service.
- Stripe webhook endpoint configuration has NOT been changed. Before this code can receive these events, the Stripe endpoint must explicitly subscribe to `charge.refunded`, `charge.dispute.created`, and `charge.dispute.closed` in test mode first, then production only after separate approval.
- Added SQLite migration/uniqueness checks and regression assertions to `tests/unified-99-public-checkout.test.py`.
- Validation workflow run 82 (`47027727899`) passed: Worker/client JavaScript syntax, migration/catalog smoke checks, public checkout/onboarding tests, prepaid term migration and refund/dispute schema tests. CodeQL run 291 (`47027727915`) was in progress at last check.
- Latest implementation commit: `c4d476bc1dd57bab75dcc6587aa73e445fa7a361` (handoff documentation commit may advance the branch head).
- No production migration, Worker deployment, Stripe webhook change, feature-flag change, catalog publication, live payment, D1 production write, customer migration, PR merge or main-branch change performed.
- Remaining release gates: apply migrations 20261207 and 20261208 in isolated full-schema staging and test Worker integration; run Stripe test-mode refund/partial-refund/dispute lifecycle scenarios including consumed-minute shortfall and duplicate/out-of-order webhooks; configure/test PayPal OAuth/order/capture; configure Stripe membership price binding and D1 catalog mapping; finish admin service activation/reconciliation; complete pricing/legal cleanup and authenticated browser, tenant-isolation and concurrency tests; validate unit economics. Do not enable billing or claim launch readiness until these gates pass.

---

# PayPal prepaid monthly entitlement integration — 2026-12-02 — REVIEW REQUIRED

- Added additive migration `cloudflare/migrations/20261207_paypal_prepaid_membership_terms.sql`. It records the PayPal order/capture, amount, six-/twelve-month term, start/end, status and idempotency key, with unique provider references and a foreign key to the membership record.
- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- Updated the billing-profile lookup to expose an active prepaid entitlement and its true term anchors to the existing lazy monthly allowance grant helper. The grant helper therefore creates one 200-minute allowance per month inside the six-/twelve-month prepaid term, rather than granting 1,200/2,400 minutes upfront.
- Updated the call reservation membership guard to recognize a valid active PayPal prepaid term. Service remains disabled (`service_status='pending'`, `calls_enabled=0`) until live agent/number setup is explicitly completed; prepaid payment alone does not connect production calls.
- Added regression assertions and an in-memory SQLite migration/uniqueness test to `tests/unified-99-public-checkout.test.py`.
- Validation workflow run 73 (`47026888682`) passed: Worker/client JavaScript syntax, additive migration/catalog smoke checks, public checkout/onboarding assertions, and the prepaid migration/unique-capture test. CodeQL run 282 (`47026888732`) was still in progress at last check.
- Latest branch commit at this checkpoint: `b5892dae8217335e564545b30c4e50e727490bc8` (subsequent handoff update commit may advance the head).
- No production migration applied, Worker deployed, feature flag enabled, catalog published, live PayPal/Stripe transaction performed, customer changed, PR merged or main branch changed.
- Still outstanding: Stripe bundle refund/dispute reversal and webhook event coverage; provider test-mode transactions and webhook replay/idempotency; PayPal OAuth/order/capture verification with test credentials; D1 staging integration tests against the deployed schema; service activation/admin reconciliation path; full dashboard/public/legal pricing cleanup; authenticated browser and tenant-isolation/concurrency QA; Stripe Worker price binding/catalog mapping; margin validation. Do not enable checkout or call the system launch-ready until these gates pass.

---

# PayPal-first monthly onboarding correction — 2026-12-02 — REVIEW REQUIRED

- Updated the authenticated client subscription-start route to reject monthly Stripe Checkout unless the $69 PayPal setup payment has already been confirmed (setup_status='paid'). This closes the direct-route bypass that could previously create Stripe subscription checkout before setup payment.
- Updated the client onboarding checklist so monthly customers pay the $69 setup fee through PayPal first, then proceed to the $99/month Stripe membership checkout. Six-/twelve-month prepaid customers remain on the PayPal prepaid path with setup waived.
- Replaced the three stale Starter/Growth/Pro dashboard purchase buttons with the single $99/month Star69AI Membership button and updated the customer-facing payment explanation.
- Added regression assertions for backend setup gating, monthly checklist order, and the single-membership dashboard display.
- Working branch: fix/production-membership-pricing-and-checkout-2026-12-02; PR #377 remains the review vehicle. Latest patch commit: b1139e51df2ef8dfe609233c5938a2be876477a6.
- No merge, Worker deployment, D1 write, feature-flag change, Stripe/PayPal live payment, or production customer change performed.
- Validation status: GitHub Actions results are not yet available for the latest patch; no local browser test or live provider transaction was performed. The test file was extended but must still run in CI.
- Remaining launch blockers are unchanged: production Worker monthly Stripe price binding, billing catalog mapping/publication decision, prepaid monthly allowance scheduling/ledger integration, full membership/bundle reconciliation, Stripe refund/dispute handling, PayPal live OAuth/order/capture verification, Stripe test-mode checkout and webhook replay/idempotency, tenant isolation/concurrency tests, complete public/legal/dashboard pricing cleanup, and browser QA. Do not merge, deploy, enable checkout, or claim launch readiness until all gates pass.
- Existing legacy customer agreements, plans, balances, subscriptions and phone routing remain untouched.

---

# Unified membership legacy-overage isolation — 2026-12-02 — REVIEW REQUIRED

- New unified-membership onboarding records use the explicit `membership_99` customer plan key. Historical `starter`, `growth` and `pro` keys remain intact for legacy customers.
- Stripe subscription events identify the configured unified membership price as `membership_99`; webhook updates preserve that marker and its 200-minute allowance. PayPal prepaid capture activates the same marker and 200-minute allowance.
- The legacy overage invoice function refuses to create invoice items for `membership_99`. Its call-reservation overage cap is zero, and the legacy overage-card setup endpoint is blocked for unified members.
- New checkout acceptance evidence records no automatic overage rate or cap. Existing legacy customers are not mass-migrated.
- The public legacy checkout start route remains HTTP 410/demo-request-only. This hardens retained onboarding/webhook paths but does not make checkout live.
- Regression assertions added to `tests/unified-99-public-checkout.test.py`. No merge, Worker deployment, D1 write, feature-flag change or payment activation performed. Browser/provider acceptance remains outstanding.

---

# Optional Retell add-on catalog and competitive pricing — 2026-12-02 — DRAFT / REVIEW REQUIRED

- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- Working branch: feature/retell-optional-addons-catalog-2026-12-02, created from current main.
- Added additive migration cloudflare/migrations/20261206_optional_retell_addons_catalog.sql with 13 proposed recurring add-ons and 12 quote-only service entries. All entries are intentionally DRAFT/non-public with no Stripe IDs; migration is not applied to production.
- Proposed recurring prices: SMS Automation $9/mo; Website AI Chat $19/mo; Additional Phone Number $7/mo; Additional Concurrent Call $8/mo; Additional Knowledge Base $8/mo; Additional AI Receptionist $19/mo; Additional Business Location $29/mo; Calendar & Appointment Integration $19/mo; CRM Integration $39/mo; Intelligent Directory Operator $29/mo; Advanced Intelligence Reports $9/mo; Payment-Link Workflow $9/mo; Outbound Follow-Up Management $29/mo.
- Quote-only services cover voice cloning, custom AI workflows, custom business/API integrations, restaurant reservations, custom APIs/webhooks, additional call flows/departments, dedicated Cloudflare AI Worker resources, custom analytics, custom website chat, priority support, complex multi-location routing, and advanced Retell usage features (denoising, guardrails, PII removal, QA, batch outbound, branded outbound and verified phone numbers).
- Updated the pricing page add-on section to distinguish included membership capabilities, proposed priced extensions, usage-dependent Retell features and quote-only engineering. The page does not claim that the new add-ons are live or purchasable.
- Competitive benchmarks used: Rosie website texting $50/mo (25 conversations, then $1/conversation); Dialzara SMS agent $19/mo + $0.05/message; SimplAssist website chat $15/mo and SMS+chat $49/mo; extra phone number examples around $9-$10/mo. Retell public costs include $2/month phone number, $8/month extra concurrency, $8/month extra KB, $0.01/SMS, and per-use advanced feature costs.
- Critical payment-flow discrepancy discovered: the new customer-controlled Worker checkout currently adds the $69 setup fee as a Stripe Checkout line item, violating the founder's rule that setup is PayPal-only. The legacy onboarding flow creates Stripe membership checkout before PayPal setup, and its PayPal setup route requires plan_payment_status='paid' and hardcodes a $99 setup fee. The monthly path must be redesigned so PayPal captures $69 first, then server verification unlocks Stripe membership checkout; the prepaid path remains PayPal. This requires a separate tested Worker/D1/client-flow correction.
- Recurring add-on Stripe Checkout and entitlement reconciliation already exist in the Worker, but only for active memberships and recurring_addon catalog entries. The admin catalog tool can create inactive Stripe test products/prices and activate catalog items only after test-mode, tax and catalog-write gates are configured.
- Usage-priced items, fixed-price one-time service checkout, SMS usage metering, outbound usage metering and provider-cost reconciliation are not implemented by the current generic add-on checkout. Keep those services quote-only or unavailable until their billing/entitlement flows are built.
- Do not apply migration to production, create Stripe products/prices, enable catalog items, enable CUSTOMER_CONTROLLED_BILLING_ENABLED, deploy Worker, merge main or claim the new catalog is purchasable. Complete Stripe test-mode, provider-cost, tax, entitlement, webhook replay, refund/dispute, cancellation and browser QA gates first.
- Current Worker feature flag remains OFF and public onboarding remains demo-first. Existing customers, subscriptions, balances, legacy offers and phone routing remain untouched.

---

# Backend release completed — 2026-12-03 — WORKER DEPLOYED / BILLING GATED

- Founder explicitly requested the backend deployment after PR #375 was merged.
- Production Cloudflare D1 `avr-trust-lab` (`6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`) now has all four additive billing migrations applied in order:
  1. `20261202_unified_99_membership_billing.sql`
  2. `20261203_included_monthly_allowances.sql`
  3. `20261204_call_reservation_source_split.sql`
  4. `20261205_prepaid_membership_catalog.sql`
- Before migration, inspected production schema: no billing tables or new commission columns existed. Captured D1 Time Travel bookmark `00000202-00000000-00005135-a06bc270f6b36bfc1c8024fb31fb6a42`.
- Migration DDL was first exercised in isolated staging databases with no production customer data. All four migrations completed successfully against a full base `cloudflare/schema.sql` schema plus the actual existing `partner_commissions` table shape. This is schema-level validation, not a full behavioral/concurrency test.
- Production post-migration verification confirms the nine expected billing/allowance/reservation tables exist, the three commission columns exist, and the eight catalog rows are present with `status='draft'`, `is_public=0`, and no Stripe Price IDs.
- Production customer counts after migration: 1 existing customer, 0 customer-controlled billing profiles, 0 customer-controlled memberships. No customer migration, subscription change, balance adjustment, or phone-routing change was performed.
- Uploaded current GitHub main source `cloudflare/platform-worker.js` (blob SHA `4356a9d5433359db1f0f8b2349303b13d463f586`) to the existing `avr-platform-api` Worker using the content-only update endpoint. Cloudflare created deployment `45ec484a-1b11-49fb-a7aa-9136f33ef641`, version `0a2fa244-5743-4d2d-8b8b-dbea4b7e8bc0`, routing 100% of traffic to the new version. Existing D1 binding and secret binding names were preserved.
- `CUSTOMER_CONTROLLED_BILLING_ENABLED` remains absent/OFF. No new Stripe Price IDs are configured. Catalog remains draft/non-public. Public checkout remains demo-request-only. No live Stripe/PayPal activation occurred.
- Important client portal behavior: the new customer-controlled billing panel code is published, but the Worker feature flag remains OFF. Existing/legacy customers therefore continue to see their existing legacy billing experience; the new membership dashboard is not yet exposed. This is deliberate until authenticated test-account, tenant-isolation, reservation concurrency/replay, prepaid allowance, refund/dispute and checkout tests pass.
- The Cloudflare control plane confirms deployment at 100% traffic. Direct HTTP health-route verification and authenticated browser QA with a customer test account were not available in this session; do not claim those tests passed.
- Isolated DDL smoke-test databases created for this release:
  - `avr-trust-lab-billing-staging-20261202` — minimal migration DDL test.
  - `avr-trust-lab-billing-fullstage-20261202` — base schema plus migrations; no production data.
- Next release gates: verify live Worker health and authenticated dashboard in browser, perform tenant isolation and reservation/concurrency/replay tests, complete Stripe test-mode and prepaid month-boundary/refund/dispute tests, finalize purchased-minute cancellation wording, and validate provider contribution margins. Only then separately decide whether to enable the customer-controlled billing flag and publish catalog prices.

---

# Backend deployment preflight — 2026-12-02 — BLOCKED BEFORE PRODUCTION CHANGE

- Founder requested the backend deployment after PR #375 was merged. Production deployment has not yet been performed.
- Cloudflare production Worker `avr-platform-api` is currently deployed with source annotation commit `8393a20b1d2f9acb6757a580b47360215b355e0e` and is bound to D1 database `avr-trust-lab` (`6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`). The latest merged Worker source in GitHub main is `cloudflare/platform-worker.js`, blob SHA `4356a9d5433359db1f0f8b2349303b13d463f586`; it has not been uploaded to production.
- Production D1 inspection confirms the new billing tables are absent: `avr_billing_catalog`, `avr_customer_memberships`, `avr_included_minute_periods`, `avr_included_minute_ledger`, and `avr_minute_reservations`. The three new commission columns are also absent. The production database currently has 47 tables and retains the legacy schema.
- The Worker setting `CUSTOMER_CONTROLLED_BILLING_ENABLED` is not configured, so the feature remains OFF. No Stripe/PayPal price IDs for the new catalog are configured; no payment activation occurred.
- Created isolated D1 database `avr-trust-lab-billing-staging-20261202` (`5857fd69-d3a7-4b6b-b9ff-f9c978dbf250`) with no production data. Applied all four billing migrations there against minimal prerequisite stub tables (`avr_customers`, `partner_commissions`); all four DDL runs succeeded. This verifies migration syntax and basic DDL ordering only; it is NOT a full clone of production schema or an end-to-end Worker integration test.
- Captured production D1 Time Travel bookmark before any production change: `00000202-00000000-00005135-a06bc270f6b36bfc1c8024fb31fb6a42`.
- Stopped before production migration/deployment because the approved release handoff requires a full compatibility test against the existing schema, reservation/concurrency/replay validation, and a rollback-ready release. The current staging database does not contain the full production schema or Worker bindings. Deploying the new Worker against production D1 now would expose unverified paths and could break the client billing API.
- Next required: create a production-schema staging clone (schema-only export/import or equivalent), run full migrations and Worker compatibility/tenant-isolation/reservation tests, prepare a reviewed rollback, then apply production migrations and deploy the Worker with the feature flag OFF. After authenticated customer dashboard QA, separately decide whether to expose the new customer-controlled dashboard to new accounts. Do not enable live checkout or migrate existing customers.

---

# Merge and release status — 2026-12-02 — PR #375 MERGED

- Founder explicitly authorized merge and deployment. PR #375 was squash-merged to `main` as commit `e348a2fbae4ced7c445e8addb05fcd5e3ab01885`.
- GitHub Pages is configured in this repository to publish the repository root from `main`; the merge therefore triggers the normal Pages publish path. The live custom-domain content could not be independently fetched/verified during this session, so do not claim browser-level deployment verification.
- This merge does NOT deploy `cloudflare/platform-worker.js` or apply D1 migrations. Keep production Worker deployment and D1 migrations gated until schema compatibility, migration review, reservation/concurrency/replay tests and rollback readiness are established. In particular, do not deploy the Worker against production D1 before the additive migrations are applied in a controlled release.
- `CUSTOMER_CONTROLLED_BILLING_ENABLED` remains OFF; catalog entries remain DRAFT/non-public with no Stripe price IDs. No Stripe/PayPal live activation, customer migration, balance adjustment, or phone-routing change was performed.
- The public checkout remains demo-request-only; it does not collect payment or activate subscriptions. Existing customer offers, accepted agreements and legacy balances remain unchanged.
- Pre-merge checks passed on PR #375: Unified membership billing validation, Legal readability checks, and CodeQL. Post-merge push-triggered Legal readability and CodeQL runs were still in progress at the time of this note.
- Follow-up: verify GitHub Pages deployment and run responsive/browser QA; complete Stripe test-mode checkout, prepaid allowance, refunds/disputes, webhook replay and concurrency acceptance before any billing launch.

---

# Unified $99 membership and customer-controlled billing — 2026-12-02 — IMPLEMENTATION / REVIEW REQUIRED

- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- Governing commercial specification and launch gates: docs/UNIFIED_99_MEMBERSHIP_BILLING_IMPLEMENTATION.md.
- Dedicated working branch: feature/unified-99-membership-checkout-billing-2026-12-02; draft PR #375. Based on current main. No merge or deployment.
- Reconciled and three-way ported the non-conflicting customer-controlled billing foundation from PR #357 onto current main, preserving newer main changes. Worker, client JS/CSS, client billing panel, admin catalog page/JS, and admin navigation were integrated. PR #357 remains open; do not merge it independently while this successor PR is under review.
- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- Updated pricing and fair-pricing pages on this branch to present the approved target model. Updated public checkout.html/checkout.js to a demo-first intake showing the new membership model; aligned get-started.html to the same pricing. No payment is collected on these public forms.
- Worker feature flag CUSTOMER_CONTROLLED_BILLING_ENABLED remains OFF. Added a separate included-minute period table and append-only ledger plus Worker logic to idempotently grant the current 200-minute period for an active membership (using the Stripe term anchor; current monthly slice within a multi-month interval). The grant is created lazily when billing balance is read, not by a cron job.
- The call reservation path now reserves the included allowance first and uses purchased Minute Vault seconds only for the remainder. Settlement debits the included period first, then purchased seconds; unused reservations are released to their original source and unreserved overruns remain disputed. Added D1 reservation-source columns and schema smoke-test coverage.
- Unused included minutes are marked expired at the paid-month boundary; in-flight reservations remain assigned to their original period and unused reserved seconds are not carried into the next month. The customer billing API/client panel now display included minutes and reset date separately from purchased Minute Vault balance.
- Public onboarding update (2026-12-02): `checkout.html/checkout.js` show the unified single membership and submit a demo request only; `get-started.html` is aligned to the same pricing. No public payment is collected. `/api/public/checkout/start` rejects new legacy-plan purchases (HTTP 410); legacy capture/resume endpoints remain for already-created in-flight sessions.
- The authenticated customer-controlled checkout is still gated: draft catalog only, no Stripe price IDs, feature flag OFF. Do not claim new model is purchasable or activate payments until test-mode and legal/entitlement acceptance criteria pass.
- Still outstanding: refund/dispute reversals, prepaid renewal boundary and cancellation handling, admin reconciliation, authenticated customer payment test-mode verification, final legal wording, payment provider tests, and true concurrency/replay tests. Do not enable the flag.
- Critical remaining work: prove included-first reservation/settlement with concurrency and webhook replay tests; complete refund/dispute reversals and prepaid term boundary/renewal tests; verify $69 setup and prepaid waiver through Stripe test-mode checkout; convert and test the authenticated customer payment journey once test price IDs are configured; reconcile webhook grants/refunds/disputes and usage reservations; finish terms, admin reconciliation and Stripe/PayPal test-mode coverage.
- Existing customers, accepted agreements, subscriptions, balances, phone numbers and routing remain on their legacy path. No migration or balance adjustment is authorized.
- Cost/margin review for the $250/1,200-minute bundle and legal confirmation of cancellation treatment for unused purchased minutes remain launch gates.
- Implementation approval does NOT authorize merge to main, Worker deployment, production D1 migration, Stripe live-mode activation, PayPal live checkout, customer migration, balance adjustment or phone-routing changes. Those require separate explicit founder approval.
- Do not claim the new model is published, purchasable, billable or active until every acceptance criterion is verified.
---

# Owner correction — pull-down only, working Explorer link and single-experience widget — 2026-12-02 — REVIEW REQUIRED

- Remove the desktop top-edge hover timer and signal rail. Discovery is a deliberate pull-down, not mouse proximity. Touch users pull down at the top edge after arrival; desktop users can click-drag down from the top edge. Both require a downward movement of at least 84px and reveal the same classified transmission.
- The classified transmission must be clickable. Its prior CSS set `pointer-events:none` on the entire message, which prevented the Explorer Command Deck link from receiving clicks. Set pointer events to auto on the transmission surface and preserve the link's normal navigation to `/command-center.html`.
- Replace the long side-by-side homepage Mission Control/live-call embeds with one **Explore Mission Control + live call** action. It opens a focused dialog offering two choices; only the selected Mission Control or live-call iframe loads. Visitors can return to the choices and switch experiences without showing both widgets at once.
- Scope: homepage markup, homepage interaction JS/CSS, the existing live-demo dialog stylesheet, this handoff and the protected header design lock. No shared menu, arrival artwork/timing, Worker, D1, billing, Retell, phone routing or customer data changes.
- Validation still required: source assertions and GitHub Actions; browser QA at 360px, 768px and 1280px; verify touch pull-down, desktop mouse drag, transmission link navigation, both widget choices, microphone permission, close/back behavior and reduced-motion handling. No browser or live Pages deployment is claimed before verification.
- Branch: `fix/homepage-pulldown-and-experience-widget-2026-12-02`. Review required; do not merge without explicit founder approval.

---

# Owner-approved arrival departure and desktop Easter egg — 2026-12-02 — REVIEW REQUIRED

- Founder direction: after the spaceship lands, the flag appears, and the homepage completes its slow upward glide, the spaceship must lift off and fly out of view and the planted flag must fade/lift away. Neither may remain over homepage hero text or calls to action.
- Implementation: the arrival overlay waits for the banner page-rise transition to finish (with a bounded fallback), then animates the ship upward and off-screen and removes the overlay. The planted marker lifts/fades away at the same time. Reduced-motion users receive a brief non-animated removal.
- Desktop discovery: hovering the mouse at the top edge for 750ms lights a subtle signal rail and reveals the same classified transmission used by mobile pull-down. Moving away cancels the hold. Mobile touch pull-down behavior remains.
- Preserved: original ship arrival route, flag pop, 1.8-second page-rise choreography, panorama, homepage text, greeting, normal scrolling, shared navigation, Explorer Command Deck destination and 12-second transmission duration.
- Scope: homepage arrival JS/CSS, homepage interaction JS/CSS, cache-busting references, this handoff and the protected design lock. No Worker, D1, billing, Retell, customer records or shared menu behavior changes.
- Validation required: source checks, protected-shell workflow fingerprint update, browser QA at desktop 1280px, tablet 768px and mobile 360px; verify ship/flag departure occurs after the page rise, no hero-text obstruction, mouse-edge discovery, mobile pull-down and reduced-motion behavior. No visual or live deployment claim until these are tested.
- Branch: fix/homepage-arrival-departure-desktop-easter-egg-2026-12-02. Review required; do not merge or deploy without explicit founder approval.

---

# Owner-approved hidden Explorer Command Deck and Navigator tour — 2026-12-02 — REVIEW REQUIRED

- Founder direction: turn the pull-down banner discovery into a gateway to a hidden, visitor-facing Explorer Command Deck, with the existing Cloudflare AI Worker serving as the visitor's personal Navigator and tour guide.
- Entry: the classified transmission now includes an **ENTER THE EXPLORER COMMAND DECK** link to `/command-center.html`. The transmission remains temporary but stays visible for 12 seconds to allow time to choose the link. The normal homepage and shared menu remain unchanged.
- Experience: the new noindex page presents four interactive stations—Communications, Intelligence, Call Shield and Operations—plus direct links to live demos and a custom demo request. It uses the existing Star69AI visual system and existing Navigator/receptionist artwork.
- AI: the page posts visitor questions to the existing `https://concierge.star69ai.com/api/chat` endpoint. The Worker source now supports a server-side `command-center-tour` mode that gives Navigator a grounded tour persona and verified capability boundaries. Chat history is held in page memory only and is not persisted by the page. Existing Worker rate limiting (8 requests per 10 minutes) remains in effect.
- Brand language: the public experience is named **Explorer Command Deck** to distinguish it from the internal-only **Command Center** term. **Navigator** is the AI guide; the Star69AI AI receptionist remains the service being demonstrated.
- Deployment boundary: website files publish with GitHub Pages after an approved merge. The Worker source change is separate and must be deployed to the existing Concierge Worker in Cloudflare before the dedicated tour-mode system prompt is active. Until that Worker deployment, the page still sends a clear tour instruction to the existing concierge endpoint, but the server-side tour-mode guardrails are not active.
- Scope: public static page and its CSS/JS, homepage transmission CTA, homepage asset cache-busting, and Concierge Worker source only. No D1 schema/data, customer records, authentication, billing, Retell agents, phone routing, or customer settings are changed.
- Validation: source-level inspection only. Browser QA at 360px, 768px and 1280px, real Worker endpoint test, keyboard/accessibility review, reduced-motion review, and post-merge Pages/Worker deployment verification remain outstanding. Do not claim the page or tour is live until both deployment paths and end-to-end chat are verified.
- Branch: `feature/pull-down-banner-easter-egg-2026-12-02`; PR #372. Review required; do not merge without explicit founder approval.

---

# Owner-approved removal of homepage banner tagline and supporting line — 2026-12-02 — REVIEW REQUIRED

- Founder direction: remove the visible “COMMUNICATIONS, EVOLVED.” banner headline and “YOUR BUSINESS’S COMMAND DECK FOR EVERY CUSTOMER CONVERSATION.” supporting line.
- Implementation: remove the banner signature content and its redundant accessible label from the homepage markup. Keep the panoramic artwork, glass/scan treatment, spaceship and flag arrival, greeting, pull-down rediscovery gesture and secret transmission unchanged.
- The Star69AI wordmark and shared utility-row status remain; this request applies only to the two-line text over the homepage panorama.
- Validation: source-level markup check only. Responsive visual QA and GitHub Pages deployment verification remain outstanding.
- Branch: feature/pull-down-banner-easter-egg-2026-12-02. Review required; do not merge without explicit founder approval.

---

# Owner-approved pull-down banner rediscovery and hidden transmission — 2026-12-02 — REVIEW REQUIRED

- Founder direction: after the spaceship/flag arrival and upward page glide, visitors must be able to pull down from the top edge on touch devices to restore the complete panoramic banner.
- Implementation: a deliberate vertical pull-down of at least 84px, begun within the top 150px while the page is at scroll position 0, removes the banner's negative flow margin and restores the full original panorama. Normal scrolling and gestures elsewhere remain unchanged. The interaction is available only after arrival completion and only once per page view.
- Easter egg: successful rediscovery reveals a brief accessible “CLASSIFIED TRANSMISSION // CREW ACCESS GRANTED” message: “You found the hidden signal. Welcome aboard, explorer.”
- Scope: homepage-only CSS/JS and asset cache-busting references in index.html. No changes to shared header/menu, visitor ship/flag animation, arrival timing, greeting logic, protected visitor-arrival assets, backend, billing, provider configuration or customer data.
- Validation: source-level review only. Touch-device gesture QA, reduced-motion QA, desktop/tablet/mobile visual checks at 360px, 768px and 1280px, and GitHub Pages deployment verification remain outstanding. Do not claim live until verified.
- Branch: feature/pull-down-banner-easter-egg-2026-12-02. Review required; do not merge without explicit founder approval.

---

# Homepage banner signature right alignment — 2026-12-02 — REVIEW REQUIRED

- Founder direction: move the **COMMUNICATIONS, EVOLVED.** headline and **YOUR BUSINESS’S COMMAND DECK FOR EVERY CUSTOMER CONVERSATION.** supporting line together to the right side of the screen.
- Implementation: right-align the banner signature within its existing full-width content frame, including right-aligned text and right-edge flex alignment. Keep its existing banner-relative vertical position, high-layer overlay, typography, contrast treatment and responsive padding.
- Preserve the shared header/menu, spaceship and flag animation, arrival timing, panorama dimensions/artwork, page-rise choreography, greeting and all other homepage content.
- Changed file: homepage-first-impression.css. No HTML, JavaScript, backend, provider, billing or customer-data changes.
- Validation: source-level selector review only; desktop/mobile browser visual QA at 360px, 768px and 1280px and post-merge Pages verification remain outstanding. Do not claim deployed until verified.

---

# Star69AI homepage telemetry, brand signature and panorama sharpness — 2026-12-02 — REVIEW REQUIRED

- Founder direction: place **● STAR69AI SYSTEM ONLINE** immediately after the logo in the top shared utility header, followed by **ONBOARDING BAY OPEN**. The wording is a Starfleet-inspired onboarding invitation, not a claim of measured agent uptime or guaranteed availability.
- Homepage banner signature: **COMMUNICATIONS, EVOLVED.** followed by **YOUR BUSINESS’S COMMAND DECK FOR EVERY CUSTOMER CONVERSATION.**
- Preserve the approved full 3840:1645 assets/image_hero.webp artwork and the PR #369 arrival sequence. The image file is unchanged from the prior revision; the glass overlay blur was removed to prevent softening the artwork, while its translucent tint remains. The image layer now uses the matching full-image aspect ratio rather than a crop.
- The top status row is an explicit owner-requested change to protected shared header presentation. The existing menu, destinations, login controls, footer and interior-page behavior must remain unchanged. Update the protected file fingerprints in the same PR.
- Branch: design/crew-intake-header-and-crisp-panorama-2026-12-02; PR #370 (https://github.com/hisjarman/star69ai/pull/370). Changes are review-only until founder approval. Do not merge or deploy without explicit approval.
- Required QA: 360px, 380px, 700px, 768px and 1280px; verify logo/status/menu/login fit, no horizontal overflow, contrast, full panorama sharpness, flag/ship sequence, reduced-motion behavior and Pages deployment. Browser/device QA has not yet been performed.

---

# Homepage greeting pulled up over panoramic banner — 2026-12-02 — REVIEW REQUIRED

- **Owner direction:** Move the visitor greeting up so it begins immediately after the compact Mission Control menu line. Pull the homepage content upward over the banner; do not leave the panoramic banner as a separate block that pushes the page down.
- **Implementation on review branch:** homepage-cinematic-banner.css positions the original full-width 3840:1645 artwork as an absolute homepage-only background layer at the top of the page. The shared utility menu remains in normal flow above the greeting, with a homepage-only translucent glass surface. The greeting and main content render above the artwork. The upper homepage hero surface is translucent so the image remains visible through the overlapping area.
- **Image treatment:** Keep /assets/image_hero.webp intact and proportional. Do not shrink, crop, stretch or replace it. The banner no longer reserves its own document-flow height; this is what pulls the greeting and page upward.
- **Preserved behavior:** No changes to shared header JavaScript/CSS, menu labels/routes/buttons/interactions, visitor greeting logic, visitor ship route/timing, planted flag, reduced-motion behavior, footer, interior-page headers or other pages.
- **Files changed:** index.html (stylesheet cache-busting references only), homepage-cinematic-banner.css, homepage-first-impression.css, .github/workflows/protect-approved-header.yml, project-context/STAR69AI_HEADER_DESIGN_LOCK.md, and this handoff.
- **Validation:** Source-level layout/fingerprint checks only. Browser visual QA at 360px, 768px and 1280px, greeting/visitor-ship verification and actual GitHub Pages deployment verification remain outstanding. No live appearance change is claimed.
- **Release gate:** This is a revision of PR #366 on homepage/glass-film-banner-2026-12-02. Review the updated diff and CI. Do not merge or deploy without the founder's explicit approval.

---

# Six additional service demo-agent specifications — 2026-12-01 — PLANNED, NOT PROVISIONED

- **Founder approval:** Prepare demo-agent plans for pest control, locksmith, appliance repair, towing/roadside assistance, moving, and junk removal.
- **Specification:** Added `docs/DEMO_AGENT_EXPANSION_PLAN.md` with each profile's demo business identity, personality, opening greeting, qualification questions, escalation boundaries, sample conversation, build phases, and acceptance checklist.
- **Release boundary:** The existing public live-call selector remains roofing, plumbing, and HVAC only. These six profiles are planning specifications, not provisioned Retell agents and not approved customer onboarding categories.
- **Safety/product-truth:** No technical/professional advice, hazardous-material determinations, lock-bypass instructions, invented estimates, confirmed bookings, dispatches, or guarantees. Each demo must make clear that no real service order, booking, dispatch, estimate, payment, or business-system update is created.
- **Provisioning gate:** Create agents only in the authorized Retell environment; keep credentials out of Git; use real provider IDs only through the approved configuration path. Add public cards only after agent publication, API mapping verification, actual call/transcript/mute/end testing, disclosure review, and responsive/accessibility QA at 360px, 768px, and 1280px.
- **No backend changes:** This planning addition changes no Worker, D1, public demo API, provider agent, customer data, phone routing, billing, or live demo selector.
- **Current status:** Documentation only. No new agents have been created, published, tested, or deployed. PR #364 remains open for review; do not merge or deploy without explicit founder approval.

---

# Homepage full product showcase and initial onboarding scope — 2026-12-01 — REVIEW REQUIRED

- **Founder direction:** Replace the small homepage dashboard mockup with the full interactive Mission Control tour already used on the demos page, displayed side by side with the live AI receptionist call experience on desktop. The primary homepage button now reads **Discover Your Business** and links directly to `get-started.html`.
- **Homepage implementation:** The hero is now a single-column value proposition and discovery CTA. A new product showcase embeds two focused views of `demos.html`: `?embed=dashboard` shows the full interactive portal tour; `?embed=call` shows the live voice demo. Same-origin height messages resize the frames to their content. The layout stacks on narrower screens. The old compact, illustrative homepage dashboard has been removed.
- **Demo industry scope:** The public live-demo selector and its browser profile map now show only roofing, plumbing and HVAC, which are the three local-service demo profiles currently represented in the public page. Dental, real estate and hotel are removed from the visible live-demo examples. No provider agents or Worker settings were changed; no new demo profile was fabricated without a provisioned live agent.
- **Initial onboarding scope:** The discovery form and public Industries playbook now focus on U.S.-based home services, contractors/property services, cleaning, landscaping and basic automotive services. Healthcare/dental, legal, financial, insurance, real estate and hospitality examples were removed from the standard onboarding presentation. “Other” requests remain subject to manual eligibility review.
- **Compliance wording:** Public copy describes an administrative call-handling scope for local service businesses, not a claim that the underlying trades are unregulated. It states that the client remains responsible for trade licenses, insurance and technical work; each AI call configuration still requires review of applicable call notices, consent/recording preferences, data handling, provider terms and human escalation. This is website scope clarification, not legal advice, certification, attorney review or verification of every customer deployment.
- **Files changed:** `index.html`, `demos.html`, `demo-live.js`, `get-started.html`, `industries.html`, `README.md`, `homepage-first-impression.css`, `homepage-first-impression.js`, and this handoff.
- **No backend changes:** Public demo-agent provisioning, active Retell demo agents, Cloudflare Worker, D1, client authentication, phone routing, billing, Stripe and customer records are unchanged. The existing public demo-agent API may still return previously provisioned agent identifiers; only the public website's visible demo selector/profile map is narrowed in this change.
- **Validation required:** Run HTML/JS source checks, legal readability and homepage protected-shell checks. Browser QA remains required at 360px, 768px and 1280px; verify both embedded views load, dynamic iframe sizing, dashboard navigation, live call/microphone, discovery form submission, and actual Pages deployment. No such browser/provider test is claimed until performed.
- **Release gate:** Dedicated branch `homepage/full-mission-control-live-demo-discovery-2026-12-01` based on current `main` `7f4b52490ac63df876e54e99c6e35c211df4fcc8`. PR review required. Do not merge or deploy without explicit founder approval.

---
# Homepage first-impression redesign — 2026-12-01 — REVIEW REQUIRED

- **Founder direction:** The cinematic hero banner should perform its visitor-arrival moment, then minimize so it no longer dominates the homepage. Reassess the full first-screen hierarchy, make the real live AI receptionist call the most prominent action, and show an interactive preview of the actual client portal.
- **Working branch:** `homepage/live-first-compact-banner-dashboard-preview-2026-12-01`, based on `main` at `298974db8da5d90195fe43a3505e74a0fb2b6516`.
- **Homepage flow:** Preserved the protected homepage-arrival HTML block and its visitor spaceship/flag interaction. Added a separate homepage controller that listens for the existing visitor-ship animation to finish, then collapses the image banner (with a reduced-motion and timeout fallback). The fingerprint-protected visitor-arrival JS/CSS assets remain unchanged. The visitor greeting is now a compact strip instead of a second tall hero panel.
- **Hero hierarchy:** Replaced the long capability-tile panel and buried live-demo launcher with a concise managed-service promise, a primary “Talk to the live AI receptionist” action that opens the existing microphone-enabled live demo dialog, and a secondary custom-demo request link.
- **Dashboard preview:** Replaced the old static, lower-page dashboard preview (which was hidden inside “Explore the full Star69AI experience”) with a compact interactive portal preview beside the hero copy. Tabs use actual portal areas: Mission Control, Call activity and Receptionist Intelligence. The visual uses illustrative sample metrics and call records only; it is not connected to customer data or a signed-in account. It links to the full interactive portal tour on `demos.html`.
- **Scope:** Marketing frontend only. No live call endpoint, demo-agent configuration, client authentication, customer data, billing, Stripe, Worker, D1, Retell or phone routing changes.
- **Validation still required:** Browser visual QA at desktop/tablet/mobile; verify the banner collapse and visitor ship/greeting timing; test dashboard tab keyboard and touch interaction; open the live demo dialog and test microphone/call; confirm the dashboard-tour anchor; run automated checks and verify GitHub Pages deployment. Do not claim any of these checks passed until performed.
- **Release gate:** PR review required. Do not merge or deploy without the founder’s explicit approval.

---

# Demos page — live receptionist first and portal-matched interactive tour — 2026-12-01 — REVIEW REQUIRED

- **Founder request:** Put the actual live AI receptionist call experience first on `demos.html`; remove the misleading fictional dashboard that previously appeared before it; replace that dashboard with an interactive preview that resembles the real signed-in client portal and uses its real navigation labels.
- **Source of truth inspected:** `client/index.html`, `client/client.js`, `cockpit.css`, `demo-live.js`, `demo-center.css`, `dashboard-demo.css`, and the approved design/content standards. The actual portal navigation is Mission Control, Receptionist, Integrations, Plan & billing, Upgrades, Receptionist Intelligence, Call Shield, Call activity, Crew Support and Knowledge center. The live demo initializes from `/api/public/demo-agents`, starts a Retell web call through the public demo-agent call endpoint, requests microphone permission, and streams the live transcript when configured.
- **Changes on branch:** `demos.html` now places the live receptionist demo before the dashboard tour; updates page title/description and copy to describe a live AI receptionist and live call; changes the transcript label to LIVE TRANSCRIPT and start control to Start live call; replaces the old generic fictional dashboard with a portal-matched read-only guided tour. Added `demo-dashboard-tour.css` and `demo-dashboard-tour.js`. All ten real client navigation areas are clickable; page changes animate; sample cards, call records, chart and explanatory content are illustrative; preview action buttons never submit or change account data.
- **Accuracy safeguards:** The tour is labelled an illustrative preview, not a live customer account. No customer data, authentication, backend, phone routing, agent configuration, Stripe, billing, Worker or D1 behavior is touched. The live call still depends on an active demo agent, microphone permission, provider availability and the configured production demo service. The page does not claim a human agent is answering; it accurately says live AI receptionist.
- **Validation performed:** Source-level inspection confirms section order, real navigation labels, live-call wording, new CSS/JS asset references and removal of the old dashboard preview stylesheet/script. Responsive styles include desktop, tablet and mobile navigation; reduced-motion preference is respected. No browser visual test, actual microphone call, cross-device QA, or live custom-domain verification was performed in this change.
- **Release:** Working branch `demos/live-call-first-real-dashboard-tour-2026-12-01`; based on `main` at `1d1a9f667ffe0608c61d7e4a0e27ea84f30709c3`. PR review required. Do not merge or deploy without founder approval.

---

# Client portal offer-copy correction — 2026-12-01 — REVIEW REQUIRED

- **Issue:** The signed-in client portal still displayed the retired AI Challenge offer: 5%, 10% or 15% off monthly subscriptions for 12 months, together with the obsolete statement that secure reward redemption was not enabled.
- **Correct policy:** The AI Challenge is a learning game only. Completing levels earns on-device learning achievements; it does not award subscription discounts, coupons or billing credits.
- **Files updated:** `client/client.js` (dynamic billing-offer copy for monthly, prepaid and partner-attributed accounts); `client/index.html` (initial billing-offer text and setup-fee FAQ); `README.md` (published offer summary).
- **Copy behavior:** Partner-referral messaging no longer mentions AI Challenge rewards. Prepaid/partner incompatibility remains stated where applicable. The setup-fee FAQ now explains that verified partner discounts never discount setup and that the AI Challenge has no billing rewards.
- **Validation:** Source-level replacement checks confirmed the exact obsolete 5%/10%/15% redemption sentence is removed from the client portal files. Browser sign-in QA, authenticated customer-state checks and live Pages verification remain outstanding.
- **Release:** Working branch `fix/client-remove-ai-challenge-discounts-2026-12-01`; no merge, Pages deployment, Worker deployment, billing/catalog change, customer-record change or reward redemption was performed. Review through a PR; do not merge or deploy without founder approval.

---

# Published Insight — AI voice agent Google Calendar and CRM booking workflow — 2026-12-01

- **Article:** From Incoming Call to Booked Appointment: Connecting an AI Voice Agent to Google Calendar and Your CRM.
- **URL/slug:** https://star69ai.com/insights/ai-voice-agent-google-calendar-crm.html
- **Primary SEO keyword:** AI voice agent Google Calendar integration.
- **Audience:** Business operators and technical implementers.
- **Editorial angle:** Explain a secure, reliable workflow from caller intake through Google Calendar availability checks, confirmed event creation, CRM contact updates, duplicate prevention, reconciliation and human fallback.
- **Technical verification:** Google Calendar API documentation reviewed on 2026-12-01 for event creation, event insert scopes, FreeBusy queries, OAuth scope selection, incremental sync and push notifications. HubSpot official Contacts and Associations guides reviewed for contact creation/update and record associations.
- **Product-truth safeguards:** The article explains a general implementation pattern and does not claim that a native Google Calendar or specific CRM integration is currently active or included in Star69AI. It directs readers to verify provider compatibility, permissions and written service scope during the Mission Briefing.
- **Brand and editorial format:** Follows the Official Brand Language Guide and publication format; includes byline, publication date, reading time, original featured image, clickable TOC, implementation checklist, five FAQs, conclusion, CTA, technical references, internal links, Article/BreadcrumbList JSON-LD and Open Graph/Twitter metadata.
- **Files updated:** `insights/ai-voice-agent-google-calendar-crm.html`, `assets/ai-voice-agent-google-calendar-crm.webp`, `insights/index.html`, `sitemap.xml`, and this handoff.
- **Image:** Original generated Star69AI-style featured illustration optimized to 480 × 270 WebP (13.3 KB), with descriptive alt text and intrinsic dimensions.
- **Publication:** Editorial-only content committed to `main` under the user's explicit automatic-publication authorization. Main publication commit: `60d077b53b1fe19a23abec2385294237a1bbd330`; responsive-table follow-up: `c9c5072317725e3f4c90b4459ee0721ba73b7ec0`. GitHub Pages workflow run `46701257767` completed successfully, including build, report-build-status and Deploy to GitHub Pages. No application code, Worker, D1, authentication, billing, Stripe, phone routing, customer records or CRM/calendar credentials changed.
- **Validation:** Confirmed the slug was absent before creation; source-level checks pass for canonical URL, one H1, Article and BreadcrumbList JSON-LD, valid stored WebP asset, image dimensions/alt text, TOC anchors, responsive table wrapper, internal links, technical references, Insights card and sitemap entry. The canonical live URL is published by the successful Pages workflow, but direct HTTP/browser retrieval of the custom domain was unavailable in this execution environment; do not claim independent live-response verification.
- **Sources:** Google Calendar API create events, events.insert, FreeBusy, authorization scopes, incremental sync and push notifications; HubSpot CRM Contacts and Associations documentation.

---

# Published Insight — AI receptionist pricing without surprise bills — 2026-12-01

- **Article:** AI Receptionist Pricing Without Surprise Bills
- **URL/slug:** https://star69ai.com/insights/customer-controlled-ai-receptionist-pricing.html
- **Primary SEO keyword:** AI receptionist pricing.
- **Audience:** Small-business owners comparing managed AI receptionist services and trying to understand recurring service fees, usage charges and billing risk.
- **Editorial angle:** Explain the announced customer-controlled model in plain language: separate managed-service membership from purchased voice minutes; planned Minute Vault; customer-controlled spending; fair-use engineering allowances; separately quoted custom work; membership-only prepayment.
- Historical fixed-minute bundle prices and Stripe Price IDs have been retired; do not reuse any historical package schedule. Current pricing is custom quantity at $0.33/base minute with a 10% bonus at 600+.
- **Product-truth safeguards:** The article clearly labels the new model as announced future-state and not currently purchasable. Existing live checkout and accepted legacy terms remain in force. The planned Minute Vault has no balance cap or time-based expiration, but cancellation/termination treatment is not yet settled and is not promised by the article. No automatic top-up or metered overage by default. No fixed Professional engineering allowance or universal public hourly rate is claimed.
- **Fair-use explanation:** Routine support, onboarding, maintenance and Star69AI-caused corrections are not charged against the customer-requested engineering allowance. Excess/out-of-scope work requires a written scope, estimated engineer hours, deliverables, timing and customer approval before work begins.
- **Files updated:** `insights/customer-controlled-ai-receptionist-pricing.html`, `insights/index.html`, `sitemap.xml`, and this handoff.
- **Validation:** Source-level checks to verify canonical URL, one H1, Article/BreadcrumbList JSON-LD, TOC anchors, internal links, announced/not-yet-purchasable disclosure, membership-only prepayment, cancellation qualification, Insights listing and sitemap entry. No live checkout, billing, Worker, D1, Stripe or customer account changes.
- **Publication:** Editorial-only content committed to `main` at the founder's explicit request. GitHub Pages workflow and live custom-domain HTTP/browser rendering must be checked separately; do not infer deployment success from the Git commit.

---


# Visitor-focused customer-first pricing explanation — 2026-12-01 — MERGED / GITHUB PAGES DEPLOYMENT SUCCESS

- Working branch: `content/customer-first-pricing-benefits-2026-12-01`, based on current `main` at `5ebd140aeb5d8bbb0fe0b43f6dd6faf56d895267`.
- Refined the existing public `fair-pricing.html` page rather than creating a competing pricing URL. The hero now explains the customer benefit in plain language: managed service is separate from voice usage, customers choose voice capacity, the announced model is designed to avoid forced monthly minute bundles and automatic overage surprises.
- Added a prominent visitor-friendly benefits section covering separate membership and usage, customer-selected minute bundles, planned Minute Vault retention while eligible membership remains active and paid, planned call-stop at zero, $0 standard setup and membership-only six-/twelve-month prepayment savings.
- Added a clearly labeled illustrative example: $39 Essential monthly membership + a separately purchased $25 50-minute bundle = $64 initial total. The page explicitly says this is an announced future-price example, not a live checkout quote; it distinguishes recurring membership from one-time bundle purchase.
- Removed a duplicated upcoming-model disclosure while preserving the single explicit not-yet-available notice and the current published pricing section. Existing live pricing, checkout, Stripe catalog, Worker, D1, balances, subscriptions, customer data, partner commission and phone routing are unchanged.
- Homepage already links to `fair-pricing.html`; current pricing page also links to the explainer. The page remains canonical at `https://star69ai.com/fair-pricing.html` and remains in the sitemap; no duplicate page or new sitemap entry was needed.
- The announced model remains future-state. Do not imply new membership/bundle checkout, Minute Vault persistence, no-overage call-stop, $0 setup or prepayment offers are operational until the billing/service implementation is launched and verified. Current published offers remain the live order terms.
- PR #356 merged to `main` as squash commit `6becc69d4457c773118cf25a3a34ee3cf0f00f6e` after the legal-readability workflow passed. The follow-up handoff commit is `efe3002473730051fd971d5185e8e007c7a5b9bd`. GitHub Pages workflow run `46582794103` completed successfully, including the `Deploy to GitHub Pages` step. The source is deployed by GitHub Pages; direct custom-domain browser verification was unavailable in this check. Responsive browser QA and measured contrast checks remain to be completed.
---
# Announced customer-first pricing — 2026-12-01 — MERGED / DEPLOYMENT VERIFICATION PENDING

- Founder instructed publication of the new customer-first price sheet. PR #355 was merged to main as squash commit 8486c547011cfe12d5002debe3e2ab1df65fb6b0.
- Historical fixed-minute bundle prices and Stripe Price IDs have been retired; do not reuse any historical package schedule. Current pricing is custom quantity at $0.33/base minute with a 10% bonus at 600+.
- New-model standard onboarding/setup is $0. Six- and twelve-month prepayment savings apply to managed-service membership only; minute bundles are excluded. Exact discount percentages were not present in the retrieved approval record, so no percentage is advertised.
- The page labels these amounts as announced upcoming prices, not yet purchasable. Existing published offers and accepted orders remain the live terms until billing and service behavior are implemented and verified.
- The page reiterates separate membership vs. voice usage, no included minutes in memberships, no automatic overage, planned call-stop at zero, purchased-minute Vault treatment, $0 standard setup, and membership-only prepayment. These are future-state commitments, not claims that the new billing system is live.
- Updated fair-pricing metadata, table of contents and sitemap last-modified date. Existing live pricing page, checkout, Stripe catalog, Cloudflare Worker, D1, customer balances, subscriptions and partner commission rules were not changed.
- Source re-fetch from main confirms all announced price values and the not-yet-purchasable disclosure are present. GitHub Pages workflow/live HTTP verification could not be confirmed in this session; do not claim the custom-domain page has finished deploying.
- Responsive browser QA and measured contrast validation remain outstanding. Prepaid discount percentages remain unspecified; existing-customer transition and legacy balance protection remain separate implementation gates.
---

# Customer-controlled pricing explainer publication — 2026-12-01 — MERGED / DEPLOYMENT CHECK

- Founder approved merge and publication of PR #353. Merged to `main` as commit `76e1f2876463db252e959eb307bc92b9a384eff4` at 2026-12-01T02:37:54Z.
- Public explainer: `https://star69ai.com/fair-pricing.html`; homepage and current pricing page link to it; sitemap includes it.
- GitHub Actions confirmed the push-triggered `pages build and deployment` workflow started for the merge commit (run `46562532812`). At the time of this note, deployment was still in progress; do not claim live HTTP verification until the workflow succeeds and the URL is fetched successfully.
- The explainer explicitly says the customer-controlled membership + separately selected minute-bundle model is planned and not yet available for purchase. It contains no unapproved candidate prices. Existing live pricing, Stripe catalog, Worker, D1, customer balances, subscriptions and partner commission rules are unchanged.
- Source-level checks passed: one H1, one canonical URL, planned/not-live disclosure, no candidate prices in the new-model section, current-pricing link, homepage/pricing internal links, sitemap entry, and preserved current price section. Responsive browser QA and measured contrast verification remain outstanding.
- Next work: verify GitHub Pages deployment and perform live page QA; then implement the membership/bundle catalog and append-only Minute Vault ledger in separate reviewed changes. Cost validation and founder price approval are required before activating new prices. No silent customer migration or existing-balance reduction.

---

# Public customer-controlled pricing explainer — 2026-11-30 — REVIEW REQUIRED

- Updated on existing branch: `pricing/fair-pricing-customer-control-2026-11-30`, within PR #353. No new competing pricing branch or duplicate fair-pricing page was created.
- Expanded `fair-pricing.html` into a crawlable public explainer for the intended customer-first model: a managed-service membership separated from customer-selected voice-minute bundles; purchased service minutes retained in a Minute Vault while eligible membership remains active; no default automatic overage; clear usage and billing; and planned customer controls for membership, agents and phone numbers.
- The page explicitly labels the new model and customer controls as planned / not yet available for purchase. It links to the existing `pricing.html` for current offers and preserves the current production prices and terms as the source of truth until a separately approved migration is implemented.
- Added internal discovery links from the homepage's pricing journey and the current pricing page, refreshed the fair-pricing page metadata, and retained its sitemap entry with an updated last-modified date.
- **No candidate dollar amounts were published.** Candidate membership and bundle prices remain subject to verified Retell/telephony invoices, phone-number costs, payment fees, support costs and contribution-margin review. The $99 setup fee, Flex rate, discounts, prepaid offers and partner commissions remain unchanged until separately approved.
- No Stripe products/prices, checkout, Worker, D1 schema/data, client dashboard, partner commission engine, customer balances, subscriptions, phone numbers or production configuration changed.
- **Not live yet:** These edits are on the existing PR branch only. GitHub Pages publication requires founder approval to merge PR #353. Browser visual QA, SEO validation and live HTTP verification remain outstanding; do not claim the page is live or that the planned model is operational.
- Next: review the public copy and page layout; complete the commercial cost review and approve exact prices/policies; then implement and test the membership + bundle billing, Minute Vault ledger, zero-balance call-stop, customer controls, partner treatment, legal terms and legacy-customer migration in separately reviewable phases. Never merge or deploy without explicit founder approval.

---

## Published Insight — Managed AI receptionist without dedicated IT support — 2026-11-30

- **Article:** No IT Department? You Can Still Have a Managed AI Receptionist
- **URL/slug:** https://star69ai.com/insights/ai-receptionist-without-it-support.html
- **Primary SEO keyword:** AI receptionist without IT support.
- **Audience:** Small-business owners without dedicated IT staff and businesses whose internal IT resources are already occupied with core support responsibilities.
- **Editorial angle:** Explain the hidden work behind voice-agent ownership, distinguish no-IT and overloaded-IT customer profiles, define what a genuine managed service should include, and give buyers five provider-evaluation questions.
- **Article structure:** Byline/date/read estimate; introduction; linked table of contents; practical H2 sections; buyer checklist; five FAQs; managed-service CTA; related guides; editorial disclosure.
- **Brand and claims:** Presents Star69AI as a managed service, not DIY software. Describes configuration, testing and maintenance within an agreed scope. Does not claim to replace an IT department, guarantee staffing savings or outcomes, or imply every integration is included.
- **Files updated:** `insights/ai-receptionist-without-it-support.html`, `insights/index.html`, `sitemap.xml`, and this handoff.
- **Publication:** Editorial-only content committed directly to `main` at the user's explicit request to publish now, consistent with the established article-publishing workflow. No application code, Worker, D1, authentication, billing, phone routing or customer data changed.
- **Validation:** Canonical URL, title/description, one H1, Article and BreadcrumbList JSON-LD, TOC anchors, related internal links, Insights card and sitemap entry checked in source. No featured image was added. Live HTTP/GitHub Pages deployment, browser visual QA and measured contrast checks remain unverified and must not be inferred from source commits.

---


# Fair Pricing & Customer Control — 2026-11-30 — PLANNING / FOUNDER APPROVAL REQUIRED

- Working branch: `pricing/fair-pricing-customer-control-2026-11-30`, based on current `main` at `9fd33a5be469c6a4d65484dab1497b3a4299d15b`.
- Added `docs/FAIR_PRICING_CUSTOMER_CONTROL_LAUNCH_PLAN.md` as a planning artifact for a two-part managed membership + separately selected minute-bundle model, permanent purchased-minute Minute Vault, transparent billing, customer pause/cancel controls, agent deactivation, and phone-number retain/port-out/release controls.
- Audited current `pricing.html`, `checkout.html`, `terms.html`, `client/index.html`, `client/client.js`, `cloudflare/platform-worker.js`, `cloudflare/schema.sql`, `README.md`, `docs/PROMOTION_AND_PREPAID_UNIT_ECONOMICS.md`, `docs/knowledge-base/PRODUCT_TRUTH_AND_CLAIMS.md`, `docs/knowledge-base/QA_RELEASE_CHECKLIST.md`, and `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md`.
- Current production baseline remains Starter $149/300 minutes, Growth $249/600, Pro $399/1,200, Flex $0.65 per started minute prepaid, $99 monthly setup fee, 50% unused included-minute banking, 75% overage ceiling, and forfeiture of current Vault periods on cancellation. Existing public page, checkout, terms, Worker, and portal are coupled to this catalog.
- Existing portal exposes a Stripe Billing Portal link and view-only agent/number displays; it does not yet implement the full customer-controlled pause, agent deactivation, number release/port-out and preserved-credit workflow.
- Candidate new pricing in the plan is explicitly **NOT APPROVED FOR PUBLICATION**. The previous unit-economics document uses an illustrative $0.17/min cost assumption, not verified current invoices; the largest candidate bundle rates may be uneconomic. Actual Retell/telephony invoices, number rental, Stripe fees, support labor and usage mix must be verified before price approval.
- Existing customers require explicit grandfathering and an auditable Vault migration. No existing credit may be deleted or silently reduced; changed recurring prices require affirmative customer consent.
- The public fair-pricing explainer is updated on this review branch only; it is informational and clearly labels the new model as planned. No live price catalog, checkout, Stripe catalog, Cloudflare Worker, D1 migration, client dashboard, phone number or customer account has changed. No deployment or production configuration change.
- Next steps: founder approves final commercial rules and prices after cost review; then implement Worker/D1 ledger and service-control APIs, dashboard and checkout, public pricing/fair-pricing pages, legal terms and SEO as separately testable phases. Validate Stripe test-mode, provider lifecycle, ledger concurrency/reconciliation, legacy migration and responsive/accessibility behavior. Review via PR; never merge to main or deploy without explicit founder approval.

---

# Live industry demo agents — 2026-11-25 — REVIEW REQUIRED

- Working branch: `feature/live-industry-demo-agents-2026-11-25`, based on current `main` at `dd165cd1f63444492f09147a6efa2c52370ca4b3`.
- Replaced the scripted six-industry call simulator on `demos.html` with a Retell browser voice demo client. The studio supports roofing, plumbing, HVAC, dental, real estate and hotel demonstrations, microphone mute/end controls, connection state, elapsed call time and live transcript rendering when a Retell public key is configured.
- Added the current Retell V3 `POST /v3/create-web-call` flow behind the existing `avr-platform-api` Worker. The Retell API secret remains server-side. The public browser SDK uses `retell-client-js-sdk` 3.x; its REST create-call request is routed through the Worker. Transcript monitoring requires a Retell public key with the required call-write scope, restricted to the Star69AI website domain.
- Added admin-only `POST /api/admin/demo-agents/provision` to create six separate Retell LLMs and voice agents. Agents are stored with `customer_id=NULL`, `status='demo'`, and a public demo slug; they are not attached to customers or phone numbers. The Command Center Retell resources panel has an explicit confirmation button to run provisioning. Provisioning is idempotent by demo slug.
- Added public `GET /api/public/demo-agents` and `POST /api/public/demo-agents/:slug/call`. Public calls are origin-allowlisted, restricted to mapped demo agents, limited to 3 calls per hashed visitor per hour and 75 calls per demo per day, and capped at 3 minutes. Only a keyed hash of the Cloudflare visitor IP is stored; raw IP addresses are not persisted in the demo rate-limit table. Old rate-limit rows are pruned after 30 days.
- Each agent has a separate fictional industry prompt. Prompts prohibit real bookings, reservations, dispatch, transfers, messaging, payments, availability claims, real contact collection and unsupported business facts; industry-specific safety boundaries are included. Retell agent data storage is set to `basic_attributes_only`.
- Added D1 migration `cloudflare/migrations/20261125_public_live_demo_agents.sql` and mirrored the new tables in `cloudflare/schema.sql`.
- Added `RETELL_PUBLIC_KEY` as an optional Cloudflare Worker variable to enable browser transcript streaming. Cloudflare Worker settings were inspected on 2026-11-25: `RETELL_API_KEY` is present as a secret binding; `RETELL_PUBLIC_KEY` is not currently configured. Without it, browser voice calls can still connect through the server proxy but live transcript streaming remains disabled. Create a Retell public key restricted to `star69ai.com` with the SDK's required call-write permission, then add it as a Worker variable before advertising transcripts as available. Never expose `RETELL_API_KEY`.
- **Not deployed:** D1 migration has not been applied; Worker has not been deployed; Retell agents have not yet been created; GitHub Pages has not published these changes. No customer accounts, phone numbers, billing, subscriptions, or production routing were changed.
- **Required rollout order:** (1) validate this branch and PR; (2) apply the D1 migration to the existing `avr-trust-lab` database; (3) set the restricted `RETELL_PUBLIC_KEY` Worker variable; (4) deploy `cloudflare/platform-worker.js` while preserving all existing bindings/secrets; (5) sign in to Command Center → Retell resources and select **Create six public demo agents**; (6) verify all six mappings via `GET /api/public/demo-agents`; (7) verify live calls, transcript, mute/end controls, origin rejection, 3/hour visitor limit, 75/day per-agent limit, and 3-minute call cap; (8) verify GitHub Pages and mobile/tablet/desktop browser rendering.
- Retell V3 web-call API and SDK behavior are based on current Retell documentation. The SDK transcript stream requires a suitable public key; do not put the Retell secret key in browser code.
- Review via PR. Do not merge to `main` or claim deployment until the founder approves the PR and the rollout/QA sequence is completed.

---

## Published Insight — HVAC and plumbing emergency call capture — 2026-11-24

- **Article:** Stop Losing Emergency Jobs: How AI Receptionists Help HVAC and Plumbing Companies Capture More Calls
- **URL/slug:** https://star69ai.com/insights/hvac-plumbing-emergency-call-capture.html (`hvac-plumbing-emergency-call-capture.html`).
- **Primary SEO keyword:** AI receptionist for HVAC companies.
- **Audience:** HVAC, plumbing, and home-service business owners.
- **Meta description:** Capture HVAC and plumbing service calls with a clear AI receptionist workflow for intake, after-hours coverage, human escalation and follow-up. (143 characters).
- **Article body:** 1524 words, calculated from the article body markup.
- **Editorial format:** Byline “By Star69AI Editorial Team”; publication date; six-minute reading estimate; two introductory paragraphs; clickable table of contents; trade-specific HVAC/plumbing intake; life-safety escalation; human handoff checklist; five FAQs; conclusion and managed-service CTA; contextual internal links; editorial disclosure.
- **Featured image:** Original ImageGen artwork optimized as WebP at 640 × 360 pixels (10,612 bytes). Saved as `assets/hvac-plumbing-emergency-call-capture.webp`. Alt text: “A dispatcher wearing a headset routes an HVAC and plumbing service call on a digital map while a field technician prepares outside.”
- **Brand language:** Explicit managed AI receptionist positioning; Our Crew; Initiate Contact; Communications, Evolved. No guaranteed jobs, bookings, dispatch, response time, or revenue outcomes.
- **Research and references:** CPSC safety guidance dated May 27, 2026 for gas leaks, carbon-monoxide alarms, and post-storm hazards; CPSC carbon-monoxide fact sheet; FTC small-business advertising guidance for evidence-based objective claims. No unsupported industry statistics or performance guarantees.
- **Files updated:** `insights/hvac-plumbing-emergency-call-capture.html`, `assets/hvac-plumbing-emergency-call-capture.webp`, `insights/index.html`, `sitemap.xml`, and this handoff.
- **Publication:** Editorial content, featured image, Insights listing, sitemap, and handoff committed together directly to `main` under the user's explicit automatic-publishing authorization. No application code, Worker, D1, billing, authentication, or customer data changed.
- **Validation:** 143-character meta description; 1524-word article body; one H1; Article and BreadcrumbList JSON-LD; canonical/Open Graph/Twitter metadata; image path, intrinsic dimensions and alt text; TOC targets; Insights card and sitemap URL. GitHub Pages live HTTP verification is reported separately.

---

## Published Insight — Plumbing call handling and dispatch — 2026-11-24

- **Article:** How Plumbing Companies Can Improve Call Handling and Keep Dispatch on Track
- **URL/slug:** https://star69ai.com/insights/plumbing-call-handling-dispatch.html (`plumbing-call-handling-dispatch.html`).
- **Primary SEO keyword:** plumbing call handling.
- **Target industry:** Plumbing contractors and small plumbing businesses.
- **Meta description:** Improve plumbing call handling with a clear intake checklist, dispatch priorities, estimate follow-up, and a reliable after-hours plan. (135 characters).
- **Article body:** 877 words, verified within the required 600–900-word range, excluding SEO metadata and social copy.
- **Editorial format:** Byline “By Star69AI Editorial Team”; publication date; five-minute reading estimate; two-paragraph introduction; clickable table of contents; four practical strategies; four FAQs; conclusion and managed-service CTA; contextual internal links; concise editorial disclosure.
- **Featured image:** Original ImageGen artwork optimized as WebP at 640 × 360 pixels (25,484 bytes). Saved as `assets/plumbing-call-handling-dispatch.webp`. Alt text: “Plumbing office coordinator taking a service call while a technician prepares for an on-site repair.”
- **Brand language:** Explicit managed AI receptionist positioning, “Our Crew,” “Initiate Contact,” and “Communications, Evolved.” No booking, activation, integration, safety, or business outcome is promised.
- **Research and references:** No external statistics, technical claims, or legal conclusions were used. Recommendations are general business-operations practices; dispatch and emergency handling remain subject to the business's qualified staff and approved procedures. Internal Star69AI links are included.
- **Files updated:** `insights/plumbing-call-handling-dispatch.html`, `assets/plumbing-call-handling-dispatch.webp`, `insights/index.html`, `sitemap.xml`, and this handoff.
- **Publication:** The article, featured image, Insights card, sitemap entry, and handoff were committed together directly to `main` under the user's explicit automatic-publishing authorization. No branch or pull request was created.
- **Validation:** Meta description length (135 characters); article word count (870); one H1; Article and BreadcrumbList JSON-LD; canonical/Open Graph/Twitter metadata; image path, intrinsic dimensions and alt text; clickable TOC anchors; index card and sitemap entry. GitHub Pages live HTTP verification is reported separately.

---

## Published Insight — Salon appointment cancellations — 2026-11-23

- **Article:** How Salons Can Reduce Last-Minute Cancellations and Keep the Appointment Book Full
- **URL/slug:** https://star69ai.com/insights/salon-appointment-cancellations.html (`salon-appointment-cancellations.html`).
- **Primary SEO keyword:** salon appointment cancellations.
- **Target industry:** Salons and spas.
- **Meta description:** Reduce salon appointment cancellations with clear policies, helpful reminders, a responsive waitlist, and a consistent rebooking process. (137 characters).
- **Article body:** 849 words, verified within the required 600–900-word range, excluding SEO metadata and social copy.
- **Editorial format:** Byline “By Star69AI Editorial Team”; publication date; estimated five-minute reading time; two-paragraph introduction; clickable table of contents; four practical strategies; four FAQs; conclusion and managed-service CTA; contextual internal links; concise editorial disclosure.
- **Featured image:** Original ImageGen artwork optimized as WebP at 640 × 360 pixels (14,938 bytes). Saved as `assets/salon-appointment-cancellations.webp`. Alt text: “Salon stylist reviewing the appointment calendar at a modern salon reception counter.”
- **Brand language:** Explicit managed AI receptionist positioning, “Our Crew,” “Initiate Contact,” and “Communications, Evolved.” No activation, booking, integration, or outcome is promised.
- **Research and references:** No external statistics, legal conclusions, technical claims, or third-party research were used. The article recommends checking local requirements for cancellation/deposit policies and respecting communication preferences and consent.
- **Files updated:** `insights/salon-appointment-cancellations.html`, `assets/salon-appointment-cancellations.webp`, `insights/index.html`, `sitemap.xml`, and this handoff.
- **Publication:** All five files were committed together directly to `main` under the user's explicit automatic-publishing authorization. No branch or pull request was created.
- **Validation:** Meta description length (137 characters); article word count (849); one H1; Article and BreadcrumbList JSON-LD; canonical/Open Graph/Twitter metadata; image path, intrinsic dimensions and alt text; clickable TOC anchors; index card and sitemap entry. GitHub Pages live HTTP verification is reported separately.

---

## Published Insight — AI receptionist vs. human receptionist cost comparison — 2026-11-20

- **Article:** AI Receptionist vs. Human Receptionist: Which Costs Your Business Less in 2026?
- **URL/slug:** https://star69ai.com/insights/ai-vs-human-receptionist.html (`ai-vs-human-receptionist.html`).
- **Primary SEO keyword:** AI receptionist vs human receptionist.
- **Audience:** Small-business owners and operations managers.
- **Article body:** 2412 words; meta description: 136 characters.
- **Editorial update:** Reworked the existing comparison URL rather than creating a duplicate. Added a transparent total-cost framework, current U.S. receptionist wage data, broad employer-benefit context with an explicit occupation-level caveat, federal overtime guidance, a dated Star69AI plan-price example, side-by-side comparison, hybrid-use cases, buyer questions and FAQs.
- **Sources checked 2026-11-20:** BLS Receptionists (May 2025 wage data); BLS Employer Costs for Employee Compensation (June 2026); U.S. Department of Labor overtime guidance; current Star69AI public pricing page.
- **Files updated:** `insights/ai-vs-human-receptionist.html`, `insights/index.html`, `sitemap.xml`, and this handoff.
- **Publication:** These editorial-only files were committed directly to `main` under the user's explicit authorization for automatic article publishing. This follows the established narrow content-publishing exception; no application code, Worker, D1, billing, authentication or customer data was changed.
- **Validation:** Structured-data JSON parsed; exactly one H1; article IDs unique; shared readability stylesheet retained; existing index card and sitemap URL updated in place. GitHub Pages live HTTP verification is reported separately and must not be inferred from a successful source commit.

---

## Homepage mobile banner and visitor greeting placement — 2026-11-20

- Owner supplied a mobile screenshot identifying two layout defects: an empty strip above the cinematic banner and an empty greeting region below it.
- Removed the duplicate visitor-greeting wrapper that appeared before the banner. The single homepage-only greeting wrapper remains immediately after the banner, where the existing welcome script can populate it.
- Styled the post-banner greeting area as a centered, intentional arrival space; explicitly reset inherited absolute positioning from shared header styles so the welcome bubble is centered in that region.
- Changed the homepage cinematic banner to preserve the source artwork's full 3840:1645 composition at every viewport width. Removed the cover crop and zoom drift that clipped the Earth/astronaut artwork; the mobile banner now gains the vertical space needed to show more of the full scene without stretching it.
- Bumped homepage asset cache keys. No shared navigation, Worker, D1, authentication, billing, or customer data changes.
- Required validation: check HTML wrapper count, CSS structure, mobile/tablet/desktop responsive behavior, run repository checks, and verify GitHub Pages publication. Browser visual QA remains required before claiming the live appearance is confirmed.

---

## Shared navigation repair included in homepage visitor update — 2026-11-20

- The user asked that the previously supplied Star69AI menu be included because navigation was inconsistent and would not open on some pages.
- Root cause confirmed in `site-header.css`: the compact shared utility row was set to `overflow:hidden`, while the mission-control menu is absolutely positioned outside that row. The dropdown was therefore clipped even when the JavaScript toggled its open state.
- Fixed the shared stylesheet so the utility row and header allow the navigation overlay to render above page content, including on mobile. Preserved the compact single-row header approved on 2026-11-19; did not restore the retired oversized header cover.
- Retained the previously approved menu structure: one shared MENU toggle, translucent mission-control overlay, colored destination buttons, active-page highlighting, close-on-link/outside click, Escape close, and responsive grid.
- Audited all 24 root HTML pages. Public marketing/legal pages already load the shared header except `receptionist-intelligence.html`, which had its own inline header; it now loads the shared header and the duplicate inline header was removed. Admin-only pages, the noindex onboarding-complete page, and the client/partner portals retain their dedicated layouts.
- The homepage greeting and spaceship sequence remain homepage-only. No Worker, D1, authentication, billing, or customer data changes.
- Validation still required: run the repository's GitHub Actions checks and verify the shared menu on homepage, marketing, legal and mobile layouts in a browser. Do not claim live production verification without that test.

---

## Homepage smart greeting placement and complete visitor landing — 2026-11-20 — REVIEW REQUIRED

- Working branch: `fix/homepage-greeting-and-complete-visitor-landing-2026-11-20`, based on main after PR #327.
- Removed the homepage banner's visible SYSTEM ONLINE status and STAR69AI // COMMUNICATIONS, EVOLVED tagline. The underlying banner artwork remains.
- Moved the homepage-only smart greeting markup before the cinematic banner in body order; the shared header is still inserted first by the existing header script, so the greeting appears centered immediately below navigation.
- Centered the greeting and its country flag with responsive spacing. The smart greeting remains location-dependent and hidden if the Concierge Worker cannot return a usable location.
- Completed the visitor spaceship routine: one of four randomized routes enters the banner, sweeps through the artwork, curves toward the center yin-yang emblem, lands at the center, and then pops a planted flag. The country flag returned by the welcome endpoint is reused on the planted flag; a small decorative flag remains if location data is unavailable.
- The visitor ship, greeting, and planted flag are homepage-only. Shared `site-header.js`, `site-header.css`, navigation destinations, interior-page headers, Worker code, D1, billing, authentication and customer data are unchanged.
- Updated homepage asset cache keys. Required validation: JS syntax, CSS structure, source assertions, protected-header workflow, browser visual QA at mobile/tablet/desktop, and GitHub Pages publication check. No browser visual QA or production deployment is claimed from source inspection alone.
- Review via PR; do not merge to main or claim deployment without the founder's explicit approval.

---

## Mission Control cinematic hierarchy refresh — 2026-11-19 — REVIEW REQUIRED

- Working branch: `design/mission-control-cinematic-refresh-2026-11-19`, created from current `main`.
- Audited `client/index.html`, `cockpit.css`, `client/mission-control-cinematic.css`, and the project handoff. The portal already had a cinematic layer, but the original Cockpit styles and multiple subsequent visual-correction blocks competed in the cascade; prior changes were source-validated without completed browser QA.
- Added one explicit final presentation layer to the existing `client/mission-control-cinematic.css`: 54px desktop / 50px mobile compact logo rail, single visible logo placement, reduced duplicate sidebar branding, a compact 104px customer identity strip using the existing Earth-at-night hero artwork as a subdued horizon, deeper glass panels, unified blue/purple action styling, and responsive/reduced-motion handling.
- Reuses the current static HTML/CSS/JavaScript, GitHub Pages, Clerk and Cloudflare Worker/API architecture. No framework or new technology introduced.
- Presentation-only. No HTML/JS, API endpoints, authentication, billing, usage enforcement, customer data, Worker, D1, Retell, Stripe, PayPal, DNS or production configuration changed.
- Validation still required: CSS parser/brace check, inspect the full cascade against portal.css and cockpit.css, verify the 50/56px rail and responsive drawer at 360px, 768px and 1280px, check all dashboard tabs and auth states, and verify GitHub Pages publication. Browser visual QA is not available from the repository source inspection alone.
- Review through PR. Do not merge to `main` or claim deployment until founder approval and visual verification.


## Owner-requested slim global header — 2026-11-19 — REVIEW REQUIRED

- Working branch: `fix/slim-global-header-all-pages-2026-11-19`, based on current `main`.
- Follow-up to PR #315 after owner reported the header was still too large. Root causes: homepage retained the large cinematic header banner, and the utility strip could wrap into multiple rows; the interior pages also reserved blank cover space.
- Removed the banner/cover markup from the shared header on every page, including homepage. The homepage's actual hero content remains in the page body.
- Rebuilt the shared utility strip as one compact row: 54px desktop target / 50px mobile target, reduced logo dimensions, compact MENU and utility controls. Mobile retains logo, MENU and Client Console; Partner Login and Contact are available from the grouped menu.
- Added Partner Login and Contact destinations to the grouped menu. Preserved the remaining 19 destination links, menu interactions, cursor toggle on wider screens, footer, cookie consent and accessibility behavior.
- Retired the banner-only visitor ship animation/loader; no page hero content or visitor-facing service functionality is removed.
- Updated `STAR69AI_HEADER_DESIGN_LOCK.md` and the protected-header workflow fingerprints in this branch.
- Required validation: JavaScript syntax; source assertions for no shared banner markup, compact row breakpoints, complete nav destinations and workflow fingerprints; run GitHub Actions. Browser QA at desktop/tablet/mobile and live GitHub Pages verification remain outstanding.
- Website source only. No Worker, D1, Retell, billing, authentication, DNS, email, customer or production configuration changed. Do not merge without explicit founder approval.

## Owner-requested shared header cleanup — 2026-11-19 — REVIEW REQUIRED

- Working branch: `fix/compact-global-header-logo-bar-2026-11-19`, based on current `main`.
- Interior public pages no longer render the homepage cinematic banner/cover. Their shared header begins with the compact utility/navigation bar.
- The canonical Star69AI wordmark image is moved into the utility bar on every page, including the homepage; it is no longer overlaid on the homepage banner.
- The homepage retains its existing cinematic hero artwork and visitor-arrival animation. The shared MENU/CLOSE control, grouped destinations, partner/client/contact links, cursor toggle, cookie controls, footer and accessibility behavior are preserved.
- Removed the duplicate local legal-navigation header from `privacy.html` and `terms.html`; the shared site navigation already provides those destinations.
- Updated `project-context/STAR69AI_HEADER_DESIGN_LOCK.md` to supersede the previous interior-cover/logo placement rules. Updated protected-header workflow fingerprints with the new source blob IDs.
- Website-only changes. No Worker, D1, Retell, billing, authentication, DNS, email, customer or production configuration changed.
- Required before merge: verify header rendering on homepage and interior pages at desktop/tablet/mobile; verify logo sizing and utility-bar wrapping; verify menu open/close, active-page state, cookie prompt, cursor toggle, legal page links and footer; run protected-header workflow and HTML/JavaScript checks.
- Source-only PR. Do not merge to `main` or claim production deployment without explicit founder approval.

---

## Marketing prospect phone-column consistency — 2026-11-19 — REVIEW REQUIRED

- Working branch: `fix/marketing-phone-column-2026-11-19`, based on current `main`.
- Corrected the expandable Marketing prospect list so both the Contacted and Not contacted tables show the same BUSINESS / EMAIL / PHONE / INDUSTRY / STATUS / OUTREACH / ACTION columns.
- The existing `notes.phone` parser and clickable `tel:` renderer were already present and are unchanged; this fix adds the missing PHONE header to the Not contacted table so its third cell is correctly labeled.
- Bumped the admin JavaScript cache key in `admin/index.html` so GitHub Pages clients request the updated script.
- No Worker, D1 schema/data, prospect records, send history, unsubscribe records, email sending, authentication, billing or customer records changed.
- Source assertions: exactly one missing header corrected; both table templates now contain PHONE; existing phone link renderer retained; script cache key updated. Browser visual QA at mobile/tablet/desktop and GitHub Pages publication verification remain outstanding.
- Source-only PR. Do not merge to `main` or claim production deployment without explicit founder approval.

---

## Security monitoring and traffic filtering — 2026-11-19 — REVIEW REQUIRED

- Working branch: `feature/security-traffic-monitoring-admin-2026-11-19`, based on current `main` at `c8c192f023caaf009b1ae45be8729e0be11ead63`.
- Added a new authenticated **Security & traffic** section to `admin/index.html` / `admin/admin.js`. It presents 24-hour / 7-day Worker security rejection totals, high-severity events, authentication rejections, Turnstile failures, event categories, observed countries/ASNs and recent events.
- Added `avr_security_events` D1 migration at `cloudflare/migrations/20261119_security_monitoring.sql`. The platform Worker records only classified authentication rejections, Turnstile failures, webhook verification failures and malformed requests. It stores path/method, Cloudflare request.cf country/region/city/ASN/organization/colo and Ray ID, but does not store raw IP addresses, user-agent strings, request bodies, credentials or payment data. Operational telemetry is pruned after 30 days.
- Added authenticated read-only Worker endpoint `GET /api/admin/security/events`; the route is protected by the existing Clerk verified-email and `ADMIN_EMAILS` authorization gate. Dashboard labels the source as Worker telemetry and explicitly states that edge firewall blocks and GitHub Pages requests are not included.
- Cloudflare account inspection on 2026-11-19 found no `star69ai.com` zone in the currently connected Cloudflare account (`GET /zones?name=star69ai.com` returned no zones). The public website is GitHub Pages, so no Cloudflare zone firewall/WAF rules were created or activated. Do not claim Cloudflare WAF protects GitHub Pages until the domain zone is present in the account, DNS is correctly configured, and website records are proxied.
- This is monitoring-first, not enforcement: no country blocks, cloud-provider ASN blocks, Tor blocks, IP access rules, WAF rules, Worker rate limits, D1 migration application or Worker deployment were performed.
- Before production activation: apply the D1 migration to the existing `avr-trust-lab` database, deploy the updated `avr-platform-api` Worker while preserving all bindings/secrets, verify the admin dashboard and event inserts, then connect the domain zone/proxy if Cloudflare edge WAF is desired. Begin with Managed Challenge in log/monitor mode and narrowly scoped rules; do not blanket-block AWS, Google Cloud, Azure, DigitalOcean, Hetzner or entire countries. Verify Googlebot/Bingbot, Clerk, Stripe, PayPal, Retell, and Star69AI Worker traffic.
- Validation: admin JS parsed successfully; Worker module requires module-aware syntax validation (its `export default` is expected). Migration and Worker endpoint static checks remain required. Browser QA, D1 migration smoke test, live Worker deployment, GitHub Pages publication verification and end-to-end event capture remain outstanding.
- Source-only PR; no merge to `main` or production deployment without explicit founder approval.

## Standard vs. discounted partner referral wording — 2026-11-19
- Clarified the public Partner Program page, Partner Terms and authenticated Partner Center: a standard referral gives the customer no discount, so commission is calculated on the full advertised subscription-plan amount actually collected; an eligible discounted referral gives 15% off monthly subscription payments for the first 12 months, so commission is calculated on the discounted amount actually collected.
- Added a concrete $249 example ($249 standard / $211.65 discounted) and reiterated that the $99 setup fee is never commissionable.
- Presentation/legal-copy only. No commission rates, referral tracking, discount eligibility, payment calculations, Stripe/PayPal behavior, Worker, D1 or customer records changed.
- Branch: `fix/clarify-standard-vs-discounted-referrals-2026-11-19`. Static copy assertions and HTML checks required before merge. No merge or deployment performed without founder approval.

---

## Partner commission cap and eligibility update — 2026-11-19 — REVIEW REQUIRED
- Added a public `partner-terms.html` agreement page covering the commission cap, tier-count timing, qualifying subscription receipts, explicit exclusions, customer-discount restrictions, 90-day attribution, validation/payout rules, partner conduct, independent status and prospective program changes. Linked it from the partner application consent and Partner Center navigation. Existing application consent storage remains the current boolean/creation record; it is not a separately versioned legal-evidence ledger.


- Working branch: `feature/partner-commission-cap-2026-11-19`, based on current `main`; no changes merged or deployed.
- Replaced the former 20% / 25% / 30% schedule with 10% for 1–4 active paying referred customers, 15% for 5–14, and 20% for 15+. The 20% rate is the absolute cap.
- Public partner page and authenticated Partner Center now describe commissions on actual subscription-plan payments collected after discounts, including monthly and prepaid six-/twelve-month plans.
- Explicit exclusions now include setup fees, add-ons, custom work, integrations, Directory Operator projects, SMS, usage overages, pay-as-you-go charges, third-party/pass-through costs, taxes, refunds, chargebacks, credits and unpaid/reversed amounts.
- Platform Worker commission calculations for Stripe invoices and PayPal prepaid subscription payments use the new rates. Tier counts now include only converted referrals whose customer subscription status is active (not trialing/past-due/canceled). Partner Center exposes the current automatic tier. Administrator UI no longer offers manual tier assignment; the Worker no longer accepts manual tier overrides.
- Existing historical commission ledger entries are not rewritten. New qualifying payments use the revised rates. The 30-day validation hold and $50 payout threshold remain unchanged.
- No D1 schema migration is required by this code change. Existing commission records and payment references remain intact.
- Required before merge: syntax/static assertions, review of Stripe eligible-line filtering and PayPal prepaid amount source, D1-backed Worker tests for 1/4/5/14/15+ active paying referrals, excluded invoice lines, discount handling, refunds/chargebacks, validation hold and payout minimum; browser QA for public page, Partner Center and admin console at mobile/tablet/desktop. Worker deployment and GitHub Pages publication are not part of this branch.
- Do not merge to `main` or deploy the Worker until the founder explicitly approves.

---

## Legal checkout acceptance, Turnstile and cookie-choice prompt — 2026-11-19 — REVIEW REQUIRED

- Working branch: `feature/legal-purchase-acceptance-turnstile-cookies-2026-11-19`, based on PR #295 head commit `099e643e83e68301b9d4ae5628ae8b51d6b0fb18`. PR #295 remains separate and unmerged.
- Checkout now presents separate unchecked acknowledgements for Terms, Privacy, AI/service limitations, exact plan/usage disclosures and billing schedule. The plan disclosure dynamically shows included minutes, monthly/prepaid price, setup fee, per-minute overage and the 75% overage cap. Flex displays its $0.65 per started minute and prepaid-wallet requirement.
- Cloudflare Turnstile managed widget was created for `star69ai.com` and `www.star69ai.com`. Public sitekey: `0x4AAAAAAGIEwLM2vi0J8esr`. The checkout HTML sends the token to the Worker; Worker Siteverify validates token, action `checkout`, and hostname before creating checkout/onboarding records. Tokens are single-use and refreshed in the browser after a failed submission.
- Turnstile secret binding `TURNSTILE_SECRET` was added by the founder to Worker `avr-platform-api` through Cloudflare's secret settings and verified by checking the binding name only. The secret value was never retrieved or exposed. Never commit it to GitHub or frontend code. The checkout HTML now loads `https://challenges.cloudflare.com/turnstile/v0/api.js`; Worker Siteverify uses the canonical `application/x-www-form-urlencoded` request with a 10-second timeout and validates success, action `checkout`, and exact production hostnames.
- Added D1 migration `cloudflare/migrations/20261119_checkout_legal_evidence.sql` and matching schema definitions. It creates `avr_checkout_evidence_events` with immutable UPDATE/DELETE-blocking triggers. Acceptance records include customer/onboarding, plan/cadence/price/usage snapshot, agreement versions, acceptance flags, SHA-256 digest, server UTC time, Turnstile hostname/action and limited IP/user-agent evidence. Payment provider references are appended as separate payment-confirmed events. Resend acceptance receipt is attempted when configured.
- Worker gates initial Flex/paid checkout, public resume, client subscription start and setup-fee payment on the required acceptance evidence. A later plan/cadence/version mismatch is rejected. Payment confirmation continues to rely on Stripe webhook or verified PayPal capture, not a browser return URL.
- Added a site-wide cookie-choice prompt through the shared header script with Accept all, Reject optional and Customize controls. The preference is stored locally; optional analytics consent defaults to denied and is updated for Google Consent Mode on the homepage and legal pages. Essential security/checkout storage remains enabled. Third-party script inventory and consent-mode verification across every public page remain required before claiming full cookie-law compliance.
- Updated Terms and Privacy version labels to `2026-11-19.1`. The terms describe electronic acceptance evidence and distinguish acceptance from an actual payment charge. The Privacy Notice describes local storage, cookie choices and Turnstile processing.
- Static syntax checks and migration smoke tests were recorded in the branch before rollout. The production D1 migration was applied to `avr-trust-lab`; the evidence table, two indexes and append-only UPDATE/DELETE triggers were verified in the live database. GitHub Actions legal-readability and protected-header checks passed after the cookie prompt was documented as an additive owner-approved feature. Browser, end-to-end Turnstile, Resend delivery, Stripe/PayPal test-mode and post-deployment replay tests remain outstanding.
- PR #295 merged to `main` at `39c021eedd6c88d64d7afbc55974646d7f520888`; PR #296 merged to `main` at `eea384fbd743d6c30661e11653dc2551eaeaefa7`. GitHub Pages static changes are on the configured `main` publishing branch. The production D1 migration and `TURNSTILE_SECRET` binding are in place. Worker `avr-platform-api` version 93 is deployed at 100% traffic from the merged `cloudflare/platform-worker.js`; all existing bindings, including D1, provider secrets and Turnstile secret, were preserved and verified on the active version. The remaining validation is a real production-browser Turnstile success test, token replay rejection, checkout evidence insert, Resend receipt delivery, and Stripe/PayPal test-mode verification. Live GitHub Pages rendering was not independently verified in this rollout; do not claim browser QA or full end-to-end success until tested.
- Legal notice: acceptance evidence improves documentation but cannot guarantee enforceability or prove comprehension. Nevada counsel should review the actual terms, privacy/cookie controls, renewal/cancellation, recording and consumer-law applicability before production.

---

## Star69AI pricing policy — standard features included; custom work quoted — 2026-11-18 — REVIEW REQUIRED

- Founder clarified the customer-facing pricing strategy: avoid a confusing list of fixed add-on prices and avoid giving prospects a reason to shop individual feature line-items against another agency.
- All standard Retell/voice-platform features and supported capabilities used for the ordinary AI receptionist are included in the plan's premium per-minute pricing. Do not advertise or charge separate add-on fees for ordinary voice features, voice options, language capabilities, knowledge, standard call handling, analytics or supported platform features.
- External third-party provider charges not already covered by the plan and greater than $2 are passed through at the exact verified cost, with no markup. Incidental provider costs of $2 or less are absorbed by Star69AI. Never separately bill a Retell/voice-platform feature or usage already covered by the premium per-minute price. Verify the actual provider invoice/configuration and disclose the charge before activation; obtain customer approval. Do not expose Retell as the customer-facing service brand.
- Charge separately only for optional work that creates incremental Star69AI labor or additional resource consumption, such as custom Cloudflare AI Worker workflows, specialized AI processing, custom integrations, advanced private-directory synchronization/maintenance, dedicated compute or ongoing custom development.
- Custom work is quote-only, not a public fixed-price catalogue. Itemize one-time labor, recurring maintenance, dedicated AI/Worker/compute resources and any third-party pass-through costs separately. Get written customer approval before starting, enabling or billing.
- Basic configured call routing remains included. Intelligent Directory Operator is a requestable custom workflow only when the requested scope requires extra development, AI resources, directory synchronization or ongoing maintenance; no fixed public price.
- Public Pricing page and client Upgrades portal now use a short inclusion/quote explanation and only three custom-work request categories: Custom AI Workflow, Custom Business Integration and Intelligent Directory Operator.
- Worker add-on catalog is request metadata only, with quote-type entries for those three categories. It does not create prices, activate features, provision resources or charge customers. No Stripe/PayPal products/prices or automatic billing changed.
- Updated PR #295 remains draft and unmerged. Browser QA, JS syntax checks, safe test-account request workflow, admin fulfillment review and GitHub Pages publication verification remain outstanding. Do not merge or deploy without founder approval.
- Supersedes the previous 25%-below-competitor fixed-price add-on catalog and all nine published prices.
- Branch: `feature/intelligent-directory-operator-capability-2026-11-18`; PR #295.


---

## Intelligent Directory Operator capability positioning — 2026-11-18 — REVIEW REQUIRED

- Added a dedicated premium Directory Operator section to the public Capabilities page on branch `feature/intelligent-directory-operator-capability-2026-11-18`.
- Content includes four illustrative call examples (purpose-based billing lookup, expertise/department discovery, multi-location routing and no-answer fallback), natural-language directory search, role/skill/department matching, location-aware routing, supported-language requests, contextual transfers, approved private-directory imports/maintenance, and search/routing-gap review.
- Packaging distinction: basic configured call routing remains part of standard receptionist workflows where supported; the advanced Directory Operator is a separately scoped premium managed add-on. Public page directs prospects to request a written quote based on directory size, locations, integrations, routing complexity and maintenance. No fixed add-on price is advertised until provider and delivery costs are validated.
- Accuracy boundaries: the section labels conversations as illustrative; private approved directory is the initial scope; public internet-wide business discovery is explicitly excluded. The feature is not represented as live or automatically included. Activation requires compatible voice workflow/functions, approved directory source, verified transfer destinations and end-to-end tests.
- Changes are limited to `capabilities.html`, `capabilities.css` and this handoff. No pricing/checkout, backend, Worker, D1, Retell agent, billing, auth, CRM connection or customer data behavior was changed. No public deployment or production activation performed.
- Required validation: source assertions for all four examples and pricing/availability caveats; HTML structure/IDs and CSS brace balance; responsive browser QA at 360px, 768px and 1280px; link checks; SEO metadata and GitHub Pages publication check.
- PR review required. Do not merge to `main` without the founder's explicit approval.

---

## Homepage hero true-banner fill correction — 2026-11-19 — REVIEW REQUIRED

- Owner reports the hero still does not behave visually like a site banner. Changed only the homepage hero image presentation from letterboxed `object-fit:contain` to a full-bleed, fixed-height banner using `object-fit:cover`; the image retains its natural proportions and excess image area is cropped instead of leaving side/top/bottom gaps.
- Desktop cover remains capped at 184px; mobile remains capped at 150px. The cover remains full viewport width. The visitor spaceship remains a separate overlay; its randomized flight, mirroring, landing and flag behavior are untouched.
- Updated the approved-header design lock and protected CSS blob fingerprint in the same branch. Navigation, utility links, interior header, footer, Worker, D1, Retell, billing, auth and customer data are unchanged.
- Static validation: confirm the final CSS rule uses `object-fit:cover!important`, retains fixed responsive cover heights, and workflow fingerprint matches the new CSS blob. Browser visual QA at 360px, 768px and 1280px plus GitHub Pages deployment verification remain outstanding.
- Branch: `fix/homepage-hero-true-banner-fill-2026-11-19`. Review via PR; do not merge without the founder's explicit approval.

---

## Capability card typography hierarchy — 2026-11-18 — REVIEW REQUIRED

- Follow-up to the prior card overflow correction: the remaining issue was visual hierarchy, not only wrapping. Updated the public Capabilities page cards so the icon and category sit together in a compact metadata row, followed by a full-width prominent title and a separately styled readable description.
- Category labels now use a restrained blue technical pill; headings use clear Manrope weight/scale; descriptions use consistent 13–14px reading text and 1.7 line-height. Responsive grid placement remains intact, including the single-column mobile layout.
- Scoped runtime change to capabilities.css. No card copy, links, integrations, Worker, D1, Retell, billing, authentication, forms or customer data changed.
- Source assertions and CSS brace-balance checks are required. Browser visual QA at 360px, 768px and 1280px remains outstanding. Review through a separate PR; do not merge or deploy without the founder's explicit approval.

## Owner correction: full homepage hero image fit and visitor ship direction — 2026-11-18

- Supersedes the earlier note describing a deliberate crop of the homepage hero artwork.
- Keep the homepage cover shallow and responsive (184px desktop maximum; 150px mobile maximum). The header must not expand to the artwork's natural height.
- Scale the complete `/assets/image_hero.webp` proportionally into the cover with `object-fit: contain`; do not crop, stretch, or distort it. Unused space shows the existing deep-space background.
- The visitor ship artwork points left by default. Mirror it horizontally on left-to-right flight segments; leave it unmirrored on right-to-left segments. Do not rotate the artwork 180 degrees.
- Preserve randomized route selection, the 10.8-second exploration flight, landing and flag animation, reduced-motion behavior, menu overflow, all navigation/utility links, and interior header behavior.
- The CSS protection fingerprint and design-lock document are updated in the same PR. Browser visual QA at desktop/tablet/mobile and live GitHub Pages verification remain outstanding until actually performed.

## Compact cover navigation overflow safeguard — 2026-11-18

- Follow-up CSS safeguard: the homepage cover container keeps `overflow:visible` so the Mission Control dropdown panel is never clipped by the shallow banner. The decorative visitor-flight overlay clips the ship within the artwork area independently.
- No navigation links, menu behavior, banner dimensions or flight timing changed.

## Owner-approved compact homepage cover and visitor flight — 2026-11-18

- Founder reported the previous full-width natural-height banner was too tall and the two-second visitor arrival ended before it felt like an exploration.
- Revised the homepage cover to a compact social-media-style banner with capped desktop height and a shorter mobile height, using a deliberate crop of the existing artwork rather than allowing its natural image height to dictate the page layout.
- Updated the decorative visitor ship to replay on every homepage refresh. Each load selects one of four routes that explores the banner before landing on the central yin-yang emblem on the astronaut and planting a small flag.
- The flight remains pointer-inert and hidden from assistive technology. Reduced-motion users see a stationary ship and flag. Existing menu/navigation, utility links, interior header, footer and accessibility interactions remain unchanged.
- Protection workflow fingerprints are updated alongside `site-header.js`, `site-header.css` and the design lock in the same PR. Required protected-header CI must pass before merge.
- Scope is limited to the public header/banner experience and its documentation. No backend, Worker, D1, Retell, billing, auth, customer data or unrelated deployment changes.
- Browser visual QA at desktop/tablet/mobile and live GitHub Pages verification remain required after merge; do not claim those checks have passed based on source inspection alone.

## Capabilities hero refinement — 2026-11-18

- Removed the abstract orb / AI-front-office centerpiece artwork from the capabilities hero.
- Replaced the right side with a responsive, illustrated 12-item capability dashboard: 24/7 call answering, bookings/reservations, customer recognition, lead qualification, missed-call recovery, SMS/notifications, smart routing, business integrations, Call Shield, multilingual voice, payment workflows and analytics.
- Kept the left side focused on the value proposition and custom-demo CTA. Added responsive layouts for tablet and mobile and retained the existing dark Star69AI palette.
- Static checks: prior hero visual/orbit markup absent; key capability tiles present; responsive CSS breakpoints retained. Visual browser QA still required.
- PR #278 remains the review/merge vehicle. No deployment or backend changes.

## Public capabilities page — 2026-11-18 — REVIEW REQUIRED

- Added `capabilities.html` and `capabilities.css` on branch `feature/public-capabilities-page-2026-11-18`.
- The page presents Star69AI as a managed AI front office and groups capabilities into answering/understanding, booking/coordination, follow-up/recovery, and protection/improvement. It includes industry examples, secure integration expectations, a clear capabilities disclaimer, and custom-demo calls to action.
- Added the page to the global Mission Control navigation in `site-header.js` and to `sitemap.xml`.
- Content is intentionally qualified: appointment and restaurant booking require a supported connected booking system; CRM/customer recognition, messaging, payments and other workflows depend on provider support, customer permissions, plan and testing. The page does not claim every feature is active for every customer.
- No homepage conversion sections, Worker routes, D1 schema/data, Retell configuration, billing, auth or customer records were changed. No merge or deployment performed.
- Static source assertions: pageTitle:PASS, canonical:PASS, capabilitySections:PASS, caveats:PASS, demoCTA:PASS, sharedReadability:PASS, responsiveCss:PASS, cssBraces:PASS, navLink:PASS, sitemapLink:PASS.
- Browser visual/accessibility QA at 360px, 768px and 1280px, link checks and GitHub Pages deployment verification remain outstanding. Review via PR; do not merge to `main` without the founder's explicit approval.

## Client Integrations Hub — 2026-11-18 — REVIEW REQUIRED

- Added an Integrations page to client Mission Control with a responsive catalog of CRM, field-service, calendar, Google Workspace, automation and custom-system connection requests.
- The page positions Star69AI as the managed setup layer around Retell and approved provider APIs. Clients submit a request; existing tenant-scoped `/api/client/agent-change-requests` workflow stores it as a workflow request, and existing Crew review/quote/approval statuses are displayed in the new page.
- Requests explicitly ask the Crew to confirm provider support, permissions, read/write scope, costs and testing before activation. The UI warns clients not to submit passwords or API keys.
- Important limitation: this is a managed request and status interface, **not** a completed OAuth connection manager or proof that any named provider is currently connected. No CRM credentials, OAuth tokens, provider webhooks, external customer records, Retell integration settings, Worker routes, D1 schema, billing, or production configuration were changed.
- Existing Retell tools and third-party integration options must be verified per provider and per customer before the Crew confirms a connection. Do not advertise any card as a live integration until connection, tenant isolation, least-privilege permissions, and end-to-end tests pass.
- Static source assertions passed for the navigation item, page panel, stylesheet linkage, request handler, existing tenant-scoped API route, request history rendering, page hash support and responsive styles. Browser QA at mobile/tablet/desktop and a full signed-in client/admin request lifecycle test remain outstanding.
- Working branch: `feature/client-integration-hub-2026-11-18`. Review via PR. Do not merge to `main` without the founder's explicit approval.

## Client-configurable Call Shield — 2026-11-18 — MERGED AND DEPLOYED

- PR #274 merged to `main` with squash commit `0db2f79e31c9fd81b06cda0f47cc9b65128a6a4b`.
- Applied production D1 migration `cloudflare/migrations/20261118_call_shield_client_settings.sql` to database `avr-trust-lab` (UUID `6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`). Confirmed the table and supporting index exist after migration. The original Call Shield tables and events were already present; no historical data was altered.
- Deployed merged `cloudflare/platform-worker.js` to Worker `avr-platform-api` using the content-only upload endpoint, preserving the existing Worker configuration and bindings. Deployment ID `c663a77d37604090bb8b611675aa2f00`, created 2026-11-18 20:16:21 UTC. Confirmed deployment is at 100% traffic and existing Clerk, Retell, Stripe, PayPal, Resend, AI and D1 bindings remain configured.
- Client Mission Control includes a dedicated Call Shield page with Standard, Strict and Business Friendly presets plus editable limits: 3–20 attempts, 1–60 minute window, 1–120 minute cooldown, and 1–30 minute maximum AI call duration. It displays 30-day screening/rejection totals and recent privacy-preserving event history (no raw caller numbers).
- Authenticated client API is tenant-scoped and validates values server-side. Administrator-only GET/PUT routes allow the Crew to inspect and override the same bounded settings in the existing client supervision modal. Actor labels are stored with settings changes.
- Inbound Retell webhook applies each customer's attempt/window/cooldown values before connecting the agent. Both subscription and Flex call overrides cap `max_call_duration_ms` at the configured customer duration or the lower amount permitted by existing minute/balance reservations. Existing 75% overage hard-stop and Minute Vault/plan checks remain in force.
- Global hard bounds remain server-controlled. Client settings cannot disable screening, bypass account authorization, raise the 75% overage ceiling, or automatically create a permanent denylist. Private/invalid caller IDs remain unblocked by the repeat-caller rule; permanent blocks require Crew review. AI caller-risk labels remain advisory only.
- Validation completed before merge: Worker/client/admin JavaScript syntax checks, static assertions for tenant scoping/admin authorization/dynamic thresholds/both duration caps/overage protection/privacy-safe event fields, isolated SQLite migration and attempt-threshold tests. Production D1 schema and Worker deployment verified after merge.
- Remaining rollout QA: authenticated client/admin browser tests at mobile/tablet/desktop sizes; live Retell inbound tests for all modes, custom thresholds, cooldown expiry, caller privacy, duration caps, Flex wallet reservations and 75% overage stop; verify GitHub Pages published client/admin assets. DNS/network access from this session prevented independent live-site/browser confirmation.
- GitHub Pages source is now on `main`; do not assume public asset propagation until the deployed pages are checked. No Retell number configuration or billing settings were changed.

## Call Shield and caller-risk intelligence — 2026-11-18

- Working branch: `feature/ai-call-shield-intelligence-2026-11-18`, based on main after PR #272 merged at `35a911749303b376f1a59299f25b1f8499fe09d5`.
- Existing architecture already provided a Retell inbound webhook before agent connection, per-call minute reservations, and plan/wallet usage gates. Added Call Shield screening ahead of those existing reservations.
- Call Shield scopes caller fingerprints to customer + dialed business number using HMAC keyed by the existing Retell API secret; raw caller numbers are not written to shield tables. It deduplicates by Retell call ID, allows the first eight same-caller attempts in a fixed ten-minute burst window, rejects the ninth and subsequent attempts for a 15-minute cooldown, and retains operational events/state for at most 30 days. Withheld/invalid caller IDs are not automatically blocked. Caller-ID spoofing cannot be reliably detected by this rule.
- Screening is pre-answer: a rejected call does not connect to the AI agent and therefore avoids AI-agent conversation minutes. Carrier/telephony delivery charges may still apply. Existing per-call reservations and account minute/overage controls remain in place.
- If the new Call Shield tables are missing or screening errors, the shield fails open and existing billing/minute protections still execute. This prevents an un-applied migration from accidentally rejecting all legitimate calls.
- Extended Cloudflare Workers AI post-call analysis with cautious caller-risk assessment and evidence signals. AI risk findings are advisory only; they never automatically block/blacklist a caller or publish live agent changes. Mission Control now displays risk assessments and a 30-day count of repeat-call attempts rejected before agent connection.
- Added public homepage and Receptionist Intelligence page messaging for Call Shield and continuous call intelligence, including limitations (caller-ID spoofing, unavailable caller ID, no guarantee of blocking every spam call, possible carrier fees).
- New D1 migration: `cloudflare/migrations/20261118_call_shield_protection.sql`. Must be applied to production `avr-trust-lab` before Worker deployment. Worker inbound webhook is already configured via the existing admin billing-protection sync route; verify all live numbers still point to `/webhooks/retell/inbound`.
- Source changes only. No D1 migration applied, Worker deployed, Retell phone-number settings modified, or GitHub Pages deployment verified. Before rollout, validate migration on a non-production copy, run SQL/Worker syntax checks, test allowed/rejected/deduplicated caller sequences, test private caller IDs, test minute reservation and overage behavior, and verify client tenant isolation. Browser QA at mobile/tablet/desktop widths remains outstanding.
- No merge to `main` without the founder's explicit approval.

## Homepage Call Rescue Simulator — 2026-11-18

- Working branch: `feature/call-rescue-simulator-2026-11-18`, based on current `main` at `97291e220a6c84965d58eb86ba22f0e8b9dbb2e1`.
- Audited the existing public Secret Mission and Receptionist Architect challenge before adding anything. The site already has a five-signal Secret Mission with local progress and a separate 45-scenario learning challenge; do not create a duplicate Easter-egg or quiz system.
- Added a homepage Call Rescue Simulator immediately after the hero. Visitors can compare letting a fictional plumbing inquiry reach voicemail, answering personally while working, or having a configured AI receptionist capture the request and prepare a team handoff.
- The simulator is explicitly fictional and local-only: it does not place calls, submit forms, collect visitor data, claim bookings/dispatch, or promise outcomes. The AI path is described as an example subject to client-approved configuration and business rules.
- Added dedicated responsive CSS and accessible interaction JavaScript, including keyboard focus, live result announcements and reduced-motion support. The CTA leads to the existing discovery form.
- Preserved the existing Secret Mission, its reward/checkout logic, the Receptionist Architect challenge, pricing, navigation and all backend integrations. No Worker, D1, Retell, Stripe, PayPal, Resend, auth, customer or prospect data changed.
- Static source assertions passed for the section, stylesheet/script references, all three outcomes, no outbound call/API behavior, reduced-motion/mobile styles and the simulation disclaimer. Browser QA at mobile/tablet/desktop widths and GitHub Pages deployment remain outstanding.
- PR review required. Do not merge `main` without the founder's explicit approval.

## Client Mission Control visual correction — 2026-11-18

- Follow-up to the initial cinematic client dashboard pass: the dashboard still read too much like the previous interface, the atmosphere was too faint, and default green buttons were not approved.
- Added a stronger layered deep-space/nebula background with brighter blue and purple atmospheric light, richer star points, and improved depth behind the authenticated workspace.
- Replaced default primary green buttons with a blue-to-purple command gradient; secondary buttons remain dark outlined blue/purple. Green is reserved for semantic positive/live indicators. Active navigation now uses blue/purple rather than green.
- Increased visual separation and depth for the workspace header, sidebar, page heading and content panels. Mobile overrides preserve the same palette and hierarchy.
- Presentation-only CSS change in `client/mission-control-cinematic.css`. No client data, auth, billing, APIs, Worker, D1, Retell, Stripe, PayPal, or customer records changed. Static source checks only; browser visual QA and Pages deployment remain to be verified.

## Single discovery intake and corrected prepaid pricing — 2026-11-18

- Consolidated homepage demo lead capture into the existing three-step `get-started.html` discovery form. Removed the separate homepage Formspree quick-lead form and its dedicated `demo-request.js` handler; the homepage now links to the canonical discovery brief. The weekly story newsletter form remains separate because it is an email subscription, not a sales lead form.
- Updated the discovery form's billing schedule to the approved six-month 25% and twelve-month 35% prepaid discounts. Added the exact upfront totals for Starter ($670.50 / $1,162.20), Growth ($1,120.50 / $1,942.20) and Pro ($1,795.50 / $3,112.20).
- Clarified that prepaid terms are paid in full through PayPal and waive the $99 setup fee; monthly plans retain the separately invoiced $99 setup fee. Prepaid savings are not stackable with partner, AI Challenge or other promotional discounts.
- Updated homepage pricing copy to match the same prepaid savings and setup-fee treatment.
- No Worker, D1, billing integration, Stripe subscription, PayPal checkout, partner commission, AI Challenge, authentication or customer/prospect data behavior was changed. No records were submitted or modified.
- Static source checks are required before PR review. Browser QA and GitHub Pages deployment remain outstanding. This branch is not merged; do not merge `main` without the founder's explicit approval.

## Phase 2 discovery-to-demo personalization — 2026-11-18

- Working branch: `feature/phase-2-discovery-demo-personalization-2026-11-18`, created from current `main` after reviewing this handoff and the existing homepage intake, three-step discovery form, Worker API, D1 migrations and Command Center demo queue.
- Audit confirmed the complete discovery pipeline already exists: `get-started.html` collects business and call-handling preferences; `app.js` sends the complete brief to `POST /api/demo-requests`; the Worker stores the structured answers in `avr_demo_requests.discovery_json`; Command Center displays the discovery record and gates demo-agent creation behind approval; Retell demo-agent provisioning includes supplied discovery facts as unverified business context and explicitly disclaims unconnected integrations.
- The homepage has a shorter quick-lead form. A later full discovery submission from the same email is merged into an eligible quick lead when no demo agent has been created. Formspree remains a fallback only when the platform request cannot be reached; those backup submissions require manual review and are not automatically placed in the demo queue.
- Corrected the full discovery form's misleading “every field optional” copy. Contact name, business email, phone, business name and industry are now required, and client-side step validation now enforces required fields. Selecting “Other / not listed” also requires the custom industry detail.
- Made the discovery privacy acknowledgement required in the browser and enforced it server-side for complete discovery submissions. Quick-lead submissions remain compatible with their existing lighter intake path.
- Personalized the Command Center's suggested demo call scenarios using the prospect's own call tasks, services, FAQs and service area, in addition to the existing industry-specific scenarios. The supplied answers remain prospect-provided context; the demo must not invent facts or claim integrations that are not connected.
- Static validation performed on the branch: JavaScript syntax checks passed for `app.js`, `admin/admin.js`, and `cloudflare/platform-worker.js` (Worker default export wrapped for parse-only validation); source assertions confirmed required-field, custom-industry, consent and personalized-scenario wiring.
- Not yet performed: browser QA at mobile/tablet/desktop widths, live form submission, production D1 verification, Retell demo-agent creation, or Cloudflare Worker deployment. No customer data was submitted or changed. No production Worker deployment or merge to `main` has been performed. Review via PR; do not merge without the founder's explicit approval.

## Sitewide design-system consistency pass — 2026-11-18

- Working branch: `design/phase-1-sitewide-token-consistency-2026-11-18`, based on current `main` after PR #260 was merged and its GitHub Pages deployment succeeded.
- Standardized remaining legacy accent colors in shared and page-specific CSS to the approved Star69AI palette: purple `#F461FE`, blue `#43B4FE`, green `#34FD78`, and the approved green hover companion `#69FF98`. Updated old RGB glow values to the corresponding approved palette values.
- Standardized remaining legacy `DM Sans` and `DM Mono` CSS font declarations to Manrope and IBM Plex Mono. The shared `readability.css` layer already supplies the canonical Michroma / Manrope / IBM Plex Mono type system.
- Replaced the client cockpit's legacy Inter font stack and green palette values with the shared body-font token and approved green accents.
- Added the shared `/readability.css` layer to `checkout-complete.html`, `newsletter-admin.html`, `partners-admin.html` and `trust-lab-admin.html`, which were the four HTML pages found missing it during the 55-page inventory.
- Aligned inline accent colors in checkout and pricing pages. No page layout, hero artwork, navigation, form destination, authentication, Worker, D1, Retell, Stripe, PayPal, Resend, or customer/prospect data behavior was intentionally changed.
- Static source validation on the branch: scanned all 35 CSS files for the audited legacy palette values and DM Sans / DM Mono / Inter declarations; none remained. Checked CSS brace counts for the audited files. Scanned all 55 HTML pages for audited legacy inline palette values and confirmed each loads the shared readability layer.
- Browser-based visual QA at 360px, 768px and 1280px has not yet been performed. Review the PR and perform visual QA before merge. GitHub Pages deployment will run only after the founder approves merge. Do not merge `main` without explicit approval.

## Knowledge base and production status correction — 2026-11-18

- Added the Star69AI Knowledge Base for the founder/operator, AI development assistants, Crew and clients. Start at `docs/knowledge-base/README.md`.
- The prior note below was stale: **PR #256 was merged on 2026-11-18** (merge commit `8ab19d3d59670f962bd4fc980af0c405fa0f8619`). Do not describe it as open or unmerged.
- A fresh production inspection found `avr-platform-api` has a Workers AI binding named `AI`, its deployed version receives 100% of traffic, and the production D1 database contains the Intelligence tables. The default source model is `@cf/zai-org/glm-4.7-flash`, overridable by `INTELLIGENCE_MODEL`.
- The main source contains call-analysis and prompt-optimization workbench logic. This is **not proof** that the complete real-call → report → proposal → scenario test → approval → Retell publication workflow has passed end to end. No completed Intelligence report/proposal was present in the inspected production database at audit time.
- Found and corrected on the knowledge branch: the Intelligence API configuration response and client status message still referenced `OPENAI_API_KEY` and an obsolete OpenAI model. They now report the Cloudflare Workers AI binding and model. This frontend/Worker source correction is not deployed until the branch is reviewed, merged and the Worker redeployed.
- Remaining verification: real Retell `call_analyzed` webhook, exactly-once processing, recoverable AI failure/retry, customer tenant isolation, large-prompt truncation safety, scenario test results, approval audit trail and rollback.
- Never add or expose provider secrets in repository files. Confirm bindings and secret names in the provider dashboard without copying secret values into GitHub.

## Cinematic homepage, astronaut spaceship cursor and client Mission Control refinement — 2026-11-18

- Homepage banner source artwork is 2080×1136. Changed from contain (which made it look like a small centered picture) to cover/crop inside a slightly shorter fixed-height responsive banner. Header height was reduced, not expanded.
- Receptionist portrait source is 608×1181. Reduced its visual size and constrained it to the right-side desktop column beside homepage copy; mobile layout stacks a smaller portrait beneath the copy. The portrait and call-summary card link to the custom-demo form.
- Root cause of the non-working native cursor: supplied assets/cursor.webp is 1920×1280. MDN notes Chromium and Firefox commonly ignore cursor images above 128×128 and recommends 32×32. A desktop-only scaled image follower now renders the exact supplied spaceship-with-astronaut artwork at a small visual size. Text fields retain text cursor; touch devices keep native behavior.
- Upgraded authenticated client Mission Control with a cinematic space-horizon banner, starfield/glow treatment, glass-like panels, neon blue/purple/green accents and stronger hierarchy. Existing data, navigation, Clerk session and Worker/API workflows are unchanged.
- Source-level validation only until PR review, merge, GitHub Pages deployment and browser QA at desktop/mobile widths. Cursor must be checked with mouse/trackpad; touch devices retain native cursor.

## Clickable canonical logo on interior pages and complete homepage banner — 2026-11-18

- Added the same canonical `/assets/main_logo.webp` wordmark used by the footer to the shared public header on interior pages. The wordmark links directly to the homepage and is hidden on the homepage itself to keep the cinematic landing page uncluttered.
- Kept the existing header/banner dimensions unchanged. The homepage's `/assets/image_hero.webp` now uses `object-fit: contain` so the full supplied artwork is visible instead of being cropped; the unused space stays within the existing dark banner.
- Confirmed the desktop cursor rule continues to use the supplied `/assets/cursor.webp` with its 16×16 hotspot; touch devices retain their native cursor behavior.
- No Worker, D1, authentication, billing, Retell, Stripe, PayPal, Resend, customer data or backend configuration changed.
- Source review only until PR approval, merge, GitHub Pages deployment, and desktop/mobile browser visual checks.

## Secret Mission reward and custom cursor — 2026-11-18

- Replaced the desktop spaceship cursor data-URI with the supplied `/assets/cursor.webp`; touch devices retain native cursor behavior.
- Secret Mission completion now unlocks the Star Navigator reward: 15% off monthly subscription charges for 12 billing months.
- Added checkout handoff using `STAR15MISSION`; checkout pre-fills the reward automatically. Worker validates the configured Stripe coupon is exactly 15% off, repeating for 12 months, and rejects prepaid plans and partner-discount stacking. Stripe coupon is supplied through Worker secret `STRIPE_COUPON_SECRET_MISSION15`; it must be configured to a matching Stripe coupon ID before this reward can be redeemed.
- Public pricing and reward terms clarify exclusions: setup, overage, taxes, third-party charges and other promotions.
- Source changes only until reviewed, merged, the Stripe coupon is created/configured, and the Cloudflare Worker is deployed. Do not claim the reward is live before all steps are complete.

## Sitewide footer branding, readability and banner confirmation — 2026-11-17

- Owner requested that the existing /assets/image_hero.webp remain the primary cinematic site banner, that footer presentation be corrected across pages, and that undersized/inconsistent Star69AI logos be fixed.
- Confirmed the shared public header already uses /assets/image_hero.webp as its full-width cinematic cover. The approved header/menu source files remain byte-for-byte unchanged under the permanent design lock.
- Added higher-specificity shared footer rules in styles.css to render the canonical assets/main_logo.webp wordmark at a readable 220px desktop / 200px mobile maximum, remove legacy text-logo remnants, and improve footer copy, link and disclaimer contrast/size.
- Replaced the legacy AI Virtual Receptionist icon/text brand in the How It Works footer with the official Star69AI wordmark and current Communications, Evolved. tagline.
- Replaced the text-only Trust Lab footer brand with the official wordmark and added responsive sizing and readable link treatment in trust-lab.css.
- No Worker, D1, authentication, billing, Retell, Stripe, PayPal, Resend, customer/prospect data, or production configuration changed.
- Review source changes and run GitHub Pages deployment plus desktop/mobile visual checks before calling the work live. The frozen site-header.js and site-header.css files were not modified.

## Restore the approved cinematic menu and retain footer refinements — 2026-11-17

- Feature branch: `restore/cinematic-menu-pr215-footer-refinement-2026-11-17`, based on current `main` after inspecting the project handoff, current shared header/footer files, and the exact merged PR #215 implementation.
- User reconfirmed PR #215's design as the approved baseline after the simplified navigation in PR #243 failed to meet expectations.
- Restores PR #215's full-width cinematic cover and interactive MENU control, translucent Mission Control destination panel, 18 illuminated navigation destinations, active-page state, responsive grid, keyboard Escape behavior, outside-click close, focus return, and inert-state accessibility.
- Uses the current designated hero asset `/assets/image_hero.webp` instead of the obsolete filename referenced by the original PR #215 implementation.
- Restores the PR #215 compact utility strip for Partner Login, Client Console and Initiate Contact; removes the conventional permanent navigation bar.
- Retains PR #243's footer readability and compact logo refinements, including high-contrast footer text/links and reduced wordmark size/padding. Retains canonical `main_logo.webp` normalization for legacy footer logos.
- No Worker, D1, authentication, billing, Retell, Stripe, PayPal, Resend, customer/prospect data or production configuration changed.
- Source-level JavaScript syntax and CSS structure checks are required before review. Browser visual QA and GitHub Pages deployment must be verified separately; this branch is not merged or published. Do not merge `main` without explicit user approval.

## Restore full public navigation and compact readable footer — 2026-11-17

- Feature branch: `fix/restore-navigation-compact-readable-footer-2026-11-17`, created from current `main` after inspecting the simplified shared header, homepage markup, prior navigation implementation and footer styles.
- Root cause: the simplified shared header replaced the full navigation with a cinematic sticky banner and three buttons; its installer also removed the legacy homepage navigation, including the hamburger menu. This removed the primary site destinations and the hamburger interaction instead of resolving the overlapping/persistent navigation.
- Restored a full Star69AI public navigation using the canonical `assets/main_logo.webp` wordmark, Home, Features, Pricing, How it works, Industries, Explore dropdown, 55+ Languages dropdown, Partner, Client Login and Get Started. The menu collapses to an accessible hamburger navigation on smaller screens, with Escape/outside-click/link-close behavior and current-page highlighting.
- Removed the persistent/sticky positioning and oversized hero-banner header from the public navigation. The header now occupies normal document flow and cannot remain fixed over the hamburger menu or page content.
- Reworked footer styles for high-contrast light text and links on the dark background. Reduced the footer wordmark from 240px to 150px, removed excess logo padding/margins, and tightened the brand column so the navigation links and contact details use the available space.
- Kept the existing canonical footer logo normalization and all footer destinations/content. No client/admin portal navigation, Worker, D1, authentication, billing, Retell, Stripe, PayPal, Resend, customer or prospect data/configuration changed.
- Source-level syntax and selector checks are required; real desktop/mobile browser visual QA and GitHub Pages deployment remain unverified. Review via PR; do not merge `main` without explicit user approval.

## Simplified sticky header, legacy header removal and enforced dark footer — 2026-11-17

- Feature branch: `fix/simplify-sticky-header-dark-footer-2026-11-17`, created from current `main` after reading this handoff and inspecting the shared header/footer implementation and homepage.
- Root cause of the duplicate/persistent logo menu: the homepage still contained a second legacy `s69-header`, its standalone menu controller and an orphaned `reference-topbar` controller. The shared installer also left room for legacy public header variants on pages with different markup.
- Removed the homepage's old `s69-header` markup and its menu scripts/styles. The shared header installer now removes retired public-site header variants, prevents duplicate shared headers, and leaves nested component headers (such as the AI assistant panel) alone.
- Replaced the old mission-control dropdown with one compact, full-width sticky header: the cinematic `image_hero.webp` banner remains visible and the only header actions are **CLIENT**, **PARTNER**, and **INITIATE CONTACT**. Removed the separate left-side header logo/mark and the legacy hamburger navigation. The three actions stay visible as part of the entire sticky header while scrolling.
- Corrected footer theming with high-specificity dark background and readable text rules in the shared stylesheet, plus a final runtime theme guard injected after page styles. The official footer wordmark remains intact.
- Homepage source no longer contains the old `s69-header` or `reference-topbar` menu controller. Removed the unused public-header rules for `.topbar`, `.reference-topbar`, `.reference-nav`, `.menu-toggle`, `.client-login-global` and associated retired brand/menu classes from the shared public `styles.css`; the only remaining legacy-selector references are deliberate cleanup selectors in the installer so stale markup is removed from older pages.
- No Worker, D1, authentication, billing, Retell, Stripe, PayPal, Resend, customer or prospect data/configuration changed. Source validation and real desktop/mobile visual testing are required before merge.
- Review through PR. Do not merge `main` without explicit user approval.

## Mobile navigation overlay, compact cockpit banner and dark footers — 2026-11-17

- Feature branch: `fix/mobile-navigation-footer-banner-2026-11-17`, created from current `main`.
- Corrected the mobile mission-control menu so it opens as a full-viewport overlay above persistent page navigation and content, with a fixed close control, independent scrolling, and background scroll lock. The open state is reflected on the body and cleared on close.
- Corrected the authenticated client cockpit drawer to sit above all page layers, lock background scrolling while open, and close with Escape, the backdrop, or a navigation selection.
- Removed the Star69AI logo graphic from both the shared mission-control menu identity and the persistent client cockpit sidebar; the navigation labels remain.
- Reduced the client cockpit cinematic banner from 112px to 98px on desktop and to 68px/64px on mobile breakpoints while preserving the hero artwork and icon.
- Applied a consistent deep-dark background and light readable text to site footers so the official wordmark remains legible across themes.
- No Worker, D1, authentication, billing, Retell, Stripe, PayPal, Resend, customer or prospect data/configuration changed.
- Source validation and live mobile visual testing remain pending. Review via PR; do not merge `main` without explicit approval.

## Sitewide header/footer cleanup and Navigator AI Assistant Eli — 2026-11-17

- Feature branch: `fix/sitewide-brand-cockpit-eli-2026-11-17`, created from current `main` commit `c4cbbd0608f6efbca3b3b8b7e2dd01c858155f90`.
- Audited the shared public header installer, canonical logo normalization, footer insertion behavior, client portal header/greeting, and cockpit layout. The shared installer previously normalized only the first footer and only its first matching brand image, allowing duplicate/legacy footer logos to survive.
- Root cause also included malformed trailing-slash regular expressions in the shared header script. Corrected both path matchers; the previous invalid regex flags could prevent the entire shared header/footer installer from executing.
- Updated the shared installer to normalize every footer, keep exactly one canonical full Star69AI wordmark per footer, and remove duplicate legacy/icon-only Star69AI logo images and their otherwise-empty links. Existing header/navigation behavior and non-brand footer content remain.
- Replaced retired logo asset references with `assets/main_logo.webp` in the About, Pricing, Trust Lab, partner program/admin, newsletter admin, Trust Lab admin/dashboard, blog index/episode, and roofing industry pages inspected during this pass. Other public pages using the shared installer are normalized at runtime.
- Refined the client cockpit's cinematic `image_hero.webp` banner to a slightly taller but still compact header with a lighter overlay and improved focal positioning. The yin-yang icon remains the compact header mark; the large wordmark is not reintroduced.
- Replaced device-time “Good morning/afternoon/evening” copy with “Welcome back” plus the customer's first name when available, avoiding incorrect time-of-day greetings from device timezone/clock differences.
- Added the minimized-by-default **Eli — Navigator AI Assistant** launcher on the left side of the authenticated cockpit. Opening it lazily loads the existing Star69AI Concierge Worker iframe; the panel has a clear identity header, close/minimize control, responsive sizing, safe-area spacing and keyboard-accessible controls. It is hidden until a customer workspace is loaded and does not cover the dashboard while minimized.
- No Worker, D1, authentication, billing, Retell, Stripe, PayPal, Resend, customer/prospect records or production configuration changed.
- Required validation: JavaScript syntax checks for the shared header and client script; verify footer deduplication on pages using the shared installer; inspect cockpit banner and Eli widget at desktop/tablet/mobile sizes; confirm the Concierge iframe loads and conversation works in an authenticated browser session. Source changes remain unmerged and unpublished. Do not merge `main` without explicit user approval.

## Brand asset roles, visible banner repair and client greeting — 2026-11-17

- Canonical brand assets are distinct: `assets/main_logo.webp` is the full Star69AI wordmark; `assets/Icon_main.webp` is the standalone yin-yang mark; `assets/image_hero.webp` is the cinematic banner artwork. Never use the yin-yang icon as a replacement for the full logo in full-brand contexts.
- The shared mission-control menu now uses the real `Icon_main.webp` asset instead of a hand-drawn inline SVG. The public-site banner image layer was behind the cover's opaque background due to its negative stacking order; the CSS now places the image above the background and below its shade/text/navigation layers.
- Shared header installation replaces recognizable legacy Star69AI logo images with `main_logo.webp`, while preserving the standalone icon asset. Footer logo normalization remains in place.
- The client console top bar is now a compact `image_hero.webp` banner with the `Icon_main.webp` mark and account controls. The sidebar uses only the yin-yang icon; the oversized wordmark is removed.
- The client workspace greeting uses the browser's local time and the customer's contact first name when available: morning 05:00–11:59, afternoon 12:00–16:59, evening 17:00–04:59. The business name remains the workspace title. No customer data is sent to a new service and no Worker, D1, authentication or billing behavior changes.
- Source changes only on `branding/client-header-greeting-logo-cleanup-2026-11-17`. Verify icon/banner assets on GitHub Pages, desktop/mobile layouts, the client greeting with authenticated customer data, and legacy logos on public pages after deployment. Do not merge `main` without explicit approval.

## Official Star69AI logo and cinematic hero banner — 2026-11-17

- Feature branch: `branding/main-logo-and-hero-banner-2026-11-17`, created from current `main`.
- Confirmed both supplied assets already exist in the repository: `assets/main_logo.webp` (transparent horizontal Star69AI logo with yin-yang emblem) and `assets/image_hero.webp` (wide 16:9 cinematic space-horizon banner).
- Updated the shared public-site header to use `image_hero.webp` as its primary banner and `main_logo.webp` as the official brand mark in the utility/navigation bar.
- Updated the shared header installer to replace legacy Star69AI logo images in existing page footers with `main_logo.webp`, or insert the official logo where a page footer has no logo.
- Updated homepage Open Graph/Twitter share artwork and image preload to use `image_hero.webp`; homepage footer uses `main_logo.webp`.
- Updated the client portal, agency admin console and partner portal header logos to `main_logo.webp`; replaced the client sidebar's text-only brand mark with the official logo.
- Preserved existing navigation, hero content, portal authentication, dashboard functions, and backend integrations. No Worker, D1, billing, Retell, Stripe, PayPal, Clerk, customer, prospect or email behavior changed.
- Source-level checks confirm both asset paths exist on `main`, the shared header points to the new hero/logo assets, homepage social artwork and preload point to the hero image, all three standalone portals point to the official logo, and appended CSS has balanced braces.
- Browser visual QA at desktop/mobile widths and live GitHub Pages deployment remain outstanding. Review via PR; do not merge `main` without explicit user approval.

## Shared Resend delivery pipeline and Marketing Outreach prospect resolution — 2026-11-17

- Feature branch: `fix/shared-resend-marketing-delivery-2026-11-17`, created from current `main` after reading this handoff and inspecting the current Admin, client and Worker email paths.
- Added one Worker-level `sendResendEmail` helper and routed both the authenticated client call-details email endpoint and the Admin Marketing send endpoint through it. Both now share the same Resend request structure, idempotency-key handling, one retry for rate-limit/server/transport failures, sanitized provider-code logging, reference IDs and normalized provider error categories.
- Kept each message type's own authorization and content rules: client call details still require Clerk customer authentication and a call row scoped to that customer; marketing still requires Admin authorization, active prospect status, initial/follow-up validation, seven-day cooldown, 25 sends per rolling 24 hours, Advertisement disclosure, Star69AI phone and protected postal address, unsubscribe link and one-click unsubscribe headers.
- Addressed the separate prospect-ID failure: Admin now includes the selected prospect's email as a secondary lookup key; Worker only uses that key if the ID is absent/invalid, resolves exactly one existing prospect using the normalized email fields, and still loads the record by its database ID before sending. Ambiguous or missing email matches are rejected.
- Admin now displays the Worker-provided reference ID, provider code and HTTP status in the send feedback instead of hiding useful diagnostics. Updated the Admin script cache-bust.
- No email was sent; no prospect/customer record, unsubscribe state or send history was changed. No secrets or production bindings were changed.
- Source-level review confirmed both send routes use the shared helper and the marketing disclosure, footer, unsubscribe headers, cooldown and daily cap remain in place. Full JavaScript syntax/runtime tests, authenticated browser testing, Resend provider testing, merge and Worker deployment remain outstanding.
- Review via PR. Do not merge into `main` or deploy the Worker without the user's separate explicit approval.

## Star69AI marketing email advertisement disclosure — 2026-11-17

- Feature branch: `fix/marketing-advertisement-disclosure-2026-11-17`.
- Every marketing/prospecting email generated by the Admin Marketing send route begins with a clear `ADVERTISEMENT` disclosure in the email body: a plain-text first line and a prominent first HTML paragraph.
- The subject line is not prefixed or altered by the disclosure; the operator's reviewed subject remains unchanged.
- Preserves the existing Star69AI phone and protected postal-address footer, unsubscribe link, and List-Unsubscribe / one-click unsubscribe headers.
- This is a source change only until reviewed, merged and deployed to the Cloudflare Worker. No emails were sent and no prospect/customer data was changed.

## Star69AI marketing email business contact footer — 2026-11-17

- Source change merged through PR #221 (merge commit `adeb152fe9fdbd3ad6a8d4555f203384f477f18f`).
- Updated the existing marketing-send route so every marketing email footer includes Star69AI's business phone number and the configured business postal address, in both plain-text and HTML versions. The one-click unsubscribe link and List-Unsubscribe headers remain unchanged.
- The business phone is a public business contact detail in the Worker source. The mailing address is stored only as the protected Cloudflare Worker secret `BUSINESS_POSTAL_ADDRESS`; it is not committed to the repository.
- **Production deployment completed 2026-11-17:** Cloudflare Worker `avr-platform-api`, version 76, 100% traffic, deployment `b8e57620-ec32-44a7-8790-566e7fdca51a`. Version source commit `73e6cf285c8fe66bb3b35b6a897516c689b04b52` matches merged GitHub main.
- Version 76 preserves the existing plain-text, secret-text and D1 bindings, including Clerk, Resend, Retell, Stripe and the production D1 database. The protected mailing-address secret binding was verified present on the deployed version.
- The deployment includes the PR #220 initial-send/follow-up safeguards, seven-day cooldown, 25-send rolling 24-hour limit, and the PR #221 contact footer.
- No marketing emails were sent and no customer/prospect data was changed during configuration or deployment. The send flow has not yet been tested by sending a live email.

## Marketing prospect date tree and repeat-outreach safeguards — 2026-11-17

- Feature branch: `feature/marketing-date-tree-send-guard-2026-11-17`.
- Updated the existing Agency Admin Marketing Outreach tab rather than creating a second marketing console.
- Prospects are grouped into expandable date branches by their `created_at` date. Each branch shows its prospect count; the newest date opens by default. Prospect rows show contact status, number of recorded sends and most recent send date.
- The admin prospects API now returns each prospect's recorded send count and latest send timestamp from `avr_marketing_sends`.
- Worker send protection now allows only one initial outreach per prospect. A later message must explicitly carry the follow-up action, and the existing seven-day cooldown and 25-per-rolling-24-hour cap remain enforced server-side. Unsubscribed/non-active records remain blocked.
- The compose UI labels the first message as initial outreach and subsequent messages as follow-ups. Follow-up copy is prefilled separately and still requires individual review and confirmation.
- Source syntax checks passed for the updated Worker and admin JavaScript; CSS brace balance is zero. No production Worker deployment or live browser/email test was performed. Review through PR; do not merge `main` or deploy the Worker without the user's explicit approval.
- **Historical-send limitation:** production `avr_marketing_sends` contained zero records at implementation time. The safeguard reliably blocks messages recorded by this console, but it cannot infer emails sent manually or through another provider before tracking began. Those prospects must be marked/recorded as previously contacted before any first send through this console; do not assume the current empty history proves no one was emailed elsewhere.
- No marketing emails were sent as part of this work.


## Learning Center dark-text contrast repair — 2026-11-16

- Feature branch: `fix/learning-center-dark-text-contrast-2026-11-16`, created from current `main`.
- Root cause: the shared `readability.css` applies dark foreground defaults to generic `main` headings, paragraphs and links. The Learning Center uses a dark `.ih-page` theme, but its own stylesheet did not explicitly override all heading and nested-list colors. Existing card headings and list text could therefore inherit dark text on dark navy surfaces.
- Added page-scoped contrast rules to the existing `intelligence-hub.css` used by both the Learning Center landing page and the Receptionist Architect curriculum. Explicitly covers headings, body copy, nested lists, cards, tags, links, estimator results and footer text while preserving the green primary CTA and outlined secondary CTA colors.
- No new stylesheet, duplicate component, page redesign, JavaScript, Worker, D1, billing, authentication or customer data changes.
- Source-level review confirms both Learning Center pages load `intelligence-hub.css` after `readability.css`; the scoped rules are appended to the latter-loaded page stylesheet. Browser visual QA at desktop/mobile widths and live GitHub Pages publication remain to be verified.
- Review through PR; do not merge `main` without the user's explicit approval.

## Site-wide contrast, radio-choice guidance and AI Challenge CTA copy — 2026-11-16

- Feature branch: `fix/sitewide-contrast-radio-and-challenge-copy-2026-11-16`, created from current `main`.
- Extended the existing final-loaded `readability.css` contrast guardrails to cover legacy dark sections, dark cards, the standalone Receptionist Architect challenge, workflow/example cards, reward panels and other dark surfaces. Added light body copy, high-contrast headings and readable links while retaining explicit light-surface text colors.
- Added a short explanation immediately before the checkout subscription-timing radio choices. The field group is now programmatically labelled and references its helper text; users are told to choose one option and what each timing choice means.
- Added explanatory copy beside the homepage AI Challenge CTA and the challenge difficulty/start control. It explains the practical learning value (45 realistic scenarios; caller intent, useful detail capture and approved next steps) and the Starter/Pro/Expert achievement milestones associated with 5%/10%/15% monthly-plan reward levels.
- Reward copy remains transparent: achievements are stored locally in the browser and reward redemption is not enabled. No claim was added that a discount is currently redeemable.
- No backend, Worker, D1, billing, Stripe, PayPal, authentication, Retell, customer records or challenge scoring logic changed.
- Source-level review performed for the touched selectors and exact radio/CTA placements. Browser visual contrast testing across every viewport/page and live GitHub Pages publication remain to be verified.
- Review through PR; do not merge `main` without explicit user approval.

## Retro space-exploration brand refresh — 2026-11-16

- Feature branch: `design/retro-exploration-brand-2026-11-16`, created from current `main`.
- Refined the existing homepage (no parallel theme or duplicate landing page) with original space-exploration copy: “Ready to Explore?”, “It’s our business to bring you more business”, “It’s not science fiction anymore”, “See how far your business can go”, and “Are you ready to come aboard? The future is waiting.”
- Added a restrained mission-briefing label, subtle starfield drift, original geometric display typography (Michroma), and IBM Plex Mono technical labels, using the existing dark Earth-at-night hero and neon palette.
- Preserved the existing hero artwork, primary custom-demo CTA, demo form and Formspree destination, November offer, navigation/client login, pricing, managed-service disclosures, industry sections and assistant behavior. No backend, Worker, D1, billing, auth, Retell or customer data changed.
- This is a visual/copy homage to classic space exploration, not a Star Trek replica: no protected dialogue, logos, characters, uniforms, or official-affiliation claims were added.
- Static HTML/source and responsive CSS review remain required; live desktop/mobile browser QA and GitHub Pages publication are not yet verified. Review via PR; do not merge `main` without explicit user approval.

## Business Intelligence & Receptionist Performance Center — 2026-11-17

- Feature branch: `feature/business-intelligence-performance-center`. Enhances the existing authenticated THE COCKPIT Overview; no duplicate dashboard, navigation, API route or database table.
- Adds a customer-scoped performance summary to the existing `/api/client/dashboard` response using aggregate queries over `avr_calls`: current UTC calendar-month call count and call duration, average call duration, provider-analyzed positive/neutral/negative sentiment counts, previous-month call count, and daily call counts for the last 14 days.
- Timestamp aggregation normalizes existing second- and millisecond-based `start_timestamp` values. It does not read another customer's calls; every query is filtered by the authenticated customer ID.
- Adds an Overview panel with current-month calls, total call minutes, average duration, positive sentiment share among calls with a recognized sentiment, a 14-day call-volume chart, and a sentiment breakdown. Missing sentiment is excluded from the sentiment denominator.
- Clearly labels sentiment as provider analysis, not a measure of lead quality or customer satisfaction. Explicitly discloses that bookings, qualified leads, missed-call classifications and revenue are not currently captured as structured outcomes and are not inferred.
- No D1 migration, schema change, new route, third-party integration, billing behavior, Retell behavior, customer records or production configuration is changed.
- Verification performed: client JavaScript syntax parse; Worker JavaScript syntax parse after normalizing its module default export; CSS brace balance; HTML tag nesting and performance ID checks; SQLite aggregate test with mixed timestamp units and multiple customer IDs. Authenticated browser QA and production deployment remain outstanding.
- Preserve all existing portal pages, authentication, customer scoping, minute vault and fixed 75% overage enforcement.



## Dashboard enhancement follow-through — 2026-11-16

- Extended the existing dashboard enhancement branch and PR #205; no new dashboard, duplicate API route, table, or component system was created.
- Call details now present a factual at-a-glance panel using existing call record fields: caller number, call status, sentiment, direction, duration, disconnection reason and provider-generated call summary. Callback requests and lead urgency are not separate structured fields in the current data model; customers are directed to review the transcript rather than being shown invented lead data. Existing transcript, recording and manual email actions remain.
- Added a minute breakdown using the existing dashboard usage response: included minutes used/remaining, Minute Vault balance/usage, billable overage used and remaining distance to the fixed 75% ceiling. Flex prepaid accounts do not display subscription-minute breakdowns. The overage-ceiling remainder is explicitly labeled as a ceiling, not payment authorization; existing backend eligibility and saved-card checks remain authoritative.
- Expanded the existing onboarding checklist into a five-step progress view derived from the existing onboarding response. The final managed launch and call-testing step remains pending in the client view; payment completion is not misrepresented as a completed production launch.
- Improved existing automatic call-summary email preferences with an ON/OFF and recipient-count status, immediate toggle feedback, and client-side validation aligned with the existing Worker limits (maximum ten valid addresses; at least one recipient when enabled). Existing customer-scoped Worker endpoint and D1 settings remain unchanged.
- No Worker API, D1 schema, migration, billing, Retell, authentication or production configuration was changed for these presentation enhancements. Browser, live email, billing, Retell and production tests remain outstanding.
## Client dashboard enhancement — 2026-11-16

- Feature branch: `feature/dashboard-enhancement`, created from current `main` after confirming the requested branch did not already exist. Current dashboard work is based on the existing static GitHub Pages client portal at `/client/` (THE COCKPIT), not a new Next.js app or replacement dashboard.
- Repository audit completed first. Read this handoff and inspected the current `client/index.html`, `client/client.js`, `cockpit.css`, `cloudflare/platform-worker.js`, `cloudflare/schema.sql`, relevant migrations, `OVERAGE_PROTECTION.md` and `FLEX_PAYG_IMPLEMENTATION.md`. Current main was `57a636a2a1deec805fe27a25a1acca5a8332302a`. The requested branch was absent; the existing open PRs were unrelated to the client dashboard (#168, #135, #112, #99, #95, #89 and #35).
- Existing client navigation already has seven pages: Overview, Receptionist, Plan & Billing, Upgrades, Call Activity, Support Center and Knowledge Center. Existing functionality includes Clerk session authentication, authenticated Worker requests, per-customer D1 data, Retell agent/number/call history, transcripts and available recordings, call-detail email, configurable call-summary recipients, Stripe billing portal and checkout, PayPal setup/Flex flows, Minute Vault, support tickets, agent change requests, add-on requests, and searchable knowledge articles. The existing premium dark navy/neon-green visual system and mobile navigation were already in `cockpit.css`; these were preserved.
- Relevant existing D1 data includes `avr_customers`, `avr_agents`, `avr_numbers`, `avr_calls`, `avr_minute_vault_periods`, `avr_minute_vault_allocations`, `avr_minute_vault_events`, `avr_overage_call_reservations`, `avr_overage_billing_ledger`, `avr_call_email_settings`, `avr_support_tickets`, `avr_agent_change_requests`, `avr_addon_orders`, `avr_paid_onboardings`, `avr_payg_wallets`, `avr_payg_wallet_ledger`, `avr_payg_topups`, `avr_billing_events` and Retell webhook/event history. Client Worker routes resolve the signed-in Clerk user with `customerFor` and scope customer-owned reads/writes to that resolved customer ID. This source audit is not a penetration test.
- **Stage 1 — IMPLEMENTED AND TESTED (repository/source audit):** recorded the existing routes/pages, frontend files, Worker, relevant D1 tables/migrations, billing and Retell integration points, current open PRs and branch state. Live Stripe account products, actual customer records and assigned Retell resources were not directly inspected because no production secrets/account session was used.
- **Stage 2 — IMPLEMENTED BUT NOT VERIFIED (source-level):** preserved the existing fixed 75%-of-included-minute overage cap and Minute Vault logic. Starter is 300 included + 225 maximum overage; Growth 600 + 450; Pro 1,200 + 900. Overage requires the existing saved-payment authorization. The dashboard now obtains the current subscription price from the Stripe subscription's Price object, with a fallback to the configured Stripe catalog Price; frontend hardcoded monthly plan amounts were removed from the current-plan overview tile. Stripe API responses were not tested against a live account. Corrected the exhausted-capacity Retell inbound response to return explicit `call_inbound.reject=true` rather than an empty successful object. No D1 migration or secret/configuration change was required.
- **Stage 3 — IMPLEMENTED BUT NOT VERIFIED (source-level):** retained the existing dark visual system and responsive navigation; added a clear receptionist readiness pill, accessible usage progress semantics, 50%/75%/90% included-minute visual warnings and responsive filter controls. The receptionist indicator says `LIVE SETUP` only when the account is active/billing-eligible and a non-demo agent is assigned to a customer number; Flex readiness comes from the existing wallet eligibility endpoint. It is a configuration/readiness indicator, not a live call monitor or external health probe.
- **Stage 4 — IMPLEMENTED BUT NOT VERIFIED:** added client-side Call Activity search across caller number, business number, summary, transcript, status and direction, plus a status dropdown populated from the actual latest 50 calls returned by the existing dashboard endpoint. No duplicate API route, database table or call-history component was created. Existing playback, transcript, email and detail controls remain.
- **Stage 5 — NOT IMPLEMENTED / BLOCKED BY MISSING BACKEND SUPPORT:** a true live-call monitor is not exposed by the current client dashboard API; structured lead records/outcome extraction and lead-conversion analytics are not represented by the current client response/D1 schema. These must not be faked with sample records or guessed from transcript text. Existing call volume and summaries remain available.
- Updated `project-context/OVERAGE_PROTECTION.md` to remove obsolete administrator-entered allowance language and document the fixed plan cap, vault sequence, payment authorization, inbound rejection contract, and distinction between visual 50/75/90% usage warnings and backend overage notifications.
- Source checks on this branch: client JavaScript syntax parsed successfully; Worker JavaScript syntax parsed successfully after adapting the module export for syntax checking; CSS braces balanced; HTML section tags balanced; no sample phone/call rows introduced; current-plan monthly price no longer uses hardcoded screenshot amounts; the 75% cap expression and explicit inbound rejection remain present.
- **Not yet verified:** authenticated real-customer desktop/mobile browser testing, real Stripe Price retrieval, Retell inbound webhook behavior on assigned production numbers, concurrent-call boundary testing, production Worker deployment and GitHub Pages publication. Do not mark these end-to-end checks complete or claim the branch is live.
- No Clerk auth changes, Stripe configuration changes, PayPal settings, customer records, production D1 data, D1 migrations, Retell agent assignments, Resend settings or live deployments were changed. Review this work through a PR; do not merge `main` without the user's explicit approval.

## AI Challenge desktop layout refinement — 2026-11-16

- Follow-up on PR #202, branch `feature/challenge-flow-examples-reward-copy-2026-11-16`.
- Widened the challenge content container on desktop while keeping the question/game card and hero copy constrained for readability. The workflow explainer now uses three roomy horizontal step cards and three example cards per row on wide desktop; examples switch to two columns at tablet widths and one column on mobile. Mobile retains the compact stacked numbered-step treatment.
- Increased desktop card padding and body text size to improve hierarchy and scanning. This addresses the desktop/mobile layout mismatch reported by the user.
- Source CSS and responsive media-query boundaries were reviewed. Actual browser viewport testing remains outstanding; do not claim visual verification or publication until checked after Pages deploys.

## AI Challenge workflow explainer and reward-status clarification — 2026-11-16

- Feature branch: `feature/challenge-flow-examples-reward-copy-2026-11-16`.
- Expanded `challenge/index.html` with a three-step receptionist design method: understand the caller's request, capture only useful details, and take the correct approved next step. Added six detailed industry examples for roofing, plumbing, HVAC, cleaning, auto service and real estate.
- Replaced the vague “Rewards are not automatically applied yet” copy with precise terms: Starter 5%, Pro 10%, Expert 15% off eligible monthly subscription payments for 12 months; no setup-fee discount; no stacking with partner/prepaid offers. The page clearly says browser-only progress is not account proof and cannot apply a discount.
- Challenge completion remains browser-local only. The current implementation has no authenticated server-side completion record, verification endpoint or checkout redemption path. **Do not tell customers that challenge discounts are redeemable.** Enabling actual rewards requires an authenticated account flow, server-verified completion for each level, one-time eligibility/redemption records and server-side checkout enforcement, plus tests for replay, tampering, duplicate redemption and offer stacking.
- No Worker, D1, Stripe, PayPal, Clerk or production configuration was changed. Website publication and browser testing remain pending.

## Homepage call-flow card containment correction — 2026-11-16

- Follow-up branch: `fix/homepage-call-flow-card-containment-2026-11-16`. The homepage's six additional industry examples were present inside the hero preview, and `design-refresh.css` was already linked by `index.html`; the issue was insufficient defensive sizing/overflow rules for nested grid items and their text.
- Added explicit border-box sizing, zero minimum widths, width/max-width constraints, text wrapping and overflow containment to the hero preview, three-stage flow cards and six industry example cards. The example grid is explicitly three columns on desktop, two on tablet and one on narrow mobile.
- No content, checkout, Worker, D1, billing, authentication or customer data changed. Browser viewport verification is still required after GitHub Pages publishes the change.

## November 2026 3FORFREE promotion — LIVE activation

- Public campaign: `3FORFREE`, available for new monthly subscription signups through November 30, 2026 (UTC date boundary enforced by the checkout Worker). The first two monthly subscription invoices are charged at standard price; the third monthly subscription invoice receives a one-time 100% subscription discount after the second successful paid subscription invoice.
- Standard $99 setup fee remains unchanged and is collected separately via PayPal after demo approval. Taxes, usage and third-party charges are not discounted. Prepaid plans and discounted partner referrals are excluded; other promo codes are rejected by the public checkout handler.
- GitHub PR #182 merged into `main` as `2f1ce942ebd3f1232c925f5112492128c2cf3063`; follow-up PR #183 added the existing-client checkout guard and merged as `1e176c6d52530c6edd43ebf5df6ea65654524ba8`.
- Production D1 migration `cloudflare/migrations/20261115_3forfree_promotion.sql` applied to database `avr-trust-lab` (`6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`). Verified customer promo columns and `avr_3forfree_invoice_events` table.
- Live Stripe coupon: `STAR69AI_3FORFREE_2026_11_NOREDEEM` (100% off, duration once, no Stripe redeem_by; Star69AI checkout enforces the November signup window). An earlier coupon with a Stripe redeem_by date was deleted before use because that date would have prevented applying the reward after the second payment in a later month.
- Cloudflare Worker `avr-platform-api` latest production deployment: `99ae8159-f418-4ec7-ab0a-984fd79e6054`, version `82b5be0f-10b8-4079-8c9e-279ca70ac53d` (100% traffic). Binding `STRIPE_COUPON_3FORFREE` is a plain-text binding containing the live coupon ID. Existing D1 and secret bindings were retained. A server-side guard blocks existing client accounts from submitting the public acquisition code.
- Activation is complete at the Stripe, D1 and Worker layers. Live public website rendering / GitHub Pages publication could not be independently fetched from this runtime; verify the homepage, pricing and `checkout.html?promo=3FORFREE` in a browser before advertising the campaign.

## November 2026 3FORFREE promotion — implementation branch

- Feature branch: `promo/3forfree-november-2026`. Adds the public November offer banner to the homepage and pricing page, pre-fills and captures `3FORFREE` in checkout, and publishes matching FAQ/Terms copy.
- Intended terms: new monthly customers only; two successfully paid monthly subscription invoices at standard price, then one 100% subscription-only discount on the third monthly invoice. The $99 setup fee, usage, taxes and third-party charges are not discounted. Not combinable with discounted partner referrals, AI Challenge rewards or prepaid plans. Redemption window ends November 30, 2026.
- Worker validates the code and configured Stripe coupon, records the promo on the customer, and applies the one-time 100% coupon after the second qualifying paid plan invoice. A D1 migration tracks customer promotion state and deduplicates invoice events.
- **Activation gate:** set Worker secret/binding `STRIPE_COUPON_3FORFREE` to a Stripe coupon ID configured as 100% off with duration `once`; apply `cloudflare/migrations/20261115_3forfree_promotion.sql` to production D1; deploy the updated `avr-platform-api` Worker; then test the full monthly flow in Stripe test mode before public activation. Do not claim the offer is redeemable until all three steps and end-to-end tests pass. Do not apply the migration twice.
- The feature branch is not merged or deployed. Production Stripe/Cloudflare configuration has not been changed.

## Mobile AI assistant and homepage demo disclosure — 2026-11-15

- Homepage mobile assistant layout is adjusted so the receptionist image and chat widget stack vertically, the chat iframe receives a tall mobile viewport (at least 640px, 680px on narrow phones), and the widget is not clipped by the former short image-column height.
- Homepage custom-demo AI Challenge disclosure now has an explicit pale background and dark green high-contrast text, including responsive type sizes. Reward terms remain unchanged: Starter 5%, Pro 10%, Expert 15% off monthly subscription payments for 12 months; no setup discount, no partner/prepaid stacking, and no redemption until secure account-based verification is enabled.
- Source-only change on `fix/mobile-ai-assistant-and-challenge-disclosure-2026-11-15`. Mobile browser/iframe interaction testing and GitHub Pages publication remain to be verified.

## Partner setup-fee correction and public program explanation — 2026-11-15

- Partner referrals no longer discount the one-time setup fee. The setup fee remains $99 for monthly-plan customers regardless of partner referral type; six-/twelve-month prepaid plans continue to waive setup under their separate offer.
- Discounted partner referral links provide 15% off eligible monthly subscription payments for the first 12 months only. Standard referral links preserve attribution and commission eligibility without a customer discount. Partner discounts cannot stack with AI Challenge rewards or prepaid offers.
- Public `/partners/` page now explains the program and publishes the commission tiers: 20% for 1–4 active referred customers, 25% for 5–14, and 30% for 15+. It also explains eligible collected subscription revenue, exclusions, 30-day validation, $50 minimum and monthly PayPal review.
- Partner Center referral labels and terms explicitly state that the $99 setup fee is not discounted. CSS `[hidden]` is enforced with `display:none!important` because component display rules otherwise overrode the browser's hidden attribute and left the signed-out prompt visible after Clerk sign-in.
- The platform Worker now prices partner-attributed setup orders at $99, validates captures against $99 and records no setup discount. Existing historical setup invoice rows retain their original amounts/reasons for audit; this change does not rewrite completed transactions.
- The original partner setup-fee correction was recorded on `fix/partner-portal-offer-and-onboarding-2026-11-15`; the consolidated checkout, client portal, admin display, legal-copy and Worker enforcement correction is on `fix/setup-fee-never-discounted-2026-11-15`. Merge/publish and Worker deployment require review and explicit approval. Existing PayPal approval orders created at the old $84.15 amount must not be captured under the new policy; customers must resume checkout to receive a fresh $99 order.

## Current promotion and setup-fee limits — 2026-11-15

**Supersedes all older promotion notes below:** any historical reference to a 50% partner setup discount, a 50% challenge setup reward, 10% challenge discount, or stacking challenge and partner offers is obsolete and must not be used for current quotes, UI, checkout or customer communications.

- **Maximum customer discount for AI Challenge and partner referrals: 15%.** No challenge reward or partner link may offer a discount above 15% on any component.
- **AI Challenge:** Starter 5%, Pro 10%, Expert 15% off monthly subscription payments for the first 12 months. Challenge rewards never discount the setup fee. Challenge progress is local-only and reward redemption is not yet enabled; do not imply that an achievement is a coupon or applied discount.
- **Partner discounted referral link:** 15% off eligible monthly subscription payments for the first 12 months only. The one-time $99 setup fee is never discounted. Standard partner link carries attribution and commission eligibility but no customer discount. Partner offer details remain private in Partner Center and authenticated customer checkout/dashboard surfaces.
- **No stacking:** AI Challenge, partner referral and prepaid offers are mutually exclusive. Prepaid remains 25% off six months / 35% off twelve months and waives setup; this separate prepaid program is not subject to the 15% cap for challenge/partner links.
- **Server-side enforcement:** Public demo-first checkout always calculates $99 (9,900 cents) for monthly customers, regardless of partner attribution or offer mode. Prepaid setup remains $0. The browser cannot choose or override this amount. Pending legacy onboarding records are normalized to $99 before a new PayPal order is created; an old PayPal approval URL for a discounted setup amount must not be captured, and the customer must resume checkout to receive a fresh $99 order. Historical invoice rows retain their original amounts and are labeled as legacy records for audit.
- **Partner commissions:** Preserve the current 20% / 25% / 30% active-referral tiers; calculate only on eligible subscription amounts actually collected after discounts. Exclude setup fees, taxes, usage, phone rental, carrier pass-through, unpaid invoices, refunds and chargebacks.
- Promotion copy must agree across homepage, challenge, pricing, checkout, FAQ, Terms, partner portal, client dashboard and Agency Admin. Never expose private partner referral URLs/codes on public pages. Do not reactivate challenge coupons or claim redemption until server-side challenge verification and one-time redemption are implemented and tested.

## Automatic overage billing implementation — merged to main 2026-11-15

- Feature branch: `feature/automatic-overage-billing-2026-11-15`. Merged through PR #159 (merge commit `aae320a9f6e25bef8e965b762a08c48c43d67aba`). As verified 2026-11-16, the production `avr-platform-api` Worker is deployed at 100% traffic and the production D1 schema contains the overage billing ledger and call-reservation tables. The Stripe webhook is enabled and now includes checkout completion, async checkout success, subscription create/update/delete, setup-intent success and invoice payment events. The complete charge lifecycle remains untested with a controlled customer; do not describe overage billing as fully end-to-end verified.
- All plan customers must separately authorize off-session overage collection in the client portal and save a card through Stripe Checkout Setup mode. Monthly overage invoice items attach to the active Stripe subscription and are charged on its next invoice; PayPal-prepaid six-/twelve-month overage is charged through a separate Stripe invoice. The saved method is set as the customer's default and, for monthly customers, the subscription's default payment method.
- Historical minute-rate experiments are superseded. Current Minute Vault price is $0.33 per base minute for any whole-minute quantity; 600+ earns 10% bonus and purchased/bonus minutes never expire.
- The Worker stores a D1 billing ledger keyed by customer, period and cumulative overage minutes; Stripe idempotency keys prevent duplicate invoice items/invoices. Failed usage is retained in the ledger to prevent double billing; updating a card retries failed prepaid invoices where an invoice ID exists.
- Client portal shows card authorization state, overage billing totals and the billing timing.
- Remaining validation: test monthly and prepaid payment flows with a controlled test customer, payment failures/retries, duplicate Retell events, and the 75% stop. The production webhook and Worker/D1 deployment are already in place; no real customer charge was initiated during the 2026-11-16 audit.

## Production release — hard usage ceiling, demo-first onboarding and Flex wallet — 2026-11-15

- Release branch: `release/hard-usage-cap-demo-first-flex-2026-11-15`, merged into `main` via PR #155. The final homepage challenge-reward disclosure correction was merged via PR #157. PRs #153/#154 are included in the release; obsolete PR #151 was closed as superseded.
- Production Cloudflare Worker `avr-platform-api` has been deployed from the merged `main` code. The production D1 migrations for overage protection, Minute Vault, paid onboarding, partner payment references, call reservations and Flex PayPal top-ups have been applied. The new Flex wallet ingress gate secret `PAYG_INGRESS_GATE_ENABLED=true` is set.
- **Hard subscription overage ceiling:** the maximum overage is fixed at 75% of the plan's included minutes, not 75% of an administrator-entered allowance. Starter: 300 included + 225 overage = 525 minutes before vault; Growth: 600 + 450 = 1,050; Pro: 1,200 + 900 = 2,100. The administrator cannot raise this ceiling. Available Minute Vault minutes are used before overage and are separate from the 75% overage allowance.
- Inbound calls reserve usage capacity before Retell answers. The inbound webhook assigns a per-call `max_call_duration_ms` based on remaining eligible capacity and uses an atomic D1 reservation to account for concurrency. If the account is ineligible, capacity is exhausted, the Flex wallet cannot cover another minute, or the webhook encounters an error, it returns Retell's explicit `call_inbound.reject=true` response. Never return an empty successful response for a blocked call: Retell may otherwise fall back to the number's default inbound agent.
- Call reservations release on the Retell `call_ended` event. A 24-hour reservation expiry is a fail-closed safety net for delayed/missing events; if an event is lost, the customer can remain blocked until the reservation expires. The normal `/webhooks/retell` endpoint must receive `call_ended` and `call_analyzed` events. New number assignments attach the inbound gate automatically. Agency Admin now synchronizes the inbound webhook on admin login and has a manual sync button; verify the result for all assigned numbers.
- Overage is not an automatic Stripe metered charge. The client portal may display an estimate at the published rate, but the hard usage ceiling is enforced regardless of payment method. Do not describe an estimate as a charge.
- **Minute Vault:** exactly 50% of unused included plan minutes carry forward while the subscription remains active and paid. Vault minutes have no cash value, are consumed FIFO after current included minutes, and are forfeited on cancellation. They do not increase the fixed 75% overage ceiling.
- **Demo-first monthly onboarding:** checkout creates the customer workspace, Retell demo agent and Clerk invitation before collecting plan payment. The customer can choose to start the monthly Stripe subscription immediately or wait until reviewing and approving the demo. The one-time setup fee is always $99 for monthly customers and is collected through PayPal in the client dashboard only after demo approval and plan payment. Customer status remains pending until the plan and setup payments are verified. Live phone routing stays blocked until managed number assignment and testing are complete.
- **Prepaid onboarding:** six-month terms are 25% off and twelve-month terms are 35% off, paid once through PayPal. Totals: Starter $670.50 / $1,162.20; Growth $1,120.50 / $1,942.20; Pro $1,795.50 / $3,112.20. Setup is waived. Prepaid does not create a Stripe subscription. Partner discounts do not stack with prepaid savings.
- **Flex:** public Flex signup creates a pending customer workspace and Clerk invitation. Customers add any positive amount in $5 increments through PayPal. Credit is posted only after server-side PayPal capture verification. Usage is $0.65 per started minute per call; completed calls debit the wallet. The inbound gate reserves available minutes and sets a maximum call duration before Retell answers. New calls are rejected when the balance cannot cover another minute. A Flex account becomes active after verified top-up, but still needs an assigned agent and phone number before calls can connect. Admin Flex wallet view is read-only; the unverified manual-credit route has been removed.
- The public AI Challenge advertises rewards but must not reveal coupon codes. Do not reintroduce coupon strings or examples in public UI. Private codes may be entered only when the customer has received them through an authorized channel.
- Billing provider split: monthly subscription plans use Stripe; setup fees, prepaid six-/twelve-month plans and Flex wallet top-ups use PayPal. PayPal orders are captured and amount-checked server-side; browser return alone never marks a payment paid. Partner commissions must continue to be based on the amount actually collected after discounts.
- **Deployment status:** Worker code and production D1 schema are deployed. The website changes are merged into `main`; GitHub Pages publishing was triggered by the main-branch merges, but the live domain could not be independently verified in this session. The existing assigned Retell number's inbound webhook has not been independently verified; Agency Admin syncs assigned numbers on the next authorized admin-console login.
- Static JavaScript syntax checks, D1 migration/schema checks and non-mutating SQL binding checks passed. Live PayPal capture, Stripe subscription checkout/webhooks, Clerk invitation delivery, Retell call rejection/duration enforcement, wallet debit and full browser E2E tests have not yet been performed. Do not claim the complete customer journey is production-tested until those tests pass.

## Prepaid pricing and setup-fee waiver update — 2026-11-14

- Approved prepaid offers: six months at 25% off the standard subscription total; twelve months at 35% off. Totals: Starter $670.50 / $1,162.20; Growth $1,120.50 / $1,942.20; Pro $1,795.50 / $3,112.20.
- Both prepaid terms waive the $99 setup fee completely. Monthly setup fees are always $99 and are collected through the public PayPal checkout after demo approval. Prepaid customers must never receive a setup invoice.
- Prepaid checkout uses a one-time PayPal payment and never creates a Stripe subscription. Stripe is reserved for monthly recurring subscriptions.
- New D1 migration adds `avr_customers.billing_cadence`; the Stripe checkout/subscription webhooks persist the selected cadence. The admin invoice workflow suppresses invoice creation for prepaid customers, both in its UI and server-side route.
- Challenge and partner discounts cannot stack with prepaid offers. Setup-fee waiver is not a commissionable payment.
- Deployment remains pending: apply both 2026-11-15 D1 migrations in order, deploy the platform and Trust Lab Workers, publish GitHub Pages, and verify checkout and admin behavior. No production deployment was made by this branch.

## Partner setup invoice administration and offer corrections — 2026-11-14

- Feature branch: `feature/verified-challenge-rewards-paypal-setup-2026-11-14`. Not merged or deployed.
- Added D1 migration `cloudflare/migrations/20261114_setup_invoice_paypal_admin.sql` for an auditable setup-invoice ledger. Apply it to the existing `avr-trust-lab` D1 database before deploying the Worker.
- Added admin-only Worker routes to list setup invoices, create server-priced drafts, and record sent/paid status. Server-side calculation is fixed at $99.00 standard or $49.50 for a customer whose stored attribution is a discounted partner referral. The client cannot submit or override the invoice amount.
- Added an Agency Admin "Setup invoices" tab. The administrator creates the invoice in PayPal under SIMIAPP CLOUD, pastes the PayPal invoice URL, marks it sent, and confirms paid only after checking PayPal. This remains as a legacy admin-assisted workflow for older records. New public customers use the PayPal Orders API checkout flow described above.
- Setup invoice commission remains zero: partner commissions continue to be calculated only on eligible collected subscription revenue, net of customer subscription discounts.
- Public prepaid pricing is 25% off six months and 35% off twelve months. Totals: Starter $670.50 / $1,162.20; Growth $1,120.50 / $1,942.20; Pro $1,795.50 / $3,112.20. Both prepaid terms waive the $99 setup fee and are charged once through PayPal; no Stripe subscription or prepaid Stripe Price IDs are used. Monthly setup fees are always $99 and are collected through PayPal after demo approval; the monthly plan subscription is created through Stripe. The Worker stores billing cadence and the Admin setup-invoice workflow blocks invoices for prepaid customers.
- Removed the legacy `CALLSMART10` first-month coupon path from monthly checkout. Any manually supplied promo code now fails closed with `challenge_reward_redemption_not_yet_enabled`. Partner 15%-for-12-months monthly checkout remains, and prepaid offers remain mutually exclusive.
- AI Challenge reward verification is NOT complete in this branch. Browser localStorage remains learning progress only; challenge rewards are explicitly disclosed as not yet automatically applied. Do not issue or promise Starter/Pro/Expert reward discounts until server-side challenge-session verification, one-time customer redemption, Stripe 12-month coupons and the Expert setup-fee path are implemented and tested.
- Validation so far for the earlier implementation: Admin JavaScript parses; Worker JavaScript parses after stripping the module export for syntax-only validation; static checks confirm invoice UI, endpoints, pricing totals and legacy coupon rejection. This pricing update adds a new D1 billing-cadence migration; it has not been applied. No live PayPal invoice, browser/live checkout test or deployment has been performed.
- Next steps before merge: inspect the full PR diff; test the migration against a D1 staging copy; test admin endpoints for standard/discounted customers, idempotent invoice creation, invalid transitions and URL validation; test the setup invoice UI; then implement server-authoritative challenge sessions and Stripe reward redemption in a separate reviewed phase.

# Star69AI — Project Context Handoff

Last consolidated: 2026-11-11

Read this file before making substantial changes. It records current project decisions, technical architecture, development rules and known follow-ups. Verify all implementation claims against the current repository and live provider configuration.

## Brand and business

- **Brand:** Star69AI
- **Canonical website:** https://star69ai.com
- **GitHub repository:** https://github.com/hisjarman/star69ai
- **Founder:** Solomon Jarman
- **Business/operator disclosure:** SIMIAPP CLOUD
- **General email:** hello@star69ai.com
- **Support/reply-to:** support@star69ai.com
- **Hosting:** GitHub Pages for static pages; Cloudflare Workers and D1 for backend services.
- The previous project branding has been retired. Use Star69AI branding in current user-facing materials, page titles, footers, email templates, repository descriptions and documentation. Do not reintroduce the previous domain as the current website.

## Product positioning

Star69AI is a managed, done-for-you AI receptionist service, not a self-service software platform. The agency builds, configures, customizes, tests and maintains each client's receptionist and phone workflow.

Target customers include roofing, plumbing, HVAC, general contractors, cleaning, automotive services and real estate businesses.

Depending on customer configuration and third-party provider capabilities, the service may answer calls, respond to approved FAQs, capture and qualify leads, assist with appointment requests, route/escalate calls, and provide call summaries and call activity.

## Visual and UX direction

- Premium, modern interface with a dark space-inspired visual language where appropriate.
- The approved brand palette is purple #E156FF, blue #21B7FF, and green #14D251, with darker accessible companions #A52AB8, #0875A9, and #167A3D for text on light surfaces. Use green as the primary action/status accent, blue for supporting interaction and links, and purple for selective emphasis. The older lime/sky-blue direction is superseded by docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md.
- Prioritize readable contrast, calm spacing, accessible focus states and responsive layouts.
- Keep navigation and Client Login visible and usable on desktop and mobile.
- Do not put onboarding promotions in the top banner if they push navigation or login off-screen.
- Homepage hero direction: Earth-at-night / illuminated global AI network artwork and receptionist model, with speech bubble visually aligned near the model's mouth.
- Use supplied assets from `assets/` after verifying exact filenames and current usage.
- Dashboard preview figures must be identified as illustrative; never imply sample data is real customer performance.
- Retell-wide metrics must be attributed to Retell and distinguished from Star69AI customer results.

## Public website and content

GitHub Pages publishes the static site from the repository root using the root `CNAME` file. Do not move the site back into a `docs/` publishing folder.

The site includes marketing pages, pricing, FAQs, demos, industries, insights, the weekly business-comedy series, partner pages, the Trust Lab and the Receptionist Architect challenge. Preserve existing SEO metadata, canonical URLs, navigation, footer, forms and responsive behavior when editing shared components.

### Demo/discovery form

The public homepage quick lead form and the full `get-started.html` discovery form use the dedicated platform Worker as the primary intake path:

```text
POST https://avr-platform-api.hisjarman.workers.dev/api/demo-requests
Formspree backup: https://formspree.io/f/mrppjqdb
```

- Homepage quick leads are stored in `avr_demo_requests` with `discovery_complete=0`.
- The full discovery form sends the structured business brief to the same Worker and can attach it to the matching quick lead when safe; completed discovery is stored in `discovery_json` with `discovery_complete=1`.
- The Worker attempts a transactional Resend receipt email after storing the lead. Email failure does not undo the saved inquiry; the response tells the visitor when a confirmation email may not arrive.
- The forms retain Formspree as a native fallback when JavaScript is unavailable. If the Worker request fails at the network level after JavaScript has intercepted the form, the form is submitted through Formspree for manual follow-up. A Formspree-only backup is **not** automatically inserted into the admin demo queue and must not be treated as a completed D1 discovery record.
- An explicit HTTP error from the Worker is shown to the visitor; it is not silently bypassed by Formspree.
- A quick lead cannot create a demo agent. Full discovery and administrator approval are required.
- Demo creation does not purchase or assign a phone number, create a customer subscription, or activate production routing.
- After an administrator records that a demo was presented and the prospect accepts (status `converted`), the Admin Console can create a linked **pending** customer workspace. This action does not assign the demo agent or a phone number, choose a plan, create a Stripe subscription, or activate production routing. D1 migration `0004_demo_request_customer_link.sql` must be applied before deploying this Worker change.
- This flow still requires live browser testing on desktop and mobile, including a controlled Worker-network-failure test and verification of the Formspree inbox.

The form is for demo/discovery follow-up only; it does not create an account or activate a subscription.

## Published pricing

| Plan | Monthly price | Included voice minutes | Advertised overage |
|---|---:|---:|---:|
| Starter | $149 | 300 | $0.49/minute |
- Historical minute-rate experiments are superseded. Current Minute Vault price is $0.33 per base minute for any whole-minute quantity; 600+ earns 10% bonus and purchased/bonus minutes never expire.
| Pro | $399 | 1,000 | $0.29/minute |

- One-time setup fee: $99, invoiced separately.
- Do not silently change these published values in one page or portal surface without synchronizing all pricing displays and legal summaries.
- Automatic Stripe metered overage billing is not to be claimed as implemented until usage meter reporting, reconciliation, rounding rules and end-to-end billing tests are complete.
- Usage estimates must be labeled as estimates until actual billing is implemented and verified.
- Any annual offer or setup-fee waiver must match the active checkout and written offer terms.

## Minute Vault and published billing rules — 2026-11-15\n\n- Monthly plans: Starter $149 / 300 minutes / $0.55 overage; Growth $249 / 600 minutes / $0.45 overage; Pro $399 / 1,200 minutes / $0.36 overage. Enterprise plans are custom-tailored.\n- The Minute Vault is a server-side D1 ledger. Unused included minutes accumulate while the account remains active and paid. Current-month included minutes are consumed first, followed by the oldest vaulted minutes (FIFO). Overage begins only after included minutes and the available vault are exhausted.\n- Vault minutes have no monetary, refund, transfer, sale or account-credit value. They are preserved through upgrades/downgrades; future monthly grants follow the new plan. Cancellation forfeits the entire remaining vault balance. Stripe subscription cancellation and admin account closure/suspension clear the vault, with a forfeiture audit event.\n- Prepaid customers are paid outside Stripe; active six-/twelve-month prepaid accounts also qualify for vault accrual.\n- Migration `20261115_unused_minute_vault.sql` must be applied to D1 before deploying the Worker. The Worker and portal change in `feature/unused-minute-vault-2026-11-15` are not production-ready until the migration, tests and Worker deployment are completed.\n\n## Technical architecture

- **GitHub Pages:** public website, client portal at `/client/`, admin console at `/admin/`.
- **Cloudflare Workers:** server-side API and integrations.
- **Cloudflare D1:** application data; existing D1 binding and table prefixes must be preserved.
- **Clerk:** authentication. Worker-side JWT verification and authorization are required; hiding controls in browser code is not sufficient.
- **Stripe:** subscription checkout, customer billing portal and signed webhook processing.
- **Retell AI:** voice agents, phone numbers, assignments, call webhooks and call analysis.
- **Formspree:** public demo/discovery form.
- **Resend:** transactional email.
- The platform API Worker has been documented as `avr-platform-api` at `https://avr-platform-api.hisjarman.workers.dev`. Verify the deployed Worker URL and routes before changing configuration.
- The separate Trust Lab Worker and its contact, newsletter and partner workflows must remain independent and operational.
- Do not use Render. Do not restore obsolete Manus/CallPilot deployment paths.

## Repository map

- Root HTML/CSS/JS: public marketing site.
- `client/`: customer portal frontend.
- `admin/`: agency admin frontend.
- `cloudflare/platform-worker.js`: platform API.
- `cloudflare/trust-lab-worker.js`: Trust Lab/contact/newsletter/partner API.
- `cloudflare/schema.sql` and `cloudflare/migrations/`: database schema and migrations.
- `docs/`: implementation notes.
- `assets/`: brand, illustration and media assets.

## Email and domain configuration notes

- Resend domain `star69ai.com` has been reported verified.
- Production sender is `Star69AI <hello@star69ai.com>`.
- Support/reply-to address is `support@star69ai.com`.
- Branded email templates use the Star69AI logo and footer.
- Cloudflare Worker secrets must be managed in Cloudflare, never committed here.
- Never print or expose API keys, Clerk secrets, Stripe secrets, webhook signing secrets or customer information in source code or documentation.

## Implementation history verified in this conversation

- PR #70 added Star69AI branding to outgoing email templates and was merged to `main`. Platform and Trust Lab Workers were deployed after that change; deployment success was confirmed, but do not infer endpoint health from deployment status alone.
- PR #71 changed the demo request form from JavaScript `fetch()` to native Formspree POST and was merged to `main` at commit `afe041a6bd39249e43de261618ca247ac41f7b5f`.
- The actual Formspree submission and return confirmation have not yet been verified with a real end-to-end request.
- The prior call-details email attempt showed a generic portal error even though an earlier Resend email was delivered. That earlier delivery predated the new email-branding deployment and does not prove the current manual email path is healthy. If revisiting, add safe diagnostic error codes without exposing provider secrets or private details.

## Security and production-readiness checks

Before onboarding customers, verify:

1. Clerk frontend publishable key and Worker issuer belong to the same production Clerk instance.
2. Cloudflare Worker bindings, secrets and allowed origins are configured for the production domain.
3. Admin authorization is enforced in the Worker and customer records are isolated by tenant.
4. Stripe Price IDs, checkout, portal, signed webhooks, cancellation and payment-failure handling work in test mode before live mode.
5. Retell webhook signatures are validated, events are deduplicated, and calls are associated with the correct client.
6. Required D1 migrations are applied. A static website deployment does not apply SQL migrations or deploy Worker code.
7. Recording consent, access control, retention, deletion and applicable privacy/legal requirements are addressed.
8. Email delivery is tested for automatic call summaries, manually requested call details, support notifications and Trust Lab flows.
9. The Formspree discovery form is tested with a real submission and confirmed receipt.
10. Overage rates are not automatically charged until Stripe metering, rounding, reconciliation and billing tests are complete.

Known prior issue to recheck against current source: a portal request reported `D1_ERROR: no such table: avr_addon_orders`. Inspect Worker queries, frontend calls and migrations before adding or changing a table.

## Development rules

- Always inspect the root README, this handoff, current branch, related source files and relevant migrations before making substantial changes.
- Work in a dedicated branch. Do not silently commit feature work to `main`.
- Inspect diffs and test changes before proposing a merge. Never merge to `main` without the user's explicit approval.
- Keep commits focused and descriptive; report branch, PR and commit details.
- Preserve the GitHub Pages root layout, CNAME, navigation, Client Login, SEO, Formspree, Trust Lab, partner workflows and existing working functionality.
- Use GitHub Pages for static hosting and Cloudflare Workers/D1 for backend needs. No Render.
- Never commit secrets or customer data.
- Do not claim a feature is deployed, healthy, billable or production-ready unless the relevant behavior has been verified.

## Client onboarding readiness audit — 2026-11-16

- Production GitHub Pages workflow for the latest `main` commit `7ac46b377aee1e67afb83f11a51d8cbd9fb08cb8` completed successfully. The public homepage was retrievable during the audit. Checkout, portal and admin URLs could not be independently fetched by the external browser verifier; do not infer their runtime health from source alone.
- Production `avr-platform-api` is deployed at 100% traffic. The `avr-trust-lab` D1 database has the overage ledger, call reservations, webhook event log and `avr_addon_orders` table. Aggregate state at audit time: one pending customer, no paid-onboarding rows, no active customer accounts, one phone number assigned to that pending customer, five call records and zero overage billing ledger entries. Do not manually activate the pending record; verify whether it is a test/administrative record before changing it.
- Stripe live monthly prices were verified at $149, $249 and $399. The production webhook endpoint `we_1UXkHiHY3UnchZwdkwxWfqQe` was updated on 2026-11-16 and Stripe confirmed it enabled with 25 event types, including `checkout.session.completed`, `checkout.session.async_payment_succeeded`, `customer.subscription.created`, `customer.subscription.updated`, `customer.subscription.deleted`, `setup_intent.succeeded`, `invoice.payment_succeeded`, and `invoice.payment_failed`. No real checkout or charge was initiated; end-to-end billing remains unverified. The six-/twelve-month checkout implementation uses PayPal, not the unused Stripe prepaid price records.
- Cloudflare Worker settings show the required Stripe, PayPal, Clerk, Retell and Resend secret bindings are configured by name/type. Secret values were not read. PayPal mode is not explicitly set in the inspected settings; Worker code defaults to PayPal live mode unless `PAYPAL_MODE=sandbox`.
- Clerk authentication and customer/admin isolation were reviewed statically: client routes call Clerk authentication and customer lookup; `/api/admin/*` routes pass through `requireAdmin`. Real sign-in, invitation, account-linking and cross-tenant negative tests remain outstanding.
- Retell event storage contains call-started, call-ended and call-analyzed events, demonstrating that signed event ingestion has occurred. The only assigned number currently maps to a pending customer, and the inbound webhook rejects calls unless the mapped customer is active. A controlled inbound call on an active customer number remains outstanding.
- Resend domain `star69ai.com` is verified with sending enabled. Recent demo acknowledgement and call-details emails show delivered status. No customer call-email preferences are currently enabled in D1, so customer-configured automatic summaries still need a controlled test.
- The client portal overage notice was corrected on the audit branch: automatic overage billing requires explicit consent and a saved card; Star69AI creates Stripe invoice items rather than using a Stripe metered subscription price. Monthly invoice timing, prepaid separate invoices and the 75% cap are now stated accurately.

## Open launch work

- Submit a real Formspree discovery request and confirm the submission reaches the intended inbox/lead workflow.
- Complete Clerk production login, invitation, admin authorization, account-linking and tenant-isolation tests.
- Run a controlled monthly Stripe checkout, subscription update/cancellation, invoice failure/retry and customer-portal test. Validate the complete demo approval and $99 PayPal setup-fee sequence without charging an unintended customer.
- Run a controlled PayPal sandbox or approved low-value live prepaid transaction and verify exact amount/capture reconciliation; confirm the intended PayPal environment explicitly.
- Verify Retell agent/number sync, assign a number to an active paid pilot customer, and complete inbound/outbound routing, call duration enforcement, recordings, transcripts and analysis tests.
- Enable call-email settings for a test customer and verify automatic summary delivery and manual call-details delivery to intended recipients.
- Reconcile the customer-facing billing display with the overage ledger using controlled usage; verify card authorization, invoice-item idempotency, failed-payment handling and the 75% stop.
- Perform responsive browser QA of public checkout, customer portal and admin console; verify the `avr_addon_orders` flows against the existing table.
- Update this handoff whenever brand, architecture, implementation or launch status changes.


## Star69AI logo delivery update — 2026-11-11

- Canonical supplied logo source: `assets/star69ai-logo.png` (approximately 1.95 MB in the repository).
- The shared platform email wrapper now places the supplied logo in the email footer using the PNG-compatible endpoint `https://star69ai-concierge.hisjarman.workers.dev/brand-logo.png`. Both automatic call-summary emails and manually requested call-details emails pass through this wrapper.
- The Concierge Worker serves `/brand-logo.png` (500px target, PNG for email-client compatibility) and `/brand-logo.webp` (440px target, WebP for browser display) from the canonical GitHub logo source using Cloudflare image resizing. Responses are cached for reuse; a source-fetch fallback is retained if transformation is unavailable.
- Concierge header now uses the horizontal Star69AI logo, with a compact mobile width. The Concierge browser icon uses `assets/favicon.svg`.
- Deployment to Cloudflare Worker `star69ai-concierge` completed on 2026-11-11 (deployment ID `4e03ab9755f74934877b8a7e36d173c2`).
- Verification limitation: the tool environment blocks direct requests to this Worker hostname, so the optimized response size and visual rendering could not be independently confirmed here. Verify `/brand-logo.png` and `/brand-logo.webp` in a browser and check the `X-Logo-Transform` response header. Do not claim an exact byte reduction until measured.

- The shared email-wrapper change was deployed to `avr-platform-api` on 2026-11-11 (deployment ID `7cc3259dfa0f4b6783e6889cf3ecaa78`). Post-deployment settings inspection confirmed the existing `CLERK_SECRET_KEY`, `RESEND_API_KEY`, and `RETELL_API_KEY` secret bindings plus the D1 binding remained present.
- GitHub implementation branch: `branding/optimized-logo-email-concierge`; PR #73: https://github.com/hisjarman/star69ai/pull/73 (merged to main on 2026-11-11; squash commit `afa4fbff990e74c1abcd08c1d7f9c745fa62cb45`).

- Final Concierge deployment after strengthening the image-source fallback: `58317661beb449f6bbc446a43c883e8a` (2026-11-11). This supersedes the earlier Concierge deployment ID listed above.


## AI Concierge hero model layout — 2026-11-11

- The deployed `star69ai-concierge` Worker now uses a wider two-column desktop layout: chat on the left and the same virtual receptionist image used by the homepage hero on the right (`assets/Asistente virtual con headset futurista.png`).
- The model image is served through `/receptionist-model.webp`, which requests a 760px Cloudflare image transformation and caches the result; it falls back to the original PNG if transformation is unavailable.
- On narrow screens, the model becomes a compact banner above the chat so the conversation and composer remain usable.
- Worker deployment ID: `ec94eecee3fc451f9df5f846f2b11cfc` (2026-11-11). Existing AI and D1 bindings were preserved.
- The deployed Worker source is now tracked at `cloudflare/concierge-worker.js`.
- Verification limitation: requests to the Worker hostname are blocked in the current tool environment, so the page and image transformation still need browser verification. Do not claim the visual result or WebP byte reduction is confirmed until checked in a browser.


## Click-to-chat homepage bubble and Concierge layout correction — 2026-11-11

- The homepage receptionist speech bubble is now an accessible button with the message: “I can help you design a receptionist around the way your business works.” Visitors can click it to open the embedded AI Concierge panel without leaving the homepage. The panel includes a close control, Escape-key support, dialog labeling, and an iframe title.
- The embedded panel loads the existing `star69ai-concierge` Worker UI; it reuses the same `/api/chat` conversation endpoint rather than creating a second chat implementation. The Worker already allows `https://star69ai.com` and `https://www.star69ai.com` as frame ancestors.
- The Concierge desktop frame now gives the chat approximately 70% of the workspace and confines the receptionist portrait to a narrow right-side column with a 470px maximum image height. At 640px and below, the model becomes a compact 112px header row and the chat occupies the remaining frame height. This prevents the portrait from forcing the chat/composer below the visible frame.
- Updated Concierge Worker deployed successfully to Cloudflare Worker `star69ai-concierge` on 2026-11-11 (deployment ID `50dc3138a93d4ce8b372ef044a0b912d`). The existing AI and D1 bindings were preserved; Cloudflare accepted the module upload with no validation errors.
- GitHub changes are on `feature/concierge-hero-chat-launch`, based on the still-open PR #74 branch. The homepage iframe and styling are not live on GitHub Pages until the dependent PR is merged. No merge to `main` is performed.
- Browser verification of the homepage iframe, live chat submission, and responsive layout remains required; the tool environment previously blocked direct requests to the Worker hostname.


## Concierge full-width header and chat-only frame — 2026-11-11

- Reworked the Concierge page so the Star69AI logo, Concierge title, descriptor, online status, and receptionist model share one full-width branded header. The model is positioned as a small visual at the upper-right of that header, not in a separate column or chat content area.
- Removed the split model/chat workspace. The conversation history now fills the main frame below the banner, and the message composer remains anchored at the bottom of that chat frame.
- Responsive header rules shrink the logo and model on mobile while preserving the full-height chat and composer.
- Updated Worker successfully deployed to Cloudflare `star69ai-concierge` on 2026-11-11 (deployment ID `a3517580524a4825aaa36d259e9f8641`); existing AI and D1 bindings were retained.
- Change committed to `feature/concierge-hero-chat-launch`; PR #75 remains open and depends on PR #74. No GitHub Pages merge performed.


## Merge recovery — 2026-11-11

- PR #74 merged to `main` on 2026-11-11 (squash commit `8e31edd75952f013ff0f887069e890145072738d`).
- PR #75 was retargeted to `main` but GitHub reported a content conflict because the Concierge Worker source was independently added on both branches. Its homepage/Worker changes were transplanted to `feature/concierge-chat-homepage-merge`, created from the post-PR-74 `main` commit, to preserve the full-width branded header and chat-only main frame while retaining the homepage click-to-chat implementation.
- The replacement branch carries the current full-width Concierge Worker, homepage bubble/panel integration, responsive panel styles, and this handoff. PR #75 remains unmerged until the replacement PR is reviewed/merged.
- Latest Worker deployment ID for the full-width header/chat-only frame: `a3517580524a4825aaa36d259e9f8641` (2026-11-11). Homepage GitHub Pages activation still requires merging the replacement PR.


## AI-assisted discovery form coaching — implementation branch, 2026-11-11

- New feature branch: `feature/ai-discovery-form-coach` (based on the post-PR-76 `main` commit).
- Adds an optional AI Discovery Coach panel to `get-started.html`, using the existing `star69ai-concierge` Worker UI and chat endpoint.
- The form page shares a limited allowlist of business/call-handling fields with the embedded Concierge: industry, service area, services, call volume, hours, caller tasks, FAQs, recording/transcription preference, outbound AI preference, SMS preference, phone setup and additional notes. It sends the active field label/value plus current step so the AI can offer contextual examples while the visitor types.
- Contact name, email, phone, business name, website, human escalation contact and privacy-consent choice are excluded from the context payload. The UI explains what is shared and warns visitors not to enter sensitive/customer data.
- Worker independently re-applies the field allowlist and length limits before adding the form context to the model prompt. Visitor-provided values are explicitly treated as untrusted data, not instructions.
- The public form continues to submit natively to Formspree `https://formspree.io/f/mrppjqdb`; the AI helper does not submit the form or alter the user's answers.
- This is an implementation branch only. No Worker deployment, Formspree configuration change, D1 change or merge to `main` has been performed. Test privacy behavior, mobile layout, contextual suggestions and form submission before merge/deploy.


### AI Discovery Coach refinements and validation — 2026-11-11

- The coach receives live updates as visitors focus, change or type into allowlisted discovery fields; it also receives the last active field when opened and refreshes context when the visitor moves between form steps.
- The Worker enforces the allowlist a second time and limits each field before model inference. The Concierge prompt explicitly treats all visitor-provided form values as untrusted data and instructs the model to explain fields, tailor examples to industry/prior answers, and never edit or submit the form.
- Updated the Get Started privacy note to clarify that dedicated contact/business identity fields are excluded and that visitors should not place those details in free-text fields.
- Updated privacy.html to disclose optional Cloudflare Workers AI processing for selected business and call-handling answers when the visitor opens the coach.
- Corrected assistant panel button typography and whitespace normalization in the field-label extraction.
- Static source checks passed for the assistant entry point/panel, parent-to-iframe context messaging, Worker-side allowlist and model prompt, privacy disclosure, and retention of the existing native Formspree POST. Live browser testing, real inference and end-to-end form submission remain outstanding.
- No Cloudflare Worker deployment or GitHub Pages deployment has been performed from this feature branch. Merge and Worker deployment require review/approval; do not claim the helper is live.


## AI Discovery Coach merged to main — 2026-11-11

- PR #77 merged successfully to `main` on 2026-11-11. Squash merge commit: `839a5d0e660349fa927847371f38584280e9beca`.
- The Get Started discovery form now includes an optional AI coach panel using the existing Star69AI Concierge iframe. It receives the current step, active field and allowlisted business/call-handling answers as the visitor focuses, types, changes answers and navigates steps.
- The Concierge shows the active field and can offer industry-tailored explanations and example wording for longer descriptions. The model is instructed not to invent business facts or submit/change the form.
- The client-side and Worker-side allowlists exclude dedicated contact and identity fields; Worker-side length limits and untrusted-input handling remain in place. Visitors are warned not to put sensitive or customer data in free text.
- `privacy.html` discloses optional Cloudflare Workers AI processing. The existing Formspree endpoint `https://formspree.io/f/mrppjqdb` remains unchanged.
- Static source checks passed before merge. **The new Worker source has not yet been deployed to Cloudflare**, and live browser, real AI inference, mobile rendering and end-to-end Formspree submission tests remain outstanding. Do not describe the AI coach as live until the Worker is deployed and tested.


## Hero model chat invitation visibility — 2026-11-11

- New branch `feature/hero-model-chat-cta` makes the homepage hero receptionist's interactive nature explicit. The speech bubble now says the pictured receptionist is the AI and invites visitors to chat about their business, ask questions or explore capabilities.
- The chat control is restyled as a prominent dark teal/lime bordered call-to-action card with a clear "START CHATTING WITH ME" action label, keyboard focus and hover feedback, including a compact mobile treatment.
- Existing dialog/iframe wiring and Concierge URL are unchanged. The click opens the live Star69AI Concierge panel.
- Awaiting branch checks/PR merge and live browser verification. The AI Discovery Coach Worker deployment is tracked separately below.


## AI Discovery Coach Worker deployment and hero chat CTA — 2026-11-11

- Deployed the merged `main` version of `cloudflare/concierge-worker.js` to Cloudflare Worker `star69ai-concierge` on 2026-11-11.
- Cloudflare upload/deployment ID: `a16f3e3c-1619-420d-a6db-e606eaaf6102`; deployed Worker version ID: `f7a8fd29-984b-4117-acd2-fa634f6a7e74`; 100% of traffic assigned to this version.
- Verified Worker settings after deployment: AI binding `AI` retained; D1 binding `DB` retained with database ID `6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`; compatibility date remains `2026-11-10`.
- The deployed Worker source includes the discovery form context message receiver, Worker-side safe field allowlist and length limits, untrusted-input treatment, practical form-coach prompt, and active-field indicator in the Concierge UI.
- Homepage hero CTA visibility update merged in PR #78, squash commit `d5372a67561e0d1fad9ed05b01c1417d33b5a6e1`. The hero receptionist now speaks in first person, explains visitors can chat about their business, and shows a prominent "START CHATTING WITH ME" action label. The existing accessible dialog and iframe still open the deployed Concierge.
- GitHub Pages source changes are merged to `main`. Workflow run #395 (commit `317585197e49a54ef413d8899682364a7106e331`) was observed queued and then in progress; final Pages publish status was not yet available at the last check. Track at https://github.com/hisjarman/star69ai/actions/runs/42966615120.
- Static source checks passed. A live external browser request could not be completed in this tool environment (DNS/network resolution unavailable), so do not claim visual browser or end-to-end inference/form submission verification. The Cloudflare API confirms the new Worker version is deployed and active.


## Compact hero receptionist prompt and discovery form readability — 2026-11-11

- Homepage hero receptionist is presented as a small portrait/avatar beside a compact speech-bubble CTA rather than a large portrait occupying the hero column.
- The bubble asks visitors to ask the AI receptionist a question and remains the clickable entry point to the existing Concierge dialog/iframe. Chat URL and behavior are unchanged.
- Get Started discovery form typography is enlarged for readability: labels, field values, placeholders, step headings, helper copy, privacy disclosures, consent text and buttons receive larger sizes, stronger contrast and more comfortable line-height. Mobile inputs use 16px to avoid browser zoom on focus.
- Changes are on `feature/compact-hero-chat-readable-discovery`; no merge, Pages publication or Worker deployment has been performed.
- Static source checks: verify hero CTA text/ARIA label and discovery stylesheet overrides. Browser/mobile visual checks and live chat/form submission tests remain outstanding.


## Compact hero receptionist and discovery form readability merged — 2026-11-11

- PR #79 was squash-merged into `main` on 2026-11-11.
- Merge commit: `62d120cea23cda699a40fa80b18868767d6fc5d1`.
- The homepage hero receptionist is now styled as a compact avatar with an adjacent speech bubble inviting visitors to ask a question. The bubble remains the clickable trigger for the existing Concierge chat iframe/dialog.
- The Get Started discovery form now has larger, higher-contrast labels, inputs, placeholders, instructions, privacy/consent copy and buttons; mobile form inputs use 16px text.
- Static source checks passed before merge. Browser visual verification, live chat, and Formspree submission testing remain outstanding.
- GitHub Pages publication status was not verified at the time of this handoff update. No Worker deployment was needed because the Concierge backend was unchanged.


## Expanded industry discovery and AI coach — 2026-11-11

- Added a grouped industry selector to `get-started.html`, covering home services/contractors, automotive/transportation, healthcare/wellness, professional services, hospitality/retail/lifestyle, and community organizations.
- Added an optional custom-industry description that appears and becomes required only when the visitor chooses “Other / not listed.” The custom field is disabled and cleared when not in use.
- Added `industryOther` to the client-side and Worker-side AI context allowlists. The coach receives the custom industry description only as business context; dedicated identity/contact/escalation/consent fields remain excluded.
- Expanded the Concierge instructions to recognize the supported industry groups and provide relevant call scenarios plus sample receptionist responses when helpful. Examples must be labeled illustrative and cannot invent a business's actual services, prices, hours, policies or capabilities.
- Preserved the existing three-step discovery form, native Formspree POST destination (`https://formspree.io/f/mrppjqdb`), privacy boundaries, and existing Worker endpoints.
- Implementation branch: `feature/expanded-industry-discovery`. No merge to `main`, GitHub Pages publish, Cloudflare Worker deployment, or live end-to-end test has been performed. Review the branch, test desktop/mobile selector behavior and custom-industry validation, verify coach context and scenarios, then test a real Formspree submission before deployment.

## Manual call-details email reliability fix — 2026-11-11

- Investigation compared historical Resend delivery records and Cloudflare Worker versions. A successful manual call-details send was recorded on 2026-11-11 at 01:15 UTC from `hello@star69ai.com`, before the Star69AI email-wrapper deployment. The record's body retained legacy AIVirtualReceptionist.online wording. Current Worker configuration was inspected without exposing secret values: `RESEND_API_KEY` remains a secret binding, `RESEND_FROM_EMAIL` is `hello@star69ai.com`, and the D1 binding remains present. This historical delivery is not proof of current end-to-end reliability.
- The active Worker source uses the Star69AI shared email wrapper for manually requested call details. The manual send path previously made one Resend request, logged the full provider response, and converted most non-401/403 failures into the same generic `call_email_send_failed_try_again` error.
- Branch `fix/manual-call-email-reliability` updates the manual path to retry once after transport errors, HTTP 429 responses or HTTP 5xx responses, with a short delay and the same Resend idempotency key to reduce duplicate-send risk. Permanent provider rejections are not retried.
- Failure logs now contain only the HTTP status, a sanitized provider error identifier, attempt number, or transport error class. They do not log the provider response body, recipient address, email content, call transcript, or secrets.
- The Worker now returns distinct error categories/statuses for sender configuration (503), rate limiting (429), temporary provider/transport unavailability (503), and permanent provider rejection (502). The client portal maps these categories to actionable messages while preserving the existing manual-send form and endpoint.
- Existing Star69AI sender, brand wrapper, logo/footer, email subject, call content, tenant-scoped call lookup, recipient validation and idempotency-key format are preserved.
- Implementation is on `fix/manual-call-email-reliability`; source checks confirmed the bounded one-retry loop, stable idempotency key, sanitized logging and client error mappings. A live Resend failure simulation and authenticated browser send test have not been run. No Cloudflare configuration, secrets, D1 data, or Worker deployment were changed.
- Merge authorization does not authorize Worker deployment. After merge, deploy `cloudflare/platform-worker.js` separately to `avr-platform-api` only with explicit deployment approval, then verify a manual send and inspect Worker logs for any categorized failure.

## Manual call-details email reliability deployment — 2026-11-11

- PR #81 was merged to `main` at commit `199555f5c015d4f189e6c94476d5acebf92d9a1f`. It adds a single bounded retry for transient Resend/network failures, stable idempotency-key reuse, privacy-safe structured diagnostics, distinct provider error codes, and actionable client-portal messages.
- The merged `cloudflare/platform-worker.js` was deployed to Cloudflare Worker `avr-platform-api` on 2026-11-11.
- Active Worker version: **27**, version ID `16b6c7fc-f0f5-4f21-939b-e7487ce7ac1e`.
- Deployment ID: `7805c97c-1c5f-49a9-bce3-04643c998871`; Cloudflare deployment inspection confirmed the version is receiving **100%** of traffic.
- Existing production bindings were preserved: `ADMIN_EMAILS`, `ALLOWED_ORIGINS`, `CLERK_ISSUER`, D1 binding `DB`, and secret bindings `CLERK_SECRET_KEY`, `RESEND_API_KEY`, and `RETELL_API_KEY`. No secret values were read or changed. D1 database binding ID and compatibility date were retained.
- No D1 schema/data, Stripe configuration, Resend configuration, or other Worker was changed.
- Verification limitation: direct HTTP access to `https://avr-platform-api.hisjarman.workers.dev/health` is blocked by the current tool environment (HTTP 403 generated by the tool network policy). Cloudflare's deployment/version APIs confirmed the 100% rollout and bindings, but the manual email button has not yet been exercised in an authenticated browser session. A real manual-send test and transient-provider-failure test remain outstanding.


## Resend sender-binding correction — 2026-11-11

- Post-deployment verification found that Worker version 27 did not contain the plain-text RESEND_FROM_EMAIL binding. This was an error in the version-upload metadata, not a Resend API-key failure. Version 26 had the sender configured as hello@star69ai.com.
- Corrected by uploading the merged main source from cloudflare/platform-worker.js again and explicitly restoring RESEND_FROM_EMAIL=hello@star69ai.com.
- Corrected Worker version: 28, version ID 5ad3cff5-705e-4546-bd63-d982c5982b76.
- Active deployment ID: 7a9dece9-39e4-444d-a459-1c961b23528d; Cloudflare deployment inspection confirms version 28 receives 100% of traffic.
- Verified version 28 bindings include RESEND_FROM_EMAIL=hello@star69ai.com, RESEND_API_KEY (secret binding), CLERK_SECRET_KEY (secret binding), RETELL_API_KEY (secret binding), D1 DB (same database ID), and the existing ADMIN_EMAILS, ALLOWED_ORIGINS, and CLERK_ISSUER values. Secret values were not read or changed.
- No D1 data/schema or unrelated service configuration was changed. A live authenticated manual-send test is still required to confirm delivery; if it fails, inspect the new categorized Worker logs and Resend response status rather than assuming the sender configuration is still missing.


## Discovery form usability and accessibility update — 2026-11-11

- Branch: feature/discovery-form-ux-accessibility (based on main). No changes were made to main and no deployment or merge has occurred.
- Updated get-started.html to make the discovery form feel lower-pressure: the intro explains that most questions are optional, and step 2 tells visitors a short answer is enough and they can skip uncertain items.
- Added an explicit affirmative recording/transcription preference, alongside no-recording, transcript-only and discuss-first choices. The copy states that recording/transcription is subject to legal review, caller notice/consent, access controls and retention settings; this is a preference only, not automatic recording activation.
- Added optional multi-select feature interests: appointment booking, call recordings/transcripts, emailed summaries, lead qualification, live transfers/urgent escalation, after-hours coverage, multiple languages, software integrations, consent-based SMS follow-ups, and other workflows.
- Updated app.js so the AI Discovery Coach receives the selected optional interests and the Formspree brief includes every checked option. The native POST flow and Formspree endpoint https://formspree.io/f/mrppjqdb are preserved. No credentials or external services changed.
- Added high-contrast typography, readable helper/disclosure text, clearer form controls, accessible focus and mobile single-column preference cards in contact.css. Overrides are scoped to the Get Started/onboarding form to avoid changing unrelated pages.
- Validation status: source-level replacement checks passed during editing. Browser/mobile visual verification, keyboard testing, Formspree delivery test, and color-contrast measurement are still required before merge/publish.

- Pull request: #82 (https://github.com/hisjarman/star69ai/pull/82), merged to main on 2026-11-11 at commit `1388731013d4cb3b13c60d08d5111fa0a8d29dba`. A follow-up source correction restored actual line breaks in app.js after the optional-checkbox context and Formspree summary logic was added. Automated browser testing and a live Formspree delivery test remain outstanding.


## Technical SEO and AI crawler implementation — 2026-11-11

- SEO implementation is prepared on branch `seo/technical-crawlability-ai-discovery`; production branch `main` remains unchanged pending explicit approval to merge.
- Confirmed production site architecture: repository-root GitHub Pages publishing with root `CNAME` set to `star69ai.com`. Do not move publishing to `docs/`.
- Root `robots.txt` allows public marketing, editorial, pricing and public Trust Lab content. It explicitly excludes `/client/`, `/admin/`, `/api/`, `/dashboard/`, `/private/` and `/newsletter-admin.html`; OAI-SearchBot and PerplexityBot have explicit public crawl allowances with the same private-path exclusions. Robots directives are not access control; Clerk and Worker authorization remain the security boundary.
- Root `sitemap.xml` has been reconciled against the known static public routes. It includes marketing, industry, blog, challenge, insights, Trust Lab, partner and legal pages; it excludes client/admin and API routes.
- Homepage title and description now emphasize the managed service. Homepage Open Graph/Twitter metadata and JSON-LD Organization, WebSite and Service entities are included. Structured data does not assert unverified ratings, reviews or Star69AI customer-performance statistics.
- Four insights pages had canonical and Open Graph URLs on the retired `aivirtualreceptionist.online` domain; these are corrected to `star69ai.com`.
- Public Trust Lab dashboard and partner landing page have self-referencing canonicals; Trust Lab and public legal pages also have self-referencing canonicals.
- Client and admin portal entry pages carry `noindex,nofollow,noarchive` metadata and are excluded from robots crawling and the sitemap.
- IndexNow verification key file is `c2bce683c78de699b10abff8601ac838.txt`. This is a public verification token, not an application secret. `scripts/submit-indexnow.ps1` reads the published sitemap and submits its URLs after deployment.
- After merge/deployment, still verify live HTTP status and redirects; ensure GitHub Pages publishes root files; inspect rendered HTML and canonical URLs; validate JSON-LD; submit the sitemap in Google Search Console and Bing Webmaster Tools; test the IndexNow key URL and submission; review Cloudflare security events for crawler challenges.
- DNS ownership verification and Search Console/Bing account actions must be completed by the account owner. Sitemap submission, IndexNow notification and live URL tests do not guarantee indexing or ranking.

## Legacy HelloAnswer script removal — 2026-11-11

- Removed the obsolete HelloAnswer client widget script (`clients.aivirtualreception.online/w/w_xin7g6jkr6au9gqlo18h.js`) from the homepage `index.html` on branch `seo/technical-crawlability-ai-discovery`.
- The script was confirmed to be a legacy HelloAnswer integration and is no longer needed. The current Star69AI Concierge remains embedded through the existing `star69ai-concierge` Cloudflare Worker iframe and its homepage click-to-chat controls; those were not changed.
- Verified the retired HelloAnswer hostname no longer appears in the homepage source. No other scripts, chat behavior, backend configuration or production branch were changed.


## Hero Concierge left-rail placement — 2026-11-11

- Implementation branch: `fix/hero-concierge-left-rail`, based on the current `main` commit after the technical SEO / obsolete HelloAnswer cleanup. Pull request #84 (https://github.com/hisjarman/star69ai/pull/84) was merged to `main` on 2026-11-11 at squash commit `24192f2566601f40f80c864e80b1950db2c9869c`.
- Updated `homepage-refresh.css` with a final, scoped layout contract for the homepage hero. At desktop widths, the hero reserves a dedicated left column for the receptionist avatar and clickable AI prompt, while the sales copy remains in a separate right column. The assistant prompt is anchored within that left rail and cannot sit over the sales headline or sales copy.
- At tablet and mobile widths, the assistant remains left-aligned in its own row above the sales copy instead of overlapping it. The existing model asset, prompt text, accessible button, Concierge iframe URL, and chat behavior are unchanged.
- When opened, the Concierge chat panel is anchored to the lower-left side of the viewport on desktop so it does not cover the sales pitch. On mobile it expands within the viewport margins for usable chat controls.
- This is a CSS-only change; no Worker, D1, authentication, form, SEO metadata, or provider configuration was changed.
- Validation performed: inspected the current homepage DOM, stylesheet load order, existing competing hero overrides and the active chat iframe markup; confirmed the new override is appended to the final-loaded `homepage-refresh.css`. PR #84 was merged as noted above. A real desktop/mobile browser visual test and live chat submission test remain outstanding because browser access to the deployed site/Worker is unavailable in this tool session.


## Discovery Coach side-by-side UX implementation — 2026-11-11

- Working branch: `ux/discovery-coach-side-by-side-2026-11-11`, created from the verified current `main` after PR #84 and PR #82 had both merged. Pull request #85 (https://github.com/hisjarman/star69ai/pull/85) was marked ready and squash-merged into `main` on 2026-11-11 as commit `1bcb1fe66ab261009a3de5b514b197c78e17395c`.
- Reworked `get-started.html` so the AI Discovery Coach is a permanent, independently labeled panel in the left onboarding column and the existing three-step Formspree discovery form remains in the right column. The floating/toggle panel and duplicate assistant controls were removed.
- Desktop uses a two-column layout; widths at 900px and below stack the assistant above the form. Mobile uses a shorter assistant viewport while keeping its composer and conversation frame available without fixed-position overlays.
- Preserved the existing Concierge Worker iframe URL, exact allowed `postMessage` target origin, contextual form payload, field allowlist and privacy exclusions. The contact name, email, phone, business name, website, human escalation and privacy-consent fields remain excluded. No Worker, D1, secrets or provider configuration changed.
- Preserved the existing Formspree endpoint `https://formspree.io/f/mrppjqdb`, native POST submission, three-step validation, optional feature selections, recording preference, plan interest and disclosures.
- Improved the assistant privacy copy and increased helper/disclosure text sizes and focus visibility on the discovery form.
- Homepage demo CTA now says “Watch a Sample Call” to avoid implying the scripted simulator is a live AI call. The demos navigation label was clarified and the demos footer now uses the current Star69AI logo asset.
- Removed the obsolete HelloAnswer client widget script from `get-started.html`; the current Star69AI Concierge iframe remains the only discovery assistant integration on that page. The privacy notice's conditional HelloAnswer vendor disclosure was not deleted because whether it applies to any existing deployment still requires an operational vendor/configuration review.
- Source-level validation: confirmed one Discovery Coach iframe remains, the toggle and floating panel are removed, the obsolete HelloAnswer widget script is absent from `get-started.html`, the Formspree endpoint remains unchanged, the Worker origin target remains exact, and the sensitive contact/identity fields are not added to the allowlist. JavaScript syntax and CSS brace-balance checks passed. Automated browser rendering, keyboard/screen-reader testing, live Formspree submission and live Concierge conversation tests remain outstanding; do not claim these are complete. GitHub Pages workflow run https://github.com/hisjarman/star69ai/actions/runs/43066785839 was queued and then observed in progress for the subsequent handoff commit `e25a28ac182836daabe208798f492880d06939ba`; production deployment success is not yet confirmed.


## Marketing-page legacy wordmark cleanup — 2026-11-11

- On this branch, replaced the retired “AI VIRTUAL RECEPTIONIST” text wordmark in the roofing, plumbing and HVAC industry landing-page headers and both existing “Saved by the AI Receptionist!” blog headers with the canonical Star69AI logo asset.
- Used the correct relative asset path for each page depth and descriptive Star69AI alternative text. No page copy, canonical metadata, structured data, or industry content was changed.
- These pages now match the current Star69AI identity at the header; broader navigation harmonization across every marketing page remains a separate follow-up.


## Discovery Coach replaces the full left column — 2026-11-11

- Correction to PR #85's side-by-side implementation: the previous layout retained the “START YOUR CUSTOM SETUP” heading, introduction and three numbered steps above the assistant. This did not match the requested composition.
- On branch `fix/discovery-coach-replace-left-column`, removed that entire left-side introduction block. The AI Discovery Coach is now the sole content in the left column; the existing three-step Formspree discovery form remains in the right column on desktop.
- At widths of 900px and below, the coach stacks first and the form follows beneath it. The coach panel starts at the top of its column with no top margin and has a taller desktop viewport. Mobile retains a compact but usable panel.
- Preserved the existing Concierge iframe URL, privacy disclosure, safe contextual form-sharing behavior, Formspree endpoint, fields, validation and submission logic. No Worker, D1, auth, billing or provider configuration was changed.
- Source checks passed: exactly one coach iframe and one intake form; old setup heading and numbered intro block absent; coach markup precedes the form and is the only content in the left column; original Formspree endpoint and Concierge Worker URL remain unchanged; desktop two-column and <=900px stacked responsive rules are present.
- Browser-rendered desktop/mobile testing and live form/assistant interaction tests remain outstanding. Do not claim visual deployment verification until the PR is merged, Pages deployment succeeds and the live page is checked.


## Public provider-branding boundary — 2026-11-11

- Star69AI is marketed as an independent, managed receptionist service. Public sales copy, homepage trust elements, pricing descriptions, editorial guides, SEO metadata and social previews must not name, promote, link to, or imply endorsement/partnership with the underlying voice-AI vendor.
- Do not use vendor-owned business counts, call-volume statistics, customer-resolution figures, case studies or other vendor platform metrics as Star69AI proof points. Use only verified Star69AI customer results with documented permission and evidence; otherwise explain the managed-service process and capabilities without invented numbers.
- Internal integration code, Worker secrets, webhooks, provider-specific API operations and internal technical handoff notes must retain accurate provider references. Do not rename API fields, secrets, routes, event types, D1 schema or integration logic as part of a marketing cleanup.
- Privacy, recording/transcription and other legally operative notices must accurately identify any third-party provider that actually processes caller or customer information, and describe the relevant processing. Do not remove a real processor from legal disclosures merely to conceal the integration. Keep those disclosures factual and separate from marketing; clarify that use of a provider does not imply affiliation, sponsorship or endorsement.
- On 2026-11-11, the homepage hero was changed to describe Star69AI's own managed service and to replace third-party platform metrics with service-benefit statements. Pricing copy now describes multilingual capability without vendor branding. The vendor-specific editorial article and its listing/sitemap entry were retired. Public README architecture language now uses a generic voice-provider description. The legal notices remain unchanged pending a compliance review of the actual production data flow.
- PR #88 was squash-merged into `main` as `9bf4a68966d4c4702e9dd986d53a1864ad85e370` on 2026-11-11. GitHub Pages workflow run 43092588091 completed successfully. Legal notices remain unchanged pending a compliance review of the actual production data flow.


## Homepage Concierge opens beneath receptionist model — 2026-11-11

- Follow-up branch: `fix/hero-concierge-opens-below-model`, based on main after PR #86.
- The homepage hero's Concierge panel previously used fixed viewport positioning at the bottom-left. It now uses normal flow inside `.hero-model-column`, directly below the receptionist portrait and clickable speech-bubble trigger.
- The panel remains hidden until the existing accessible speech-bubble button is activated. The existing close button, Escape-key behavior, dialog labeling, iframe source and shared Concierge Worker conversation endpoint are unchanged.
- Desktop panel width is constrained to the model column (up to 440px) and uses a bounded responsive height. On mobile it remains full-column width with a bounded viewport-relative height; it does not cover the sales-copy column.
- No Concierge Worker, AI endpoint, D1, authentication, Formspree, billing or provider configuration was changed.
- Source-level validation and live browser verification are pending. Do not claim the layout is published until the PR is approved/merged and GitHub Pages deployment succeeds.

## Intake-page Concierge conversation viewport expansion — 2026-11-11

- On branch `fix/hero-concierge-opens-below-model` (PR #87), increased the inline Discovery Coach panel height so more of the Concierge conversation and generated responses remain visible without an overly short embedded viewport.
- Desktop panel now uses a 760px minimum with an 88vh preferred height and 940px maximum. Tablet uses 760px; mobile uses 700px. The iframe is explicitly allowed to flex and fill the remaining panel height.
- The Concierge Worker iframe URL, internal Worker UI, conversation endpoint, contextual form-sharing behavior, privacy exclusions, and Formspree form are unchanged. No Worker, D1, auth, billing, secrets or provider configuration changed.
- Source-level validation confirms the new sizing overrides are appended after the existing responsive rules. Browser visual testing on desktop/mobile and live conversation testing remain outstanding; do not claim the larger panel is visually verified until checked in a browser.


## Homepage Concierge window heading removal — 2026-11-11

- Branch: `ux/remove-concierge-window-heading`, based on the current `main` branch.
- Removed the embedded homepage Concierge window's visible “Star69AI Concierge” heading and the explanatory sentence beneath it.
- Kept the close button, iframe, chat interface, conversation endpoint, and existing open/close behavior. The dialog now has an accessible “AI Concierge chat” label instead of referencing the removed heading.
- Adjusted the compact header row so the close button remains aligned at the right edge.
- No Concierge Worker, AI prompt, D1, authentication, billing, form, email, or provider configuration was changed.
- Source-level validation: confirmed the removed heading and sentence are absent from the homepage markup and the dialog retains its close control and iframe. Browser visual verification and a live conversation test remain outstanding until the change is merged and published.


## Homepage lead-capture hero redesign — 2026-11-11

- Working branch: `ux/homepage-lead-capture-hero`, created from current `main`.
- Reframed the homepage hero as a lead-generation surface: concise sales copy on the left and a short custom-demo inquiry form on the right at desktop widths. The form captures name, business email, phone, business name and industry before visitors need to navigate to the longer discovery brief.
- The homepage form posts directly to the existing Formspree endpoint `https://formspree.io/f/mrppjqdb`, with a source label, email subject and honeypot field. The full three-step discovery form and AI Discovery Coach on `get-started.html` remain available and unchanged.
- Desktop layout prioritizes the lead form alongside the hero message. Tablet/mobile stack the copy, short form and receptionist/Concierge visual without overlaying form fields. Existing homepage artwork, Concierge iframe/chat behavior, YouTube demo, dashboard preview, navigation, SEO metadata, and all backend integrations are preserved.
- CSS changes are appended as a scoped homepage-only override in `homepage-refresh.css`; no global styles or other pages are changed.
- Source checks: confirm a single hero lead form, exact existing Formspree endpoint, required contact fields, industry selector, honeypot, and preservation of the existing three-step intake form/Discovery Coach/Concierge iframe and hero video. Browser visual testing, keyboard/accessibility review and live Formspree delivery testing remain outstanding.
- This is a proposal branch only. Do not merge to `main` or claim production deployment until the user approves the pull request and GitHub Pages deployment succeeds.

- Follow-up responsive refinement: moved the existing YouTube demo out of the hero copy and into its own section immediately below the hero. This keeps the short lead form visible before the demo on narrow/mobile layouts while retaining the same video URL and player permissions.


## Fresh glass-inspired homepage visual refresh — 2026-11-11

- Working branch: `design/fresh-glass-light-homepage`, based on current `main`.
- Visual reference: Run It Remote homepage (`https://runitremote.com/`). Borrowed the clean, bright presentation, spacious hierarchy and clear progression from hero to industries/content to inquiry; Star69AI copy, brand, assets and lead-capture behavior remain its own.
- Updated only the homepage-scoped `homepage-refresh.css` overrides. The Earth-at-night/network hero artwork remains in place, now softened by a graduated translucent white veil (strongest behind the copy, lighter over the artwork) to create the requested frosted-window / white-film effect.
- Changed homepage hero foreground typography to solid dark navy and muted blue-gray for readability; retained lime green as the accent and blue for primary actions. Receptionist artwork remains visible with a softer shadow. The Concierge speech bubble and lead-capture card now use translucent white glass surfaces with subtle borders, blur and restrained shadows.
- Refined homepage header, dashboard/story/feature surfaces, language section and footer toward a lighter, calmer visual rhythm. Responsive veil opacity is adjusted for tablet and mobile so the artwork does not overwhelm text.
- No HTML, copy, form fields, Formspree endpoint, navigation destinations, SEO metadata, Concierge iframe/chat behavior, backend integrations, pricing or non-homepage styles were changed.
- Browser visual QA at desktop/tablet/mobile widths, keyboard/focus review and contrast measurement remain outstanding. Review the branch/PR before merge; do not claim the live site has changed until the PR is merged and GitHub Pages deployment succeeds.


## Homepage conversation-first layout — 2026-11-11

- Working branch: `ux/homepage-conversation-section-under-header`, based on the latest `main` after PR #92.
- Rebuilt the homepage lead-capture presentation as a complete, standalone conversation section immediately below the global header. It is no longer awkwardly embedded as a sidecar inside the hero.
- The conversation section is the page's single primary H1; the following service-introduction hero uses an H2. The first section now has a clear headline and concise explanation on the left, a three-step expectation-setting sequence, and a polished inquiry form on the right. The form retains the existing five required fields, industry options, Formspree endpoint `https://formspree.io/f/mrppjqdb`, subject/source metadata and honeypot.
- Removed the duplicate form placement from the hero. The following hero now reads as the brand/service introduction with the receptionist visual and supporting sales copy, so the page has a clear order: header → custom-demo conversation → service introduction → supporting content.
- Desktop uses a balanced two-column conversation layout; tablet/mobile stack the copy, short process and form into one readable column. The existing hero is also rebalanced into a receptionist visual beside the service introduction on desktop.
- No backend, Formspree configuration, email, Concierge, authentication, pricing, SEO metadata or other pages were changed.
- Source-level checks: verify one homepage Formspree form, unchanged endpoint and required field names, standalone section immediately after header/main opening, hero no longer contains the form, handoff updated, and responsive CSS present. Browser-rendered visual testing, keyboard/focus review, measured contrast and live form delivery remain outstanding.
- This proposal must be reviewed before merging. Do not claim it is live until explicitly approved, merged and GitHub Pages deployment succeeds.


## Discovery form optional fields and one-click AI suggestions — 2026-11-11

- Added to the existing homepage conversation-first PR branch `ux/homepage-conversation-section-under-header`; PR #93 remains the review target.
- Removed required-field validation from the three-step `get-started.html` business discovery form. Visitors may leave any or all fields blank and continue through the steps; non-empty email/URL values are still checked for valid format. The separate quick-contact form and homepage lead form are not part of this change.
- Removed the redundant “Find your industry” search input and its filtering JavaScript. The grouped industry dropdown remains available and is optional. The custom-industry follow-up remains conditional when “Other / not listed” is selected, but it is no longer required.
- Updated the Concierge Worker prompt to provide a concise, context-aware suggestion for the currently active discovery field using a constrained machine-readable marker. Worker parsing only accepts an explicit allowlist of business/call-handling fields and bounds suggestion length.
- The Concierge UI presents a “Use this suggestion” action when a valid suggestion is returned. Only after the visitor clicks it does the iframe send the suggestion to the parent page. The parent verifies the exact Worker origin, validates the field allowlist and select-option values, fills the field, dispatches normal input/change events, and refreshes assistant context. The AI cannot silently overwrite answers or submit the form.
- Existing Formspree endpoint, native browser POST, three-step navigation, privacy notice, contact-field exclusion from assistant context, and Worker rate limiting remain unchanged.
- Validation to perform: JavaScript syntax checks; verify zero required attributes in the intake form, no industry-search markup or handler, optional-step navigation, marker allowlist and length checks, origin validation, exact select-value validation, one-click fill behavior, desktop/mobile browser tests, real model inference, and a live Formspree test.
- `cloudflare/concierge-worker.js` is source only on this PR branch. Do not claim the Worker behavior is live until the Worker is separately deployed and tested. No production deployment or merge is performed here.

- Follow-up refinement: the discovery form introduction and plan-interest helper now explicitly say every field is optional. The AI suggestion action is rendered as a properly styled quick-action button, and the Worker prompt now includes the exact supported dropdown values so it can return valid selectable suggestions rather than arbitrary text.


## Client call-details email rejection fix — 2026-11-11

- Investigated the client portal Call Activity “Email details” error: the UI mapped Resend 4xx rejections to a generic support message, while the Worker logged only a sanitized provider code without returning a trace reference.
- The manual call-details sender previously reused a deterministic Resend idempotency key derived from call ID and recipient. A later attempt for the same call/recipient could conflict if the call payload had changed since the earlier request.
- The sender now creates a unique idempotency key per user-initiated send. Internal retries within that same request continue reusing the same key, preserving retry safety without blocking a later intentional resend.
- Rejected requests now return a short reference ID, HTTP provider status and sanitized provider error code. The client portal displays the reference and provider code so a support investigation can correlate the request with Worker logs; no provider response body, credentials, transcript or recipient address is exposed.
- Resend domain status was checked through the connected Resend account on 2026-11-11: `star69ai.com` was verified and sending was enabled. This does not prove that the sender identity, recipient or each message payload is accepted.
- Validation still required: JavaScript syntax checks, deploy the updated `avr-platform-api` Worker, then send call details twice to the same recipient and confirm both requests can be accepted. Inspect Worker logs using the displayed reference ID if Resend rejects a request. No production Worker deployment is performed by this branch/PR.

## Candy-popsicle palette and readability refresh — 2026-11-12

- Working branch: `design/candy-popsicle-palette-readability`, based on current `main`.
- User clarified the desired brand mood: appetizing candy and ice-cream colors, especially a bright lime-popsicle green (not the prior dull/olive green), while making text easy to read.
- Added a shared color foundation to `styles.css`: lime popsicle, strawberry, raspberry, orange sherbet, blueberry, vanilla cream, and deep plum/ink. Body copy and muted text use dark plum/berry neutrals for contrast; lime is reserved for accents and calls to action.
- Applied a matching homepage treatment in `homepage-refresh.css`: warm vanilla/strawberry surfaces, rich plum navigation/footer, blueberry and berry accents, readable dark hero copy, and lime-popsicle action buttons.
- Applied matching high-contrast candy accents to `portal.css`, keeping the client portal dark and professional with cream-white text, lime controls, strawberry/blueberry accents, and cream form fields.
- This is a CSS-only proposal. No HTML structure, copy, forms, endpoints, authentication, billing, Worker code, or SEO metadata changed. No merge or production deployment has been performed.
- Required QA before merge: inspect homepage, pricing, discovery form, and client portal at desktop/tablet/mobile sizes; verify contrast for normal and muted text, button states, form placeholders, navigation, footer, and status badges. Confirm no page-specific CSS overrides reintroduce low-contrast text or the previous green.


## Watermelon-green palette refinement — 2026-11-12

- Follow-up to the candy-popsicle palette proposal on PR #96: user clarified the signature accent should be watermelon green, not lemon/lime yellow-green.
- Updated the shared palette and homepage/client-portal accent references to vivid watermelon-rind green (#45C957), with a deeper supporting green (#2FA947) and a lighter hover state (#A5F0A5). Strawberry, raspberry, orange sherbet, blueberry, vanilla and deep plum remain complementary colors.
- This remains a CSS-only proposal on design/candy-popsicle-palette-readability; no merge, GitHub Pages publication, or browser visual QA has been performed.


## Automatic AI Discovery Coach suggestions — 2026-11-11

- Confirmed the existing Get Started form (app.js) already sends the active allowlisted field and selected business/call-handling answers to the embedded star69ai-concierge iframe using the exact production origin. The iframe already receives this context and the Worker already supports one-click suggestion responses during a manually started chat.
- Root cause of the reported behavior: the deployed Concierge page only updated its contextual hint when form context arrived; it did not initiate an AI request. Suggestions were generated only after a visitor manually typed and sent a chat message.
- Updated the Concierge page logic in cloudflare/concierge-worker.js to automatically request a tailored suggestion when a visitor focuses one of the seven free-text discovery fields: industry details, service area, services, business hours, call tasks, common questions, and additional notes.
- Automatic suggestions are debounced briefly, generated once per field per iframe session, use the current allowlisted form context, and appear as assistant messages with the existing explicit “Use this suggestion” button. The visitor's form is never silently changed or submitted. Contact/identity fields and dropdowns do not trigger automatic AI suggestions.
- Existing manual chat, suggestion parsing, origin validation, field allowlist, exact dropdown-value checks, privacy exclusions, Formspree endpoint, and Worker rate limit remain unchanged.
- Source validation required: embedded script syntax, automatic field allowlist, one-request-per-field behavior, stale-response suppression, existing manual chat, and one-click message flow. Live AI inference and browser interaction still require production deployment and end-to-end testing.
- This change is source-only until the Worker is separately deployed. Do not claim automatic suggestions are live until the Worker deployment and a real discovery-form interaction are verified.


## Concierge Worker deployment validation correction — 2026-11-11

- PR #97 was merged into main (merge commit 23ad27db9df7456e87e4d2e1731b8558928f15b8). The first production upload attempt was rejected by Cloudflare validation with a JavaScript syntax error in the existing system-prompt string, before any deployment occurred.
- Root cause: the repository's system-prompt example for the machine-readable suggestion marker contained raw double quotes inside a double-quoted JavaScript string. The previously deployed Worker did not include that newer parser/prompt block, so this source defect had not prevented the earlier deployment.
- This follow-up escapes the JSON example's double quotes within the JavaScript string. No runtime behavior, prompt semantics, bindings, or secrets are changed.
- Required validation: parse the complete Worker module and its embedded Concierge browser script before attempting another production upload.
- No Worker upload or deployment was successful during the rejected attempt; the previously active production deployment remains unchanged.


## Partner header rebrand — 2026-11-12

- Updated the private partner applications admin header and public partner-program header to use the canonical horizontal Star69AI logo at `assets/star69ai-logo.png` instead of the retired text wordmark.
- Updated the partner admin document title from the previous brand name to `Partner Applications | Star69AI`.
- Added responsive logo sizing in the partner admin and public partner page stylesheets. No partner application, authorization, commission, API or enrollment behavior was changed.


## Align admin sign-in with production Clerk — 2026-11-12

- Root cause: the private Partner Admin, Trust Lab Admin and Newsletter Admin pages still loaded the retired Clerk development instance `aware-pegasus-8939.clerk.accounts.dev` and its `pk_test` publishable key. The customer portal at `/client/` and main agency console at `/admin/` already use the production Clerk instance.
- Updated all three remaining admin HTML entry points to load Clerk JS/UI from `https://clerk.star69ai.com` and use the same production publishable key as the working client portal. No secret key or private credential was exposed or changed.
- Inspected Cloudflare Worker configuration: both `avr-platform-api` and `avr-trust-lab-api` already have the non-secret `CLERK_ISSUER` set to `https://clerk.star69ai.com`. No Worker code, issuer variable, secrets, D1 data, authorization allowlist or user records were changed.
- Existing client/agency admin pages were left unchanged. The partner, Trust Lab and newsletter admin JavaScript continues to use the existing Clerk session and server-side authorization checks.
- Source-level validation: all three target HTML pages must now reference the production Clerk domain and live publishable key, with no remaining `aware-pegasus-8939` or `pk_test` references in those pages. A browser sign-in/session test and authorized admin API request are still required after GitHub Pages publishes the merge.
- Changes are proposed on `fix/admin-clerk-production-instance`; do not merge until explicitly approved.


## First-party Star69AI partner portal and referral ledger — 2026-11-11

- Working branch: `feature/star69ai-partner-portal`. This is a source-code proposal only; do not merge to `main`, apply the production D1 migration, or deploy either Worker until the user reviews and approves the PR.
- Replaces the former Systeme.io-dependent partner enrollment notes with a first-party Star69AI workflow:
  - Public applications remain at `/partners/`.
  - Partner self-service login and dashboard: `/partner-portal/`.
  - Private partner application and commission admin: `/partners-admin.html`.
  - Clerk production authentication is used; the Trust Lab Worker verifies the session and matches the verified email to an approved `affiliate_applications` record.
- New migration: `cloudflare/migrations/20261111_partner_attribution.sql`. It adds a unique partner code, links customers to partner applications, and creates click, referral and commission ledger tables. Apply it to the existing shared `avr-trust-lab` D1 database only after the PR is approved and before deploying the Worker changes.
- Referral links use `https://star69ai.com/get-started.html?ref=PARTNERCODE`. The public site captures a click, stores a first-party 90-day attribution cookie, and records the discovery lead through the Trust Lab Worker before the existing native Formspree POST. The Formspree endpoint remains `https://formspree.io/f/mrppjqdb`; the normal inquiry submission is not blocked if referral tracking is unavailable.
- Attribution is first-touch per normalized lead email. Existing Star69AI customers are not eligible for a new referral. Admin customer creation links a matching unexpired referred lead to the customer record. A referral is shown as a paying conversion only after a qualifying Stripe invoice payment succeeds.
- The platform Worker records recurring commissions from positive, non-proration subscription invoice lines in `invoice.payment_succeeded` events. It uses the approved partner's 20% standard rate, 25% founding rate, 25% after 5 active referred subscriptions, and 30% after 15. Setup fees and non-subscription invoice lines are excluded. Each commission has a 30-day validation hold; administrators manually mark eligible commissions paid and can record a payout reference.
- Stripe webhook configuration must include `invoice.payment_succeeded` in addition to the existing checkout, subscription and payment-failure events. Confirm the live webhook endpoint and test invoices before advertising automatic commission crediting as active.
- Public privacy copy now explains partner referral attribution. The partner application admin no longer exposes Systeme.io enrollment fields; approving a partner generates a referral code/link and sends a branded Partner Center approval email.
- Validation still required before production: inspect the complete PR diff; run JavaScript syntax checks for both Workers and browser scripts; apply the migration to a non-production copy or approved production D1 change window; test click capture, 90-day attribution, first-touch duplicate handling, Clerk partner/admin access isolation, customer matching, Stripe signed webhook idempotency, non-subscription/proration exclusion, tier thresholds, 30-day hold and manual payout. Deploy Trust Lab and platform Workers separately only after migration and approval. Browser QA of the Partner Center and admin ledger is also pending.


### Partner ledger accounting refinements — 2026-11-11

- Referral records distinguish `lead`, `customer` (Star69AI customer record created), and `converted` (a qualifying Stripe subscription invoice has been paid). The partner-facing paying-customer count includes only the final converted state.
- Partner commissions are calculated only from positive, non-proration subscription invoice lines. Setup fees, usage overage, phone-number rental, carrier charges and third-party pass-through items are excluded by the current implementation and public program terms.
- The admin payout endpoint enforces both the 30-day validation hold and the $50 minimum aggregate eligible balance. Administrators can record payout references and manually reverse commissions for refunds, chargebacks or accounting corrections.
- The partner approval action now creates the partner code/referral link and sends a branded email with the Partner Center sign-in URL. The partner must use the same verified email address as the approved application.


### Partner tracking privacy and anti-abuse safeguards — 2026-11-11

- Public click capture is limited to 60 clicks per hashed network identifier per 10-minute window; lead capture is limited to 10 submitted leads per hashed network identifier per hour. The tables retain a one-way hash, not a readable IP address.
- A lead's customer-conversion deadline is tied to the original qualifying click's `expires_at`, not reset for another 90 days when the form is submitted.
- Repeated visits to a referral link are counted as clicks. A normalized email can be attributed only once (first recorded lead wins); existing Star69AI customers are excluded.
- The Partner Center's paying-customer count includes only referred customers whose subscription status is currently active or trialing. Lifetime converted leads remain visible in the referral activity list.
- The admin-assigned founding, growth and premier commission tiers are honored; automatic active-customer thresholds can raise the rate to 25% at 5 active referrals and 30% at 15.


### Partner Center final review notes — 2026-11-11

- Direct self-referrals matching the approved partner's own application email are rejected by the lead capture API.
- The partner dashboard reports the effective current commission percentage and counts currently active/trialing referred subscriptions as paying customers; lifetime conversion remains visible in referral activity.
- The public application page now describes first-party Partner Center activation and no longer refers to manual enrollment in an external affiliate system.
- PR #102 is open and currently reports mergeable. It remains unmerged. No production migration, Worker deployment, Stripe webhook configuration change or GitHub Pages publication has been performed.


## Partner Center production activation — 2026-11-11

- PR #102 was merged into `main` with squash merge commit `28d3e85228cbcc46fe157f5814ed04c04aeffb06`.
- Production D1 migration `cloudflare/migrations/20261111_partner_attribution.sql` was applied successfully to the existing `avr-trust-lab` database (`6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`). Verification confirmed `affiliate_applications.partner_code`, `avr_customers.affiliate_partner_id`, and all three `partner_clicks`, `partner_referrals`, and `partner_commissions` tables/indexes exist.
- Before the migration, a D1 Time Travel bookmark was recorded: `000000c3-00000004-00005121-a4bb5bb1b8aac84fabc15375e2f5d714`. No existing customer or partner application rows were rewritten by the migration; it added schema only.
- Updated `cloudflare/trust-lab-worker.js` was uploaded to the existing `avr-trust-lab-api` Worker using the content-only endpoint, preserving its existing settings/bindings. Cloudflare reported successful upload/deployment, version tag `e203a9fd00194096817ae0455c2599dc`, deployment ID `85b73614237a4e51864a9fdd213fa20e`, and entry point `worker.js`.
- Runtime HTTP health check and browser sign-in/referral-flow testing could not be completed in this session; do not claim those tests passed. Cloudflare's API confirmed the Worker upload succeeded.
- **Platform Worker deployment is intentionally blocked pending Stripe secrets.** The existing `avr-platform-api` settings currently have no `STRIPE_SECRET_KEY` or `STRIPE_WEBHOOK_SECRET` bindings, while the repository's platform Worker code requires both. Do not deploy `cloudflare/platform-worker.js` until both are added as Worker secrets in Cloudflare. Do not ask the user to paste secret values into chat.
- After adding those two secrets, deploy the merged `cloudflare/platform-worker.js` to `avr-platform-api`, then confirm the existing Stripe webhook endpoint subscribes to `invoice.payment_succeeded`. Stripe webhook configuration has not been changed.
- GitHub Pages is configured to publish from the repository's main branch; the merge is now in `main`. A live browser/page verification was not available during this session.
- Systeme.io is not required for this partner program. Legacy `systeme_*` columns remain in the existing D1 table for backward compatibility but are not used by the new first-party tracking flow.


## Platform Worker Stripe activation — 2026-11-12

- User confirmed the two required Stripe secrets have now been configured on Cloudflare Worker `avr-platform-api`.
- Before deployment, Cloudflare Worker settings were inspected by binding name/type only. Both `STRIPE_SECRET_KEY` and `STRIPE_WEBHOOK_SECRET` were present as `secret_text` bindings. Secret values were never read or exposed.
- Deployed the current merged `cloudflare/platform-worker.js` from `main` to the existing `avr-platform-api` Worker through the content-only upload endpoint, preserving existing Worker settings and bindings.
- Cloudflare confirmed successful deployment on 2026-11-12: deployment ID `b4bd3b1d80584e549bbf5039a4832e73`, version tag `2cc622db0c924398aedca6dffb1c63c7`, entry point `worker.js`.
- Post-deployment settings inspection confirmed both Stripe secrets remain configured as secret bindings, alongside the existing Clerk, D1, Resend and Retell bindings.
- Runtime health endpoint browser request could not be verified in this environment (the request tool returned an access error). Do not claim runtime health or end-to-end billing/webhook tests passed.
- Stripe webhook event configuration has not been inspected or changed because no Stripe account connector is available in this session. In Stripe Dashboard, verify the endpoint `https://avr-platform-api.hisjarman.workers.dev/webhooks/stripe` is subscribed to `invoice.payment_succeeded` (as well as the pre-existing required events). Then send a Stripe test event/test invoice and confirm the Worker records the event and partner commission correctly before relying on production commission automation.


## Contact section readability repair — 2026-11-12

- Identified the contrast conflict on `get-started.html#contact-us`: the contact section retained a dark background and pale inherited text, while later site-wide theme rules force section headings to dark ink. The heading and section kicker therefore rendered with insufficient contrast.
- Added scoped overrides to `contact.css` so the contact section follows the site's light surface theme, with explicit high-contrast heading, kicker, paragraph, email-link, card, form-label, input, placeholder, focus and status colors.
- Kept the existing contact copy, support email, form fields, submission behavior and contact layout intact; this is a visual/readability-only change.
- Change is on branch `fix/contact-section-readability`. Not merged into `main`; production publication awaits review/approval. Browser visual QA remains to be performed.


## Partner payout profile — implementation branch, 2026-11-12

- Feature branch: `feature/partner-payout-profile` (based on `main`).
- Partner Center now includes a **Profile & Payout Settings** panel. At launch, the only supported method is manual PayPal payout; the partner can save and update the PayPal account email.
- Authenticated API endpoint: `PATCH /api/partners/payout-preferences` on `avr-trust-lab-api`. It derives the partner from the verified Clerk email and only updates the approved partner's own record. It validates and normalizes the PayPal email; it does not accept a partner ID from the browser.
- New D1 migration: `cloudflare/migrations/20261112_partner_payout_preferences.sql` adds `payout_method`, `paypal_email`, and `payout_updated_at` to `affiliate_applications`.
- Partner dashboard response includes payout preference fields. Admin commission ledger now displays the partner's PayPal payout email beside each commission.
- This does not initiate payments or connect PayPal/Stripe. Payouts remain manual: the administrator sends payment outside Star69AI and records the payment reference in the ledger. Stripe Connect and bank payouts are not implemented.
- Deployment requirements: apply the new migration to the existing `avr-trust-lab` D1 database, then deploy the updated `avr-trust-lab-api` Worker. GitHub Pages frontend changes are not live until the PR is merged and published.
- Verification status: source-level review only; no live migration, Worker deployment, authenticated browser test, or real payout was performed. Do not claim the feature is live until these steps and tests are complete.


## Partner payout profile production fix — 2026-11-12

- Investigated the Partner Center PayPal payout save failure. The public frontend called `PATCH /api/partners/payout-preferences`, but the active `avr-trust-lab-api` Worker deployment still served the pre-feature source and returned the Worker catch-all `not_found` response. The production `affiliate_applications` table also lacked the payout preference columns.
- Applied `cloudflare/migrations/20261112_partner_payout_preferences.sql` to the existing `avr-trust-lab` D1 database (`6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`). Verified that `payout_method`, `paypal_email`, and `payout_updated_at` now exist.
- Deployed the merged `main` version of `cloudflare/trust-lab-worker.js` to the existing `avr-trust-lab-api` Worker using the content-only upload endpoint, preserving Worker settings and bindings. Cloudflare deployment ID: `4dab0d53-ca6b-4a8d-9ad4-1835a96ebb46`; version: `409bd722-8894-4751-996b-4a1939b73a5d`.
- Verified the deployed Worker source includes both the `handlePartnerPayoutPreferences` handler and the `PATCH /api/partners/payout-preferences` route. Live authenticated save testing was not performed because this session cannot authenticate as the partner; do not claim an end-to-end browser save test passed.


## Daily Insights publication — 2026-11-12

- Published directly to `main` with the user's explicit authorization to bypass pull-request approval for daily editorial articles.
- Article: **How Dental Practices Can Reduce Appointment No-Shows Without Overloading the Front Desk**
- URL: `https://star69ai.com/insights/dental-practice-appointment-no-shows.html`
- Slug: `dental-practice-appointment-no-shows`
- Target industry: Dental practices; primary SEO keyword: `Reduce dental appointment no-shows`.
- Added the article page, Insights index card and sitemap URL. The article uses the existing Insights template and stylesheet, Article and BreadcrumbList JSON-LD, canonical/Open Graph metadata, internal related-guide links and a Star69AI managed-service CTA.
- Article body supplied by the 2026-11-12 daily automation; the recorded draft was approximately 802 words with a 143-character meta description. The published HTML has been formatted to the current site template.
- GitHub Pages deployment and live HTTP availability must be checked separately; a successful commit is not proof of completed deployment.


## Legal-readiness remediation — 2026-11-12

- User requested a legal audit remediation and a PDF checklist of owner actions. This work is a website-content improvement, not legal advice or a legal certification.
- Updated privacy.html: clarified operator identity as Solomon Jarman, individual sole proprietor under the Star69AI service brand; described SIMIAPP CLOUD cautiously as the current setup-fee invoice/payment name without representing that the fictitious-firm-name filing is complete; removed the stale conditional HelloAnswer processor reference; added Resend transactional/operational email disclosure, PayPal setup-fee processing, expanded Stripe payment disclosure, YouTube privacy-enhanced embedded video, and the optional Cloudflare Workers AI Discovery Coach data flow; strengthened privacy-request and international-processing wording.
- Updated terms.html: clarified operator identity and the boundary between website inquiry and a paid order; stated that the written order must specify renewal/cancellation, billing and usage details before paid service begins; clarified that a discovery form does not authorize recurring charges; added a privacy/data-processing section and explicitly stated that these website terms are not a DPA or BAA.
- Updated ai-compliance.html: clarified that outbound AI calling and automated SMS require separate written scope and verification of consent, identification, permitted hours and suppression/opt-out controls; added restrictions and additional review requirements for regulated/sensitive data and healthcare deployments; explicitly does not claim HIPAA certification/compliance.
- Updated recording-notice.html and sms-terms.html: refreshed effective dates and strengthened the written-approval and activation safeguards for recording/transcription and SMS workflows.
- Updated sitemap lastmod dates for all five legal pages.
- These changes do not complete the user's external obligations: Nevada/Clark County registration and licensing, attorney review, signed customer agreement/DPA/BAA as applicable, vendor account terms, live consent/recording/SMS tests, retention/deletion settings, newsletter email compliance, partner agreement/disclosures, or tax/accounting review. See the companion owner-action PDF.
- All five legal pages and sitemap are committed directly to main under the user's request to fix what can. Live GitHub Pages deployment and end-to-end behavior remain to be verified separately.

- Follow-up verification on 2026-11-12 corrected the Terms page section numbering and inserted the explicit privacy/data-processing section (section 8); cancellation, renewal, refunds, export and termination details must be stated in the customer agreement before paid service begins.


\n## Permanent design, readability and content standards — 2026-11-12

- Added `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md` as the required source of truth for typography, color/contrast, spacing, responsive behavior, forms, legal documents, content accuracy, CSS hygiene and the pre-publish quality gate.
- Added a shared `legal.css` stylesheet and consistent navigation/footer to the five public legal documents. The stylesheet explicitly gives legal pages a dark reading surface because the shared site stylesheet sets a white body background; the previous pale legal text could therefore inherit a low-contrast light-on-white combination.
- Standardized legal body and list text at 16px, heading hierarchy, link contrast/underline, focus visibility, callout styling, page width and mobile layout.
- This is a visual and editorial consistency pass only. It does not constitute legal advice, attorney review, a legal certification, or verification of live consent/provider behavior. Preserve the documented owner actions and customer-agreement requirements.
- Work is on branch `quality/readability-and-legal-standards-2026-11-12`; do not merge until the user reviews and approves.


## Official Star69AI photo-matched neon palette — 2026-11-12

- The user approved the vivid neon colors sampled from their supplied reference photo: **purple `#E156FF`**, **blue `#21B7FF`**, and **green `#14D251`**. These replace the earlier provisional neon values.
- Keep the existing translucent white/glass film over the Earth-at-night hero artwork. Let the original image remain visible beneath a graduated white veil with subtle purple, blue and green light blooms.
- Use the vivid original colors for decorative lighting, glows, icon fills, borders and green action-button fills. On white backgrounds, use accessible darker companion colors for small text: purple `#A52AB8`, blue `#0875A9`, green `#167A3D`.
- Keep primary text deep navy (`#172B40`) on light/glass surfaces and near-white on dark surfaces. Never use the bright neon hues for long paragraphs or small text on white.
- Keep forms, cards, links, focus states, mobile layouts, navigation and existing functionality readable and intact. Avoid harsh white section breaks and excessive glow.
- Implementation is on branch `branding/photo-neon-white-glass-2026-11-12`; it is not production until reviewed and merged.



## Hero readability and AI assistant scale correction — 2026-11-12

- User reported that hero text was unreadable and should have been green, and that the AI assistant model image was too small.
- Correct the emphasized hero headline and the assistant speech-bubble/caption text to accessible dark green `#167A3D` on the translucent white/glass hero surface. Keep neon green `#14D251` for accents and glows, not small body text on white.
- Override older compact avatar CSS rules: target approximately 460px max width on desktop, 390px on tablet, and 290px on mobile, retaining `object-fit:contain`, auto height, and no cropping. Keep the speech bubble readable and positioned beneath/near the assistant without covering the face.
- Implemented on branch `fix/hero-green-text-larger-assistant-2026-11-12`; do not merge until reviewed and approved. Verify desktop, tablet and mobile layouts after merge.


## Industry-specific AI configuration and guardrails — 2026-11-12

- Added a dedicated “Not just an AI voice. A business-specific playbook.” section to `industries.html`, linked from the existing Industries navigation route.
- Covers eight business groupings: home services; contractors/property services; healthcare/wellness; legal/professional services; real estate/finance; automotive/transport; hospitality/food; and retail/personal services/community organizations.
- Each grouping explains the intended receptionist configuration and specific boundaries, including emergency escalation, no unapproved advice/diagnosis, no invented quotes or availability, sensitive-data restrictions, and human handoff rules where applicable.
- Added shared baseline guardrails: approved business knowledge only, clear AI identity and applicable recording/messaging notices, no unauthorized commitments, data minimization, risk/uncertainty escalation, and scenario testing with client approval before activation.
- Added a prominent qualification that these are configuration standards, not a guarantee of error-free operation or a claim of legal compliance; regulated/high-risk workflows require additional review and may be restricted or declined.
- Added scoped responsive styling in `industry-guardrails.css`, using the approved Star69AI neon palette against a dark readable surface, accessible body text sizing, mobile single-column behavior and reduced-motion consideration.
- Updated the Industries page title and meta description. Existing navigation, footer, industry landing-page links and demo CTA remain in place.
- Implementation branch: `feature/industry-specific-ai-guardrails-2026-11-12`. Not merged or published. Static source checks confirmed the new stylesheet link, section anchor, eight industry guardrail panels, balanced article tags, common guardrail block and demo CTA. Desktop/mobile browser rendering, keyboard accessibility and live GitHub Pages deployment remain to be verified.
- Important operational caveat: website copy does not itself enforce agent behavior. Before selling these workflows, each client agent must be configured and tested against the stated rules, with written scope/approval and provider capabilities verified.


## Industry agent configuration playbooks and QA — 2026-11-12

- Added `docs/INDUSTRY_AGENT_CONFIGURATION_PLAYBOOKS.md` on `feature/industry-specific-ai-guardrails-2026-11-12`.
- The playbook converts the public industry guardrail categories into a repeatable client setup record, reusable baseline prompt, standard call flow, eight industry modules, universal adversarial/failure test suite (U01–U15), launch gates, ongoing QA and client approval record.
- Industry modules cover home services, contractors/property services, healthcare/wellness, legal/professional services, real estate/property/mortgage, automotive/towing, hospitality/food/events, and personal services/retail/community organizations.
- Added conservative defaults for emergencies, regulated advice, sensitive data, identity verification, pricing/booking/dispatch confirmation, human handoff and tool failure.
- Healthcare deployment posture is administrative-only unless the specific deployment, vendor configuration, contractual requirements and applicable legal obligations are separately reviewed. No Star69AI HIPAA certification/compliance claim is made.
- The document links to current Retell materials for knowledge bases, safety guardrails, webhook/function testing and simulation/batch testing. These are implementation references only; feature availability and actual settings must be verified in the client's account.
- No Retell agents, prompts, knowledge bases, tools, guardrail settings, phone numbers, client records, Cloudflare Workers or D1 data were changed. No production deployment or activation occurred.
- Next operational step: turn the playbook into client-specific agent configurations only after a real client setup record and authorized written approvals exist; run the full relevant test suite and retain versioned approval evidence before activation.


## Client read-only AI agent configuration and prompt transparency — 2026-11-12

- Feature branch: `feature/client-agent-prompt-transparency-2026-11-12`.
- Extends the authenticated `GET /api/client/agent-configuration` route. It resolves the signed-in Clerk user to their customer record and selects agents only where `avr_agents.customer_id` matches that customer. No agent identifier supplied by the browser is trusted.
- Adds a customer-facing prompt excerpt only from explicit `[[CLIENT_VISIBLE_PROMPT]] ... [[/CLIENT_VISIBLE_PROMPT]]` delimiters in the Retell `general_prompt`, or from Markdown sections whose headings match a client-facing allowlist (business, role, greeting, call flow, services, hours, location, lead, appointment, FAQ, handoff, escalation, caller, tone, objective, scope, customer, service area). Sections headed with internal/system/developer/security/private credentials, API, webhooks, tools, integrations, guardrails, injection, retention, recording or compliance are excluded. Excerpts are capped at 6,000 characters.
- Client UI presents the prompt excerpt as a read-only panel alongside existing voice, language, greeting, model and capability settings. When no safe excerpt is detected, the UI says a client-approved preview has not yet been published; it never falls back to displaying the raw prompt.
- This content-selection safeguard is best-effort, not a formal security boundary. Review actual prompts and ensure allowlisted sections contain only business-approved information before production use. A dedicated admin-managed public prompt field is the preferred future hardening.
- No Worker deployment, D1 migration or GitHub Pages publication is performed by this branch. Browser, tenant-isolation, mobile and live API verification remain required.


## Client AI agent prompt transparency — merged 2026-11-13

- PR #110 merged to `main` at squash commit `5a1cb83dd2d8b1814a791bb2cb86d69cf55e3412`.
- The client portal's authenticated agent-configuration endpoint now returns a client-facing prompt excerpt only when an approved delimited block or allowlisted Markdown section is detected. The portal displays it read-only and does not fall back to the raw system prompt.
- The portal continues to derive the signed-in customer's identity server-side and restricts the agent query to that customer's `customer_id`. The code change itself has not been deployed to the Cloudflare Worker or browser-verified.
- Active Retell agents still need reviewed `[[CLIENT_VISIBLE_PROMPT]] ... [[/CLIENT_VISIBLE_PROMPT]]` sections before the client preview can display the intended business-facing prompt. The daily scheduled audit checks this readiness when source/provider access is available.

## Site-wide readability hardening — implementation branch 2026-11-13

- Branch: `quality/sitewide-readability-hardening-2026-11-13`.
- Added root `readability.css` and linked it last in the document head across the main public pages, legal pages, Trust Lab pages, Insights index/articles, blog index, challenge, industry landing pages, partner pages and client/admin portals.
- The shared layer enforces minimum body-copy, label, table, metadata and dashboard-demo text sizes; improves default light-surface text/link contrast, preserves light text on explicitly dark panels, improves placeholder/focus visibility, and prevents small-screen typography reductions.
- Removed the old blanket rule that forced every descendant in the homepage dashboard preview to white text regardless of its surface. Existing page-specific styles remain in place, with the shared layer as the final readability guardrail.
- This is a source-level hardening pass. It has not yet had full browser visual review at 360px, 768px and 1280px, automated axe/WCAG scans, or measured contrast checks. Check all page families before merging. Do not claim GitHub Pages has published these changes until live deployment is verified.


## Dedicated client-specific prompt publication — implementation branch 2026-11-12

- Feature branch: `feature/full-client-prompt-transparency-2026-11-12`, based on current `main`.
- Replaces heading-based extraction from Retell `general_prompt` with a dedicated nullable `avr_agents.client_visible_prompt` D1 field. The client portal API returns only this separately published business-specific prompt; it never derives the client-visible text from the Retell runtime/global prompt.
- Adds an admin-only prompt publishing endpoint: `PUT /api/admin/agents/:agentId/client-prompt`. It requires the existing server-side admin authorization, validates a 12,000-character maximum and rejects common credential/token patterns, stores the text separately from Retell `raw_json`, and writes an audit event.
- The admin Retell Resources screen now lets the operator review/edit/publish the complete business-specific prompt per agent, or clear publication. The client portal displays the complete published text as read-only and retains the existing change-request workflow.
- Adds migration `cloudflare/migrations/20261112_client_visible_agent_prompt.sql`. **This migration must be applied to the existing platform D1 database before deploying the updated Worker.** The Worker and GitHub Pages changes are separate deployments.
- Security boundary: never paste the shared Star69AI master/system prompt, API keys, credentials, webhook URLs, private integration secrets or other clients' information into the client-visible field. The separate field and server-side tenant lookup are the boundary; the credential pattern check is only a secondary safeguard, not a secret scanner.
- Verification status: source changes committed on the feature branch only. No D1 migration was applied, no Cloudflare Worker was deployed, no GitHub Pages publication occurred, and no authenticated browser/tenant-isolation test was performed. Do not claim this feature is live until those steps are completed.


## Dedicated client-specific AI prompt transparency — merged 2026-11-13

- PR #113 merged to `main` (squash merge commit `b83aab7bb7e325bbccf979ca16187af7be6a588a`).
- Replaces best-effort extraction from Retell `general_prompt` with the dedicated D1 field `avr_agents.client_visible_prompt`. The authenticated client configuration API returns only this separately published business-specific text; it does not expose the shared Star69AI master/runtime prompt.
- Adds admin-only `PUT /api/admin/agents/:agentId/client-prompt` with existing admin authorization, audit logging, 12,000-character limit and basic credential-pattern rejection. Admin → Retell Resources can save/publish or clear each agent's client-facing prompt.
- Client portal shows the complete published business prompt read-only; publication is managed by Star69AI. Do not paste shared master instructions, API keys, credentials, webhook URLs, private integration secrets or other tenants' information into this field. Pattern checks are not a substitute for human review.
- Migration `cloudflare/migrations/20261112_client_visible_agent_prompt.sql` must be applied to the existing platform D1 database before deploying the updated Worker.
- No D1 migration was applied and no Cloudflare Worker deployment or authenticated tenant-isolation/browser test has been performed. The frontend and Worker source changes are on `main`; do not describe the feature as live until the migration, Worker deployment and tests are complete.

## Founder portrait on About page — 2026-11-13

- Added `assets/Solomon_Jarman_Star69AI.webp` to `about.html` as the founder portrait, with descriptive alt text, explicit dimensions, lazy loading and asynchronous decoding.
- Added responsive `.founder-photo` styling in `styles.css`; desktop uses a larger portrait and mobile layouts reduce it to fit the founder sidebar.
- Source changes committed directly to `main`. Confirm the GitHub Pages build/live page and review desktop/mobile cropping before calling it fully verified.


## Admin Clerk session and sign-in UX follow-up — 2026-11-13

- Branch: `fix/admin-inline-clerk-signin-session-2026-11-13`.
- The agency admin page now mounts Clerk's embedded sign-in form when no active session is detected, so the email field is visible on the page rather than requiring a separate sign-in popup.
- Admin session activation now follows Clerk's listener lifecycle, serializes repeated activation events, and refreshes the dashboard when Clerk reports an active session.
- Authenticated admin API requests retry once with a freshly requested Clerk token after a 401 response. A 403 remains an authorization denial and is not retried or bypassed.
- The Cloudflare Worker `requireAdmin` check and `ADMIN_EMAILS` allowlist are unchanged. Admin access remains server-authorized.
- This is a proposed GitHub Pages frontend change; it is not live until its PR is reviewed and merged. Verify the existing client session is recognized, the embedded email sign-in works when signed out, and an authorized admin can load protected data after publication.


## Google Tag Manager installation — 2026-11-13

- Added the exact user-supplied Google tag snippet for container `GTM-N7RBHG8K` immediately before the closing `</head>` tag on all 28 public-facing HTML pages, including the homepage, marketing pages, pricing, legal pages, public Trust Lab, partner application, blog, challenge, industry pages and insights.
- The snippet was preserved exactly as supplied:
  ```html
  <script async src="https://www.googletagmanager.com/gtm.js?id=GTM-N7RBHG8K"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){dataLayer.push(arguments);}
    gtag('js', new Date());
  </script>
  ```
- Did not add a noscript iframe or alter the supplied snippet.
- Excluded authenticated/private surfaces (`admin/`, `client/`, partner portal, and private admin dashboards) to avoid sending logged-in customer or administrative activity into a general website analytics container.
- Implemented on branch `analytics/install-gtm-n7rbhg8k-2026-11-13`. No merge to `main` or production deployment has been performed. GTM tag firing and Analytics receipt still require browser/Tag Assistant verification after merge and publication.


## Published Insight — Law firm client intake — 2026-11-13

- **Article:** How Small Law Firms Can Stop Losing New Clients to Missed Calls
- **URL/slug:** https://star69ai.com/insights/law-firm-client-intake-missed-calls.html (`law-firm-client-intake-missed-calls.html`).
- **Target industry:** Small law firms.
- **Primary SEO keyword:** law firm client intake.
- **Article length:** 864 words in the article body; meta description is 136 characters.
- **Publication:** Article HTML, Insights index card and sitemap entry were committed directly to `main` under the user's explicit authorization for automated daily article publishing. This is a narrow publishing exception; the general no-unapproved-merge rule for software changes remains unchanged.
- **Content guardrails:** General business-operations guidance only. The article tells firms to follow their own conflict-checking, confidentiality, intake and communication procedures; it does not offer legal advice or promise client outcomes.
- **Verification:** GitHub source verification is required after the commits. A successful commit does not by itself confirm that GitHub Pages has finished deploying; live HTTP verification is reported separately.


## Published Insight — Auto repair estimate follow-up — 2026-11-14

- **Article:** How Auto Repair Shops Can Get More Repair Estimates Approved Without Chasing Customers
- **URL/slug:** https://star69ai.com/insights/auto-repair-estimate-follow-up.html (`auto-repair-estimate-follow-up.html`).
- **Target industry:** Independent auto repair shops.
- **Primary SEO keyword:** auto repair estimate follow-up.
- **Article length:** 838 words in the article body; meta description is 124 characters.
- **Publication:** Article HTML, Insights index card, sitemap entry and this handoff update were committed directly to `main` under the user's explicit authorization for automated article publishing. This is a narrow content-publishing exception; general software changes remain subject to the normal review/approval rules.
- **Content guardrails:** General customer-communication and shop-operations guidance only. The article does not diagnose vehicles, prescribe repairs, authorize work on a customer's behalf, or make performance guarantees. It emphasizes clear customer authorization before additional work.
- **Verification:** The article file, Insights index card, sitemap URL and handoff entry were re-fetched from `main` after committing. GitHub source verification does not prove that GitHub Pages has completed deployment; live HTTP verification is reported separately.

## Demo pipeline deployment record — 2026-11-14

- The homepage visual/sales release was merged to `main` in commit `1cd189d1bd6dcb5479e7cb29eaeaada9690018d6` (PR #131). GitHub Pages publishes from the repository root on `main`; the live page still requires browser verification because direct site access was unavailable during this deployment run.
- Before changing production D1, a full SQL export backup was generated successfully from database `avr-trust-lab` (database ID `6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`). The export contains application data; do not publish or expose its signed download URL.
- Production D1 did not have a `d1_migrations` tracking table. Migration `0004_demo_request_customer_link.sql` was therefore applied directly through the Cloudflare D1 query API after verifying the column was absent and the backup completed:
  - Added nullable `avr_demo_requests.customer_id`.
  - Added partial unique index `avr_demo_requests_customer_unique_idx` on non-null `customer_id`.
  - Verified the column with `PRAGMA table_info('avr_demo_requests')` and the index with `PRAGMA index_list('avr_demo_requests')`.
  - The change is additive; existing demo rows remain unlinked.
- Updated `avr-platform-api` Worker content using Cloudflare's content-only upload endpoint, which leaves existing bindings and script settings intact. Latest deployment record: `44e5c077-0aca-4966-b671-21ad7d2869a6`; upload response deployment ID: `78a635c2fa4b40cfaa4c56fbc5f9e561` (2026-11-14 14:17 UTC).
- Post-deployment settings inspection confirmed the existing Clerk, Retell, Stripe, Resend, ADMIN_EMAILS, ALLOWED_ORIGINS and D1 bindings remained present. The D1 binding still points to the existing production database. No secret values were read or changed.
- Worker customer lookup now requires the Clerk primary email to be verified (existing behavior), refuses ambiguous email-to-customer matches, refuses a customer record already linked to a different Clerk user, and uses a conditional update before claiming an unlinked pending customer workspace.
- Current production database contains one customer record and two demo-request records; no duplicate customer-email groups were found. No customer records or email addresses were displayed or changed.
- Verification limitation: no real demo lead was submitted, no Resend acknowledgement was triggered, and no Retell agent, phone number, customer subscription or production call routing was created. The Worker upload and binding preservation are confirmed, but the live `/api/demo-requests` route, Admin Console workflow, and browser form fallback still require controlled end-to-end testing.

## Shared public navigation and visible homepage AI assistant — proposed 2026-11-14

- Added a shared public-site header implementation in `site-header.js` and `site-header.css`, loaded by the sitemap's public marketing, legal, blog, insights, challenge, partner and Trust Lab pages.
- The shared header provides consistent Star69AI branding, primary navigation, a More menu, Client Login and Get Started links, plus an accessible responsive menu with Escape/outside-click closing.
- The homepage hero now removes the overlapping assistant speech bubble and the redundant “YOUR AI RECEPTIONIST · ALWAYS ON” and “STAR69AI · MANAGED AI RECEPTIONIST” labels. The assistant image remains beneath the introduction, and the AI Concierge iframe is displayed as a visible, inline chat widget below the image rather than hidden behind a bubble click.
- Changes are isolated on `fix/sitewide-header-visible-hero-assistant-2026-11-14`. They are not live until review and merge.
- Before merging, verify header presence and navigation on every public page at desktop/mobile widths; test all menu links, Client Login, Get Started, active-page states, and the visible homepage chat iframe. Confirm the Worker iframe loads, accepts a chat message, and remains usable on small screens. No Worker or D1 changes are included.


## Global AI receptionist provider directory — proposed 2026-11-14

- Added a public searchable directory at `/directory/` with 83 provider entries across nine markets: United States, Canada, United Kingdom, Ireland, Australia, New Zealand, South Africa, Singapore and India.
- Listings distinguish managed, hybrid, self-service, industry-specific and platform models. Search and filters cover provider, country, service model and billing model.
- Comparison fields include monthly pricing, included calls/minutes where reported, overage rates, setup fees, billing cadence, official provider website and a linked pricing-evidence page.
- Listings with unconfirmed terms use “Confirm” or “Quote required”; no missing price is presented as a verified price. Prices retain the provider's original currency and are not converted.
- Added the directory to the shared public navigation and sitemap. The page includes CollectionPage structured data, a research/pricing disclaimer, comparison guidance, FAQs and a Star69AI demo CTA.
- Research inventory is a first release, not a guarantee of complete worldwide coverage. Some prices and plan details are reported by dated third-party comparisons rather than independently rechecked against each provider's pricing page. Every listing links to the provider's own website and a supporting evidence page; confirm prices, tax, setup and eligibility directly with each vendor before relying on them.
- Branch: `feature/global-managed-ai-receptionist-directory-2026-11-14`. No merge or production publication has occurred. Before merge, validate every provider URL and pricing claim, inspect the directory on desktop/mobile, test all filters and links, and verify sitemap/navigation integration.


## Industry Intelligence Hub — 2026-11-14

- Added `/hub/` as the industry hub landing page, linking dental, plumbing, roofing, HVAC, legal, real estate, cleaning/property services and automotive use cases. Existing roofing, plumbing and HVAC pages remain the canonical industry detail pages.
- Added detailed industry pages at `/industries/dental-ai-receptionist/`, `/industries/legal-ai-receptionist/`, and `/industries/real-estate-ai-receptionist/` with industry-specific intake examples and safety/human-handoff boundaries.
- Added `/learning-center/` with pricing, missed-call, implementation and automation guides plus a browser-only missed-call gross-profit opportunity estimator. Calculator values are not submitted or stored; outputs are illustrative, not forecasts or promised recovery.
- Added `/research/managed-ai-receptionists.html`, a neutral comparison of DIY AI receptionist software, traditional human answering services and agency-built managed AI, including buyer questions about setup, operations, costs, privacy and portability.
- Shared styling is in `intelligence-hub.css`. Shared navigation now features Industry Hub and Learning Center, with Managed AI Research in More. All new public URLs are listed in `sitemap.xml`.
- Changes are on branch `feature/industry-intelligence-hub-2026-11-14`; browser/mobile and live sitemap verification remain pending until preview/live testing.


## Starfleet-inspired typography system — 2026-11-14

- Approved brand typography: Michroma for major H1/H2 display headings; Manrope for body copy and UI; IBM Plex Mono for restrained technical labels and statuses.
- Shared implementation lives in `readability.css`, which is already the final-loaded global readability layer across public, client and admin pages. Keep it last in page heads.
- The intended feel is premium, original starship-command-interface typography. Do not copy Star Trek logos, wordmarks or protected interface artwork.
- Preserve the existing readability standards: 15–17px ordinary copy, accessible contrast, responsive wrapping and comfortable line-height. Avoid applying Michroma to body paragraphs or dense data.
- Typography update branch: `design/star69ai-starfleet-typography-2026-11-14`; PR review required before merging.


## Homepage telephone history learning timeline — proposed 2026-11-14

- Added a textbook-style interactive timeline directly below the shared site header and immediately before the homepage hero/receptionist model.
- The seven chapters trace the telephone from Bell's 1876 patent, manual exchanges, automatic switching, Touch-Tone, mobile voice and internet/cloud telephony to conversational AI.
- Desktop visitors can select any chapter from the timeline; mobile visitors get a compact four-column chapter navigator plus Previous/Next controls. Keyboard arrow navigation, button labels, selected-state announcements and reduced-motion support are included.
- The closing lesson positions AI as the next evolution of the business front desk—not the end of the telephone—and explains listening, intent recognition, approved answers, information capture and human escalation without promising autonomous outcomes.
- Styling is isolated in `phone-evolution.css`; interaction is in `phone-evolution.js`. No Worker, D1, authentication, billing, lead form or existing assistant iframe behavior is changed.
- Branch: `feature/homepage-phone-evolution-textbook-timeline-2026-11-14`. Browser checks at 360px, 768px and 1280px, live visual inspection, keyboard/screen-reader review and GitHub Pages publication remain outstanding. Do not merge without explicit approval.


## First-month offers and prepaid billing — 2026-11-14

- Approved offer structure: `CALLSMART10` gives 10% off the first monthly subscription payment for standard referrals. Discounted partner referrals receive 15% off monthly subscription payments for the first 12 months; using `CALLSMART10` with a discounted partner link produces a 25% total discount on month one, then 15% off months 2–12. Standard partner links apply no partner discount but retain attribution and commission eligibility.
- Prepayment alternatives: six-month recurring Stripe price billed upfront at the approved 25% discount; twelve-month recurring Stripe price billed upfront at the approved 30% discount. These are separate billing intervals and cannot be combined with monthly partner/challenge discounts. The $99 setup fee remains separately invoiced.
- Stripe Worker configuration required before checkout activation: `STRIPE_COUPON_CALLSMART10` (Stripe coupon ID, 10% off, duration `once`), `STRIPE_COUPON_PARTNER15` (15% off, repeating for 12 months), plus plan-specific fixed-amount first-invoice challenge-stack coupons, plus `STRIPE_PRICE_STARTER_6MO`, `STRIPE_PRICE_GROWTH_6MO`, `STRIPE_PRICE_PRO_6MO`, `STRIPE_PRICE_STARTER_12MO`, `STRIPE_PRICE_GROWTH_12MO`, `STRIPE_PRICE_PRO_12MO`. Each six-/twelve-month price must be a recurring Price with `interval=month` and `interval_count=6` or `12`, and the full discounted term amount shown on the pricing page. Keep existing monthly Price IDs unchanged.
- Coupons must be configured in Stripe Dashboard and their IDs added as Cloudflare Worker variables/secrets. No secret values are committed. Do not claim discounts are redeemable until those variables are present and test-mode checkout verifies first invoice discount, renewal at full monthly price, six-/twelve-month renewal, cancellation and webhook commission amount.
- Challenge levels all unlock the same 10% code; difficulty changes points/experience, not discount value. Public pages disclose the 12-month partner discount, first-month combined offer, excluded setup/overage/tax/third-party charges, and separate prepaid terms. Partner link messaging dynamically shows the partner offer when the existing referral cookie is present.
- Partner commissions continue to use eligible subscription invoice amounts actually collected, after any first-month discount; attribution is preserved even when a referred customer uses the challenge code instead of the partner discount.
- Implementation branch: `feature/transparent-promotions-prepaid-partner-discounts-2026-11-14`. GitHub Pages publication and Cloudflare Worker deployment are separate; checkout fails closed when required Stripe price/coupon configuration is missing.


## Partner referral discount choice — implementation branch (2026-11-14)

- Feature branch: `feature/partner-link-discount-choice`; changes are not merged or deployed.
- Partner Center provides two referral links: discounted (`?ref=CODE&offer=discount`) and standard (`?ref=CODE&offer=standard`). Both preserve the 90-day attribution window and are eligible for the same partner commission tiers.
- Discounted link: 15% off monthly subscription payments for the first 12 months. A valid 10% challenge code adds a further first-month discount, for 25% total off month one and 15% off months 2–12. Prepaid billing offers remain separate and cannot be combined with promo codes. Standard link has no partner customer discount, but referral attribution and commission eligibility are preserved.
- Commission tiers are automatic: 20% for 1–4 active referred customers, 25% for 5–14, and 30% for 15+. Commission is calculated on eligible subscription amounts actually received after discounts, excluding taxes, refunds, chargebacks, credits, unpaid invoices, setup fees, phone-number rental, carrier charges, usage overage and third-party pass-throughs. 30-day validation hold; $50 minimum payout; monthly review.
- The Stripe commission base is the invoice line amount excluding tax minus the line's Stripe `discount_amounts`; this produces the eligible subscription amount after discounts and before tax.
- New migration: `cloudflare/migrations/20261114_partner_discount_link_choice.sql`. The existing base migration `cloudflare/migrations/20261111_partner_attribution.sql` must be applied before `20261114_partner_discount_link_choice.sql`; both are required before deploying the updated Trust Lab Worker. Apply them to the existing `avr-trust-lab` D1 database before deploying updated Workers.
- Required Stripe configuration: create a 15% coupon with `duration=repeating` and `duration_in_months=12`, set its ID as `STRIPE_COUPON_PARTNER15`; create plan-specific one-time fixed-amount coupons equal to 10% of the plan's list monthly price (`STRIPE_COUPON_CHALLENGE_STACK_STARTER` = $14.90, `..._GROWTH` = $24.90, `..._PRO` = $39.90); retain the existing 10% challenge-only coupon as `STRIPE_COUPON_CALLSMART10`. The Worker applies the 12-month 15% coupon first and the plan-specific fixed-amount coupon second for a 25% first-month total, then 15% for months 2–12. Confirm this exact sequence and totals in Stripe test mode.
- Deploy `avr-trust-lab-api` and `avr-platform-api` separately after migration and configuration. Test both link types end-to-end, including a standard referral that still credits a commission, a discounted referral, stacked challenge + partner discount, invoice commission base, refund/reversal behavior and the 30-day payout hold. GitHub Pages deployment alone does not deploy Workers or apply D1 migrations.


## Partner offer activation status — 2026-11-14

- Production D1 account/database: Cloudflare account `dff29b577252a9df4b05707a48f85014`, database `avr-trust-lab` (`6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`).
- The base partner-attribution migration `20261111_partner_attribution.sql` was already present in production: `partner_code`, `affiliate_partner_id`, and the partner click/referral/commission tables were verified. Do not rerun its non-idempotent ALTER statements.
- Applied `20261114_partner_discount_link_choice.sql` to production D1. Verified `partner_clicks.offer_mode`, `partner_referrals.offer_mode`, and `avr_customers.affiliate_offer_mode` now exist. Existing rows receive the migration default `standard`.
- Created and verified the following Stripe coupons in the connected STAR69AI.COM **test-mode account only** (all have `livemode=false`): `STAR69AI_PARTNER15_12MO` (15% repeating for 12 months), `STAR69AI_CHALLENGE_STACK_STARTER` ($14.90 once), `STAR69AI_CHALLENGE_STACK_GROWTH` ($24.90 once), and `STAR69AI_CHALLENGE_STACK_PRO` ($39.90 once). Existing test coupons `CALLSMART10` and obsolete `PARTNER5` were left unchanged.
- The connected Stripe account currently exposes test mode only. Do NOT place these test coupon IDs in the production Workers: the live Stripe secret key cannot redeem test-mode coupons. Connect the STAR69AI.COM Stripe account in live mode before creating the four live coupons and setting the Worker coupon variables.
- Production Worker names verified: `avr-platform-api` and `avr-trust-lab-api`. Their current production scripts have not been updated with the feature branch code. No coupon variables were changed, no Worker was deployed, and no GitHub Pages publication/merge was performed because the live coupon IDs are not yet available.
- Resume: connect Stripe live mode; create matching live coupons; configure `STRIPE_COUPON_PARTNER15`, `STRIPE_COUPON_CHALLENGE_STACK_STARTER`, `STRIPE_COUPON_CHALLENGE_STACK_GROWTH`, and `STRIPE_COUPON_CHALLENGE_STACK_PRO` on `avr-platform-api`; verify `STRIPE_COUPON_CALLSMART10` points to the live 10% challenge coupon; test checkout/webhook and commission amounts; then deploy both Workers and merge/publish the website branch.



## Partner offer production deployment update — 2026-11-14

This section supersedes the earlier activation-status notes above where they describe the Stripe connection as test-mode-only, state that production Workers have not been deployed, or describe applying two coupon objects in one Checkout Session.

- PR: [#142](https://github.com/hisjarman/star69ai/pull/142), branch `feature/partner-link-discount-choice`, base `main`.
- Production D1 migration `20261114_partner_discount_link_choice.sql` is applied. The three `offer_mode` columns were queried and verified on the existing `avr-trust-lab` database.
- Stripe STAR69AI.COM exposes both test and live mode. Live and test coupons are configured. Live coupon IDs: `STAR69AI_PARTNER15_12MO` (15% repeating for 12 months), `CALLSMART10` (10% once), `STAR69AI_CHALLENGE_PARTNER_STARTER` ($37.25 once), `STAR69AI_CHALLENGE_PARTNER_GROWTH` ($62.25 once), `STAR69AI_CHALLENGE_PARTNER_PRO` ($99.75 once), and `STAR69AI_PARTNER15_11MO` (15% repeating for 11 additional months).
- Stripe Checkout accepts only one discount object per Session. For a discounted partner link plus the 10% challenge code, checkout applies one plan-specific 25% first-invoice coupon; after `checkout.session.completed`, the platform webhook attaches the 15% repeating coupon for the next 11 invoices. This preserves 25% off month one and 15% off months 2–12. A standard partner link with the challenge code receives only the 10% one-time coupon; a discounted partner link without the challenge code receives the 15%/12-month coupon.
- Live Stripe monthly plan prices were verified against the active Starter ($149), Growth ($249) and Pro ($399) products. Live prepaid recurring prices were created: six-month term prices reflect 25% off six monthly payments; annual term prices reflect 35% off twelve monthly payments; these legacy prepaid Stripe Price IDs are not used by the current public checkout, which charges prepaid terms once through PayPal. Their IDs are stored as Cloudflare Worker secrets, not committed to Git.
- Cloudflare `avr-platform-api` has monthly plan Price IDs and legacy prepaid Price IDs configured as secret bindings; only monthly Price IDs are used by the current checkout. Coupon IDs remain secret bindings. Coupon and price secret values must never be written to repository files.
- Updated `avr-platform-api` and `avr-trust-lab-api` source from this feature branch were uploaded successfully to their existing production Workers. The latest platform deployment was confirmed at 2026-11-15T02:56:28Z; the Trust Lab Worker deployment was confirmed at 2026-11-15T02:52:35Z. D1 bindings and existing Worker settings were preserved by content-only uploads.
- Commission calculation now allowlists the Star69AI plan Price IDs, excludes unrelated subscription items such as metered usage and phone-number rental, subtracts Stripe line discounts, excludes tax, and scales the eligible amount by the portion of the invoice actually paid. The 30-day hold and $50 minimum remain. Administrators retain manual reversal controls for refunds, disputes and accounting corrections; do not describe refund reversal as automatically processed.
- Still required: end-to-end checkout and signed-webhook tests in Stripe test mode, verify renewal discount periods and the 25% + 15% sequence, verify commission ledger entries and manual reversal, and perform browser QA of Partner Center and public pages. GitHub Pages is still awaiting merge of PR #142; do not claim the website has published until the PR is merged and the Pages deployment is verified.


## Receptionist Architect Challenge + Learning Center integration — 2026-11-15

- Current main contains a 45-scenario bank split across Starter, Pro and Expert, but the previous experience sampled only five questions per run and exposed the same first-month coupon after any perfect run.
- Feature branch `feature/learning-linked-receptionist-challenge-2026-11-15` expands each level into a full 15-scenario mastery run (45 total), randomizes order, requires Starter before Pro and Pro before Expert, and stores progress locally for learning continuity only.
- Intended rewards by level: Starter 5% off subscription for the first 12 months; Pro 10% off subscription for the first 12 months; Expert 10% off subscription for the first 12 months plus 50% off the one-time setup fee. Challenge rewards cannot stack with partner discounts or prepaid plans.
- Each answered scenario opens a context-specific lesson in `learning-center/receptionist-architect-curriculum.html`. The curriculum covers triage, knowledge quality, lead intake, scheduling, human handoff, privacy/consent, AI/tool security, conversation design and quality assurance, with implementation checklists and external references.
- IMPORTANT: local browser progress is not proof of eligibility. Do not activate or honor any challenge discount based solely on client-side storage. Server-side challenge attempt/progress verification, one-time customer redemption, Stripe promotion configuration for all three tiers, and end-to-end checkout/webhook tests remain required before advertising challenge rewards as redeemable.
- No Worker, D1 or Stripe changes are made by this frontend/content branch. Keep it unmerged until backend reward verification and browser/accessibility testing are complete.


## Partner-first navigation, private partner economics and technology timeline — 2026-11-15

- Feature branch: `feature/partner-header-private-console-history-timeline-2026-11-15`.
- Shared site header adds a visually prominent **Partner Login** action linking to `/partner-portal/`, while preserving Client Login and Get Started. The mobile navigation also exposes Partner Login.
- Public `/partners/` page no longer publishes commission percentages, tier thresholds, earnings examples, referral-link options or customer discount details. It presents the application and a private Partner Center sign-in path instead.
- Authenticated Partner Center now contains a private program disclosure covering the commission schedule (20% for 1–4 active referrals, 25% for 5–14, 30% for 15+), commission base/exclusions, 90-day intended attribution, validation/payout terms, the 15% subscription discount for 12 months, and non-stacking with AI Challenge or prepaid offers.
- Important setup-fee limitation disclosed inside Partner Center: the approved 50% setup-fee discount is not yet integrated into the separate one-time setup invoice flow. Do not tell partners it is automatically applied until that backend/invoice work is completed and tested. The discounted referral link currently represents the subscription discount only.
- Homepage top area now shows only a compact, seven-stop year timeline immediately below the shared header. Selecting a year opens the corresponding detailed history card in the technology section located after the homepage demo-intake form.
- The historical chapters cover Bell and Watson / Bell Telephone Company (1876), George W. Coy / New Haven District Telephone Company (1878), Almon B. Strowger / automatic switching (1891), Bell Laboratories and Touch-Tone (1963), Martin Cooper / Motorola cellular prototype (1973), VocalTec / early VoIP (1995+), and the evolution from ELIZA and Transformer research to modern conversational voice AI.
- Historical references are linked from the detail cards, including the U.S. patents, National Park Service, Bell System archive, Motorola history, IEEE Spectrum and the original ELIZA paper.
- Static website files only. No Worker, D1, Stripe, Clerk or production configuration was changed. The partner setup-fee discount remains a known backend gap and is clearly disclosed in the private console.
- QA still required before merge: desktop/mobile header layout on representative pages; partner public-page content audit; signed-in/approved and signed-out/unapproved Partner Center views; year-card scroll/accordion behavior; keyboard, reduced-motion and mobile timeline review; HTML and JavaScript validation. Do not merge without explicit user approval.


## Partner offer exclusivity enforcement — 2026-11-15

- In `cloudflare/platform-worker.js`, monthly checkout now rejects `CALLSMART10` when the customer is attributed to a discounted partner link (`partner_discount_cannot_be_combined_with_challenge`). A standard referral can still use the AI Challenge code; a discounted partner referral uses the partner subscription offer instead.
- Removed the old Checkout-completion webhook behavior that attached a partner follow-up coupon after a stacked first-month challenge/partner coupon.
- Prepaid checkout already rejects promo codes and does not apply the monthly partner coupon; prepaid prices remain their own standalone offer.
- The partner setup-fee discount remains unimplemented because setup is invoiced separately; Partner Center warns partners not to promise automatic application until that invoice workflow is updated.
- This is a source change only. It must be deployed to the existing `avr-platform-api` Worker separately from GitHub Pages. Do not claim production enforcement until the Worker deployment and Stripe test-mode checkout/webhook cases are verified.


### Review and static validation — PR #144

- Draft PR: https://github.com/hisjarman/star69ai/pull/144
- Compared against current `main`: branch is 15 commits ahead and 0 behind; GitHub reports the PR mergeable with a clean merge state.
- Static checks completed: JavaScript syntax passed for `site-header.js`, `phone-evolution.js`, `partner-portal/partner-portal.js`, and the ES-module platform Worker after normalizing its `export default` for parsing; modified CSS files have balanced braces.
- Structural checks passed: homepage, public partner page and Partner Center have balanced key HTML tags. The homepage's pre-existing extra closing tags around the hero were corrected.
- Content checks passed: the public partner page no longer contains commission rates, discount percentages, customer offer specifics, plan-level commission examples or referral URL fields. Partner economics and link choices remain within the hidden, authenticated Partner Center dashboard.
- Timeline checks passed: seven top year links match seven detail cards, and the detailed history section appears after the homepage intake form.
- Checkout source check passed: a discounted partner referral cannot use the AI Challenge promo code; the old stacked coupon and follow-up webhook code paths are removed. Prepaid checkout continues to reject promo codes.
- Not yet completed: visual browser QA, live authenticated partner-account verification, Stripe test checkout/webhook tests, Cloudflare Worker deployment, and GitHub Pages publication. PR remains draft and unmerged.


## Real estate lead follow-up insight — 2026-11-15

- Published article: **How Real Estate Agents Can Turn More Property Inquiries Into Qualified Appointments**
- URL/slug: `/insights/real-estate-lead-follow-up-appointments.html`
- Primary SEO keyword: `real estate lead follow-up`
- Industry: real estate operations; practical guidance on inquiry ownership, appointment coordination, respectful follow-up, after-hours call coverage, and lead tracking.
- Article body verified at 756 words; meta description verified at 144 characters.
- Article HTML, Insights index card, sitemap entry, and this handoff update were committed directly to `main` under the user's standing automatic-publication authorization. No branch or pull request was created.


## Sitewide conversion design refresh — 2026-11-16

- Feature branch: `design/full-site-conversion-refresh-2026-11-16`. This is a source-only GitHub Pages website update; it does not change Cloudflare Worker code, D1 data, Stripe, PayPal, Clerk, Retell, Resend, customer records or live billing configuration.
- Added `design-refresh.css` as a scoped, accessible visual layer for the main public conversion journey: homepage, pricing, get-started, how-it-works, managed-service, demos and FAQ.
- Homepage hero now uses its previously empty second column for a clearly labeled illustrative call-flow preview (not represented as a live call or customer result). Added a four-step managed-service explanation: Discover, Configure, Test and Maintain.
- Pricing page now prominently explains the monthly-plan $99 setup fee: SIMIAPP CLOUD sends a separate PayPal invoice only after demo approval; six-/twelve-month prepaid plans waive setup. The detailed competitor comparison is collapsed behind an accessible disclosure so the main plan choices are easier to scan.
- Preserved the competitor comparison's November 6, 2026 pricing-review date. Competitor pricing entries were not independently re-audited in this design-only change; verify provider pricing before relying on the comparison as a current quote.
- Preserved current plan prices, included-minute allowances, overage rates, Minute Vault terms, 75% hard overage cap, prepaid discounts, partner rules, AI Challenge disclosures and checkout links.
- Validation still required: inspect all seven changed pages at desktop and mobile widths, confirm the Pages deployment after merge, verify the homepage demo/video interaction and discovery form, and check the pricing disclosure on a live browser. Do not describe this branch as deployed or merged.


## Admin marketing outreach console — proposed 2026-11-16

- Feature branch: `feature/admin-marketing-outreach-console-2026-11-16`. Adds a **Marketing outreach** tab to the existing Clerk-authenticated Agency Admin at `/admin/`; it does not create a separate login surface.
- Admin can add business prospects with business name, email, contact first name, industry and research notes; select a prospect; edit a subject and plain-text sales email; and manually send one recipient at a time through the existing Resend account/Worker bindings.
- Includes editable starting copy for roofing, plumbing, HVAC and general service businesses. The copy positions Star69AI as a managed, done-for-you receptionist service; it does not claim guaranteed lead recovery or performance results.
- Worker endpoints are admin-authorized for prospect listing/creation and one-at-a-time sending. A D1 ledger stores prospects, sends and one-time unsubscribe-token hashes. Duplicate normalized email addresses are rejected; unsubscribed prospects are suppressed; a prospect cannot be contacted again within seven days; and the Worker caps all marketing sends at 25 per rolling 24 hours.
- Every marketing email includes Star69AI identity, a business mailing address, a visible unsubscribe link, and RFC 8058 one-click unsubscribe headers. Both browser GET and provider one-click POST requests are handled. Unsubscribe state is permanent for that prospect; there is no re-subscribe control in the admin console.
- New D1 migration: `cloudflare/migrations/20261116_admin_marketing_outreach.sql`. Apply it to the existing `avr-trust-lab` D1 database before deploying the Worker. Do not apply it twice unnecessarily; it uses `IF NOT EXISTS` for the new tables/indexes.
- Required Worker configuration before enabling sends: existing `RESEND_API_KEY` and `RESEND_FROM_EMAIL`, plus a verified business mailing address in plain-text binding `BUSINESS_POSTAL_ADDRESS`. The send endpoint deliberately refuses to send if the postal address or Resend sender is missing.
- No marketing email was sent. No prospect/customer data was added. No D1 migration or Cloudflare Worker deployment was performed. This branch is source-only until review, merge approval, D1 migration and Worker deployment. Test with an internal address first, verify Resend delivery and one-click unsubscribe, then begin small, individually reviewed business outreach.
- Compliance guardrails: this is not a bulk blast tool. Only use relevant business contacts with a lawful basis for outreach; use accurate sender/subject details; honor opt-outs; do not use purchased, scraped or guessed personal-address lists. The console enforces a 25-per-day ceiling and seven-day per-prospect cooldown, but the operator remains responsible for applicable CAN-SPAM and other local laws.


## Agency Admin dashboard route repair — 2026-11-16

- Feature branch: `fix/admin-console-missing-api-routes-2026-11-16`. The Agency Admin frontend's initial `overview()` requested four admin API endpoints that were absent from `cloudflare/platform-worker.js`: `/api/admin/addon-orders`, `/api/admin/support-tickets`, `/api/admin/agent-change-requests`, and `/api/admin/demo-requests`. The Worker returned `admin_route_not_found`, causing the dashboard overview Promise to reject and leaving its metrics and related panels in a loading/error state.
- Added authenticated GET handlers for those four endpoints, using existing D1 tables and joining customer business/email context where needed. No billing, customer data, or outbound email behavior changed.
- Worker JavaScript syntax validation passed. End-to-end verification against production D1 and browser login is still required after merge/deployment. The PR must be reviewed and explicitly approved before merge; deploy the updated Worker only after confirming the production D1 schema supports the selected columns.


## THE COCKPIT client dashboard visual integration — 2026-11-16

- Feature branch: `design/client-cockpit-dashboard-2026-11-16`. Applies the premium dark navy / neon green THE COCKPIT visual system to the existing static GitHub Pages client portal at `/client/`; it does not introduce Next.js or a second client application.
- Preserves the current Clerk sign-in/session, authenticated `client/client.js` API calls, Cloudflare Worker routes, D1-backed customer data, Retell call history, support tickets, Stripe billing, PayPal setup/Flex flows, onboarding approvals, Minute Vault, and fixed 75% overage ceiling.
- Adds `cockpit.css` as a scoped final stylesheet override, a branded sidebar header and managed-service card, and a responsive mobile navigation drawer. Existing page panels and data-bound DOM IDs remain in place; no demo billing or call records are inserted.
- Client receptionist settings remain managed/read-only where the existing product policy requires Star69AI staff to configure, test and publish changes. Upgrade and configuration requests remain requests subject to written quote/approval.
- Source-only change. No Worker, D1, Stripe, PayPal, Clerk, Retell, Resend or customer data was changed. GitHub Pages publication and authenticated desktop/mobile browser QA remain pending review/merge.


## THE COCKPIT mobile usability and header refinement — 2026-11-16

- Follow-up feature branch: `fix/cockpit-mobile-header-qa-2026-11-16`, based on the merged THE COCKPIT dashboard.
- Refines the mobile global header into a compact, balanced brand/session/account row and reorganizes the workspace header into a clear two-column layout: navigation control and dashboard identity on the first row, account status and refresh action below.
- Keeps the slide-out navigation and ensures Escape closes it, restores the menu button's expanded state, and returns focus to the menu control.
- Adds contained horizontal scrolling for wide data tables so call history and other tables do not widen the entire phone viewport; improves wrapping for long cell content.
- Raises mobile tap target sizing, protects narrow-screen form controls from overflow, uses 16px form text on small phones to avoid unwanted browser zoom, and adds visible keyboard focus styling.
- Static source checks are required before review. This remains a source change until merged and published; authenticated visual testing at 320px, 360px, 390px and 430px widths is still required.


## THE COCKPIT desktop-site mode and company-heading overflow — 2026-11-16

- Follow-up branch: `fix/cockpit-desktop-mode-and-header-2026-11-16`.
- Detects browsers explicitly requesting a desktop user-agent mode and applies a desktop workspace layout even when the physical screen is narrow. The sidebar remains expanded, the mobile drawer/menu is suppressed, and the desktop workspace remains horizontally scrollable on narrow devices rather than silently reverting to the mobile drawer.
- Stabilizes the workspace identity/header grid so the company name and supporting description can wrap within their column without overlapping the status/refresh controls or overflowing the Cockpit content area.
- Keeps normal mobile user-agent behavior unchanged.
- Source-only pending review and merge. Verify on Android Chrome with Desktop site enabled and disabled, plus a regular desktop browser; no live browser QA or GitHub Pages deployment is claimed.


## Homepage conversion flow and AI assistant — 2026-11-16

- Feature branch: `feature/homepage-conversion-flow-ai-challenge-2026-11-16`.
- Homepage now promotes the Receptionist Architect AI Challenge immediately after the hero, with a dedicated visual feature block and a direct start button; the hero also has a direct challenge CTA. It retains the 45-scenario / three-level description and clearly discloses that challenge achievements are learning progress, not redeemable coupons.
- The custom demo form is moved directly after the managed-service explanation to shorten the conversion path. The telephone-history deep dive is removed from the homepage to keep the page focused on onboarding and marketing; the existing AI Challenge is removed from the generic resource-card grid to avoid duplicate promotion.
- A minimized-by-default floating Star69AI assistant is added to the homepage. It opens the existing `https://star69ai-concierge.hisjarman.workers.dev/` coach in a lazy-loaded iframe, can be minimized with the close control or Escape, and does not load the assistant until a visitor opens it.
- New styles are isolated in `home-conversion-flow.css`; existing global styling, lead form endpoint, pricing, reward restrictions, and application integrations are preserved.
- Validation and publication status must be recorded after static checks and browser review. This branch must be reviewed through a PR; do not merge `main` without approval.


## Homepage example-flow explanation and challenge navigation — 2026-11-16

- Follow-up branch: `fix/homepage-example-flow-challenge-link-2026-11-16`.
- Expanded the homepage hero's illustrative call-flow preview so its left column explains what the managed AI receptionist is doing, why the captured context helps the business, and that Star69AI configures and tests the workflow using rules approved by the client. The right column now gives more specific detail for each listen, qualify and hand-off stage. Responsive layouts stack the explanation and stages on narrower screens.
- Corrected the first/hero **Try the AI Challenge** button to link directly to `./challenge/`. It no longer links to the homepage's `#ai-challenge` section. The separate challenge feature CTA already links directly to the challenge page.
- Source-only change. No Worker, D1, billing, authentication, customer data or live integrations changed. Validate desktop/mobile rendering and challenge navigation before merge and GitHub Pages publication.


## Homepage example flow — full-width horizontal layout — 2026-11-16

- Follow-up correction to the homepage example flow: the prior revision expanded copy only inside a preview card that remained constrained to the right-hand hero column. That did not satisfy the requested left-to-right expansion.
- On desktop, the hero now uses a full-width single-column flow: marketing headline and primary actions first, followed by the example-flow panel spanning the available content width. Inside the panel, the explanation stays on the left and the three workflow stages display horizontally across the right.
- The workflow panel is no longer capped at 510px. Desktop content width is up to 1,440px with responsive side gutters. Tablet/mobile retain stacked layouts.
- Change is source-only on `fix/homepage-example-flow-full-width-2026-11-16`. Validate in a real browser at desktop/tablet/mobile widths and confirm GitHub Pages publication after merge; do not claim live until verified.


## Homepage industry-specific call-flow examples — 2026-11-16

- Feature branch: `feature/homepage-more-call-flows-2026-11-16`.
- Expanded the full-width homepage hero workflow panel with six additional concrete examples for plumbing, HVAC, cleaning, auto service, general contracting and real estate, alongside the existing roofing walkthrough.
- Each example shows a caller scenario, the information the receptionist gathers, and the configured next step. The cards are responsive: three columns on wide screens, two on tablets and one on narrow phones.
- Copy is illustrative and does not promise guaranteed bookings, transfers or outcomes; actual actions depend on the client's approved call-handling rules and integrations.
- Changes are limited to `index.html`, `design-refresh.css` and this handoff. No Worker, D1, billing, authentication, customer data or live integrations changed.
- Static source review is complete; real browser visual QA and GitHub Pages publication remain pending. Submit through a PR and do not merge without explicit approval.


## AI Challenge benefit copy and rainbow demo CTA — 2026-11-16

- Feature branch: `design/challenge-benefits-rainbow-demo-cta-2026-11-16`.
- Removed the homepage line stating challenge reward redemption is not yet enabled and replaced it with the practical visitor benefits: practice real-world call judgment, capture useful details, and learn when to answer, book or hand off.
- Reworded reward disclosures on the homepage and challenge page to remove “not enabled” / “not connected yet” phrasing while remaining accurate: progress is a browser-saved learning achievement and completing a level does not itself apply a subscription discount.
- Updated the homepage “Get My Custom Demo” hero CTA and form submit button to the same purple-to-blue-to-green rainbow spectrum as the AI Challenge CTA, with matching glow and hover treatment.
- Static website changes only. No Worker, D1, Stripe, PayPal, Clerk, Retell, customer data or billing configuration changed. Browser visual QA and GitHub Pages publication remain pending.


## Homepage hero sales-story rethink — 2026-11-16

- Feature branch: `design/homepage-hero-sales-story-2026-11-16`. Rebuilt the homepage first screen around one clear proposition: the business owner stays focused on the job while Star69AI answers and captures incoming customer calls. The new headline is “You’re busy doing the work. We’ll answer the call.”
- Reduced the hero to one dominant rainbow-spectrum **Get My Custom Demo** CTA and one secondary link to the managed-service explanation. Removed the competing AI Challenge and call-comparison buttons from the hero; the AI Challenge remains promoted in its own homepage feature section.
- Replaced the dense right-hand workflow manual and six example cards inside the hero with the existing left-facing receptionist artwork, Earth-at-night visual treatment and a clearly marked illustrative call-summary card. The call summary is explicitly labeled illustrative and is not represented as a live customer result.
- Moved the six industry examples into a separate responsive section after the hero so they remain available without overwhelming the first screen. Preserved pricing/demo disclosure and the existing custom-demo anchor.
- Added `homepage-hero-rethought.css` as a final stylesheet override. This is a static GitHub Pages change only; no Worker, D1, Stripe, PayPal, Clerk, Retell, Resend, customer data or billing behavior changed.
- Static structure and responsive CSS review are required before merge. Verify desktop and mobile layout, image crop, CTA destination, challenge section and demo form in a real browser after Pages publishes. This branch is not merged or confirmed live.

- Follow-through source checks: all nine new HTML IDs are present and unique; the appended CSS braces are balanced and responsive breakpoints are present; the UI reuses existing dashboard and call-email-settings endpoints. A fresh JavaScript syntax-parser run after the follow-through edits is still required; earlier syntax checks predate these edits.


## Pricing-page AI Challenge CTA — 2026-11-16

- Feature branch: `feature/pricing-ai-challenge-cta-2026-11-16`, created from current `main`.
- Added a clearly labelled “Take the AI Challenge” button directly inside the existing Receptionist Architect / Challenge Rewards section on `pricing.html`, linking to the existing `./challenge/` page.
- Added one short explanatory sentence describing the practical value of trying the challenge. Preserved the existing reward percentages, eligibility/stacking terms and explicit disclosure that secure account-based reward redemption is not yet enabled.
- No challenge logic, scoring, reward redemption, checkout, billing, Worker, D1 or customer data changed. Review via PR; do not merge `main` without explicit user approval.


## Industry Hub and shared navigation refinement — 2026-11-16

- Feature branch: `design/industry-hub-clean-global-header-2026-11-16`, created from current `main`.
- Refined the existing shared header used across public pages rather than adding a Hub-only header. Reduced the visible desktop navigation to Home, How it works, Industry Hub and Pricing, with a consolidated Explore menu for the existing secondary destinations.
- Kept Partner Login, Client Login and Get Started available. On mobile, Client Login remains in the compact header while Partner Login and Get Started are inside the expandable navigation; all existing destinations remain reachable.
- Replaced the accumulated/duplicated header CSS append blocks with one consolidated responsive stylesheet. Updated spacing, logo sizing, typography, glass-dark surface, subtle blue divider, consistent button hierarchy, dropdown layout, focus/keyboard behavior and reduced-motion handling.
- Simplified the existing header installer without changing its shared injection approach. Improved current-page highlighting, including opening Explore when the active page is one of its destinations; Escape closes the mobile menu and returns focus to its toggle.
- Preserved all existing navigation URLs and the existing single shared header architecture. No page content, Worker, D1, billing, authentication, Retell, customer data or production configuration changed.
- Static checks: JavaScript syntax, CSS brace balance, required primary/login/CTA destinations and retained secondary destinations. Real browser visual QA at desktop/mobile widths and GitHub Pages publication remain to be verified.
- Review through PR; do not merge `main` without explicit user approval.


## Founder portrait and career timeline — 2026-11-16

- Feature branch: `content/founder-photo-and-career-timeline-2026-11-16`, created from current `main`.
- Updated the existing About the Founder page portrait to use the requested existing asset `assets/founder-logo-full.webp.webp`.
- Added a factual career timeline based on Solomon Jarman's supplied résumé: U.S. Air Force communications/systems work (2001–2005), Unisys/DFAS workstation deployment (300 workstations in two weeks), URS/U.S. Army project support (approximately 800 users, 500 desktops and 30 servers in a 24/7 environment), Air Force Reserve air transportation service (2008–2011), Bureau of Land Management systems administration (2011–2012), and education/continued IT studies through 2020.
- Added a responsive, page-scoped timeline stylesheet. The timeline uses the approved dark Star69AI surface, readable light text and neon-green/blue accents. The shared `readability.css` remains last in the page stylesheet order.
- No backend, Worker, D1, billing, authentication, customer data or integrations changed.
- Source review confirms the requested portrait asset exists in the repository and the existing founder page is reused. Browser visual QA at 360px, 768px and 1280px and GitHub Pages publication remain unverified.
- Review through a PR; do not merge `main` without the user's explicit approval.


## Sitewide Star69AI logo and favicon integration — 2026-11-16

- Feature branch: `branding/sitewide-logo-favicon-2026-11-16`, created from the current uploaded-asset commit on `main` (74ef5ea9e21dd122a195efad7de89c5511bec275).
- Promoted the user-uploaded transparent `assets/star69ai-logo-transparent.webp` to the canonical full wordmark in the shared public header, home/about/pricing footers, client portal, agency admin, partner center, partner admin and Trust Lab/newsletter admin headers.
- Replaced the old headset-style favicon SVG with a matching Star69AI cosmic-star/orbit symbol and added the supplied 48px, 192px and 512px PNG favicon declarations plus Apple touch icons to primary pages and private consoles.
- Preserved existing routes, navigation, authentication, Worker/D1 behavior, billing, customer data and production configuration. No backend changes.
- Assets were already uploaded by the user to `main` and are reused without re-encoding. This branch is source-only; browser visual QA, Pages publication and cache refresh remain unverified. Review via PR; do not merge `main` without explicit user approval.


## Admin Marketing console — runtime error and missing research import — 2026-11-17

- Production D1 database `avr-trust-lab` contains the three Marketing tables (`avr_marketing_prospects`, `avr_marketing_sends`, `avr_marketing_unsubscribe_tokens`); a read-only production query confirmed `avr_marketing_prospects` has **0 rows**. The November 16 research batch was never imported, so the Admin UI cannot display it. The existing prospects GET endpoint correctly reads only that D1 table.
- Root cause of the Worker `business is not defined` runtime error: an orphaned duplicate validation statement referencing block-scoped `business` and `email` variables was left immediately after the `GET /api/admin/customers` route. It executes for otherwise-unmatched admin paths and throws a ReferenceError. The variables belong only to the POST customer-creation handler. Remove the orphan statement; keep validation in its owning handler.
- This repair is isolated on `fix/admin-business-reference-marketing-2026-11-17`; no production Worker deployment or main merge is performed from this branch.
- Retrieved prior research context identifies one fully surfaced prospect record: DiSalvo Roofing, Las Vegas, NV, public email `info@disalvoroofing.com`, phone 725-205-3113. The rest of the earlier report is truncated in conversation retrieval; do not invent missing records, sources or personalized drafts. User's standing instruction remains: verify each business, website, location, industry, public email and source; never guess, automatically add prospects, or send emails. Prepare records for review before import.
- Marketing emails remain one-at-a-time, individually reviewed and manually sent only after explicit admin action. No emails were sent and no prospect records were inserted during this repair.


## Admin marketing send confirmation popup removal — 2026-11-17

- Feature branch: `fix/admin-marketing-send-no-confirmation-2026-11-17`, created from current `main`.
- Removed the blocking `window.confirm()` prompt from the Admin Marketing compose form. Clicking the reviewed Send button now proceeds directly to the existing authenticated Worker send request.
- Preserved the in-flight disabled button state, `Sending…` feedback, success/error notices, individual prospect selection, explicit follow-up flag, unsubscribe handling, seven-day cooldown, 25-send rolling 24-hour cap, and server-side send eligibility checks.
- No email was sent during this source change. No production deployment or merge was performed; review through PR before merging and deploying.


## Marketing email footer founder identity — 2026-11-17

- Feature branch: `fix/marketing-founder-footer-identity-2026-11-17`, created from current `main` after reading this handoff and inspecting the current Worker marketing-send footer and the existing About the Founder page.
- Replaces the footer's standalone `Star69AI` identity with **Solomon Jarman · Founder & Operator**, linked to the existing canonical page `https://star69ai.com/about.html`, in both HTML and plain-text marketing emails.
- Keeps the Advertisement disclosure, prominent unsubscribe link, phone number, protected postal address, website/brand context in the destination URL, and List-Unsubscribe / one-click headers. No unsubscribe logic, sending rules, prospect records or email delivery behavior changed.
- Source-only change. No emails sent. Review through PR; do not merge `main` or deploy the Worker without the user's separate explicit approval.


## Marketing email duplicate signature cleanup — 2026-11-17

- Feature branch: `fix/marketing-founder-signoff-cleanup-2026-11-17`.
- Removed the generic `Best, Star69AI` and standalone website sign-off from both initial and follow-up outreach templates. The marketing send footer already supplies Solomon Jarman · Founder & Operator linked to the About page, plus phone and postal contact details.
- Added a marketing-only HTML email wrapper without the duplicate bottom logo/tagline block. The shared `brandEmail` wrapper remains unchanged for transactional and other non-marketing messages.
- Preserved the Advertisement disclosure, clearly visible unsubscribe link, founder identity, contact details, unsubscribe URL, and List-Unsubscribe / one-click headers.
- No emails sent; no prospect/customer records, unsubscribe states, sending rules or production bindings changed. Source changes are pending PR review; do not merge or deploy without separate explicit user approval.


## Sticky navigation yin-yang identity mark — 2026-11-17

- Feature branch: `branding/sticky-menu-yin-yang-mark-2026-11-17`, created from the sitewide logo/hero merge commit `07711d29e390f629f5d328d25f68544fb815eb35`.
- Added a compact, flat vector yin-yang SVG mark beside the MISSION CONTROL label in the shared sticky/navigation menu, using the site's dark navy and off-white identity.
- Styled the mark responsively for desktop and mobile; it is inline SVG, so it does not add another asset request or depend on an external icon service.
- Navigation destinations, menu behavior, accessibility labels, login links, and backend behavior are unchanged.
- Source-only change pending PR review; no merge or production deployment performed.


## Marketing prospect research drafts and email hero banner — 2026-11-17

- Working branch: `feature/marketing-prospect-drafts-hero-banner-2026-11-17`, based on the latest verified `main` commit `e32c55c7c13fd5aa767773539ab4e1ecc314c273`.
- Confirmed the existing enabled weekday automation **Research 25 Star69AI sales prospects** already researches 25 prospects, verifies public business details/emails, drafts unique initial emails, and imports records into `avr_marketing_prospects`. The issue was that `admin/admin.js` ignored the stored research/draft in `notes` and replaced it with two generic templates.
- Updated the existing automation prompt (without changing its Monday–Friday schedule) to store each imported prospect's research and complete individualized draft as compact JSON using schema `star69ai-prospect-v1`, with source URLs, observation, unique subject/body and `draftStatus: needs_review`. The task remains research/drafting/import only and must never send emails.
- Proposed Marketing console changes read that structured record and prefill the composer with its saved subject/body; they also show the research observation, verified website and source links. Removed automatic insertion of the generic roofing/general email templates. Follow-ups deliberately start blank so the original email is not recycled as a generic follow-up. The composer also parses the existing legacy notes format (`Batch`, `Source`, `Area`, `Why`, `Subject`, `Body`) so previously imported custom drafts are not lost while the next automation run transitions to structured JSON.
- Expanded the prospect notes input and authenticated Worker creation route limit to 12,000 characters so structured research and the complete email draft can be retained without truncation.
- Updated the marketing-only Resend HTML wrapper to display `https://star69ai.com/assets/image_hero.webp` as a responsive, clickable email header linking to the homepage. Transactional `brandEmail` wrapper is unchanged. Existing Advertisement disclosure, founder identity, mailing address, phone, unsubscribe URL and one-click unsubscribe headers are preserved.
- No email was sent, no prospect or customer records were changed, no D1 migration was added, and no Cloudflare Worker deployment was performed. The automation prompt update is saved; its next scheduled run is expected to use the structured notes format. Existing records with unstructured notes will not be overwritten and will show that no structured draft is available.
- Required validation: JS syntax checks; inspect generated email wrapper markup; verify admin source parses structured JSON and displays source links; confirm body-size and notes limits; run representative test records through UI; test an email preview in a mail client; review PR before merging. Worker deployment is a separate step after merge and must be verified independently. No merge or deployment without explicit approval.


## Official Star69AI brand language standard — 2026-11-17

- Added `docs/STAR69AI_BRAND_LANGUAGE_GUIDE.md` as the canonical terminology and voice reference for the public website, client workspace, internal Command Center, marketing/transactional email, automated campaigns, blog/social content, partner communications and support.
- Standardizes the Star69AI identity as **Star69AI — Communications, Evolved.** with a premium, confident, futuristic-but-human voice and the managed, done-for-you AI receptionist proposition.
- Official vocabulary: **The Crew**, **Client Care / Crew Support**, **Mission Control** (client dashboard), **Command Center** (internal admin), **Navigator** (AI assistant only), **Client Workspace**, **Open Channel**, **Initiate Contact**, **Mission Briefing**, **Systems Online**, **Mission Parameters**, **Diagnostics**, **Mission Status**, **Mission Report** (secondary label for call summary), and **Alliance Program / Alliance Member**.
- Added strict clarity rules: branded terminology must not obscure meaning; use plain language for pricing, billing, contracts, privacy, consent, recordings, security, opt-outs, support instructions and system errors. “Systems Online” is reserved for verified completion. “Navigator” must not be confused with the AI receptionist product.
- Updated README and the design/content standards to link to the official guide.
- Marketing email safeguards remain unchanged: Advertisement disclosure, founder signature, business contact details, unsubscribe link/headers, individual manual approval, cooldowns and send limits. No emails were sent. No Worker, D1, billing, authentication, customer or prospect data changed.
- Follow-up brand-language instructions were applied to the existing active prospect-research, blog-publication and weekly cartoon-episode automations without changing their schedules or publishing/sending permissions.

- Applied the vocabulary in the existing customer-facing client portal: the dashboard overview is now **Mission Control**, the support destination is **Crew Support**, the onboarding checklist is **Mission Briefing**, and Star69AI-operated “our team” references now say **our Crew**. The client business's own team/member/distribution-list references remain plain “team” so they are not confused with Star69AI personnel. Replaced “AI teammate” with “AI receptionist” to keep the product distinction clear.
- Rebranded the internal admin landing identity as **Command Center** and updated its document title and logo alt text to the official **Communications, Evolved.** tagline.
- Updated the existing demo/discovery acknowledgement email copy in `cloudflare/platform-worker.js` to refer to **our Crew** and use the official **Communications, Evolved.** sign-off. This is a source change only; the Cloudflare Worker has not been deployed. Existing transactional email remains transactional and does not gain an Advertisement disclosure.
- Updated the three active Star69AI content automations—**Research 25 Star69AI sales prospects**, **Publish Star69AI blog articles**, and **Create the weekly Saved by the AI Receptionist episode**—with the official brand-language rules. Their schedules, publication permissions, research/import behavior, and email-send restrictions were preserved. No marketing emails were sent and no articles/episodes were published by this terminology update.
- Documentation changes only in this branch. No merge or deployment performed. Review via PR; do not merge `main` without explicit user approval.


## Permanent lock for the approved cinematic public header — 2026-11-17

- Owner explicitly requested that the approved cinematic header/navigation design never change as part of future work.
- The frozen baseline is the PR #244 restoration of the design approved in PR #215, with PR #243 compact footer refinements retained.
- Added `project-context/STAR69AI_HEADER_DESIGN_LOCK.md` documenting the frozen visual/functional contract, protected elements, and the requirement for a separate explicit owner request before any future redesign.
- Added `.github/workflows/protect-approved-header.yml`. It checks the exact Git blob IDs of `site-header.js` and `site-header.css` on pull requests and pushes to `main`; any source change fails the check until the owner explicitly authorizes a design revision and the lock is deliberately updated.
- Pinned baseline: `site-header.js` blob `2e5b4984936f4c0cfb84ec4dd79207ae755e65d4`; `site-header.css` blob `5ea0add134838665ef019e63e7c59c00480bd611`.
- The lock protects the shared header/menu and footer stylesheet. It does not block unrelated page, content, backend or portal work, but other CSS must not override the frozen presentation.
- No existing site header, CSS, Worker, D1, authentication, billing, Retell, Stripe, PayPal, Resend, customer or prospect data was changed in this protection branch.
- Review and merge this protection as a pull request. Until merged, the guard is not active on `main`.


## Homepage-only hero, Web 3.0 client Mission Control and footer logo scale — 2026-11-17

- Feature branch: `design/homepage-hero-client-web3-mission-control-2026-11-17`, created from current `main` after PR #244 and PR #245 were merged.
- Public header: the full-width `/assets/image_hero.webp` cover is now displayed only on `/` and `/index.html`. Other public pages retain the 18-link cinematic Mission Control menu and utility links inside a compact 76px desktop / 66px mobile dark-blue header, without the hero image or cover tagline strip.
- Client dashboard: removed the homepage hero artwork from its top identity header. The client workspace now uses a compact navy glass-effect identity bar, deep-space ambient glow and subtle grid, electric purple `#F461FE`, electric blue `#43B4FE`, neon green `#34FD78`, illuminated navigation states, glass-like cards, and restrained reduced-motion-aware effects. Updated browser theme color.
- Footer: increased the canonical footer wordmark container/image to 320px desktop and 280px mobile while retaining natural image proportions and the dark footer.
- Updated `project-context/STAR69AI_HEADER_DESIGN_LOCK.md` and `.github/workflows/protect-approved-header.yml` because the explicit owner request intentionally revises the previously frozen header design. New protected Git blob IDs are recorded in both the lock and workflow.
- No authentication, Worker, D1, billing, call data, customer/prospect records or email behavior changed. No merge or deployment performed.
- Validation performed: confirmed the branch is based on current main; confirmed homepage route detection, interior hero-art hiding, dashboard navy header override, all three approved accent colors, footer sizing overrides, and synchronized design-lock/workflow blob IDs. Automated browser visual QA, responsive screenshot review, GitHub Actions check, PR review/merge and Pages deployment remain outstanding.

## Star69AI Secret Mission Easter egg — 2026-11-18

- Feature branch: `feature/secret-mission-easter-egg-2026-11-18`, based on current `main` after reading this handoff and inspecting the homepage, How It Works, Industries, Pricing, Demos and the shared header installer.
- Adds an optional five-signal treasure hunt across the homepage, How It Works, Industries, Pricing and Demos. Each page has one subtle spacecraft signal marker; collecting a fragment reveals the next riddle and destination.
- Adds a cinematic star-map dialog, progress tracker, resume control, and a non-monetary Star Navigator achievement. The map launcher appears after the visitor starts.
- Progress is stored only in the visitor's browser localStorage. No accounts, emails, analytics events, server calls, customer records, discounts, checkout, billing or backend changes are introduced.
- Uses new root-level `secret-mission.js` and `secret-mission.css`; only adds stylesheet/script references to the five participating public pages. Does not modify protected `site-header.js`, `site-header.css`, the header design lock, client dashboard or existing AI Challenge.
- Source validation: JavaScript parses successfully; all five pages reference both assets; CSS braces are balanced. Browser visual QA, touch-device testing and GitHub Pages deployment remain unverified.
- Review through PR. Do not merge `main` without explicit user approval.


## Receptionist Intelligence deployment and prompt optimization workbench — 2026-11-18

- PR #256 merged to main at `8ab19d3d59670f962bd4fc980af0c405fa0f8619`.
- Applied and verified production D1 migration `avr_call_intelligence` in database `avr-trust-lab`.
- Deployed Worker `avr-platform-api` from merged main source via Cloudflare API. Added native Workers AI binding `AI` while preserving existing plain-text, secret-text and D1 bindings. New deployment version `0f02d042-63ac-4be3-bc58-0f56c2b3a93c`, deployment `c18492c7-1673-4615-b4a6-6c1626d9d97b`, 100% traffic. GitHub Pages publication and real Retell webhook analysis still need live verification; direct site URL fetch was not available during this session.
- Started branch `feature/agent-prompt-optimization-workbench-2026-11-18` for call-linked prompt proposal generation with Cloudflare Workers AI, offline scenario simulation, admin approval before publishing a new Retell agent version, stale-base protection, and rollback by publishing the stored previous prompt as a new Retell version.
- Next phase remains source-only until reviewed, merged, D1 migration applied and Worker/site deployed. The scenario simulation is model-based QA, not a live Retell call or guaranteed behavior. Conversation Flow agents remain out of scope for this prompt-only workflow.


## Transactional email branding and discovery confirmation — 2026-11-18

- Working branch: `email/transactional-confirmation-branding-2026-11-18`, created from current `main` after reviewing the handoff and current Worker email implementation.
- Reworked the shared transactional `brandEmail` wrapper to use the canonical `/assets/main_logo.webp` wordmark, a dark Star69AI header/footer, approved neon-green accent, and a consistent **Solomon Jarman — Founder & Operator** signature with website and support email.
- Rewrote the discovery/demo acknowledgement in both HTML and plain text. It addresses the submitted contact by name, identifies the business, explains the Crew review/custom-demo next step, and clearly states that a demo request does not assign a production number, activate routing, or start a paid subscription.
- Preserved the existing Resend sender configuration, idempotency key, discovery-versus-quick-request distinction, and the quick-request link to the full discovery form. The shared wrapper also standardizes the signature on other transactional messages that use `brandEmail`; marketing-specific disclosure/unsubscribe content remains in its existing body.
- Source assertions passed for the canonical logo, founder signature, personalized greeting, discovery copy, approval boundary, and existing idempotency key. No email was sent, no customer/prospect records were changed, and no Worker deployment or merge to `main` was performed.
- Before merge/deployment, run the platform Worker syntax and regression checks, inspect the PR diff for email-client-safe HTML, and verify delivery using a controlled test recipient. Do not merge `main` without the founder's explicit approval.


## Intelligence-first homepage hero — 2026-11-18

- Working branch: `conversion/intelligence-first-homepage-hero-2026-11-18`, based on current `main` after reading this handoff and inspecting the homepage, hero stylesheet, and Receptionist Intelligence workbench notes.
- Reframes the homepage hero around Star69AI's differentiator: call analysis that turns conversations into useful business insights and reviewed improvement recommendations. The AI receptionist portrait no longer occupies the hero's primary visual column; it is replaced by a premium call-intelligence dashboard illustration.
- The visual demonstrates an illustrative roofing inquiry, caller intent, urgency, a recurring after-hours question, and a proposed answer/escalation improvement. It is explicitly labeled illustrative. The copy states that the Crew reviews proposed changes before they reach a live receptionist, matching the existing approval-gated prompt optimization design.
- Updates the headline, subhead, process stamp and benefit proof points to lead with business intelligence and managed ongoing improvement. Preserves the primary custom-demo CTA, pricing/activation disclosure, cinematic background, existing header/menu, and all other homepage sections.
- Adds isolated `intelligence-hero.css`; does not modify the protected `site-header.js` or `site-header.css`, Worker, D1, billing, auth, Retell, email, or customer/prospect data.
- Source checks: replaced the exact portrait markup, verified the AI portrait asset is no longer referenced in the homepage hero, confirmed the intelligence dashboard and review-required disclaimer are present, and checked CSS brace balance. Browser screenshot/visual QA at desktop, tablet and mobile widths plus GitHub Pages deployment remain outstanding. This is source-only until reviewed and merged; do not merge without the founder's explicit approval.

## Cinematic StarGate-inspired client Mission Control — 2026-11-18

- Working branch: `design/cinematic-stargate-client-mission-control-2026-11-18`, created from current `main` after reviewing this handoff, the protected public cinematic menu, and the existing client portal markup/styles.
- Added an isolated `client/mission-control-cinematic.css` presentation layer and loaded it after the existing client portal styles. It brings the client workspace closer to the public Mission Control menu: deep-space starfield and grid atmosphere, layered navy command-deck panels, blue/purple illuminated navigation, restrained neon-green live indicators, HUD/radar geometry in the workspace banner, and subtle signal effects.
- Renamed the sidebar identity from “The Cockpit” to the official “Mission Control.” Preserved existing client portal navigation, responsive drawer, authentication, API/data bindings, call activity, Receptionist Intelligence, billing, support and knowledge-center workflows.
- The visual direction is original Star69AI styling inspired by cinematic space-exploration interfaces; it does not use Star Trek or Stargate logos, characters, or copied screen assets.
- The approved public header/menu files `site-header.js` and `site-header.css` were not changed. No Worker, D1, authentication, billing, Retell, customer data or production configuration changed.
- Source checks: verified the new stylesheet is linked after the existing client styles, the workspace label is updated, and the new CSS has balanced braces. Browser visual QA at desktop/tablet/mobile widths and GitHub Pages deployment remain unverified. Review via PR; do not merge `main` without the founder's explicit approval.


## Cinematic checkout page refresh — 2026-11-18

- Working branch: `design/modern-cinematic-checkout-2026-11-18`, based on current `main` after reviewing this handoff, the existing checkout page and its JavaScript contract, the canonical public Mission Control header, and the public checkout Worker validation.
- Replaced the checkout page's legacy standalone top bar with the shared cinematic Star69AI navigation and added a new responsive deep-space checkout visual layer: mission-style hero, orbital identity motif, restrained neon accents, readable dark form controls, clearer plan summary, and stronger action styling.
- Preserved the existing `paid-checkout-form` element, every JavaScript-referenced field ID, form field names, promo-code prefill, `checkout.js` submit/capture/resume logic, and all checkout API/payment behavior. No Worker, D1, Stripe, PayPal, Retell, authentication, or customer data was changed.
- Preserved the November `3FORFREE` promo handoff. The current Worker accepts it only for monthly plans during 2026-11-01 through 2026-11-30 and requires a configured Stripe coupon that is valid, 100% off, and one-time. The production secret/configuration was not inspected, so redemption readiness is not confirmed.
- Static validation: shared header and new stylesheet are linked; legacy top bar removed; checkout form and JavaScript preserved; all IDs queried by `checkout.js` are present; promo field retained; CSS brace balance is zero.
- Not yet performed: browser visual QA at mobile/tablet/desktop widths, live form submission, real Stripe/PayPal checkout, or GitHub Pages deployment. Do not claim the page is live until the PR is reviewed/merged and the Pages deployment succeeds. No production billing or customer data was changed.


## Call Shield audience documentation — 2026-11-18

- Added a customer-facing Call Shield guide at `docs/knowledge-base/CALL_SHIELD_CLIENT_GUIDE.md`, covering presets, bounded client controls, repeat-caller behavior, cooldowns, duration caps, privacy, limitations and troubleshooting.
- Added an internal administrator operations manual at `docs/knowledge-base/CALL_SHIELD_ADMIN_MANUAL.md`, covering daily operations, Crew overrides, permanent-block review, incident response, security and the remaining release QA checklist.
- Added the public Learning Center page at `learning-center/call-shield.html` with product explanation, client controls, safeguards, limitations and FAQs.
- Linked the guides from the knowledge-base index and repository README. This branch is documentation/content only: no Worker, D1, Retell, billing, authentication, client settings or customer data changed.
- The guides explicitly preserve the current evidence boundary: PR #274 and Worker/D1 deployment are recorded as merged/deployed, while authenticated browser tests, live Retell inbound-call tests and GitHub Pages publication verification remain outstanding. Do not claim those tests passed until performed.
- Working branch: `docs/call-shield-knowledge-guides-2026-11-18`. Review through PR; do not merge to `main` without the founder's explicit approval.


## Client-owned OAuth authorization requirements — 2026-11-18

- Revised Integrations Hub PR #276 to state that clients authorize their own provider account through the provider's official consent screen; Mission Control must never collect provider passwords, API keys or tokens.
- Added `docs/INTEGRATIONS_OAUTH_SECURITY_ARCHITECTURE.md` as the required security/release contract: single-use tenant-bound OAuth state, PKCE where supported, server-side code exchange, application-layer token encryption with Worker secrets, strict tenant ownership, least-privilege scopes, read-only default, audit/revoke/disconnect, minimal per-call data access and provider-by-provider rollout gates.
- The existing PR remains a request catalog only. It does not implement OAuth or claim any provider is connected. Retell-native OAuth must not be used until independent per-client authorization ownership and revocation are proven; otherwise Star69AI Worker must broker provider access and expose narrowly scoped custom functions.
- No Worker routes, D1 migrations, OAuth app credentials, provider tokens, Retell settings, customer records, production secrets or deployment configuration changed. No merge or deployment performed.
- Before implementing live OAuth, select one provider, verify its official endpoints/scopes/review requirements and confirm required Star69AI OAuth app credentials are available as Worker secrets. Test two-tenant isolation, connect/refresh/revoke/disconnect, least privilege and call-time data minimization. Browser QA and signed-in end-to-end tests for PR #276 remain outstanding.


## Homepage and public capabilities hero alignment — 2026-11-18

- Working branch: `feature/homepage-capabilities-hero-alignment-2026-11-18`, created from current `main` after reading this handoff and inspecting the homepage and public capabilities page.
- Replaced the homepage hero's call-intelligence illustration panel and its Earth/glow decoration with the same 12-item capability showcase used on the public Capabilities page: 24/7 answering, bookings/reservations, customer recognition, lead qualification, missed-call recovery, SMS/notifications, smart routing, business integrations, Call Shield, multilingual voice, payment workflows and call analytics.
- Each tile links to the detailed capability library. The left-side intelligence-led headline, custom-demo CTA, pricing disclosure and managed-service message remain intact.
- Added a responsive homepage-only style layer in `intelligence-hero.css`; the shared public header, footer, other homepage sections and the separate capabilities page remain untouched.
- Capability wording remains qualified: connections and actions depend on supported providers, client authorization, plan, configuration and testing. No new integrations or backend functionality are claimed.
- Source-level checks performed in this change: exact old illustration markup removed from homepage hero; 12 capability tiles and detailed-page links present; responsive 3-column/2-column breakpoints and focus-visible styling included; reduced-motion behavior retained. Browser screenshots/visual QA and live GitHub Pages verification remain to be performed.
- Source-only change. No Worker, D1, Retell, billing, authentication, customer/prospect records or production configuration changed. Review through PR; do not merge `main` without the founder's explicit approval.


## Owner-approved grouped public navigation — 2026-11-18

- Working branch: `feature/group-public-navigation-menu-2026-11-18`, created from current `main` after reading the project handoff, the frozen header design lock and the live shared header implementation.
- Grouped all 19 existing public destinations into five visitor-intent sections: **Explore** (Home, How it works, What it can do, Industry Hub, Industry overview, Provider directory); **See It in Action** (Demos, AI Challenge, AI Trust Lab); **Learn & Support** (Learning Center, Stories, FAQ, Managed AI research); **Company & Plans** (About Star69AI, Managed service, Pricing, Partner program); **Policies** (Privacy, Terms).
- Preserved all 19 destination labels/routes, active-page highlighting, inert-while-closed behavior, Escape/outside-click close, MENU/CLOSE interaction, and the separate Partner Login, Client Console and Initiate Contact utility strip.
- Added responsive grouped cards: three columns on wide screens, two on tablet, one on mobile; links inside each group use a two-column layout. Existing keyboard focus-visible styling and reduced-motion behavior are retained.
- Updated `STAR69AI_HEADER_DESIGN_LOCK.md` and the protection workflow's pinned Git blob IDs because the owner explicitly requested a navigation organization change. New approved source blobs: JS `6664131e13969a38938c84657db4ec4b9a4df636`, CSS `34a920b0f858198d33efc8a2174f21008cd2abc9`.
- Source checks: 5 groups; 19 destinations; no routes removed; CSS braces balanced; responsive group breakpoints present. Browser screenshot/interaction QA at desktop, tablet and mobile remains outstanding.
- No Worker, D1, Retell, billing, authentication, customer/prospect records or production configuration changed. Source-only PR; no merge until explicit owner approval.


## Homepage conversion focus and optional expansion — 2026-11-18 — REVIEW REQUIRED

- Working branch: `conversion/homepage-focus-expand-newsletter-last-2026-11-18`, based on current `main`.
- Kept the homepage hero, capability showcase, interactive call-rescue simulator, Call Shield / Receptionist Intelligence selling points, and industry proof visible by default.
- Grouped the remaining lower-priority homepage material (AI Challenge, how it works, managed-service explanation, demo/discovery content, comparison and safeguards, industry example, dashboard/language previews, and exploration links) inside a native accessible `<details>` disclosure. Visitors can choose **Show more** or **Show less**; the content remains in the HTML rather than being deleted.
- Added a homepage-only visual treatment for the disclosure. No other public page uses this collapsed layout.
- Moved the weekly story newsletter subscription section to the final content position immediately before the homepage footer.
- Added hash-navigation handling so a direct link to a section inside the collapsed region opens the disclosure before navigation.
- Preserved existing newsletter form fields and `data-story-subscribe` hook, existing forms, CTA destinations, scripts, and backend behavior. No Worker, D1, Retell, billing, authentication, customer/prospect data or production configuration changed.
- Static verification required: ensure exactly one newsletter subscription section remains and is last before the footer; verify the disclosure begins after the initial selling-point sections and closes before newsletter; check stylesheet link and hash-reveal script; run HTML/JS/CSS syntax and link/ID checks. Browser visual QA at desktop/tablet/mobile and GitHub Pages publication remain outstanding.
- Source-only PR review required. Do not merge to `main` without explicit founder approval.

## Capabilities card text overflow correction — 2026-11-18 — REVIEW REQUIRED

- Working branch: `fix/capabilities-card-text-overflow-2026-11-18`.
- Added explicit min/max-width and box-sizing constraints to capability card grid items, plus safe wrapping and hyphenation for card tags, headings and descriptions. Mobile cards remain a single full-width column.
- Scoped to `capabilities.css`; no copy, navigation, integrations, Worker, D1, Retell, billing, auth or customer data changed.
- Source-level checks and browser visual QA at 360px, 768px and 1280px remain required before merge. Do not merge without the founder's explicit approval.


## Spaceship cursor reliability and brand personality — 2026-11-18

- Working branch: `fix/spaceship-cursor-and-brand-personality-2026-11-18`, based on the current `main`.
- Reworked `assets/cursor-follower.js` so the spaceship pointer activates only after the cursor image loads; if the image fails, the native browser cursor remains available. The follower is reparented into the currently open native dialog/popover so it renders inside the browser top layer, including the Secret Mission map dialog.
- Added pointer-exit, window-blur, tab-visibility, reduced-motion and unsupported-pointer fallbacks. Text-entry controls retain their native text cursor. The follower remains pointer-events:none and cannot intercept clicks.
- Removed the unconditional desktop `cursor:none` rule from `styles.css`; this was the main reason the pointer could disappear when the follower was hidden, unloaded or visually trapped behind a native dialog.
- Added a compact homepage brand note: “We love where technology is going. We care about where it takes people.” It expresses curiosity and optimism while connecting technology to human outcomes: giving owners time back, helping callers feel heard and making work lighter. The treatment is concise and responsive and sits before the optional expanded homepage content.
- No Worker, D1, Retell, billing, authentication, customer records, forms, promotions, mission progress or reward logic changed.
- Static source checks required: JavaScript syntax; image-load fallback; absence of global cursor hiding; overlay-host synchronization; pointer-events:none; mobile/reduced-motion behavior; homepage section placement and responsive CSS. Browser QA remains required for standard pages, the Secret Mission map/dialog, popovers, text inputs and pointer exit at desktop widths, plus touch/mobile checks.
- Review through the PR. Do not merge to `main` without the founder's explicit approval. GitHub Pages deployment and live-site behavior remain unverified until after merge and deployment.


## Visitor arrival spaceship and complete header artwork fit — 2026-11-18 — OWNER APPROVED

- Working branch: `design/visitor-arrival-header-fit-2026-11-18`, based on current `main` after reading this handoff and inspecting the shared header implementation and both image assets.
- Reuses the existing `assets/visitorspaceship.png` as a decorative visitor-arrival overlay on the homepage header. The ship flies in from the right and settles over the banner; it is hidden from assistive technology, cannot intercept clicks, and is shown once per browser session where session storage is available.
- Changes the homepage banner image from cropped `cover` rendering to proportional `contain` rendering so the complete existing artwork remains visible within the current header space. The header height, menu, utility links, and interior-page compact header are not changed.
- Reduced-motion users receive a stationary ship instead of the arrival animation. The ship is a separate overlay, not baked into the banner or brand logo.
- Source-level checks required: verify asset paths exist; JavaScript syntax; exactly one ship overlay on homepage; no overlay on interior pages; image contain behavior; pointer-events:none; responsive and reduced-motion styles; navigation markup unchanged. Browser visual QA at desktop/tablet/mobile and live GitHub Pages verification remain outstanding.
- No new image upload, Worker, D1, Retell, billing, authentication, customer data or production configuration changes. Review through PR; do not merge without explicit founder approval.


## Visitor arrival spaceship initialization correction — 2026-11-18

- Follow-up branch: `fix/visitor-spaceship-arrival-init-2026-11-18`.
- Fixed the initialization order: the homepage banner container is part of the shared header markup, so the ship is now attached after that markup is inserted.
- The arrival animation begins only after `/assets/visitorspaceship.png` successfully loads. A failed image is removed and does not consume the once-per-session display.
- Updated the approved-header protection fingerprints and design lock for this narrowly scoped correction. Navigation, banner design, reduced-motion behavior, and all unrelated systems remain unchanged.
- CI and browser/live-site verification are pending review; do not merge until required checks pass and the founder explicitly approves.


## Responsive homepage banner display correction — 2026-11-18

- Added to the existing visitor-arrival fix PR after the founder specified exact screen behavior.
- Desktop/large monitor: full-width original artwork with natural proportional height; no crop or fixed-height letterboxing.
- Tablet: proportional full-width scaling with central composition preserved.
- Mobile: intentional centered 4:3 crop of the existing artwork. A dedicated mobile source image may replace this CSS crop when provided.
- Kept menu, utility links, footer, and visitor-arrival overlay behavior intact. Updated design lock and protected CSS fingerprint.
- Browser screenshots at desktop, large monitor, tablet and mobile remain required before merge; GitHub Pages publication is not yet verified.

- Versioned the once-per-session key to avoid a stale flag from the prior broken initializer suppressing the corrected arrival on first visit after update.


## Shared header tagline removal and full-bleed width — 2026-11-19 — REVIEW REQUIRED

- Working branch: `fix/header-tagline-remove-full-bleed-2026-11-19`, based on current `main` after reviewing the project handoff, approved header design lock, shared header implementation and protection workflow.
- Removed the visible “COMMUNICATIONS, EVOLVED.” text from the shared header cover. Kept the Star69AI brand mark, SYSTEM ONLINE indicator, Mission Control navigation and utility links.
- Made the shared header span the viewport width using a full-bleed layout, preventing a narrower page wrapper from leaving left/right gutters. Existing banner image rendering, compact responsive heights, visitor spaceship, menu behavior and interior-page navigation are otherwise unchanged.
- Updated `project-context/STAR69AI_HEADER_DESIGN_LOCK.md` and pinned the new `site-header.js` / `site-header.css` Git blob IDs in `.github/workflows/protect-approved-header.yml` in the same branch.
- Source assertions passed: visible tagline markup absent; header brand alt text no longer repeats the tagline; viewport-width full-bleed rule present; CSS braces balanced; protection workflow pins the exact updated source blobs.
- Browser visual QA at mobile/tablet/desktop and GitHub Pages publication remain unverified. No merge or deployment performed. No navigation routes, visitor-flight logic, Worker, D1, Retell, billing, authentication or customer data changed.


## Homepage header follow-up — 2026-11-18 — REVIEW REQUIRED

- Moved the Mission Control menu trigger into the persistent utility-button row beside Partner Login, Client Console and Initiate Contact. The navigation panel now opens below that row.
- Corrected homepage artwork presentation to show the complete image at full available width and intrinsic aspect ratio, without cropping or stretching. Its height scales proportionally with width rather than filling the viewport.
- Preserved all navigation destinations, utility actions, visitor spaceship overlay/flight, status indicator, interior-page compact header, footer and backend behavior.
- Updated the approved-header design lock and protection workflow fingerprint with the CSS change.
- Static checks and browser visual QA are pending; GitHub Pages deployment is not assumed. Review via PR; do not merge without the founder's explicit approval.


## Final compact full-artwork homepage banner correction — 2026-11-18 — REVIEW REQUIRED

- Corrected the desktop regression where natural-height artwork expanded the entire page. Homepage cover is capped responsively at 184px desktop and 150px mobile.
- The complete source artwork is proportionally contained inside the compact cover; no crop, stretch, distortion or natural-height expansion. Deep-space background fills any unused area.
- Mission Control menu remains in the persistent utility row; spaceship animation, navigation, footer, interior headers and all backend systems are unchanged.
- Updated header design lock and protected CSS fingerprint in this branch. Static CSS/source checks and protected-header CI are required; browser QA and Pages deployment verification remain outstanding.
- Branch: `fix/compact-full-artwork-banner-2026-11-18`. Do not merge without explicit founder approval.


## Intelligent local spaceship welcome — 2026-11-19 — REVIEW REQUIRED

- Working branch: feature/intelligent-local-space-greetings-2026-11-19.
- Owner approved a single country flag (no U.S. state flags) and intelligent local greetings such as a Dallas/Cowboys reference when appropriate. Added a homepage welcome bubble and a small frontend helper that requests the visitor greeting from the existing Concierge Worker.
- Added Worker GET /api/welcome, using Cloudflare request country/city/region metadata and Workers AI. The greeting is cached for 24 hours by normalized location and site origin. It does not store visitor IP addresses, exact addresses, identity or chat messages. If location/model data is unavailable, the Worker uses a generic Star69AI welcome; unknown country retains the existing generic flag.
- The existing four randomized 10.8-second spaceship routes continue to replay on every homepage refresh. Existing menu, navigation, footer, hero artwork, and reduced-motion behavior are preserved.
- Updated the protected-header fingerprint and design-lock documentation in the same branch because the approved homepage header script now loads the welcome helper.
- Required validation: JavaScript syntax checks for header/helper/Worker; static assertions for country-only flag, city/country personalization, 24-hour cache, no IP persistence, Dallas example prompt, no session guard, and preservation of the four routes; protected-header workflow must pass. Browser QA at 360px/768px/1280px and live GitHub Pages verification remain outstanding.
- Worker code is source-only until separately deployed to the existing star69ai-concierge Worker. No Worker deployment or production activation performed. Do not merge this PR or deploy the Worker without founder approval.


## Location-aware welcome: Cancún and Mexico flag — 2026-11-19 — REVIEW REQUIRED

- Branch: `fix/location-aware-cancun-greeting-mexico-flag-2026-11-19`, based on current `main`.
- The public welcome script now normalizes accented/unaccented Cancún city names and uses the Mexico country code (`MX`) for the arrival flag when the detected city is Cancún, even if the edge country code is missing or incorrect.
- The concierge Worker now returns a deterministic, locally relevant Cancún greeting: “¡Qué onda, Cancún! From the Caribbean coast, welcome—let’s make every business connection count.” This avoids a generic AI-generated fallback for Cancún visitors and always reports `countryCode: MX` for that city. Other locations retain the existing AI-assisted greeting behavior.
- Changed files: `assets/visitor-welcome.js`, `cloudflare/concierge-worker.js`, and this handoff.
- Static source assertions passed for the Cancún normalization, exact greeting and Mexico flag override. Runtime/browser QA and live Worker verification remain outstanding. GitHub Pages and the concierge Worker deploy separately; merging the website script does not deploy the Worker. Do not merge or deploy the Worker without explicit founder approval.


## Cursor spaceship detail preservation and 3D flight motion — 2026-11-19 — REVIEW REQUIRED

- Branch: `fix/cursor-3d-flight-and-full-artwork-2026-11-19`, based on current `main`.
- Keeps the existing `/assets/cursor.png` image. No image replacement, redrawing, cropping, or CSS flame overlay is introduced; the image is rendered proportionally with automatic height and no max-height cap so the original jet flame and fine artwork remain visible.
- Increases the pointer render size to a responsive 82–112px range. Adds perspective-based pitch, yaw and banking driven by pointer movement, with a smooth return to neutral when movement stops, echoing the visitor spacecraft's 3D flight behavior.
- Preserves mouse/pen-only activation, text-input cursor behavior, click-through pointer-events, native dialog/popover overlay support, image-load fallback, reduced-motion and mobile/touch behavior.
- Source checks required: JavaScript syntax, image path, no forced image dimensions/cropping, transform/perspective banking, settle behavior, pointer-events and fallback guards. Browser visual QA at desktop, dialogs/popovers and text inputs remains outstanding.
- Source-only change; no Worker, D1, Retell, billing, authentication, customer records or production configuration changed. PR review required; do not merge without explicit founder approval.


## Cursor nose follows pointer travel direction — 2026-11-19 — REVIEW REQUIRED

- Working branch: `fix/cursor-heading-follows-pointer-2026-11-19`, based on current `main`.
- The existing cursor artwork is kept intact. Its nose now rotates to follow the pointer's direction of travel: right = 0°, down = 90°, left = 180°, and up = -90°. Diagonal movement follows the corresponding diagonal heading.
- The directional rotation is layered with the existing perspective pitch, yaw and banking, so the spacecraft keeps its 3D flight effect while changing heading. Small sub-pixel movements do not cause heading jitter.
- Assumes the neutral `cursor.png` artwork faces right; if visual QA shows a different native facing direction, adjust the heading offset rather than modifying or redrawing the image.
- Validation required: JavaScript syntax check, static heading-direction assertions, and browser QA for all four cardinal directions plus diagonals. Confirm the image's native facing direction visually before merge. No Worker, D1, billing, authentication, customer data or production configuration changed. No merge or deployment performed.


## Calm optional cursor and persistent header toggle — 2026-11-19 — REVIEW REQUIRED

- Working branch: `ux/calm-cursor-toggle-2026-11-19`, based on current main at `831743141535fd7552d5574892b7b43f419b5e0b`.
- Replaced the oversized, high-motion pointer spacecraft with a small 34–42px decorative follower. It eases gently toward the pointer and no longer rotates, banks, pitches, yaws, flashes on click or reacts to tiny hand movements. The native text cursor remains available over text-entry fields.
- Added a keyboard-accessible **CURSOR FX ON/OFF** control at the far-right end of the shared utility row. The preference is saved locally across page loads; switching OFF immediately restores the native pointer. The control is available on mouse/pen desktop layouts; the decorative effect remains unavailable for touch-only devices and reduced-motion preferences.
- No change to the homepage visitor-arrival animation, navigation destinations, footer, Worker, D1, Retell, authentication, billing or customer records.
- Required validation: JavaScript syntax checks for cursor/header scripts; source assertions for size, absence of rotation/3D transforms, smooth interpolation, persistent preference, toggle accessibility and native cursor restoration; run the protected-header workflow. Browser QA at desktop/mobile and live GitHub Pages verification remain outstanding. No merge or deployment performed.


## Native-ratio header banner image — 2026-11-19 — REVIEW REQUIRED

- Updated the shared header banner image markup to use the existing repository asset `/assets/image_hero.webp` and the supplied intrinsic dimensions `width="3840" height="1645"`. The user's snippet spelled the filename `image_herp.webp`; that file does not exist, so the actual existing `image_hero.webp` asset is used.
- The banner container now follows the image's exact 3840:1645 aspect ratio at every viewport width. The image is rendered proportionally with `object-fit: contain`; no crop, stretch, redraw, replacement or generated image is used.
- Existing brand, menu, status, visitor ship, utility controls, navigation and footer behavior are retained.
- The protected-header workflow fingerprints are updated for the approved header JS/CSS source.
- Validation required: syntax check of header JS, inspect resulting HTML/CSS and workflow, desktop/mobile browser QA and live GitHub Pages verification. Source changes alone do not prove visual rendering or deployment.
- Website-only change; no Worker, D1, Retell, billing, authentication or customer data changed. PR review required; do not merge without explicit founder approval.


## Branded platform API hostname in website frontend — 2026-11-19 — REVIEW REQUIRED

- Working branch: `fix/branded-platform-api-domain-2026-11-19`, based on `main`.
- Replaced the platform API base URL `https://avr-platform-api.hisjarman.workers.dev` with the verified custom hostname `https://api.star69ai.com` in `app.js` (demo request API), `admin/admin.js` (admin console), `client/client.js` (client portal), and `checkout.js` (checkout).
- Preserved the separate Trust Lab API base URL `https://avr-trust-lab-api.hisjarman.workers.dev` and the separate Concierge Worker URL. No Retell webhook URL, backend Worker source, Cloudflare configuration, D1 data, secrets, billing logic, or customer data was changed.
- The custom hostname's `/health` endpoint was verified by the founder in a browser and returned `ok: true`, service `avr-platform-api`, version `1.0.0`, and enabled Stripe, PayPal, Retell and Flex wallet protection indicators. Windows default DNS was corrected to Cloudflare DNS after the ISP resolver returned NXDOMAIN.
- Required before merge: run JavaScript syntax checks for all four changed scripts; search remaining frontend sources for any other direct platform Worker URL references; verify admin/client/checkout/demo flows in a production-like browser session; confirm CORS and Clerk authorization against `https://api.star69ai.com`. No merge to `main` or production publication performed; founder approval is required.


## Branded Trust Lab and Concierge Worker hostnames — 2026-11-19 — REVIEW REQUIRED

- Attached Cloudflare Worker custom domain `trust.star69ai.com` to `avr-trust-lab-api` (production), enabled, previews disabled. Cloudflare generated its managed proxied AAAA record (`100::`) and TLS certificate ID `a4d22100-579a-4cb1-a881-2536c171be30`.
- Attached `concierge.star69ai.com` to `star69ai-concierge` (production), enabled, previews disabled. Cloudflare generated its managed proxied AAAA record (`100::`) and TLS certificate ID `832214a6-b746-4042-b752-92a50554e819`.
- Updated website source references: Trust Lab API base URL in `app.js` and `checkout.js`; Concierge iframe and postMessage origin references in `app.js`, `index.html`, `get-started.html`, and `client/client.js`.
- Updated Trust Lab newsletter unsubscribe URLs in `cloudflare/trust-lab-worker.js` to the branded Trust hostname. Updated Concierge's allowed-origin set in `cloudflare/concierge-worker.js` to the branded Concierge hostname. Keep existing `workers.dev` hostnames available during transition; Cloudflare Worker names and deployments remain unchanged until reviewed.
- Trust Lab health route is `GET /api/health`; Concierge health route is `GET /health`. The branded domain attachments and DNS records are present in Cloudflare, but end-to-end HTTPS/health checks and browser/CORS/postMessage tests are still required.
- No Worker code has been deployed as part of this GitHub branch. No merge to `main` or GitHub Pages publication performed. After review/merge, deploy both Worker source changes with all existing bindings and secrets preserved, then verify Trust Lab DB health, newsletter unsubscribe behavior, Concierge chat, iframe postMessage suggestions, and admin/partner flows.

- Additional frontend audit updated every identified remaining live API reference in `newsletter-admin.js`, `partners-admin.js`, `trust-lab-admin.js`, `trust-lab-public.js`, `trust-lab.js`, `partners/partners.js`, and `partner-portal/partner-portal.js` to `https://trust.star69ai.com`; `demo-request.js` and `checkout-complete.js` now use `https://api.star69ai.com`.
- Syntax checks passed for all 14 changed JavaScript files (including both Worker module sources after module-export normalization). Legacy Concierge `workers.dev` origin is retained in the Concierge allowlist for backward compatibility; the frontend now points to the branded hostname.


## Client portal mobile navigation and assistant refinement — 2026-11-20 — REVIEW REQUIRED

- Working branch: `design/client-portal-mobile-polish-2026-11-20`, based on current `main`.
- Updated only `client/mission-control-cinematic.css` with a final mobile presentation layer.
- Replaced oversized bright-green mobile navigation buttons with restrained dark-glass controls; the active destination uses a blue/purple highlight with a small green accent.
- Refined the mobile drawer width, internal scrolling, backdrop darkness, spacing, and safe-area padding so the full menu remains usable on smaller screens.
- Repositioned the floating Ask Eli launcher to the lower-right and placed it beneath the drawer's interaction layer so it does not cover menu destinations.
- Existing HTML, navigation data attributes, page switching, Eli iframe, JavaScript, authentication, API, Worker, D1, billing, and customer data are unchanged.
- Validation performed: source-level review of the existing mobile drawer and assistant markup/CSS, and review of the final override selectors. Browser/device visual QA, CSS validation in the deployed browser, and GitHub Pages publication checks remain outstanding. No production deployment is claimed.
- Review through PR; do not merge to `main` without explicit founder approval.


## Homepage conversion and responsive polish — 2026-11-20 — REVIEW REQUIRED

- Working branch: `redesign/homepage-conversion-and-polish-2026-11-20`, based on current `main`.
- Homepage hero now leads with the managed AI receptionist service and explains the Crew's configure, test and maintain role; business intelligence remains a supporting capability rather than the primary product promise.
- Reduced the homepage hero capability panel from twelve tiles to six core capabilities to reduce visual overload and avoid presenting every optional integration/workflow as a standard included feature. Updated supporting language to clarify that options are configured to each customer's workflow and connected services.
- Corrected the AI Challenge homepage copy: achievement milestones are described as achievements only; removed the 5%/10%/15% subscription reward promotion because redemption is not enabled.
- Added a homepage-only visual refinement layer: restrained dark premium capability cards, clearer CTA hierarchy, improved mobile spacing, and responsive Earth artwork presentation without changing its aspect ratio.
- Corrected homepage metadata: dark color-scheme declaration, Open Graph image alt text, and moved the Google site-verification meta element inside the document head.
- Files changed: `index.html`, `homepage-focus-mode.css`.
- No shared navigation, JavaScript behavior, forms, lead capture, authentication, API, Workers, D1, billing, customer records or production settings changed.
- Validation boundary: source-level string/structure checks only. Browser visual QA, accessibility audit, link/form smoke tests, and GitHub Pages publication verification remain outstanding. No production deployment is claimed.
- Review through PR; do not merge to `main` without explicit founder approval.


## Mission Control navigator-style menu — 2026-11-24 — REVIEW REQUIRED

- Owner requested a navigation redesign that makes the public menu easier to scan and use as a map/bookmark system, replacing the inconsistent-looking per-button colors.
- Working branch: `design/mission-control-navigation-legend-2026-11-24`, based on current `main`.
- Retains the five established groups and all current routes, including the Insights & Guides destination added by PR #339.
- Uses consistent group colors: blue for Explore and Learn, purple for See It in Action, green for Company & Plans, and gold for Policies.
- Adds a BOOKMARKS / QUICK JUMP strip for Home, Demos, Pricing and Initiate Contact; adds gold stars to selected featured destinations; adds a compact NAVIGATION KEY explaining the colors and star.
- Preserves the compact shared header, utility row, menu open/close and inert behavior, current-page highlighting, Escape/outside-click close, and existing navigation destinations. No backend, Worker, D1, authentication, billing, customer data, homepage banner or visitor-animation changes.
- Validation planned: JavaScript syntax; exact route/destination assertions; verify group color mapping, bookmarks and legend; verify protected-header workflow fingerprints; inspect responsive CSS at mobile/tablet/desktop. Browser visual QA and GitHub Pages live verification are not available from source inspection alone and remain outstanding.
- Review through PR. Do not merge to `main` or claim production deployment until checks pass and visual QA is completed.


## Client dashboard blue/purple action-color correction — 2026-11-24

- Owner reported green showing over the client dashboard's blue controls.
- Confirmed the legacy `cockpit.css` still declares bright green as the generic primary-button color, while the newer Mission Control stylesheet contains multiple later overrides. The mobile active-navigation icon also still used a green accent, creating an inconsistent blue/green treatment.
- Added a final, high-specificity presentation layer to `client/mission-control-cinematic.css`: primary actions use the blue-to-purple gradient; secondary actions use restrained blue/purple glass; active navigation and its icon stay blue; green remains reserved for live/positive status indicators.
- Added version query parameters to all six client-dashboard stylesheet references in `client/index.html` so browsers request the corrected CSS rather than reusing cached styles.
- No dashboard navigation routes, client JavaScript, API calls, authentication, billing, Worker, D1, Retell integration or customer data changed.
- Validation required: confirm every stylesheet reference carries the new cache key; assert final primary/secondary/active-navigation color rules and green semantic-status boundary; check CSS brace balance and HTML structure; run repository CI and GitHub Pages deployment. Browser/device visual QA is still required before claiming the live visual result is confirmed.


## Owner-requested logo-spectrum buttons and illuminated menu text — 2026-11-24 — REVIEW REQUIRED

- Working branch: `design/logo-spectrum-controls-2026-11-24`.
- Applied the Star69AI “69” logo's green-to-cyan-to-blue blend to primary public action buttons, shared utility actions, quick-jump links and navigation destination labels. Added a restrained cyan-blue illuminated edge/glow for hover and keyboard focus.
- Kept dark navy text on the luminous primary-button gradient for readability. Secondary controls remain dark/glass with a cyan-blue outline rather than becoming bright filled buttons.
- Preserved the menu's five group-color meanings, gold featured stars, bookmarks, all routes, compact header geometry and existing interactions. This treatment does not recolor unrelated body copy, backgrounds or homepage hero artwork.
- Files changed: `site-header.css`, `styles.css`, `project-context/STAR69AI_HEADER_DESIGN_LOCK.md`, `.github/workflows/protect-approved-header.yml`, and this handoff.
- Validation: CSS brace balance and targeted selector/source assertions; protected-header fingerprint updated to the exact new `site-header.css` blob. Browser visual QA and GitHub Pages live verification remain outstanding.
- Presentation-only. No Worker, D1, authentication, billing, Retell, customer data or production configuration changed. Review through this PR; do not merge or claim production deployment until the owner approves and visual QA passes.


## Public live demo visitor limit adjustment — 2026-11-26 — PR review required

- Increased the per-visitor public live demo call-creation allowance from 3 to 10 successful web-call creations per rolling hour. The visitor key remains a keyed hash of the Cloudflare IP and bounded User-Agent; raw IP addresses are not stored.
- Kept the separate per-industry-demo daily capacity at 75 calls and retained the 3-minute maximum call duration. Failed Retell call-creation attempts do not consume a visitor allowance because the event row is inserted only after a valid Retell `call_id` is returned.
- Source change: `cloudflare/platform-worker.js`. This change is on `fix/public-demo-hourly-limit-10-2026-11-26` and is proposed for review; it has not been merged or deployed. The Cloudflare Worker remains unchanged until the PR is approved and the updated Worker is explicitly deployed.
- Validation: confirmed the source contains the single intended hourly threshold change (3 → 10) and the daily capacity and call-duration safeguards remain unchanged. Live rate-limit behavior and deployment have not been tested.


## Security hardening review — 2026-11-27 — REVIEW REQUIRED

- Working branch: `security/production-hardening-2026-11-27`, created from `main` at `90669981d9ac804b863b37d570d16ea6f7b8c2d4`.
- Added a GitHub CodeQL workflow for JavaScript/TypeScript security analysis on pull requests, pushes to `main`, scheduled weekly scans, and manual runs. The workflow uses read-only repository permissions plus the minimum security-events permission required to publish CodeQL results.
- This adds automated static analysis; it does not itself remediate vulnerabilities or establish that a clean scan means the application is secure. Findings must be triaged and fixed in follow-up commits.
- Current confirmed repository posture: GitHub reports `main` as unprotected (`protected=false`) and no required status checks. The connected GitHub integration does not provide branch-protection write access. Founder must enable a ruleset/branch protection in GitHub settings and require PR review plus the CodeQL check before merge.
- Call Shield remains intentionally fail-open on screening exceptions in the current production source. Do not silently change this to fail-closed: doing so could reject legitimate inbound calls during a D1 or runtime incident. A policy decision, customer-safe degraded mode, alerting, and failure-injection tests are required before changing that behavior.
- No production Worker, D1, DNS, Cloudflare account settings, secrets, customer records, live calls, billing, or production traffic were changed. No merge or deployment is authorized by this review.
- Remaining hardening work: revalidate Cloudflare TLS minimum and account MFA settings; map the configured Worker Rate Limiter bindings and add route-specific enforcement with tests; verify DMARC sender alignment before policy changes; add webhook replay/concurrency tests; test tenant isolation and Call Shield degraded modes; verify D1 restore and release rollback.
- Validation status: workflow source reviewed; first CodeQL run is pending after PR creation. No vulnerability-free or production-ready claim is made.


## Published Insight — AI phone receptionist selection checklist — 2026-11-27

- **Article:** 7 Questions to Ask Before Choosing an AI Phone Receptionist for Your Business
- **URL/slug:** https://star69ai.com/insights/best-ai-phone-receptionist-small-business.html (`best-ai-phone-receptionist-small-business.html`).
- **Primary SEO keyword:** best AI phone receptionist for small business.
- **Audience:** Small-business owners and operations managers comparing AI phone answering providers.
- **Meta description:** Choose the best AI phone receptionist for your small business with seven questions about setup, integrations, testing, privacy, pricing and support. (148 characters).
- **Article body:** 2753 words, calculated from visible article-body text.
- **Editorial format:** Byline “By Star69AI Editorial Team”; publication date; fourteen-minute reading estimate; two introductory paragraphs; clickable table of contents; seven vendor due-diligence questions; evidence scorecard; pilot test plan; five FAQs; conclusion and managed-service CTA; contextual internal links; educational disclosure.
- **Featured image:** Original ImageGen artwork optimized as WebP at 480 × 270 pixels (9,562 bytes). Saved as `assets/best-ai-phone-receptionist-small-business.webp`. Alt text: “A business owner reviews an AI receptionist vendor checklist with connected symbols for calls, integrations, pricing, security and support.”
- **Brand language:** Explicit managed AI receptionist positioning; Our Crew; Initiate Contact; Communications, Evolved. No unsupported booking, integration, activation, support-response or performance promises.
- **Research and references:** FTC Cybersecurity for Small Business; FTC Start with Security; NIST SP 1300 small-business cybersecurity quick-start guide; FCC 24-17 declaratory ruling on AI-generated voices in covered outbound calls. The article distinguishes inbound answering from outbound AI-voice calls and does not provide legal advice or make a compliance guarantee.
- **Files updated:** `insights/best-ai-phone-receptionist-small-business.html`, `assets/best-ai-phone-receptionist-small-business.webp`, `insights/index.html`, `sitemap.xml`, and this handoff.
- **Publication:** Article, original featured image, Insights listing, sitemap and handoff committed together directly to `main` under the user's explicit automatic-publishing authorization. No application code, Worker, D1, billing, authentication, integrations or customer data changed.
- **Validation:** Meta description length; article word count; one H1; unique HTML IDs; all table-of-contents anchors resolve; both JSON-LD blocks parse; canonical/Open Graph/Twitter metadata; image path, intrinsic dimensions and alt text; Insights card and sitemap URL. GitHub Pages live HTTP verification is reported separately.


## Fair pricing custom-work and add-on price book — 2026-11-30 — PR #353 review required

- Updated `docs/FAIR_PRICING_CUSTOMER_CONTROL_LAUNCH_PLAN.md` on `pricing/fair-pricing-customer-control-2026-11-30` with a proposed commercial price book for included service scope, fixed-price custom work, hourly/project work, recurring add-ons, usage-based charges/pass-through costs, quote approvals, payment milestones, and client-console/Stripe catalog requirements.
- Candidate rates include standard configuration $95/hour, complex engineering $125/hour, fixed-price workflow packages ($99/$249/from $499), standard CRM integration from $299, custom API integration from $750, training $99/session, SMS management $10/month plus separately purchased message credits, additional number administration $5/month plus verified carrier rental, and other optional recurring services. All figures are proposals for founder review, not approved public prices or live Stripe catalog entries.
- Standard onboarding remains $0 within a defined scope. Routine support, Star69AI defect correction and ordinary maintenance are not billable custom work. Out-of-scope work requires a written quote/change order and affirmative customer approval before work begins.
- Aligned the Minute Vault policy with the founder's clarified direction: purchased service-minute credits roll over only while membership is active and paid; no cash redemption, refunds except where law requires, transfer or resale; unused credits are forfeited on effective cancellation after clear disclosure, subject to applicable law. A separately defined pause preserves credits during the approved pause period. Provider/system errors must never trigger forfeiture.
- No Stripe products/prices were created; no production website, Worker, D1, checkout, client console, customer account, subscription, phone number or production configuration was changed. No merge or deployment occurred.
- Price book requires provider invoice/cost validation, margin review, tax treatment and founder approval before Stripe catalog creation or public publication.


## Fair Pricing & Customer Control public guide — 2026-11-30 — PR review required

- Added `fair-pricing.html` and page-scoped `fair-pricing.css` on `pricing/fair-pricing-customer-control-2026-11-30`; added canonical URL to `sitemap.xml`.
- The page explains current published Starter/Growth/Pro/Flex prices and the current $99 monthly-plan setup fee; managed-service scope; Minute Vault calculation and cancellation forfeiture; current opt-in overage rules and 75% cap; onboarding; optional SMS, phone-number, location, workflow, CRM, analytics, outbound and recording costs; custom-work boundaries and quote approvals; third-party pass-through charges; payment consent; cancellation; number portability; support/billing review; privacy and detailed FAQs.
- Crucially, it labels the current production offer as current and does not publish the unapproved candidate membership/bundle price architecture or proposed custom-work price book as live. It says the standardized custom price book is still being finalized and that optional add-ons are not necessarily self-service or available for immediate activation. It also states that pause availability depends on the accepted order/account controls.
- The page explicitly distinguishes informational policy guidance from the accepted order/service agreement and preserves applicable non-waivable legal rights. It avoids claiming all provider features are active.
- Validation performed: source review against current `pricing.html`, `terms.html`, `sms-terms.html`, `README.md` and design/content standards; checked title/description/canonical, semantic headings, FAQ details, sitemap URL and links to current legal/policy pages. CSS includes 360px/mobile and tablet layout rules and reduced-motion handling.
- Not yet performed: browser visual checks at 360/768/1280, keyboard/focus testing, measured WCAG contrast audit, live link/HTTP verification and final attorney review. Do not mark those passed until actually tested.
- No changes to production pricing, Stripe products, checkout, client console, Worker, D1, customer records, phone numbers, subscriptions or live configuration. Page is on a review branch and not yet published to GitHub Pages. Do not merge to `main` or deploy without founder approval.

- Added a contextual footer link from `pricing.html` to `fair-pricing.html` so visitors can discover the guide from the existing pricing page. This is on the review branch only.


# Public website simplification — 2026-12-01 — REVIEW REQUIRED

- Owner approved removing discount incentives from both interactive experiences while retaining them as games: the Receptionist Architect AI Challenge remains a three-level educational challenge with on-device achievement milestones; the five-signal Secret Mission remains an optional site-exploration game with a Star Navigator achievement. Neither game awards a subscription discount, coupon, billing credit or other promotional benefit.
- Removed AI Challenge and Secret Mission discount sections from the public pricing journey, removed the AI Challenge discount disclosure from the homepage and Get Started page, removed the expired November 3FORFREE banner and removed the promotion-code field/autofill from checkout.
- The public checkout API now rejects newly submitted promotion codes. Legacy processing remains available only for promotions already accepted and recorded before this change; existing customer entitlements and historical payment records are not retroactively revoked or rewritten.
- Hid Partner Program and Partner Login from the shared public navigation and removed partner links from the homepage, pricing and Get Started fallback navigation. The public partner application page is marked noindex/nofollow and removed from the sitemap. Existing partner portal routes, authenticated accounts, referral attribution, commissions, terms and records remain intact; direct saved portal URLs continue to be available.
- The shared Mission Control header is protected. This owner-approved change is limited to removing the two partner destinations and the separate partner utility link; all layout and interaction behavior remains unchanged. Updated the design lock and protected source fingerprint in the same PR.
- Files changed: challenge/index.html, secret-mission.js, pricing.html, checkout.html, checkout.js, index.html, get-started.html, site-header.js, partners/index.html, sitemap.xml, cloudflare/platform-worker.js, project-context/STAR69AI_HEADER_DESIGN_LOCK.md, .github/workflows/protect-approved-header.yml, and this handoff.
- Release scope: website content, static checkout UI, shared navigation visibility and the public Worker validation gate only. No Worker deployment, D1 migration, database edits, Stripe/PayPal catalog changes, coupon deletion, customer migration or production deployment performed.
- Validation required before merge: challenge and Secret Mission source checks; ensure no public AI Challenge/Secret Mission discount claims or checkout promo input remain; verify the public API rejects newly supplied promo codes while partner attribution still functions; verify existing partner portal remains reachable by direct URL; check sitemap XML and partner-page noindex; run JS syntax, legal/readability, SEO and protected-header workflows; visually inspect desktop/tablet/mobile. GitHub Pages and Worker deployment are not implied by this PR.


# Six additional live demo agents and homepage arrival sequencing — 2026-12-02 — RELEASE BRANCH PREPARED

- **Six additional public live-call demos:** Pest Control, Locksmith, Appliance Repair, Towing & Roadside, Moving, and Junk Removal, supplementing the existing Roofing, Plumbing, and HVAC demos.
- **Root cause:** The prior Admin action provisioned the old set (Roofing, Plumbing, HVAC, Dental, Real Estate, Hotels), while the public browser map recognized only Roofing, Plumbing and HVAC. The six requested additional profiles had not been provisioned or exposed.
- **Implementation:** Admin provisioning button now requests only the six additional industries and reports individual failures; Worker profile configuration creates/publishes their Retell agents and activates matching public records; public demos page adds six cards and browser profiles so each selected card resolves to its matching public API agent ID/session.
- **Homepage arrival correction:** Wait for the panoramic `image_hero.webp` to decode, allow two paint frames plus a 900 ms display pause, then animate the ship. The flag is planted only after ship-flight animation ends. Ship/flag are rendered in a body-level overlay above hero content and below the global menu, avoiding the desktop stacking-context bug. The location flag updates the new overlay node.
- **Cache bust:** Homepage references updated visitor-arrival CSS/JS, welcome JS and first-impression JS assets.
- **Deployment sequence:** Merge and publish GitHub Pages; deploy `cloudflare/platform-worker.js` to Cloudflare Worker `avr-platform-api`; then use Admin Console → Agents & numbers → Create six additional demo agents. Confirm six real active public API records with provider IDs before announcing live availability.
- **Current status:** Source is on `release/six-live-demo-agents-and-arrival-fix-2026-12-02`; no new Retell agents have yet been created/published. The code release is not equivalent to provider provisioning. Test all six calls, transcripts, mute/end/error handling, plus desktop/mobile flag visibility and the artwork → ship → flag timing after deployment.
- **Safety boundary:** Demo-only fictional data. No real appointments, service orders, dispatches, estimates, payments, CRM changes or production routing. Do not provide lock-bypass, pest-treatment/chemical, appliance-repair, roadside-repair or hazardous-waste instructions.


# Founder-approved arrival choreography — 2026-12-02

- The homepage must initially show the full panoramic banner in normal document flow, directly below the Mission Control menu. Do not pull the greeting and page content up immediately on initial load.
- Wait for the hero artwork to decode and paint. Keep it visible while the spaceship performs its complete flight and the landing flag completes its pop animation.
- Only after the flag animation finishes, transition the banner's flow height smoothly to zero. Its artwork and scan/glass layer remain at their original display height, positioned behind the greeting and homepage content as those sections glide upward over it. The menu stays fixed in its normal top position and above the arrival overlay.
- The desktop and mobile layouts use the same sequence. Reduced-motion preference skips animation while still revealing the final composition accessibly.
- This is an explicit owner-approved revision to the previously protected arrival assets. The protection workflow fingerprints are refreshed in the same PR.


# Six additional live demo agents and arrival choreography — 2026-12-02 — RELEASE PREPARED

- Add six additional public live-call demo agents: Pest Control, Locksmith, Appliance Repair, Towing & Roadside, Moving, and Junk Removal, alongside the existing Roofing, Plumbing and HVAC demos.
- Admin Console action creates only the six additional agents; Worker creates and publishes Retell LLM/voice agents and activates matching D1 public records; six public cards and browser profiles resolve their slugs to matching real agent IDs.
- Worker deployment must precede the authenticated Admin Console provisioning action. No Retell agents are considered live until the action succeeds and the public directory API returns six active records with real agent IDs.
- Homepage arrival is now sequenced: decoded panorama → full ship flight → completed flag pop → 1.8-second banner-flow collapse while the full-height panorama remains visible behind the greeting and main content.
- Release branch: `release/six-live-demo-agents-and-arrival-fix-2026-12-02`; PR #367. Deployment and live-call verification remain outstanding.
- Demo agents remain demo-only: no production phone numbers, dispatch, booking, CRM writes, payment, or customer routing. Keep the specified safety guardrails.


# Homepage panorama / arrival and six-demo widget follow-up — 2026-12-02 — CORRECTION IN REVIEW

- Restore full 3840:1645 banner dimensions. The earlier 420px cap and zero-height collapse were incorrect: they clipped the original art and hid it after the page rise.
- The corrected choreography keeps the banner at full height and animates only its negative bottom margin after the flag lands. This pulls the following page upward while the artwork remains behind it.
- Restore “COMMUNICATIONS, EVOLVED.” in the banner markup; it was missing from the live markup despite dormant styling. The arrival script moves the signature into a separate overlay so the page can pass over the artwork without obscuring the brand line.
- Synchronize the arrival flag with the location greeting event to eliminate timing differences between desktop and mobile.
- Refresh the dynamic import URL for demo-live.js. Its six additional profiles already contain individual scenario labels, titles, subtitles and suggested caller phrases; the cache version ensures browsers load that copy.
- Branch: fix/panorama-persistence-flag-and-demo-copy-2026-12-02. PR pending. Do not claim deployed until CI and Pages complete; perform desktop/mobile visual QA after deployment.


## Live provider provisioning verified — 2026-12-02

Cloudflare D1 now confirms all six additional public demo records are active, with provider agent IDs, and the corresponding Retell agent records report published status:

- Pest Control — agent_30a7531f27ba1540e0f415e2c9
- Locksmith — agent_328e7ebe129aea8770389a2342
- Appliance Repair — agent_37925b50a60f8dd3db1f4bcb5b
- Towing & Roadside — agent_6fe9e2026d37386fc651bda403
- Moving — agent_40c6ccf02edfad53122b084da1
- Junk Removal — agent_b47885944a938154693a332845

The live widget has matching per-industry business names, scenario titles, subtitles and suggested caller phrases in demo-live.js. PR #369 adds a cache-busted dynamic import so clients receive this version. Still required after deployment: verify the six cards render their distinct prompts in a fresh desktop/mobile browser and place test calls to confirm the correct agent is selected for each slug.


# Optional add-on catalog pricing correction — 2026-12-02 — REQUEST-ONLY PUBLICATION

- Founder clarified the commercial rule: fixed-fee add-ons should be the cheapest sustainable competitive offer; any Retell/third-party usage cost must be billed at actual attributable cost plus exactly 15%.
- Removed the prior unapproved fixed $9–$39 monthly retail amounts from the public add-on catalog and D1 seed. All 13 recurring add-on rows now seed as draft, non-public, quote-priced with NULL amount and no Stripe Price IDs; 12 custom service rows remain quote-only. Migration remains unapplied in production.
- Public pricing page now describes all 13 optional extensions, separates fixed management work from metered provider costs, states the cost-plus-15% rule, and invites customers to request an add-on consultation. It explicitly says add-on checkout is not enabled; no purchase or charge is implied.
- Updated pricing specification and validation test to enforce no unverified add-on retail prices and the cost-plus-15% rule.
- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.


# Single-membership pricing and PayPal-first correction — 2026-12-02 — WORK IN PROGRESS

- Founder confirmed there are no paying customers and directed that only the current approved offer remain purchasable. Stripe live subscription query returned no subscriptions. Production D1 currently has one customer row, zero active subscriptions and zero paid-onboarding rows; this is not evidence of a paying customer.
- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- Working branch: fix/production-membership-pricing-and-checkout-2026-12-02, based on main commit 3f5c7b36d69046d4b9bb094dc60c157608280818.
- Corrected Worker plan aliases to one $99/200-minute membership, corrected PayPal setup fee and prepaid amounts, made monthly signup begin with PayPal setup, made resume unlock Stripe subscription only after verified setup capture, and updated the client return handler to continue to Stripe after server verification.
- These changes are branch-only and not merged, deployed or enabled. The new customer-controlled billing feature flag remains OFF. Stripe live catalog has not yet been changed; five minute bundle prices already match the approved amounts. Existing incorrect/legacy Stripe prices remain active pending coordinated provider/catalog release.
- Important remaining gates: add regression tests for setup-first sequencing, confirm no setup amount is sent through Stripe, wire prepaid PayPal capture to monthly 200-minute allowance grants (not one unrestricted 200-minute balance for the full term), reconcile the catalog and Worker environment price ID, test payment failure/replay/refund/cancellation/zero-balance and tenant isolation, and update the governing pricing/terms/checkout acceptance evidence.
- Do not claim the billing journey is production-ready or activate checkout until those gates pass. No D1 production writes, Stripe product/price mutations, Worker deployment or feature-flag activation have been performed in this work.


# Stripe live catalog aligned to approved offers — 2026-12-02 — PROVIDER CATALOG UPDATED / APP RELEASE PENDING

- Historical fixed-minute bundle prices and Stripe Price IDs have been retired; do not reuse any historical package schedule. Current pricing is custom quantity at $0.33/base minute with a 10% bonus at 600+.
- Created the single active monthly membership price: $99 USD/month, Price ID `price_1UiOscHY3UnchZwdx5vDRrPU`, on Product ID `prod_VjCfx5gl4xrU1p` (renamed `Star69AI Membership`; this is the only active membership product and its default price is the new $99 price).
- Deactivated the incorrect $39/$89/$149 monthly prices, incorrect multi-month/annual membership prices, old $149/$249/$399 legacy plans, and old overage price. Deactivated obsolete Growth/Professional membership products and all legacy plan/overage products. The only active Stripe products/prices after verification are the one $99 monthly membership and the five approved one-time minute bundles.
- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- This is a Stripe catalog change only. It does not make the website or Worker ready to collect payment: production Worker still needs the merged code, `STRIPE_PRICE_MEMBERSHIP_MONTHLY=price_1UiOscHY3UnchZwdx5vDRrPU`, D1 catalog reconciliation, PayPal prepaid monthly allowance grant integration, and the full release gates. Do not enable checkout or deploy until those are complete.
- GitHub PR #377: branch `fix/production-membership-pricing-and-checkout-2026-12-02`. Unified membership billing workflow passed (JavaScript syntax, schema smoke test and public checkout assertions); CodeQL passed. PR remains draft/open and not merged.


# Billing release audit and isolated D1 staging validation — 2026-12-03

- Re-read the governing unified membership specification and design/content standards before continuing PR #377. PR #377 remains draft/open and is not merged.
- GitHub Actions for PR head `a873e44143616ef6c298bd7ad507eedffd5a6bc9`: Unified membership billing validation passed (Worker/client/admin/public checkout JavaScript syntax, additive schema smoke test and public checkout assertions); CodeQL passed; protected homepage shell, legal readability and optional add-on catalog validation also passed.
- Read-only Cloudflare production audit: Worker `avr-platform-api` last deployed 2026-12-02T23:59:25Z. Downloaded deployed Worker source does **not** contain the PR #377 PayPal-first correction, prepaid-membership table integration or `STRIPE_PRICE_MEMBERSHIP_MONTHLY` reference; PR #377 is therefore not deployed to the production Worker.
- Production Worker bindings do not include `CUSTOMER_CONTROLLED_BILLING_ENABLED` or `STRIPE_PRICE_MEMBERSHIP_MONTHLY`. Existing legacy Stripe price bindings remain present. Do not enable the feature flag or change live bindings before release approval and test-mode validation.
- Production D1 `avr-trust-lab`: zero customer-controlled membership rows and zero paid-onboarding rows; one customer row. The new prepaid-term, minute-bundle-adjustment and dispute-case tables are absent. Production catalog rows for the new membership and five bundles remain `draft` / non-public. No production D1, Worker, Stripe, PayPal, customer, or feature-flag writes were made during this audit.
- Applied the two PR #377 additive D1 migrations only to isolated staging database `avr-trust-lab-billing-fullstage-20261202`: prepaid membership table/indexes, minute-bundle payment-adjustment table/indexes, and Stripe dispute-case table/index all created successfully. Staging constraint checks accepted a valid prepaid term and refund adjustment, rejected duplicate PayPal capture and duplicate refund source-event IDs, and all synthetic validation rows were deleted afterward. The separate `avr-trust-lab-billing-staging-20261202` database was not changed.
- Remaining release blockers: configure a dedicated Stripe test-mode secret for the staging Worker; execute authenticated Stripe/PayPal test-mode checkout and webhook lifecycle tests; verify monthly 200-minute grants across six-/twelve-month prepaid periods; test failure/cancel/replay/refund/dispute/cancellation and tenant isolation; reconcile production catalog and Worker bindings; complete client/admin reconciliation and responsive browser QA. Production migrations, Worker deployment, catalog activation, live checkout and feature-flag enablement remain separate release approvals.


## Prepaid service eligibility correction — 2026-12-03 — PR #377 follow-up

- Code review found that a successful PayPal prepaid capture created a valid prepaid membership term and monthly allowance anchor, but left `avr_customer_billing_profiles.service_status='pending'`. The client call-enable endpoint requires an active service status, so prepaid members would remain unable to enable calls even after paid onboarding and operational setup.
- Updated the prepaid capture path to set the customer-controlled billing profile to `service_status='active'` after verified PayPal capture while explicitly keeping `calls_enabled=0`. This makes the paid membership eligible for the same post-setup customer call-enable action as a Stripe monthly member without turning on production call routing automatically.
- Added regression assertions to `tests/unified-99-public-checkout.test.py`. Unified membership billing validation passed on the new head commit `1f946f7340f3cc8823f0dcc9d83b75e64e202cc3`; CodeQL and legal readability checks were still running at the time of this handoff update.
- This correction is branch-only. No Worker deployment, D1 production change, live payment, or phone-routing change was made.


# Production Worker deployment — 2026-12-03 — CODE DEPLOYED / CHECKOUT HELD OFF

- Founder explicitly requested deployment after PR #377 was merged. Merge commit: `4f2ac36ead23ea2117526f9db397ac59ad98a5a0`.
- Applied the two additive billing migrations to production D1 database `avr-trust-lab` (`6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`): prepaid PayPal membership terms; minute-bundle refund/dispute adjustments; Stripe dispute cases. Verified all three tables exist. No existing customer rows were modified.
- Uploaded merged `cloudflare/platform-worker.js` to production Worker `avr-platform-api`. Cloudflare confirmed upload success and deployment at 100% traffic: version `0fedc6d1-146d-49e5-a700-f3158eb13132`, deployment `9e07fd7c-ece3-4f57-94ca-7b450ff1b6d5`, created 2026-12-03T16:08:42Z.
- Preserved existing secret bindings with Cloudflare `keep_bindings: [secret_text]`; retained D1, AI, rate-limit and public text bindings. Added `STRIPE_PRICE_MEMBERSHIP_MONTHLY=price_1UiOscHY3UnchZwdx5vDRrPU` and explicitly set `CUSTOMER_CONTROLLED_BILLING_ENABLED=false`.
- Production Worker deployment is complete, but customer-controlled billing/checkout remains intentionally disabled. Do not enable the flag until Stripe/PayPal test-mode checkout, webhook lifecycle, prepaid monthly 200-minute grants, refund/dispute/replay, tenant-isolation, and authenticated client/admin QA pass. No live payment was initiated.
- Post-deploy API health request could not be externally fetched from this runtime; Cloudflare API confirmed the active 100% deployment and retained bindings. Verify `https://api.star69ai.com/health` and run full acceptance tests before enabling checkout.


---

# Customer account lifecycle controls — 2026-12-03 — MERGED / PRODUCTION DEPLOYED

- PR #378 merged to `main` at `1ff368c8382fb60fe53bb715429757af505f219c`; production deployment details are recorded in the release section below.
- Added additive migration `cloudflare/migrations/20261209_account_lifecycle_requests.sql` for idempotent customer membership-cancellation and account-deletion request tracking, with one-open-request uniqueness and explicit pending/processing/needs-review/completed states.
- Added authenticated Worker endpoints:
  - `GET /api/client/account/lifecycle` — show the customer's lifecycle requests.
  - `GET /api/client/account/export` — export customer profile, calls/transcripts/recording references, call intelligence, agents/phone numbers, membership/prepaid data, Minute Vault, support/add-on records and billing-consent history. Provider-held data and legally retained records are separately disclosed.
  - `POST /api/client/billing/cancel-membership` — schedule all active recurring Stripe subscriptions (membership, add-ons and recurring bundles) at period end, verify provider confirmation, and record the confirmed action. PayPal prepaid terms do not auto-renew; early termination/refund requests require support.
  - `POST /api/client/account/deletion-request` — verify the authenticated verified email, require exact email and `DELETE MY ACCOUNT` confirmation, protect configured admin accounts, cancel all Stripe subscriptions for the linked Stripe customer at period end, immediately suspend the customer and inbound call eligibility, block new checkout/purchase paths, and create a deletion request in `needs_review`.
- Billing webhook customer-status updates now preserve the suspended state while an account-deletion request is pending, processing or needs review; delayed/replayed subscription events must not reactivate call eligibility.
- Added Account & Privacy controls to the client dashboard for membership cancellation, JSON data export and deletion request submission/status. The dashboard explicitly says that a deletion request is not instant erasure.
- Added regression assertions and SQLite migration/uniqueness coverage to `tests/unified-99-public-checkout.test.py`.
- **Important scope boundary:** this branch implements a deletion-request and controlled fulfillment queue, not unattended erasure of every record in every provider. The request remains `needs_review` until Star69AI completes Retell phone/agent cleanup, connected integration cleanup, Resend and provider data review, backup/retention review, and erasure/anonymization of eligible records. No endpoint falsely reports data erased. Added an admin Account Lifecycle review tab. Admins can move requests through review and mark completion only with an explicit attestation and fulfillment-evidence note. Actual provider/D1/Clerk cleanup remains a controlled manual fulfillment process; this is not an instant automated purge.
- Production D1 migration and Worker deployment are complete; GitHub Pages deployment succeeded. No live Stripe cancellation, customer suspension, Clerk user deletion or customer-data erasure was performed during release.
- Remaining acceptance work: perform authenticated client/admin browser QA using a controlled test account, verify Stripe cancellation and webhook behavior in test mode, and rehearse the full provider cleanup runbook before processing a real deletion request. Keep the live billing feature flag unchanged.


---

# Account lifecycle controls — production release — 2026-12-03

- PR #378 merged to `main` by squash; merge commit: `1ff368c8382fb60fe53bb715429757af505f219c`.
- Production D1 database `avr-trust-lab` (`6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`) now has `avr_account_lifecycle_requests`, its customer/created index, and the partial unique index allowing only one open request per customer and request type. All three migration statements succeeded and the resulting table/index definitions were verified.
- Uploaded merged `cloudflare/platform-worker.js` to production Worker `avr-platform-api`; Worker version `2058fee4-438a-48ad-883d-020122b6e6f5`; deployment `cd12ce4d-3f70-404c-b277-b090a13b8143`; Cloudflare reports 100% traffic on this version.
- Preserved all 40 existing Worker bindings, including secret bindings, D1, AI, rate limiters, and the enabled `CUSTOMER_CONTROLLED_BILLING_ENABLED=true` setting.
- Customer controls: recurring Stripe cancellation (period-end), customer-scoped JSON export, and account-deletion request. Deletion immediately suspends inbound service, revokes public onboarding tokens, schedules linked Stripe renewals to stop, expires pending Stripe checkout sessions, and creates a review request.
- Admin Console includes an Account Lifecycle queue. Completion requires explicit confirmation and fulfillment evidence; final D1 profile/request identifiers are minimized and a final email is attempted. If the email is not delivered, the admin UI instructs manual notice delivery.
- **Deletion remains a controlled fulfillment process, not an instant automatic purge.** Staff must complete the runbook: Retell phone/agent release, connected provider/OAuth cleanup, Resend review, eligible D1 data erasure/anonymization, Stripe saved payment method/profile review, backup and legal-retention review, Clerk identity deletion, and confirmation delivery before marking completed.
- Internal procedure: `docs/ACCOUNT_LIFECYCLE_FULFILLMENT_RUNBOOK.md`.
- CI on PR head `7c683b46ee372c135e894a7388366e0ff1d85a6f`: Unified membership billing validation, Legal readability, and CodeQL all passed.
- No customer deletion, live subscription cancellation, customer billing change, or payment was initiated during deployment. Verify live API health and GitHub Pages publication after this release.

## Phone-number requests — Retell-only manual fulfillment (2026-12-03)

Founder direction: Retell is the only phone-number provider. Do not add Twilio or another provider. Solomon purchases requested numbers directly in Retell and assigns them to the customer's workspace and approved receptionist.

Implementation branch: `feature/global-phone-marketplace-manual-fulfillment-2026-12-03`.

Current branch work:
- Added D1 migration `cloudflare/migrations/20261203_global_phone_marketplace_manual_fulfillment.sql` for tenant-scoped phone-number requests and fulfillment audit fields.
- Replaced the client phone-number disabled notice with a request form for country, area code, number type and notes; added request-status display.
- Added client Worker endpoints to submit and list requests with customer scoping.
- Added admin Worker endpoints to list and update order fulfillment status, record purchased E.164 number and assign-agent reference; admin-only access enforced by existing requireAdmin route group.
- Added Operations Command phone-orders tab for manual fulfillment.
- Updated `docs/COMMAND_CENTER_FEATURE_PARITY_ROADMAP.md` with provider constraints and lifecycle.

Important limitations:
- This is a request/fulfillment workflow, not exact-number inventory search. Retell's documented API can purchase a number by supported country/area-code parameters and returns the number, but it does not expose a supported API for searching unpurchased inventory and presenting exact numbers before purchase.
- The first-release request form currently accepts US and Canada only; do not market this as global inventory. Validate account eligibility, number type, country support and any regulatory requirements in Retell before quoting.
- No Retell purchase is automatically triggered by client requests. No customer billing/charge is connected to this workflow.
- No D1 migration has been applied, no Worker or site has been deployed, and no production data or phone number has been changed.
- Existing demo number +14698193737 remains untouched.
- Founder company-number preference remains separate: Las Vegas 702 with digits beginning 69, 725 fallback. Do not buy without Solomon's approval of exact number and total cost.
- Founder client test workspace has not been created; preserve admin identity and permissions.

Before any merge/deploy:
1. Complete code review and JavaScript syntax checks for client/admin scripts and Worker.
2. Apply migration to a non-production D1 database and test tenant isolation, duplicate-request prevention, status transitions and assignment verification.
3. Test client request submission and Operations Command manual fulfillment end-to-end.
4. Add quote fields and customer approval before any purchase step is treated as authorized; do not purchase from an unapproved request.
5. Confirm current Retell country/type purchase support and provider monthly costs directly in the Retell account.
6. Obtain explicit founder approval to merge and separately to deploy.

Implementation addendum:
- Client can now approve a quoted order only after both provider monthly cost and Star69AI monthly rental price are recorded.
- Admin order queue has provider-cost and Star69AI-price fields in integer cents/month.
- Worker now stores the quoted prices and blocks transition to awaiting_purchase until customer_approved; purchase status must follow awaiting_purchase; assignment and activation require a recorded purchased number.
- The client sees the Star69AI monthly rental quote and an explicit approval action.
- These changes remain branch-only. The migration is not applied; no live number purchase or charge has occurred.

Implementation addendum — competitive benchmark and hardening (2026-12-03):
- Founder confirmed the request/quote/manual Retell fulfillment model.
- Competitive review: HelloAnswer documents an agency-owned Retell account/API key used server-side for provisioning and scoped client portals; VoiceAIWrapper documents a broader provider-agnostic model and says it does not itself provide phone numbers. Star69AI intentionally follows the Retell-only path, not VoiceAIWrapper's multi-provider path.
- Fixed customer quote approval URL parsing; customer approval is tied to the UUID in the route and the authenticated customer's own order.
- Admin cannot set customer_approved directly. That state is only reached through the authenticated customer approval endpoint.
- Added US-only toll-free validation, required the Retell number identifier when recording a purchase, added one-open-request-per-customer database uniqueness, and blocked cross-customer reassignment of already-owned Retell numbers/agents.
- Added `tests/retell-phone-number-orders.test.py` for schema constraints, duplicate request prevention, country/type constraints and worker safety guards. The migration was smoke-tested independently in SQLite; the repository test script and browser/API end-to-end tests have not yet been run.
- Still branch-only: no D1 migration applied, no Worker/site deployment, no Retell purchase, no customer charge, and no merge.

Implementation addendum — client/admin safety and validation:
- Client-facing phone-number copy now hides the underlying Retell provider name, following the white-label pattern benchmarked from HelloAnswer.
- US toll-free is disabled in the customer form when Canada is selected; the Worker and D1 schema also reject Canadian toll-free requests.
- Phone-number page is now included in the client dashboard's hash/deep-link allowlist.
- Split private `admin_note` from customer-visible `customer_message`; clients only receive and display the customer message. Operations Command edits the customer-visible message separately.
- Customer quote approval explicitly states that it authorizes manual purchase/assignment at the displayed monthly rental, but no payment is collected here and billing must be arranged separately before activation.
- Added `.github/workflows/retell-phone-orders-validation.yml` to run Node syntax checks for Worker/client/admin JavaScript and the new SQLite/static safety test on relevant pull requests.
- The latest PR head has GitHub Actions jobs running for phone-order validation, the existing billing schema smoke test, and CodeQL. Wait for all results before changing the PR from draft.

Implementation addendum — final activation gates:
- The manual fulfillment queue now records two explicit operator checks: recurring number-rental billing has been arranged, and an inbound test call has passed. The Worker refuses to mark an order active until both timestamps are present, in addition to a tenant-owned number and approved agent assignment.
- Admin-only notes remain private; customer-facing updates are stored separately in `customer_message` and are the only notes returned by the client order endpoint.
- Added tests for the new activation evidence fields and client-visible message projection. The latest validation workflow is running against these changes.

Implementation addendum — Retell API verification:
- Updated Retell account sync to use the currently documented `POST /v2/list-phone-numbers` endpoint (not GET).
- When the founder records a manual purchase, the Worker now calls documented `GET /get-phone-number/{phone_number}`, verifies the returned E.164 number matches the order, and upserts the verified Retell-owned number into `avr_numbers`. This does not purchase anything.
- Operations Command now uses the existing protected Retell assignment endpoint directly from the phone-order row when moving to assignment_pending or active. The provider update must succeed before the local assignment is recorded.
- Retell's list endpoint returns numbers already in the account; it is not an unpurchased inventory search. Exact-number inventory browsing remains out of scope.

Implementation addendum — validation checkpoint:
- Retell phone-order CI passed: Node syntax checks for `cloudflare/platform-worker.js`, `client/client.js`, and `admin/admin.js`, plus the SQLite/static safety test.
- Existing unified membership billing validation also passed on the same code commit.
- CodeQL is still running after a rerun; do not mark security review complete until its final result is green.
- Remaining release gates: non-production D1 migration application, authenticated customer/admin browser walkthrough, tenant-isolation and provider-failure testing, inbound call verification, and separate founder approval to merge and deploy.

# Cloudflare Pages preview verification and release policy — 2026-12-04

- Founder confirmed the Cloudflare Pages preview works for homepage, pricing, demos, client portal and admin portal. This is founder-reported visual confirmation, not independent responsive/browser automation QA.
- Latest recorded migration-branch deployment: `ebc32089-ab58-406d-bb90-51fde68177bb`, stage `deploy` successful; preview: `https://infra-cloudflare-pages-front.star69ai-web.pages.dev`. Pages project `star69ai-web` is connected to `hisjarman/star69ai`, production branch `main`, root output, no build command.
- PR #385 remains OPEN and NOT MERGED: https://github.com/hisjarman/star69ai/pull/385. Recorded head: `1629e2c8ea0cd99df7813c4259eef39bdc282cc6`; Pages validation and CodeQL passed for that head. Recheck the current head and checks before merge. Explicit founder merge approval is still required; the standing auto-deploy preference is not merge approval.
- Custom domains are not attached to Pages. Apex still uses the four proxied GitHub Pages A records; `www` still points to `hisjarman.github.io`. No production DNS cutover occurred. Keep GitHub Pages serving production until separately approved cutover and acceptance tests.
- Standing release policy requested by founder: after an explicitly approved merge to `main`, GitHub-to-Cloudflare Pages integration should automatically deploy frontend changes; verify the resulting production deployment before calling it live. This policy is not proof that a post-merge production deployment has been tested.
- Pages deploys only the frontend. Worker/API releases and D1 migrations remain separate controlled releases; never assume a Pages deploy publishes Worker code or applies migrations. DNS, billing, auth, customer data, secrets and provider settings are never changed automatically as part of a frontend release.
- The `pages.dev` preview is not an approved authenticated integration origin. Worker CORS and human-verification hostname checks are configured for canonical `star69ai.com` origins. Do not weaken those controls to make preview auth work.
- Before cutover: perform independent responsive/browser QA at 360px, 768px and 1280px; validate auth, API/CORS, forms and integrations on an approved origin; obtain explicit approval for PR merge and separate approval for apex/www DNS cutover; run production smoke tests and retain rollback capability. Preserve mail, Clerk and Worker DNS/routes.


# Cloudflare Pages production deployment — 2026-12-04

- Founder explicitly approved merging PR #385. PR #385 was squash-merged into `main`; merge commit: `c6cc0a359cf8b08e19a1a10f263450523118bb40`.
- Pre-merge GitHub Actions checks on PR head `eec508020e935a2bd157c24dbf29c6e36c283e24` passed: Cloudflare Pages static-site validation and CodeQL.
- Cloudflare Pages Git integration automatically triggered a PRODUCTION deployment from branch `main` for merge commit `c6cc0a359cf8b08e19a1a10f263450523118bb40`. Deployment ID `f3758529-abf4-4b4f-88f9-15a455ff8f29`, URL `https://f3758529.star69ai-web.pages.dev`; all five stages (queued, initialize, clone_repo, build, deploy) completed successfully. This verifies automatic production deployment on an approved merge.
- GitHub push workflow status at last check: Cloudflare Pages static-site validation passed; CodeQL was still in progress. Recheck final CodeQL status before recording it as passed.
- Cloudflare Pages custom domains list remains empty. Apex `star69ai.com` still has four proxied GitHub Pages A records (`185.199.108.153` through `185.199.111.153`); `www.star69ai.com` remains a proxied CNAME to `hisjarman.github.io`. No DNS records were changed. GitHub Pages therefore remains the public production site for the branded domain; the Pages deployment is live at its deployment-specific `pages.dev` URL only.
- Independent browser/responsive QA was not completed. Attempted external retrieval of the deployment URL was unavailable in this environment; founder's earlier preview confirmation is not independent QA. Authenticated API/CORS and form/integration testing remain outstanding.
- Next controlled steps: independently verify static routes and responsive layouts at 360px/768px/1280px; validate authentication, Worker CORS, human verification and forms on an approved canonical origin; then request separate explicit founder approval before adding custom domains or changing apex/www DNS. Preserve MX, SPF, DKIM, DMARC, Clerk and Worker routes. Do not weaken CORS/hostname controls for pages.dev.
- The approved merge did NOT deploy Worker code or apply D1 migrations. Worker/API releases and D1 migrations remain separate controlled operations. Billing, customer data, secrets and provider settings were not changed.


# Cloudflare Pages release verification follow-up — 2026-12-04

- Rechecked GitHub Actions for merge commit `c6cc0a359cf8b08e19a1a10f263450523118bb40`: Cloudflare Pages static-site validation completed successfully. The CodeQL job had initially been cancelled; it was rerun and then completed successfully, including the `Perform CodeQL analysis` step. Both required workflows are now green.
- Rechecked Cloudflare Pages project `star69ai-web`: GitHub source remains `hisjarman/star69ai`, production branch `main`, root directory `/`, no build command, output directory `/`. Latest production deployment is `5674c2fe-ca82-40ae-9221-e1f20804dbf4`, URL `https://5674c2fe.star69ai-web.pages.dev`, triggered by push of handoff commit `2eaea1a673b1c77cee5f44ee74f71efe43635497`; all deployment stages succeeded.
- Independent Cloudflare Browser Rendering checks confirmed homepage HTML delivery at 360px, 768px and 1280px; pricing page and demos page returned rendered HTML at 1280px; client portal returned rendered HTML at 1280px with Clerk/login references and the shared readability stylesheet present. The homepage responsive DOM measurements at 360px and 768px showed document/body widths equal to the viewport (no horizontal overflow) and the navigation menu button present.
- Visual captures were inspected at 360px and 768px. A 1280px capture was limited to the top header region; full desktop visual QA remains incomplete. The admin portal route was not independently checked because Browser Rendering rate limits interrupted the remaining request.
- The homepage HTML includes a form, but no form submission was performed. No authenticated client/admin login, API/CORS, human-verification, tenant-isolation, or provider integration tests were performed; the Pages preview remains an unapproved origin for authenticated API flows. Do not weaken CORS or hostname checks to make preview auth work.
- Rechecked Pages custom domains: still only `star69ai-web.pages.dev`; no custom domains are attached. Production apex records still point to GitHub Pages A records and `www` still points to `hisjarman.github.io`. MX, SPF, DMARC, Resend DKIM, Clerk records and Worker routes were left unchanged. No DNS changes were made.
- Remaining release gates: full 1280px responsive visual review; admin route verification; authenticated client/admin walkthrough and API/CORS/human-verification tests on an approved canonical origin; form submission verification; then separate explicit founder approval to attach `star69ai.com` and `www.star69ai.com` to Pages and perform the apex/www DNS cutover. Preserve rollback to GitHub Pages until post-cutover smoke tests pass.
- The Pages deployment still publishes only static frontend files. No Worker source, D1 migration, Stripe/PayPal catalog, customer record, secret, Clerk configuration, Retell setting or live billing behavior was changed by this verification.


# Cloudflare Pages QA correction — 2026-12-04

- Follow-up to the prior QA note: the admin portal was subsequently verified on the latest Pages deployment at `/admin/`; it returned the expected Star69AI Command Center document with Clerk/login references and the shared readability stylesheet. A 360px DOM check showed document/body widths of 360px (no horizontal overflow).
- Homepage responsive DOM measurements are now confirmed at all required widths: 360px, 768px and 1280px. In each case document/body width matched the viewport, and the global navigation menu control was present.
- The client portal contains the required `width=device-width,initial-scale=1` viewport declaration. An initial 980px reading was caused by Cloudflare Browser Rendering exposing desktop `navigator.userAgentData.mobile=false` despite mobile emulation; the app correctly entered its desktop-mode branch for that test UA. After removing that test-only class to emulate mobile client hints, the 360px client portal layout measured 360px document/body width and was visually inspected. This is not a substitute for testing on a physical iOS/Android device.
- The admin portal also returned rendered HTML at 1280px and was checked at 360px for overflow. Pricing and demos both returned rendered HTML at 1280px. The project hostname `https://star69ai-web.pages.dev/` also returned the homepage successfully.
- CodeQL for the handoff-verification commit `ae7e1eff0c3e1ac3da9a350312bafe80caed3953` has now completed successfully. The earlier merge-commit Pages validation and CodeQL checks are also green.
- No application code or configuration was changed during these checks. No DNS, custom-domain, Worker, D1, auth, billing, customer-data or provider changes were made.
- Still outstanding: physical-device mobile testing; full desktop visual review beyond the captured header; authenticated customer/admin sign-in and API/CORS/human-verification flows on the canonical origin; real form submission/confirmation; and separate explicit founder approval before attaching `star69ai.com` and `www.star69ai.com` to Cloudflare Pages and changing only the apex/www web DNS records. Preserve all mail, Clerk and Worker records and retain GitHub Pages rollback until smoke tests pass.


# Approved Cloudflare custom-domain cutover — 2026-12-04

- Founder explicitly approved the production cutover of both `star69ai.com` and `www.star69ai.com` to Cloudflare Pages.
- Added both custom domains to Pages project `star69ai-web` using the Pages custom-domain API. Domain IDs: apex `03e861c0-8fc5-4348-8d15-864911411af6`; www `2cf7b2dc-abe3-494f-916f-3c46686160aa`.
- Replaced only website DNS records: removed the four apex GitHub Pages A records; created apex CNAME `star69ai.com -> star69ai-web.pages.dev`; updated existing www CNAME `www.star69ai.com -> star69ai-web.pages.dev`. Both CNAMEs are currently DNS-only (`proxied=false`) while Pages HTTP certificate validation completes.
- Pages API reports ownership verification active for both domains, but overall custom-domain status remains `pending` and HTTP validation remains `pending`. Do not call the domain cutover fully complete until Pages reports both domains active and both hostnames pass HTTPS smoke tests.
- Browser Rendering confirmed `https://star69ai.com/` serves the expected Star69AI homepage and `http://star69ai.com/` redirects to HTTPS. A request to `www.star69ai.com` was rate-limited by Browser Rendering; www HTTPS behavior has not yet been independently confirmed.
- The Pages project's project-level domains field still listed only `star69ai-web.pages.dev` at the last check; custom-domain activation has not yet completed.
- Preserved all apex MX and SPF TXT records and the www Google Search Console TXT verification record. No Clerk, Resend DKIM/DMARC, Worker routes, application code, D1, billing, customer data, or provider settings were changed.
- Next: wait for Pages HTTP validation / Google certificate issuance; recheck custom-domain status; verify HTTPS for both apex and www; verify canonical/redirect behavior and core homepage/pricing/demo/portal routes on the custom hostnames; then optionally enable Cloudflare proxy on the CNAMEs after Pages activation (Cloudflare Pages supports proxied custom-domain CNAMEs). Preserve GitHub Pages rollback details until smoke tests pass.


# Admin customer operations efficiency — 2026-12-04 — REVIEW REQUIRED

- Working branch: `feat/admin-customer-operations-efficiency-2026-12-04`, based on current `main`. This is a source-only proposal; do not merge without explicit founder approval.
- Improved the existing authenticated Customer Accounts panel with client-side search across business name, email, contact, phone and customer ID; account-status and plan filters; 25/50/100-row pagination; result counts; and CSV export of all matching rows (not only the current page).
- CSV output quotes fields and neutralizes formula-leading values to reduce spreadsheet formula-injection risk. Search/filter/pagination operate on the already authorized customer list and introduce no new API route or data access.
- Existing customer status, allowance and workspace actions remain in place. No customer record, plan, subscription, payment, provider configuration, Worker, D1 schema/data, secret or DNS setting is changed by this UI work.
- Validation: the admin contract test is extended to require the new controls and client-side behaviors; run Node syntax checks for `admin/admin.js` and `cloudflare/platform-worker.js`, Python contract tests and CodeQL on the PR.
- Still required after review/merge: authenticated admin walkthrough, test search/filter/pagination/export with representative records, keyboard/screen-reader review, and responsive visual checks at 360px, 768px and 1280px. Source tests do not prove live admin acceptance.


# Baseline production-readiness repository audit — 2026-12-04 — PR REVIEW REQUIRED

- Preserved the founder-provided Codex audit snapshot at `docs/audits/STAR69AI_PRODUCTION_READINESS_AUDIT.md`.
- Audit type: strictly read-only repository/source review. It reviewed checkout `main` at commit `3ddf5a3` (full SHA `3ddf5a3ebcffcf79832c9cadf5b2214a086f5bb2`), immediately before the engineering-standard merge that added root `AGENTS.md`.
- Findings recorded in the snapshot: no CRITICAL finding verified; HIGH findings cover intentionally closed customer-controlled checkout and the separation between demo-agent provisioning and live-service fulfillment; MEDIUM findings cover manual multi-provider account deletion, unverified provider-side call-data retention/history, lack of independent production configuration verification, and the limits of automated tests; LOW finding covers uncompleted visual/accessibility/responsive acceptance.
- Audit limitations are preserved verbatim in substance: no tests were run, no provider APIs or production endpoints were contacted, and no live secrets, provider settings, production database, deployed source, or customer state were independently inspected.
- This is a historical baseline, not a live certification and not proof of current production state. Reassess mutable findings against current source and authorized operational evidence before acting on them.
- Prioritized next investigation: customer onboarding and live receptionist fulfillment, while keeping customer-controlled checkout fail-closed until all documented provider-backed and acceptance gates pass.
- Documentation-only change: no application code, customer data, billing, provider settings, Cloudflare production services, D1, DNS, or secrets changed. No tests or deployments performed by this documentation change.
- Root `AGENTS.md` is now present on `main` following PR #394; this audit snapshot records the checkout that preceded that merge.



## 2026-12-04 — Demo-first website funnel and admin customer workspace creation

**Status: implementation committed to branch `fix/demo-funnel-admin-customer-create-2026-12-05`; review and CI pending. This work is not merged or deployed.**

### Admin customer creation — root cause and correction
- Confirmed the admin form submitted `POST /api/admin/customers`, but `cloudflare/platform-worker.js` had no POST handler for that path. The Worker authenticated the administrator, matched no route, and returned its explicit `404 admin_route_not_found` fallback. This was a missing route, not a Clerk session or email-validation failure.
- Added the missing POST handler behind the existing `requireAdmin` guard. It validates input, rejects duplicate customer emails, and accepts an optional Clerk user ID only when Clerk confirms that the supplied ID's primary email is the same verified address entered in the form.
- Creation inserts a **pending workspace only** (`status='pending'`, no plan, zero included minutes). It does not invite or create a Clerk user, provision an AI agent, assign or buy a phone number, activate call routing, create a subscription, or collect payment. When no Clerk ID is supplied, the existing `customerFor()` verified-email linking behavior attaches the workspace when the customer first signs in.
- The route uses a duplicate guard in the insert as well as a pre-check, audits the workspace creation, and returns the created customer ID. Duplicate email and already-linked identity errors have conflict responses. Admin UI copy now clearly distinguishes a pending workspace from an activated customer.

### Website and demo-request funnel
- Reduced the initial homepage panorama to a responsive 126–260px desktop band (126–178px on mobile) while preserving the later arrival animation. This is intended to bring the primary hero action above the first viewport much sooner; final browser measurement remains required.
- Rewrote the homepage hero support copy to explain the managed receptionist offer in plain language, changed the main CTA to **Request a custom demo**, and removed hero claims about call insights and reviewed recommendations that are not currently enabled under the privacy hardening.
- Rebuilt the top of `get-started.html` around a five-field request (name, business email, phone, business name, industry). It posts to the existing public `POST /api/demo-requests` endpoint with `discoveryComplete=false`, which creates a demo-request record only. It does not create a customer account, subscription, or payment.
- The longer discovery questionnaire remains available in a collapsed optional section. The Discovery Coach is lazy-loaded within that optional section. The detailed form's own submission, consent, and Formspree backup behavior are retained. The short form does not silently fall back to a second processor if the API is unreachable; it shows an error and asks the visitor to retry or contact support.

### Files changed
- `cloudflare/platform-worker.js`
- `admin/admin.js`, `admin/index.html`
- `index.html`, `homepage-first-impression.css`
- `get-started.html`, `app.js`, `contact.css`
- `tests/admin-console-contract.test.py`

### Validation and production boundary
- Added contract checks for the protected POST route, verified Clerk identity matching, duplicate-email handling, pending-only side-effect boundaries, the compact demo request, optional full discovery form, and homepage hero copy/layout.
- No production customer was created, no live website form was submitted, no D1 data was changed, and no Worker/Pages deployment was performed in this task.
- Next gates: run the GitHub admin-console validation workflow; review the branch diff; verify the public form and admin creation path in a safe staging environment; then perform the signed-in admin and mobile/desktop browser acceptance checks after an approved deployment. Do not enable checkout or mark onboarding open as part of this work.


## 2026-12-04/05 — PR #396 production release record

- PR #396, **Fix admin customer creation and streamline demo requests**, was approved by the founder, marked ready for review, and squash-merged to `main` at commit `3431e9f63f6dd18da761ab414a1a8404a879bfc9`.
- All eight PR validation workflows completed successfully: Admin Console validation, CodeQL, call-data privacy validation, legal readability, Retell phone-order validation, unified membership billing schema smoke test, protected homepage shell, and Cloudflare Pages static-site validation.
- Cloudflare Pages production deployment `008e2928-39a9-4a9b-991a-cb030d53e225` completed successfully for the exact merge commit above. Production project: `star69ai-web`; root directory deployment.
- Cloudflare platform Worker `avr-platform-api` was uploaded from the merged `main` source and is serving the new version at 100% traffic. The deployment's version 114 records commit `3431e9f63f6dd18da761ab414a1a8404a879bfc9`; version ID `4aa8f7bb-9ac4-4a99-8ef8-749877075305`. Existing Worker bindings were preserved with the repository's deployment workflow's `keep_bindings` policy. No D1 migration or production data mutation was performed.
- The live `/get-started.html` page was fetched through Cloudflare Browser Rendering after deployment and returned the updated “Request a Custom Demo” page HTML. Browser Rendering rate-limited subsequent homepage and Worker health-page checks; do not mark those checks as passed.
- **Still required:** signed-in administrator browser acceptance of pending customer workspace creation (including duplicate email and verified Clerk identity cases); real demo form acceptance using a controlled test lead and confirmation that it reaches the admin queue; desktop/mobile visual acceptance at 360px, 768px and 1280px; and public homepage/Worker health smoke tests. No customer workspace, demo lead, payment, phone order, AI agent, or live call route was created or activated during this release.
- Checkout remains closed. Pending workspace creation is not customer activation or proof that Star69AI is ready to onboard paying customers. Do not claim end-to-end production acceptance until the outstanding checks above are completed.


## 2026-12-05 — Founder approval of complete minute-bundle price ladder

- Historical minute-rate experiments are superseded. Current Minute Vault price is $0.33 per base minute for any whole-minute quantity; 600+ earns 10% bonus and purchased/bonus minutes never expire.
- Expanded the source migration to update all five existing draft/non-public bundle rows and insert the 2,500-minute row as draft/non-public. Catalog entries remain unavailable for purchase; no Stripe Price is created and no public flag/status is activated.
- Updated the fair-pricing launch plan to distinguish founder-approved draft amounts from verified unit economics. The 1,200- and 2,500-minute rates still require real provider-invoice and contribution-margin validation before any live sale. If the margin floor is not met, return to the founder rather than silently changing approved prices.
- Branch: `pricing/50-minute-bundle-049-2026-12-05`. PR #400 is the review vehicle. This is source-only work: no merge, D1 production migration, Worker deployment, Stripe/PayPal setup, public price page, checkout activation, customer balance or billing behavior changed.
- Separate work remains for the optional $5 prepaid PAYG top-up and its payment-provider decision; this bundle approval does not implement or authorize that separate wallet feature.


## 2026-12-05 — Production release: live minute-bundle catalog

- Founder explicitly approved merge and production activation of the six minute-bundle prices and the $99/month membership needed for initial customer-controlled checkout.
- PR #400 merged by squash. Merge commit: `f3671398605836adc8b4a321cad108e96b6dde9a`.
- Cloudflare Pages production project `star69ai-web` deployed that main commit successfully. Production URL: `https://star69ai.com`; deployment id `550db293-26d7-41af-9875-4f0326448050`.
- Production D1 database `avr-trust-lab` was backed up with a completed D1 export immediately before catalog changes; pre-change time-travel bookmark: `00000241-00000004-00005138-809d4708155ec68a0a7a653c97cbae31`. Export task completed at bookmark `00000242-00000000-00005138-e6d6f858c217c65165f4daa9bb069ca7`.
- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- Live Stripe prices created, verified, activated and linked in D1:
  - 50 min $24.50: product `prod_VjCf6O8RVSW1IS`, price `price_1UjJbrHY3UnchZwdI2YKQpvC`
  - 100 min $45: product `prod_VjCfDrmB00euM8`, price `price_1UjJbtHY3UnchZwduNjsipZ3`
  - 300 min $110: product `prod_VjCf0psoH0LLLK`, price `price_1UjJbvHY3UnchZwdyFWrzzGL`
  - 600 min $160: product `prod_VjCfWuD5xecohh`, price `price_1UjJbxHY3UnchZwd0azxrlom`
  - 1,200 min $250: product `prod_VjCfjhnfZxCqqC`, price `price_1UjJbzHY3UnchZwdpnLAtpzb`
  - 2,500 min $475: product `prod_VkpGS1Lb20i1Yu`, price `price_1UjJc0HY3UnchZwdDjTBreiq`
- The previous live prices for 50/100/300/600/1,200 minutes were deactivated after new prices were verified. Products now use the new prices as default_price.
- Live Stripe webhook endpoint exists and is enabled at `https://avr-platform-api.hisjarman.workers.dev/webhooks/stripe`, with checkout completion and payment events enabled.
- Cloudflare Worker `avr-platform-api` already had `CUSTOMER_CONTROLLED_BILLING_ENABLED=true`. Added secret binding `CUSTOMER_CONTROLLED_BILLING_LAUNCH_APPROVED=true`; Cloudflare created a new 100%-traffic Worker deployment `b1c2a173-9e47-4c87-9b60-96e26f7b51c3` / version `a61d17f7-4317-4fde-b02e-024073f3afd8`.
- Verified production D1 counts before launch were zero customers, zero minute-bundle purchases, zero customer-controlled checkout intents and zero memberships. Therefore there were no existing customer subscriptions or bundle purchases to migrate.
- Important remaining validation: no customer account exists to exercise authenticated signup/checkout end-to-end or complete a real payment/call. Do not claim an end-to-end customer purchase test passed. First customer should be treated as a monitored launch validation; confirm successful PayPal $69 setup payment, Stripe $99 membership + chosen bundle, webhook credit, minute balance, and inbound call gating before relying on production service.
- Provider-cost margin for 1,200/2,500-minute bundles has not been independently verified. These prices are live by founder instruction; obtain actual Retell/telephony invoice data and monitor contribution. Pause a bundle if observed cost makes it unsustainable.
- The separate $5 prepaid PAYG wallet/top-up feature is not part of this release; its payment flow and exhaustion policy still require a separate verified implementation.
- Source migration updated to reflect production Stripe IDs and active/public catalog state. Branch: `release/live-minute-bundles-2026-12-05`; follow-up PR documents reproducibility. The source migration must not be applied to a different Stripe account or staging D1 without substituting the correct account's product/price IDs.


# Flex prepaid rate correction — 2026-12-05 — IMPLEMENTED ON BRANCH / DEPLOYMENT PENDING

- Founder requested the remaining production billing discrepancy be fixed and deployed. The latest approved Flex rate is **$0.49 per started minute**, with a $5 minimum prepaid PayPal top-up and no postpaid billing.
- Audit found the Flex Worker reservation math, call-end debit, customer API response, admin wallet API, signup metadata and client portal still used $0.65/minute. Updated these references to one Worker constant (`FLEX_RATE_CENTS_PER_MINUTE=49`), including reserve capacity, actual usage debit, eligibility threshold, customer/admin API responses and setup metadata. Updated client portal rate display and disclosure to $0.49.
- The existing PayPal top-up flow is present in source: $5 minimum, $5 increments, maximum $500; server-created order; authenticated capture; verification of order/customer/reference/status/currency/exact amount; and wallet-ledger credit. This is source inspection, not a successful real payment test.
- Updated `project-context/FLEX_PAYG_IMPLEMENTATION.md` to remove obsolete manual-credit and $0.65 claims and document current source behavior. Added a regression test for rate consistency, $5 top-up constraints, prepaid-only charging and the fail-closed ingress switch.
- Branch: `fix/flex-prepaid-rate-049-2026-12-05`. Production deployment remains pending until CI and review pass. Do not enable `PAYG_INGRESS_GATE_ENABLED` or activate Flex numbers as part of this rate correction; controlled inbound-call, low-balance and concurrency acceptance tests remain mandatory.
- No production customer, wallet, ledger, PayPal transaction, phone assignment, D1 data or live billing record is changed by this source correction.


---

# Governing product blueprint and cross-agent instructions — 2026-12-05 — DOCUMENTATION BRANCH / REVIEW REQUIRED

- Added `docs/STAR69AI_INDUSTRY_EXPECTATIONS_BLUEPRINT.md` as the governing target standard for Star69AI's complete managed-receptionist lifecycle: discovery, enrollment, identity, payments, business discovery, agent configuration, testing and customer approval, phone provisioning, live calls, Mission Control, administration, billing, privacy/security, reliability, support and recovery.
- Added cross-agent repository instructions: root `AGENTS.md` links the governing blueprint for Codex and compatible coding agents; `GEMINI.md` and `.agent/rules/star69ai-blueprint.md` provide Gemini/Google Antigravity project guidance.
- All instructions require evidence-backed audits, preservation of the current architecture, regression testing, explicit distinction between implemented/deployed/enabled/tested/customer-accepted, and founder approval before merges, production changes, feature activation, provider purchases or customer/payment mutations.
- Branch: `docs/industry-expectations-blueprint-2026-12-05`. Documentation-only change. No application code, tests, D1, Worker, Pages deployment, provider configuration, billing, customer records, phone numbers, secrets or production settings were changed.
- The blueprint is a target standard, not evidence that every capability exists. The next work item is a read-only, repository-wide and production-evidence gap audit against its requirements, followed by a prioritized implementation plan. Do not begin broad implementation until the audit is reviewed.
- This branch has not been merged to `main` or deployed. Other tools will see these instructions when they open this branch or a merged copy; tool-level enforcement is not guaranteed, so contributors must be instructed to use the repository's current branch and read the files above.


## 2026-12-05 — PR #403 merge correction

- Correction to the earlier “DOCUMENTATION BRANCH / REVIEW REQUIRED” entry: PR #403 was subsequently squash-merged to `main` at commit `7880ffc0022bb2f603c47dd606f8271a7d868b22`. The industry blueprint and cross-agent instructions are present on `main`; the prior statement that the branch was not merged is historical and superseded by this correction.
- PR #403 changed documentation/instructions only. No application deployment was manually requested or performed as part of that merge.

## 2026-12-05 — Minute Vault and Call Shield corrective implementation — branch review pending

- Founder authorized implementation on a dedicated branch only; no merge, deployment, production setting change, provider action, payment, phone operation or production data mutation is authorized by this work.
- Branch: `fix/minute-vault-permanent-carryforward-and-call-shield-2026-12-05`.
- Worker source changes: Call Shield screening exceptions and duplicate events without an explicit `allowed` decision now reject inbound calls; legacy included-minute banking changes from 50% to 100%; legacy vault balances are preserved rather than deleted at cancellation/account closure; customer-controlled included-minute expiry is disabled; and reservation/balance queries include all active carried-forward periods even after their original paid-month end.
- Customer-facing source changes: pricing/checkout/portal copy now states that unused included and purchased minutes carry forward without a cap or expiration, including after cancellation; active membership remains required to use the receptionist. The 50-minute bundle is corrected to $24.50 ($0.49/minute). The pricing page no longer lists taxes as an extra line item.
- Documentation: README catalog status now distinguishes the active/public monthly membership and six bundle catalog entries from the draft prepaid offers, while correctly retaining the checkout acceptance gate.
- Validation still required: add/execute regression tests, run Worker/client syntax checks, inspect the full diff, verify every SQL placeholder/bind count, verify all customer-facing and legal wording, and check CI. This branch is not merged or deployed. No real customer or balance data was changed.


## 2026-12-05 — PR #404 validation checkpoint

- PR #404 is open and ready for review: https://github.com/hisjarman/star69ai/pull/404. Current implementation branch head at this checkpoint: `b59c481577d1ac1c6113e60850e67606933cee63`.
- Passed on this PR head: Worker/client JavaScript syntax; Minute Vault permanent-carry-forward and Call Shield fail-closed regression checks; unified membership/public onboarding regression checks; Cloudflare Pages static-site contract; legal readability; call-data privacy; admin console; Retell phone-order; Flex prepaid pricing; and optional Retell add-on catalog validation.
- Cloudflare automatically created a **branch preview only** for the PR: https://fix-minute-vault-permanent-c.star69ai-web.pages.dev (deployment ID `de41c754-4f1f-4982-8cc9-c58e3c9b4b83`). This is not the production custom domain. No Worker deployment, production Pages deployment, D1 mutation, billing/provider action or customer operation was initiated by this work.
- CodeQL Security Analysis was still running at the checkpoint; re-check the latest PR head before approval.
- The PR remains unmerged. No production release is authorized. The existing standalone draft PR #398 still overlaps the Call Shield portion; PR #404 combines that correction with the Minute Vault fix.
- Regression tests are source-contract checks plus syntax and existing repository workflows; they do not replace controlled D1 integration tests, a real sandbox call, authenticated customer browser acceptance, billing reconciliation or legal counsel review.


## 2026-12-05 — Admin Console operations manual — DOCUMENTATION BRANCH / REVIEW REQUIRED

- Added `docs/knowledge-base/ADMIN_CONSOLE_OPERATIONS_MANUAL.md`, a source-backed operating guide covering all current Admin Console tabs, controls, workflows, safety boundaries, provider-impacting actions, read-only views, pricing catalog, lifecycle fulfillment, troubleshooting and operating cadence.
- Updated the knowledge-base index to list the manual for founder/operator use.
- Reviewed current `admin/index.html`, `admin/admin.js`, `admin/billing-catalog.html`, `admin/billing-catalog.js`, README, AGENTS instructions, industry blueprint, Founder Operations Playbook, Call Shield manual, Account Lifecycle runbook and Security Monitoring runbook.
- Recorded two source discrepancies for operator safety: the customer plan selector still labels Flex at $0.65/minute although the newer handoff specifies $0.49 per started minute; the per-agent “Open optimization workbench” shortcut has a mismatched data attribute. The manual warns operators not to rely on either control until corrected.
- Branch: `docs/admin-console-operations-manual-2026-12-05`. Documentation-only. No application code, customer data, D1 migration, billing/provider state, Retell resource, Worker, Pages deployment, secret, DNS or production setting was changed.
- Not verified by this documentation task: authenticated production browser walkthrough, every button's live behavior, responsive visual QA, payment acceptance, real Retell call routing or full customer lifecycle acceptance. This manual is source-backed operating guidance, not proof that onboarding is ready.
- Review the branch and PR, run the relevant documentation/source checks, then obtain founder approval before merge.


## 2026-12-05 — Read-only production acceptance snapshot after PR #404

- Cloudflare Pages project `star69ai-web` reports production branch `main`, with `star69ai.com` and `www.star69ai.com` attached. The latest production Pages deployment observed was successful for merge commit `7f5c8d03cebd9c062a8612604e8a1b193489ff03` (PR #404).
- Cloudflare Worker `avr-platform-api` latest deployment observed was serving 100% traffic on version `2d1a60d3-0440-42c3-8999-f285e81aa5c8`, uploaded from the PR #404 Minute Vault / Call Shield correction. No Worker deployment was performed by this audit.
- PR #405 Admin Console manual preview deployment completed successfully for head commit `cfb8009431f50834b8d3f9f06734b5fec2542dff`; it is a preview only. No production Pages deployment occurred from PR #405.
- Read-only production D1 aggregate counts: customers 0; memberships 0; paid onboarding records 0; calls 0; phone-number orders 0; support tickets 0; billing checkout intents 0; minute-bundle purchases 0; Flex wallets 0; demo requests 5. No customer PII was retrieved.
- Read-only production D1 catalog inspection showed the $99 monthly membership and six minute bundles active/public with Stripe product and price IDs. Six- and twelve-month prepaid membership rows remain draft/non-public with no Stripe product/price IDs.
- **Launch-state discrepancy requiring reconciliation:** README says customer checkout remains closed pending complete acceptance, but production D1 catalog rows are active/public. The Worker has `CUSTOMER_CONTROLLED_BILLING_ENABLED=true` and a `CUSTOMER_CONTROLLED_BILLING_LAUNCH_APPROVED` secret binding is present; the secret value is not exposed by Cloudflare settings inspection. Presence of a secret binding and active catalog rows do not prove the effective gate value or a successful checkout. Do not accept payments or advertise checkout as open until the effective server-side gate and a controlled end-to-end customer purchase are verified.
- No authenticated customer/admin browser journey, live Stripe or PayPal transaction, phone purchase, Retell agent/customer assignment, external inbound call, customer data write or production configuration change was performed. These acceptance gates remain NOT TESTED.


## 2026-12-05 — Admin Console Flex rate and optimization shortcut correction — BRANCH / PR REVIEW REQUIRED

- Founder approved correcting two Admin Console defects identified in the source audit.
- Updated all stale Admin Console Flex labels to **$0.49 per started minute**, matching the Worker constant; wallet estimated-minute display now divides balance cents by 49 rather than 65.
- Repaired the per-agent **Open optimization workbench** action. It now reads the button's actual agent ID, selects that agent in the workbench, scrolls the workbench into view and focuses the selector. It does not publish or modify a Retell prompt.
- Branch: `fix/admin-flex-rate-and-workbench-2026-12-05`. Application source changes only; no merge or production deployment is authorized by this work.
- Validation required: JavaScript syntax, Admin Console source-contract/regression checks, diff review, CI and PR review. Confirm the shortcut only navigates/selects and does not invoke prompt publication. No production data, billing settings, wallets, Retell agents, D1, Worker or Pages deployment was changed.


## 2026-12-05 — Autonomous development agent foundation — BRANCH / PR REVIEW REQUIRED

- Founder approved the recommended no-Codex, no-Workers-upgrade architecture for autonomous Star69AI development.
- Corrected the master directive's obsolete production-hosting statement: production website is Cloudflare Pages, repository `main` is the Pages production branch, and Cloudflare Workers remain the backend on the current Free plan.
- The approved architecture is a separate `star69ai-dev-agent` Cloudflare Worker using a Workers AI binding for bounded task planning/analysis, GitHub APIs for repository coordination, and GitHub Actions hosted runners for actual shell commands, builds and tests. The Worker is an orchestrator, not a Linux shell. Cloudflare Containers are excluded because they require a paid Workers plan.
- The existing GitHub Actions Worker deployment workflow from PR #392 is already present on `main`; do not duplicate it. It targets production `avr-platform-api` and must not be repurposed as the development agent runner.
- Development agent must use a separate task ledger and least-privilege GitHub credential, operate only on isolated feature branches, create PRs, and never merge to `main`, deploy production, mutate production D1, change billing, or perform live Retell/phone/customer actions. All provider-impacting operations remain human-approved.
- Initial rollout is staged: (1) documentation/architecture correction; (2) isolated Worker + task ledger; (3) GitHub Actions runner and allowlisted command contract; (4) dry-run against a disposable task; (5) bounded scheduled execution after a successful dry run. Every run must record its prompt/task, branch, commit, commands, test results, PR, and stop reason.
- No Cloudflare Worker, D1 database, GitHub secret, Pages setting, production code, customer data, billing configuration, DNS, or production deployment was changed in this foundation step.
- Branch: `ops/autonomous-dev-agent-foundation-2026-12-05`. This entry is a dated record of the foundation work, not evidence that the autonomous agent is deployed or operational.

---

# Autonomous PR merge delegation — 2026-12-05 — POLICY UPDATE IN REVIEW

- Founder explicitly delegated authority to the Star69AI autonomous development agent to review, approve internally, and merge eligible low-risk PRs without per-PR founder approval.
- The delegation is intentionally narrow: non-runtime documentation/internal notes and explicitly allowlisted maintenance only, with all required checks green, a complete diff review, no unresolved comments/conflicts, a fixed expected head SHA, and a recorded audit decision.
- Application/runtime or production-output changes, Cloudflare Pages/Worker releases, security/authentication/privacy, billing/payments, D1/customer data, Retell/telephony, legal/compliance, DNS/secrets, GitHub workflow/permission changes, dependencies with runtime impact, destructive actions, and uncertain scopes remain founder-approval gates.
- The agent must never bypass branch protection, required checks, required reviews, or environment protections. If GitHub requires a human review the automation cannot legitimately supply, it must stop.
- This is a documentation policy change only. No agent Worker, GitHub App/token, runner, schedule, production resource, or repository protection setting has been configured by this entry.


# Autonomous development agent — 2026-12-05 — RUNNER FOUNDATION PR OPEN

- Founder authorized implementation of the separate development agent using the approved no-upgrade architecture. The development-only Cloudflare Worker `star69ai-dev-agent`, isolated D1 task ledger, `GITHUB_TOKEN`, and `AGENT_API_TOKEN` are provisioned. The Worker is separate from production `avr-platform-api` and has no production bindings.
- Working branch: `feat/autonomous-dev-agent-runner-foundation-2026-12-05`.
- Added source-controlled Worker code at `cloudflare/dev-agent-worker.js`. It retains authenticated task intake/list/detail/cancel behavior and adds a narrowly allowlisted documentation-only dry-run task plus GitHub `repository_dispatch` coordination. It rejects all other task classes from this initial runner.
- Added `.github/workflows/star69ai-dev-agent-runner.yml` and `scripts/dev-agent-runner.mjs`. The workflow uses a GitHub-hosted runner, a fixed Node syntax check, and a fixed documentation-only report/PR operation. It does not accept arbitrary shell commands, edit application/runtime code, merge, deploy, or access customer/billing/telephony systems.
- The workflow file is intentionally committed by the trusted repository connection; the development agent PAT does not have Workflows permission, preventing the agent itself from changing its runner workflow.
- This is a controlled runner smoke-test foundation, not a general AI coding agent. Workers AI model selection/binding, bounded code-generation and patch validation, runner-to-ledger completion reconciliation, independent PR review, and scheduled task selection remain incomplete.
- No production Worker, Pages deployment, D1 schema/data, billing, customer account, Retell agent, phone number, DNS, production secret, or production configuration was changed.
- Current repository inspection found 29 open PRs, including PR #407 (Admin Command Center) and multiple overlapping/stale workstreams. The agent must inventory and reconcile existing PRs before selecting implementation work.
- GitHub currently reports `main` as unprotected. Do not enable autonomous merging until branch protections and required checks are configured and verified. No merge or deployment is authorized by this implementation task.
- Validation still required: GitHub Actions CodeQL/security review on this PR, runner workflow execution after the trusted workflow is merged, dry-run PR creation, task-ledger reconciliation, and a separate review of the AI code-generation design before any broader execution.


# Autonomous development agent runner — verification addendum — 2026-12-05

- Corrected route-pattern escaping in `cloudflare/dev-agent-worker.js` before deployment.
- Uploaded the branch version to the development-only Worker `star69ai-dev-agent`. Cloudflare deployment: `777c7ce2-776f-492d-8f26-da6229f21305`; active version: `a2268334-a792-45be-a1cb-3326f6ec7785` at 100% traffic.
- Re-read Worker settings after upload and confirmed `TASKS_DB`, `GITHUB_TOKEN`, and `AGENT_API_TOKEN` bindings remain present. Secret values were not read or logged.
- PR #410 head commit `670c17c25472c458be9aa278c32953551ac563dd`: CodeQL Security Analysis and Minute Vault and Call Shield validation completed successfully.
- Cloudflare accepted and activated the ES-module Worker upload. A live external HTTP health request could not be completed through the available verification path; do not claim an HTTP health check passed.
- PR #410 remains open for founder review because it adds a GitHub Actions workflow. The runner has not yet executed: the workflow is only available to repository_dispatch after the workflow is merged to main.
- No production deployment or release occurred. AI code generation, runner result reconciliation, autonomous PR review/merge, and scheduled task selection remain future milestones.


# Autonomous development agent — one-shot runner verification — 2026-12-05 — PR #411 IN REVIEW

- PR #410 merged to main at `da18a818752d9f56ad66f54159bff1c3ff5a5fcd`; Cloudflare Pages deployed that exact commit successfully to the production domains. This was the runner foundation only.
- PR #411 adds a temporary scheduled-event path to the separate development Worker. The branch was uploaded to `star69ai-dev-agent` only; Cloudflare accepted the ES module and reported both `scheduled` and `fetch` handlers. No production Worker was touched.
- A one-time test task was inserted into isolated D1 database `star69ai-dev-agent-ledger`. A temporary every-minute Cron Trigger eventually fired after Cloudflare propagation. The Worker dispatched repository event `star69ai_dev_task`; GitHub Actions run `47567124986` executed the fixed dry-run job.
- Verified by the runner log: trusted checkout of main, Node 22 setup, `node --check cloudflare/dev-agent-worker.js` passed, a report-only branch was created and pushed, and no application/runtime or production files were modified.
- The workflow job ended **failure**, not success: GitHub rejected the Actions `GITHUB_TOKEN` pull-request API call with HTTP 403 because the repository setting does not permit GitHub Actions to create/approve pull requests. The report branch nevertheless exists.
- The development Worker was updated to verify the pushed branch and open the PR using its separate repository-scoped `GITHUB_TOKEN` secret. D1 task `41100000-0000-4000-8000-000000000001` reconciled to `pr_open`, branch `agent/docs-dry-run-41100000-0000-4000-8000-000000000001`, PR #412. This proves dispatch, hosted runner execution, branch push, Worker reconciliation and PR creation; it does **not** prove a green workflow run.
- The temporary Cron Trigger was removed after reconciliation. No recurring schedule is active. The development Worker currently has the PR-reconciliation handler deployed from the PR #411 branch; the PR remains unmerged.
- PR #411 is being updated to remove PR-write permission from the runner and let the orchestrator create PRs. Those revised workflow/script changes have not yet run because they are not on main. Re-run the dry-run after the reviewed merge and require a green Actions conclusion.
- Remaining agent milestones: Workers AI binding and bounded planning/code generation, allowlisted patch validation, runner-to-ledger completion/error reconciliation, task selection from the governing master directive, recurring schedule with quotas/retry limits, branch protection, independent review, and the restricted merge policy.
- No production API Worker, production D1, customer record, billing, Retell/telephony, production secret, DNS, or production configuration changed. No customer onboarding/checkout gate was changed.


## Autonomous runner correction — 2026-12-05 — PR #411 UPDATED

- PR #411 now also removes `pull-requests: write` from the GitHub Actions runner and updates `scripts/dev-agent-runner.mjs` to stop after its allowlisted branch push. The development Worker, which holds the separate repository-scoped GitHub credential, performs branch verification and PR creation.
- The Worker reconciliation implementation was uploaded successfully to the development Worker. The existing one-shot task reconciled to PR #412 in isolated D1.
- This correction is present on PR #411 head `505198e732e128192c3e5082177e1721094cf2b7`. It has not been merged to main, and the revised runner script has not yet had a green workflow run. The previous run's HTTP 403 is the reason for the architecture change.
- The PR remains subject to founder review because it changes the development agent's runtime and GitHub Actions workflow. Do not merge it based on the earlier failing run alone. No recurring cron is configured.


# Workers AI runtime correction — 2026-12-05 — model compatibility

- PR #419 merged to main at `4b6208882cf8b120ec19d7e4656f1430b911c2f8`; the autonomous-agent validation, CodeQL, Minute Vault/Call Shield regression checks, and Cloudflare Pages build/deployment checks completed successfully.
- Uploaded the merged PR #419 development Worker source to the isolated Cloudflare Worker `star69ai-dev-agent`, preserving its existing `AI`, `TASKS_DB`, `GITHUB_TOKEN` and `AGENT_API_TOKEN` bindings. The one-minute Cron Trigger remains configured. No production API Worker or production D1 was changed.
- The first scheduled planner run still returned an empty assistant content field from `@cf/google/gemma-4-26b-a4b-it` (the response contained reasoning but no final content and ended with `finish_reason=length`). The retry therefore also failed; the Worker recorded a sanitized response-shape diagnostic and entered its six-hour idle backoff.
- A direct Cloudflare Workers AI API test confirmed `@cf/meta/llama-3.3-70b-instruct-fp8-fast` returned the expected JSON completion, while the Gemma model returned no final content for the same short JSON request. This is a model-output compatibility failure, not a GitHub runner failure.
- Next correction: switch the development Worker model constant to the tested Llama 3.3 model, add a CI assertion for the selected model, deploy that change only to `star69ai-dev-agent`, clear the planner idle backoff in the isolated agent ledger, and verify a complete task-to-PR-to-checks-to-AI-review-to-merge cycle. Keep the 7,000-neuron daily budget and task limits.
- Do not report autonomous operation as proven until a real task reaches a verified merged PR and the deployment is independently checked. Production financial, telephony, customer-data and production D1 operations remain approval-gated.


# Autonomous code-generation JSON correction — 2026-12-05

- PR #420 selected the directly tested Llama 3.3 model after Gemma 4 returned reasoning without final content. PR #421 reduced planner context. PR #422 added Workers AI JSON mode, structured-response parsing, one bounded retry, sanitized diagnostics, and deterministic open-PR scope overlap deferral.
- PR #422 merged as `4219e1a4a52d8da0fb2538746407e9d8bf8a0ff0` and was deployed to the isolated `star69ai-dev-agent` Worker. Active version: `f46cc3ff-b3da-41a4-8034-682910547b28`; deployment ID: `e9a7af9f-8c99-4a4f-9401-33a2489dcea4`; 100% traffic. The AI, D1, and both secret bindings were preserved. The one-minute Cron Trigger remains active.
- The first billing/Minute Vault task failed JSON parsing before GitHub dispatch and was canceled for a safe retry. A second Phase 6 documentation-only proposal was rejected by the independent AI reviewer before dispatch. Neither task created a branch or PR; no runner was started and no production change occurred.
- Direct Cloudflare Workers AI API testing confirmed the selected Llama model returns valid JSON with `response_format: { type: "json_object" }`. The Worker now uses this mode for planning, code generation, and review, with one bounded retry and the 7,000-neuron daily budget preserved.
- PR #424 adds a deterministic source/test-file requirement so documentation-only patches are rejected before AI review or GitHub dispatch. It also strengthens the planner prompt to focus on launch-critical code paths and retry tasks blocked solely by transient model/runner errors.
- The isolated D1 ledger recorded `2,512.59` Worker neurons for 2026-12-05 before the JSON-mode deployment; preserve that usage counter. Never reset it when clearing planner cooldown.
- Full autonomy is not yet proven: the agent still needs to generate a valid source-code patch, dispatch the hosted runner, create a PR, pass checks, complete independent review, merge, and verify the resulting deployment.

# Autonomous source-code task enforcement — 2026-12-05

- After PR #422 was merged and deployed, the next autonomous selection chose `Implement Phase 6: Future Expansion Architecture`. The generated patch was documentation-only; the independent AI reviewer rejected it before GitHub dispatch. The task was marked blocked, with no branch, runner execution, or PR created.
- Add a deterministic source/test-file requirement after patch generation and strengthen the planner prompt to exclude documentation-only roadmap/future-expansion tasks unless the founder explicitly requests documentation. This prevents the agent from spending code-generation/review budget on tasks that do not advance implementation.
- Preserve the existing safety boundaries, JSON mode, open-PR scope overlap guard, 7,000-neuron daily cap, three-task daily cap, and no-live-provider-operation rule.


PR #424 merged on `2026-12-06` with passing development validation, regression validation, CodeQL, and Cloudflare Pages checks. It adds deterministic rejection of generated documentation-only patches and strengthens launch-critical task selection. PR #425 expands the planner's open-PR inventory from 25 to 100 entries because older billing/Minute Vault PRs #354 and #357 were missing from the prior context.


## 2026-12-06 — Task-selection schema recovery

- PR #426 expanded the planner to inspect up to 100 open PRs; the active Worker deployment is `e97f5ba3-b9fc-4930-a78d-2d2193f6cfc2` (version `4bd65840-9f47-47a2-8d67-1c7b86f9c8db`, 100% traffic).
- The `2026-12-06T00:02:36Z` planner response was valid JSON but returned `shouldWork:true` with an empty title; the Worker safely rejected it as `autonomous_task_selection_invalid`. PR #427 adds one semantic schema-repair attempt and a 30-minute bounded defer if required fields remain missing.
- Failed/unsuitable task records from the earlier malformed-JSON and documentation-only attempts are cancelled. Preserve neuron counters (`neurons:2026-12-05` = `2787.82`; `neurons:2026-12-06` = `268.60` at the time of this note) when resetting planner cooldown.


## 2026-12-06 — Task/title coherence and full-scope overlap guard

- PR #427 added one bounded schema-repair attempt and validated that planner output contains a title, task description, and 2–8 acceptance criteria. The live planner then selected `Implement self-service onboarding and account activation` but supplied task text `Complete the customer-controlled membership and Minute Vault implementation`; the acceptance criteria also included Minute Vault. The task was safely blocked before runner dispatch because the plan did not have sufficient implementation context.
- Add a title/task coherence check and compare the combined task title, description, and acceptance criteria against all open PR titles, branches, and bodies. Treat overlap in protected launch-critical scopes (billing, membership, Minute Vault, onboarding, telephony, admin, security) as a deterministic deferral even when the task title itself uses different words.
- No branch or runner was created for task `c5a03c66-4c09-495e-85d2-4c14dfaec896`; it was canceled in the isolated D1 ledger. Preserve all neuron counters.


## 2026-12-06 — Planner avoids repeated deferred scopes

- After PR #429 deployed, the live planner correctly deferred `Implement membership billing and Minute Vault` because open PR #407 already covered the scope. To prevent repeated 30-minute retries of the same blocked area, include the previous planner decision in the next selection prompt and explicitly require the model to choose a different uncovered launch-critical source/test task.


## 2026-12-06 — Narrow open-PR overlap to actual scope

- The full-task overlap guard correctly caught duplicate billing/Minute Vault work, but it also falsely deferred inbound call answering because PR #398's body mentioned adjacent inbound-call context while its actual title/branch is about Call Shield screening. PR #407's admin-command-center PR similarly contained adjacent billing/Minute Vault references in its body.
- Keep full task description and acceptance-criteria matching, but compare against actual PR titles and branch names for deterministic overlap. Do not infer implementation scope from PR body mentions alone; PR bodies can include exclusions, rationale, or adjacent context. Use specific feature terms (answering/routing vs screening/shield; billing/membership/Minute Vault vs admin command center).
- The previous false-positive decision is cleared after deployment so the planner can reconsider the uncovered answering/routing task while still respecting actual open PR scopes.


## 2026-12-06 — Planner source-context and exact-target requirement

- The live planner repeatedly selected broad feature tasks such as inbound call answering/routing, but the code generator returned `Insufficient context`. Root cause: planner-mode `getRepoContext` intentionally selected only governing documents and supplied no application source excerpts or source-file inventory to the planner prompt.
- Add a curated planner source context (platform Worker, concierge Worker, schema, admin/client entry points, homepage, runner, and focused tests), include the actual source-file inventory in the planner prompt, and require 1–3 exact existing source/test paths in every accepted task.
- Validate every target path against the repository tree and allowlisted source/test extensions. Persist target paths into the task text and selection event so the code-generation stage receives the same explicit scope.
- The planner must choose a small, implementable change rather than a broad end-to-end feature. If it cannot identify exact files and a concrete change, it must return `shouldWork:false` rather than guessing.


## 2026-12-06 — One bounded alternative after open-PR overlap

- The planner can still select a high-priority task that is already covered by an open PR. Deterministic overlap validation prevents duplicate work, but without a same-cycle alternative it waits for another scheduled cycle.
- Add exactly one bounded alternative-selection attempt. The model receives the specific conflicting PR title/branch and must choose a different uncovered source/test task with validated target files. The alternative is checked against the same full task-scope overlap guard. If it also overlaps or fails validation, the planner safely defers rather than creating a task.


## 2026-12-06 — Crew Operations Engine (PR #446 merged)

- PR #445 merged as `3ca00fd353cb9d76687034dd23806256729c24bb`; Crew Directory now connects each named role to existing customer workspaces and live status.
- New implementation branch: `feat/crew-operations-engine-2026-12-05`.
- Added tenant-scoped task endpoints for authenticated customer task submission/history and admin-only review queue.
- Read-only task types: Eli customer guidance, Dex 30-day aggregate performance review using Workers AI when configured, Guardian Call Shield status review, Relay phone-order status review.
- Managed changes enter `approval_required`; admin approval only authorizes human fulfillment and never executes the production change.
- Added durable D1 task/event schema, append-only event triggers, customer Mission Control task controls/history, and admin Crew task review tab.
- Production D1 binding verified from the live Worker settings: `avr-trust-lab`, UUID `6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`. Before deploying the Worker, export a backup and apply `cloudflare/migrations/20261205_crew_operations_engine.sql` to this database only. Do not use the dev-agent ledger or staging DB.
- Do not merge/deploy this Worker revision until CI passes and the production migration is confirmed applied.

- Follow-up retention correction: migration `20261205_crew_operations_engine_retention.sql` drops the event no-delete trigger so customer/task deletion can cascade; event updates remain blocked. Applied to production D1 after the pre-migration export.


## Crew Operations Engine — production activation record (2026-12-06)
- PR #446 merged as `e5f8432405931f1d74d4d15048ef8400a0413cfe`; all PR checks including CodeQL passed.
- D1 backup exported before schema change. Production database confirmed from live Worker binding: `avr-trust-lab`, UUID `6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`.
- Applied `20261205_crew_operations_engine.sql`, then `20261205_crew_operations_engine_retention.sql`. Verified task/event tables, indexes and update-protection trigger; delete trigger intentionally absent so customer/task deletion can cascade.
- Worker `avr-platform-api` version `e8db0bde-abf8-4516-8943-8e0a6226ce21` is deployed at 100% traffic.
- Cloudflare Pages production deployment `57ad36d2-fb3d-4f4d-8b85-ca27e133659b` for merged commit was queued at last check. Verify completion before claiming customer/admin UI is live.
- Crew capabilities: Eli customer guidance; Dex 30-day aggregate performance review via Workers AI when bound; Guardian read-only Call Shield review; Relay read-only phone-order review. Customer changes enter approval queue; admin approval means human fulfillment only, never automatic production mutation.
- Complete one authenticated customer smoke test for each read-only task and one managed-change approval/rejection test once the Pages UI deployment completes. No customer test tasks were created during this deployment.


---

# Mission Control command-interface visual refit — 2026-12-06 — PR pending

- Added a presentation-only command-interface layer for the client Mission Control and agency Command Center. It uses the approved Star69AI palette: deep-space navy, blue primary controls, selective violet emphasis, and green only for healthy/live/positive status.
- Loaded the approved Michroma display, Manrope interface and IBM Plex Mono technical typography on both authenticated interfaces.
- Client portal: added `client/mission-control-command-refit.css`; raised the sticky command rail above module content, kept the desktop sidebar persistently above the content plane, removed the module-entry transform stacking behavior, and retained the mobile drawer as the intentional overlay navigation.
- Admin console: added `admin/command-center-refit.css`; made the section navigation a persistent horizontally scrollable command bar below the sticky header, restyled primary/secondary controls, panels, inputs and the existing client-workspace modal.
- Updated only the client/admin HTML stylesheet/font references. Existing routes, event handlers, APIs, customer data, authentication and authorization were not changed.
- Branch: `feat/mission-control-command-interface-2026-12-06`. No merge or production deployment performed.
- Validation so far: GitHub compare confirms four focused changed files and branch is current with main. Browser visual testing at 360px, 768px and 1280px, keyboard navigation, and live production visual verification remain required before declaring the refit complete.


# Star Crew homepage + Mission Control experience — 2026-12-06 — PR #449 expanded

- Confirmed the seven founder-supplied assets are already committed under the repository-root `assets/` directory; no duplicate `public/assets/` copy or hosting-root migration is required for the current Cloudflare Pages root deployment.
- Historical single-membership and prepaid offers are superseded. Current offer is Starter $99/400, Growth $249/1,000, Scale $499/2,000 and $69.69 one-time setup; no prepaid membership offer.
- Client Mission Control crew cards now use the exact approved Eli/Dex/Guardian/Relay portrait PNGs and have accessible full-width action buttons. Eli opens the existing Eli assistant. Dex, Guardian and Relay take the customer to the existing Crew request interface with a role-specific draft message; the customer must submit the request, and managed changes remain subject to human review.
- The portal uses the approved empty spaceship-deck background and responsive four/two/one-column crew layout. Existing Calls, Usage, Billing, assigned receptionist, integrations, auth, tenant-scoped APIs and Crew task workflows remain in place.
- Pricing/legal copy and checkout logic were not modified. The existing homepage pricing copy remains authoritative.
- Validation still required: inspect the latest Cloudflare Pages branch preview at 360px, 768px and 1280px; confirm the image files load, buttons open the correct destination, the mobile drawer works, no horizontal overflow exists, and homepage content does not overlap the protected arrival/banner experience. Do not merge or claim deployment success until CI/CodeQL and browser review are complete.


# Homepage Star Crew artwork update — 2026-12-06

- Updated only the homepage Star Crew showcase image to the founder-supplied vertical artwork at `assets/heropagecrew.jpg`; the previous desktop/mobile dashboard reference images remain in the repository and the authenticated client portal artwork is unchanged.
- Kept the image proportional with `object-fit: contain`, allowing a taller desktop presentation; mobile continues to use the full natural image height without cropping.
- No pricing, legal copy, navigation, portal behavior, authentication, APIs, billing, D1, Workers, Retell, telephony, or deployment configuration changed.
- Responsive browser inspection at 360px, 768px and 1280px remains a release validation item; do not claim it passed unless actually performed.


## Pricing page contrast and centering correction — 2026-12-06
- Follow-up to PR #451 after founder visual review: the single membership card was placed in a three-column grid, so it occupied the first grid track instead of centering in the page. The new pricing-specific override makes the membership offer a single centered column with a constrained readable width.
- Explicitly enforce a white card with dark navy headings, body copy, price, and accessible blue CTA, overriding inherited theme/readability rules that produced low-contrast light text on a light surface. Keep the recommendation label high contrast and move it into normal flow on narrow screens.
- Only the pricing page stylesheet and its cache-busting reference are changed. No pricing amounts, billing behavior, checkout, homepage hero, customer data, or production services are changed.
- Validation required: inspect the Cloudflare Pages preview at 360px, 768px and 1280px; confirm the primary membership card is centered and every card text/CTA has strong contrast. Do not claim visual QA or production deployment until verified.


## Pricing card dark-surface contrast correction — 2026-12-06 — PR pending
- Founder reported the previous white-card correction still rendered pale text on a white surface. Replaced the pricing and minute-bundle card presentation with a deep navy/blue command-deck surface and forced high-contrast light text across nested elements, with bright blue CTAs. Applied the same contrast treatment to optional add-on cards.
- Bumped the pricing stylesheet cache key to v3 so browsers fetch the corrected CSS.
- Presentation-only: no prices, payment methods, checkout, billing logic, customer data, Workers, D1, or production settings changed.
- Browser verification at 360px, 768px and 1280px and production deployment confirmation remain required; do not claim visual QA or live deployment until observed.


## Minute-bundle section heading readability correction — 2026-12-06 — implementation branch
- Founder reported the top pricing section was readable but the “CUSTOMER-CONTROLLED VOICE USAGE / Add minutes when your business needs them” intro remained uncomfortable to read.
- Applied a dedicated deep-navy command-deck panel to the minute-bundle section heading, with a clearly legible cyan technical label, larger white heading, blue emphasis, and 16–17px high-contrast explanatory copy. Reflows to one column on mobile.
- Moved the shared /readability.css to the final stylesheet position and bumped pricing-sales.css cache key to v4.
- Presentation-only. No pricing, bundle amounts, Minute Vault rules, checkout, payment providers, customer data, Workers or D1 behavior changed.
- Required before merge: inspect 360px, 768px and 1280px browser views and confirm comfortable reading, no overflow, and no unintended impact to the top hero/cards. Do not claim browser QA or production deployment until verified.


# Public Star69AI overview page — 2026-12-06 — PR pending

- Added `what-is-star69ai.html`, a public “What Is Star69AI?” overview explaining the managed AI receptionist service, supported call-handling capabilities, the done-for-you operating model, and the Star Crew role descriptions.
- Used existing repository imagery only: `assets/image_hero.webp`, `assets/earth.jpeg`, and the four approved `assets/crew/*.svg` portraits. No new generated or third-party image assets were added.
- Added page metadata, canonical URL, social preview metadata, AboutPage structured data, responsive layouts, and a sitemap entry.
- Kept feature claims conditional on customer configuration, integrations and provider availability. Clarified that the Star Crew labels describe service roles, not four autonomous agents operating each account.
- Scope is a new static public content page plus sitemap and handoff documentation. No pricing, checkout, authentication, customer data, Worker, D1, Retell resources, phone routing, secrets or production settings changed.
- Before release: run applicable static/SEO checks; verify all image paths and navigation; inspect 360px, 768px and 1280px layouts; confirm the new page and sitemap entry on the deployed custom domain. Do not claim production publication until the merge and Cloudflare Pages deployment are verified.


# Public overview page — original Star Crew avatars and global navigation — 2026-12-06

- Corrected `what-is-star69ai.html` to use the four original approved Star Crew portrait assets already present in `assets/`: `eli-avatar.png`, `dex-avatar.png`, `guardian-avatar.png`, and `relay-avatar.png`. Removed the generic vector stand-ins from this page.
- Set explicit 112×112 image dimensions, square aspect ratio, `object-fit: contain`, centered positioning, and async decoding/lazy loading so each original portrait scales cleanly inside its responsive crew card without stretching or cropping. Cards continue to reflow across desktop, tablet and mobile.
- Added a direct `What is Star69AI?` link to the global navigation under **EXPLORE**, so the public overview page is reachable from the site-wide MENU. The page is not hidden under the old page-local header, which the global header script removes.
- Presentation/navigation only. No pricing, checkout, auth, client console, Worker, D1, Retell, customer data, phone routing, secrets or production settings changed.
- Verify original portraits render at 360px, 768px and 1280px, check card height/spacing and menu navigation, and confirm the live Cloudflare Pages deployment after merge. Do not claim visual browser QA unless performed.


# Star69AI courtesy buffer — 2026-12-06 — PR #463
- Added an internal, company-funded courtesy reserve of up to 300 seconds per customer per monthly allowance period, including each monthly grant inside prepaid terms. The reserve is shared across that customer's assigned numbers and agents; it is not five minutes per call or per phone number.
- A call must contribute at least one paid second; if the remaining paid balance is below Retell's 60-second minimum duration, the company buffer may complete the provider minimum. New calls are never admitted using courtesy time alone. The call's provider duration ceiling is the paid reservation plus the courtesy allocation, never above the configured Call Shield per-call maximum.
- The courtesy pool is reserved against the shared per-customer period pool so concurrent calls cannot each claim the full five minutes. On call settlement, paid included and purchased minutes are consumed first; only actual seconds beyond the paid reservation consume the courtesy pool. Unused courtesy allocations are released. Provider duration beyond paid plus allocated courtesy remains disputed and blocks later calls for reconciliation.
- Courtesy time is company-funded, is not added to the customer's wallet, is not displayed as purchased credit, and is never invoiced. Customer-facing terms must continue to explain the paid-minute allowance and the no-overage policy accurately; the internal reserve is a service-continuity safeguard, not a customer entitlement.
- Added migration `cloudflare/migrations/20261206_customer_courtesy_buffer.sql` and extended the unified billing schema smoke test to check tenant isolation, shared-pool concurrency, settlement, and release behavior.
- Branch-only; no production migration, Worker deployment, Retell changes, or billing-provider changes. Production release remains blocked on CI, D1 staging migration, and controlled concurrent Retell acceptance tests.

- Additional billing safety correction: stale customer-controlled call reservations are no longer auto-released after their one-hour TTL. A missing Retell `call_ended` event is not evidence of zero provider usage; stale reservations remain held, are logged for reconciliation, and can be settled by a late provider event. This can temporarily hold a customer's minutes, but avoids silently restoring potentially provider-billed usage. Add an admin reconciliation workflow before production so held reservations can be reviewed and resolved.

- Customer-facing consistency follow-up: client portal copy now states 400 included monthly minutes and a one-time $69 setup fee. Pricing and Terms now specify setup scope (one receptionist/business profile, customer-supplied information and standard routing, test/approval/launch prep) and that the first three supported standard integrations have no additional Star69AI integration fee. Third-party subscriptions/provider usage, phone-number/carrier/SMS costs, custom development, data migration, extra agents and complex multi-location work are excluded and disclosed separately. Corrected Terms' $250 bundle from the stale 1,400-minute quantity to 1,200 minutes to match the catalog/pricing page.


# Revised Minute Vault bundle prices and optional auto-top-up — 2026-12-06 — PR #463 continuation

- Preserved the existing PR #463 implementation: $99 membership with 400 included minutes per paid month, included-first reservation, end-of-period expiry, permanent purchased credits, customer-isolated wallet, fail-closed Retell inbound routing, and the shared 300-second company-funded courtesy pool per customer paid period. No duplicate billing implementation was added.
- Historical fixed-minute bundle prices and Stripe Price IDs have been retired; do not reuse any historical package schedule. Current pricing is custom quantity at $0.33/base minute with a 10% bonus at 600+.
- Founder-approved optional auto-top-up reward: customer opt-in only, 10% bonus minutes on each successful automatic purchase. Intended controls: saved off-session-capable Stripe payment method, customer-selected bundle and low-balance threshold, monthly spending cap, notifications/receipts, easy disable, idempotent charges, and failure/requires-action protection. No overage charges.
- Updated pricing, fair-pricing, checkout, guided onboarding, Terms, README and the unified billing specification with the new bundle prices and optional 10% auto-top-up policy.
- Added migration cloudflare/migrations/20261206_minute_bundle_prices_auto_topup.sql. It drafts and hides all old minute bundle catalog entries, updates the three approved bundle prices, clears obsolete Stripe Product/Price IDs pending new Stripe price verification, and creates disabled-by-default auto-top-up settings and payment-attempt ledger tables. Synchronized cloudflare/schema.sql.
- Extended the unified billing schema/public checkout/Minute Vault regression tests and workflow triggers for the new catalog migration.
- IMPORTANT: off-session Stripe auto-top-up orchestration and customer dashboard controls are NOT implemented yet. The new tables are groundwork only. Do not expose an enable control or activate auto-top-up until payment-method setup, explicit consent, trigger logic, monthly cap concurrency, idempotent PaymentIntent handling, bonus-minute crediting, failed/requires-action handling, notification/receipt, disable behavior and webhook replay are implemented and tested.
- New bundle catalog entries remain draft/non-public and Stripe Price IDs are cleared by the migration until the new Stripe prices are created and verified. No Stripe products/prices were created, no production D1 migration was applied, no Worker was deployed, and no customer balance or agreement was changed.
- Provider cost, payment fees, 10% bonus effect and actual contribution margin have not been validated. Do not repeat the example 54% margin claim until Retell and Stripe cost data are measured. Existing 300-second courtesy pool remains Star69AI-funded and is not customer wallet credit.
- The new pricing/migration work remains branch-only on fix/400-minute-expiry-2026-12-06 under PR #463. No merge to main or production release is authorized by this work.


## Validation result for revised bundle pricing extension — latest PR #463 head

- Passed: unified membership billing/schema (including the new bundle/auto-top-up migration), public checkout, Minute Vault/Call Shield, Cloudflare Pages static-site, Admin console, Flex prepaid, staging isolation, call-data privacy, Retell phone-order workflow, optional Retell add-on catalog, legal readability and CodeQL Security Analysis.
- Only completed failing check: protected homepage-shell fingerprint. Confirmed the branch and current main have the same site-header.js blob `2d7744e09cd28641b620048ae72f33f4d951e15f`; the workflow still pins `f746c2ce63c8fdc98ad88f8a60f654d1b95421e1`. The branch does not modify site-header.js or protected header assets. Do not weaken or re-baseline the guard in this pricing PR.
- PR #464 was closed as a duplicate; continue all review on PR #463.


# Contractor-first client Mission Control hierarchy — 2026-12-07 — implementation branch

- Reordered the client Overview so operational information appears before the Crew portraits: plan/call/minute summary, monthly minute balance and Minute Vault, recorded call activity, launch/onboarding actions, and quick access.
- Demoted the four Crew portraits to a compact secondary support strip at the bottom of the Overview. The roles and existing Talk/Ask/Secure/Call actions remain available; no Crew actions or routes were removed.
- Reframed the section as “Your Crew, behind the scenes” and clarified that the contractor's business activity is the primary view.
- Preserved the evidence boundary: the dashboard continues to show recorded call activity and provider analysis; it does not fabricate missed opportunities, booked jobs, leads, or estimated revenue when those outcomes are not structured and verified.
- Added a dedicated presentation stylesheet rather than overriding or replacing existing navigation, authentication, billing, call, or Crew behavior. Desktop uses compact four-across Crew cards; tablet uses two columns; mobile uses a compact single-column support list.
- Files: client/index.html, client/mission-control-contractor-first.css, and this handoff.
- Branch: feat/contractor-first-client-dashboard-2026-12-07. Source-only change; no production customer data, billing, Worker, D1, Retell, phone routing, or provider configuration changed.
- Required validation: client dashboard regression tests, HTML nesting/static checks, CSS parsing, full applicable CI and CodeQL; inspect authenticated dashboard at 360px, 768px and 1280px and confirm operational information precedes avatars, Crew actions still work, no overflow, and existing page/navigation behavior is preserved.


---

# Mission Control dashboard usability polish — 2026-12-07

- Branch: `fix/mission-control-dashboard-polish-2026-12-07`.
- Scope: make the top-header and sidebar Mission Control destinations clickable to the overview; remove the customer-facing “no surprise usage charges” guarantee wording while retaining the factual call-pause behavior; center the signed-out login panel; increase Crew Directory portraits to a consistent 4:5 card-style image; apply scoped responsive text wrapping and width constraints to reduce clipping/overflow.
- The client portal already uses the same `/assets/main_logo.webp` asset as the public homepage header/footer. Keep this shared asset as the single logo source; no separate replacement image is needed.
- Navigation uses the existing delegated `data-page` handler and `showPage("overview")`; no route, auth, API, or billing logic is changed.
- Stripe remains an internal fallback/current membership processor. PayPal Live credentials alone do not establish PayPal-ready recurring memberships, vault renewals, verified webhooks, or Minute Vault/auto-top-up.
- Validation and deployment status to be appended after CI and release verification. Browser-based responsive/authenticated acceptance remains required if no real browser test is available.


# PayPal signed webhook receiver — 2026-12-07 — IMPLEMENTED ON FEATURE BRANCH

- Added the production route `POST https://star69ai.com/api/paypal/webhook` in `cloudflare/platform-worker.js`.
- The receiver requires `PAYPAL_WEBHOOK_ID`, reads PayPal's five transmission signature headers, asks PayPal's `/v1/notifications/verify-webhook-signature` endpoint to verify the complete event, rejects anything other than `verification_status=SUCCESS`, and records verified event IDs in the existing `avr_webhook_events` table with provider-scoped duplicate protection.
- Added `paypalWebhook` to the Worker's `/health` configuration flags; this reports only whether the ID is configured and never reveals its value.
- Added `tests/paypal-webhook-verification.test.py` to assert signature verification, exact route registration and idempotent event recording.
- Cloudflare production Worker secret `PAYPAL_WEBHOOK_ID` was installed and read-back verified separately. The secret value is not committed to Git.
- Branch: `billing/paypal-vault-implementation-2026-12-08`. This change is not merged or deployed. Do not register the PayPal Live webhook or call the integration production-ready until the branch passes CI, is reviewed, and the deployed endpoint is tested with PayPal's webhook simulator.
- Important scope boundary: this first receiver verifies and records notifications only. It deliberately does not mark setup fees paid, activate memberships, renew subscriptions, credit Minute Vault balances, or process refunds/reversals. Those actions require the remaining PayPal billing reconciliation/vault implementation; Stripe remains the current working membership processor and must remain intact.


# Retell phone-number API deprecation correction — 2026-12-08 — branch pending review

- Branch: `fix/retell-phone-number-agent-field-deprecation-2026-12-08`.
- Root cause found in `cloudflare/platform-worker.js`: Call Shield protection sync and phone assignment still sent the deprecated `inbound_agent_id: null` property and required the deprecated response field to be empty. Retell rejects the API request after the March 31, 2026 migration.
- Updated Retell phone-number writes to use only `inbound_agents: []` with the inbound webhook URL; retained weighted `outbound_agents` on customer phone assignment. Verification now checks the supported `inbound_agents` array and exact inbound webhook URL only. Retell inventory sync no longer falls back to the deprecated single-agent property.
- Kept the separate inbound call-control endpoint `/webhooks/retell/inbound` and post-call event receiver `/webhooks/retell` unchanged. The inbound handler still performs Call Shield, plan minute reservation/overage limits and Flex wallet checks before returning the assigned agent override; fail-closed rejection remains in place.
- Added `tests/retell-phone-number-migration.test.py` to prevent deprecated phone-number agent fields from returning.
- No Retell API key was read, printed, rotated or committed. No Retell number, account webhook setting, Cloudflare secret, D1 customer record or production traffic was changed by this branch-only source update.
- Required release checks: run the focused regression test and CI/CodeQL; inspect PR diff; after approval/merge and Worker deployment, use Admin → Verify / retry inbound protection and confirm the eligible managed number reports fail-closed verified. Separately configure the Retell account-level call webhook at `https://avr-platform-api.hisjarman.workers.dev/webhooks/retell` for `call_ended` and `call_analyzed`; the inbound number webhook remains `https://avr-platform-api.hisjarman.workers.dev/webhooks/retell/inbound`. Do not claim those Retell dashboard events are enabled until verified in Retell.


# SEO and healthcare-scope cleanup — 2026-12-08

- Branch: `seo/homepage-metadata-healthcare-exclusion-2026-12-08`.
- Updated homepage title, meta description, Open Graph/Twitter metadata and visible lead copy to target managed AI receptionist searches for small businesses and local service teams. Updated the homepage Service structured data to match the managed-service positioning.
- Removed the dental industry landing page and dental-practice article from the XML sitemap, added `noindex,follow` to both pages, and removed their cards from the public industry hub and Insights index. This aligns search discovery with Star69AI's documented exclusion of healthcare workflows from standard onboarding.
- Updated the homepage sitemap last-modified date to 2026-12-08. No pricing, billing, Worker, D1, customer or production settings were changed.
- Validation still required before release: run the repository SEO/sitemap integrity workflow, inspect the complete diff, and verify the deployed sitemap and robots directives after Cloudflare Pages publishes the approved main-branch change. Google re-crawling and deindexing are not immediate or guaranteed.
- Release rule: do not merge to `main` without explicit founder approval. Cloudflare Pages deploys automatically from approved main updates.


# Documentation reconciliation — 2026-12-08 — pricing and hosting references

- Working branch: `docs/reconcile-current-pricing-and-hosting`.
- Per founder direction, `pricing.html` is the source of truth for public prices. Updated the current README, AI assistant context, product-truth register, admin manual, QA checklist and industry blueprint to use the page's Starter $99/400-minute, Growth $249/1,000-minute and Scale $499/2,000-minute plans; $69.69 setup; $0.33/base-minute top-ups with a 10% bonus at 600+; 12-month purchased-batch expiry; monthly included-minute reset; and 5,000-minute balance cap.
- Marked older pricing plans and implementation specifications as historical, corrected current operating docs that still described retired prices, PayPal setup/prepaid flows, GitHub Pages hosting or the 75% overage policy, and retained dated handoff history.
- Billing remains gated until the provider catalog and server-side checkout amounts reconcile with the public price schedule and all required acceptance checks pass. No Worker, D1, provider configuration, customer data, prices or production settings were changed.
- Verification: source comparison against `pricing.html`; `git diff --check`; focused documentation-reference searches; and these checks passed: `python tests/public-three-tier-pricing.test.py`, `python tests/three-tier-managed-billing-contract.test.py`, `python tests/combined-stripe-setup-checkout.test.py`, `python tests/setup-fee-6969.test.py`. Browser, payment, provider and production checks were not performed. No runtime code changed.


# PayPal-only new billing and site cleanup — 2026-12-08

- Working branch: `fix/paypal-only-billing-and-site-cleanup-2026-12-08` in the local `star69ai/star69ai` checkout. No commit, PR, merge, deployment, D1 write, provider call or customer transaction was made.
- `pricing.html` remains the source of truth for Star69AI's current public prices. Reconciled the pricing, demo request, fair-pricing, FAQ, Terms and client-portal copy with the $99/$249/$499 plans, $69.69 setup, $0.33/minute top-ups, 10% bonus at 600+, 12-month purchased-batch expiry, monthly allowance expiry and 5,000-minute balance cap. New PayPal checkout is not represented as available.
- New Stripe checkout creation now fails closed for memberships, setup-plus-membership sessions, Minute Vault purchases and add-ons. New Stripe automatic top-up charges and attempts to enable automatic top-up also fail closed; customers can still disable it. Existing Stripe webhook reconciliation and customer agreement records remain for existing agreements. No new PayPal recurring or Minute Vault flow was implemented: the signed PayPal webhook still records verified events only, so new payment/activation must remain unavailable until the complete PayPal path is built and accepted.
- Removed `hero-earth-background-fix.css` and `hero-assistant-fix.css` after confirming no references in the repository. Removed duplicate inline legal-page style blocks; the five legal pages use shared `legal.css`. Kept `styles.css` because 35 HTML pages reference it.
- Updated stale regression assertions and retired the unreferenced `tests/unified-99-public-checkout.test.py` file. Verification passed: all 21 `tests/*.test.py` files (`PYTHONUTF8=1`), `node --check cloudflare/platform-worker.js`, `node --check client/client.js`, `node scripts/check-legal-pages.mjs`, and `git diff --check`.
- Not verified: visual/responsive browser check (the browser access host was unavailable), live PayPal sandbox/provider behavior, membership renewal, webhook-to-ledger activation, payment/refund/reversal flows, production state or deployment. No production configuration changed.


# Latest GitHub pricing reconciliation — 2026-12-08

- Rebased the review work onto GitHub `main` commit `b369b5f323eea9a5ba0f20e15b1219d0fed8e7cf`, which supersedes the earlier 12-month purchased-credit policy.
- Current Minute Vault rules now match `pricing.html` and the migration: any whole-minute quantity at $0.33/base minute, a 10% bonus at 600+ base minutes, purchased and bonus minutes never expire, monthly included minutes reset at renewal, and the combined committed balance is capped at 5,000 minutes.
- Preserved the latest custom-quantity billing migration and retired fixed-bundle catalog. Updated stale portal preview and credit-history copy. New Stripe checkout creation fails closed; customer-facing new-purchase and automatic top-up controls stay hidden until PayPal billing is ready. Existing agreements, Stripe records and webhook reconciliation remain intact.
- PayPal checkout is not represented as available. The current signed webhook receiver records verified events; new membership activation, renewal and Minute Vault credit reconciliation still require end-to-end implementation and acceptance.
- The local review branch is rebased on the latest GitHub `main`; it is not yet pushed. No PR, merge, deployment, provider call, D1 write or customer transaction was made.
- Verification after reconciliation is recorded in the branch review result. Browser/responsive, PayPal sandbox, payment journey and production checks remain outstanding.


# GitHub review branch publication — 2026-12-08

- Published `fix/paypal-only-billing-and-site-cleanup-2026-12-08` to `hisjarman/star69ai` at commit `4ff7bd990bc7dc3e4271e8d8f2f855c717cd025b`, based directly on current `main` commit `b369b5f323eea9a5ba0f20e15b1219d0fed8e7cf`. The branch is one commit ahead of `main`; no pull request was opened, and nothing was merged or deployed.
- All 22 `tests/*.test.py` files passed with `PYTHONUTF8=1`. `node --check cloudflare/platform-worker.js`, `node --check client/client.js`, `node scripts/check-legal-pages.mjs` and `git diff --check` passed.
- Browser/responsive review was unavailable. PayPal sandbox checkout, new membership activation, renewals, payment-to-ledger reconciliation and production behavior remain unverified. No provider setting, D1 data, customer transaction or production deployment was changed.



# Canonical commercial and release truth — 2026-12-09

This entry supersedes earlier pricing and billing notes in this handoff where they conflict. Historical entries are retained for audit history; do not treat them as current implementation instructions.

## Customer-facing offer

- The public source of truth is `pricing.html`; all website, Admin, client portal, Worker and D1 catalog values must reconcile to it.
- Voyager is the free online demo: 30 demo minutes per month, expiring at monthly reset. It does not provide a business number or production calls.
- Apollo · Launch: $49/month with 200 included voice minutes.
- Solaris · Growth: $99/month with 400 included voice minutes.
- Atlas · Scale: $249/month with 1,000 included voice minutes.
- Olympus · Enterprise: $499/month with 2,000 included voice minutes.
- New paid customers pay a one-time $69.69 managed setup fee after demo approval. No prepaid membership offer is active.

## Minute accounting

- Included monthly minutes reset at the paid renewal and do not roll over. Consume included minutes first.
- Minute Vault accepts any positive whole-minute quantity at $0.33 per base minute; fixed bundles are retired.
- One single purchase of 600+ base minutes earns 10% bonus minutes, rounded down to a whole minute. Exactly 600 earns 60 bonus minutes.
- Purchased and bonus Vault minutes never expire. They are preserved but frozen during cancellation and usable again after reactivation. An active membership is required to place new AI calls.
- The total committed customer balance is capped at 5,000 minutes, including included, purchased, bonus, reserved, disputed and pending commitments. Enforce this limit before payment or credit fulfillment.
- Automatic top-up is not available until its consent, payment, retry, cap-reservation and webhook lifecycle is fully implemented and verified.

## Payment processor and release boundary

- PayPal is the only approved processor for new customer payments. Do not create a new Stripe checkout or Stripe fallback.
- Preserve existing Stripe agreements, records and webhook reconciliation for legacy customers; do not silently migrate or delete them.
- PayPal checkout remains closed. The current PayPal webhook verifies signatures and records/deduplicates events; it does not yet reconcile initial membership activation, setup-fee capture, recurring renewals, failed payments/retries, cancellations, refunds/reversals or Minute Vault entitlements.
- Do not represent PayPal membership checkout, recurring billing, vault/saved-payment handling, Minute Vault purchases or automatic top-ups as available until the complete lifecycle passes acceptance testing.
- No production D1 migration, Worker/Pages deployment, provider configuration change, live payment or checkout opening is authorized by a source merge. Each is a separate release action requiring verified evidence and approval.

## Repository reconciliation status

- PR #509 was merged after all nine observed GitHub Actions workflows passed, including CodeQL, Admin console validation, customer-journey regression, membership billing, Minute Vault/Call Shield, Retell phone-order, staging isolation, static-site and legal-readability checks.
- The merge corrected the onboarding footer to the four paid memberships, fixed plan CTA prefill, aligned Admin-generated demo guidance, and replaced stale PayPal webhook assertions. It did not implement PayPal recurring billing or open checkout.
- PR #500 remains an incomplete PayPal billing foundation and must not be merged as a finished payment system. Its own acceptance notes identify missing initial membership/setup checkout, recurring subscription and saved-payment consent/token lifecycle, webhook entitlement reconciliation, and end-to-end provider/browser verification.
- PRs #487 and #505 overlap with the PayPal foundation and require reconciliation against the canonical PayPal-only release design before merging. Do not merge overlapping branches merely to clear the PR queue.
- Production readiness remains unverified until the complete payment lifecycle, authenticated customer journey, browser/responsive review, and deployment checks pass.




## PayPal Live-only implementation constraint — reaffirmed 2026-12-09

The approved customer-payment integration uses the existing PayPal Live app only. Do not require or create a separate PayPal Sandbox app. Do not place live test orders, captures, subscriptions, vault-token operations or charges. Validate with static/unit tests, mocked PayPal API responses, signed webhook fixtures and read-only Live API checks. Any future provider operation that creates a payment, agreement, vault token, refund or charge requires separate explicit approval. A code path that supports optional Sandbox credentials does not authorize or require Sandbox account setup; it must not become a launch dependency.

This decision supersedes any older implementation note that makes PayPal Sandbox account setup or end-to-end Sandbox transactions a prerequisite. PayPal checkout remains closed until the full payment and entitlement lifecycle is implemented and verified through the approved non-transactional validation path.



# Post-merge release evidence — 2026-12-09

## GitHub merges and CI

- PR #509 merged to `main` as `bd5cc9355d569628524089bedfb510794454c324`. All nine observed pull-request workflows completed successfully: CodeQL Security Analysis, Cloudflare Pages static-site validation, Admin console validation, legal readability, unified membership billing, customer-journey regression, Retell phone-order workflow, staging isolation and Minute Vault/Call Shield validation.
- PR #510 merged the canonical four-membership pricing and PayPal-only README/handoff update as `78d282d431bdf1222c5803d0f83b317d8b2f72a2`.
- PR #511 merged the PayPal Live-only app and non-transactional validation constraint as `c5a29a9a9234e19621b693247cec679b32fd8520`.
- Current main head at this record: `c5a29a9a9234e19621b693247cec679b32fd8520`.

## Cloudflare Pages production deployment

- Cloudflare Pages project `star69ai-web` is GitHub-connected to `hisjarman/star69ai`, production branch `main`, root directory `/`, with production deployment enabled.
- The merges above triggered the connected Pages production pipeline automatically.
- Latest production deployment: `c3f561c7-e839-4b76-8638-d98a30df6f24`, URL `https://c3f561c7.star69ai-web.pages.dev`, created 2026-12-09 22:44:57Z from main commit `c5a29a9a9234e19621b693247cec679b32fd8520`. Its queued, initialize, clone, build and deploy stages all succeeded; deployment aliases include `https://star69ai.com` and `https://www.star69ai.com`.
- This is a Pages/static-site deployment only. The merged PRs did not modify the Cloudflare Worker, apply D1 migrations, change provider settings/secrets, create PayPal orders/tokens/subscriptions, charge/refund money, or open checkout. No Worker deployment or production D1 mutation is claimed.
- Future merges to `main` that affect the Pages project can automatically publish to the production site. Treat the Pages deployment as a release side effect of a main merge and inspect the changed paths before merging.

## Payment exception handling

- Pending, failed, denied, disputed, ambiguous or mismatched provider events never activate service or grant minutes.
- A manual reconciliation exception is allowed only after independent provider-side verification of the exact transaction/capture, payer/customer, exact amount, currency and final status. Record the acting administrator, timestamp, reason and provider reference in an audit trail.
- Never manually override payment status based only on a customer report, screenshot or unverified dashboard label.
- This exception process does not replace automated PayPal subscription, capture, renewal, cancellation, refund/reversal and entitlement reconciliation.



## 2026-12-11 implementation run — setup-fee disclosure alignment
- Founder instruction in the current implementation directive confirms the $69.69 one-time setup fee; this supersedes the conflicting 2026-12-10 no-setup-fee sentence at the top of this handoff.
- `pricing.html` now discloses the $69.69 one-time setup fee for new customers, says it is not repeated on monthly renewals, and preserves the explicit notice that checkout is not enabled and this page collects no payment.
- The existing Worker source already snapshots `setupFeeCents=6969` in Stripe checkout metadata, but source inspection shows the current Stripe Checkout `line_items` contains only the monthly membership price. Metadata alone does not collect the setup fee. A separately itemized Stripe one-time setup line and verified staging webhook/receipt reconciliation remain unfinished; do not describe the fee as collected or enable checkout.
- No provider API, payment, D1, customer, deployment, or production configuration was changed. Focused regression test added in `tests/setup-fee-pricing-contract.test.py`; CI execution is pending on this branch head.

## 2026-12-11 Apollo price correction
- Founder-approved Apollo price is **$69/month for 200 minutes**. Solaris remains $99/400. The later 2026-12-11 upper-tier decision supersedes the old Atlas/Olympus prices: Atlas $269/1,000 and Olympus $369/2,000.
- Updated the Worker entitlement, public pricing, admin selector/briefing, README, product-truth register and regression tests on the existing PR #524 branch.
- Added `20261211_apollo_price_correction.sql` as an additive migration. The original catalog migration remains historically accurate; apply the new migration only to isolated staging after review. It preserves Apollo as `draft` and `is_public=0`.
- Apollo and Solaris include their defined core receptionist scope. Optional premium features, extra integrations/workflows and bespoke work beyond each tier allowance require a written quote and customer approval before billing.
- The Stripe test-mode Apollo product/price has not yet been created or attached to D1. Stripe's product-creation workflow requires the founder to confirm whether sales tax, VAT or GST is collected. Do not create a product, merge, deploy or enable checkout until that question and remaining staging acceptance gates are resolved.

## 2026-12-11 founder-approved upper-tier price revision
- Current commercial source of truth: Apollo $69/200 minutes; Solaris $99/400; Atlas $269/1,000; Olympus $369/2,000. The $100 Atlas-to-Olympus step is intentional. Other included-minute allowances and setup/Vault rules are unchanged.
- Worker entitlement, public pricing, admin plan labels, README, product-truth register, regression tests and additive migration `20261211_upper_tier_price_correction.sql` have been updated on PR #524's working branch.
- The new migration preserves existing Stripe product/price IDs but intentionally resets Atlas and Olympus catalog rows to `draft` and `is_public=0`. Their Stripe test prices must be replaced and verified at $269/$369 before the catalog can be activated. Do not reuse stale $249/$499 Stripe Price IDs.
- At the $0.15/min provider-cost ceiling, before number rental, Stripe fees, support and overhead: Apollo leaves $39; Solaris $39; Atlas $119; Olympus $69. This is a contribution before fixed and variable overhead, not net profit. The lower Olympus effective included-minute rate is a volume incentive but requires monitoring of actual provider costs and service workload.


## 2026-12-11 provider capability billing work started
- Founder confirmed the fixed-membership / customer-selected provider capability model: the base membership price stays fixed; customers can authorise optional provider features; every incremental provider cost that is attributable, customer-authorised and not already included is charged at verified provider cost × 1.15. The 15% is a markup, not a 15% margin.
- The rule applies to native provider units (per minute, call, dial, message, number/month, knowledge base/month, concurrency slot/month, monthly fee, or other provider-defined unit). Included minutes, the included standard number and other explicit membership entitlements are not charged again.
- Published the detailed rule in `docs/PROVIDER_COST_PASS_THROUGH_AND_CUSTOMER_CONTROLS.md` and referenced it from the README and product-truth register.
- Added draft additive migration `cloudflare/migrations/20261211_provider_capability_catalog_and_usage.sql` for versioned provider capability rates, customer consent/selections and append-only provider usage-cost events. No rates are seeded; no guessed Retell rates are exposed.
- Added `tests/provider-capability-catalog.test.py` for draft/unpriced catalogue protection, customer consent/rate authorisation, 15% calculation, provider-confirmed billing, membership no-double-charge and append-only evidence.
- Extended `docs/RETELL_STRIPE_RECONCILIATION_TEST_DESIGN.md` with the customer-selected capability accounting contract.
- **Not yet implemented:** provider catalogue synchronisation, customer-facing selection UI, provider-specific usage meters for all billing units, generic Stripe invoice item generation for optional provider features, customer notifications/rate-change re-consent, and end-to-end tests against signed staging events.
- The new migration has not been applied to staging or production. No checkout, customer billing, live provider configuration, merge or deployment was enabled by this work. Keep all billing gates closed.
- Next sequence: run the new and existing regression suite; inspect current Retell API/agent configuration and webhook coverage; map supported capabilities and provider billing units; implement customer selection/consent endpoints; implement usage adapters and invoice reconciliation; test in isolated staging. Obtain explicit founder approval before production migrations, merge, deployment or live billing.


# 2026-12-12 founder-approved minute and top-up policy

- Atlas · Scale remains $269/month and now includes **1,200 minutes** (effective included rate approximately $0.2242/min). Apollo remains $69/200, Solaris $99/400, Olympus $369/2,000.
- Purchased extra minutes are priced at the customer's current membership effective rate (membership monthly price divided by included monthly minutes), with whole-minute quantity and a rounded total shown before consent. Snapshot the plan rate at purchase; no 600+ bonus and no fixed $0.33 rate.
- Purchased extra minutes **never expire**. Monthly included minutes still reset at renewal and do not roll over. Consume included minutes first.
- On account closure, the customer may request a refund of unused purchased minutes. Account deletion must not erase paid credits. Refund calculation and evidence must use the original purchase snapshot and consumed quantity. This is an approved policy, not proof an automated refund flow exists.
- Basic receptionist configuration remains included. Optional advanced provider capabilities are charged only when customer-selected, not already included, and at verified incremental provider cost × 1.15.
- Public pages, Worker source, policy document and draft additive D1 migration were updated on PR #524. Migration 20261212_atlas_minutes_and_membership_rate_topups.sql is not applied. No Stripe prices were created, no checkout was enabled, and no deployment/production changes were made.
- Legal review is required for never-expiring prepaid service credits, refunds, dormant balances and unclaimed-property obligations before checkout launch.
- Worker code now computes custom top-up amount from the membership rate and uses a Stripe price_data line item; it has not yet passed CI or signed staging checkout/webhook acceptance. Review fulfilment/refund paths and the top-up consent snapshot before merge.

## 2026-12-12 billing consistency correction
- The latest customer policy supersedes older historical handoff entries that describe a 12-month expiry, $0.33 Minute Vault pricing, bonus minutes, or automatic overage. Those entries are retained as historical records only and are not current product truth.
- Current extra-minute policy: manual customer-selected top-ups at the active membership's effective per-minute rate; purchased minutes never expire; monthly included minutes reset at renewal and do not roll over; included minutes are consumed first; no bonus-minute promotion; 5,000-minute account balance cap.
- No automatic minute top-ups or post-allowance overage charges are currently available. If included and purchased balances are exhausted, calls stop or follow the customer's configured fallback.
- Basic receptionist configuration and one standard phone number are included. Optional advanced provider capabilities and additional phone numbers require affirmative customer approval and are billed only at verified incremental provider cost × 1.15 when not already included.
- Cancellation freezes purchased balances but does not forfeit them. New purchased lots have no expiry. Any legacy lot's previously recorded terms must be preserved rather than silently rewritten.
- Checkout remains disabled; no Stripe replacement prices, signed staging checkout/webhook acceptance, automated refund lifecycle, or legal review has been completed. Do not merge/deploy or open billing until all release gates are satisfied.


## 2026-12-12 continued Stripe and minute-credit implementation
- Continued work on existing PR #524, intentionally stacked on PR #522 (`billing/retell-cost-integrated-2026-12-10`) rather than directly on `main`. Keep the dependency chain; do not retarget or merge this PR independently of its base.
- Current commercial source of truth: Apollo $69/200; Solaris $99/400; Atlas $269/1,200; Olympus $369/2,000. New paid memberships include one standard business phone number and standard onboarding, with a one-time $69.69 setup fee. Monthly included minutes reset at renewal; purchased extra minutes are manual, priced at the current membership's effective per-minute rate, never expire, have no bonus, and are capped by the 5,000-minute total balance. Included minutes are consumed first. No automatic top-ups or post-allowance overage billing are offered; calls pause or follow the configured fallback when both balances are exhausted.
- Corrected a fulfilment-path defect: `custom_minutes` is a draft pseudo-catalog item with no fixed Stripe Price ID. Customer-controlled checkout now recognizes it only when its metadata says `membership_effective_rate`, computes a customer-specific Stripe `price_data` amount from the active membership, and the signed Checkout webhook validates the same pseudo-catalog contract before crediting a no-expiry purchase lot. Static fixed bundles remain subject to active/public catalog checks.
- Aligned the client calculator with membership-rate top-up math and zero bonuses; corrected the active-membership custom-purchase button condition. Customer-facing pricing, portal FAQ, fair-pricing copy, Terms and README were updated to remove automatic overage promises, correct Atlas's 1,200-minute allowance, clarify refund eligibility on account closure, and disclose no bonus-minute program.
- Removed the unconditional legacy Stripe block only from the new customer-controlled membership and add-on checkout functions. Those flows still fail closed unless both billing launch environment flags are approved, tax readiness is explicitly configured, the customer provides affirmative checkout consent, and the selected Stripe catalog price is verified against Stripe. Legacy checkout paths remain blocked. No launch flags or tax settings were changed.
- CI identified stale assertions in the old billing contract tests; those tests were updated to the approved current policy. On commit d1fddd87e681bfd9186aa2dfd065b053fb361887, the schema-smoke test exposed an outdated assertion requiring the unconditional Stripe block inside the new customer-controlled flow. The test was updated on commit 69d670b0c5d7a43805c62242e89f45216270dec2. Subsequent UI copy/calculator changes are on 9a6b9dc6b9c0b348627e8d3867885b8af6fbdfd6; the latest branch head must be rechecked for fresh CI results.
- Still not complete: Stripe sandbox products/prices are not created or verified; tax code, tax behavior, tax registrations and automatic tax behavior are unresolved; no signed Stripe sandbox checkout/webhook acceptance has been run; refund request/unused-credit closeout workflow is not automated; no staging D1 migration has been applied. Do not enable billing, set launch flags, merge, deploy, or perform live money movement until those gates pass.
- Tax decision is a founder/accountant item. Do not guess tax treatment or set CUSTOMER_CONTROLLED_TAX_CONFIGURED=true merely to unlock checkout. Star69AI's separate managed-service and telecom line items do not by themselves determine taxability.


## 2026-12-12 Stripe account and checkout readiness audit
- Read-only Stripe account inspection used the STAR69AI.COM test-mode context. Active test products/prices are stale: Apollo $49/200, Solaris $99/400, Atlas $249/1,000, Olympus $499/2,000. Existing fixed minute bundles at 50/100/300/600/1,200 minutes are also legacy. Do not reuse those prices for the current offer; create replacement test catalog entries only after tax decisions are confirmed. No Stripe objects were created, updated, archived or deactivated.
- Stripe test-mode Tax Settings are `pending`, with missing field `head_office`; default `tax_behavior` and `tax_code` are null; no test-mode Tax Registrations were returned. Do not set `CUSTOMER_CONTROLLED_TAX_CONFIGURED=true`, create products/prices, or enable checkout until the founder confirms tax collection, provides the required head-office details, and approves tax-code/tax-behavior choices with an accountant as needed.
- Added `customerControlledCheckoutReady(env)` requiring both explicit launch flags, tax readiness, verified catalog prices, accepted signed-webhook testing, Stripe secret key and webhook signing secret. The customer-controlled membership and add-on checkout APIs use this gate. The portal receives `checkoutReady` and only reveals the checkout panel/custom-minute input when the backend confirms readiness. Automatic top-ups are explicitly disabled by policy; only manual membership-rate minute purchases remain.
- Latest code head verified by GitHub Actions: `7cf38b5dd79fe63a47f9013df108ad02ac622e19`; all 16 workflows on that head completed successfully, including customer journey, Stripe readiness, minute balance cap, no-bonus/non-expiring credits, Retell cost ledger, provider markup, legal readability and static-site checks. PR #524 remains draft and stacked on PR #522; no merge, deployment, D1 application or payment operation was performed.


## Founder-approved membership rename — 2026-12-12
- The customer-facing name **Atlas · Scale** is replaced by **Orion · Scale**. Price remains $269/month and the included allowance remains 1,200 minutes. No plan identifier, catalog key, Stripe Price ID, entitlement, or migration filename is changed by the display-name rename. Update public pricing, customer portal copy, Worker display labels, documentation and any future Stripe product display name consistently. Historical migration filenames and records retain their original names for audit accuracy.
