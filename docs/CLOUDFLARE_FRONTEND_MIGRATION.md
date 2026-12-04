# Cloudflare Pages production migration — 2026-12-04 — CUTOVER COMPLETE / QA TRACKED

## Current verified production state

- Cloudflare Pages project: `star69ai-web`
- GitHub source: `hisjarman/star69ai`
- Production branch: `main`; root static site; no build command; output directory `/`
- Pages hostname: `star69ai-web.pages.dev`
- Custom domains: `star69ai.com` and `www.star69ai.com`; both report `active` in Cloudflare Pages.
- Latest production deployment: `c81bf24f-9c26-4641-9267-d29151d93015`; final deployment stage succeeded at 2026-12-04 14:42 UTC. Trigger commit: `b50657e0e11856f80716f8792b1f0ae300a9b871`.
- Website DNS: apex and www CNAMEs point to `star69ai-web.pages.dev` and are DNS-only. This supersedes the earlier staging-only / cutover-pending status.

## DNS and service preservation

- The existing `api.star69ai.com` Worker record remains separate from the Pages website records.
- Preserve all Clerk identity/custom-domain records, MX, SPF, DKIM and DMARC records.
- The latest read-only DNS query confirmed the website CNAMEs and mail MX/SPF records; do not replace the whole zone or perform broad DNS cleanup.
- Keep GitHub Pages available as a rollback source until the owner has completed the observation period and explicitly authorizes disabling it.

## Architecture

- GitHub remains the source of truth and review/approval system.
- Cloudflare Pages serves the static root site, `client/`, `admin/`, assets, legal pages, sitemap and robots.txt.
- Cloudflare Worker `avr-platform-api`, D1, Clerk, Retell, Stripe, PayPal and Resend remain separate services.
- The latest Worker deployment is tracked in `project-context/PROJECT_HANDOFF.md`; do not assume a Pages deployment updates Worker code.

## Acceptance checklist

| Check | Current evidence | Status |
|---|---|---|
| Pages project connected to GitHub | Cloudflare project configuration read | Passed |
| Production branch is main | Cloudflare project configuration read | Passed |
| Apex custom domain | Pages domain status active | Passed |
| www custom domain | Pages domain status active | Passed |
| Website DNS target | Apex/www CNAMEs point to Pages hostname | Passed |
| Production Pages deployment | Latest deploy stage succeeded | Passed |
| Mail/identity/API DNS preservation | Existing records visible in read-only query | Passed |
| Root and nested static assets in live browser | Not independently exercised in this audit | Pending |
| Responsive layout at 360/768/1280 px | Not independently exercised | Pending |
| Clerk login and session on production domains | Requires authenticated browser walkthrough | Pending |
| API CORS and authenticated portal requests | Requires authenticated browser walkthrough | Pending |
| Demo request forms and confirmation | Requires browser/provider walkthrough | Pending |
| Legal pages, sitemap, robots, redirects and 404 | Requires production smoke test | Pending |
| Rollback observation period | Owner decision | Pending |

## Release and rollback controls

1. Do not change DNS during routine content or Worker updates.
2. Any future website DNS change must touch only apex/www website records and preserve mail, Clerk and Worker records.
3. If Pages fails, restore only the apex/www website records to the previous GitHub Pages targets: apex A records `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, and `185.199.111.153`; `www` CNAME to `hisjarman.github.io`. Restore their prior proxy setting only if required by the original DNS snapshot. Do not alter mail, Clerk or API records.
4. Keep GitHub Pages enabled until production Pages has passed the owner-approved observation period.
5. Update this runbook and the project handoff after any later deployment or DNS change, recording the actual Cloudflare deployment ID and commit.
6. Do not merge a review branch to `main` without explicit founder approval.

## Related validation

- Static deployment contract: `tests/cloudflare-pages-static-deploy.test.py`
- Workflow: `.github/workflows/cloudflare-pages-validation.yml`
- Responsive and authenticated QA remain manual release gates; automated source checks do not prove live browser behavior.
