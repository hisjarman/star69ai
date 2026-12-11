# Star69AI Product Truth & Claims Register

**Audience:** Founder, sales, marketing, support, AI assistants and developers.  
**Review date:** 2026-12-11.
**Rule:** A marketing statement must never be stronger than verified product behavior and the customer's accepted order.

## 1. Positioning

Approved core statement:

> Star69AI is a managed AI receptionist service. We configure, customize, test and maintain the receptionist around each customer's business so the owner does not have to build or operate another software platform.

Avoid absolute claims such as “guaranteed leads,” “guaranteed bookings,” “revenue recovery” or “never miss a call.”

## 2. Published plan baseline

| Plan | Monthly price | Included AI voice minutes | Approximate rate |
|---|---:|---:|---:|
| Apollo · Launch | $69 | 200 | $0.345/min |
| Solaris · Growth | $99 | 400 | $0.2475/min |
| Atlas · Scale | $269 | 1,000 | $0.2690/min |
| Olympus · Enterprise | $369 | 2,000 | $0.1845/min |

`pricing.html` is the public price reference. Apollo and Solaris provide their defined core managed-receptionist scope; optional premium features, additional integrations/workflows and bespoke/custom development beyond each tier allowance are separately scoped and quoted. Customers must approve the price and scope before any add-on or custom work is billed. Published membership prices do not imply unlimited custom development. Checkout status remains separate from the published price schedule.

## 3. Setup and Minute Vault pricing

- New monthly members pay a $69.69 one-time setup fee, charged once and not repeated on monthly renewals. Do not say it has been collected until the Stripe invoice/checkout flow is verified.
- Purchased extra minutes are available in any positive whole-minute quantity and priced at the current membership's effective rate (monthly membership price divided by included monthly minutes). No bonus minutes are granted.
- Purchased minutes never expire. Unused purchased-minute balances may be refunded when the customer closes their account; paid credits are not automatically forfeited on account deletion. Monthly included minutes expire at renewal and do not roll over. The combined customer balance is capped at 5,000 minutes, including reserved and pending amounts.
- A demo request, account creation or website visit is not payment or recurring-payment authorization.
- Checkout status and provider catalog alignment are separate from the published price schedule. Check the latest project handoff before saying a price is currently purchasable.
- Stripe is the approved processor for new billing. The complete recurring membership, renewal, webhook reconciliation and Minute Vault flows are not ready; new payment checkout is blocked.

## 4. Minute Vault

The public offer uses a monthly included allowance and separately purchased Minute Vault batches. Monthly included minutes expire at renewal; purchased batches expire 12 months after purchase. Check the current Worker and accepted customer agreement for account-specific balance, consumption, cancellation and refund behavior before making claims beyond these published terms.

Explain the Vault as service-use minutes, not cash, credit or refund. Confirm account-level balances in Mission Control.

## 5. Additional usage and balance limits

- No automatic per-minute overage is charged. Additional capacity is purchased as a one-time Minute Vault top-up.
- The combined committed customer balance is capped at 5,000 minutes. The cap includes purchased, bonus, included, reserved, disputed and pending minutes as enforced by the current implementation.
- Automatic top-up is optional, off by default and requires explicit customer authorization and a monthly spending cap. Do not represent it as enabled for an account without verifying its setting.

## 6. Promotions

Promotions are time-limited and server-validated. Before mentioning one, verify public offer, checkout logic, eligibility dates, exclusions and provider-side coupon/secret configuration.

**Secret Mission / Star Navigator:** source expects STAR15MISSION and a Stripe coupon referenced by STRIPE_COUPON_SECRET_MISSION15. The Worker validates 15% off for 12 months on eligible monthly subscriptions. If the secret or matching Stripe coupon is not configured and tested, do not claim the reward is redeemable.

**3FORFREE:** current legal copy describes a November 2026 offer ending November 30, 2026. Verify server-side eligibility and checkout display before use. Do not extend expired promotions by copying old marketing copy.

## 7. Partner commissions

The approved business rule is commission on qualifying subscription amounts actually collected after customer discounts—not list price, unpaid amounts or the separate setup fee. Confirm the currently approved partner agreement and deployed commission calculation before quoting or paying a rate. Verify hold and payout rules.

## 8. Intelligence and lead reporting

The Intelligence Engine can assess call intent, outcome, lead-capture completeness, friction and possible improvements. It does not independently prove a qualified sales opportunity, confirmed appointment, completed job, revenue earned/recovered, caller satisfaction or policy violation.

Use “AI-assessed,” “potential lead,” “appointment request” and “recommended follow-up.” Reserve “booked,” “paid,” “won” and “revenue” for authoritative records.

## 9. Feature and integration claims

Distinguish:
- **Available in product:** feature exists in source.
- **Configured for this customer:** settings and required provider connections are present.
- **Tested:** a test was executed and passed.
- **Live:** production routing/integration is active and verified.
- **Requested / planned:** not delivered.

Calendar booking, CRM writes, SMS, voice cloning, extra numbers, concurrency upgrades, language/voice combinations and third-party workflows require compatibility checks, customer approval and any necessary provider registration. A request is not activation.

## 10. Claims checklist

Before publishing a claim or answering a sales question:
1. Is it supported by current source and production configuration?
2. Does it apply to this customer's plan and configuration?
3. Does it depend on a third party, consent, registration or paid add-on?
4. Is the result an estimate or an authoritative confirmed event?
5. Is the promotion still within its dates?
6. Does the accepted agreement say something different?

If unknown, qualify the statement or ask the Crew to verify it.
