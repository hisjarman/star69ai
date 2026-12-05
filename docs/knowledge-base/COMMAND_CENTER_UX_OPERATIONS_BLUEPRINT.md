# Star69AI Command Center — Admin Experience & Operations Blueprint

**Status:** Founder-approved design direction; implementation not yet complete  
**Approved:** 2026-12-05  
**Applies to:** Internal Star69AI Admin Console only  
**Audience:** Founder/operator, authorized administrators, Codex, Antigravity, ChatGPT and future implementation agents

This document is the durable design and usability contract for the internal Admin Console. It supplements, and does not replace, the site-wide Design, Readability & Content Standards, Brand Language Guide, Admin Console Operations Manual, Product Truth & Claims and QA & Release Checklist. If a proposed change conflicts with those documents, stop and resolve the conflict before implementation.

## 1. Product intent

The Admin Console is Star69AI's internal **Command Center**. It must feel like a polished, premium operations platform for running a managed AI receptionist business—not a raw developer dashboard, a generic admin template or a collection of unrelated forms.

The operator should be able to answer three questions immediately:

1. What is the current state of Star69AI?
2. What needs attention next?
3. What is safe to do, and what requires review or approval?

The interface must reduce cognitive load. Use plain business language first; technical detail belongs in contextual explanations, diagnostics and expandable advanced areas. Branded space language may add personality, but must never obscure a control's meaning, billing consequence, customer impact or safety boundary.

## 2. Brand and visual design lock

Follow `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md` and `docs/STAR69AI_BRAND_LANGUAGE_GUIDE.md`. The following Command Center decisions are mandatory:

- **Identity:** Star69AI wordmark; internal product name **Command Center**. Do not create a separate “69” logo or invent a new sub-brand.
- **Visual character:** sophisticated, cinematic, futuristic, premium, calm and human. Think polished starship operations center, executed originally—not a replica of any protected franchise interface, insignia, typography or artwork.
- **Surfaces:** deep-space navy/near-black foundations; layered dark panels; restrained translucent/glass treatments; subtle depth, fine borders and controlled lighting. Avoid noisy backgrounds, excessive glow, gradients behind long text, decorative clutter and large empty hero areas.
- **Approved accents:** purple `#F461FE`, blue `#43B4FE`, green `#34FD78`. Green is the primary action/success accent, blue supports links and interaction, purple is selective emphasis. Do not give all three equal weight. Use contrast-safe companion colors for text.
- **Typography:** Michroma for major headings only, Manrope for all interface/body copy, IBM Plex Mono selectively for technical labels, IDs, timestamps and system telemetry. Do not use mono for paragraphs.
- **Logo and header:** compact, consistent full Star69AI wordmark and clear Command Center identity. Do not use an oversized logo or waste the first screen on branding. Keep navigation discoverable and responsive.
- **Cards and controls:** consistent spacing, radii, borders, shadows, button hierarchy, input dimensions and visible focus. Avoid tiny text, low-contrast labels, icon-only controls without accessible names, and color-only status.
- **Motion:** subtle and purposeful; honor reduced-motion settings. No animation that delays an operator or obscures a status.
- **No homepage treatment in admin:** the Earth-at-night hero, cinematic homepage sequence, promotional hero content and large marketing animation are homepage-only. Admin may use subtle brand atmosphere, never a marketing landing-page hero.

## 3. Information architecture

Organize the operator journey around six understandable workspaces. This is a target navigation model, not permission to delete or silently hide existing tabs. Map every current tab, route, action and data source to the new structure before moving anything; preserve direct links and existing behavior.

1. **Command Center** — business overview, operational health, priority queue, alerts, recent activity and today's checklist.
2. **Customer Operations** — demo requests, pending onboarding, customer accounts, workspace details and support.
3. **Receptionist Management** — agent inventory, configuration review, knowledge, testing, optimization proposals, deployment status and phone-number assignment.
4. **Billing & Minute Vault** — membership, setup payments, checkout status, minute balances, bundles, usage, invoices and reconciliation.
5. **Quality & Compliance** — call quality, Call Shield, incidents, disclosures, privacy/retention controls, audit history and operating procedures.
6. **Platform & Integrations** — Retell, Stripe, PayPal, Clerk, Resend, Cloudflare, webhook diagnostics, API health and system configuration.

Use concise, familiar labels. Keep legal, financial and destructive actions literal and unambiguous. “Command Center” is the product identity; it does not mean every label should be replaced with science-fiction jargon.

## 4. Command Center landing view

The first screen should prioritize operational decisions, not decorative metrics.

Required areas:

- **Overall operating state:** clear status with timestamp and evidence level.
- **Needs attention:** prioritized items with the reason, affected workflow, owner/next action and link to the relevant workspace.
- **Onboarding pipeline:** discovery received → qualified → pending workspace → payment verified → agent configured and approved → number assigned → inbound test passed → activated. Each state must be backed by actual source records; never infer completion.
- **Service health:** API reachability, database access and provider configuration separated from end-to-end verification. A configured credential is not proof that a provider transaction or call works.
- **Billing exceptions:** failed/pending payments, mismatches and low/blocked minute balances, only where the underlying data is available.
- **Today's operating checklist:** actionable recurring tasks with links to the relevant procedure. Do not mark tasks complete automatically based only on a green health indicator.
- **Recent activity:** concise, timestamped, attributable events with tenant-safe details.

Do not fabricate KPI values, uptime, revenue, customer counts, call outcomes or “healthy” states. Show “Not verified”, “Not tested” or “Data unavailable” when appropriate. Every metric must identify its source and time window in a tooltip or nearby explanation.

## 5. Interaction and usability rules

- One primary action per panel; secondary actions must be visually quieter.
- Explain what an action does before the operator commits it, especially if it changes customer access, live call handling, provider resources, billing or customer data.
- Destructive/high-impact actions require a confirmation step that names the affected customer/resource and consequence. Never rely on color alone.
- Use progressive disclosure: show the common task first, move raw IDs, payloads and advanced diagnostics into clearly labelled detail views.
- Replace unexplained technical errors with a plain-language summary, a trace/reference ID where safe, and the next safe action. Preserve detailed diagnostics for troubleshooting.
- Forms require persistent labels, sensible grouping, helper text for non-obvious fields, validation beside the field, and a clear save/cancel state.
- Tables need readable columns, search/filter controls, clear empty/loading/error states, and mobile-safe horizontal scrolling or stacked rows.
- Provide clear success, failure, pending and partial-completion feedback. A toast alone is not sufficient for high-impact actions; refresh and show the saved state.
- Preserve keyboard navigation, visible focus, semantic headings, accessible names and adequate hit areas.
- Never expose secrets, raw payment details, full caller content or another tenant's data in dashboards, logs or help text.
- Do not add dead buttons, fake toggles, placeholder controls presented as live, or actions without a verified backend route.

## 6. Operational guidance built into the product

The operating instructions must be reachable from inside the Command Center. A manual buried in GitHub is not sufficient.

Required help experience:

- A persistent **Help & Procedures** entry in the Command Center navigation.
- A searchable procedure index that reuses the maintained Admin Console Operations Manual as the canonical content source; avoid maintaining conflicting duplicate manuals.
- Contextual **How this works** help on complex workspaces and high-risk actions.
- Each procedure identifies purpose, prerequisites, exact steps, expected result, verification step, stop conditions and escalation path.
- A first-run operator orientation explaining the six workspaces, evidence labels and safe operating rules.
- A daily/weekly/monthly checklist with links to procedures. Checklist completion must be explicit and auditable if persisted; do not create a decorative checklist that claims saved progress when it is not.
- A visible “What does this status mean?” explanation for health and onboarding states.

The canonical manual is `docs/knowledge-base/ADMIN_CONSOLE_OPERATIONS_MANUAL.md`. Update it when actual controls or workflows change. The UI should render or link to that source rather than fork its instructions.

## 7. Evidence and trust model

Every system status must distinguish these states:

- **Verified in source** — implementation inspected.
- **Configured in production** — deployed setting/binding inspected.
- **Tested end to end** — complete workflow actually executed and outcome verified.
- **Not tested / Not verified** — required evidence is missing.
- **Blocked / Action required** — a known condition prevents safe completion.

A green dot, credential presence, successful build, passing CodeQL, successful Pages preview or reachable API must never be represented as proof of end-to-end readiness.

For every health tile, state what was checked, when it was checked and what the result does and does not prove. Prefer explicit text labels and icons alongside color.

## 8. Responsive and accessibility requirements

Apply the site-wide standards and test at 360px, 768px and 1280px minimum.

- Desktop: persistent, compact navigation and a clear content grid; avoid excessive horizontal density.
- Tablet: collapsible navigation and reflowed cards/tables.
- Mobile: navigation must remain discoverable; prioritize urgent tasks and primary actions; stack forms and cards; no clipped controls or page-level horizontal overflow.
- Meet WCAG 2.2 AA contrast and keyboard interaction requirements.
- Respect reduced motion and browser zoom.
- Do not shrink important labels or instructions to fit. Reflow or simplify instead.

## 9. Implementation phases and release gates

Build in reviewable increments:

**Phase A — inventory and mapping**
- Audit every current tab, route, control, API endpoint, data source and procedure.
- Map current functionality to the six workspaces.
- Identify dead controls, duplicate navigation, ambiguous labels and actions lacking backend support.
- Produce before/after screenshots and an action inventory before moving or removing controls.

**Phase B — visual foundation**
- Apply the approved design tokens, typography, spacing, navigation, card and control system to the existing Command Center.
- Preserve all working functions and access boundaries.
- Validate responsive behavior and contrast.

**Phase C — workflow and information redesign**
- Reorganize navigation and pages around operator tasks.
- Add a prioritized attention queue, accurate onboarding stages and understandable system-health evidence.
- Keep high-impact actions gated and traceable.

**Phase D — embedded operating help**
- Add Help & Procedures, contextual guidance and daily/weekly/monthly operator checklists, using the canonical manual.
- Verify every help link and procedure against actual current controls.

**Phase E — acceptance**
- Test every existing tab and action with an authorized account.
- Test customer isolation and administrator authorization.
- Test onboarding, payment status, agent review, phone assignment and inbound-call acceptance in a controlled environment.
- Test billing/Minute Vault displays against server calculations and approved catalog values.
- Test desktop/tablet/mobile, keyboard, focus, error, empty, loading and success states.
- Record all untested items honestly. No launch claim until the complete applicable acceptance criteria pass.

## 10. Non-negotiable change control

- Read the Project Handoff, AI Assistant Working Context, this blueprint, Design/Readability Standards, Brand Language Guide and Admin Console Operations Manual before changing the Command Center.
- Inspect current main, open PRs, deployed architecture and relevant source before editing.
- Create a focused branch; do not bundle unrelated billing, checkout, Worker, database, provider or marketing changes into the UI redesign.
- Preserve authentication, server-side authorization, tenant isolation, auditability and existing working behavior.
- Do not create production customers, charge/refund money, buy/release phone numbers, alter live Retell agents or change production data while performing visual work.
- Do not merge or deploy without the founder's explicit approval.
- Update the handoff and manual after significant implementation or verified behavior changes.
- Every agent must report changed files, checks actually run, visual viewports inspected, unresolved limitations and any owner action required.

## 11. Definition of done

The Command Center redesign is complete only when:

1. It looks and feels unmistakably Star69AI and follows the approved visual design lock.
2. An operator can identify the current operating state and next required action without external explanation.
3. All existing functions are mapped, preserved or deliberately retired with approval.
4. Every visible control works and has a clear, safe outcome.
5. Operating instructions and contextual help are accessible inside the application and match the canonical manual.
6. Status indicators communicate evidence accurately.
7. Accessibility and responsive checks pass at the required sizes.
8. Authenticated workflow acceptance is recorded; untested integrations are clearly marked.
9. A reviewed PR is approved before merge; production deployment occurs only after explicit approval.
