# Star69AI Mission Control — Command Center Feature Parity Roadmap

**Updated:** 2026-12-03
**Purpose:** Define the customer-facing operations console and distinguish verified capabilities from planned work.

## Product architecture

Star69AI is the customer product and control plane. Retell is a managed voice/telephony provider behind the service. Customers must not need Retell credentials or direct provider access.

The client console and internal Operations Command must be separate:
- **Client Mission Control:** tenant-scoped visibility and approved controls for that customer's agents, numbers, calls, data, monitoring, integrations and billing.
- **Operations Command:** cross-tenant provisioning, provider diagnostics, credential management, compliance administration, incident response and support tooling.

## Navigation target

1. **Build:** Agents; Knowledge Base; Simulated Testing.
2. **Deploy:** Phone Numbers; Dialing (only when enabled/authorized); agent-to-number assignment; inbound routing and transfers.
3. **Data:** Call History; Chat History; Contacts and Leads; transcripts, recordings and summaries.
4. **Monitor:** Performance Analytics; Live Monitoring; AI Quality Assurance; Alerts; Call Shield; reliability.
5. **System:** Integrations; Webhooks; API Access; Billing and Usage; Compliance; Workspace; Reliability and Limits; Settings.

Only pages backed by working tenant-scoped services should be exposed as operational controls. Do not create dead-end menu links, fake metrics, simulated alerts, or controls that imply a provider action succeeded when it did not.

## Verified current client-console baseline

- Existing: Mission Control overview and recorded-call performance summaries.
- Existing: managed receptionist view and agent configuration summary.
- Existing: Knowledge Center (guides; not a customer-editable document KB manager).
- Existing: Call Activity with available call summaries/transcripts/recordings.
- Existing: Receptionist Intelligence and Call Shield.
- Existing: integrations request/catalog workflow (request and review, not a claim that every integration is connected).
- Existing: billing/usage UI, with customer-controlled billing still gated in production.
- Existing: support request workflow.
- Phone numbers: assigned-number display exists; customer self-service search/purchase/assignment is not implemented.
- Not verified/available as complete customer modules: live call monitoring, full AI QA evaluation/result management, configurable alert center, chat history, contacts CRM, customer webhooks/API keys, workspace administration and reliability/limits controls.
- Simulated agent testing and provider-side QA/monitoring must be separately audited against current Retell API features before promising parity.

## Phone-number purchase and assignment — required workflow

1. Customer completes the applicable setup and membership payment, and the receptionist is approved.
2. Client requests a number, selecting country/region/area code or a suitable available number.
3. Server checks tenant ownership, agent approval, number availability, current catalog price and customer consent.
4. Star69AI creates a Stripe Checkout session for the disclosed recurring number rental (or another explicitly approved billing structure). No provider purchase occurs before verified payment.
5. A signed, idempotent Stripe webhook confirms payment and creates a durable provisioning intent.
6. Cloudflare Worker calls Retell's phone-number purchase API using Star69AI's server-side Retell credential, assigns the approved inbound agent, and stores provider number ID, E.164 number, customer ID, agent ID, status, recurring price and idempotency key.
7. Server verifies the returned number and agent assignment, then performs an inbound test/activation check before showing Active.
8. On failure, record a retryable state and reconcile/refund the Stripe charge according to approved policy. Never create duplicate provider numbers on webhook replay.
9. On cancellation or failed renewal, apply a documented grace/suspension/port-out policy. Do not release a number automatically without customer notice and portability/retention checks.

**Ownership model:** Retell number is held in Star69AI's provider account. Star69AI's database maps it to exactly one customer workspace and approved agent. Customer sees and manages the assigned service through Star69AI; they do not receive Star69AI's Retell API key. Number portability and release rights must be explained in the customer terms.

## Provider and billing safeguards

- Retell currently documents purchased phone numbers at $2/month for the documented number type; verify country/type-specific price and current provider billing before publishing any customer price.
- The customer's Stripe payment is to Star69AI. Retell bills Star69AI's provider account separately. Do not represent this as Stripe paying Retell directly.
- Customer-facing recurring price must be explicit and separately consented to. Reconcile Stripe entitlement with provider rental status.
- Keep Retell API key only in Worker secrets. Never expose it to browser code or customer API settings.
- Enforce strict tenant scoping on every read/write; one customer must never see, reassign or release another customer's numbers.
- Use idempotency keys, durable provisioning states, retry queues and reconciliation for Stripe webhooks and Retell API failures.
- Preserve existing phone numbers and routing during migration; no destructive release or reassignment as part of UI work.

## Release gates

Current production handoff (2026-12-03) records the new membership catalog as draft/non-public and the checkout feature flag as not ready for activation. Stripe/PayPal end-to-end checkout/webhook tests, refunds/disputes/replay, prepaid entitlements, tenant isolation, concurrency, legal terms, margin review and authenticated client/admin QA remain release gates. Therefore this PR must not activate checkout, purchase numbers, publish catalog entries, change Worker secrets, modify production D1 or alter live routing.

## Phased delivery

- **Phase 1 — information architecture:** group existing working pages under Build / Deploy / Data / Monitor / System; add a Phone Numbers page that shows currently assigned numbers and clearly states that self-service purchasing is not yet enabled.
- **Phase 2 — phone provisioning foundation:** additive D1 schema, tenant-scoped API endpoints, Stripe recurring rental checkout, signed webhook and idempotent Retell provisioning; tests for duplicate events, provider failures, refunds, cancellation and tenant isolation.
- **Phase 3 — operations and data:** dedicated contacts, chat history, live monitoring and alerting backed by real event streams and storage.
- **Phase 4 — quality and governance:** configurable AI QA sampling/evaluations, scorecards, workspace controls, webhooks/API, compliance evidence and reliability dashboards.
- **Phase 5 — production acceptance:** full browser/provider tests, measured accessibility/responsive QA, incident and recovery runbooks, and explicit founder release approval.

## Founder-approved phone fulfillment direction — 2026-12-03

Retell remains the sole phone-number provider. Do not add Twilio or another retail provider.

### Supported first-release experience

- Customer requests a Retell-supported number by country, area code and supported number type. The initial direct-purchase scope is US and Canada; country/type availability and requirements must be checked against current Retell documentation and account eligibility.
- Retell's documented purchase API creates a number using supported inputs such as area code/country and returns the number purchased. It does not provide a supported public retail-inventory search endpoint that lets Star69AI reliably list every available number and let customers select an exact number before purchase.
- Do not call Retell's undocumented/internal number-list endpoint to simulate retail inventory. The documented list-numbers endpoint lists numbers already owned by the Retell account, not unpurchased inventory.
- Therefore, do not advertise an exact-number live marketplace until Retell provides a supported inventory-search API. For phase one, present a transparent number request flow (country, area code, local/toll-free where supported, preferences), then Solomon manually purchases through the Retell dashboard and records the exact returned number.
- After the owner records the purchase, Operations Command assigns the number to the correct tenant and approved Retell agent using the supported update-number operation, verifies the provider response and inbound routing, and marks the order active only after a test call.
- Never automatically purchase a number, expose RETELL_API_KEY, or charge a customer from this workflow. Number rental price, Star69AI charge, recurring terms, and customer consent must be displayed and approved before billing is enabled.
- The founder's separate company number preference remains Las Vegas 702 with digits beginning 69, with 725 as fallback. The existing public demo number +14698193737 must remain unchanged.

### Manual order lifecycle

requested → reviewing → quoted → customer_approved → awaiting_purchase → purchased → assignment_pending → active

Declined, cancelled and failed are terminal/exception states with an auditable admin note. Store the requested country/area code/type, quote and consent timestamps, exact purchased E.164 number, Retell provider number ID, target customer and approved agent. Enforce tenant-scoped reads, admin-only fulfillment actions, idempotent assignment, and no duplicate provider purchase on retries.

### Current limits and evidence

Retell's current official documentation describes Retell-managed US and Canada phone-number purchasing. The documented Create Phone Number API accepts country_code, area_code and toll_free parameters; GET Get Phone Number retrieves a specific purchased number; POST /v2/list-phone-numbers lists and filters numbers already in the account with pagination. The list endpoint is not an unpurchased-number inventory search, so it must not be presented as one. Star69AI verifies a manually purchased number with GET Get Phone Number, then syncs it locally; it uses the documented POST list endpoint for account synchronization. Confirm account eligibility, supported number type, regulatory requirements and actual monthly price in Retell before quoting. References: Retell current Purchase Phone Number guide and API references for Create, Get and List Phone Number.

### Competitive benchmark — HelloAnswer and VoiceAIWrapper

The phone-number experience should borrow proven workflow patterns without copying either product's provider architecture:

- **HelloAnswer:** its published terms describe a management layer over the agency's own connected Retell account. The agency connects its Retell API key; HelloAnswer uses it server-side for agent management, number provisioning and call data. Client workspaces are scoped to the agency's brand and permissions. This is the closest product reference for Star69AI's Retell-only approach.
- **VoiceAIWrapper:** its public FAQ says it does not provide phone numbers; customers use a telephony provider such as Twilio, Telnyx, Zadarma or SIP. Its product supports provider integrations and client portals, while the telephony account/provider handles the number itself. This is a broader multi-provider model and is not Star69AI's chosen architecture.
- **Star69AI:** keep the HelloAnswer-style branded customer experience and operations controls, but retain the founder's explicit manual-purchase policy. Customers request a country/area code and number type; Star69AI quotes the recurring rental; the customer approves; Solomon purchases directly in Retell; the number is synced, assigned to the customer's approved agent and tested before it is marked active. Do not expose provider credentials or claim a live inventory search.
- **Release-one support boundary:** request form currently accepts US/Canada local numbers and US toll-free requests only. Actual eligibility, inventory and regulatory requirements must be confirmed in the Retell account before quoting. No number is purchased automatically and no customer charge is collected by this workflow.

Reference pages reviewed 2026-12-03: HelloAnswer Features and Terms; VoiceAIWrapper FAQ and Pricing; Retell phone-number purchase guidance.

