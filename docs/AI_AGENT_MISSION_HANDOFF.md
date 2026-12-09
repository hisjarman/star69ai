# Star69AI — AI Coding Agent Mission Handoff

**Last reconciled:** 2026-12-09  
**Repository:** https://github.com/hisjarman/star69ai  
**Production site:** https://star69ai.com  
**Primary branch:** `main`  
**Founder / decision owner:** Solomon Jarman  
**Mission status:** Website source and customer-facing messaging are reconciled and deployed. The new-customer PayPal billing and entitlement lifecycle is NOT complete. Checkout MUST remain closed.

> This file is the operational starting point for a fresh coding agent. It is not permission to make production changes, charge customers, alter provider settings, or deploy the Worker. Re-check live repository state before acting; dates, SHAs, PR status and deployment identifiers below are a snapshot.

---

## 1. Mission — what success means

Make Star69AI commercially launch-ready as a **managed AI receptionist service for US small and local-service businesses**. The founder operates the service: configures, tests, monitors and improves each receptionist. Customers should not have to build prompts or manage the underlying AI/telephony technology.

The immediate business milestone is **five satisfied paying customers**, not adding features for their own sake.

The next engineering milestone is to complete and prove one safe, end-to-end customer journey:

1. Visitor understands the offer and can try the free Voyager demo.
2. Customer requests/receives demo approval.
3. Customer chooses one of the four paid memberships.
4. Customer pays the one-time managed setup fee and establishes recurring membership through PayPal.
5. Only verified, final, correctly matched payment events activate the membership and grant the correct entitlements.
6. Customer can view/manage their membership and Minute Vault balance.
7. Renewal, failed payment, retry, cancellation, refund, reversal and webhook replay all reconcile correctly and safely.
8. Admin can inspect and reconcile exceptions with an auditable trail.
9. The authenticated browser journey and the server-side Worker/D1 behavior pass acceptance tests.
10. Only then may checkout be considered for release, following explicit founder approval.

**Do not mistake a working website, a passing static test, or a successful Pages deployment for a working billing system.**

## 2. Mandatory first reads

Before editing anything, read these repository documents in full:

1. `project-context/PROJECT_HANDOFF.md` — current and historical decisions; later canonical entries supersede older entries.
2. `docs/STAR69AI_DESIGN_CONTENT_STANDARDS.md` — visual, content and brand requirements.
3. The current pricing implementation in `pricing.html`.
4. The Worker and D1 migration files that actually implement billing.
5. Relevant tests under `tests/` and GitHub Actions workflows under `.github/workflows/`.

Then inspect current `main`, all open PRs, especially PR #500, and the actual Cloudflare Pages/Worker deployment configuration. Never assume this handoff snapshot is still the latest state.

## 3. Canonical product and commercial truth

These are the founder-approved current offer rules. Reconcile every public page, Admin view, client portal, Worker catalog, D1 schema/seed data, webhook entitlement logic and tests to these values.

| Offer | Price | Included voice minutes |
|---|---:|---:|
| Voyager free demo | Free | 30 demo minutes/month |
| Apollo · Launch | $49/month | 200/month |
| Solaris · Growth | $99/month | 400/month |
| Atlas · Scale | $249/month | 1,000/month |
| Olympus · Enterprise | $499/month | 2,000/month |

- New paid customer managed setup fee: **one-time $69.69**, after demo approval.
- No prepaid membership offer is active.
- Voyager is a demo only: it does not provide a business phone number or production calls.
- Monthly included minutes reset at each paid renewal and do not roll over.
- Consume included monthly minutes first.
- Minute Vault accepts any positive whole-minute quantity at **$0.33 per base minute**. Retired fixed bundles must not reappear.
- A single purchase of 600 or more base minutes earns a 10% bonus, rounded down to a whole minute. Exactly 600 base minutes earns 60 bonus minutes.
- Purchased and bonus Vault minutes never expire. On cancellation they are preserved but frozen; an active membership is required to place new AI calls. They become usable again after reactivation.
- Maximum combined committed balance: **5,000 minutes**, including included, purchased, bonus, reserved, disputed and pending commitments. Enforce before payment and before fulfillment; account for concurrent reservations and webhook retries.
- Automatic top-up is unavailable until explicit consent, payment method/token lifecycle, retries, cap reservations and webhook reconciliation are implemented and verified.
- Do not add sales tax to the customer-facing checkout/pricing flow unless the founder explicitly changes this decision.

## 4. Payment processor and safety rules

### New customers

- **PayPal is the only approved processor for new customer payments.**
- Use the existing PayPal **Live** application. Do not require or create a separate Sandbox app.
- Do not create a new Stripe checkout, Stripe fallback, or new Stripe agreement.
- Do not make live test purchases, captures, subscriptions, vault-token operations, charges or refunds.
- PayPal checkout remains closed until the full lifecycle is implemented and accepted.

### Legacy customers

- Preserve existing Stripe agreements, records, customer references and webhook reconciliation for legacy customers.
- Do not delete or silently migrate legacy Stripe data.
- New PayPal-only policy does not mean removing the legacy Stripe reconciliation path.

### Fail-closed requirements

Never activate a membership, extend service, or grant minutes for an event that is pending, failed, denied, disputed, ambiguous, duplicated without idempotent handling, or mismatched.

Verify at minimum:
- Provider event authenticity/signature.
- Correct event type and final provider status.
- Exact PayPal order/capture/subscription reference.
- Payer and internal customer/membership association.
- Exact amount and currency.
- Expected product/plan and billing period.
- Idempotency and event ordering.
- Refund, reversal, dispute and cancellation effects.

Manual reconciliation is an exception process, not a substitute for automation. Independently verify the provider-side transaction/capture, payer/customer, exact amount, currency and final status. Record admin actor, timestamp, reason and provider reference. Never override based only on a customer claim, screenshot or unverified dashboard label.

## 5. What is already merged / verified (snapshot)

The following work was merged to `main` on 2026-12-09:

- **PR #509** — customer journey/public copy alignment, four paid membership labels, plan CTA prefill and Admin demo guidance; test contract fixes. All nine observed PR workflows passed, including CodeQL, Pages validation, Admin validation, legal readability, membership billing, customer journey, Retell phone-order, staging isolation and Minute Vault/Call Shield.
  - Merge commit: `bd5cc9355d569628524089bedfb510794454c324`
- **PR #510** — canonical commercial truth documented in README and `project-context/PROJECT_HANDOFF.md`.
  - Merge commit: `78d282d431bdf1222c5803d0f83b317d8b2f72a2`
- **PR #511** — PayPal Live-only and non-transactional validation constraint.
  - Merge commit: `c5a29a9a9234e19621b693247cec679b32fd8520`
- **PR #512** — post-merge evidence and manual payment reconciliation safeguards.
  - Latest main at last check: `11f12ac5b08dcd6a6820d852e81586a86f7f6e5e`

Superseded or conflicting PRs were closed during reconciliation, including old Stripe-first, old pricing/expiry, duplicate billing migration and stale readiness branches. Check current GitHub state rather than reopening/merging them blindly.

### Cloudflare Pages

At the last verification, Cloudflare Pages project `star69ai-web` was connected to `hisjarman/star69ai`, production branch `main`, root directory `/`. The latest observed deployment after the #512 merge was successful:

- Deployment ID: `7a874e08-3254-48f6-a03a-033dcdf860cf`
- Pages URL: `https://7a874e08.star69ai-web.pages.dev`
- Aliases: `https://star69ai.com`, `https://www.star69ai.com`
- Source commit: `11f12ac5b08dcd6a6820d852e81586a86f7f6e5e`

This proves a **static Pages deployment only**. It does not prove Worker deployment, D1 migration, PayPal readiness, browser checkout, or production billing.

## 6. Main unfinished work — PayPal billing

PR **#500** (`billing/paypal-only-completion-2026-12-09`) is a partial billing foundation, **not a completed system**. At the last comparison it was approximately 185 commits ahead and 10 behind `main`; re-check current values. It is divergent and must not be force-merged or merged wholesale.

The branch contains partial work around:
- Worker-side billing catalog.
- D1 catalog checks and Minute Vault custom-quantity logic.
- 5,000-minute cap triggers.
- PayPal environment configuration.
- Signed webhook verification, event deduplication and fail-closed behavior.

Previously recorded local/static harnesses passed for plan catalog, setup fee, 599/600/601-minute bonus boundaries, cap boundaries, PayPal environment checks, mocked webhook dedupe/fail-closed behavior and SQLite cap triggers. These are not equivalent to full acceptance.

Known gaps requiring code inspection and implementation:
1. Initial PayPal membership subscription creation and approval.
2. Correct one-time $69.69 setup-fee collection and its relationship to membership activation; no double charge and no premature activation.
3. Customer consent for recurring payments and an immutable record of the approved plan/amount/period.
4. Secure saved-payment / vault-token lifecycle if needed for recurring billing and future automatic top-up; protect secrets and never log credentials/tokens.
5. Provider-neutral active membership persistence. Existing constraints/records have been observed to require Stripe identifiers for active/public memberships; resolve without breaking legacy Stripe customers.
6. Complete verified/idempotent webhook-to-entitlement reconciliation for initial payment, setup capture, subscription activation, renewal, failed payment, retry/dunning, cancellation, refund, reversal and dispute.
7. Minute Vault purchase payment-to-credit fulfillment, idempotency, concurrency-safe cap reservation and failure recovery.
8. Authenticated customer/browser journey and Admin exception handling.
9. Acceptance tests for all success, failure, duplicate, out-of-order, race, cap, cancellation and recovery paths.
10. Explicit evidence that production config and deployed Worker/D1 schema match the code before launch.

**Recommended approach:** create a fresh integration branch from the latest `main`. Inspect PR #500 file-by-file and commit-by-commit; identify only the still-valid changes. Reimplement or cherry-pick selectively onto the fresh branch. Do not attempt a blind merge/rebase of the divergent branch. Keep each change small, run focused tests after each subsystem, then run the full suite and CI. If the available tools cannot safely perform a needed Git operation, prepare the exact steps for Codex/local Git rather than forcing a risky operation.

## 7. Release gates — all must pass before checkout opens

- [ ] Public pricing, Worker catalog, D1 catalog, Admin, portal and legal disclosures match the canonical offer above.
- [ ] New-customer PayPal flow creates the correct plan and setup payment with explicit recurring consent.
- [ ] Verified PayPal webhook events activate only the correct paid customer and grant exactly the correct entitlement.
- [ ] Initial payment, renewal, failure/retry, cancellation, refund/reversal/dispute and replay cases pass.
- [ ] Minute Vault arbitrary quantity, 600-minute bonus threshold, rounding, 5,000-minute cap, reservation races and idempotency pass.
- [ ] Existing Stripe customers and historical agreements remain intact and reconcilable.
- [ ] No pending/failed/mismatched event can activate service or grant minutes.
- [ ] Authenticated browser journey passes end-to-end in a non-transactional mocked/fixture environment.
- [ ] Admin audit trail and manual exception procedure pass.
- [ ] All repository tests, static checks, security checks and CI workflows pass on the exact proposed merge commit.
- [ ] Responsive/browser review of pricing, demo, checkout, portal and Admin passes.
- [ ] Worker deployment plan and D1 migrations are reviewed separately; backup/rollback and post-deploy verification are documented.
- [ ] Founder explicitly approves any production Worker deployment, D1 mutation, provider setting change, live payment operation or checkout opening.

Until every relevant gate is met and approved, keep new-customer checkout disabled and all purchase controls clearly unavailable.

## 8. Engineering guardrails

- GitHub `main` is the source of truth. Work in feature branches and use PRs with focused diffs.
- Cloudflare Pages auto-deploys from `main`; every merge is a possible production website release. Inspect changed paths and CI before merge.
- Cloudflare Workers + D1 are the backend. Do not introduce Render or another hosting platform without founder approval.
- Do not modify production data, secrets, provider settings, customer accounts, phone numbers, Retell configuration, live billing or deployed Worker/D1 state without explicit approval.
- Never commit secrets, credentials, API tokens, vault tokens, customer PII or real payment data.
- Preserve the Star69AI brand exactly: **Star69AI — Communications, Evolved.** Premium, dark, cinematic, sophisticated and readable. No separate “69” logo treatment.
- Position the product as a managed, white-glove AI receptionist with a human in the loop. Retell is infrastructure (“Powered by Retell AI”), not the customer-facing product.
- Initial legal/service scope is US businesses and inbound communications. Healthcare is excluded; do not reintroduce dental/medical onboarding or claims of healthcare compliance.
- Do not add features or cosmetic redesigns unless they directly improve the customer journey, reliability, conversion, operations or launch readiness.
- Update `project-context/PROJECT_HANDOFF.md` after material implementation/release work. Preserve dated history, but make the newest canonical truth unambiguous.

## 9. How the next agent should start

1. Confirm current `main` SHA, working tree, open PRs, branch divergence and recent Actions status.
2. Read the mandatory documents in Section 2.
3. Re-open PR #500 and inspect its current diff, commits, review comments and checks; compare every changed file to current `main`.
4. Inspect actual current Worker billing routes, D1 migrations/schema, webhook handlers, customer portal and Admin code. Build a concise architecture/data-flow map before editing.
5. Write a gap matrix: requirement → current code location → existing test → missing behavior → planned change.
6. Propose a small ordered implementation plan. Keep checkout closed and production untouched.
7. Implement the first smallest critical slice on a clean branch, add regression tests, run them, and open a focused PR.
8. Continue slice-by-slice until all release gates are satisfied. Do not call the project complete merely because PRs merge.

## 10. Definition of done

Star69AI is ready for founder launch approval only when a real eligible customer can complete the intended purchase journey, PayPal and the application agree on every lifecycle state, the correct membership/minutes are granted exactly once, failures never grant entitlements, cancellation/refunds/retries behave correctly, existing legacy customers remain safe, Admin can audit exceptions, the browser experience is usable, and the exact release has passed automated and manual acceptance checks.

**Current truth: website is deployed; billing is not launch-ready; checkout stays closed.**
