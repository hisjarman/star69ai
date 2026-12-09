# Founder engineering delegation amendment — 2026-12-05

The founder has delegated autonomous review and merge authority for application/runtime, website, admin, client, and Worker-source PRs when the complete independent AI review, applicable CI/CodeQL, clean review state, exact reviewed head/base, and mergeability gates pass. The existing Cloudflare Pages Git integration may publish eligible merges. This supersedes older blanket statements requiring founder approval for every merge to `main`.

Live financial/provider operations, production D1 writes/migrations, production Cloudflare settings/bindings, DNS/secrets, paid services, legal/compliance representations, GitHub workflow/permission changes, destructive/irreversible actions, and direct production Worker deployments remain separate founder-approval actions. This delegation does not authorize those operations.

---
# Star69AI Industry Expectations & Production Blueprint

**Status:** Governing product and engineering standard  
**Owner:** Founder / Operator  
**Product model:** White-glove managed AI receptionist; AI-managed with a human in the loop  
**Initial scope:** US business customers; inbound communications; non-healthcare use cases  
**Last reviewed:** 2026-12-08

This document defines what Star69AI must deliver as a professional managed voice-AI receptionist service. It is a target standard, not a claim that every capability is already implemented or enabled. The current implementation must be assessed against it with evidence.

## 1. Product promise and operating principles

Star69AI sells a managed business outcome, not a DIY voice-agent builder. Star69AI configures, tests, deploys, monitors and improves the receptionist. Customers supply business knowledge, approve behavior and control their account; they should not need to manage prompts, APIs or telephony infrastructure.

Principles:
- Do not advertise, bill for, or expose a capability as available until its implementation and acceptance tests are verified.
- Keep a human responsible for sensitive changes, exceptions, escalations and production-critical decisions.
- Prefer the existing Cloudflare Pages + Workers + D1 architecture and current providers. Do not rebuild or add paid infrastructure without evidence and founder approval.
- Server-side authorization and tenant isolation are mandatory. UI hiding is not security.
- Fail safely when identity, payment, provisioning, call routing, usage or provider state cannot be verified.
- Distinguish implemented, deployed, enabled, tested and customer-accepted. They are not interchangeable.
- Eligible application/runtime, website, admin, client, and Worker-source PRs may be reviewed and merged by the autonomous development agent under the founder's 2026-12-05 delegation and the autonomous operating architecture; the existing Pages Git integration may publish those merges. This does not authorize live financial/provider operations, production D1 writes/migrations, production Cloudflare settings/bindings, DNS/secrets, paid services, legal/compliance representations, or direct production Worker deployments, which remain founder-approval actions.

## 2. Competitive expectation baseline

A credible managed receptionist service is expected to cover the complete customer lifecycle, not merely answer a call.

| Domain | Expected customer outcome |
|---|---|
| Discovery and demo | Clear offer, working demonstrations, qualified lead capture and confirmation |
| Enrollment | Verified identity, clear terms, payment and workspace activation |
| Business setup | Structured discovery of services, hours, locations, FAQs, transfers and escalation rules |
| Agent configuration | Appropriate voice, greeting, knowledge, workflow and fallback behavior |
| Testing and approval | Repeatable scenario tests, issue resolution and customer approval before launch |
| Telephony | Number selection, transparent costs, authorized provisioning, routing and test calls |
| Live receptionist | Reliable inbound answering, approved answers, lead capture, transfers and fallback |
| Customer console | Account status, configuration visibility, call records, usage, billing, integrations and support |
| Administration | Lead/customer lifecycle, provisioning, billing, monitoring, support and audit tools |
| Operations | Health monitoring, alerts, reconciliation, incident response, backups and recovery |
| Trust | Authentication, tenant isolation, data minimization, retention/deletion, disclosure and auditability |
| Improvement | Quality review, knowledge-gap detection, tested changes, approval and rollback |

Competitive reference set for periodic research: Smith.ai, Goodcall, My AI Front Desk, Retell AI and Dialzara. Re-check current public feature claims before using them in sales comparisons. Do not copy features blindly: Star69AI's differentiator is managed delivery with human oversight, not maximum self-service complexity.

## 3. End-to-end customer lifecycle

### A. Discovery and qualification
1. Visitor understands the managed service, scope, limitations and pricing.
2. Visitor can try a functioning demo with clear demo/production separation.
3. Visitor submits a short discovery request.
4. Visitor receives a clear confirmation or actionable error.
5. Request is stored and visible to authorized administrators.
6. Admin qualifies the business and records follow-up.

Acceptance evidence: controlled form submission appears once in the admin queue; validation, spam controls, duplicate handling and failure behavior are tested.

### B. Enrollment and identity
1. Prospect is approved for enrollment.
2. Customer registers and verifies identity using Clerk.
3. Server links identity to the correct pending workspace.
4. Customer accepts applicable service terms.
5. Setup payment and selected billing plan are completed and verified.
6. Workspace transitions to the correct state only after required checks.
7. Customer can sign in and see only their own workspace.

Acceptance evidence: registration, verification, duplicate identity, wrong email, expired session, unauthorized access and tenant-isolation tests.

### C. Business discovery and agent configuration
Collect and validate:
- Business name, description, industry and service categories.
- Service locations and coverage area.
- Business hours and time zone.
- FAQs, approved service details and approved pricing statements.
- Lead qualification fields.
- Transfer destinations, availability and fallback.
- Urgent-call and emergency handling boundaries.
- Appointment rules and calendar requirements.
- Greeting, tone, pronunciation and language requirements.
- Customer-specific restrictions and escalation instructions.

Star69AI configures the agent, knowledge and workflows. The customer reviews the intended behavior. The system must not invent business facts, quote unapproved prices, promise unsupported services or provide professional emergency/medical/legal advice.

### D. Test, approval and release
Maintain a reusable acceptance suite with at least:
1. New prospect inquiry.
2. Existing customer inquiry.
3. Approved service/pricing question.
4. Service-area question.
5. Appointment request (when integration enabled).
6. After-hours call.
7. Urgent request and escalation.
8. Human transfer success.
9. Transfer destination unavailable.
10. Unknown question / knowledge gap.
11. Interruption and caller correction.
12. Poor audio or unclear speech.
13. Voicemail/message fallback.
14. Supported second-language interaction.
15. Disconnection and recovery.

Record agent version, test input, expected behavior, observed result, pass/fail, issue and retest. Customer approval must be recorded before production activation.

### E. Phone provisioning and deployment
1. Show eligible numbers, country/region restrictions, recurring and one-time costs.
2. Explain number porting/forwarding options where supported.
3. Obtain explicit purchase authorization.
4. Verify inventory and provider compatibility.
5. Purchase through the approved Retell workflow.
6. Bind number, customer, workspace and agent server-side.
7. Verify routing and inbound webhook path.
8. Perform controlled test calls.
9. Confirm activation and provide customer instructions.

Protect against duplicate purchases, cross-tenant assignment, orphaned numbers, partial provider failures and unsafe retries. International availability must be qualified by actual provider inventory and regulatory requirements.

### F. Live service
The receptionist should answer inbound calls, follow approved workflows, capture authorized lead data, answer approved questions, transfer when appropriate, take messages where configured, and escalate uncertainty. The platform must associate provider events to the correct tenant, record permitted metadata, meter usage, settle billing idempotently and alert on failures.

### G. Customer Mission Control
Required product areas:
- Overview: agent/number/account status, recent activity, usage, balance and actionable alerts.
- Build: approved business knowledge, FAQs, greeting, hours, services, transfer and call rules.
- Deploy: number inventory/assignment, routing and activation state.
- Calls: searchable call history, time, duration, status, disposition and only those content fields permitted by policy.
- Contacts: captured callers, lead fields and follow-up state.
- Monitor: answered/failed calls, transfers, lead capture, usage and service health.
- Integrations: calendar, CRM, webhooks and connection health where actually supported.
- Billing: plan, included minutes, Minute Vault, purchases, wallet where enabled, invoices and payment history.
- Support: help, request submission, service status and resolution tracking.

Do not present mock metrics, dead controls or roadmap features as live functionality. Label illustrative data.

### H. Administration and operations
Admin capabilities should cover:
- Lead queue, qualification and conversion.
- Pending/active/suspended customer workspaces.
- Identity linkage and access troubleshooting.
- Agent creation, configuration, versioning, tests, approval and rollback.
- Phone inventory, purchase authorization, assignment and release.
- Payment/subscription status, minute ledger, usage reconciliation and discrepancy review.
- Customer support and escalation.
- Operational health, alerts, provider errors and incident history.
- Audit trails for privileged and financial actions.
- Retention/deletion requests, access reviews and compliance evidence.

Every admin action must be authorized, validated, auditable and safe to retry where appropriate.

## 4. Technical architecture and trust boundaries

Keep the existing architecture unless an evidence-backed audit proves a replacement is necessary.

- Cloudflare Pages: public site and web consoles.
- Cloudflare Worker: API, authorization, orchestration, provider webhooks and business rules.
- Cloudflare D1: customer/workspace, configuration, call metadata, billing ledger, audit and operational records.
- Clerk: authentication and identity.
- Retell AI: voice agent and telephony infrastructure.
- PayPal: only intended processor for new customer billing. Membership renewals, signed-event reconciliation and current Minute Vault flows are unfinished; new checkout remains unavailable until acceptance is complete.
- Stripe: preserve existing agreements, historical records, webhooks and support controls. Do not create new Stripe checkouts or silently migrate existing customers.
- Resend: transactional email.
- Google Calendar: scheduling integration when connected and tested.

Trust boundaries:
- Browser input is untrusted.
- Every API route checks authenticated identity, role and workspace ownership server-side.
- Provider webhooks are authenticated, deduplicated and processed idempotently.
- Secrets never enter source control, client bundles, logs or handoff documents.
- Billing entitlements derive from verified server-side payment and ledger state, not client claims.
- Provider events are minimized before persistence.
- Failure of identity, payment, wallet reservation, routing or required provider verification fails closed.

## 5. Commercial and billing invariants

The approved current commercial baseline must remain consistent across website, checkout, API, admin and customer portal:
- Public prices and included capacity follow `pricing.html`: Starter $99/month for 400 minutes, Growth $249/month for 1,000 minutes and Scale $499/month for 2,000 minutes.
- New monthly members see a one-time $69.69 setup fee with the first monthly plan payment after demo approval.
- Minute Vault top-ups cost $0.33 per base minute; one-time purchases of at least 600 base minutes receive a 10% bonus. Purchased batches expire after 12 months; monthly included minutes expire at renewal.
- The combined committed customer balance is capped at 5,000 minutes. No automatic per-minute overage is charged; automatic top-up is optional, off by default and requires explicit customer authorization and a monthly cap.
- Keep checkout closed until provider catalog, checkout calculations, entitlements and required launch acceptance match the public price schedule. The accepted order controls a specific customer's terms.
- No taxes displayed/collected in the product configuration per founder direction; this does not eliminate legal tax obligations.

Controls: server-side price and amount validation, verified provider webhooks, idempotency, duplicate-credit protection, clear payment states, usage reservations, accurate ledger entries, reconciliation, refund/dispute handling and customer-visible disclosures. Provider cost and margin must be measured against actual invoices; do not claim unit economics are validated without evidence.

## 6. Security, privacy and compliance operating standard

Minimum controls:
- Strong authentication, role-based access and tenant isolation.
- Least-privilege provider credentials and secret management.
- Secure transport and appropriate encryption at rest.
- Data minimization and documented data flows.
- Defined retention, access, export and deletion procedures.
- Auditable privileged, financial and data-access operations.
- Webhook authenticity, replay protection and idempotency.
- Incident response, vendor review, backup and recovery procedures.
- Accurate AI/caller disclosures and applicable recording/transcription notices.
- Customer authorization for optional processing and integrations.
- No healthcare positioning or healthcare customer onboarding in the initial scope.

Recording, transcription, content-based AI analysis, SMS, outbound AI calling and other optional sensitive capabilities remain unavailable until consent, notices, provider settings, retention/deletion, opt-out and operational controls are implemented and tested. A provider's compliance claims do not establish Star69AI's compliance. Do not claim certification or legal compliance without evidence and appropriate review.

## 7. Reliability and service operations

Build operational evidence for:
- Pages and API availability.
- Worker exceptions and latency.
- D1 errors and backup success.
- Retell agent, number and webhook health.
- Stripe/PayPal webhook delivery and reconciliation.
- Call failures, transfer failures and provisioning failures.
- Usage/ledger mismatches and low-balance conditions.
- Alert routing, incident ownership and recovery.
- Rollback and post-deployment smoke tests.

Suggested internal target: 99.9% monthly platform availability, measured before any public SLA claim. Critical payment, tenant-isolation, routing and data-loss defects block release.

## 8. Release acceptance and launch gates

A production onboarding claim requires an observed, controlled end-to-end test proving:
1. Discovery request is submitted and visible to admin.
2. Admin creates a pending workspace safely.
3. Customer registers, verifies and links identity.
4. Setup and membership payments complete and reconcile.
5. Customer reaches the correct isolated console.
6. Agent is configured and approved.
7. Test scenarios pass.
8. Authorized phone number is provisioned and assigned.
9. Inbound call reaches the correct agent.
10. Lead capture, transfers and fallback work.
11. Permitted call metadata is stored correctly.
12. Usage and billing settle accurately, including duplicate/replay/concurrency cases.
13. Customer can see correct usage and payment information.
14. Admin can monitor, troubleshoot and suspend safely.
15. Data access, deletion, incident and recovery procedures are operational.
16. Desktop, tablet and mobile UI is visually checked at 360px, 768px and 1280px.

A source test or successful deployment is not proof of provider acceptance or end-to-end readiness. Report each gate as PASS, FAIL, BLOCKED or NOT TESTED with dated evidence.

## 9. Prioritization

**P0 — commercial onboarding blockers:** production deployment health; discovery-to-admin queue; registration/identity linkage; setup and membership payments; customer tenant isolation; agent setup and approval; phone provisioning; inbound calls; usage/billing reconciliation; admin critical workflows; mobile/desktop acceptance.

**P1 — operating essentials:** alerting, support case tracking, call history/usage, number lifecycle, backup/recovery, data retention/deletion, incident response and provider reconciliation.

**P2 — differentiation:** reusable QA scenarios, agent versioning/rollback, knowledge-gap detection, quality analytics, calendar and CRM automation, multilingual workflows and optimization reports.

**P3 — expansion:** multi-location, advanced routing, additional integrations, SMS and international service after the required legal/provider controls are approved.

## 10. Evidence-based gap audit format

For every requirement, record:
- Requirement ID and description.
- Priority (P0–P3).
- Current state: IMPLEMENTED, PARTIAL, MISSING, BROKEN, NOT VERIFIED, or NOT IN SCOPE.
- Evidence: exact file/route/test/deployment/provider check.
- Acceptance test and result.
- Dependencies and risks.
- Owner and next action.
- Whether founder approval is required.

Do not infer status from UI presence, comments, stale handoff text or an old successful deployment. Inspect current main, current production deployment and live provider state separately.

## 11. Change control and agent instructions

All human and AI contributors must:
1. Read this blueprint, `AGENTS.md`, `GEMINI.md`, `.agent/rules/star69ai-blueprint.md`, `project-context/PROJECT_HANDOFF.md`, and `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md` before substantial work.
2. Treat this blueprint as the product target and the handoff/current code/tests/production evidence as the implementation record.
3. Start with a read-only audit when asked to assess readiness; do not start coding before reporting evidence and dependencies.
4. Work on a dedicated branch; preserve protected files and existing architecture.
5. Add/update tests for behavior changes; run relevant CI and inspect the complete diff.
6. Record exact checks performed and checks not performed.
7. Update the project handoff with branch/PR/commit/deployment/test status after significant work.
8. Never merge, deploy, change production settings, activate a feature, buy a number, mutate customer/payment data or alter secrets without explicit founder authorization.
9. Never claim a feature is ready merely because code exists or CI passes.
10. When instructions conflict, preserve safety and data integrity; ask the founder before irreversible or production-impacting action.

## 12. Definition of done

Star69AI is ready for initial commercial onboarding when a real customer can enroll, pay, receive a configured and approved receptionist, use a correctly provisioned business number, see accurate call and billing information, and receive support—and the administrator can safely operate the entire lifecycle. All critical acceptance gates must have recorded evidence.
