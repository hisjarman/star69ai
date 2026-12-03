# Star69AI Optional Products & Services — Pricing and Release Specification

**Status:** Catalog copy may be published for discovery; add-on prices remain unpublished and checkout disabled  
**Payment rule:** PayPal is exclusively for the $69 one-time setup fee and six-/twelve-month prepaid memberships. Stripe handles monthly membership, minute bundles, every recurring add-on, and every fixed-price one-time service when that checkout is implemented.

## Pricing principles

1. The $99/month managed membership includes ordinary receptionist operation: call answering, standard call handling and routing, standard supported voices/languages, business knowledge/FAQ management, call recordings/transcripts/summaries where enabled and consented, standard reporting, routine configuration and maintenance.
2. Do not charge separately for ordinary Retell features merely because Retell exposes a technical toggle.
3. Price extra capacity and ongoing managed services competitively against published competitor offers, but protect contribution margin. Provider usage that is variable or not yet metered must not be represented as an unlimited fixed-price inclusion.
4. Existing user direction is to absorb third-party incidental charges of $2/month or less and disclose/pass through verified provider costs above $2 when those costs are outside the included membership. Obtain affirmative approval first.
5. Custom engineering uses the internal planning reference of $20/hour plus disclosed dedicated resources and third-party costs. Quote custom work rather than guessing a fixed price.
6. No automatic SMS, outbound, chat, QA or other usage overages. Usage caps, metering, consent, tax treatment, cancellation and refund behavior must be tested before a variable-use item is activated.

## Proposed recurring add-ons

| Add-on | Pricing treatment | Scope / boundary |
|---|---|---|
| SMS Automation | Competitive fixed management fee + actual SMS/provider cost plus 15% | Message/carrier usage must be metered and disclosed |
| Website AI Chat | Lowest sustainable competitive fixed fee; variable AI usage at cost + 15% | Conversation cap and provider usage validation required |
| Additional Phone Number | Actual attributable recurring provider/carrier cost + 15% | Confirm number rental, carrier and porting charges |
| Additional Concurrent Call | Actual Retell recurring cost + 15% | Only above included concurrency |
| Additional Knowledge Base | Actual Retell recurring cost + 15% | Only beyond included knowledge bases |
| Additional AI Receptionist | Competitive fixed management fee; extra provider resources at cost + 15% | Agent setup/number costs separately disclosed |
| Additional Business Location | Lowest sustainable competitive fixed management fee | Location-specific hours, routing and knowledge |
| Calendar & Appointment Integration | Lowest sustainable competitive fixed management fee | Supported connector only; third-party charges disclosed |
| CRM Integration | Lowest sustainable competitive fixed management fee | Standard connector; custom API work quoted |
| Intelligent Directory Operator | Competitive scope-based fixed fee; usage at cost + 15% | Directory and call usage separately measured |
| Advanced Intelligence Reports | Lowest sustainable competitive fixed management fee; Retell QA at cost + 15% | No unmetered QA inclusion |
| Payment-Link Workflow | Lowest sustainable competitive fixed management fee | Processor fees remain separate |
| Outbound Follow-Up Management | Competitive fixed management fee + actual dial/carrier cost + 15% | Metered outbound usage required |

No numeric add-on retail prices are approved until current invoices, usage exports, actual service scope and competitor offers are reconciled. The public catalog must label these as request/quote items until then.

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

- Recurring add-ons use Stripe subscription Checkout with explicit recurring consent and authenticated customer access.
- Fixed one-time add-on checkout is not implemented. Keep one-time engineering quote-only until Stripe one-time purchase and fulfillment ledger exist.
- Usage-priced features remain unavailable until provider metering, cost reconciliation, usage caps, Stripe billing, consent and refund/reversal handling are implemented.
- The migration seeds all items as draft/non-public with no Stripe IDs and no retail amount.
- Do not enable CUSTOMER_CONTROLLED_BILLING_ENABLED, create Stripe live prices, or activate billing until PayPal-first setup, test-mode checkout, provider-cost, tax, entitlement, webhook replay, refund/dispute, cancellation and browser QA gates pass.

## Checkout sequence

- Monthly customer: PayPal captures the $69 setup fee first; only after server-side verification does the account unlock Stripe checkout for the $99/month membership.
- Prepaid customer: PayPal collects $495 for six months or $990 for twelve months; setup is waived.
- Minute bundles and all add-ons: Stripe.
- No PayPal links for add-ons, monthly membership or minute bundles.

The public catalog can describe services and invite a request, but must not imply that add-on checkout or PayPal-first onboarding is live until those flows have been implemented and tested.
