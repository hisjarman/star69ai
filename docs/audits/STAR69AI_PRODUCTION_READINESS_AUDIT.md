# 2026-12-11 implementation verification addendum — setup-fee disclosure

- Repository branch reviewed: `billing/finish-catalog-and-reconciliation-2026-12-11`.
- The founder's current directive specifies a $69.69 one-time setup fee. The public pricing page, README, Project Handoff commercial section, and Product Truth register have been aligned to disclose it as a one-time charge, not a recurring fee.
- The pricing page continues to state that checkout is not enabled and does not collect payment. This is important: source inspection found the Stripe Checkout session currently has a recurring membership line item and records `setup_fee_cents=6969` as metadata, but metadata does not itself create a one-time Stripe charge. The setup fee is therefore disclosed as approved pricing, not represented as successfully collected.
- A focused source-contract regression was added at `tests/setup-fee-pricing-contract.test.py` and wired into `.github/workflows/four-membership-billing-catalog-validation.yml`.
- CI has not yet completed for the resulting branch head at the time this addendum was written. Browser/viewport review and a provider-backed staging payment test were not performed.
- Launch decision: keep checkout and all billing gates closed until the one-time setup amount is a distinct Stripe invoice/checkout line, signed staging webhooks are accepted, and setup-payment failure/retry/refund behavior is tested. No provider settings, payments, D1, customer records, deployment, or production configuration were changed.

---

# 2026-12-06 staging recovery update

The original isolated-staging PR #399 had diverged from current main (31 commits behind) and was not mergeable. Its staging foundation has been ported onto a fresh branch from current main, including the isolated D1 schema metadata, staging-only Pages build, manual deploy workflows, dedicated Wrangler config, and a fail-closed staging Worker guard applied to the current Worker source.

**Current verified infrastructure:** the dedicated Cloudflare Pages project `star69ai-staging` and D1 database `star69ai-staging` exist. No dedicated staging Worker or isolated staging Pages deployment has been verified. Production remains separate and unchanged by this recovery.

**Blocking external setup:** configure staging-scoped Cloudflare GitHub Actions credentials and account ID; isolated Clerk development instance and test publishable key; staging Worker Clerk credentials; Stripe test-mode secret/webhook; PayPal sandbox app/webhook; and a Retell test workspace with no production routing. Never reuse production credentials in staging.

**Release gate:** no public paid onboarding until isolated signup/login, tenant isolation, customer provisioning, receptionist assignment, controlled inbound test calls, Call Shield, minute accounting, Stripe/PayPal sandbox payment/webhooks, and recovery procedures have passed. Checkout remains disabled.

---

# Star69AI Production-Readiness Audit

**Audit type:** Independent, strictly read-only repository review  
**Reviewed:** December 4, 2026  
**Repository:** hisjarman/star69ai  
**Checkout:** main at 3ddf5a3 (Improve admin customer operations search, filtering and exports)  
**Audit inputs read first:** project-context/PROJECT_HANDOFF.md and docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md

## Scope and verification limits

This review inspected the repository's public website and portal sources, Cloudflare Worker and D1 schema/migrations, Clerk authentication and authorization code, Stripe and PayPal integration code, Retell integration, client and admin interfaces, account lifecycle flows, privacy/compliance material, deployment workflows, and available tests.

The review was read-only. No files, branches, commits, production services, databases, credentials, payment systems, or deployments were changed. No tests were run. No provider APIs or production endpoints were contacted, and no live secrets, current provider settings, deployed source, or production database state were independently inspected. Findings about code describe the checked-out source. Production facts below that come from the handoff are explicitly identified as repository-recorded claims, not independently verified facts.

Severity reflects launch impact and unresolved risk, not a claim that the code is actively exploited. No **CRITICAL** finding was verified from the available evidence.

## Executive assessment

**The repository does not support an unrestricted launch of the new self-service billing model.** Customer-controlled billing is deliberately fail-closed, the new catalog is documented as draft, and important provider-backed payment and acceptance checks remain outstanding. Paid onboarding provisions a demo agent; live number assignment and production routing are later fulfillment steps. Account deletion is a manual multi-provider process, not automatic erasure.

The source contains material safeguards, including server-side Clerk checks, signed webhook verification, call-data minimization, and a dual approval gate for customer-controlled billing. Those source controls do not establish that production configuration matches the checkout or that end-to-end behavior has passed. The repository also does not establish legal, regulatory, or certification compliance.

## Findings

### CRITICAL

No critical issue was verified from repository evidence alone.

### HIGH

#### H-1 — Customer-controlled checkout is deliberately closed

- cloudflare/platform-worker.js:3-4 — dual-key customerControlledBillingEnabled gate.
- README.md:47 — new-model catalog is draft/non-public and its payment, entitlement, refund/dispute, and acceptance gates have not passed.
- docs/COMPLIANCE_READINESS_REGISTER.md:20 — records checkout as fail-closed pending acceptance testing.
- docs/UNIFIED_99_MEMBERSHIP_BILLING_IMPLEMENTATION.md:47,75-87 — lists outstanding billing and launch gates and says activation should remain gated.

**Impact:** The new $99 membership and customer-controlled minute-purchase model must not be represented as available self-service checkout until the stated gates are evidenced. A closed gate is a protective control, but it means this model is not launch-ready.

**Recommended priority:** Keep both gates closed. Complete provider test-mode configuration and end-to-end checkout, entitlement, webhook replay/idempotency, refund/dispute, cancellation, renewal, concurrency, and customer/admin acceptance checks. Review legal terms and actual unit economics before any separate activation decision.

#### H-2 — Paid onboarding creates a demo agent; live service fulfillment remains separate

- cloudflare/platform-worker.js:548-555 — paid-onboarding provisioning state and lock handling.
- cloudflare/platform-worker.js:572-576 — creates an agent named “Demo Receptionist,” records demo_only:true, and stores it as demo-created.
- cloudflare/platform-worker.js:597-599 — customer email states the agent is not connected to a live number and that phone assignment and production routing happen during onboarding.
- project-context/PROJECT_HANDOFF.md:100 — records that an external inbound call is still required for end-to-end certification.

**Impact:** Payment or workspace provisioning is not proof that a customer's receptionist is live or safe to handle calls. Customer-specific production agent configuration, number ownership/assignment, routing, greeting and safety review, and inbound call acceptance need an explicit fulfillment and acceptance procedure.

**Recommended priority:** Document the owner and completion evidence for each manual fulfillment step. Exercise the complete workflow with provider test resources before accepting paid customers; verify a real inbound call only under an explicitly authorized operational test.

### MEDIUM

#### M-1 — Account deletion is a tracked request and manual fulfillment process

- cloudflare/platform-worker.js:2043-2060 — exports Star69AI D1 data and notes provider-held copies and other records may be separate.
- cloudflare/platform-worker.js:2098-2124 — deletion request confirmation and Stripe cancellation handling.
- cloudflare/platform-worker.js:2271-2283 — admin completion requires evidence and anonymizes the customer profile and lifecycle request; it does not by itself prove erasure from all linked systems.
- docs/ACCOUNT_LIFECYCLE_FULFILLMENT_RUNBOOK.md:19-35 — requires manual review of Stripe, PayPal, Retell, connected services, D1, backups and Clerk identity.
- docs/ACCOUNT_LIFECYCLE_FULFILLMENT_RUNBOOK.md:45-49 — explicitly distinguishes cancellation/export from deletion and says the queue does not itself erase provider or backup copies.

**Impact:** A customer request pauses service and triggers some billing actions, but complete erasure depends on separately verified work across systems. Request creation or admin completion alone is not evidence that every applicable copy has been removed.

**Recommended priority:** Exercise the full lifecycle, including partial provider failures, pending payment/capture, open subscriptions/add-ons, customer communication, identity/session removal, retained-record rationale, and audit evidence. Keep a request open or in review until all applicable actions are verified; do not tell customers erasure is complete earlier.

#### M-2 — Provider-side call-data retention and historical copies are not established

- cloudflare/platform-worker.js:1617-1626 — webhook minimizes persisted metadata and writes null content fields on call-row upsert.
- cloudflare/platform-worker.js:572 — paid-onboarding agent creation uses data_storage_setting:"basic_attributes_only".
- cloudflare/schema.sql:5 — D1 schema still has transcript, recording URL, summary, sentiment, and raw JSON columns.
- docs/COMPLIANCE_READINESS_REGISTER.md:18 — states no customer opt-in or retention/deletion workflow exists and that external Retell/CloudFront copies have not been verified or deleted.

**Impact:** The current source minimizes new webhook data, but the repository cannot establish provider-side retention settings or cleanup of historical copies. The schema's capacity to hold content is not proof that current code stores it; conversely, source minimization is not proof that providers or older records contain none.

**Recommended priority:** Keep recording, transcription, and content analysis unavailable until provider settings and data flows are verified, customer authorization and caller notice are defined, and retention/deletion controls are tested. Record evidence for historical provider-side copies and any applicable retention period.

#### M-3 — Production configuration and deployed behavior are not independently verified by this audit

- .github/workflows/deploy-cloudflare-worker.yml — defines a Worker deployment workflow requiring CLOUDFLARE_API_TOKEN and CLOUDFLARE_ACCOUNT_ID; its presence does not prove the secrets exist or a successful current deployment.
- project-context/PROJECT_HANDOFF.md:15-24 — records a Pages/Worker deployment and bindings check, while also saying authenticated production sign-in, tab/action walkthrough, live authorization checks, and responsive QA remain outstanding.
- README.md:110-119 — lists production configuration, Clerk alignment, provider webhooks, migrations, privacy controls, and real form submission among pre-onboarding checks.

**Impact:** This source review cannot verify that the deployed Worker matches this checkout, that all required D1 migrations are applied, that production bindings and provider settings are correct, or that external flows work. Handoff entries are historical repository evidence, not independent production observations.

**Recommended priority:** Before onboarding, perform an approved deployment/configuration review and record the deployed revision, required D1 migration state, binding presence (without exposing secret values), Clerk origin/issuer alignment, provider webhook configuration, and authenticated production acceptance results.

#### M-4 — Automated checks do not demonstrate provider-backed or end-to-end acceptance

- tests/ — includes static/source-contract and local schema-oriented checks for billing, privacy, admin contracts, phone orders, and related behavior.
- .github/workflows/ — includes focused validation workflows and CodeQL configuration.
- project-context/PROJECT_HANDOFF.md:23 — identifies authenticated browser walkthroughs, action smoke tests, live Clerk-to-Worker authorization, and responsive QA as outstanding.
- docs/UNIFIED_99_MEMBERSHIP_BILLING_IMPLEMENTATION.md:75-83 — lists replay, concurrency, payment failure/refund, cancellation, renewal-boundary, timezone, entitlement, and responsive acceptance gates.

**Impact:** Static checks can catch source-contract regressions but cannot establish real Clerk authorization, provider payment/webhook behavior, tenant isolation under live requests, Retell call behavior, or complete cancellation/deletion behavior. No tests were run as part of this audit.

**Recommended priority:** Maintain a launch checklist that records results and environment for provider-backed sandbox scenarios, live-read-only configuration checks, tenant isolation, authenticated browser walkthroughs, and operator runbooks. No tests were run as part of this audit.

### LOW

#### L-1 — Visual, accessibility, and responsive acceptance cannot be concluded from this repository review

- docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md:40-70 — specifies contrast, keyboard focus, semantic controls, and responsive requirements.
- docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md:124-138 — requires review at 360px, 768px, and 1280px and cautions against marking unperformed checks as passed.
- project-context/PROJECT_HANDOFF.md:100-104 — records some viewport observations but also lists physical-device and authenticated flow checks as outstanding.

**Impact:** This audit did not render pages, measure actual contrast, or perform keyboard, screen-reader, browser, or physical-device checks. No comprehensive visual acceptance claim is made.

**Recommended priority:** Complete and record the required viewport and accessibility checks for public pages, checkout, client portal, and admin console, including authenticated states and important form errors/success states.

## Coverage summary by requested area

| Area | Repository evidence reviewed | Audit conclusion |
|---|---|---|
| Website and customer-facing experience | README, public HTML, checkout and portal sources, design/content standards, handoff | Pricing and feature claims must remain aligned with the documented closed checkout and managed-service fulfillment model. Visual/browser acceptance was not performed. |
| Backend, Workers and D1 | cloudflare/platform-worker.js, cloudflare/schema.sql, migrations, deployment workflow | Source has significant API and data controls. Deployed code, bindings, and applied migration state were not independently verified. |
| Clerk authentication and authorization | Worker JWT/JWKS validation, email verification, admin gate, customer lookup | Source verifies session signature/issuer/time, checks verified email, restricts admin routes via ADMIN_EMAILS, and links customer records by Clerk ID or verified email (platform-worker.js:10-26,371-385). Production Clerk configuration and live authorization were not tested. |
| Stripe and PayPal billing | Checkout, webhook, capture and cancellation code; billing docs and gates | New customer-controlled billing is documented as gated. Provider-backed checkout, webhook replay/refund/dispute, renewal and cancellation acceptance remain unverified. |
| Retell and voice agent provisioning | Retell API/provisioning, inbound and call webhooks, privacy register | Signed webhook checks and metadata minimization are present in source. Paid onboarding agent is explicitly a demo; live service setup is separate. Provider-side retention and real call acceptance remain unverified. |
| Client dashboard and admin console | client/, admin/, Worker route contracts, handoff | Source and contract tests exist. Authenticated production walkthrough and all action/authorization checks remain outstanding per handoff. |
| Onboarding, deletion and cancellation | Worker lifecycle routes, lifecycle migration, fulfillment runbook | Cancellation has Stripe actions; deletion is a manual, evidence-driven multi-provider workflow. Full fulfillment remains unverified. |
| Privacy, security and compliance safeguards | Compliance register, privacy-related Worker paths, schema and runbooks | Useful source safeguards and candid limitations are documented. No compliance, certification, or regulatory approval is established. |
| Deployment automation and production configuration | Pages/Worker workflows, README, handoff | Workflows and manual migration separation are documented. Required secrets, deployed revision, live bindings, and actual migration state were not independently checked. |
| Tests, errors and operations | tests/, workflows, Worker error handling, security runbook | Automated checks exist but are not end-to-end proof. No tests or live operational checks were run for this audit. |

## Test and verification results

- **Tests run:** None. This audit was explicitly read-only and did not execute tests.
- **Production endpoint checks:** None.
- **External provider checks:** None.
- **Production database queries:** None.
- **Repository state observed:** main, commit 3ddf5a3; working tree was reported clean at audit time.
- **Verified from source:** Findings tied to checked-out code, schema, docs, and workflow definitions cited above.
- **Not independently verified:** Production deployment state, active secrets/bindings, D1 migration state/data, Stripe/PayPal catalog and webhook settings, Clerk production configuration, Retell provider retention settings, actual customer account state, and end-to-end behavior.

## Prioritized release actions

1. Keep customer-controlled checkout closed until payment, entitlement, refund/dispute, cancellation, concurrency, terms, margin, and authenticated acceptance gates have documented evidence.
2. Verify and rehearse paid onboarding through completed customer-specific production configuration, phone assignment, routing, safety review, and an authorized inbound call acceptance test.
3. Verify deployed Worker revision, Cloudflare bindings, Clerk configuration, D1 migration state, and Stripe/PayPal/Retell webhook/provider settings through approved read-only operational checks.
4. Rehearse cancellation and account deletion across all relevant providers and data stores; validate partial failure handling, evidence capture, and customer communications.
5. Verify provider-side call-data retention and historical copies; keep recording/transcription/content analysis disabled until consent, notices, retention, and deletion are tested.
6. Complete documented provider-backed test scenarios, authenticated client/admin walkthroughs, tenant-isolation checks, and monitoring/runbook review.
7. Complete and record accessibility, responsive, keyboard, and browser QA at required viewports and on representative devices.

## Overall launch-readiness assessment

**Not ready for unrestricted launch of the new self-service billing model.** Source-level safeguards are present, but billing is deliberately gated, paid onboarding provisions a demo agent rather than a live phone service, deletion relies on manual multi-provider fulfillment, and production configuration and end-to-end acceptance were not independently verified in this audit.

Existing public website and managed-service operations may be usable independently of the new checkout, but this repository-only review is insufficient to certify either full production readiness or legal/compliance status. Do not claim regulatory compliance, certification, or complete production readiness without the missing operational and legal evidence.
