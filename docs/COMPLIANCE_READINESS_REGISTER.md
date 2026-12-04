# Star69AI Compliance Readiness Register

**Status:** Working register — not a certification, legal opinion, or authorization to launch regulated features  
**Reviewed:** December 4, 2026  
**Operator:** Solomon Jarman, individual sole proprietor operating the Star69AI service brand

This register separates facts verified in the repository/production handoff from items that still require operational evidence, provider confirmation, or qualified legal review. A policy page by itself does not prove that a technical control is enforced.

## 1. Verified baseline

| Area | Verified evidence | Current assessment |
|---|---|---|
| Operator identity | Public Privacy Notice and Terms identify the operator as an individual sole proprietor and carefully qualify the SIMIAPP CLOUD invoice name | Disclosed; confirm applicable trade-name registration and tax treatment independently |
| Hosting | Production handoff identifies Cloudflare Pages project `star69ai-web`, GitHub source `hisjarman/star69ai`, production branch `main`, and active custom domains | Privacy Notice provider disclosure corrected in this change; verify after deployment |
| Backend | Production handoff identifies Cloudflare Workers and D1; Worker deployed with existing bindings | Infrastructure identified; security/control effectiveness still needs testing |
| AI voice provider | Privacy, Terms, AI Use and Recording notices identify Retell AI when enabled | Disclosed; confirm exact account-level processing, retention and subprocessors |
| AI transparency | AI Use notice says the configured greeting should identify the system as AI and not falsely claim to be human | Policy requirement; inspect every active agent greeting before activation |
| Recording/transcription | PR #389 is merged and deployed to Worker `avr-platform-api` (version 110, 100% traffic). Retell agents use `basic_attributes_only`; webhook persistence is minimized to operational metadata, with transcripts, recording URLs, summaries, sentiment and raw payloads discarded | No customer opt-in or retention/deletion workflow exists yet. Keep recording/transcription and content analysis unavailable until explicit authorization, caller notice, defined retention and automated deletion controls are built and tested. Historical D1 call/event records were exported and deleted on 2026-12-04 (18 call rows and 51 event rows); external Retell/CloudFront copies have not yet been verified or deleted |
| SMS | SMS terms state messaging is not automatically active and requires a written scope and consent/opt-out controls | Policy requirement; carrier registration and technical STOP/HELP/suppression behavior unverified |
| Billing | Production handoff says customer-controlled billing requires both enablement and launch-approval bindings; approval binding is absent; catalog entries remain draft/non-public | Checkout remains fail-closed; keep it that way pending acceptance testing |
| Customer deletion | Privacy and Terms describe a deletion request workflow, call pause, subscription cancellation scheduling, provider cleanup and final confirmation | Published process; end-to-end provider cleanup and final confirmation still require testing |
| Website analytics | The shared privacy-choice interface records accept/reject/customize choices; this branch removes direct GTM script tags from all audited HTML pages; `analytics-consent.js` loads GTM only after explicit analytics opt-in and adds a persistent Privacy choices link to reset/withdraw the stored choice | Source-level regression test added; clean-browser testing of accept, reject, persistence, withdrawal and actual network requests remains required before declaring the control verified |

## 2. Required launch gates

Do not enable the relevant feature until its gate is evidenced and recorded.

### A. AI voice and outbound calls
- [ ] Inventory every Retell agent and every call direction (inbound, callback, outbound campaign).
- [ ] Verify each active greeting accurately identifies the AI assistant and the business represented.
- [ ] Keep outbound AI-generated calls disabled until use case, consent basis, caller-ID identity, suppression, permitted calling hours, revocation and recordkeeping have been reviewed for applicable federal and state requirements.
- [ ] Capture and retain the customer’s written authorization, approved script, campaign purpose and required consent evidence before any outbound campaign.
- [ ] Verify human escalation and emergency fallback behavior; do not position the receptionist as emergency services or a professional decision-maker.

### B. Recording and transcription
- [x] Keep call-content retention disabled by default in Retell and Star69AI D1; discard webhook transcript/recording/summary content by default (PR #389, merged and deployed Dec 4, 2026).
- [ ] Do not enable transcript capture, recordings, content-based AI analysis or summary emails until customer authorization, caller notice, provider configuration, a specific retention period and automated deletion are implemented and tested.
- [x] Export and delete historical unlinked demo/test call content from production D1 on 2026-12-04 (18 `avr_calls` rows and 51 `avr_retell_events` rows); immediate post-delete verification returned zero rows in both tables. The pre-delete D1 export completed successfully.
- [ ] Separately verify and delete/expire historical recordings and transcript copies retained by Retell or CloudFront/CDN; the D1 cleanup does not cover external provider storage.
- [ ] For each customer deployment, record whether audio recording, live transcription, post-call transcription and summaries are enabled separately.
- [ ] Record the customer/business locations and reasonably relevant caller jurisdictions for legal review.
- [ ] Obtain customer approval of the exact greeting/notice and document the consent or other legal basis.
- [ ] Test what happens when a caller declines, including any non-recorded/non-transcribed alternative required by the approved configuration.
- [ ] Verify provider retention settings, access roles, export/deletion process and any provider-held copies before launch.

### C. SMS and telephone numbers
- [ ] Keep SMS disabled until sender identity, message categories, consent language, frequency, opt-out/help workflow, suppression list and permitted hours are approved.
- [ ] Confirm the applicable carrier registration and messaging-provider requirements for each number/use case before sending production messages.
- [ ] Test STOP, HELP, opt-out propagation, duplicate suppression and prevention of messaging after revocation.
- [ ] For every phone number, document country, number type, assigned customer, provider, ownership/portability constraints, emergency-calling limitations and approved use.
- [ ] Do not advertise self-service number purchasing or provisioning as available until purchase, assignment, release, refund and tenant-isolation workflows pass.

### D. Privacy, security and data processing
- [ ] Create and obtain legal review of a customer service agreement and Data Processing Addendum (DPA) defining roles, instructions, security, subprocessors, incidents, retention, deletion, audit/cooperation and international transfers.
- [ ] Confirm actual provider/subprocessor list and data flows for Cloudflare, Clerk, Retell, Resend, Stripe, PayPal, Formspree, Google/YouTube and any telephony/messaging vendors actually enabled.
- [ ] Confirm the applicable privacy notice and contractual terms for each provider account; do not infer provider contract coverage from a public privacy policy.
- [ ] Test access controls, tenant isolation, least privilege, secret handling, logs, backups, incident response and restoration.
- [ ] Establish a data inventory and retention schedule by data category and provider, including call audio, transcripts, summaries, lead data, account data, billing records and security logs.
- [ ] Test deletion/export against each connected provider and document records that must be retained and why.
- [ ] Review cross-border processing and required transfer safeguards for the actual customer and provider locations.

### E. Billing and consumer protection
- [ ] Complete Stripe test-mode checkout, webhook signature/replay/idempotency, refunds, disputes, cancellation and entitlement tests.
- [ ] Complete PayPal sandbox checkout/capture/webhook, prepaid term, cancellation and refund tests.
- [ ] Verify every checkout screen and accepted order clearly shows amount due, recurring amount/frequency, renewal/cancellation terms and what is included.
- [ ] Verify account deletion and subscription cancellation end-to-end, including provider cleanup, paid-through dates, customer confirmation and legally required record retention.
- [ ] Complete price/margin approval and reconcile the live catalog with the accepted customer order before any activation.

### F. Website analytics and consent
- [ ] Inspect every page that loads Google Tag Manager or other non-essential scripts.
- [ ] Verify no non-essential analytics/advertising tag fires before the applicable consent choice where consent is required.
- [ ] Test accept, reject, customize, persistence, withdrawal and regional behavior in clean browser sessions.
- [ ] Verify the consent interface does not imply that all third-party scripts are blocked unless the implementation proves that.
- [ ] Document which cookies/storage items are strictly necessary and which are optional.

## 3. Documents to prepare or review

- [ ] Customer service agreement / order form aligned to the actual managed-service scope and current prices.
- [ ] Customer Data Processing Addendum (draft, then attorney review).
- [ ] Customer deployment authorization covering agent greeting, call flows, data fields, recording/transcription, integrations and escalation.
- [ ] Recording/transcription configuration and caller-notice approval record.
- [ ] SMS program authorization and consent evidence, where SMS is enabled.
- [ ] Security incident response and customer notification procedure.
- [ ] Retention/deletion schedule and provider cleanup checklist.
- [ ] Privacy notice and provider inventory reconciliation after any vendor or architecture change.

## 4. Known unresolved items from the latest production handoff

- Historical D1 cleanup is complete, but external Retell/CloudFront copies still require provider-side retention/deletion verification.
- Real external inbound demo call has not been certified end-to-end.
- Public Worker health endpoint response has not been independently verified in the last external smoke test.
- Stripe and PayPal end-to-end acceptance tests remain incomplete.
- Authenticated customer/admin walkthrough, phone-order tenant isolation/manual fulfillment, webhook replay/refund/dispute, entitlement/ledger reconciliation, concurrency and responsive browser QA remain outstanding.
- No evidence in the handoff establishes carrier registration, consent capture/retention, production SMS opt-out testing, a signed DPA, or attorney review of the legal documents.
- The latest production audit reported no customer profiles, billing profiles or memberships; do not mistake an empty customer database for proof that onboarding controls have passed.

## 6. Operating rule

**A feature is not compliant merely because a policy page describes it.** Before enabling a feature, retain evidence that the relevant customer authorization, technical control, provider configuration, required registration and jurisdiction-specific review are complete. Keep billing, outbound AI calling, recording/transcription and SMS disabled wherever their respective gates are incomplete.

This register is an internal operational checklist. It does not establish legal compliance, regulatory approval, HIPAA compliance, or a substitute for advice from qualified counsel.
