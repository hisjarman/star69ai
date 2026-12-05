# Star69AI Admin Console Operations Manual

**Audience:** Founder/operator and explicitly authorized Star69AI administrators.  
**Source reviewed:** `admin/index.html`, `admin/admin.js`, `admin/billing-catalog.html`, `admin/billing-catalog.js`, the current project handoff, Founder Operations Playbook, Account Lifecycle Fulfillment Runbook, Security Monitoring Runbook and Call Shield Administrator Manual.  
**Review date:** 2026-12-05.  
**Scope:** Every section and operator control present in the current Admin Console source on `main`.  
**Important:** This manual describes observed source behavior. It does not certify that every control has passed an authenticated production browser test or that every provider workflow is enabled.

## 1. Operating rules

Star69AI is a managed receptionist service. Admin operators manage the service on behalf of customers; customers should not be asked to manage provider credentials, prompts or telephony infrastructure.

### Evidence labels

- **Read-only:** the console retrieves information but does not change it.
- **Workspace change:** changes Star69AI customer/workspace records.
- **Provider action:** changes Retell, Stripe, PayPal or another provider.
- **Customer-visible:** sends or displays a message/status to a customer.
- **High impact:** can change live call handling, service access, billing eligibility, customer data or a public demo.

A button being visible is not proof that its action has been tested. After each change, verify the returned status, refresh the relevant tab and inspect the affected customer/provider record where applicable.

### Non-negotiable safeguards

1. Verify the customer identity, business name and workspace before acting. Never rely on a matching business name alone.
2. Use the least destructive action. Prefer review, draft and pending states until approvals are complete.
3. Never enter passwords, API keys, payment-card data, caller transcripts or other secrets in notes, prompts, support replies or email drafts.
4. Never invent business facts, operating hours, prices, availability, appointment confirmations, emergency response or transfer destinations.
5. Never expose one customer's records to another customer.
6. Do not create live charges, refunds, subscriptions, provider purchases, phone-number purchases/releases, or live agent changes without explicit founder authorization and a verified procedure.
7. A browser success message is not proof of payment. Confirm provider status and the matching Star69AI record.
8. A source test, green GitHub workflow or successful deployment is not an end-to-end customer acceptance test.
9. Keep call recordings, transcripts and content-based analysis disabled unless the separate customer authorization, caller notice, provider settings, retention and deletion controls have been approved and tested.
10. If the console, provider, D1 record and customer order disagree, stop and investigate. Do not “fix” a discrepancy by guessing.

## 2. Sign in and orient yourself

### Administrator sign-in

1. Open the private Admin Console at `https://star69ai.com/admin/` (or the current approved admin URL).
2. Select **Sign in securely**.
3. Authenticate with the authorized administrator identity through Clerk.
4. Wait for the session indicator to show the signed-in state.
5. If it remains on “Checking session,” wait briefly and use the visible reload/retry path. If authentication still does not complete, stop; do not try to bypass the authorization check.
6. The server checks administrator authorization for protected API requests. Hiding a tab or button is not a security boundary.

### Dashboard overview

The top-level metrics show customer workspaces, active customers, active subscriptions, current-month call minutes, open support requests and pending upgrade requests.

- Select **Refresh all** to refresh the overview and customer list.
- Select **Check connections** to request the platform health endpoint and display whether the API and provider credentials/bindings appear configured.
- A green provider row means the health endpoint detected a configured credential/binding. It does **not** prove a successful payment, valid webhook, successful Retell call, or end-to-end provider operation.
- **Copy URL** copies the displayed Retell webhook endpoint. Use it only when configuring the matching Retell webhook in the provider dashboard. Do not change webhook event subscriptions casually; the page's note describes the events expected by the current integration.
- The inbound protection endpoint shown in this panel is used by the Retell pre-answer webhook. Do not remove or replace it without a reviewed routing change and live-call tests.

Each tab loads its own data when opened. Use that tab's refresh button after making a change; **Refresh all** does not refresh every queue or provider resource.

## 3. Customers

### Create a pending workspace

Use this only after a prospect has been qualified and the founder/operator has approved creating a customer workspace.

1. Open **Customers**.
2. In **Customer accounts**, enter:
   - Business name.
   - Business email. This must match the email the customer will verify and use with Clerk.
   - Contact name and phone, if known.
   - Clerk user ID only if you have verified it belongs to the same email. It is optional.
   - Admin notes containing only non-sensitive operational context.
3. Select **Create pending workspace**.
4. Record the returned customer ID in the internal onboarding record.
5. Refresh the customer list and confirm the new workspace appears as pending.

**What this does:** creates a pending workspace only. It does not invite/create a Clerk user, select a paid plan, collect payment, create a Retell agent, buy/assign a number, activate routing or start a subscription. The workspace links when the customer signs in with the same verified email.

**If it fails:** check for an existing workspace or an email/identity conflict. Do not create a second workspace using a variation of the customer's email. Resolve the original identity/workspace linkage first.

### Find and filter customers

- Use the search field for business, email, contact, phone or customer ID.
- Use the status and plan filters to narrow the list.
- Change page size and use **Previous / Next** to navigate.
- **Export filtered CSV** exports the currently filtered customer list. Store exports securely, share only with authorized personnel and delete working copies when no longer required.
- Refresh after a change to confirm the saved state.

### Change account status

Each customer row has an account-status selector and **Save** action.

1. Open the correct customer row.
2. Select the intended status: pending, active, suspended or closed.
3. Select **Save**.
4. Refresh and confirm the resulting status.

Status changes can affect customer access and/or call eligibility. Before suspending or closing an account, record the reason, check current service obligations and notify the customer when appropriate. Do not use “closed” as a substitute for a completed account-deletion workflow. Do not set a pending account to active merely to make it appear onboarded; verify identity, commercial approval, payment, agent, phone routing and launch approval first.

### Change plan/allowance

The row's plan selector and **Set plan** action sends a plan/allowance update to the Star69AI Worker. The UI explicitly states this does **not** create or change a Stripe subscription.

- Use only when correcting an approved internal allowance mapping and after checking the accepted order and billing records.
- Do not use it to sell a different membership, alter a Stripe subscription, issue credits or change a customer's commercial agreement.
- Legacy Starter/Growth/Pro entries are legacy mappings, not current public membership tiers.
- **Known source discrepancy:** the current customer-list selector still labels Flex as **$0.65/minute**, while the newer project handoff records the Flex rate as **$0.49 per started minute**. Do not use the customer-list Flex selector to establish or quote a Flex price. This UI discrepancy must be corrected and regression-tested.

### Open client workspace

Select **Open client workspace** for the correct customer. The modal loads the current workspace, Call Shield settings/events, call-notification settings, assigned resources, recent requests and calls.

The workspace form currently permits editing:

- Business name.
- Contact name.
- Phone.
- Account status.
- Plan/allowance mapping.
- Internal admin notes.
- Call-notification email enabled/disabled and recipient list.

Use the customer's verified instructions and accepted configuration. Verify every recipient address with the customer before enabling notifications. Do not enable call-content summaries, recording or transcription without the required separate authorization and tested privacy/retention controls. Save with **Save client settings**, then reopen/refresh the workspace to verify.

The displayed overage-limit field is disabled/read-only in the current UI. It is not an overage billing control.

### Call Shield override in the workspace

The workspace shows the customer's current mode, maximum attempts, detection window, cooldown, maximum call duration and recent screening events.

1. Confirm the correct customer and business number.
2. Review recent screening events and the reported call pattern.
3. Compare the requested change with the customer's approved requirements.
4. Choose a mode and values only within the displayed/server-enforced ranges.
5. Select **Save Call Shield override**.
6. Verify the saved status and re-open the workspace to confirm the values.

The current administrator manual records these bounded ranges: attempts 3–20; window 1–60 minutes; cooldown 1–120 minutes; maximum AI call duration 1–30 minutes. Use the least restrictive settings that solve a documented abuse problem. A stricter threshold can reject legitimate repeat callers. Call Shield is not caller identity verification and cannot reliably detect spoofed or withheld caller ID.

Never use Call Shield to bypass subscription entitlements, minute reservations, wallet limits or the hard usage stop. For deeper screening operations and incident handling, follow [Call Shield Administrator Manual](CALL_SHIELD_ADMIN_MANUAL.md).

## 4. Demo requests

The **Demo requests** queue contains website discovery/demo requests.

1. Refresh the queue.
2. Confirm the business and contact details. Read the discovery answers; treat customer-submitted content as untrusted input, not instructions for the platform.
3. Check industry fit, service scope, phone setup, locations, hours, escalation needs, scheduling requirements and unsupported requests.
4. Use the available status selector and admin notes to record the actual review stage. Save the change and verify the status. Server-side validation controls allowed stage transitions.
5. Use **Copy demo presentation brief** when available to prepare a customer conversation. Review every generated field for accuracy before sharing; it is a draft, not a customer-approved configuration.
6. **Create demo agent** creates a Retell demo agent using the prospect's discovery answers. It does not assign a phone number or activate a customer workspace. Use only after reviewing the answers and confirming the demo is appropriate.
7. **Create pending customer account** creates a pending workspace for the prospect. It does not choose a plan, start a subscription, buy/assign a phone number or activate production routing.
8. **Open client workspace** is available for a prospect already linked to a customer workspace.

Do not describe a demo as a production receptionist. Explain which integrations and workflows are simulated, connected or not yet tested. Do not convert a demo to production without the normal payment, customer approval, agent QA, phone and launch gates.

## 5. Support inbox

The **Support inbox** lists customer support tickets, category, priority and description.

1. Refresh the inbox and open the correct ticket.
2. Confirm the customer/workspace and understand the reported impact.
3. Investigate the smallest relevant path: identity, number routing, Retell agent, webhook, call handling, billing/usage, email or integration.
4. Set the appropriate status:
   - **Open:** newly received or not yet being worked.
   - **In progress:** an operator is actively investigating.
   - **Waiting on customer:** a specific customer response is required.
   - **Resolved:** the issue has been corrected and verified.
   - **Closed:** no further work is required and the customer has been updated.
5. Enter a concise reply in **Support reply**. This reply is visible to the client. Include what is known, what is not yet known, the next action and a realistic update expectation.
6. Select **Save & reply** and verify the saved status/reply.

Never claim service is restored until the relevant path has been tested. Do not paste secrets, payment data or full caller transcripts into replies. If the issue involves a security incident, privacy request, payment dispute or possible cross-tenant exposure, escalate immediately.

## 6. Upgrade requests

The **Upgrade requests** queue contains customer add-on/upgrade requests.

1. Refresh the queue.
2. Verify the customer, requested add-on, billing type and customer note.
3. Check whether the requested capability is implemented, supported, available for that customer and approved for sale.
4. Set status to **Requested**, **In progress**, **Active**, **Declined** or **Cancelled** as appropriate.
5. Add an accurate customer-facing note in the note field; do not treat it as a hidden internal-only note.
6. Select **Save** and verify the result.

Set **Active** only after the commercial terms, customer authorization, provider setup, any required payment and functional test are complete. This queue action updates request status; do not assume it creates a Stripe price, charges a customer, provisions a provider service or enables a feature. If the add-on is not approved/available, keep it in review or decline it with a clear explanation.

## 7. Agent change requests

The **Agent changes** queue contains requests to alter a customer's receptionist configuration.

1. Review the request title/type, details, priority, linked agent and submitted business details.
2. Open **View submitted business details** and verify that the requested change is consistent with the customer's approved facts and order.
3. Select a status:
   - **Reviewing**
   - **Quote ready**
   - **Approved**
   - **In progress**
   - **Completed**
   - **Declined**
4. Enter a customer-visible quote only when pricing and scope have been approved. State any third-party pass-through cost, Star69AI fee, one-time charge, revised recurring total and assumptions. Do not invent costs.
5. Put internal coordination notes in **Internal note**, not in the customer quote.
6. Select **Save & update client**. The customer can see the status and quote in their portal.

“Approved” here is a request status, not permission to bypass founder approval, billing authorization, testing or customer acceptance. Do not publish a live prompt or make a provider change simply because a request status changed.

## 8. Phone orders

The **Phone orders** queue tracks customer requests for a phone number. Number purchases are manual through Retell; this panel does not buy the number automatically.

### Review and quote

1. Confirm the customer and their requested country code, number type, area code, number preference and note.
2. Verify actual provider availability and country/number eligibility in Retell.
3. Obtain the provider's actual monthly cost and calculate the approved Star69AI customer price under the current pricing policy.
4. Enter provider monthly cost and Star69AI monthly price in cents, not dollars. Example: $2.50 is 250 cents.
5. Never guess a provider number ID. The provider ID field is read-only and should reflect verified provider data.
6. Send a written quote through the approved customer communication channel and obtain explicit acceptance before purchasing.

### Fulfill after approval

1. Purchase the accepted number manually in Retell using the authorized provider account.
2. Enter the exact purchased phone number and verified assigned Retell agent ID.
3. Confirm rental billing is arranged only after checking the actual billing arrangement.
4. Complete the inbound test from an external phone and verify it reaches the correct customer's approved agent.
5. Mark **Inbound test passed** only after the test actually succeeds.
6. Save the correct order status, customer-visible update and provider/cost details.

**Important status behavior:** saving an order as `assignment_pending` or `active` first calls the assignment API. That can bind the selected number and agent to the customer and update Retell's number routing. Do not choose either status until the assignment is intentional and verified. Mark active only after written approval, provider purchase, correct tenant assignment, billing arrangement and successful inbound test.

Never purchase, port, release or reassign a number without explicit founder authorization. If a provider purchase succeeds but the Star69AI save fails, do not buy a second number; reconcile the existing provider resource first.

## 9. Agents & numbers (Retell resources)

### Sync Retell account

Select **Sync Retell account** to retrieve the Retell agents and phone numbers available to the connected provider account and refresh the console lists.

- Sync is not a purchase or assignment.
- Confirm each resource's identity and current customer assignment.
- If a resource is missing, investigate provider account, permissions and sync errors rather than creating a duplicate.

### Create six public demo agents

**Create six public demo agents** creates Retell agents/LLMs for Pest Control, Locksmith, Appliance Repair, Towing & Roadside, Moving and Junk Removal, and activates the matching public demo profiles.

- A confirmation dialog describes the side effects.
- It does not buy numbers, create customer accounts or activate customer production routing.
- Use only when the demo-agent rollout is intentionally approved.
- Review the returned created/already-existing/failed counts. Retry only after checking which agents already exist; avoid duplicate provisioning.

### Sync hard usage protection

**Sync hard usage protection on assigned numbers** applies the inbound pre-answer usage-protection webhook to assigned Retell numbers.

1. Use after confirming the current Worker endpoint, correct Retell account and intended assigned-number inventory.
2. Select the control once and wait for the result.
3. Confirm the enabled count equals the expected number of assigned numbers.
4. Investigate every failure in Retell before relying on the protection.

This action changes provider phone-number webhook configuration. Do not use it as a generic “repair” button without checking the expected endpoint and deployed Worker. A successful sync response does not replace real inbound call and usage-limit tests.

### Assign a number and agent to a customer

1. Refresh Retell resources first.
2. Select the exact customer workspace.
3. Select the intended agent and phone number. “No agent” / “No number” are available choices; do not accidentally clear a valid assignment.
4. Confirm that the agent belongs to that customer and the number is authorized for that customer.
5. Select **Save assignment & update Retell number**.
6. Verify the assignment in the console and Retell, then make an approved controlled inbound test.

The API updates Star69AI assignment data and, when a number is selected, the Retell inbound/outbound agent binding. This is a high-impact live routing action. Never assign a shared demo number to a paying customer's workspace or cross-assign another customer's number.

### AI prompt optimization workbench

The workbench uses a call-analysis opportunity to draft a proposed prompt change.

1. Refresh proposals and load the Retell resources.
2. Select the agent and a call analysis belonging to that same agent.
3. Select **Generate controlled prompt draft**.
4. Review the complete proposed prompt against the customer's approved business facts, exclusions, escalation rules and safety boundaries.
5. Select **Save edits & run tests**. This runs offline scenario simulations; it is not a live call and does not prove real-world behavior.
6. Inspect every test result. Any failed or ambiguous critical scenario blocks publication.
7. Only a proposal with status **tested** and test status **passed** enables **Approve & publish**.
8. Obtain required customer/founder approval before selecting **Approve & publish**. It creates/publishes a new Retell agent version and changes live receptionist behavior.
9. Verify the published version and run a controlled real call. Record the test result.
10. If a published change causes a regression, select **Rollback to previous prompt** only after confirming the affected agent and obtaining required authorization. Rollback publishes a new Retell version restoring the prior prompt; it is not a deletion of history.
11. Use **Reject** for a proposal that should not proceed.

**Known source defect:** the per-agent **Open optimization workbench** button currently has a mismatched data attribute in its click handler. It may not open the intended agent/proposal. Do not rely on that shortcut until corrected. Use the workbench's agent and analysis selectors directly. Do not use a prompt-publishing control as a substitute for the tested proposal workflow.

Never include Star69AI master instructions, API keys, credentials, webhook URLs or private integration secrets in a customer prompt. Publish only customer-specific, approved business instructions.

## 10. All calls

The **All calls** tab is a cross-customer, read-only operational view.

- Refresh to load recent call records.
- Review date/time, customer, caller number, call status, rounded-up minutes and any available summary.
- Use it to triage missing calls, unexpected status, short calls and usage discrepancies.
- A missing summary does not necessarily mean a call failed. Current privacy controls minimize call content; recordings/transcripts and content analysis are not available by default.
- Do not copy caller details into general notes or share one customer's call information with another.
- For a disputed call, use the authorized customer-specific support process and the provider's event IDs; do not infer billing from a display estimate alone.

## 11. Billing events

The **Billing events** tab is a read-only view of Stripe webhook events received by the platform.

- Refresh to load events.
- Compare date, customer, event type and event ID with the Stripe Dashboard and the customer's Star69AI billing record.
- Use event IDs to investigate duplicates, missing webhooks or out-of-order events.
- An event appearing here is not proof that the customer has the correct entitlement or that the invoice is fully reconciled.
- If the queue is empty, verify webhook endpoint configuration, provider delivery attempts, signatures and Worker logs. Do not create a manual event or edit a ledger row to make the display look correct.

The tab does not provide controls to create subscriptions, issue refunds, cancel invoices or manually credit minutes.

## 12. Flex prepaid wallets

The **Flex wallets** tab is read-only.

- Refresh to view wallet balances and payment activity.
- Review the ingress gate indicator before investigating a Flex call issue.
- The current intended Flex charging rule in the project handoff is **$0.49 per started minute, prepaid only**, with no postpaid billing. Confirm the deployed Worker and approved customer terms before quoting or changing any customer's arrangement.
- PayPal top-ups are customer initiated and must be verified server-side before wallet credit appears.
- Call usage is debited after completed calls. Compare the wallet ledger and provider call events when investigating a discrepancy.
- Do not manually edit balances or ledger rows. Never enable an ingress gate, change rates or create a top-up from this read-only panel.

If the gate is disabled or wallet state is unclear, stop new Flex activation and escalate for a controlled production review. A displayed balance alone is not proof that the pre-answer call gate works.

## 13. Setup payments

The **Setup payments** tab is read-only and displays SIMIAPP CLOUD setup-payment eligibility/status plus historical manual invoice records.

- Refresh to load current status.
- For monthly onboarding, the approved setup amount is $69 one time and payment is confirmed through verified PayPal checkout.
- Six- and twelve-month prepaid memberships, if/when those offers are approved and available, waive the setup fee. Confirm the customer's accepted offer and current checkout state.
- Never mark a payment paid based on a screenshot, email claim or browser success page. Confirm PayPal capture and the matching server-side Star69AI record.
- The console intentionally does not create new setup invoices or manually mark setup payments sent/paid. Do not recreate old manual invoice workflows.

## 14. Account lifecycle

This tab handles customer cancellation/deletion requests. These are distinct processes.

### Membership cancellation

Cancellation of a recurring membership is not account deletion. Follow the client portal cancellation process and verify every active Stripe subscription directly in Stripe. Confirm the paid-through date and check recurring add-ons/bundles. Do not delete the customer workspace just because a membership was cancelled.

### Account deletion request

A deletion request can immediately suspend the workspace, stop new inbound calls and schedule recurring Stripe subscriptions to end. That is only the start of fulfillment.

1. Refresh the request queue and confirm the customer/request identity.
2. Set **Processing** while working or **Needs review** when any step is blocked or unclear.
3. Follow every step in [Account Lifecycle Fulfillment Runbook](../ACCOUNT_LIFECYCLE_FULFILLMENT_RUNBOOK.md): verify identity; reconcile Stripe/PayPal; stop future payments; disable/release Retell agents/numbers as authorized; revoke integrations/tokens; review Resend data; review and delete/anonymize eligible D1 data; review provider-held recordings/transcripts; retain only legally/operationally required records; review backups/logs; delete the Clerk identity; and send final customer notice.
4. Record factual fulfillment evidence in the evidence field. Do not include credentials, payment-card details or transcripts.
5. Only after every applicable step is actually complete, select **Completed — verified**, enter at least 40 characters of evidence and confirm the explicit deletion prompt.
6. If the final notice email was not sent, the console reports that. Send the notice manually using the verified customer contact and record delivery.

Do not mark a request complete merely because calls were paused, subscriptions were scheduled to cancel or the row was updated. The lifecycle queue is a tracker; it does not itself erase all provider data or immutable backups.

## 15. Security & traffic

The **Security & traffic** tab is monitoring-only.

- Select **Last 24 hours** or **Last 7 days**.
- Select **Refresh events**.
- Review total events, high-severity events, authentication rejections, Turnstile failures, event categories, country/network summaries and recent event details.
- The current telemetry is application-level Worker security data for classified rejected requests. It is not a complete Cloudflare edge firewall/WAF event feed.
- A quiet panel does not mean there was no bot traffic; requests blocked before reaching the Worker may not be visible.
- Do not block a country, ASN, provider or network based only on a count or one event. Verify context, customer impact and required provider exceptions.
- This panel does not create, activate or disable Cloudflare WAF/firewall rules. Use the separate approved Cloudflare security procedure for any future edge enforcement.

## 16. Marketing outreach

The **Marketing outreach** tab manages manually reviewed, one-to-one business prospect email outreach.

### Add a prospect

1. Confirm that the business is a legitimate, relevant prospect and the contact details are accurate.
2. Enter business name, email, contact name, phone, industry and verified business context.
3. Keep notes factual and non-sensitive. Do not put scraped personal details, passwords or private customer data into the record.
4. Select **Add prospect** and refresh the prospect list.

### Compose and send an email

1. Select an eligible prospect from the list.
2. Review the business research/context preview. Treat it as unverified until checked against reliable public business information.
3. Draft a truthful, relevant subject and message. Identify Star69AI accurately and include the required sender identity and unsubscribe mechanism from the approved template.
4. Select **Review initial email**.
5. Inspect the exact recipient, subject and full body in the confirmation panel.
6. If anything is wrong, select **Cancel** and edit the draft.
7. Only when the recipient and content are correct and outreach is authorized, select **Confirm and send email**.
8. Verify the send result and prospect status/history.

The workflow is email-only; it is not an SMS or outbound AI-call campaign. The source implements suppression for non-active prospects, a seven-day follow-up interval and a daily send cap. Respect unsubscribe/opt-out requests immediately and do not try to bypass suppression by creating duplicate prospect records. A send result does not prove inbox delivery or a response.

## 17. Pricing catalog (separate linked admin page)

The **Pricing catalog ↗** link opens a separate administrator-only Stripe catalog tool.

It can display catalog items and their current gates, and its source defines these actions:

- **Create draft Stripe product:** creates a draft/inactive Stripe product (the page describes test mode). It does not publish the item.
- **Create inactive Stripe price:** creates an inactive price for the entered USD amount and selected tax behavior. Verify the approved amount and tax treatment before proceeding.
- **Activate customer catalog item:** publishes the item to eligible customer checkout. This is a high-impact commercial action.
- **Hide from customer catalog:** hides an item from new purchases. It does not cancel existing subscriptions.

Before using any catalog action, confirm the correct Stripe account/mode, approved commercial price, product/price IDs, D1 catalog state, checkout launch approval and customer-facing disclosures. Do not assume that the UI's test-mode wording proves which Stripe account or environment is currently connected. Do not activate draft prepaid offers or optional add-ons without separate founder approval and end-to-end tests. Hiding a price is not a refund or subscription cancellation.

The current documented commercial baseline is $99/month with 200 included minutes, $69 one-time monthly setup, and the six approved minute bundles: 50/$24.50, 100/$45, 300/$110, 600/$160, 1,200/$250 and 2,500/$475. The catalog page's current live state and customer checkout acceptance must be checked independently before any customer quote or sale. The six- and twelve-month prepaid options remain separate approval/gating items. Do not display taxes as an added checkout line contrary to the founder's current product direction; tax obligations still require appropriate business/legal review.

## 18. Tasks not performed by this console

Do not search for or improvise a control for tasks the current console does not provide. The following require a separate approved provider or engineering procedure:

- Creating, cancelling or changing Stripe subscriptions; issuing refunds; handling disputes; reconciling a charge; changing live provider prices.
- Creating or capturing PayPal orders manually; refunding PayPal payments.
- Buying, porting, releasing or transferring a phone number (the phone-order panel records fulfillment; purchase is manual in Retell).
- Deleting a Clerk identity or erasing all provider/D1/backup data with one click.
- Changing Cloudflare DNS, Worker secrets/bindings, D1 migrations, WAF rules or deployment configuration.
- Enabling call recording, transcription, SMS, outbound AI calls or content-based call intelligence.
- Manually editing Minute Vault, Flex wallet balances or financial ledger entries.
- Promising appointments, dispatches, refunds, quotes or emergency response on behalf of a customer.

Use the relevant provider dashboard/runbook and obtain explicit founder authorization before any customer-impacting or irreversible action.

## 19. Daily, weekly and monthly operating rhythm

### Daily

- Check platform/API health and connection status.
- Review new demo requests and qualify them.
- Review open/high-priority support tickets.
- Review pending phone orders, agent changes and upgrade requests.
- Review payment exceptions and any unexpected call failures.
- Check pending deletion requests and security events.
- Confirm every customer-visible update is accurate and has an owner/next action.

### Weekly

- Review prospects and demo follow-ups.
- Review onboarding blockers, provisioning failures and inbound-call failures.
- Review support aging, usage limits, billing/webhook exceptions and provider sync errors.
- Review customer configuration changes and any published prompt versions.
- Check that no unapproved optional capability has been enabled.

### Monthly

- Reconcile Stripe/PayPal events, subscriptions, minute purchases, Minute Vault and Flex wallet ledger against provider records.
- Review customer health and support trends using verified data.
- Review actual Retell/telephony provider costs against bundle and Flex pricing.
- Review provider access, administrator access and unresolved security events.
- Review this manual against current source, production configuration and customer terms.

## 20. Troubleshooting and escalation

- **Sign-in loops / 401:** confirm Clerk session, administrator email authorization and Worker configuration. Do not bypass server authorization.
- **Health endpoint works but a provider task fails:** credential presence is not provider acceptance. Check the specific provider response, account mode, webhook and resource IDs.
- **Tab fails to load:** refresh once, record the error and affected tab, then check Worker/API status and relevant logs. Do not repeatedly submit a write action.
- **Duplicate workspace/order/agent:** stop; inspect the existing record and provider resource before retrying.
- **Phone routes to the wrong agent:** suspend the affected activation path, verify customer/agent/number mapping in Star69AI and Retell, correct only with authorization, then run a real inbound test.
- **Unexpected call rejection:** check account status, membership entitlement, Minute Vault/Flex balance, reservation, Call Shield settings and inbound webhook configuration.
- **Usage/billing mismatch:** preserve event IDs and ledger references; compare Worker calculations with provider call duration and verified payment events. Never hand-edit balances to conceal a mismatch.
- **Deletion cannot be fully verified:** keep the request in Needs review/Processing and tell the customer what remains outstanding.
- **Possible tenant exposure, credential leak, payment compromise or data loss:** stop the affected workflow and escalate immediately to the founder/platform operator.

For every incident record the affected workspace, time window, impact, observed evidence, safe mitigation, customer communication, owner and next update. Do not include secrets or unnecessary caller content.

## 21. Current source limitations and items requiring correction

These are deliberately recorded so operators do not mistake an imperfect control for a supported workflow:

1. The customer-list plan selector still displays the old Flex rate of $0.65/minute while the newer handoff specifies $0.49 per started minute. Do not use that selector for Flex price configuration or customer quotes.
2. The per-agent **Open optimization workbench** shortcut uses a mismatched data attribute in its current click handler. Use the workbench's selectors directly; the shortcut needs a code fix and regression test.
3. The console's health check indicates API/credential presence, not successful end-to-end payment, phone provisioning or live call operation.
4. Setup payments, Flex wallets, Stripe billing events, all calls and security telemetry are read-only views in this UI.
5. Security & traffic is Worker telemetry, not a Cloudflare WAF control panel.
6. The phone-order panel records manual provider fulfillment; it does not purchase numbers.
7. No one-click operation completes a full customer deletion across Stripe, PayPal, Retell, Resend, D1, Clerk and backups.
8. Current repository documentation records authenticated production browser walkthroughs, responsive QA and complete customer payment/phone/call acceptance as outstanding gates at the time of this review. Do not claim those gates passed unless fresh evidence is recorded.
9. A read-only production D1 snapshot on 2026-12-05 showed the monthly membership and six minute bundles as active/public with Stripe product/price IDs, while the README still describes customer checkout as closed pending acceptance. The launch-approval secret binding exists but its value is not readable through the settings inspection. Treat the actual checkout-open state as unresolved until a safe, authenticated end-to-end test confirms it; do not infer checkout availability from catalog status alone.

## 22. Change control and manual maintenance

When the Admin Console gains, removes or changes a tab, field, status, provider action or permission:

1. Inspect the actual frontend, Worker route and D1/provider behavior.
2. Update this manual and the relevant feature runbook in the same change.
3. Add source-contract tests for the UI/API contract and tests for authorization, tenant isolation, validation, retries and failure behavior.
4. Record which actions are read-only, workspace writes, customer-visible and provider-impacting.
5. Run browser tests at 360px, 768px and 1280px where applicable.
6. Record provider and production checks separately from source-level tests.
7. Update `project-context/PROJECT_HANDOFF.md` with the date, branch/PR, verified changes and remaining checks.

**Operator rule:** If a control's behavior is not described here or the current UI differs from this manual, stop and ask for a source-backed procedure before using it.


## Command Center navigation and in-console help — 2026-12-05

The Admin Console now presents its existing tabs through grouped Command Center workspaces. This is a navigation and presentation change; it does not change the underlying Worker routes, permissions or business operations.

- **Customer Operations:** Customers, Demo requests, Support inbox and Upgrade requests.
- **Receptionist Management:** Agent changes, Phone orders and Agents & numbers.
- **Billing & Minute Vault:** Billing events, Minute Vault (the existing Flex wallet view), Setup payments and Pricing catalog.
- **Quality & Compliance:** Call activity, Account lifecycle and Security & traffic.
- **Platform & Integrations:** shortcut to Platform connections and integration guidance.
- **Founder Tools:** Marketing outreach.
- **Command Center:** returns to the overview. **Help & Procedures** opens the in-console quick guide.

### Help & Procedures

Use the Help & Procedures entry in the workspace navigation. The in-console guide includes a daily operating review, customer onboarding sequence, receptionist/number-change precautions, billing and Minute Vault checks, quality/compliance reminders, and a link to this complete manual. The “Today's operating priorities” shortcuts are navigation aids, not a persisted task system and not proof that work has been completed.

### Evidence interpretation

The Platform connections area checks API reachability and configured provider credentials. A positive credential/configuration indicator does **not** prove a successful payment, Retell call, number assignment or complete customer onboarding. Verify those workflows independently and record the actual outcome. Do not represent a build, preview, configuration check or green status indicator as end-to-end acceptance.

The navigation redesign preserves the existing 14 data-tab panels and the separate Pricing Catalog page. If a workspace label or tab changes later, update this manual and the Command Center blueprint together.


For the static source map of Admin Console tabs, action routes, Worker authorization boundary and known testing limitations, see [Admin Command Center Action-to-API Route Audit](ADMIN_COMMAND_CENTER_ACTION_ROUTE_AUDIT.md).
