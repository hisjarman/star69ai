from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
html = (ROOT / "admin" / "index.html").read_text(encoding="utf-8")
admin = (ROOT / "admin" / "admin.js").read_text(encoding="utf-8")
worker = (ROOT / "cloudflare" / "platform-worker.js").read_text(encoding="utf-8")
get_started = (ROOT / "get-started.html").read_text(encoding="utf-8")
app = (ROOT / "app.js").read_text(encoding="utf-8")
home = (ROOT / "index.html").read_text(encoding="utf-8")
hero_css = (ROOT / "homepage-first-impression.css").read_text(encoding="utf-8")

# Every navigation tab must have a real content section.
tabs = set(re.findall(r'data-tab="([^"]+)"', html))
sections = set(re.findall(r'id="tab-([^"]+)"', html))
assert tabs <= sections, f"Tabs without content sections: {sorted(tabs - sections)}"

# Every static ID selector used by the admin script must exist in the page.
selectors = set(re.findall(r'\$\("#([^"]+)"\)', admin))
missing = sorted(selector for selector in selectors if f'id="{selector}"' not in html)
assert not missing, f"Admin JS references missing DOM IDs: {missing}"

# Setup payment history is a read-only, administrator-authenticated API.
setup_path = 'if(path==="/api/admin/setup-invoices"&&req.method==="GET")'
assert worker.count(setup_path) == 1, "Expected exactly one GET-only setup payment route"
guard = 'if(path.startsWith("/api/admin/")){\n   const u=await requireAdmin(req,env);'
assert guard in worker, "Admin route authorization guard is missing"

# Admin customer creation must exist as a protected, pending-only workspace operation.
create_customer_path = 'if(path==="/api/admin/customers"&&req.method==="POST")'
list_customers_path = 'if(path==="/api/admin/customers"&&req.method==="GET")'
assert worker.count(create_customer_path) == 1, "Admin form POST route is missing or duplicated"
assert worker.count(list_customers_path) == 1, "Admin customer list route is missing or duplicated"
create_start = worker.index(create_customer_path)
create_end = worker.index('if(path==="/api/admin/setup-invoices"&&req.method==="GET")', create_start)
create_route = worker[create_start:create_end]
assert worker.index(guard) < create_start, "Customer creation must remain behind requireAdmin"
for expected in ["business_name_required", "invalid_customer_email", "customer_email_already_exists",
                 "INSERT INTO avr_customers", "WHERE NOT EXISTS", "'pending',NULL,0",
                 "primary_email_address_id", "verification?.status", "customer_workspace_created"]:
    assert expected in create_route, f"Customer creation route is missing {expected}"
for forbidden in ["striperequest(", "paypal", "retellapi(", "provision", "avr_paid_onboardings",
                  "avr_numbers", "subscription_status='active'"]:
    assert forbidden not in create_route.lower(), f"Workspace creation must not activate service or billing: {forbidden}"
assert 'm==="customer_email_already_exists"' in worker, "Duplicate customer email should return a conflict"
assert "assign a plan" in html.lower() and "activate live call routing" in html.lower()

# The public lead form is intentionally short; the longer discovery brief remains optional.
assert 'id="quick-demo-form"' in get_started
for field in ['name="name"', 'name="email"', 'name="phone"', 'name="business"', 'name="industry"']:
    assert field in get_started, f"Quick demo form is missing {field}"
assert 'class="full-discovery-details"' in get_started, "Full discovery brief should be optional/collapsible"
assert 'loading="lazy"' in get_started, "Optional Discovery Coach should not eagerly load"
assert "quickDemoForm.addEventListener" in app
assert 'DEMO_API_BASE + "/api/demo-requests"' in app
assert "payload.discoveryComplete = false" in app
assert "No account, subscription or payment was created." in app
assert "Submit full discovery brief for review" in get_started
assert "Submit onboarding request" not in get_started

# First-screen homepage copy should explain the managed offer and use a direct demo CTA.
hero_start = home.index('<section class="s69-hero')
hero_end = home.index('<section class="call-rescue"', hero_start)
hero = home[hero_start:hero_end]
assert "Request a custom demo" in hero
assert "More answered calls. Less work for your team." in hero
for retired in ["Call insights, not just transcripts", "Reviewed improvement recommendations"]:
    assert retired not in hero, f"Unverified content-intelligence claim remains in hero: {retired}"
assert "Configured around your call flow" in hero and "Tested before launch" in hero
assert "height:clamp(126px,18vw,260px)" in hero_css, "Homepage panorama still dominates the first viewport"

route_start = worker.index(setup_path)
route_end = worker.index('if(path==="/api/admin/phone-number-orders"', route_start)
setup_route = worker[route_start:route_end]
assert "SELECT" in setup_route and ".all()" in setup_route, "Setup payment route must read persisted records"
assert ".run()" not in setup_route and ".batch(" not in setup_route, "Setup payment history route must not mutate records"
assert 'data-tab="setup-invoices">Setup payments' in html
assert "This view is read-only" in html
assert "Create PayPal invoice draft" not in admin
assert "Confirm payment received" not in admin

# Do not expose a retry button for a provider operation without a safe idempotent route.
assert "data-paid-onboarding-retry" not in admin
assert "/api/admin/paid-onboardings/" not in admin
assert "automatic retry is disabled" in admin.lower()

# Four approved memberships are available in the public offer and Admin guidance.
for plan in ["Apollo", "Solaris", "Atlas", "Olympus"]:
    assert plan in (ROOT / "pricing.html").read_text(encoding="utf-8")
    assert plan in admin
assert 'value=""' in html[html.index('id="ws-plan"'):html.index('id="ws-plan"') + 500]
assert 'id="ws-go-live"' in html
assert "billing_clock_started_at" in worker
assert "/go-live" in admin

# Clerk initialization must fail visibly instead of leaving the session pill stuck forever.
assert "15 seconds" in admin
assert 'textContent="Sign-in unavailable"' in admin
assert 'else window.location.reload()' in admin
assert "20261207-go-live-billing" in html

# Demo briefing copy must match the four current memberships and Minute Vault rules.
for expected in [
    "Apollo · Launch — $69/month — 200 included voice minutes",
    "Solaris · Growth — $99/month — 400 included voice minutes",
    "Atlas · Scale — $269/month — 1,200 included voice minutes",
    "Olympus · Enterprise — $369/month — 2,000 included voice minutes",
    "$69.69 one-time setup; onboarding included; one standard business number included",
    "purchased extra minutes — any whole-minute quantity at the current membership effective rate",
    "purchased extra minutes never expire",
    "Stripe checkout remains closed",
]:
    assert expected.lower() in admin.lower(), f"Missing current pricing disclosure: {expected}"
for retired in ["$149/month", "$399/month", "$495 upfront", "$990 upfront", "12-month expiry", "six- and twelve-month prepaid"]:
    assert retired not in admin.lower(), f"Retired demo pricing remains: {retired}"

# Customer operations tools must remain client-side views over the authenticated customer list.
for control in ["customer-search", "customer-status-filter", "customer-plan-filter", "customer-page-size", "customer-export", "customer-page-prev", "customer-page-next", "customer-results-count"]:
    assert f'id="{control}"' in html, f"Missing customer operations control: {control}"
for behavior in ["function filteredCustomerRows()", "function renderCustomers()", "function exportFilteredCustomers()", "function customerCsvCell(value)", "customerPage=1;renderCustomers()", "link.download="]:
    assert behavior in admin, f"Missing customer operations behavior: {behavior}"
assert "URL.createObjectURL(blob)" in admin, "CSV export should generate a local download without a new API"
assert "if(/^[\\s]*[=+\\-@]/.test(text))" in admin, "CSV export must neutralize spreadsheet formula injection"

print("Admin console contract checks passed.")
