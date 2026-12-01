# Customer-friendly pricing, knowledge and compliance platform — implementation scope

**Status:** Active implementation scope; discovery and design baseline only.  
**Working branch:** `feature/customer-controlled-pricing-client-knowledge-2026-12-01`  
**Production status:** No production pricing, Stripe products/prices, Worker deployment, D1 migration, customer records or live service settings may change as part of this branch without separate approval.

## Mission

Make Star69AI easier for a small-business owner to understand, buy, onboard, control and trust. Star69AI remains a managed receptionist service: the customer supplies business facts and approvals; Star69AI configures, tests and maintains the service. Customers should not need to become prompt engineers or operate a technical platform.

This is one connected customer journey, not a set of unrelated upgrades:

1. Understand the price and exactly what is included.
2. Choose a service and usage allowance without accidental recurring charges.
3. Accept the exact terms and limitations shown at that moment.
4. Submit business knowledge once.
5. Review and approve the proposed receptionist behavior.
6. Complete setup and launch checks.
7. Monitor minutes, calls, balances, consent and account status.
8. Change, pause or cancel service with clear effective dates and durable evidence.

## Guardrails and existing policy

- Keep the GitHub Pages + Cloudflare Workers + D1 architecture. Use Cloudflare R2/Vectorize only after verifying existing account capabilities, bindings, costs and data lifecycle; do not assume they are configured.
- Preserve Clerk tenant identity and strict customer isolation.
- Retell remains the voice provider/infrastructure, not the primary customer-facing brand.
- Ordinary receptionist knowledge, standard supported voice features, routine knowledge updates and standard managed configuration are included in the managed service. Do not create a separate knowledge-base fee or feature paywall.
- Bespoke integrations, unusual research/document processing, custom workflows and dedicated resources are quote-only, with written approval before work or billing.
- Preserve the existing accepted order, plan price, balances, Minute Vault lots and contractual entitlements for every existing customer.
- Never silently convert an existing customer to new pricing or entitlements.
- Do not enable a PAYG fallback, automatic top-up, automatic overage or recurring renewal without clear affirmative authorization and tested server-side controls.
- No price or promotion is approved by this document. Do not change public price displays or create/activate Stripe products, prices, coupons or subscriptions.
- No customer-facing legal claim may say the system is compliant merely because an audit record exists. Legal wording and retention periods require jurisdiction-aware review.
- All writes to compliance evidence are server-side, append-only and access-controlled. Corrective events append; they do not overwrite history.
- Keep marketing, service consent, SMS consent, call recording notice/consent, and payment authorization distinct.

## Workstream A — Pricing, entitlements and customer control

### A1. Commercial model discovery
- Inventory every public price, checkout plan, Worker plan constant, Stripe Price ID lookup, PayPal product/order path, partner discount, promotion, setup invoice, prepaid cadence and minute entitlement.
- Reconcile source, production configuration and customer order records before proposing migration behavior.
- Record the current public baseline in the product truth register: Starter $149/300 minutes, Growth $249/600, Pro $399/1,200; Flex $0.65 per started minute with prepaid wallet; $99 monthly-plan setup fee; existing prepaid offers and Minute Vault rules as currently documented.
- Evaluate the previously discussed customer-friendly proposal separately (Essential $39, Growth $89, Professional $149, Enterprise custom/from $199; minute bundles 50/$25, 100/$45, 300/$110, 600/$160, 1,200/$250, 2,500/$475). These are unapproved working figures, not publishable prices. Reconcile whether they replace or supplement the legacy plan model before implementation.
- Verify actual provider cost from account invoices/configuration before setting minute bundle rates or promising margins. The earlier $0.12–$0.125/min estimate is illustrative only and must not be used as a verified cost.

### A2. Entitlement and wallet engine
- Separate membership entitlement from prepaid minute credits.
- Model current-month included allowance, purchased credit lots, Minute Vault rollover lots, usage reservations, completed usage, reversals/refunds and expiry/forfeiture rules explicitly.
- Use deterministic consumption order, idempotent call/event processing and concurrency-safe reservations.
- Define what happens on failed calls, provider retries, duplicate webhooks, partial minutes, started-minute rounding and disputes.
- Hard-stop new calls safely when the authorized balance/cap is exhausted; never fall through to an unapproved charge.
- Show available balance, included usage, Vault balance, purchased balance, pending/reserved usage and next renewal/expiry separately.
- Add optional alerts and explicit customer-controlled spending caps only after the underlying calculation and event history are reliable.

### A3. Customer billing controls
- Plain-language plan comparison and checkout summary.
- Display amount, frequency, included minutes, usage rate, setup fee, taxes/pass-through costs, renewal date, rollover treatment and cancellation effect before authorization.
- Explicit opt-in for recurring billing and any separate overage/auto-reload authorization.
- Clear pause, resume and cancel request flow with confirmation and effective date.
- No default PAYG conversion and no hidden recurring renewal.
- Preserve existing customers' accepted terms and payment schedules.
- Partner commission remains limited to qualifying collected subscription revenue under the latest approved policy; exclude setup, prepaid minute packs, add-ons/custom work and pass-through costs unless a later signed policy expressly says otherwise.

## Workstream B — Customer Business Knowledge Center

### B1. Customer experience
A guided, nontechnical knowledge workspace with these sections:
1. Business profile: legal/display name, locations, hours, time zone, contacts, service areas and emergency contacts.
2. Services/products: approved descriptions, pricing ranges, eligibility, availability rules and exclusions.
3. Policies/procedures: warranties, financing, cancellations, emergency handling, escalation and human handoff.
4. FAQs: caller questions with approved answers.
5. Documents and sources: manually entered facts, approved website pages and supported document uploads.
6. Agent behavior: tone, greeting, questions to collect, actions allowed, prohibited actions and escalation rules.

### B2. Managed workflow
- Guided intake and draft import; no requirement for customers to write prompts.
- Mark source, owner, date received, review status, effective date and version.
- Distinguish customer-submitted information from Crew-verified and customer-approved policy.
- Do not allow unreviewed or conflicting facts to become authoritative automatically.
- Search/retrieval and answer testing with visible source attribution for Crew.
- Test unanswered questions, contradictory facts, stale sources and unsafe requests.
- Share the approved knowledge set between the customer's phone receptionist and optional website chat agent.
- Keep customer data isolated; no cross-tenant search or retrieval.
- Maintain revision history, restore/rollback, indexing status, failed-source status and change audit.
- Customer can request corrections; Crew reviews and publishes approved updates.
- Routine knowledge setup and updates are included. Quote only genuinely bespoke work.

### B3. Technical discovery before implementation
- Audit current Knowledge Center UI, Worker endpoints, D1 tables, Retell agent prompt/knowledge attachment, document storage, vector search and tenant checks.
- Do not create a second knowledge system if a working one exists.
- Select storage/indexing architecture only after verifying account bindings and costs. D1 metadata + R2 private object storage + Vectorize/search may be suitable, but are not assumed live.
- Define file type/size limits, malware scanning, extraction errors, deletion/retention, source permissions and re-indexing.
- Ensure prompts distinguish retrieved facts from model inference; if approved knowledge is missing, the agent must say so or escalate rather than invent.

## Workstream C — Optional client website chat

- Star69AI's own website sales/support chat is internal and is not a client add-on.
- A client's website chat receptionist is a separate optional service only if/when its scope, support, provider costs and commercial terms are approved.
- Reuse the same approved business knowledge as the phone receptionist.
- Do not advertise a $29/month chat add-on or create checkout until cost, usage, support scope, privacy, security and provider capabilities are verified and approved.
- Clearly distinguish chat availability from voice minutes and voice billing.

## Workstream D — Compliance & Audit Center

### D1. Existing foundation
The repository already contains `avr_checkout_evidence_events`, an append-only table with UPDATE/DELETE-blocking triggers. Current event types are purchase-terms acceptance and payment confirmation; records include terms/privacy/service-disclosure versions, plan snapshot, acceptance JSON, agreement digest, server timestamp and limited request evidence. This is a useful foundation, not a complete lifecycle audit system.

### D2. Evidence events to cover
- Terms of Service and customer agreement acceptance.
- Privacy notice version and acknowledgment.
- AI/service disclosure and exact limitations shown.
- Recording/transcription notice and per-call notice/consent outcome where applicable.
- SMS consent, phone number, disclosure wording, source and timestamp.
- Plan, price, billing frequency, included usage and spending/overage authorization.
- Payment authorization and verified provider payment/refund/chargeback events.
- Knowledge source submission, review, approval, publication and revision.
- Agent configuration changes, test results, customer approvals and activation.
- Support/admin actions that materially affect a customer's service.
- Pause, resume, cancellation request, confirmation and effective date.
- Material policy changes and any required renewed acceptance.

### D3. Evidence integrity and access
- Preserve the exact rendered document/wording snapshot and version, not only a version label.
- Compute and store a cryptographic digest of the snapshot.
- Record server UTC time, authenticated account/customer identity, affirmative action/method and related checkout/order/subscription/call IDs.
- Minimize and protect IP/user-agent/session evidence; document lawful purpose and retention.
- Append-only records; no silent edits/deletes. Corrections are new events referencing the original.
- Role-based admin search and export; customer-visible agreement and account history.
- Separate legally required consent from marketing opt-in.
- Define retention/deletion schedules and legal holds with counsel; do not retain sensitive data indefinitely by default.

## Workstream E — Managed onboarding and launch readiness

- One clear intake journey that gathers business profile, services, policies, FAQs, call handling, escalation contacts, schedule and desired outcomes.
- Track intake completeness and source/approval state.
- Crew prepares the agent and knowledge; customer reviews business facts, disclosures and boundaries.
- Run scenario tests: normal inquiry, lead capture, after-hours, emergency/safety, unsupported request, unavailable staff, ambiguous information, privacy request and escalation.
- Require Crew QA and customer approval before production activation.
- Verify phone number, routing, recording/transcription settings, notices, provider configuration and call limits.
- Capture approval and activation events in the audit trail.
- Keep demo agents separate from customer agents, numbers, knowledge and billing.

## Workstream F — Admin and customer experience

Customer Mission Control:
- Overview of service state and next action.
- Plan, billing, authorized spending and clear balances.
- Knowledge Center and update requests.
- Receptionist behavior/configuration view with safe read-only controls where appropriate.
- Call activity and usage detail.
- Agreements, consent and audit history.
- Support and change requests.

Admin Command Center:
- Customer lifecycle and onboarding queue.
- Knowledge review/publish/version tools.
- Agent configuration and scenario-test results.
- Compliance timeline and evidence export.
- Billing/usage reconciliation and exception queue.
- Role-based access, admin audit events and support notes.
- Explicit confirmation for consequential actions; no hidden direct production changes.

## Workstream G — Security, reliability and quality

- Tenant isolation tests for every customer-scoped read/write, document, vector query, agent, call and export.
- Clerk identity validation and role-based admin authorization.
- Server-side input validation, CSRF/origin controls where relevant, rate limits and upload validation.
- Webhook signature verification, idempotency and replay protection.
- D1 migration forward/backward strategy where safe; never run a destructive migration against production as part of feature work.
- Secrets remain in Cloudflare bindings; never expose Retell or payment secrets in browser code.
- Accessible, readable Star69AI design system; test 360px, 768px and 1280px, keyboard navigation, reduced motion and WCAG AA contrast.
- Automated unit/static/migration tests plus realistic integration and browser tests.
- Document known gaps; distinguish source-verified, configured, tested and live.

## Delivery sequence

1. **Audit and baseline:** map existing pricing, knowledge, onboarding, billing, evidence and portal code; compare source with deployed configuration; inventory open PR overlap.
2. **Commercial and data model:** resolve legacy/new price relationship, define minute accounting, customer migration and authorization rules; do not publish prices.
3. **Knowledge Center:** improve existing system and shared phone/chat retrieval; preserve tenant isolation and approvals.
4. **Compliance ledger:** extend existing evidence foundation to lifecycle, consent, knowledge approvals and account changes.
5. **Customer controls:** balance visibility, billing authorization, plan controls, agreement history and support workflow.
6. **Admin operations:** knowledge moderation, audit search/export, billing exceptions and approval queue.
7. **End-to-end QA:** test all journeys and regressions, then create a reviewable PR.
8. **Founder approval and controlled rollout:** only after approval, legal review where needed, provider cost verification, production migration plan, backups, staged deployment and post-deploy validation.

## Acceptance criteria

The work is not complete until:
- A customer can understand what they will pay and what happens when minutes run out before accepting.
- Existing customer prices, contracts and balances remain unchanged.
- No charge or renewal occurs without recorded authorization.
- Duplicate/replayed usage events cannot double-charge or double-consume credit.
- A customer can submit business knowledge once and have it used consistently by the configured phone/chat agents.
- Unapproved or missing knowledge cannot silently become a factual answer.
- Crew can see source, version, approval, test and indexing state.
- Every material agreement/consent/billing/configuration/cancellation event has durable, searchable evidence.
- Historical evidence cannot be edited or deleted through normal application paths.
- Customer A cannot access Customer B's records, files, embeddings, calls or agents.
- Customer and admin screens work at mobile, tablet and desktop sizes.
- Static, unit, migration and end-to-end tests pass; production state is not inferred from source code.

## Decisions that remain explicitly unapproved

1. Whether the proposed Essential/Growth/Professional membership catalog replaces the published Starter/Growth/Pro model or is a separate entry-level offer.
2. Final membership prices, minute allowances, prepaid bundle prices and any enterprise minimum.
3. Whether a client website chat service is offered, its exact price and support limits.
4. Final legal wording, jurisdictional consent requirements and retention schedule.
5. Any production migration, Stripe/PayPal catalog change, Worker deployment, live price publication or customer migration.

Until these are approved, build behind disabled/preview-only configuration, keep proposed catalog data clearly marked as draft, and do not expose it to public checkout or recurring billing.
