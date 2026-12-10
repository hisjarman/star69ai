# PayPal Billing — Architecture and Gap Assessment

**Date:** 2026-12-09
**Assessed against:** `main` @ `11f12ac5b08dcd6a6820d852e81586a86f7f6e5e`, PR #500 head `aec9c55` (`billing/paypal-only-completion-2026-12-09`), PR #513 (mission handoff, open, not merged)
**Status:** Read-only assessment. No production data, provider setting, Worker deployment, D1 migration or payment was touched.

Line numbers refer to `cloudflare/platform-worker.js` on `main` at the commit above.

---

## 1. Findings that change the plan

These are the facts a new agent most needs, and the mission handoff does not state them.

1. **Merging Worker code to `main` deploys the production Worker.** `.github/workflows/deploy-cloudflare-worker.yml` runs on every push to `main` that touches `cloudflare/platform-worker.js` and uploads it to production. Its last three runs (all on 2026-12-09) succeeded. So **every billing PR that edits the Worker is a production Worker deployment when merged.** The handoff forbids that without explicit founder approval. The AGENTS.md autonomous-merge delegation does not cover it. Worker PRs from this programme must stay unmerged until the founder approves each one.
2. **The Worker and D1 catalog on `main` do not match the canonical offer.** `planInfo` (line 32) still has three plans: `starter` = "Starter" $99/400, `growth` = "Growth" $249/1,000, `pro` = "Scale" $499/2,000. It has no Apollo $49/200 plan. The D1 seed (`20261207_three_plan_deferred_go_live_billing.sql`) has the same three rows with the same names. The canonical brand names and the $49 tier exist only on the website and in PR #500.
3. **The schema cannot hold an active PayPal membership.** `avr_billing_catalog` has `CHECK(status<>'active' OR (… stripe_product_id IS NOT NULL AND stripe_price_id IS NOT NULL))`, and `is_public=1` carries the same requirement. `avr_customer_memberships` has `CHECK(status NOT IN ('active','trialing') OR (stripe_customer_id … stripe_subscription_id … stripe_price_id IS NOT NULL))` (`20261202_unified_99_membership_billing.sql`). SQLite/D1 cannot alter a CHECK constraint in place, so the fix is a table-rebuild migration on production tables that hold legacy Stripe rows. That is the riskiest single change in the programme.
4. **PR #500 builds the wrong recurring model.** Its ledger (`20261208_provider_neutral_billing_ledger.sql`) stores encrypted PayPal vault tokens and has Star69AI run its own renewals (`avr_billing_agreements.next_charge_at`, `failed_attempts`, `retry_at`). That means Star69AI owns scheduling, retries, dunning and token custody. **PayPal Subscriptions** (Billing Plans with a `setup_fee` and `setup_fee_failure_action: CANCEL`) does all of that on PayPal's side. It also charges the $69.69 setup fee and the first month atomically at approval, which closes known gap #2 (no double charge, no premature activation) by design. Vault tokens are only needed for automatic top-up, which stays disabled. **Recommendation: PayPal Subscriptions for memberships, PayPal Orders for one-time Minute Vault purchases, no vault tokens at launch.** This needs founder sign-off (decision D1).
5. **The policies on how to validate are in tension.** The 2026-12-09 handoff says to use the PayPal **Live** app only, with no Sandbox and no live test transactions. AGENTS.md §6 says to use sandbox environments for acceptance tests. Meanwhile the handoff records a staging Worker running `PAYPAL_MODE=sandbox` with Sandbox Client ID and Webhook ID copied from production bindings, so a Sandbox app already exists. Under Live-only with no test transactions, nobody can observe a real subscription lifecycle before a real customer pays. Mocked fixtures can prove our logic, but not PayPal's actual payloads. The founder needs to choose (decision D2).
6. **Billing start timing is undefined for PayPal.** The historical Stripe design charged the first month plus setup immediately, then reset the recurring clock to 30 days after Admin marks the receptionist LIVE, using a 700-day trial guard. The canonical entry says only "setup fee after demo approval". PayPal Subscriptions cannot push back the next billing date of an active subscription the way that Stripe trial trick did. Options are in decision D3.

## 2. Current architecture (as built on `main`)

```
Browser (Pages, static)                       Cloudflare Worker  avr-platform-api            D1
──────────────────────                        ─────────────────────────────────              ──
pricing.html / get-started / demo  ──POST──▶  /api/demo-requests ───────────────────────────▶ demo requests
checkout.html (form)               ──POST──▶  /api/public/checkout/*   → 410 retired (2083-2086)
client/ portal (Clerk session)     ──────▶    /api/client/billing/customer-controlled/*
                                                ├─ gate: customerControlledBillingEnabled (7)  ← needs 2 env flags
                                                ├─ checkout → createCustomerControlledCheckout (1008)
                                                │            → rejectNewStripeBilling() (527) throws
                                                ├─ setup-payment/start|capture → PayPal Orders
                                                │     createCustomerSetupFeeOrder (572) / capture (584)  ✔ verifies amount/ccy/ids
                                                └─ auto-topup → processCustomerAutoTopup (1240) → disabled
PayPal ────────── webhook ──────────────────▶ /api/paypal/webhook → paypalWebhook (1246)
                                                verify-webhook-signature API ✔, dedupe in avr_webhook_events ✔,
                                                NO entitlement processing (logs only)
Stripe (legacy) ── webhook ─────────────────▶ stripeWebhook (1279) → full legacy reconciliation (preserve)
Cron 06:17 UTC ─────────────────────────────▶ runDailyBillingExpiry (3258)
Admin (Clerk + ADMIN_EMAILS) ───────────────▶ /api/admin/billing-events, /billing/catalog, /setup-invoices
```

Entitlement state is spread across `avr_customers` (`plan_key`, `subscription_status`, `setup_fee_paid`), `avr_customer_billing_profiles`, `avr_customer_memberships` (Stripe-shaped), `avr_minute_vault_periods/events/allocations`, `avr_billing_checkout_intents` (price and consent snapshots) and the 5,000-minute commitment triggers (`20261208_customer_minute_balance_cap_5000.sql`).

## 3. PR #500 triage

PR #500 is a draft. GitHub reports it `mergeable_state: dirty` and 185 commits behind a shallow merge base. Its file diff against `main` touches 42 files (+1,122/−503), including website pages, README and handoff text that `main` has since reconciled through PRs #509–#512. **Do not merge or rebase it.** Salvage it selectively:

| PR #500 item | Verdict | Reason |
|---|---|---|
| `BILLING_CATALOG` / `MEMBERSHIP_CATALOG` / four-plan `planInfo` + `assertCanonicalMembershipCatalog` | **Port** (slice 1) | Decision-independent; fixes finding 2 in the Worker. |
| `quoteMinuteVaultPurchase` ($0.33, floor 10% at ≥600, 5,000 cap incl. bonus) | **Port** (slice 1) | Matches the canonical rules; well tested. |
| `paypalConfig` strict mode + webhook `cert_url` host check | **Port** (slice 1) | Pure hardening. |
| `SETUP_FEE_CENTS` constant replacing literal `6969` | **Port** (slice 1) | Pure refactor. |
| Named exports + `tests/paypal-billing-hardening.test.mjs` + workflow | **Port** (slice 1) | First executable Worker tests; the existing suite is mostly source-string checks. |
| `20261209_beginner_membership_49_200.sql` (Apollo, draft, null Stripe IDs) | **Port, adapted** (slice 2) | Must ride with the schema rebuild so it can become active. |
| `20261209_membership_brand_names.sql` | **Port** (slice 2) | Label-only. |
| `20261208_provider_neutral_billing_ledger.sql` (vault tokens, self-run agreements) | **Do not port as is** | Wrong recurring model (finding 4). Keep `avr_billing_consents`, which is append-only consent evidence and good. Replace agreements and tokens with a PayPal-subscription link table. |
| Pending-intent cap recomputation in JS | **Re-evaluate** | D1 triggers are the authoritative cap. The JS version re-parses snapshots and adds failure modes. |
| PayPal Minute Vault top-up Orders path | **Port later** (slice 6) | Needs the provider-neutral membership in place to check "active membership". |
| Website/README/handoff/CSS/test-text edits | **Drop** | Superseded by #509–#512. |

## 4. Gap matrix

| # | Requirement (handoff §1/§3/§4) | Current code on `main` | Existing test | Missing behaviour | Planned slice |
|---|---|---|---|---|---|
| 1 | Server catalog matches four plans + $69.69 + Vault rules | `planInfo` 3 plans (32); D1 3 rows; Vault $0.33 in D1 ✔ | `three-tier-managed-billing-contract`, `authoritative-custom-minute-pricing` (source strings) | Apollo tier, brand names, canonical assert | **1**, 2 |
| 2 | Active PayPal membership can be stored | CHECK constraints require Stripe IDs | `unified-99-membership-billing-schema` | Provider-neutral catalog + membership columns (`provider`, `provider_plan_id`, `provider_subscription_id`) via table rebuild, legacy rows copied 1:1 | **2** |
| 3 | PayPal plan objects for 4 tiers with setup fee | none | none | Admin-only, idempotent "ensure PayPal product/plans" job, **dry-run by default**; plan IDs stored in catalog | 3 (founder approval to run live) |
| 4 | Customer subscribes with explicit recurring consent | `createCustomerControlledCheckout` throws (1008/527); public checkout 410 | `paypal-only-new-billing-gate` | Authenticated `POST …/membership/subscribe`: eligibility (demo approved, no current membership, not deleting), consent row (append-only), intent with price snapshot, PayPal `POST /v1/billing/subscriptions` with `custom_id`=intent, return approval URL | 4 |
| 5 | Only verified, final, matched events grant entitlement | webhook verifies + dedupes, processes nothing (1246) | `paypal-webhook-verification` | Event router: `BILLING.SUBSCRIPTION.ACTIVATED`, `PAYMENT.SALE.COMPLETED` → **re-fetch subscription/sale from PayPal**, match intent/customer/plan/amount/currency, then activate + grant included minutes exactly once per billing cycle | 5 |
| 6 | Renewal resets included minutes | Stripe-only path; `refreshMinuteVault` uses calendar month | — | Cycle keyed on PayPal `billing_info.last_payment.time` / sale ID; idempotent per sale | 5 |
| 7 | Failed payment / retry / suspend | none for PayPal | — | `BILLING.SUBSCRIPTION.PAYMENT.FAILED` → past_due; `…SUSPENDED` → calls disabled; re-activate only on a completed sale | 7 |
| 8 | Cancellation (Vault frozen, preserved) | `forfeitMinuteVault` preserves ✔; cancel route Stripe-shaped | `minute-vault-permanent-carryforward` | Customer cancel → PayPal `…/cancel`; `…CANCELLED`/`…EXPIRED` → membership canceled at period end, Vault frozen | 7 |
| 9 | Refund / reversal / dispute | Stripe dispute handler only (1188) | — | `PAYMENT.SALE.REFUNDED/REVERSED`, `CUSTOMER.DISPUTE.*`: claw back or freeze, open billing conflict for Admin | 8 |
| 10 | Minute Vault purchase → credit, cap-safe, idempotent | D1 cap triggers ✔; PayPal top-up only on PR #500 | `customer-minute-balance-cap`, PR #500 `test_paypal_billing_cap.py` | Orders create/capture + webhook `PAYMENT.CAPTURE.COMPLETED` both converge on one idempotent credit keyed by capture ID | 6 |
| 11 | Out-of-order / replay safety | dedupe by event ID only | — | State-machine transitions that ignore stale events (compare resource `update_time`); re-fetch, don't trust payload | 5, 7 |
| 12 | Admin exception handling with audit trail | `avr_customer_billing_conflicts`, `/api/admin/billing-events` | `admin-console-contract` | PayPal conflicts surfaced; manual reconcile endpoint recording actor/time/reason/provider ref | 8 |
| 13 | Legacy Stripe intact | `stripeWebhook` + Stripe columns | several | Rebuild migration must copy every legacy row and keep Stripe uniqueness; regression test against a legacy fixture | 2 |
| 14 | Authenticated browser journey | portal has PayPal return handler (PR #500 only) | `customer-journey-consistency` (static) | Playwright journey against Worker + local D1 (Miniflare) with mocked PayPal | 9 |
| 15 | Production config matches code | none | — | Read-only preflight script: deployed Worker version vs commit, D1 migration list, catalog rows, PayPal plan IDs (GET only) | 10 |

## 5. Ordered implementation plan

Each slice is one branch and one focused PR. Every Worker slice stays **unmerged until the founder approves**, because a merge deploys production (finding 1). Checkout stays behind `customerControlledBillingEnabled` and the existing fail-closed guards throughout.

1. **Canonical catalog and hardening** (ported from PR #500). Worker constants, four-plan `planInfo`, canonical assert, Vault quote, PayPal config hardening, executable Node tests. No behaviour change for any reachable route.
2. **Provider-neutral schema** (migration only, plus a SQLite test harness). Rebuild `avr_billing_catalog` and `avr_customer_memberships` with provider-aware CHECKs; copy legacy rows; add `avr_billing_consents` and `avr_paypal_subscriptions`; add Apollo; rename labels. Ships with a backup/rollback runbook. **Founder approval is required to apply it to production D1.**
3. **PayPal plan provisioning job.** Dry-run by default; creating products/plans in Live needs founder approval. (Creating a plan moves no money, but it is a provider-setting change.)
4. **Subscribe endpoint and consent capture** (route behind both gates).
5. **Webhook → activation and renewal entitlement**, with fixtures for every event type.
6. **Minute Vault PayPal purchase** (port and adapt the PR #500 path).
7. **Failure, suspension, cancellation and reactivation.**
8. **Refunds, reversals, disputes, and Admin exception tooling.**
9. **End-to-end Playwright journey** on a local Worker + D1 with mocked PayPal.
10. **Release preflight and runbook.** Then founder go/no-go.

## 6. Founder decisions needed

- **D1: Recurring model.** Recommended: PayPal Subscriptions with a plan-level setup fee. The alternative is the vault-token, self-scheduled model from PR #500. This blocks slice 2 onward.
- **D2: Validation path.** (a) Mocks and fixtures only, then the first real customer is the first live lifecycle (handoff as written); (b) allow the existing Sandbox app for staging-only lifecycle tests; or (c) one founder-paid Live subscription on the cheapest plan, then refund. The recommendation is (b). It conflicts with the 2026-12-09 Live-only note, so it is the founder's call.
- **D3: When does recurring billing start?** (a) Setup fee plus first month at approval, with included minutes granted at go-live (simplest, and closest to the old Stripe design); (b) setup fee at approval as a PayPal Order, then the subscription is approved at go-live (two customer approvals); (c) subscription `start_time` set to an estimated go-live date (fragile).
- **D4: Merge-equals-deploy.** Approve each Worker PR merge individually, or change the deploy workflow to `workflow_dispatch` only. The second option is a separate PR and needs the founder's say-so.
