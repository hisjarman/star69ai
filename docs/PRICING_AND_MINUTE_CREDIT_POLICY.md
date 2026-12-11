# Minute Allowances, Purchased Credits and Refund Policy

**Founder-approved commercial policy — 2026-12-12**
**Status:** Approved product and billing rule; implementation and legal review remain separate release gates.

## Monthly memberships

| Membership | Monthly price | Included minutes | Effective included rate |
|---|---:|---:|---:|
| Apollo · Launch | $69 | 200 | $0.3450/min |
| Solaris · Growth | $99 | 400 | $0.2475/min |
| Atlas · Scale | $269 | 1,200 | $0.2242/min |
| Olympus · Enterprise | $369 | 2,000 | $0.1845/min |

The first standard business phone number and basic receptionist configuration are included in every paid membership. Included monthly minutes reset at paid renewal and do not roll over. Consume current-period included minutes before purchased minutes.

## Purchased extra minutes

- Any positive whole-minute quantity, subject to the 5,000-minute account balance ceiling.
- Price per minute follows the customer's current membership effective rate: monthly membership price divided by included monthly minutes.
- Calculate the total in integer cents with a deterministic rounding rule and show the exact total before payment authorisation.
- Snapshot the plan, allowance denominator, quantity, calculation and total at purchase. Later plan changes do not reprice already-purchased credits.
- No 600-minute bonus or other bonus-minute promotion applies.
- Purchased minutes never expire. Monthly included minutes still reset at renewal.
- Consume current-period included minutes first, then purchased minutes.

## Account closure and refunds

A customer closing their account may request a refund of the unused purchased-minute balance. Account deletion must not automatically erase or forfeit paid credits. Calculate the refund from the original purchase snapshot and unused paid quantity, excluding minutes already consumed, subject to legally required adjustments. Preserve transaction, credit ledger, consumption and refund evidence.

This does not promise an automatic refund on every routine membership cancellation while the account remains open. Do not represent refunds as automated until that workflow is implemented and tested.

## Optional provider capabilities

Basic receptionist configuration is included. Optional advanced provider capabilities remain separately customer-selected and are billed at verified incremental provider cost × 1.15, only when not already included and after affirmative customer authorisation. The 15% is a markup, not a 15% gross margin.

## Legal and accounting review

Never-expiring purchased service credits and customer refunds can raise prepaid-credit, gift-certificate, unclaimed-property, tax, consumer-protection and accounting questions. This is a commercial design decision, not a legal classification. Before checkout opens, qualified counsel should review Nevada and other applicable state/federal requirements, including dormant balances and account closure. Do not solve dormant-credit obligations by deleting accounts or balances.

## Release boundary

Publishing this policy and changing source code does not enable checkout, apply D1 migrations, activate catalog rows, create live prices, deploy the Worker, or authorise live charges/refunds. Those remain separate acceptance and approval steps.