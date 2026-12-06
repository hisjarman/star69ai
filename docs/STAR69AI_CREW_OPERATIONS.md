# Star69AI Crew Operations

**Status:** PR #446 merged; production D1 migration applied; Worker deployed at 100% traffic. Cloudflare Pages production UI deployment is queued and must be verified before calling the customer interface live.
**Product model:** Managed AI receptionist with human oversight.

## Operating model

The Crew Directory is an operational control surface for four specialist service responsibilities. It must never imply that named roles are autonomous agents unless an independently deployed agent, its permissions, tools, monitoring and acceptance tests actually exist.

### Eli — Chief Navigator
- Customer-facing guidance through the existing Eli assistant.
- Route customers to the right portal workflow and support request category.
- Do not expose another customer's records or perform account/billing mutations.

### Dex — Chief Systems Analyst
- Read the authenticated customer's existing Receptionist Intelligence summary.
- Surface analyzed-call totals and recommendation counts.
- Treat generated recommendations as suggestions; do not change receptionist prompts, routing or live behavior automatically.

### Guardian — Security Officer
- Read the authenticated customer's existing Call Shield settings and screening totals.
- Direct customers to Call Shield for supported configuration.
- Do not silently block callers, change security policy or claim threat detection beyond implemented controls.

### Relay — Communications Officer
- Read the authenticated customer's phone-number order statuses.
- Direct customers to Phone Numbers for requests and status.
- Phone purchasing, number assignment, routing changes and provider actions remain managed operations; no external provider action is initiated by the Crew Directory.

## Phase 1 behavior

When a signed-in customer opens Crew Directory, the page calls only existing authenticated, tenant-scoped endpoints:
- `GET /api/client/intelligence`
- `GET /api/client/call-shield`
- `GET /api/client/phone-number-orders`

Each card shows live status from the returned data and provides a direct route to the relevant existing workspace. Eli opens the existing assistant. Each status request fails independently so one unavailable service does not hide the others.

## Required controls for later autonomous execution

Before any Crew role can execute tasks, implement and verify:
1. A server-side role registry with explicit tool allowlists and least-privilege scopes.
2. Tenant identity resolved only from the authenticated server session, never a client-supplied customer ID.
3. Read-only defaults; explicit approval gates for production changes, payments, billing, phone purchases, security overrides and destructive actions.
4. Durable task/event records with actor, tenant, action, input summary, outcome, timestamps and correlation ID; never log secrets or full sensitive caller content.
5. Idempotency, rate limits, timeouts, retries with bounded budgets, and fail-closed behavior.
6. Human escalation and a clear status for queued, running, blocked, failed and completed work.
7. Tests for tenant isolation, permission boundaries, prompt injection from untrusted call/customer content, audit completeness and failure behavior.
8. Operational monitoring and a verified rollback path.

## Truthful capability labels

Use distinct labels for **available**, **waiting for configuration**, and **status unavailable**. Do not report a feature as active merely because its card exists. Do not claim 24/7 staffed response, guaranteed security outcomes or autonomous work that has not been deployed and tested.

## Acceptance criteria

- Customer A cannot see Customer B's intelligence, Call Shield events/settings or number requests.
- Crew status is sourced from the three existing API responses, not invented sample values.
- Each card's action opens the corresponding existing page or assistant.
- An error from one status endpoint does not break the other cards.
- No Crew Directory interaction triggers a payment, phone purchase, provider mutation or production configuration change.

## Phase 2 — Crew Operations Engine

The Worker now provides tenant-scoped Crew task execution and an append-only event history.

### Executable read-only tasks
- Eli: customer guidance and workspace routing.
- Dex: 30-day call-performance aggregation and a concise Cloudflare Workers AI interpretation when the AI binding is available. Dex receives aggregate counts only, not transcripts or caller identities.
- Guardian: Call Shield configuration and 30-day screening/rejection summary. It does not block callers or change policy.
- Relay: phone-number request status summary. It does not buy, assign, or reroute numbers.

### Managed change requests
Customers can submit a change request from Mission Control. It enters `approval_required`. An administrator can approve it for **human fulfillment only** or reject it. Approval does not execute a live configuration change, purchase, billing operation, or security override.

### Persistence and controls
- `avr_crew_tasks` stores tenant-scoped task state and idempotency keys.
- `avr_crew_task_events` stores immutable task history; updates are blocked. Customer/task deletion can cascade event cleanup to honor account-retention and deletion workflows.
- Customer identity is resolved from the authenticated Clerk session via `customerFor`; no customer ID is accepted from the browser.
- Admin review uses `requireAdmin` and records an admin audit event.
- Read-only task types are hard-coded allowlists; arbitrary tool names or model-generated commands are never executed.
- The migration `cloudflare/migrations/20261205_crew_operations_engine.sql` must be applied to production D1 before the new Worker is activated.

### Production activation gate
Before merge/deploy: export a D1 backup, apply the additive migration to the verified production binding `avr-trust-lab` (UUID `6cf68b12-2aa8-4ed4-9f92-8a7824520d1a`), verify both tables and indexes, then merge/deploy. Do not apply to staging or the dev-agent ledger.

### Deployment verification — 2026-12-06
- PR #446 merged as `e5f8432405931f1d74d4d15048ef8400a0413cfe`; all PR checks including CodeQL passed.
- Production D1 migration applied after a full SQL export backup. Both Crew tables, three indexes and the immutable-event update trigger were verified on `avr-trust-lab`. The delete trigger was removed so account deletion can cascade.
- Worker `avr-platform-api` deployed version `e8db0bde-abf8-4516-8943-8e0a6226ce21` at 100% traffic.
- Cloudflare Pages production deployment `57ad36d2-fb3d-4f4d-8b85-ca27e133659b` for the merged commit was still queued at the last check. Do not claim the client/admin Crew interface is live until that deployment completes.
- No authenticated customer end-to-end task was submitted during deployment verification; perform one controlled smoke test after Pages completes.
