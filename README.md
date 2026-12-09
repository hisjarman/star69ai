# Star69AI — authoritative pricing and payment rules (2026-12-09)

This section overrides every older price, bundle, expiry rule or processor reference elsewhere in this README and the historical project handoff.

- Setup: $69.69 one time.
- Apollo · Launch: $49/month with 200 included minutes.
- Solaris · Growth: $99/month with 400 included minutes.
- Atlas · Scale: $249/month with 1,000 included minutes.
- Olympus · Enterprise: $499/month with 2,000 included minutes.
- Minute Vault: any whole-minute quantity at $0.33 per base minute; no fixed bundle sizes.
- A single purchase of 600 or more base minutes receives 10% bonus minutes.
- Monthly included minutes reset at renewal and do not roll over. Purchased and bonus minutes never expire. Consume included minutes first.
- Maximum total committed balance: 5,000 minutes per customer, including included, purchased, bonus, reserved and pending minutes. Enforce before payment.
- PayPal is the only approved customer payment processor. Stripe is not a fallback. Checkout remains closed until PayPal subscriptions, captures, webhooks, renewals, refunds, cancellations and saved-payment flows pass acceptance.

# Star69AI

**Star69AI** is a managed AI receptionist service for local service businesses. We configure, customize, test and maintain AI phone receptionists so business owners do not have to learn another software platform or build call flows themselves.

- **Website:** [https://star69ai.com](https://star69ai.com)
- **Demo request:** [Request a custom demo](https://star69ai.com/get-started.html)
- **Repository:** [hisjarman/star69ai](https://github.com/hisjarman/star69ai)
- **Founder:** Solomon Jarman
- **Business/operator disclosure:** SIMIAPP CLOUD

## Current pricing implementation status

The approved pricing model has four managed monthly memberships: Apollo Launch $49/200 minutes, Solaris Growth $99/400 minutes, Atlas Scale $249/1,000 minutes and Olympus Enterprise $499/2,000 minutes, plus a one-time $69.69 setup fee. The Minute Vault rate is $0.33 per base minute; the 10% bonus applies only to one-time purchases 600 or more base minutes (exactly 600 receives no bonus). PayPal is the only approved processor for new customer payments; checkout remains closed because the complete PayPal lifecycle is not implemented and verified. The active Codex continuation is PR #500 on `billing/paypal-only-completion-2026-12-09` (latest handoff/CI follow-up commit `16ef327d915028941eebcd1018ba86a3d0e90775`), building on the existing `avr-platform-api` Worker. It carries forward the provider-neutral billing ledger foundation, fail-closed public onboarding resume, Stripe new-billing guards and the canonical Minute Vault quote/cap helper. The authenticated customer-controlled checkout route now creates a PayPal Orders v2 approval for a one-time custom Minute Vault top-up when the customer already has an active customer-controlled membership; the authenticated capture route verifies the stored attempt, customer, intent, completed USD capture and exact amount before idempotent crediting. The client portal handles the PayPal return and asks the Worker to verify before showing credited minutes. Initial membership + setup-fee checkout remains fail-closed, public onboarding checkout remains HTTP 410, and no recurring subscription, vault-token lifecycle, webhook entitlement reconciliation, renewal, cancellation or refund lifecycle is complete. The customer billing launch gate remains closed. No production D1 migration or Worker deployment was performed by that PR. Custom Minute Vault purchases cost $0.33 per base minute; a single purchase of 600 or more base minutes receives a 10% bonus (exactly 600 earns no bonus). Monthly included minutes reset at renewal; purchased and bonus minutes never expire. A client's combined committed balance may never exceed 5,000 minutes. Existing legacy customer agreements remain in force and must not be silently migrated. See project-context/PROJECT_HANDOFF.md and docs/PAYPAL_VAULT_MIGRATION.md for the current implementation status and next task.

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

The approved four-plan offer is:

| Membership | Monthly price | Included voice minutes | Approximate rate |
|---|---:|---:|---:|
| Apollo · Launch | $49 | 200 | $0.2450/minute |
| Solaris · Growth | $99 | 400 | $0.2475/minute |
| Atlas · Scale | $249 | 1,000 | $0.2490/minute |
| Olympus · Enterprise | $499 | 2,000 | $0.2495/minute |

All four memberships intentionally provide approximately the same $0.25-per-minute economics. The higher plans give businesses with higher normal call volumes more predictable monthly capacity; they are not a high-volume surcharge. Monthly included minutes expire at renewal and do not roll over.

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
| Stripe | Legacy agreements, historical billing records and webhook reconciliation; new Stripe checkout is blocked |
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

### Mandatory session continuity

- Before every development session, read `project-context/PROJECT_HANDOFF.md`, this README, and the active task's implementation guide; inspect the current `main` head, active branch/PR, changed files and CI state before editing.
- Continue from the existing implementation and preserve Codex work. Do not create replacement Workers, duplicate billing systems or parallel migrations when the current platform Worker can be extended.
- At the end of every meaningful session, update the project handoff, this README's current implementation status and the relevant technical guide with the exact branch/PR/commit, changed files, tests actually run, production/deployment state, unresolved blockers and one next concrete task.
- Keep launch gates closed until provider lifecycle tests and production evidence pass. Never describe code as deployed or end-to-end verified based only on source changes.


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
- Existing Stripe products, price IDs, customer portal settings and signed webhooks remain for legacy agreements; new Stripe checkout is blocked.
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


## Public pricing page readability refit — 2026-12-09

- Added `pricing-readability.css` and loaded it on the homepage, pricing page, Get Started, Fair Pricing and FAQ pages. The main four-plan pricing grid now uses two balanced columns on desktop/tablet and a single column on narrow mobile screens; cards share consistent spacing, clear price hierarchy, readable feature copy and full-width CTAs. Text sizing/line-height and form-control sizing are improved within these public decision pages.
- No plan prices, included minutes, setup fee, Minute Vault rules, checkout links, payment behavior, forms, navigation, SEO metadata or billing gates were changed. This is source-only work on `billing/paypal-only-completion-2026-12-09`; not merged or deployed. Browser visual checks at 360/768/1280 and CI remain to be completed.


### 2026-12-09 billing hardening status

The active PayPal continuation now has a unified server-side PayPal environment selector, fail-closed wrong-environment webhook certificate checks, server-side membership price/allowance validation, and the corrected Minute Vault bonus boundary of 600 or more minutes. Focused mocked tests and a PR-only Node workflow were added. This does **not** complete the billing lifecycle: initial membership + setup checkout, recurring PayPal subscriptions, vault consent/token encryption, webhook entitlement reconciliation, renewals, dunning, cancellation and refunds remain unimplemented. The source audit also found that the existing catalog and membership table constraints still require Stripe identifiers for active memberships, conflicting with PayPal-only new agreements; a reviewed provider-neutral migration/path is required. The launch gate remains closed; no production D1 migration, provider configuration, live transaction, or deployment was performed.

The new-customer discovery record now marks PayPal as the intended processor without depending on Stripe credentials; it still cannot start a paid membership. The customer-controlled Minute Vault path accepts only custom whole-minute purchases, validates the canonical $0.33 rate and server-generated bonus, and checks pending commitments against the canonical plan map. A Python SQLite test covers the existing D1 5,000-minute triggers and tenant isolation. GitHub Actions has not yet reported a run for the new PR-only workflow.

The Apollo catalog migration now inserts the PayPal-only row as draft/private (no Stripe IDs), so it is compatible with the existing Stripe-ID CHECK constraints and cannot expose an unverified membership. A provider-neutral schema path is still required before any PayPal membership catalog entry can be activated.
