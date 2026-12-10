# CURRENT COMMERCIAL AND BILLING DECISIONS — 2026-12-09 — OVERRIDES HISTORICAL PROCESSOR NOTES

- Customer payment processor for new memberships and add-ons: **Stripe**. PayPal-only architecture in earlier notes/PRs is superseded by the founder's latest decision. Do not merge or apply the PayPal-native rebuild migration.
- Commercial offer source of truth: `project-context/STAR69AI_COMMERCIAL_OFFER_2026-12-10.md` (four plan value propositions, Founding Five offer terms, setup/activation timing, Minute Vault and release boundaries).
- Monthly memberships: Apollo · Launch $49/200 minutes; Solaris · Growth $99/400; Atlas · Scale $249/1,000; Olympus · Enterprise $499/2,000. Solaris is the recommended best-value plan. Apollo covers essential managed answering; Solaris adds supported CRM/calendar connections, booking and lead qualification; Atlas adds more integrations, receptionist configurations, workflows and multi-team routing; Olympus adds custom orchestration and dedicated operational planning.
- Founding Five launch offer: the first five eligible new paid memberships may receive the one-time $69.69 setup fee waived, only when the accepted written proposal expressly confirms a $0 setup charge. The offer does not discount monthly membership prices or third-party costs. Standard setup is $69.69 after the five offers are claimed.
- Setup begins after confirmed setup payment and receipt of all required customer information. Target completion: within 48 hours after both conditions are met.
- Membership billing starts only when the receptionist and assigned number are both activated and ready. Each period is 30 active service days. An approved pause suspends calls and freezes the active-day clock; no recurring membership charge is collected while paused. Remaining active days continue after resume.
- Included monthly minutes refresh only after a successful renewal and do not roll over. Minute Vault remains separate: $0.33 per base minute; purchases of 600+ base minutes receive a 10% bonus; purchased and bonus minutes never expire; 5,000-minute committed-balance ceiling.
- The membership fee is a managed-service fee that includes a defined allowance of voice usage. It is **not wholly a telecom charge**. Public rate-card illustration: $0.125/minute for one US reference configuration ($0.055 Retell voice infrastructure + $0.035 Tell-1 + $0.015 platform voice + $0.015 US telephony + $0.005 knowledge base), plus $2/month for a Retell-provided number. This is a published-rate example, not Star69AI's audited blended invoice cost. Actual costs vary by model, voice, country, usage and add-ons. See `pricing.html#cost-transparency`.
- Managed work funded by the membership includes discovery, call-flow design, agent and knowledge-base configuration, supported integration setup, testing, launch coordination, routine monitoring, maintenance, issue review, customer support and service administration. Do not describe the balance after estimated voice usage as profit.
- Checkout remains closed until Stripe payment, webhook, renewal, pause/resume, entitlement, refund and cancellation acceptance tests pass. No live provider setting, payment, D1 migration, deployment, merge or checkout opening is authorized by this branch work.

## Public rate-card example (not audited Star69AI cost)
| Plan | Included minutes | Membership | Example provider usage at $0.125/min + $2 number | Remainder for managed service and overhead* |
|---|---:|---:|---:|---:|
| Apollo · Launch | 200 | $49 | $27 | $22 |
| Solaris · Growth | 400 | $99 | $52 | $47 |
| Atlas · Scale | 1,000 | $249 | $127 | $122 |
| Olympus · Enterprise | 2,000 | $499 | $252 | $247 |

*Not profit. The calculation only subtracts the example provider usage from the membership fee; it does not subtract payment processing, labor, support, hosting, tax, refunds or other business costs.

---

# Star69AI — authoritative pricing and payment rules (2026-12-09)

This section is the current commercial source of truth and supersedes older prices, plan names, expiry rules, prepaid offers and payment-processor statements in historical notes below. The public `pricing.html` page is the customer-facing price schedule; Worker/D1 catalog values must match it exactly.

- Free Voyager online demo: 30 demo minutes per month; unused demo minutes expire at monthly reset. It does not provide a business phone number or production calls.
- Apollo · Launch: $49/month, 200 included voice minutes.
- Solaris · Growth: $99/month, 400 included voice minutes.
- Atlas · Scale: $249/month, 1,000 included voice minutes.
- Olympus · Enterprise: $499/month, 2,000 included voice minutes.
- One-time managed setup: $69.69 for a new paid customer after demo approval. No prepaid membership offer is currently available.
- Monthly included minutes reset at each paid renewal and do not roll over. Consume included minutes before purchased Minute Vault minutes.
- Minute Vault: any positive whole-minute quantity at $0.33 per base minute; no fixed bundle sizes. A single purchase of 600 or more base minutes earns a 10% bonus, rounded down to a whole minute.
- Purchased and bonus Minute Vault minutes never expire. During cancellation they are preserved but frozen; they become usable again after reactivation. An active membership is required to place new AI calls.
- Combined committed customer balance is capped at 5,000 minutes, including included, purchased, bonus, reserved and pending minutes. Enforce the cap before payment/credit.
- Stripe is the selected processor for new customer payments. Preserve the existing Stripe schema and integration; do not rebuild billing tables around PayPal.
- Stripe checkout, setup capture, initial activation charge, 30-active-day renewal, pause/resume, saved-payment authorization, Minute Vault purchases, refunds and webhook reconciliation remain unavailable until the complete Stripe lifecycle is implemented and independently verified. Validate with test-mode fixtures and signed webhook simulations; do not create live test charges or subscriptions. Pending, failed, ambiguous or mismatched provider events must never activate service or grant minutes.
- No production migration, provider configuration change, live payment, Worker/Pages deployment or checkout opening is implied by these source changes. Each requires its own verification and approval.

# Star69AI

**Star69AI** is a managed AI receptionist service for local service businesses. We configure, customize, test and maintain AI phone receptionists so business owners do not have to learn another software platform or build call flows themselves.

- **Website:** [https://star69ai.com](https://star69ai.com)
- **Demo request:** [Request a custom demo](https://star69ai.com/get-started.html)
- **Repository:** [hisjarman/star69ai](https://github.com/hisjarman/star69ai)
- **Founder:** Solomon Jarman
- **Business/operator disclosure:** SIMIAPP CLOUD

## Current pricing implementation status

The customer-facing offer is Voyager (free 30-minute monthly demo) plus four managed memberships: Apollo · Launch $49/200 minutes, Solaris · Growth $99/400, Atlas · Scale $249/1,000 and Olympus · Enterprise $499/2,000. Solaris is highlighted as the best-value choice because it adds supported CRM/calendar connections, appointment booking and lead qualification. Higher memberships add integrations, receptionist configurations, workflows, multi-team routing and deeper human optimization according to the written plan scope.

The standard one-time setup fee is $69.69. The Founding Five offer may waive this fee for the first five eligible new paid memberships only when the accepted written proposal confirms the waiver. It does not reduce monthly membership prices or separately approved third-party charges. No prepaid membership offer is available. Monthly included minutes reset at renewal and do not roll over. Minute Vault purchases cost $0.33 per base minute; a single purchase of 600+ minutes earns a 10% bonus, and purchased/bonus minutes never expire. Cancellation freezes unused Vault minutes until reactivation. The combined committed balance is capped at 5,000 minutes.

Stripe is the selected processor for new customer payments. Checkout remains closed until setup payment, saved-payment authorization, activation-based 30-active-day billing, pause/resume, Minute Vault purchases, renewals, failures, cancellation, refunds and webhook reconciliation are complete and verified. No payment is collected from the public pricing page. Existing Stripe agreements and their reconciliation remain intact; the superseded PayPal-only implementation must not be used for new-customer billing. See project-context/PROJECT_HANDOFF.md for release gates and evidence.

## What Star69AI provides

The initial onboarding focus is U.S.-based local-service businesses such as roofing, plumbing, HVAC, general contracting, cleaning, landscaping and basic automotive services. Regulated healthcare, legal, financial, insurance and similar professional workflows are not part of standard onboarding and require separate review before any future consideration.

Depending on the client's configured agent and integrations, the receptionist can:
- Answer incoming calls around the clock.
- Respond to approved business FAQs.
- Capture caller details and qualify leads.
- Help with appointment requests and scheduling workflows.
- Route or escalate calls according to the client's instructions.
- Provide call summaries and related call activity in the client portal.

Star69AI handles agent configuration, call-flow customization, phone setup, testing, ongoing maintenance and support. Features depend on the selected plan, customer configuration and third-party provider capabilities.

## Current pricing model and release status

The approved three-plan offer is:

| Membership | Monthly price | Included voice minutes | Approximate rate |
|---|---:|---:|---:|
| Starter | $99 | 400 | $0.2475/minute |
| Growth | $249 | 1,000 | $0.2490/minute |
| Scale | $499 | 2,000 | $0.2495/minute |

All three memberships intentionally provide approximately the same $0.25-per-minute economics. The higher plans give businesses with higher normal call volumes more predictable monthly capacity; they are not a high-volume surcharge. Monthly included minutes expire at renewal and do not roll over.

The proposed one-time $69.69 managed setup fee and first monthly membership payment will be presented together if PayPal-only checkout becomes available after verification. Custom one-time Minute Vault purchases cost $0.33 per base minute. A single purchase of 600 or more base minutes receives a 10% bonus. Purchased and bonus minutes never expire; monthly included minutes are consumed first. No automatic per-minute overage is charged. Automatic top-up is unavailable until PayPal saved-payment authorization and billing are implemented and verified.

Customers can request plan changes through Star69AI support as call volume changes. Upgrades take effect immediately after the customer confirms the prorated price difference, with the incremental included-minute allowance added for the current paid period. Downgrades take effect at the next renewal, leaving the current plan in place through the paid period. The customer billing portal handles payment methods, invoices and cancellation; plan changes are support-assisted until provider migration is complete.

**Release status:** The legacy Stripe/D1 integration remains for existing agreements. New Stripe checkout is blocked; PayPal-only checkout is not yet implemented. No test charge should be created to simulate a first customer payment; end-to-end payment/webhook activation is verified with the first real customer transaction. Existing legacy customer agreements remain governed by their accepted terms and must not be silently migrated.

The AI Challenge is a learning game only and does not provide billing discounts or credits.

## Website and repository structure

The public website is a static site published from the repository root through Cloudflare Pages. The Cloudflare Pages project star69ai-web is connected to this GitHub repository and deploys pushes to main automatically.

- Root HTML/CSS/JavaScript — public marketing website and content.
- `client/` — customer portal frontend.
- `admin/` — agency administration frontend.
- `cloudflare/platform-worker.js` — customer/admin API, authentication, billing and voice-provider integration.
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
| Voice AI provider | Configured voice agents, phone numbers, call events and call analysis |
| Stripe | Selected processor for new memberships and add-ons; setup, active-day renewals, pause/resume and webhook reconciliation remain under implementation |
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

1. Work on a feature or fix branch; inspect the current source and project handoff before changing behavior.
2. Preserve the existing GitHub Pages root layout, custom domain, client login/navigation, Formspree form, Trust Lab and partner workflows.
3. Use Cloudflare Pages for static hosting and Cloudflare Workers/D1 for backend services. **Do not introduce Render or restore obsolete Manus deployment paths.**
4. Keep secrets out of source code, commits, issues and public frontend configuration.
5. Test mobile and desktop layouts, form submission, navigation, authentication boundaries, tenant isolation and relevant integrations.
6. Cloudflare Pages automatically deploys approved pushes to main. The platform Worker is deployed by the deploy-cloudflare-worker GitHub Actions workflow when cloudflare/platform-worker.js changes; this workflow requires the GitHub Actions secrets CLOUDFLARE_API_TOKEN and CLOUDFLARE_ACCOUNT_ID. SQL migrations remain a separate, explicitly reviewed operation; a website or Worker deployment never applies a D1 migration automatically.
7. Never describe a feature as live, billable or production-ready unless its deployment and end-to-end behavior have been verified.

## Security and operational checklist

Before onboarding paying customers, verify:
- Clerk frontend keys and Worker issuer refer to the same production Clerk instance.
- Worker secrets and allowed origins are configured in Cloudflare.
- Admin access and customer-to-customer data isolation are enforced server-side.
- Stripe products, prices, saved-payment consent, webhook reconciliation, active-day billing and pause/resume must pass acceptance tests before checkout is opened.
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
