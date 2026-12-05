# Star69AI — Gemini / Antigravity project rules

Follow this file together with the root `AGENTS.md`.

## Required context before substantial work
Read:
1. `AGENTS.md`
2. `docs/STAR69AI_INDUSTRY_EXPECTATIONS_BLUEPRINT.md`
3. `project-context/PROJECT_HANDOFF.md`
4. `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md`
5. Relevant architecture, billing, privacy, compliance and feature documents.

## Project identity
Star69AI is a premium white-glove managed AI receptionist service. Customers buy a configured, tested and maintained receptionist, not a DIY prompt editor. Star69AI configures, tests, deploys, monitors and improves the service with human oversight.

## Non-negotiable workflow
- Start readiness work with a read-only, evidence-backed gap audit.
- Inspect current branch, source, tests, migrations, PRs and deployment/provider evidence. Do not trust stale chat summaries.
- Treat the industry blueprint as the target, not evidence that features exist.
- Preserve the current Cloudflare Pages + Workers + D1 architecture unless evidence justifies a change and the founder approves.
- Enforce authentication, authorization and tenant isolation server-side.
- Protect secrets, customer data, privacy controls and billing integrity.
- Do not enable recording, transcription, content analysis, SMS, outbound calling, healthcare or international service without approved scope and tested controls.
- Never fabricate test, browser, provider or deployment results.
- Work on a dedicated branch. Do not merge, deploy, mutate production, change secrets/DNS, activate billing/call gates or buy phone numbers without explicit founder approval.
- Add regression tests, run applicable CI, inspect the complete diff and record limitations.
- Update `project-context/PROJECT_HANDOFF.md` after significant work and resolve stale contradictory status statements.

## Design and product standard
The blueprint covers discovery, enrollment, identity, payment, business discovery, agent configuration, QA/customer approval, phone provisioning, live calls, Mission Control, administration, billing, security, privacy, reliability, support and recovery.

Follow `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md` for brand, readability, accessibility, responsive QA and content. Keep the starship-command visual language original and accessible.

## Report back
State what was inspected, evidence found, files changed, tests and results, production actions actually completed, remaining blockers and next recommended action. Distinguish implemented, deployed, enabled, tested and customer-accepted.
