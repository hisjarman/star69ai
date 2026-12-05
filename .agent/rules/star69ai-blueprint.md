# Star69AI workspace rule — mandatory

Apply this rule to all planning, coding, testing and deployment work in this repository.

1. Read root `AGENTS.md`, `GEMINI.md`, `docs/STAR69AI_INDUSTRY_EXPECTATIONS_BLUEPRINT.md`, `project-context/PROJECT_HANDOFF.md`, and `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md` before substantial work.
2. The industry blueprint is the governing target for the full managed receptionist lifecycle; it is not evidence that target features are implemented.
3. For readiness requests, inspect current code, tests, migrations, deployment and provider evidence first. Produce a gap matrix with evidence and PASS/FAIL/BLOCKED/NOT TESTED states before coding.
4. Preserve Star69AI's managed-service model and existing Cloudflare Pages + Workers + D1 architecture unless an evidence-backed change is approved.
5. Enforce server-side authentication, authorization and tenant isolation. Protect privacy, billing integrity, secrets and webhook idempotency.
6. Do not advertise or activate features that are not implemented and acceptance-tested. Optional recording, transcription, AI content analysis, SMS, outbound calling, healthcare and international scope require separate approval and controls.
7. Work on a feature branch. No direct main edits, PR merges, production deploys/configuration changes, secret changes, customer/payment mutations, billing/call gate activation or phone purchases without explicit founder approval.
8. Add regression tests, run relevant CI, inspect the full diff and never fabricate results.
9. Update the project handoff after significant work, including exact evidence and unresolved blockers. Resolve stale contradictory statements.
10. Report inspected evidence, changes, test results, actual production actions and remaining blockers. Distinguish implemented, deployed, enabled, tested and customer-accepted.
