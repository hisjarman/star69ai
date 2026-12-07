# RETIRED — 2026-12-07

Star69AI no longer offers the legacy Flex PAYG wallet, per-minute billing or PayPal wallet top-ups. The public client portal and Worker API routes for `/api/client/payg-wallet` and all child paths now return HTTP 410. New customers use the single $99/month membership and one-time Minute Vault bundles only. The historical PAYG tables and call-ledger fields are retained for audit/reconciliation; do not create new wallet records or reactivate these routes. This document below is retained only as historical implementation context and is not an active product specification.

---

# Star69AI Flex — pay-as-you-go implementation

## Approved commercial rules
- Public price: **$0.49 per started AI voice minute** (49 cents per started minute; a $5 wallet credit covers 10 full minutes).
- No monthly subscription, no included minutes, no subscription rollover and no Minute Vault.
- The account must have a positive prepaid USD credit balance before it can receive inbound calls.
- Credit is a prepaid usage balance; it is not cash-redeemable and is separate from subscription minute benefits.
- Customers can add prepaid credit through the authenticated client portal using PayPal. The server creates the PayPal order and credits the wallet only after it verifies the completed order, customer ownership, reference, USD currency and exact amount. The minimum top-up is $5; amounts must be in $5 increments, up to $500. No postpaid billing or automatic reload is used.

## Merged and deployed foundation (2026-11-15)
- Pull request #149 was squash-merged to `main` as `015db97e78d66386995a80f190dc20c3e2ba4892`.
- D1 migration was applied to production database `avr-trust-lab`; both wallet tables and the ledger index were verified.
- Worker `avr-platform-api` received the merged Worker source. Cloudflare reported the new deployment at 100% traffic.
- Existing Worker bindings and secret bindings were preserved by updating script content only.
- `PAYG_INGRESS_GATE_ENABLED` is not configured, so the API correctly reports call eligibility as false. Do not enable it until the ingress gate is live.

## Implemented in the merged foundation
- Added the Flex pricing card and explicit disclosure to `pricing.html`.
- Added D1 tables for Flex wallet status and an auditable credit ledger.
- Added authenticated client wallet-balance API: `GET /api/client/payg-wallet`.
- Added customer-initiated PayPal top-up and capture endpoints: `POST /api/client/payg-wallet/topup` and `POST /api/client/payg-wallet/topup/capture`.
- Added admin wallet listing and retained a manual verified-PayPal credit posting endpoint for controlled administration:
  - `GET /api/admin/payg-wallets`
  - `POST /api/admin/payg-wallets/{customer_id}/credit`
- Wallet top-ups require a unique PayPal invoice/transaction reference and are idempotent via the ledger uniqueness constraint.
- The Worker exposes `canReceiveCalls=false` until the ingress gate is explicitly enabled.

## Launch blocker — do not bypass
The current Retell integration maps inbound numbers directly to Retell agents. The existing Retell webhook is post-call; it cannot reliably stop a call before the AI answers or stop an in-progress call at the exact moment a balance reaches zero. Therefore, a positive wallet alone must NOT be treated as authorization to activate a Flex number.

Before selling/activating Flex, route the business number through a supported telephony ingress/gateway that can synchronously check the wallet before bridging to Retell, enforce a reserve/maximum-call-duration policy, and fail closed when balance is zero or the balance service is unavailable. Test low-balance and concurrent-call cases. Only then set `PAYG_INGRESS_GATE_ENABLED=true`. Do not set it before the ingress gate is deployed and verified.

## Billing details still to finalize
- Define the smallest PayPal top-up denomination and any minimum balance.
- Define whether call usage is billed in full-minute increments or per-second increments. Public copy currently says per AI voice minute; the meter must use the same disclosed rounding rule.
- Add client portal UI for wallet history and top-up instructions.
- Add the pre-answer ingress service and integration tests.


## Inbound webhook update — 2026-11-15
- A separate pre-answer Retell inbound webhook endpoint is being added for customer-number eligibility checks: `/webhooks/retell/inbound`.
- The subscription overage protection branch attaches that endpoint to newly assigned numbers and provides an admin action to attach it to existing assigned numbers.
- For Flex, the endpoint remains fail-closed unless `PAYG_INGRESS_GATE_ENABLED=true` and the wallet is funded with sufficient positive balance. The current Worker now reserves available whole-minute capacity before allowing a call, limits the agent call duration to the reserved amount and Call Shield cap, and settles usage at $0.49 per started minute from the wallet ledger. Do not enable the flag or activate Flex based on source inspection alone; controlled inbound and concurrency tests are still required.
- Flex must still pass controlled tests for per-call usage deductions, concurrent-call protection, maximum call duration, low-balance rejection and zero-balance rejection before the gate can be enabled. The current reservation code caps an individual reservation at 60 minutes before the Call Shield duration cap; do not describe this as a 10-minute allowance.
