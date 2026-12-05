# Admin Command Center Action-to-API Route Audit (Static Source Review)

**Review date:** 2026-12-05  
**Scope:** `admin/index.html`, `admin/admin.js`, `admin/billing-catalog.html`, `admin/billing-catalog.js`, and `cloudflare/platform-worker.js` on `main`  
**Evidence level:** Static source inspection only. This is not an authenticated browser test or proof of production route execution.

## 1. Authentication and request boundary

- The main Admin Console calls the Worker through `https://api.star69ai.com`.
- The shared `api()` helper obtains a Clerk session token and sends it as a Bearer token.
- The Worker wraps `/api/admin/*` routes in `requireAdmin(req,env)` before the admin route handlers. This is the server-side authorization boundary; hiding a browser tab is not authorization.
- The public `/health` request used by the connections panel is unauthenticated and reports service/configuration indicators. It is not an end-to-end integration test.
- The separate Pricing Catalog page uses its own Clerk-backed request helper and the same Worker admin route namespace.

## 2. Main Admin Console tabs and route families

| Workspace | Existing tab/panel | Main UI data/action route(s) | Worker source route | Static review |
|---|---|---|---|---|
| Customer Operations | Customers | `GET/POST /api/admin/customers`; `PATCH /api/admin/customers/:customerId`; `GET/PUT /api/admin/customers/:customerId/workspace`; `GET/PUT /api/admin/customers/:customerId/call-shield` | Exact collection handlers and customer/workspace/shield matchers | Route patterns found behind admin guard |
| Customer Operations | Demo requests | `GET /api/admin/demo-requests`; `PATCH /api/admin/demo-requests/:requestId` | Collection handler and ID matcher | Route patterns found behind admin guard |
| Customer Operations | Support inbox | `GET /api/admin/support-tickets`; `PATCH /api/admin/support-tickets/:ticketId` | Collection handler and ID matcher | Route patterns found behind admin guard |
| Customer Operations | Upgrade requests | `GET /api/admin/addon-orders`; `PATCH /api/admin/addon-orders/:orderId` | Collection handler and ID matcher | Route patterns found behind admin guard |
| Receptionist Management | Agent changes | `GET /api/admin/agent-change-requests`; `PATCH /api/admin/agent-change-requests/:requestId` | Collection handler and ID matcher | Route patterns found behind admin guard |
| Receptionist Management | Phone orders | `GET /api/admin/phone-number-orders`; `PATCH /api/admin/phone-number-orders/:orderId` | Collection handler and UUID matcher | Route patterns found behind admin guard |
| Receptionist Management | Agents & numbers | `GET /api/admin/retell/resources`; `POST /api/admin/retell/sync`; `POST /api/admin/assignments`; `GET/POST /api/admin/agent-prompt-proposals`; proposal actions `/:proposalId/(test|approve|reject|rollback)`; `GET/PUT /api/admin/agents/:agentId/client-prompt` | Exact collection handlers and proposal/client-prompt matchers | Route patterns found behind admin guard; live provider effects require controlled testing |
| Quality & Compliance | Call activity | `GET /api/admin/calls` | Exact GET handler | Route found behind admin guard |
| Billing & Minute Vault | Billing events | `GET /api/admin/billing-events` | Exact GET handler | Route found behind admin guard |
| Billing & Minute Vault | Minute Vault (Flex wallets) | `GET /api/admin/payg-wallets` | Exact GET handler | Route found behind admin guard |
| Billing & Minute Vault | Setup payments | `GET /api/admin/setup-invoices` | Exact GET handler | Route found behind admin guard; read-only history |
| Quality & Compliance | Account lifecycle | `GET /api/admin/account-lifecycle`; `PATCH /api/admin/account-lifecycle/:requestId` | Collection handler and lifecycle status matcher | Route patterns found behind admin guard; destructive completion requires evidence/confirmation |
| Quality & Compliance | Security & traffic | `GET /api/admin/security/events?range=...` | Exact GET handler | Route found behind admin guard; Worker telemetry only |
| Founder Tools | Marketing outreach | `GET/POST /api/admin/marketing/prospects`; individual `POST /api/admin/marketing/send` (prospect ID in the request body) or `POST /api/admin/marketing/prospects/:prospectId/send` | Collection handlers and individual-send matcher | Route patterns found behind admin guard; sending email is an external side effect |
| Receptionist Management / Platform | Retell protection | `POST /api/admin/retell/billing-protection/sync` | Exact POST handler | Route found behind admin guard; modifies Retell phone-number webhook configuration |
| Founder Tools / Platform | Demo agent provisioning | `POST /api/admin/demo-agents/provision` | Exact POST handler | Route found behind admin guard; creates Retell resources |
| Command Center | Overview | `GET /api/admin/overview` plus counts from demo, support, agent-change and upgrade collections | Exact GET handler and collection handlers | Source route patterns found behind admin guard |

## 3. Separate Pricing Catalog page

`admin/billing-catalog.html` and `admin/billing-catalog.js` are a separate authenticated route linked from Billing & Minute Vault.

- `GET /api/admin/billing/catalog` loads catalog entries and gate state.
- `POST /api/admin/billing/catalog/:catalogKey/product` creates a draft Stripe product.
- `POST /api/admin/billing/catalog/:catalogKey/price` creates an inactive Stripe price.
- `POST /api/admin/billing/catalog/:catalogKey/activate` publishes an eligible catalog item.
- `POST /api/admin/billing/catalog/:catalogKey/deactivate` hides an item from new purchases.

The client page has explicit confirmations and displays Stripe test-mode/catalog-write/tax-treatment gates. Those controls and the server-side gate must be verified in a controlled test environment before production use.

## 4. Cross-cutting findings and risks to carry into implementation

1. **Server authorization:** The Worker has a central `requireAdmin` guard for the `/api/admin/*` namespace. Keep it in place; do not move authorization into front-end visibility logic.
2. **Provider side effects:** Retell sync, phone assignment, inbound protection sync, demo-agent provisioning, prompt approval/rollback, marketing email send, and Pricing Catalog writes can affect external services. These require clear impact text, confirmation where appropriate, audit evidence and controlled test coverage.
3. **Data presentation:** Calls, transcripts/summaries, customer contact details, support messages, security telemetry and prospect records are sensitive operational data. Preserve role checks and avoid adding them to overview cards or logs unnecessarily.
4. **Connection indicators:** `/health` reports reachability/configuration. It does not verify successful Stripe charges, PayPal payments, Retell calls, number routing, email delivery or a complete customer onboarding.
5. **Account deletion:** The UI and Worker deliberately require manual provider/data cleanup and evidence; do not introduce a one-click purge as part of the visual redesign.
6. **Marketing:** Keep individual-send review and confirmation; do not add bulk-send affordances.
7. **Onboarding:** Creating a pending workspace is intentionally separate from payment, agent setup, number purchase and activation.
8. **Navigation:** The redesign keeps every current data-tab panel and the standalone Pricing Catalog route. The Founder Tools group preserves Marketing outreach without misrepresenting it as a customer-facing workflow.

## 5. What this audit does not establish

- It does not prove that every route succeeds in production.
- It does not prove that every button or form is wired correctly in a real authenticated browser.
- It does not prove admin role separation, tenant isolation, Clerk session behavior, CSRF protections or audit logging are adequate in every workflow.
- It does not test Stripe/PayPal transactions, Resend delivery, Retell agent changes, phone-number purchase/assignment, inbound calls, call recording/transcript access or deletion fulfillment.
- It does not replace viewport, keyboard, screen-reader, WCAG 2.2 AA or visual-regression testing.

These remain explicit acceptance tasks. Do not call the Admin Console launch-ready based on this static source review.
