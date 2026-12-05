# Star69AI Knowledge Base

**Purpose:** One practical knowledge system for the founder/operator, current and future AI development assistants, Star69AI Crew members, and clients.

**Status:** Working operating standard. This documentation distinguishes intended behavior from verified behavior. It is not a substitute for an accepted customer agreement, legal advice, provider documentation or a production test.

## Start here

| Audience | Read first | Then |
|---|---|---|
| Founder / operator | [Founder Operations Playbook](FOUNDER_OPERATIONS_PLAYBOOK.md), [Admin Console Operations Manual](ADMIN_CONSOLE_OPERATIONS_MANUAL.md) | [Product Truth & Claims](PRODUCT_TRUTH_AND_CLAIMS.md), [QA & Release Checklist](QA_RELEASE_CHECKLIST.md) |
| AI assistants / developers | [AI Working Context](AI_ASSISTANT_CONTEXT.md) | [Product Truth & Claims](PRODUCT_TRUTH_AND_CLAIMS.md), [QA & Release Checklist](QA_RELEASE_CHECKLIST.md), [Project Handoff](../../project-context/PROJECT_HANDOFF.md) |
| Crew / implementation | [Client Service Standards](CLIENT_SERVICE_STANDARDS.md) | [Industry Agent Configuration & QA Playbooks](../INDUSTRY_AGENT_CONFIGURATION_PLAYBOOKS.md) |
| Clients | [Call Shield Client Guide](CALL_SHIELD_CLIENT_GUIDE.md), [Client Success Guide](../../learning-center/client-success.html) | Authenticated Mission Control → Knowledge Center |

## Authority and conflict resolution

1. The accepted customer order, signed service agreement, approved customer configuration and current account billing records govern that customer's service.
2. Production Worker behavior, D1 schema/migrations, deployed bindings and provider account configuration determine what is technically live.
3. Current source on approved main describes intended implementation, but source code alone does not prove deployment or end-to-end operation.
4. This knowledge base explains the operating standard and must be updated when the source of truth changes.
5. If sources disagree, stop and investigate. Do not silently choose the more convenient statement or make a customer-facing promise.

## Evidence labels

- **Verified in source:** Code, schema or configuration was inspected.
- **Configured in production:** The relevant production binding, setting or deployment was inspected.
- **Tested end to end:** The complete real workflow was executed and its outcome verified.
- **Not verified:** Credentials, test data, provider access or a live test are missing.
- **Planned:** A design or proposal exists but is not implemented.
- **Customer-specific:** Depends on the accepted order, approved configuration or enabled integration.

Never convert “verified in source” into “live” or “tested.”

## Call Shield references

- [Client Guide](CALL_SHIELD_CLIENT_GUIDE.md)
- [Administrator Operations Manual](CALL_SHIELD_ADMIN_MANUAL.md) — internal only; do not publish to customers.
- [Public Call Shield Learning Center](../../learning-center/call-shield.html)

## Admin Command Center design

- [Current UI Inventory](ADMIN_COMMAND_CENTER_CURRENT_UI_INVENTORY.md) — markup inventory and six-workspace mapping.
- [Action-to-API Route Audit](ADMIN_COMMAND_CENTER_ACTION_ROUTE_AUDIT.md) — static mapping of admin UI workflows to Cloudflare Worker route families, authorization boundary and remaining test limitations.\n\n- [Command Center UX & Operations Blueprint](COMMAND_CENTER_UX_OPERATIONS_BLUEPRINT.md) — founder-approved design, navigation, embedded help, evidence model, implementation phases and acceptance criteria. All agents must read this before changing the internal Admin Console.\n- [Admin Console Operations Manual](ADMIN_CONSOLE_OPERATIONS_MANUAL.md) — current procedures and control behavior.\n\n## Related standards

- [Official Brand Language Guide](../STAR69AI_BRAND_LANGUAGE_GUIDE.md)
- [Design, Readability & Content Standards](../STAR69AI_DESIGN_CONTENT_STANDARDS.md)
- [Industry Agent Configuration & QA Playbooks](../INDUSTRY_AGENT_CONFIGURATION_PLAYBOOKS.md)
- [Project Handoff](../../project-context/PROJECT_HANDOFF.md)
- [Master Development Directive](../../STAR69AI_MASTER_DEVELOPMENT_DIRECTIVE.md)

## Maintenance

Review these documents whenever pricing, plans, provider capabilities, billing behavior, legal terms, onboarding, production architecture or dashboard behavior changes. Never put secrets, private customer records, credentials or unredacted call content in this public repository.
