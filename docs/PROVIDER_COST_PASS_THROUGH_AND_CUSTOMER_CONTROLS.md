# Provider-Cost Pass-Through and Customer-Selected Capabilities

**Status:** Founder-approved commercial and product rule, 2026-12-11  
**Applies to:** Retell AI and other third-party provider capabilities purchased or consumed on behalf of a Star69AI customer.  
**Implementation status:** This document records the approved target behavior. It does not mean the customer controls, billing automation, or provider reconciliation is already implemented or live.

## 1. Commercial principle

Star69AI memberships have a fixed recurring base price. Customers may separately choose optional provider capabilities and usage-based services that Star69AI makes available for their account. The base membership price does not fluctuate merely because a customer enables an optional capability.

For every additional provider cost that is attributable to a customer, authorised by that customer, and not already covered by the membership, the default customer charge is:

`customer charge = verified provider cost × 1.15`

This is a **15% markup on provider cost**, not a 15% gross margin. Apply it consistently to eligible incremental provider costs, regardless of whether the provider bills per minute, call, message, number, knowledge base, concurrent call slot, month, or another unit. The billing engine must preserve the provider's native unit and billing period.

Examples:
- $1.00 verified provider cost → $1.15 customer charge.
- $10.00 → $11.50.
- $50.00 → $57.50.
- $100.00 → $115.00.

Do not apply the markup to a cost twice. Do not add a separate customer charge for a provider cost already covered by the fixed membership, included minutes, or included standard phone number. Those costs remain recorded internally for profitability and reconciliation. The 15% rule applies to separately billable incremental provider costs.

## 2. Fixed membership versus optional provider costs

- The membership price remains fixed for the active billing period.
- Membership entitlements and included allowances remain as stated in the accepted plan.
- The first standard business phone number and the included minute allowance are covered by the membership; their provider costs are tracked internally and are not billed again as separate usage items.
- Customers can choose from supported optional capabilities presented in their Star69AI account. Availability depends on provider support, customer plan, technical compatibility, regulatory requirements and Star69AI approval.
- Optional provider features must not be silently enabled. A customer must see the feature, charging unit, current provider rate, 15% markup, resulting customer rate, any recurring commitment, and any usage/spending limit before authorising it.
- A selection may be enabled only after the customer's affirmative authorisation is recorded. Disabling a feature prevents future use/renewal where technically possible; already-incurred provider costs remain payable.
- If a provider price changes, refresh the displayed rate and notify affected customers. Obtain renewed authorisation before imposing a materially higher recurring commitment or exceeding the customer's previously authorised spend/rate limit.

## 3. Provider catalogue and rate transparency

Maintain a versioned catalogue of supported provider capabilities. Each entry should include:
- Provider and capability identifier.
- Description and customer-facing purpose.
- Billing unit: per minute, call, message, number, knowledge base, concurrent slot, monthly subscription, or other provider-defined unit.
- Provider list rate and currency, source/evidence, and last-verified timestamp.
- Whether the rate is variable, recurring, usage-based, tiered, minimum-committed, or dependent on configuration.
- Star69AI 15% markup and customer-facing rate.
- Effective date, applicable account/region, and any prerequisites or limits.
- Whether the cost is included in the membership, optional and separately billable, or internal-only.

Use current provider account data and official provider pricing/API evidence where available. Do not hardcode an illustrative web calculator estimate as a guaranteed rate. Where a cost cannot be verified before use, label it as an estimate, set an explicit customer limit, and reconcile against the provider-confirmed actual. Do not create a final usage charge from an estimate alone.

## 4. Customer selection and controls

The customer portal should provide a clear capability catalogue and controls to:
1. Inspect each supported capability and what it does.
2. See the provider cost, 15% markup, customer rate, billing unit and any recurring component.
3. See an estimate based on expected usage, clearly distinguished from an actual bill.
4. Enable or disable optional features with recorded consent.
5. Set per-feature and aggregate monthly spending limits where usage can vary.
6. Review current selections, effective dates, actual usage, provider-cost evidence and billed amounts.
7. Request a change or cancellation and see when it takes effect.

Do not expose raw Retell credentials, unrestricted Retell workspace administration, or provider controls that could affect another customer's agents or costs. Star69AI remains the managed-service operator and mediates safe, tenant-scoped selections.

## 5. Metering, reconciliation and invoicing

The payment engine must support multiple provider billing units and recurring/usage charges. It must:
- Associate every provider cost with the correct customer, agent, phone number, capability, source event and billing period.
- Store immutable provider-cost snapshots and preserve provider event/call IDs, rate version, source evidence, currency, quantity, unit, calculation and timestamps.
- Deduplicate retries and webhook replays; never sum cumulative Retell call-cost snapshots. For transferred calls, reconcile against the latest provider-confirmed cumulative cost after transfer completion.
- Separate internal provider cost from the customer receivable.
- Apply the 1.15 multiplier once to eligible incremental cost, with explicit rounding and currency rules.
- Respect included minutes, included numbers, plan entitlements, customer selections, consent, per-feature limits and aggregate spending caps.
- Reconcile estimated charges to provider-confirmed actuals and issue transparent adjustments/credits when required.
- Create Stripe invoice items idempotently, with human-readable descriptions, billing units and periods.
- Itemise the fixed **Managed AI Receptionist Service** membership separately from eligible **Voice & Telecommunications** charges and other optional provider services. Do not invent a fixed split of the membership price into provider cost and managed-service revenue; any such split requires separate founder approval and substantiation.
- Preserve an auditable record linking customer authorisation, provider actual, 15% calculation and Stripe invoice item.

Provider usage may include silence, hold time, transfer telephony, short-call minimums, prompt-size multipliers, and other provider-specific rules. Use the actual provider billing semantics for each capability rather than assuming the displayed call duration always equals billable quantity.

## 6. Safety and failure behavior

- Do not enable an optional feature until consent and its rate/limit are recorded.
- Do not continue variable-cost activity beyond an applicable customer limit. Use the configured fallback, such as forwarding or voicemail, where safe and supported.
- Do not block emergency or legally required behavior based solely on a commercial spending control; define and test fallback behavior separately.
- Never charge twice for a cost already included in the membership or previously invoiced.
- Keep provider billing and customer billing separate: a provider invoice is evidence of Star69AI's cost, not itself proof that the customer authorised that charge.
- Apply applicable tax treatment separately and transparently; do not assume the 15% markup settles tax obligations.
- Keep checkout and billing fail-closed until signed webhooks, idempotency, tenant isolation, consent, spending caps, usage reconciliation, refunds/credits and invoice lifecycle pass isolated staging tests.

## 7. Retell-specific capability discovery

Retell's published pricing is modular and can include voice infrastructure, LLM/model usage, text-to-speech voice, telephony, and optional features. Other costs may be charged per month, number, knowledge base, concurrent call capacity, call, dial or message. Rates and available models/features change; the current official pricing page and calculator must be checked rather than relying on stale examples.

The integration should discover and expose only capabilities Star69AI can safely provision and meter. Retell API/webhook access and call-cost information can support usage reconciliation, but each cost type needs an explicit mapping to customer selection, billing unit, provider evidence and consent. Workspace-level resources (for example shared concurrency) must not be represented as an individual customer's dedicated resource unless Star69AI actually reserves and measures it.

## 8. Delivery sequence

1. Read-only inventory of current Retell API integration, agent configuration, webhooks, cost snapshots, D1 schema and Stripe invoice helpers.
2. Build a provider capability/rate catalogue with source timestamps and customer-safe descriptions.
3. Add tenant-scoped customer selections, consent records, effective dates and spending limits.
4. Add unit-aware usage ledger and provider-confirmed reconciliation for each supported cost type.
5. Add transparent customer portal controls and estimates.
6. Add idempotent Stripe invoice items and customer invoice history.
7. Prove the full lifecycle in isolated staging with signed Retell/Stripe events, duplicate/retry cases, transfers, cancellation, rate changes, caps, tenant isolation and no-double-billing tests.
8. Obtain explicit founder approval before production migration, checkout activation, live billing or deployment.

## 9. Source references

- Retell pricing: https://www.retellai.com/pricing
- Retell pricing calculator: https://www.retellai.com/pricing-calculator
- Retell Voice AI API and webhook overview: https://www.retellai.com/features/voice-ai-api

Provider rates are dynamic. These links are references for capability/rate verification, not a promise that a particular rate or feature is available to every Star69AI customer.
