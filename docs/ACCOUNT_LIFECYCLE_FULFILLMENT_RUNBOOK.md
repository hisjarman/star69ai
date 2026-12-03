# Star69AI account cancellation and deletion fulfillment runbook

**Status:** Required operating procedure for account-deletion requests. This is an internal procedure, not customer-facing legal advice.

## Customer cancellation

1. Confirm the authenticated customer and linked workspace.
2. Use the client portal's **Cancel membership** control. The Worker schedules every active recurring Stripe subscription on the linked Stripe customer for cancellation at period end and verifies the provider response.
3. Confirm the returned paid-through dates and check the Stripe Dashboard for any subscription not included in the response.
4. Confirm recurring minute-bundle subscription records and recurring add-ons are also scheduled to stop. PayPal prepaid memberships do not auto-renew; an early termination/refund request requires separate review.
5. Do not delete the customer's account when they only requested subscription cancellation. Their account and history remain available.

## Account deletion request

A customer submission immediately changes the customer workspace to suspended, disables the new-model call control, and causes the inbound Retell webhook to reject calls for that customer. All recurring Stripe subscriptions on the linked Stripe customer are scheduled to end at period end. The request is recorded as `needs_review`.

**The request is not completed by this action.** Do not tell the customer their data has been erased until every applicable step below is finished.

### Fulfillment checklist

- [ ] Verify the request belongs to the signed-in customer and confirm the account owner/contact by an independent support verification step.
- [ ] Confirm every Stripe subscription for the linked Stripe customer is canceled or scheduled to cancel. Check Stripe directly for subscriptions not returned by the Worker; verify no future recurring add-on, bundle, or membership charge remains.
- [ ] Confirm pending Stripe Checkout sessions have been expired and incomplete subscriptions canceled. Review any pending PayPal setup/prepaid order and prevent a later capture from creating a paid entitlement after the deletion request.
- [ ] Review PayPal prepaid membership terms, pending orders/captures, refunds, and any early-termination request. Do not promise a refund unless approved and processed.
- [ ] Confirm new inbound calls are rejected. In Retell, inspect every assigned phone number and agent; disable or release routing and phone-number resources according to the customer's porting/retention request and provider rules.
- [ ] Revoke connected CRM, calendar, automation, OAuth, API-token, and other third-party authorizations. Remove stored credentials/tokens and customer-specific provider resources where supported.
- [ ] Review Resend recipient/audience records and call-summary email recipient settings. Remove or anonymize customer contact data where appropriate.
- [ ] In Stripe, remove the customer profile and saved payment methods where permitted after all subscriptions, invoices, refunds and disputes have been resolved; preserve only the minimum transaction evidence required for accounting or legal retention.
- [ ] Review D1 customer-linked data, including call records/transcripts/recording references, call intelligence, agent and number assignments, Minute Vault and ledger, support tickets, add-on and agent-change requests, integration requests, call-email settings, and customer profile fields. Delete or anonymize eligible personal data using a reviewed, customer-scoped procedure; do not use broad unqualified deletes.
- [ ] Review remote recordings and transcripts held by Retell or other providers. Delete them where supported and permitted, or document provider retention limits and deletion status.
- [ ] Identify records that must be retained for accounting, payment reconciliation, tax, chargebacks/disputes, security, fraud prevention, contractual evidence, or legal obligations. Retain only the minimum necessary, restrict access, and remove direct identifiers where legally and operationally appropriate.
- [ ] Review backup and log retention. Record when retained copies are expected to expire; do not claim immediate removal from immutable backups.
- [ ] After provider and data cleanup, delete the customer's Clerk user identity and revoke remaining sessions. Confirm the identity can no longer authenticate.
- [ ] The admin completion action attempts to send the customer a final confirmation email. Verify the response indicates delivery; if it does not, send the confirmation manually and record the delivery method. Describe any narrowly retained data/categories and retention reasons.
- [ ] In the admin **Account lifecycle** tab, set the request to **Completed — verified** only after all applicable steps are complete. The admin action requires an explicit confirmation and at least 40 characters of fulfillment evidence. This final action anonymizes the D1 customer profile and scrubs the request email, Clerk ID and Stripe provider identifiers from the lifecycle request; the lifecycle record remains as a minimal audit tombstone.

## Evidence and audit

The administrator completion field should summarize what was actually completed, including Stripe cancellation verification, phone/agent release, third-party authorization cleanup, D1 deletion/anonymization, retained-record rationale, backup limitations, Clerk deletion, and final customer notification. Do not put passwords, API keys, payment-card data, or full caller transcripts in the evidence note.

If any provider action, deletion, retention decision, or identity cleanup cannot be verified, leave the request in **Needs review** or **Processing** and explain the blocker to the customer. Never mark a request complete merely because the request row was created or calls were paused.

## Important distinctions

- Canceling a recurring membership is not account deletion.
- Disabling inbound calls is not account deletion.
- A Stripe cancellation scheduled for period end prevents future renewals but does not necessarily end the already-paid service period.
- A data export is limited to data currently available in Star69AI D1 and is not proof that every provider-held copy has been exported.
- The lifecycle queue is an audit and workflow tracker. It does not itself erase D1 records, Retell data, Resend data, connected-app data, Clerk identities, or backups.
