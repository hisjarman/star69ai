# Star69AI

**Star69AI — Communications, Evolved.**

Star69AI is a managed AI receptionist service for U.S.-based local service businesses. We configure, customise, test, monitor and improve AI phone receptionists, with a human in the loop for review, exceptions and production-critical decisions. Customers do not have to build prompts or manage the underlying voice platform.

- Website: https://star69ai.com
- Demo request: https://star69ai.com/get-started.html
- Repository: https://github.com/hisjarman/star69ai
- Operator / invoicing name: SIMIAPP CLOUD
- Founder: Solomon Jarman

## Current commercial source of truth — 2026-12-10

This section reflects the founder-confirmed offer. The dated commercial section at the top of `project-context/PROJECT_HANDOFF.md` is authoritative if this README and another document ever disagree.

| Membership | Monthly price | Included voice minutes |
|---|---:|---:|
| Apollo · Launch | $69 | 200 |
| Solaris · Growth | $99 | 400 |
| Orion · Scale | $269 | 1,200 |
| Olympus · Enterprise | $369 | 2,000 |

- New customers pay a **$69.69 one-time setup fee**; standard onboarding and initial configuration are included. It is not repeated on monthly renewals.
- One standard business phone number is included with each paid membership. Its provider cost is tracked internally and is not billed a second time as a separate line item.
- Included minutes reset at paid renewal and do not roll over. Consume included minutes first, then purchased extra minutes.
- Purchased extra minutes: any positive whole-minute quantity, priced at the current membership's effective rate (monthly membership price divided by included minutes). Purchased minutes never expire; unused purchased balances are refundable on account closure under the applicable terms and law. No bonus minutes.
- Maximum committed customer balance: 5,000 minutes, including pending and reserved minutes.
- Customers can request plan changes through Star69AI support; any change is confirmed before it takes effect.
- Apollo and Solaris include their defined core receptionist scope; optional premium features, extra integrations, additional workflows and bespoke/custom development outside each tier allowance are separately scoped, quoted and billed only after customer approval. No open-ended custom-work billing.
- The membership price stays fixed. Customers may select supported optional provider capabilities; each separately billable, customer-authorised incremental provider cost is charged at verified provider cost × 1.15 (15% markup, not 15% gross margin), using the provider's native billing unit.
- Before activation, show the provider rate, 15% markup, customer rate, billing unit, recurring commitments and spending limits. Record customer consent and reconcile final charges to provider-confirmed actuals.
- Do not bill again for provider costs already covered by included minutes, the included standard number or another explicit membership entitlement.
- The payment engine must support per-minute, per-call, per-message, per-number, per-knowledge-base, per-concurrency-slot, monthly and other provider-defined units. See [Provider-Cost Pass-Through and Customer Controls](docs/PROVIDER_COST_PASS_THROUGH_AND_CUSTOMER_CONTROLS.md) for the full rule.
- The first standard number and provider costs covered by the included membership allowance are not billed again.
- Extra minutes are manual purchases at the customer's membership effective rate. Automatic top-ups and post-allowance overage billing are not offered; calls pause or follow the configured fallback when balances are exhausted.
- Optional advanced provider capabilities require separate affirmative customer approval and are billed at verified incremental provider cost plus a 15% markup.
- Stripe is the approved customer billing processor. The intended invoice presentation separates **Managed AI Receptionist Service** from **Voice & Telecommunications**. No fixed recurring price allocation between those components has been approved; do not invent one.
- No live checkout, automatic overage, telecom usage invoice creation, production migration or billing launch gate is enabled by this release.

## Customer-selected provider capabilities

The fixed membership price stays the same. Customers may authorise optional supported provider capabilities, and separately billable incremental provider costs are charged at verified provider cost × 1.15 (15% markup), using the provider's native billing unit. Included membership services are not charged twice. Customers must see the rate, markup, billing unit, recurring commitment and applicable limits before activation. See [Provider-Cost Pass-Through and Customer Controls](docs/PROVIDER_COST_PASS_THROUGH_AND_CUSTOMER_CONTROLS.md).

The provider capability catalogue, customer selection UI, unit-specific usage metering and generic Stripe reconciliation are still under development. The additive schema migration is not applied; billing remains closed.

## Service scope

Depending on membership, customer configuration and provider availability, Star69AI can configure:
- A receptionist with approved business FAQs and caller/lead capture.
- Call summaries, transcripts and email lead notifications where enabled and authorised.
- Business-hours handling, routing and escalation rules.
- Calendar, CRM and workflow integrations within the selected membership.
- Launch testing, routine health monitoring, review of flagged exceptions and agreed improvements.

“Human in the loop” means Star69AI configures approved call flows, tests representative conversations, monitors available health signals, reviews reported or flagged exceptions, and applies improvements within scope. It does not mean a live human answers every call or that a 24/7 staffed response desk is included.

The initial onboarding focus is U.S.-based local service businesses such as roofing, plumbing, HVAC, cleaning, landscaping, moving, junk removal and basic automotive services. Healthcare is excluded from the initial service scope. Capabilities depend on customer configuration, written scope and third-party provider availability.

## Billing implementation status

Customer checkout and billing automation remain closed until the complete payment and provider-cost lifecycle is tested.

- Stripe remains the approved processor, but new membership checkout is fail-closed.
- PayPal setup/membership checkout is retired and is not the customer billing path.
- The core telecom ledger, number-inventory, and separate call-cost snapshots migrations have been applied only to isolated staging D1. Signed webhook, transfer-lifecycle and tenant-isolation acceptance tests remain pending; no production migration has been applied.
- Retell call-cost snapshot capture is implemented behind the Worker variable `TELECOM_COST_CAPTURE_ENABLED=true`; the feature is disabled unless explicitly enabled after the migration and staging verification.
- Captured Retell cost snapshots are internal provider-cost evidence only. They do not create invoice items, debit a wallet, charge a customer or classify a call as billable.
- Transferred calls can accrue additional telephony cost after `call_ended` and `call_analyzed`. The later `transfer_ended` cost snapshot is retained separately; snapshots must never be summed. Reconciliation must use the latest provider-confirmed cumulative snapshot for the call.
- The Retell `transfer_ended` event is not in the default event list. Agent webhook configuration still needs a separately reviewed rollout before final transferred-call reconciliation can be considered complete.
- Stripe invoice-item creation, provider invoice reconciliation, consent/cap enforcement for variable telecom charges, and staging acceptance tests remain unfinished.
- Never describe estimates as actual provider costs. Never create a usage charge until the source event, provider-confirmed amount, customer eligibility, included allowance, consent and cap have been reconciled.

## Website and repository structure

The public website is a static site published from the repository root through Cloudflare Pages. The Cloudflare Pages project star69ai-web is connected to this GitHub repository and deploys pushes to main automatically.

- Root HTML/CSS/JavaScript — public marketing website and content.
- `client/` — customer portal frontend.
- `admin/` — agency administration frontend.
- `cloudflare/platform-worker.js` — customer/admin API, authentication, billing and voice-provider integration.
- `cloudflare/telecom-cost-ledger.mjs` — Retell provider-cost normalisation, transfer-aware event identity and audited cost calculations.
- `cloudflare/trust-lab-worker.js` — separate Trust Lab, contact, newsletter and partner workflows.
- `cloudflare/schema.sql` and `cloudflare/migrations/` — D1 schema and migrations.
- `docs/` — implementation notes and technical documentation.
- `project-context/PROJECT_HANDOFF.md` — current product decisions, architecture notes, known limitations and development rules.

## Production architecture

| Component | Responsibility |
|---|---|
| Cloudflare Pages | Hosts the public Star69AI website, customer portal and admin frontend; GitHub main is the connected production source |
| Cloudflare Workers | Runs the API and server-side integrations |
| Cloudflare D1 | Stores application, customer, call, support and Trust Lab data |
| Clerk | Customer and administrator authentication; authorization is also enforced server-side |
| Retell AI | Configured voice agents, phone numbers, call events and call analysis |
| Stripe | Approved customer billing processor; new membership checkout remains fail-closed until the full acceptance suite passes |
| Formspree | Receives the public demo/discovery form |
| Resend | Sends branded transactional emails from the verified Star69AI domain |

The production custom domain is `star69ai.com`. The platform Worker has been documented at `https://avr-platform-api.hisjarman.workers.dev`; the separate Trust Lab Worker remains independent. Confirm live Worker routes and bindings before changing deployment configuration.

## Demo request form

The public discovery form uses the existing Formspree endpoint:

```text
https://formspree.io/f/mrppjqdb
```

- Demo intake: homepage quick leads and full discovery briefs submit to the Cloudflare platform Worker first; Formspree (`https://formspree.io/f/mrppjqdb`) is retained as a backup processor. Formspree-only backups require manual admin review and do not automatically enter the D1 demo queue.

## Email identity

- Website: `https://star69ai.com`
- General email: `hello@star69ai.com`
- Support/reply-to: `support@star69ai.com`
- Administrative notifications: configured privately for the operator

Outgoing transactional email templates use Star69AI branding. API keys, signing secrets and other credentials must remain in provider secret stores and must never be committed to this repository.

## Development and deployment

1. Work on a dedicated feature or fix branch; inspect the current source, README, design standards and project handoff before changing behavior.
2. Preserve the existing GitHub Pages root layout, custom domain, client login/navigation, Formspree form, Trust Lab and partner workflows.
3. Use Cloudflare Pages for static hosting and Cloudflare Workers/D1 for backend services. **Do not introduce Render or restore obsolete Manus deployment paths.**
4. Keep secrets out of source code, commits, issues and public frontend configuration.
5. Test mobile and desktop layouts, form submission, navigation, authentication boundaries, tenant isolation and relevant integrations.
6. Cloudflare Pages automatically deploys approved pushes to main. The platform Worker is deployed by the deploy-cloudflare-worker GitHub Actions workflow when cloudflare/platform-worker.js changes; this workflow requires the GitHub Actions secrets CLOUDFLARE_API_TOKEN and CLOUDFLARE_ACCOUNT_ID. SQL migrations remain a separate, explicitly reviewed operation; a website or Worker deployment never applies a D1 migration automatically.
7. Do not merge to `main` without the founder's explicit approval. Keep staging isolated from production Clerk, Stripe, Retell and D1 resources.
8. Never describe a feature as live, billable or production-ready unless its deployment and end-to-end behavior have been verified.

## Security and operational checklist

Before onboarding paying customers, verify:
- Clerk frontend keys and Worker issuer refer to the same production Clerk instance.
- Worker secrets and allowed origins are configured in Cloudflare.
- Admin access and customer-to-customer data isolation are enforced server-side.
- Stripe is the approved processor for new customer billing, but membership checkout remains disabled until subscription lifecycle, itemized invoices, provider-cost reconciliation, consent/cap enforcement and tenant isolation pass staging acceptance. Preserve existing customer agreements and reconciliation.
- Voice-provider webhooks validate signatures, deduplicate events and associate calls with the correct customer.
- D1 migrations required by the deployed Worker have been applied.
- Recording consent, access, retention, deletion and applicable privacy obligations are addressed.
- Automatic usage/overage billing is not enabled or advertised as automatic until the metering implementation is complete and tested.
- The Formspree demo form is tested with a real submission and the request is received by the intended inbox.

See [project context and handoff](project-context/PROJECT_HANDOFF.md) for the latest implementation notes and open work. The historical promotion, prepaid-price and Stripe activation records are documented in [Promotion & Prepaid Unit Economics](docs/PROMOTION_AND_PREPAID_UNIT_ECONOMICS.md). All new pages and substantial edits must also follow [Star69AI Design, Readability & Content Standards](docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md) and the [Official Star69AI Brand Language Guide](docs/STAR69AI_BRAND_LANGUAGE_GUIDE.md). The [Industry Agent Configuration & QA Playbooks](docs/INDUSTRY_AGENT_CONFIGURATION_PLAYBOOKS.md) define the reusable client setup, safety boundaries, test suite and launch approval gates. The five public legal documents share `legal.css` for consistent, high-contrast presentation.

## Star69AI knowledge and learning system

The operating standards and training materials are organized for three audiences:

- **Founder/operator:** [Founder Operations Playbook](docs/knowledge-base/FOUNDER_OPERATIONS_PLAYBOOK.md), [Product Truth & Claims](docs/knowledge-base/PRODUCT_TRUTH_AND_CLAIMS.md) and [QA & Release Checklist](docs/knowledge-base/QA_RELEASE_CHECKLIST.md).
- **AI assistants and developers:** [AI Assistant Working Context](docs/knowledge-base/AI_ASSISTANT_CONTEXT.md), [Knowledge Base Index](docs/knowledge-base/README.md) and [Project Handoff](project-context/PROJECT_HANDOFF.md).
- **Clients:** public [Client Success Guide](https://star69ai.com/learning-center/client-success.html), [Call Shield Guide](https://star69ai.com/learning-center/call-shield.html), and the authenticated Mission Control → Knowledge Center.
- **Call Shield operations:** [Client Guide](docs/knowledge-base/CALL_SHIELD_CLIENT_GUIDE.md), [Administrator Operations Manual](docs/knowledge-base/CALL_SHIELD_ADMIN_MANUAL.md) (internal only), and [Public Learning Center](learning-center/call-shield.html).

Use the evidence labels in the knowledge base: verified in source, configured in production, tested end to end, not verified, planned or customer-specific. Source code is not proof of deployment. Never claim a workflow is live or successful without a real test. Keep the customer agreement and approved configuration authoritative for each account.

## Intellectual property

This repository contains proprietary Star69AI software and original materials. See [LICENSE](LICENSE). Third-party libraries, frameworks, services and assets remain subject to their respective terms and licenses.


## Partner program

- Public applications: [Star69AI Partner Program](https://star69ai.com/partners/).
- Partner self-service: [Partner Center](https://star69ai.com/partner-portal/).
- Private administration: `/partners-admin.html`.
- First-party referral tracking and commission accounting use Cloudflare Workers/D1 and the recorded payment-provider metadata; Systeme.io is not required.
- Partner applications, portal and referral/commission workflows have source-code and Worker implementations. Do not infer that a partner payment or payout workflow is production-ready from the presence of code or a portal. Verify the deployed Trust Lab Worker, D1 migrations, attribution on a provider-confirmed subscription payment, the applicable commission tier, validation hold and payout reference before marking a commission payable. Calculate commission from the actual qualifying subscription amount collected after customer discounts; exclude the separately invoiced setup fee and uncollected amounts. See the Founder Operations Playbook and Product Truth & Claims register.
