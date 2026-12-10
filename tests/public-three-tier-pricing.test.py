#!/usr/bin/env python3
"""Public website contract for Star69AI's four founder-approved memberships."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
pricing = (ROOT / "pricing.html").read_text(encoding="utf-8")
home = (ROOT / "index.html").read_text(encoding="utf-8")
start = (ROOT / "get-started.html").read_text(encoding="utf-8")
checkout = (ROOT / "checkout.html").read_text(encoding="utf-8")
faq = (ROOT / "faq.html").read_text(encoding="utf-8")
fair = (ROOT / "fair-pricing.html").read_text(encoding="utf-8")
terms = (ROOT / "terms.html").read_text(encoding="utf-8")

# The four current memberships must be consistent on public offer surfaces.
public_pages = (pricing, home, start, checkout, faq, fair, terms)
for page in public_pages:
    for expected in ("Apollo", "Solaris", "Atlas", "Olympus", "$49", "$99", "$249", "$499"):
        assert expected in page, f"missing {expected} in a public pricing page"
for expected in ("200", "400", "1,000", "2,000"):
    assert expected in pricing and expected in fair and expected in terms

assert "$0.245" in pricing and "$0.2475" in pricing and "$0.249" in pricing and "$0.2495" in pricing
assert "$0.33 per minute" in pricing and "$0.33 per base minute" in terms

# Setup is paid before onboarding; the recurring membership begins only after activation. The Founding Five waiver is explicitly confirmed in writing.
for page in public_pages:
    assert "$69.69" in page, "setup fee must be $69.69 on every public pricing surface"
assert "Founding Five" in fair and "first five eligible new paid memberships" in fair
assert "Apollo is $69.69 at setup plus $49 at activation" in fair
assert "These are totals across two different stages, not a single combined checkout charge" in fair
assert "first monthly membership payment is due only when the receptionist and assigned number are activated and ready" in fair

# Any whole-minute quantity is allowed; the calculator applies the authoritative rate.
assert 'id="topup-minutes"' in pricing
assert "mins>=600?Math.floor(mins*0.10):0" in pricing
assert "$0.33 per base minute" in pricing
assert "Purchased and bonus minutes never expire" in pricing
assert "600 + 60 bonus" not in pricing and "$198" not in pricing
assert "100 minutes</h3>" not in pricing and "300 minutes</h3>" not in pricing

# Monthly included minutes reset; purchased and bonus minutes never expire.
for page in (pricing, start, checkout, faq, fair, terms):
    assert "never expire" in page.lower()
    assert "do not roll over" in page.lower() or "does not roll over" in page.lower()
assert "frozen" in terms.lower() and "reactivated" in terms.lower()

# Discovery and demo forms express plan preference without charging the visitor.
assert 'name="planInterest"' in start
assert 'name="planInterest"' in checkout
assert "does not charge you or activate a subscription" in checkout.lower()
assert "does not authorize a purchase or automatic charge" in start.lower()

# The public explanation must make the membership economics understandable.
for phrase in ("approximately $0.25", "no high-volume penalty", "top-ups cost more", "upgrade", "downgrade"):
    assert phrase in pricing.lower() or phrase in fair.lower(), f"missing public pricing explanation: {phrase}"
assert "600 minutes costs $198" not in pricing.lower() and "600 minutes costs $198" not in faq.lower()
assert "prorated price difference" in faq.lower()
assert "next renewal" in faq.lower()
assert "mailto:support@star69ai.com?subject=Membership%20plan%20change" in pricing
assert "mailto:support@star69ai.com?subject=Membership%20plan%20change" in fair
assert "mailto:support@star69ai.com?subject=Membership%20plan%20change" in faq
assert "customers can request plan changes through star69ai support" in (ROOT / "README.md").read_text(encoding="utf-8").lower()

# The sample customer workspace must use the new public membership labels.
portal = (ROOT / "client" / "index.html").read_text(encoding="utf-8")
assert all(name in portal for name in ("Apollo", "Solaris", "Atlas", "Olympus"))
assert "Manage subscription" in portal
assert "downgrades take effect at your next renewal" in portal.lower()

# Automatic recharge stays unavailable until the PayPal-only billing flow is ready.
assert "automatic recharge is not currently available" in terms.lower()
assert "cannot be enabled through the client portal" in terms.lower()
assert "no automatic purchase or charge may be initiated" in terms.lower()

print("PASS: Star69AI four-membership public pricing and Minute Vault website contract")
