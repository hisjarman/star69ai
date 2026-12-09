> **Historical implementation record — not a pricing source of truth.** This document records retired billing implementations for audit history only. The authoritative commercial source is the top section of `project-context/PROJECT_HANDOFF.md` dated 2026-12-08: $69.69 setup; Starter $99/400, Growth $249/1,000, Scale $499/2,000; custom minute purchases of any whole-minute quantity at $0.33/base minute; 10% bonus at 600+; purchased and bonus minutes never expire; 5,000-minute combined cap; PayPal only. Every older price, fixed bundle and expiry rule in this document is superseded.

> **Historical specification — superseded 2026-12-07.** This document records the former single-membership / separate-PayPal setup-fee implementation and is retained for audit history only. The current commercial and technical source of truth is the Star69AI three-tier managed billing handoff in `project-context/PROJECT_HANDOFF.md`: Starter $99/400 minutes, Growth $249/1,000 minutes, Scale $499/2,000 minutes; $69 one-time setup fee; the $69 setup fee and first monthly subscription payment are collected together in one Stripe Checkout session using a one-time line item plus the recurring plan price. The initial invoice is collected immediately. Subsequent recurring billing is deferred until the receptionist is marked LIVE, then renews 30 days later. Stripe's current PayPal eligibility excludes US-based merchants, so Checkout uses Stripe-enabled dynamic payment methods instead of forcing PayPal. Do not implement the historical PayPal setup gate described below.

---

# Unified $99 Membership, Checkout & Customer Billing — Implementation Specification

**Founder approval:** 2026-12-02 — implementation and review PR authorized  
**Target model:** one managed-service membership plus separately purchased voice-minute capacity  
**Status:** implementation in progress; NOT live, NOT billable, NOT approved for production activation

## 1. Approved commercial model

### Membership
- One membership: **$99 USD per month**.
- Each paid membership month includes **400 AI voice minutes**.
- Unused included minutes expire at the end of their paid monthly allowance period and never roll over. Separately purchased Minute Vault credits expire 12 months after successful purchase, including after cancellation; service access still requires an active membership.
- One-time setup fee: **$69 USD** for monthly membership customers.
- Setup includes one receptionist for one business profile, customer-supplied business information and FAQs, standard call handling/routing, testing and launch preparation. The first three supported standard integrations have no additional Star69AI integration fee. Phone-number/carrier/SMS charges, third-party subscriptions and metered provider usage, custom API development, data migration/cleanup, custom workflows, voice cloning, extra agents and complex multi-location work are excluded and must be disclosed for approval.
- Prepaid membership offers are retired and are not available in new-customer checkout. The only public membership is $99/month plus the $69 one-time PayPal setup fee.
- AI Challenge remains a game only. It does not create coupons, credits or billing discounts. Partner program remains hidden from public checkout pending a separate decision.

### One-time purchased minute bundles

| Bundle | Price | Effective rate |
|---|---:|---:|
| 100 minutes | $39 | $0.39/min |
| 300 minutes | $117 | $0.39/min |
| 600 minutes + 60 bonus | $234 | $0.39 per base minute |

- Bundles are separate from membership and are one-time purchases by default.
- Purchased minutes are recorded as append-only ledger credits, consumed FIFO, and displayed separately from the current month's included allowance.
- Purchased and bonus Minute Vault credits expire 12 months after successful purchase, including after membership cancellation or termination.
- Founder-approved current policy: unused included minutes expire at each paid-month boundary. Purchased Minute Vault credits expire 12 months after successful purchase, including after cancellation or termination. Service access still requires an active membership. Balances remain non-cash and non-transferable; apply this policy consistently to the customer-controlled ledger and legacy Minute Vault.
- Optional automatic top-up is customer-controlled and off by default. Customers choose a low-balance threshold (25/50/100/200 minutes), a 100/300/600-minute package, and a monthly spend cap ($250/$500/$1,000/$2,000). Charges use the saved default Stripe payment method off-session only after explicit authorization. The 10% bonus applies to every purchase of 600 or more base minutes, whether manual or automatic. A failed or authentication-required payment disables auto top-up; customers can disable it at any time. No automatic overages or recurring bundle renewals.
- Internal courtesy safeguard: up to 300 company-funded seconds per customer per monthly allowance period, shared across that customer's assigned numbers/agents. It is allocated only to a call that has reserved at least one paid second; it cannot admit a new call at zero paid balance. It is not customer wallet credit and is never invoiced. Paid included/purchased minutes settle first; only actual seconds beyond the paid reservation consume the courtesy pool. Provider duration beyond paid plus allocated courtesy remains disputed.
- A stale call reservation is never automatically released merely because a Retell `call_ended` event is missing. It remains held pending provider reconciliation; an admin reconciliation workflow is a production prerequisite so valid balances can be restored or settled after review.
- Calls use included monthly minutes first, then eligible purchased-minute balance. When both are exhausted, the Worker must safely reject new calls and use the configured fallback. Service resumes after a successful purchase and entitlement refresh.
- Usage accounting should use seconds in the ledger and present customer-friendly minute equivalents. Define rounding and reservation/refund behavior in tests; do not round every call up to a whole minute unless the accepted terms explicitly say so.

## 2. Current implementation checkpoint — monthly allowance and public intake foundation

- Added a separate `avr_included_minute_periods` table and append-only `avr_included_minute_ledger`, distinct from purchased Minute Vault balances. Earlier draft six- and twelve-month prepaid membership catalog rows were retired before launch; only the $99/month membership remains available.
- Worker can idempotently create the current 400-minute allowance period for an **active** membership using its Stripe period anchor. For multi-month subscription intervals, the grant calculation selects the current monthly slice inside the paid term; periods are created lazily when the billing balance is read, so the current month is not dependent on a cron firing at midnight.
- The call reservation engine records the source split, reserves the current included allowance first, then reserves any remainder from the purchased Minute Vault. Settlement charges the included allocation first, returns unused reserved seconds to their original source, and keeps any unreserved overrun in the existing disputed-seconds path. Release returns each source allocation independently.
- The Worker expires unused included seconds at the paid-month boundary and records the expiry in the append-only included-minute ledger. In-progress reservations remain tied to their original period: usage already reserved before the boundary can settle, but unused reserved seconds released or settled after expiry are not restored. Purchased Minute Vault seconds remain separate and expire 12 months after successful purchase.
- The customer billing API and client portal display the current-period included balance and reset boundary separately from purchased Minute Vault minutes; call-resume eligibility counts only current unexpired included minutes plus purchased credits.
- Monthly membership setup is a separate one-time $69 PayPal payment and must be verified before Stripe subscription Checkout is unlocked. The setup fee must never appear as a Stripe line item. Six-/twelve-month prepaid memberships are paid in full through PayPal at $495/$990 and waive setup. The pre-checkout summary displays due-today totals, included setup, prepaid savings and renewal cadence. The catalog entries remain draft until real Stripe test prices are configured. Before creating Checkout, the Worker retrieves each configured Stripe Price and rejects inactive prices, mismatched amount/currency/product, or mismatched recurring interval.
- Public `checkout.html/checkout.js` now submits a demo request only, displays the unified membership and requested billing term, and does not collect payment. `get-started.html` has been aligned. The legacy public `/api/public/checkout/start` route rejects new legacy plan purchases (HTTP 410); legacy capture/resume remain for already-started sessions.
- This is still not launch-ready: refund/dispute reversal rules, prepaid renewal boundary and cancellation handling, admin reconciliation, authenticated Stripe/PayPal test-mode checkout, final terms, and true concurrency/replay tests remain outstanding. Feature flag stays OFF.

## 3. Required end-to-end surfaces

1. Public pricing page, homepage pricing snippets, fair-pricing explainer, FAQs, metadata and sitemap.
2. Public onboarding is demo-first: collect business discovery and preferred membership term without taking payment. After demo review and authenticated account access, secure customer-controlled checkout must show the exact amount due today, renewal amount/date, $69 one-time setup or prepaid setup waiver, and optional one-time minute bundle. No bundle renewal without a separate affirmative choice.
3. Cloudflare platform Worker: authoritative catalog validation, Stripe/PayPal payment verification, membership entitlements, idempotent webhook processing, monthly 400-minute grants, bundle credits, reservations, settlements, reversals, and safe zero-balance call rejection.
4. D1: additive migration, append-only minute ledger, monthly allowance periods, purchase lots, billing evidence, payment/provider references, idempotency constraints and indexes.
5. Client portal: membership status, included minutes remaining, purchased Minute Vault balance, next renewal, purchase flow, transaction history and safe pause/cancel/zero-balance status.
6. Admin portal: read-only reconciliation and controlled support adjustments with an audit trail; no direct balance overwrite.
7. Terms, privacy/checkout evidence and fair-use language, with versioned acceptance snapshots.
8. Stripe and PayPal catalog/payment configuration, test-mode end-to-end verification and production configuration checklist.

## 4. Existing work to reuse

- PR #357 (feature/customer-controlled-billing-live-readiness-2026-12-01) contains a substantial customer-controlled billing foundation: catalog tables, customer billing profiles, membership/bundle records, an append-only seconds ledger, checkout intents, payment consent events, webhook reconciliation, reservation handling, and client APIs.
- Reuse and reconcile this implementation with current main; do not copy an old full Worker over newer main changes or discard intervening fixes.
- PR #357's draft catalog and feature-flag controls are not proof that the approved $99 offer is configured or usable.
- PR #354 and PR #358 contain related earlier foundation and pricing-copy work. Review their open diffs before adopting or superseding anything.
- Current production legacy pricing, checkout, subscriptions and accepted customer agreements remain authoritative until the new implementation is fully tested and separately approved for release.

## 5. Legacy customer protection

- Do not change an existing customer's Stripe subscription, price, billing cadence, plan, included-minute allowance, Minute Vault lots, payment method, phone number or call routing as part of new-customer launch work.
- Identify legacy accounts by their existing billing model and preserve their existing entitlement path.
- Any later migration requires a customer-by-customer preview, immutable before/after ledger records, reconciliation against provider invoices, explicit customer consent where required, rollback plan and separate founder approval.
- Never use a new catalog price ID to reinterpret an existing legacy subscription.

## 6. Safety and launch gates

- **Cost/margin gate:** verify actual Retell, telephony, number rental, payment processing, tax, support and operating costs. The $250/1,200-minute bundle is approximately $0.2083/minute; an older planning document used an illustrative $0.17/minute cost, not a verified invoice. That leaves very little gross room before payment fees and labor. Do not activate the bundle catalog until actual invoices and a minimum contribution margin are reviewed.
- **Provider configuration gate:** create and verify Stripe products/prices and PayPal checkout configuration in test mode. Never invent or hard-code unverified Price IDs.
- **D1 gate:** apply the additive migration to a non-production database first; validate backups, constraints, idempotency and rollback.
- **Worker gate:** feature flag remains OFF until migration, catalog, webhook verification, reservation concurrency, monthly grants, payment refunds/disputes, cancellation and zero-balance tests pass.
- **Legal gate:** finalize cancellation treatment for purchased minutes, service suspension, prepaid refund/renewal rules, usage accounting and tax disclosures with appropriate legal review.
- **QA gate:** automated source/unit tests, webhook replay/idempotency, concurrency tests, tenant isolation, payment failure/cancel/refund, renewal boundary, DST/timezone behavior, prepaid monthly grants, bundle FIFO, minute reservations/settlement, and responsive/keyboard QA at 360px, 768px and 1280px.
- No merge to main, Worker deployment, D1 production migration, Stripe live-mode activation, PayPal live checkout, customer migration or phone-routing change is authorized by this implementation approval. Those remain separate explicit release decisions.

## 7. Acceptance criteria

The work is not complete until the public price, checkout summary, accepted terms snapshot, server catalog, payment provider amount, webhook entitlement, D1 ledger, client dashboard and call-admission logic all agree for every purchase path. A successful page render or a created Stripe session alone is not proof of a paid and entitled customer.


## PayPal prepaid entitlement and Stripe payment adjustments — 2026-12-02

### Prepaid membership records

The six- and twelve-month PayPal memberships are represented in `avr_prepaid_membership_terms`, linked to a customer membership record without fabricating Stripe subscription identifiers. Each verified PayPal capture creates a term with the order/capture references, amount, month count, start/end dates and idempotency key. The membership profile exposes the prepaid term's anchors to the existing included-minute period grant logic. The intended entitlement is 400 minutes per paid membership month, not 1,200 or 2,400 minutes at purchase time.

The membership row is initially pending and the billing profile remains `service_status='pending'`, `calls_enabled=0`. Successful payment alone does not put a receptionist on a production phone number. Live service activation follows completed agent/number setup and explicit operational approval.

### Refunds and disputes

Migration `20261208_stripe_bundle_payment_adjustments.sql` adds idempotent refund adjustment records and Stripe dispute case records.

- `charge.refunded`: customer-controlled service is suspended and the refund is recorded for manual reconciliation. The current minute ledger aggregates purchased minutes and does not yet track purchase-specific lots, so the Worker intentionally does not debit the aggregate balance automatically. Doing so could subtract minutes from a different purchase. Build purchase-lot accounting before automating refund minute reversals.
- `charge.dispute.created`: affected customer-controlled service is suspended and the prior service/call state is recorded.
- `charge.dispute.closed`: a won dispute restores the prior service state only if the membership remains valid and the customer did not subsequently disable calls. Lost or unmatched disputes remain suspended for manual review.
- Stripe webhook endpoint event subscriptions have not been changed. Enable `charge.refunded`, `charge.dispute.created` and `charge.dispute.closed` in test mode and verify their lifecycle before any production webhook change.

These migrations and Worker changes are branch-only and have not been applied to production. They require full-schema staging tests, provider test-mode transactions, duplicate/out-of-order webhook tests and manual reconciliation UX before billing activation.


## Provider setup update — 2026-12-03

- New Stripe test-mode product/price records were created for the approved $99 monthly membership and five one-time minute bundles. Their IDs are recorded in `project-context/PROJECT_HANDOFF.md`; they are test-only and are not production price references.
- Production Stripe webhook endpoint `we_1UXkHiHY3UnchZwdkwxWfqQe` now includes `charge.refunded`, `charge.dispute.created`, and `charge.dispute.closed` in addition to its prior event subscriptions. This only prepares delivery; it does not prove handler correctness or safe refund/dispute behavior. Verify test-mode delivery/replay before launch.
- Production checkout remains disabled. The test provider records are not wired into a test Worker because no test Stripe secret key is available through the current connected Stripe API, and the production Worker settings do not expose the secret value. Do not copy test price IDs into production bindings or D1.


## Live pricing extension — flat $0.39 Minute Vault rate and automatic top-up (2026-12-07)

- PR #473 merged as `085f768f78b5799f2bf4396f752ab4fec17a4551`; all billing, CodeQL, privacy, legal, Pages, Minute Vault, Retell and protection checks passed.
- Live one-time bundles: 100 minutes/$39, 300 minutes/$117, and 600 minutes/$234. Every base minute costs $0.39. Purchases of 600 or more base minutes receive 10% bonus minutes; the 600-minute bundle credits 660 total minutes. Purchased and bonus minutes expire 12 months after successful purchase. No automatic overage charges or recurring bundle renewals.
- One public membership remains: $99/month with 400 included minutes; $69 one-time setup via PayPal. Included minutes expire at the paid-period boundary; purchased and bonus minutes expire 12 months after purchase.
- Customer-controlled automatic top-up is live but off by default. Customers choose a low-balance threshold (25/50/100/200 minutes), package size (100/300/600 base minutes), and monthly automatic spend cap ($250/$500/$1,000/$2,000). It uses a saved default Stripe card off-session only after explicit consent; customers can disable future attempts anytime. A payment already submitted may still complete after opt-out. Failed or authentication-required payments disable auto-top-up; successful purchases are credited only by the signed Stripe PaymentIntent webhook and include the 10% bonus on 600+ base minutes.
- Production D1 migrations `20261207_customer_auto_topup_enablement.sql` and `20261207_minute_bundle_flat_039_bonus.sql` are applied to `avr-trust-lab`; consent audit triggers and catalog values were verified. The active public catalog contains only the monthly membership and the three minute bundles.
- Stripe webhook endpoint includes PaymentIntent success, failure, canceled and authentication-required events. New 100-minute ($39) and 300-minute ($117) Stripe Prices are active; previous $49/$129 Price objects are deactivated. The 600-minute $234 Price credits 60 bonus minutes.
- Cloudflare Worker `avr-platform-api` is deployed with the merged code and D1 binding preserved; Cloudflare Pages production is deployed from the same merge commit. GitHub Actions Worker deployment succeeded. Automatic top-up has no customer opt-ins yet; production D1 has zero auto-top-up settings and attempts, and no active customer billing profiles. No live customer or test charges were made.
