# Star69AI Optional Products & Services — Pricing and Release Specification

**Status:** Draft catalog and pricing proposal — not public, not purchasable, not activated  
**Payment rule:** PayPal is exclusively for the $69 one-time setup fee and six-/twelve-month prepaid memberships. Stripe handles monthly membership, minute bundles, every recurring add-on, and every fixed-price one-time service when that checkout is implemented.

## Pricing principles

1. The $99/month managed membership includes ordinary receptionist operation: call answering, standard call handling and routing, standard supported voices/languages, business knowledge/FAQ management, call recordings/transcripts/summaries where enabled and consented, standard reporting, routine configuration and maintenance.
2. Do not charge separately for ordinary Retell features merely because Retell exposes a technical toggle.
3. Price extra capacity and ongoing managed services competitively against published competitor offers, but protect contribution margin. Provider usage that is variable or not yet metered must not be represented as an unlimited fixed-price inclusion.
4. Existing user direction is to absorb third-party incidental charges of $2/month or less and disclose/pass through verified provider costs above $2 when those costs are outside the included membership. Obtain affirmative approval first.
5. Custom engineering uses the internal planning reference of $20/hour plus disclosed dedicated resources and third-party costs. Quote custom work rather than guessing a fixed price.
6. No automatic SMS, outbound, chat, QA or other usage overages. Usage caps, metering, consent, tax treatment, cancellation and refund behavior must be tested before a variable-use item is activated.

## Proposed recurring add-ons

| Add-on | Proposed price | Scope / boundary |
|---|---:|---|
| SMS Automation | $9/month | Managed SMS workflow/configuration only; message/carrier usage separately disclosed and not yet automatically metered |
| Website AI Chat | $19/month | Managed website chat; conversation cap and AI-message cost validation required before activation |
| Additional Phone Number | $7/month | One additional managed Retell number; porting/carrier charges confirmed separately |
| Additional Concurrent Call | $12/month per slot | Only above Retell's first 20 included concurrency slots |
| Additional Knowledge Base | $10/month each | Only beyond Retell's first 10 included knowledge bases |
| Additional AI Receptionist | $19/month | One additional managed agent; exceptional setup/number cost disclosed |
| Additional Business Location | $29/month | Location-specific hours, routing and knowledge |
| Calendar & Appointment Integration | $19/month | One supported standard connector; custom work quoted |
| CRM Integration | $39/month | One supported standard connector and routine maintenance; custom API work quoted |
| Intelligent Directory Operator | $29/month | One approved directory-style routing/lookup service |
| Advanced Intelligence Reports | $9/month | Enhanced reporting beyond standard membership reporting |
| Payment-Link Workflow | $9/month | Managed payment-link workflow; customer's processor fees remain separate |
| Outbound Follow-Up Management | $29/month | Managed workflow configuration only; per-dial/carrier usage is not included |

## Quote-only Retell and engineering options

- Custom voice cloning (consent and rights verification required).
- Custom AI workflows and additional call flows/departments.
- Custom CRM, API, calendar, booking, restaurant reservation and business-system integrations.
- Complex multi-location routing and custom directory projects.
- Advanced denoising, safety guardrails, PII removal, AI quality assurance, batch outbound dialing, branded outbound calling and verified phone numbers. Confirm the current Retell billing unit and cost before quoting or activating.
- Restaurant reservation integrations, custom APIs/webhooks, additional call flows/departments, dedicated Cloudflare AI Worker resources, custom analytics, custom website-chat experiences and priority-support arrangements.

Quote-only does not mean free. Each quote must identify one-time labor, recurring maintenance, dedicated resources and pass-through provider costs.

## Competitive benchmarks checked 2026-12-02

- Rosie publishes Website Texting at $50/month with 25 conversations and $1 per additional conversation.
- Dialzara is listed at $19/month for its SMS agent plus $0.05/message.
- Klugon lists additional phone lines at $9/month; Tactly lists $10/month for a non-US phone number; Iris AI lists $10/month for an extra local number and $99-$199/month for CRM or booking integrations.
- SimplAssist lists website chat at $15/month and SMS + web chat at $49/month with a $25 SMS activation fee.
- Retell's public rate card lists $2/month per Retell phone number, $8/month per additional concurrency slot, $8/month per knowledge base beyond the first ten, SMS at $0.01/message, advanced denoising at $0.005/minute, safety guardrails at $0.005/minute, PII removal at $0.01/minute, QA at $0.10/minute after the first 100 free minutes, batch dialing at $0.005/dial and branded outbound calling at $0.10/call.

These are public list-price snapshots, not guaranteed quotes or a claim that competitor products are identical. Confirm provider rates and current competitor offers before activation.

## Stripe / entitlement implementation

- Every recurring add-on is a Stripe subscription Checkout item and requires an active customer-controlled membership, explicit recurring billing consent and an authenticated customer.
- Stripe webhook reconciliation creates/updates the add-on entitlement; cancellation must stop the entitlement without affecting the membership.
- Fixed one-time add-on checkout is not implemented by the current generic recurring-add-on route. Keep custom/one-time engineering services quote-only until a separate Stripe one-time purchase flow and fulfillment ledger exist.
- Usage-priced features must remain unavailable until metering, usage caps, Stripe billing, consent and refund/reversal handling are implemented.
- All catalog entries in migration `20261206_optional_retell_addons_catalog.sql` are intentionally `draft`, `is_public=0`, with no Stripe IDs.
- Do not create Stripe live products/prices, enable the billing feature flag, deploy the Worker, run the migration on production, or publish checkout until test-mode, provider-cost, tax, entitlement, webhook replay, refund/dispute, cancellation and responsive QA gates pass.

## Checkout sequence

- Monthly customer: PayPal captures the $69 setup fee first; only after server-side verification does the account unlock Stripe checkout for the $99/month membership.
- Prepaid customer: PayPal collects $495 for six months or $990 for twelve months; setup is waived.
- Minute bundles and all add-ons: Stripe.
- No PayPal links for add-ons, monthly membership or minute bundles.

**Important existing-flow discrepancy:** current Worker code still has the monthly subscription route before the PayPal setup route, and the setup route rejects checkout until the membership is paid. This must be reversed in a separately tested Worker change before the monthly PayPal-setup-first journey can be claimed live.
