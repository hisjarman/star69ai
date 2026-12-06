# Star69AI Crew Operations

**Status:** Phase 1 implemented in the client portal; independent agent execution is not yet implemented.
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
