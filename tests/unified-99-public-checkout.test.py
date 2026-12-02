from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
checkout_html = (ROOT / "checkout.html").read_text(encoding="utf-8")
checkout_js = (ROOT / "checkout.js").read_text(encoding="utf-8")
get_started = (ROOT / "get-started.html").read_text(encoding="utf-8")
worker = (ROOT / "cloudflare" / "platform-worker.js").read_text(encoding="utf-8")

# Public checkout is now a demo request, never a legacy-plan payment form.
assert 'id="paid-checkout-form"' in checkout_html
assert 'name="billingPreference"' in checkout_html
assert 'name="privacyAccepted"' in checkout_html
assert "/api/demo-requests" in checkout_js
assert "/api/public/checkout/start" not in checkout_js
assert "200 included voice minutes" in checkout_html
assert "$99/month" in checkout_html
assert "$69 one-time setup" in checkout_html
assert "$495" in checkout_html and "$990" in checkout_html
assert "50/$25" in checkout_html and "1,200/$250" in checkout_html
assert "discoveryComplete=true" in checkout_js
assert 'p.privacyConsent=data.get("privacyAccepted")==="on"' in checkout_js
assert "legacy_public_checkout_disabled_use_demo_request" in worker

# The full guided onboarding page must show the same single-membership model.
assert "Starter — $149/month" not in get_started
assert "Growth — $249/month" not in get_started
assert "Pro — $399/month" not in get_started
assert "$99/month" in get_started
assert "$69 one-time setup" in get_started
assert "$495 upfront" in get_started and "$990 upfront" in get_started
assert "200 voice minutes" in get_started

print("Unified public checkout and guided onboarding assertions passed.")
