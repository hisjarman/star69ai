# Star69AI Managed Service Capability Blueprint
**Version:** 1.0  
**Date:** 2026-12-05  
**Status:** Governing product and engineering specification  
**Applies to:** Public website, discovery, customer portal, admin console, Cloudflare Workers/D1, Retell integration, billing, support and operating procedures.

## 1. Product promise

Star69AI is a managed AI receptionist service, not a do-it-yourself agent-builder SaaS. Customers describe how their business should answer calls and approve important decisions. Star69AI performs the technical work: discovery, configuration, knowledge preparation, agent engineering, testing, deployment, monitoring, maintenance, optimization and support.

The customer experience should feel like working with a competent specialist agency while remaining simple enough for a busy owner or office manager. The customer must never need to understand Retell agent IDs, prompts, API keys, webhooks, SIP, carrier accounts, model settings or deployment mechanics.

**Customer owns:** business facts, service policies, hours, preferences, authorized destinations, connected-account consent, business approvals and payment authorization.

**Star69AI owns:** technical design, agent and knowledge configuration, telephony orchestration, test design/execution, controlled releases, monitoring, incident handling, provider coordination, maintenance, reporting and recommendations.

The customer is not promised an unlimited human answering service. Human oversight means accountable Star69AI operations for exceptions and controlled technical decisions, with support scope and response expectations stated honestly.

## 2. Non-negotiable experience principles

1. One guided setup, not a maze of technical settings.
2. Plain-language controls with sensible defaults and examples.
3. Customer-directed outcomes; Star69AI executes the technical configuration.
4. A visible setup/provisioning/approval/launch status at every stage.
5. No fake controls, mock metrics, dead buttons or roadmap features represented as live.
6. Every important change has a preview, validation, audit record and rollback path.
7. No production agent change until required tests pass and the customer approves the business behavior.
8. No provider purchase, paid add-on, number change or billable action without the required explicit authorization.
9. Clear explanation of what is included, optional, restricted, unavailable or awaiting setup.
10. Secure tenant isolation and server-side authorization on every customer operation.

## 3. Customer lifecycle and capability catalogue

### 3.1 Discover, evaluate and enroll
- Plain-language explanation of what the receptionist does and does not do.
- Live, clearly labelled demo calls with sample business scenarios.
- Industry-specific examples for eligible non-healthcare businesses.
- Short business discovery intake: industry, locations, services, hours, call volume, desired outcomes and escalation needs.
- Qualification and follow-up status.
- Account registration, identity verification, terms acceptance and secure workspace creation.
- Transparent setup and membership pricing before checkout.
- Payment confirmation and onboarding checklist.
- Customer can see whether setup is awaiting information, configuration, testing, approval or launch.

### 3.2 Business profile and knowledge
Customer-facing guided forms should cover:
- Business name, description, service categories and locations.
- Service-area boundaries, travel/dispatch rules and location-specific differences.
- Business hours, holidays, closures, time zone and after-hours behavior.
- Services offered, services excluded, service descriptions and approved price language.
- Frequently asked questions and approved answers.
- Promotions and temporary announcements with start/end dates.
- Policies: cancellation, deposits, warranties, estimates, emergency boundaries and other business-specific rules.
- Pronunciations, names, acronyms and local terminology.
- Lead qualification questions and required contact fields.
- Knowledge sources: typed content, approved URLs and supported file/document sources only when private storage, parsing, access controls and deletion are implemented.
- Source freshness, last sync, ingestion errors and review-required status.

Star69AI validates and structures the information, identifies contradictions and missing answers, and configures the Retell knowledge base. The receptionist must not invent business facts, prices, availability, service coverage or commitments.

### 3.3 Receptionist personality and conversation behavior
Offer understandable choices rather than exposing raw model settings:
- Greeting and business introduction.
- Professional, warm, concise or other tested tone presets.
- Preferred voice samples and customer approval.
- Supported languages and language-specific greeting behavior.
- Pronunciation guidance.
- Speaking pace and interruption tolerance where supported.
- Caller name, phone, email, address and other approved lead fields.
- Call purpose and lead qualification flow.
- FAQs and service explanations.
- Appointment intent and booking rules when a supported calendar integration is connected.
- Message-taking and callback request behavior.
- Human transfer rules, transfer hours and fallback destination.
- Unknown-answer behavior: acknowledge, collect details and route/escalate rather than guess.
- Restricted topics and prohibited promises.
- Caller correction, interruption, silence, unclear audio and repeat-question behavior.
- End-of-call confirmation and next-step summary.

Star69AI translates these choices into the provider's actual configuration. Advanced prompt/model/tool settings remain internal agency controls.

### 3.4 Inbound call handling
The production receptionist should support, where configured and tested:
- Answering inbound calls with the correct business identity.
- Business-hours and after-hours greetings.
- Natural two-way conversation.
- Service and FAQ responses from approved knowledge.
- Lead capture and structured intake.
- New/existing-customer intent handling.
- Appointment request, booking, rescheduling or cancellation through a connected supported calendar.
- Warm transfer or configured transfer behavior.
- Message-taking when a transfer is unavailable.
- Voicemail/IVR detection and handling where enabled.
- DTMF/keypad input where the use case requires it.
- Caller interruption and correction.
- Unrecognized request and knowledge-gap handling.
- Call completion summary and structured disposition.
- Configured fallback behavior for agent, number, webhook or transfer failures.

Do not imply every behavior works for every voice, language, number type, country or provider configuration. Each enabled behavior must be validated against the selected agent and telephony setup.

### 3.5 Phone numbers and deployment
Customer experience:
- Select number type and desired area code/region in plain language.
- See recurring price and any setup/porting charges before authorization.
- Understand whether the number supports SMS, porting, emergency services or other requested features.
- Request an existing-number port or forwarding consultation where available.
- Review the actual assigned number and approve activation.
- Test the number with a guided inbound call.
- See number, agent and routing status in one place.

Retell integration constraints:
- Use Retell-managed phone number provisioning as the default; do not add a separate carrier merely to duplicate Retell.
- The Retell dashboard provides a live number-inventory search and purchase experience; the founder has directly observed the dashboard offering inventory across 18 countries. This is the target customer experience for Star69AI.
- The documented public Create Phone Number API supports programmatic purchase using documented parameters, including country/area-code/number-type or a known exact E.164 number. The documented List Phone Numbers API lists numbers already in the workspace; it is not the same as an unpurchased inventory search.
- This is an API-documentation gap, not proof that international inventory is unavailable. Before limiting the customer experience, engineering must verify with Retell whether the dashboard's inventory search is exposed through a supported public/partner API, whether additional country parameters are supported, and the country/provider eligibility, regulatory requirements and price metadata returned.
- Do not use undocumented internal dashboard endpoints, reverse-engineered requests, browser scraping or brittle UI automation as a production dependency without explicit Retell authorization and security review. If no supported inventory API exists, Star69AI can initially provide an agency-assisted purchase workflow through the Retell dashboard while keeping the customer-facing request and status experience inside Star69AI.
- The portal should be designed to support a country selector, number type, region/area-code search, available-number results, price/recurring-cost disclosure, eligibility checks, customer confirmation, purchase, assignment and post-purchase test—but enable live search only for countries and number types supported by a verified integration. Do not hard-code a US/Canada-only product limitation based on older documentation.
- Explain that number provider, region and number type affect features and costs. Retell-managed numbers may be backed by Twilio, Telnyx or Bandwidth; the customer should not need a separate carrier account.
- Telnyx and Bandwidth number SMS registration limitations, US A2P 10DLC requirements, toll-free restrictions and number-specific capabilities must be disclosed before offering SMS.
- Protect against duplicate purchases, duplicate assignments, orphaned numbers, cross-tenant assignment, partial failures and unsafe retries.
- Number release, replacement, porting and cancellation require explicit customer authorization and an audited workflow.

### 3.6 Integrations
Build a curated integration catalogue with connection status, permissions, data scope, last successful sync and disconnect controls.

Priority categories:
- **Scheduling:** Google Calendar first; then supported Calendly/Cal.com where implementation and customer demand justify it.
- **CRM:** HubSpot, Salesforce, Zoho, GoHighLevel and other Retell-supported integrations only after each connection is implemented and tested.
- **Customer support:** Zendesk and other supported helpdesk destinations where appropriate.
- **Knowledge:** Google Drive, OneDrive and Notion sources only with documented access and sync behavior.
- **Team notifications:** Slack and webhook destinations where authorized.
- **Custom integrations:** quoted, scoped work with explicit customer acceptance and secure credential handling.

Integration rules:
- Show only integrations actually implemented for Star69AI, not every integration Retell lists.
- OAuth and credentials must be handled server-side; never expose tokens to the browser.
- Explain exactly what data is read, written or shared.
- Provide connection test, permission review, sync health, error state and disconnect/revoke workflow.
- Calendar booking must check real availability and confirm successful creation before telling a caller an appointment is booked.
- CRM writes must be idempotent where possible and report partial failures.
- Do not promise universal two-way sync without integration-specific verification.

### 3.7 Customer Mission Control
The portal should have these clear areas:

**Home / Overview**
- Current service state: setup, awaiting approval, live, degraded, suspended.
- Receptionist and phone-number status.
- Minutes used, included balance and Minute Vault balance.
- Recent calls and important alerts.
- Outstanding customer tasks and support requests.

**My Business**
- Business profile, services, locations, hours, holidays, FAQs and approved policies.
- Knowledge source status and update requests.

**Receptionist**
- Greeting, tone, voice preview, supported languages, call goals and escalation preferences.
- Readable summary of current behavior.
- Change request workflow rather than raw prompt editor.

**Phone & Routing**
- Assigned number, number type, region, routing status and approved transfer destinations.
- Number request, replacement and porting support.

**Calls**
- Search/filter call history.
- Date, caller information permitted by policy, duration, status, disposition, transfer outcome and usage.
- Transcript, recording and AI summary only when the feature is lawfully enabled, disclosed, consented to where required, and covered by retention/deletion controls.
- Download/export only where authorized and supported.

**Contacts & Leads**
- Captured contact details and intake fields.
- Lead status and follow-up notes.
- Export only with tenant authorization and appropriate safeguards.

**Performance**
- Call volume, answered/failed rate, transfer rate, lead capture, missed/abandoned calls, duration and usage trends.
- Clearly explain metric definitions and time range.
- No synthetic or fabricated metrics.

**Integrations**
- Available integrations, connect/disconnect, scope, test and health.

**Billing & Minutes**
- Membership, included minutes, Minute Vault, purchases, receipts/invoices and payment history.
- Any optional overage or add-on only when actually enabled and separately authorized.
- Clear usage calculation, rounding and reconciliation.

**Support**
- New request, request category, urgency, attachments only when secure upload is available, status, conversation and resolution.
- Service status and known incidents.
- Guided troubleshooting without exposing internal provider credentials or technical identifiers.

### 3.8 Reporting and intelligence
Agency-quality reporting should progressively provide:
- Call volume and trends.
- Answered, abandoned, failed and transferred calls.
- Lead/contact capture and call outcomes.
- Common caller intents and frequently asked questions.
- Knowledge gaps and unanswered questions.
- After-hours demand.
- Appointment requests and booking outcomes when integrated.
- Call quality/agent behavior review.
- Usage, minute balance and forecast indicators.
- Recommendations with evidence, expected impact and approval controls.

AI-generated insights are suggestions, not verified business facts. Customer-visible analytics must use real tenant-scoped records and disclose sampling/coverage limitations.

### 3.9 Support and managed operations
Star69AI operating console must support:
- Customer/workspace lifecycle and secure identity linkage.
- Business discovery review and missing-information tracking.
- Agent creation/configuration and per-customer settings.
- Knowledge ingestion, validation and sync troubleshooting.
- Scenario test suites, test history and release evidence.
- Agent draft/published version tracking and rollback.
- Phone purchase requests, provisioning, assignment, release and reconciliation.
- Integration connection health and error queues.
- Call quality review and customer-approved optimization.
- Usage ledger and provider-cost reconciliation.
- Support queue, priority, ownership, SLA/status tracking and customer communication.
- Incident log, impact assessment, mitigation and post-incident notes.
- Provider status and webhook failures.
- Customer access review, retention/deletion requests and audit records.
- Service health dashboard and operational alerts.

Every privileged action must be permission-checked, logged, attributable and safe to retry. Human approval is required for sensitive customer-impacting changes, live number purchases/releases, billing/refunds, legal/compliance settings, production secrets and destructive data actions.

## 4. Managed change workflow

Every customer change request follows one consistent path:

1. Customer describes desired outcome in ordinary language.
2. System confirms understanding and identifies missing facts.
3. AI classifies scope, risk, affected business behavior and likely technical changes.
4. Star69AI validates business facts, permissions, provider support and commercial impact.
5. Customer receives a plain-language preview when the change affects call behavior, data sharing, cost or service availability.
6. A safe draft configuration is generated.
7. Automated regression scenarios run against the draft.
8. Failed tests block release and create an agency work item.
9. Required customer approval is recorded.
10. Authorized operator/automation publishes the new version.
11. Post-release health checks run; rollback is available.
12. Customer sees what changed and when.

Risk classes:
- **Low:** spelling/pronunciation, approved FAQ correction, business-hours edit with no active-call conflict. May be automated after validation and policy permits.
- **Medium:** greeting/voice changes, new intake fields, transfer rule changes, calendar/CRM behavior. Require preview, tests and customer approval.
- **High:** number purchase/release/port, billing changes, recording/transcription, SMS/outbound calling, data retention, security roles, legal disclosures or production-critical routing. Require explicit authorization and human review; some are out of initial scope.

No silent production edits. Keep immutable published configuration snapshots and an auditable rollback path.

## 5. Quality assurance and release gates

Minimum reusable caller scenarios:
1. New prospect inquiry.
2. Existing customer inquiry.
3. Approved service/pricing question.
4. Service-area question.
5. Appointment request when calendar integration is enabled.
6. After-hours call.
7. Urgent request and configured escalation.
8. Human transfer success.
9. Transfer destination unavailable.
10. Unknown question / knowledge gap.
11. Interruption and caller correction.
12. Poor audio or unclear speech.
13. Voicemail/message fallback.
14. Supported second-language interaction.
15. Caller asks for a human.
16. Caller provides incomplete or conflicting information.
17. Caller requests a prohibited promise or unsupported service.
18. Duplicate call/webhook event.
19. Agent or provider timeout.
20. Disconnection and recovery.

For every test record: workspace, agent/version, scenario, expected behavior, observed result, pass/fail, evidence reference, issue and retest. Test customer-specific critical paths before launch. No launch while critical call-routing, tenant-isolation, payment, privacy or data-loss tests fail.

## 6. Trust, privacy and compliance boundaries

- Star69AI remains responsible for its own legal obligations; Retell's certifications or vendor controls do not automatically certify Star69AI or a customer's use case.
- Initial target market excludes healthcare and healthcare-related claims.
- Recording, transcription, content-based analysis, SMS, outbound AI calling, sensitive-data collection and other optional processing remain disabled until applicable notices, consent/authorization, retention, access, deletion, opt-out and operational controls are implemented and tested.
- Never expose API keys, provider tokens, signed recording URLs or privileged live-monitor controls in public/client JavaScript.
- Enforce Clerk identity, server-side role checks and workspace ownership on every route.
- Authenticate, deduplicate and replay-protect provider webhooks.
- Minimize persisted call content and define retention by data type.
- Support customer data access, export and deletion workflows with legal holds and vendor-side deletion caveats documented.
- Use least privilege, secure secret storage, audit trails, backups and incident response.
- Do not claim SOC 2, HIPAA, GDPR certification, legal compliance or a service-level guarantee without evidence and review.
- Provide accurate AI and call-recording disclosures appropriate to the deployment jurisdiction and customer policy.

## 7. Commercial baseline and entitlements

The product and every customer-facing surface must consistently reflect the currently approved offer:
- $69 one-time setup.
- $99/month membership.
- 200 included voice minutes.
- One standard local business number included, subject to verified provider availability and the actual membership terms.
- Minute Vault: unused included and purchased minutes carry forward indefinitely and do not expire.
- Additional minute bundles and optional usage features only when their products, entitlements, checkout, ledger and support procedures are implemented and tested.
- No automatic wallet reload or unapproved postpaid billing.
- No tax line/collection in product checkout per founder direction; this is not a statement that tax obligations do not exist.
- Do not advertise unlimited calls, unlimited integrations, universal SMS, global number availability, guaranteed uptime or free custom development.

Billing correctness requires server-side catalog validation, verified provider webhooks, idempotent credits/debits, duplicate/replay/concurrency tests, usage reservation and settlement, reconciliation and customer-visible receipts/history. Do not activate a price or feature by changing copy alone.

## 8. Technical architecture and implementation constraints

Preserve the existing stack unless an evidence-backed audit proves a replacement is needed:
- Cloudflare Pages: public website and client/admin interfaces.
- Cloudflare Workers: API, authz, business logic, provider orchestration and webhooks.
- Cloudflare D1: tenant/workspace data, configuration, usage ledger, audit and operational records.
- Clerk: authentication and identity.
- Retell AI: voice agent and managed telephony provider.
- Stripe: membership and approved add-ons/minute purchases.
- PayPal: approved one-time setup and prepaid flows.
- Resend: transactional email.
- Google Calendar: initial scheduling integration where connected and tested.

Use durable asynchronous processing for provider operations that can partially fail. Prefer Cloudflare Workflows/Queues only after checking actual account availability, bindings, limits and cost. Persist operation state and idempotency keys. Never assume an external action succeeded because a request was sent.

## 9. Capability status vocabulary

Every capability in the implementation matrix must have one of these evidence-based states:
- **Implemented & tested:** source exists and automated or documented acceptance test passes.
- **Implemented, not fully tested:** source exists but required integration/browser/tenant tests remain.
- **Partial:** some of the end-to-end capability exists, but key user or operational steps are missing.
- **Not implemented:** no verified implementation.
- **Provider-limited:** provider/API currently prevents or restricts the requested experience.
- **Out of initial scope:** intentionally not offered in the initial product.
- **Needs verification:** repository or provider evidence is insufficient.

Never infer a capability from a UI label, a provider marketing page, a dormant route or an unmerged PR. Distinguish source-present, deployed, enabled, tested and customer-accepted.

## 10. Implementation matrix — initial audit baseline

This matrix records known facts and the next evidence required. It is not a claim that every item is production-ready. The autonomous engineering agent must inspect main, open PRs, tests, migrations and deployed configuration before changing any status.

| Capability | Customer experience | Star69AI responsibility | Initial status / required verification |
|---|---|---|---|
| Discovery/demo | Try demo and submit business details | Qualify, follow up, convert | Needs current end-to-end audit |
| Signup/identity | Register and access own workspace | Identity linkage, tenant security | Needs authenticated production test |
| Setup/membership | Pay approved fees and see status | Verify payments, provision entitlement | Needs checkout/webhook/reconciliation test |
| Business profile | Guided profile, hours, services, locations | Validate and normalize data | Audit portal/API/schema |
| Knowledge base | Add approved FAQs and sources | Build/sync/test knowledge | Partial/needs audit; verify private file storage before uploads |
| Voice/personality | Choose understandable preferences | Configure Retell voice and prompts | Needs end-to-end audit |
| Inbound answering | Reliable business call handling | Agent, number, webhook, fallback | Needs controlled live-call acceptance |
| Lead capture | View captured contacts | Schema, extraction, privacy | Audit tenant-scoped capture |
| Transfers/fallback | Set destination and fallback | Configure/test route and failure paths | Needs scenario verification |
| Calendar booking | Connect calendar and request appointments | OAuth, availability, idempotent booking | Google Calendar integration requires end-to-end audit |
| CRM/helpdesk | Connect supported business tools | Secure integration and sync support | Provider capability exists; Star69AI implementation per connector must be verified |
| Phone number request | Choose type/area code, see actual assignment | Retell purchase, assignment, test | Existing manual order workflow reported; audit automation and live status |
| Live number inventory | Search Retell's available numbers by supported country/region and select one | Integrate only through a verified supported API; otherwise perform assisted purchase in Retell dashboard | Dashboard capability confirmed by founder observation; public API access and country coverage need Retell verification |
| SMS | Use eligible SMS workflows | A2P/consent/provider compatibility | Provider-limited and out of initial scope until complete compliance controls |
| Call history | Search permitted call records | Webhook processing and retention | Audit data minimization and tenant isolation |
| Transcript/recording | View only when enabled and disclosed | Consent, storage, access and deletion | Out of initial scope until controls verified |
| Analytics/QA | Real call and outcome reporting | Metric correctness and quality review | Partial/needs audit |
| Change requests | Describe changes in plain language | Interpret, test, approve and deploy | Required capability; implementation audit pending |
| Customer support | Submit and track help requests | Triage, ownership and resolution | Audit current support workflow |
| Admin operations | Operate customer lifecycle | Managed service control plane | Existing admin console reported; audit each action and instruction |
| Monitoring/alerts | See meaningful service status | Monitor failures, alerts and incidents | Needs operational verification |
| Usage/Minute Vault | Accurate minutes and balance | Meter, reserve, settle, reconcile | Needs production ledger and duplicate-event tests |
| Security/privacy | Clear controls and trust | Tenant isolation, retention, incident response | Must pass independent security/privacy audit |
| Rollback/versioning | Stable receptionist after changes | Version, test and restore | Verify Retell version workflow and local audit history |
| Reporting/recommendations | Understand business call outcomes | Evidence-based optimization | Progressive capability; no fabricated insights |

## 11. Phased delivery order

**Phase 0 — Evidence audit (first):**
- Read governing handoff, design standards, industry blueprint and all current autonomous-agent instructions.
- Inspect current main and all open PRs; identify stacked work and migrations.
- Map every matrix row to page/component, Worker route, D1 table/migration, provider API, tests, admin procedure and deployment state.
- Mark gaps honestly; do not duplicate existing work or overwrite in-flight changes.
- Produce a prioritized gap register with dependencies and acceptance tests.

**Phase 1 — Launch-critical managed receptionist:**
- Secure signup/workspace lifecycle.
- Guided business setup and knowledge.
- Managed Retell agent configuration.
- Test suite and customer approval.
- Retell number request/provision/assignment with idempotency and transparent limits.
- Reliable inbound call, lead capture, transfer and fallback.
- Customer overview, call history, usage and support.
- Admin operating instructions and operational health.
- Accurate $99/200-minute/Minute Vault billing.

**Phase 2 — Agency-grade customer experience:**
- Plain-language change requests with preview, tests and approvals.
- Customer knowledge management and freshness.
- Google Calendar booking end-to-end.
- Quality review, analytics, call outcomes and recommendations.
- Support case tracking, incident communication and service reporting.
- Version history and rollback.

**Phase 3 — Curated integrations and advanced capabilities:**
- CRM, helpdesk, team notifications and additional calendars.
- Secure document ingestion and sync.
- Advanced routing, multi-location behavior and supported multilingual workflows.
- Optional transcripts/recordings/SMS only after legal, consent, retention, security and provider prerequisites pass.

**Phase 4 — Scale and optimization:**
- Automated provisioning/reconciliation and safe retries.
- Operational SLO measurement, capacity/concurrency controls and disaster recovery.
- Tenant-aware performance reporting, cost visibility and unit-economics monitoring.
- Formal support playbooks and measured service response targets.

## 12. Acceptance definition

Star69AI is ready to onboard a customer only when a controlled end-to-end test proves:
1. Prospect discovery is received and visible to authorized admin.
2. Customer registers and is linked to the correct workspace.
3. Setup and membership payments are verified and reconciled.
4. Customer sees only their own data and settings.
5. Business profile and knowledge can be completed.
6. Star69AI configures the correct agent and customer can review behavior.
7. Required scenario tests pass and approval is recorded.
8. An authorized Retell number is purchased/assigned without duplication.
9. A real inbound call reaches the correct agent.
10. Lead capture, transfers, unknown-answer behavior and fallback work.
11. Call events are stored under the correct tenant and retention rules.
12. Usage and Minute Vault balance settle correctly, including retries and duplicate webhooks.
13. Customer sees accurate service, number, usage and billing state.
14. Admin can monitor, troubleshoot, support, suspend and recover safely.
15. A configuration change can be tested, approved, published and rolled back.

## 13. Agent execution directive

The autonomous development agent must:
- Treat this document and the existing industry expectations blueprint as governing product requirements.
- Work against the current repository state and current open PRs; do not assume this document's initial statuses are current.
- Select the highest-priority unfinished, non-blocked capability and implement one bounded vertical slice at a time.
- Prefer complete customer outcomes over isolated UI controls.
- Include server authorization, D1 migration (when needed), idempotency, tests, admin instructions and customer-facing status in the same delivery where practical.
- Preserve design standards and current pricing/brand decisions.
- Run relevant regression tests, security analysis and build checks.
- Create a PR with changed paths, behavior, tests, limitations and deployment requirements.
- Autonomously review/merge eligible application/documentation PRs only under the existing founder delegation and existing exact-SHA/check gates.
- Never bypass checks or protection. Never deploy production Worker code, run production D1 migrations, alter secrets/DNS, buy/release phone numbers, charge/refund money, activate paid services or change legal/compliance settings without the required separate authorization.
- Never claim a capability is live until deployment and acceptance evidence exists.
