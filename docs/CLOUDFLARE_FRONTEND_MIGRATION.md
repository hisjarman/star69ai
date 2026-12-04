# Cloudflare frontend migration — 2026-12-04

## Objective

Move the Star69AI public static website, customer portal and admin portal from GitHub Pages to Cloudflare Pages while retaining GitHub as the source-control system and retaining the existing Cloudflare Workers/D1 backend. The migration must be staged and reversible.

## Verified starting state

- Cloudflare account has an active zone for `star69ai.com`; the domain's authoritative nameservers are Cloudflare.
- The current apex DNS has four proxied GitHub Pages A records (`185.199.108.153` through `185.199.111.153`); `www` is a proxied CNAME to `hisjarman.github.io`. These are the existing production website origins.
- Existing API Worker `avr-platform-api` is deployed separately and has a live `api.star69ai.com` Worker route. The existing Clerk custom domains and mail DNS records are separate and must remain untouched.
- GitHub repository `hisjarman/star69ai` is currently a root-published static site. It contains `index.html`, `client/`, `admin/`, `assets/`, legal pages, sitemap and robots.txt. There is no root `wrangler.toml`, `wrangler.jsonc`, Pages Functions directory or static build step.
- GitHub README and current DNS confirm the production frontend is still GitHub Pages. No production DNS cutover has occurred.

## Cloudflare Pages staging project created

- Project: `star69ai-web`
- Preview/Pages hostname: `star69ai-web.pages.dev`
- Git source: GitHub repository `hisjarman/star69ai`
- Production branch: `main`
- Root directory: `/`
- Build command: empty (plain static site)
- Output directory: `/`
- Preview deployments: enabled for branches
- Custom domains: only the default `star69ai-web.pages.dev` hostname at this stage
- The first branch preview initially showed no deployment at project creation, but the Git integration subsequently cloned and built the full repository successfully. The latest branch commit `5e330e2f90ed70ba471b7fa6b56687134546e87d` reached `queued`, `initialize`, `clone_repo`, `build` and `deploy` with all stages successful. Cloudflare assigned branch alias `https://infra-cloudflare-pages-front.star69ai-web.pages.dev` and deployment ID `acb934a5-bafd-49ee-9df9-1e0c849cfaa4`.

## Target architecture

- GitHub remains the canonical source repository and review/approval system.
- Cloudflare Pages serves the static root website, `client/`, `admin/`, assets and static content.
- Existing `avr-platform-api`, `avr-trust-lab-api`, D1 databases, Clerk, Retell, Stripe, PayPal and Resend remain separate services; do not move or recreate them as part of the static frontend cutover.
- Keep API requests on the existing `https://api.star69ai.com` / configured Worker API endpoint. Do not change API routing or worker bindings as part of the Pages project setup.
- Do not add a Worker Functions directory or introduce a second API implementation without a separately reviewed design.

## Required migration sequence

1. Completed: Pages preview from the dedicated review branch deployed successfully; full deployment manifest includes root HTML, client/admin portals, assets, legal pages, sitemap and robots.txt. Visual/responsive browser QA remains outstanding.
2. Inspect the preview site at mobile and desktop widths; check the homepage, navigation, legal pages, demos, pricing, client login, client portal and admin portal static assets. A pages.dev preview is not authorized for authenticated end-to-end QA unless its origin is explicitly configured in Clerk and Worker CORS.
3. Verify all static asset paths, redirects, headers, sitemap, robots.txt, form behavior and existing API endpoint references.
4. Verify the Pages custom-domain requirements and current DNS records. Keep the apex and www GitHub Pages records unchanged until a tested Cloudflare Pages deployment is available and rollback steps are ready.
5. Add `star69ai.com` and `www.star69ai.com` as Pages custom domains only during the approved cutover window. Change only the website apex/www records. Preserve MX, SPF, DKIM, DMARC, Clerk, API and other Worker records.
6. After domain validation and TLS issuance, run production smoke tests: homepage, static assets, client/admin login redirects, API CORS, demo forms, legal pages, sitemap/robots, redirects and 404 handling.
7. Keep GitHub Pages available as rollback source until the Cloudflare Pages deployment has passed the agreed observation period. Do not disable GitHub Pages before the new production domain is verified.
8. Update README, handoff and operational runbooks only after the production cutover is verified. Clearly identify the date, deployment ID, DNS record changes and rollback target.

## Release safety

- This branch does not change production DNS, Cloudflare Worker code/bindings/secrets, D1, Clerk settings, Stripe/PayPal, Retell, customer data or GitHub Pages configuration.
- Do not merge this branch to `main` without explicit founder approval.
- Do not attach the apex or www custom domain, alter website DNS, disable GitHub Pages or claim a completed migration until the preview and all production acceptance checks pass.
- If the Pages Git integration cannot create a branch preview, stop and diagnose the GitHub integration before changing DNS.
