# Retell-to-Stripe reconciliation test design

## Purpose

This test proves that one tenant’s Retell activity produces the correct internal usage records and the correct Stripe invoice outcome. It covers provider-cost separation, idempotency, transfer snapshots, customer consent, spending caps, additional-number invoice items, Stripe lifecycle transitions, and tenant isolation.

The test runs only against isolated staging resources. It uses a staging D1 database and Stripe test mode. It never uses production customers, production D1, live Stripe mode, or live Retell numbers.

## Accounting boundary

Customer usage and provider cost are separate accounting paths.

- Retell duration settles included minutes first, then purchased minutes. Any customer-billable overage requires explicit consent and a customer-set cap.
- Retell `combined_cost` is provider-confirmed internal evidence. It is not automatically converted into a customer charge.
- The fixed membership covers included minutes and one standard number; their provider costs remain internal and cannot be billed twice.
- Every additional provider cost authorised by the customer and not already covered by membership is charged at verified provider cost × 1.15, preserving the provider's native unit (minute, call, message, number/month, knowledge base/month, concurrency slot/month, etc.). This is a 15% markup, not a 15% margin.
- Optional provider features require a versioned verified rate, customer consent, authorised customer rate and applicable spending cap before activation. Estimates remain non-billable until reconciled to provider-confirmed actuals.

## Required harness

The staging harness should provide these adapters:

- `D1TestDatabase`: applies the base schema and billing migrations to a fresh database.
- `WorkerHarness`: invokes signed Worker routes with controlled environment flags.
- `RetellFixtureServer`: returns deterministic `get-call` records and signed webhook payloads.
- `StripeTestAdapter`: records Checkout, invoice-item, finalization, payment, void, and webhook requests.
- `Clock`: freezes billing-period and webhook-replay time.
- `TenantFixture`: creates two independent customers, agents, numbers, memberships, billing profiles, and minute periods.

The Stripe adapter must assert request metadata, not only amounts. Every invoice item must identify the tenant, billing period, source event, and D1 batch.

## Canonical scenarios

Create Tenant A and Tenant B with separate Clerk, Retell, and Stripe identifiers. Give each an Apollo membership with 200 included minutes. Give Tenant A one included number and one additional number. Use a verified provider cost of 200 cents for each number, an approved price of 0 cents for the included number, and 230 cents for the additional number.

Run these scenarios in order:

1. **Included call:** a signed 90-second `call_ended` event decreases the included-minute period by 90 seconds, creates one provider-cost evidence row with `customer_billable=0`, and creates no invoice item.
2. **Allowance boundary:** calls that cross the included allowance consume purchased minutes next. With overage disabled, the system stops or records a review state and creates no customer charge.
3. **Consented overage:** after a customer-authored consent event with a monthly cap, a small overage creates one approved usage batch and one matching Stripe line item. The amount uses the approved customer-facing usage rule, never the Retell provider cost.
4. **Cap exhaustion:** additional calls cannot exceed the remaining cap. The system stops safely or bills only the explicitly approved remaining amount.
5. **Transfer lifecycle:** `call_ended`, `call_analyzed`, and `transfer_ended` snapshots are retained. Duplicate deliveries create no extra debit or charge. Final cumulative provider cost is selected rather than summed with provisional snapshots.
6. **Additional numbers:** the included number creates no customer line item. The additional number creates exactly one 230-cent line item and one matching D1 batch. Replaying `invoice.created` creates no duplicate.
7. **Stripe lifecycle:** finalized, paid, failed, retried, and voided invoices produce monotonic, idempotent D1 status changes while preserving immutable audit records.
8. **Tenant isolation:** a Tenant A request referencing Tenant B’s phone, agent, subscription, invoice, or event is rejected or quarantined without mutation or disclosure.
9. **Failure handling:** invalid signatures, stale timestamps, missing provider cost, provider timeout, D1 failure, and Stripe item failure are retry-safe and never create a submitted batch without a Stripe item ID.

## Reconciliation invariants

```text
usage debits == settled Retell duration under the approved unit rule

included consumed + purchased consumed + remaining balances
    == starting committed minutes - expiry and dispute adjustments

approved D1 customer charges == Stripe invoice line amounts

provider-cost evidence is never a customer charge without an approved customer-facing rule

one source event or source period creates at most one credit, debit, invoice batch, and invoice item

all records in a reconciliation chain have the same customer_id
```

Calculate these values from independent D1 queries and the Stripe adapter request log. Do not rely only on HTTP 200 responses.

## Acceptance evidence

Retain the commit, migration checksums, sanitized D1 snapshots, fixture event hashes, Stripe test object IDs, invoice line assertions, reconciliation totals, replay results, and failure-case results. Do not retain keys, webhook secrets, tokens, recordings, transcripts, or unredacted customer data.

The existing `recordRetellCallCost` path records provider-confirmed cost as non-billable evidence. That behavior must remain unchanged until an approved customer-facing overage rule and consent path exist. Production readiness additionally requires owner approval, a reviewed migration plan, a production backup, and an explicit billing-gate decision.


## Customer-selected provider capabilities

The additive schema in `cloudflare/migrations/20261211_provider_capability_catalog_and_usage.sql` is the first persistence foundation for this model. It adds:
- A versioned provider capability catalogue with native billing units, source URL, rate-check timestamp and draft/verified/available lifecycle. Rates are intentionally unseeded; no provider rate is assumed.
- Tenant-scoped customer selections with consent version/time/actor, frozen provider and customer unit rates, 15% markup and monthly cap.
- An append-only, idempotent provider usage-cost ledger that separates provider cost from customer charge and prevents estimated or membership-included cost from being customer-billable.

The migration is additive and has **not** been applied to staging or production. The new contract test is `tests/provider-capability-catalog.test.py`. This is schema groundwork only: no customer portal controls, provider catalogue sync, provider-specific metering adapters, or generic Stripe invoice item worker has been completed or enabled.

The current Retell call snapshot path remains internal provider-cost evidence. It must not be automatically charged until the relevant capability selection, billing unit, customer authorisation, allowance treatment, actual cost and cap are reconciled. Workspace-shared resources must not be misrepresented as customer-dedicated capacity.
