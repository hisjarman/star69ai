#!/usr/bin/env python3
"""Regression contract for current Star69AI plan selection and demo sales guidance."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
pricing = (ROOT / "pricing.html").read_text(encoding="utf-8")
start = (ROOT / "get-started.html").read_text(encoding="utf-8")
app = (ROOT / "app.js").read_text(encoding="utf-8")
admin = (ROOT / "admin/admin.js").read_text(encoding="utf-8")

plans = (
    ("Apollo", "Launch", "$49", "200"),
    ("Solaris", "Growth", "$99", "400"),
    ("Atlas", "Scale", "$249", "1,000"),
    ("Olympus", "Enterprise", "$499", "2,000"),
)
for name, tier, price, minutes in plans:
    assert name in pricing and tier in pricing and price in pricing and minutes in pricing
    assert name in start and price in start and minutes in start

# The public footer must not resurrect the old three-plan catalog or old PayPal checkout direction.
footer = start[start.index('<div class="section-wrap footer-disclaimer">'):]
for stale in ("Starter at $99", "Growth at $249", "Scale at $499"):
    assert stale not in footer
assert "Apollo · Launch at $49/month for 200 minutes" in footer
assert "Olympus · Enterprise at $499/month for 2,000 minutes" in footer
assert "Stripe checkout remains closed" in footer

# Plan CTA prefilling must target the current form select and current four plan names.
assert 'document.querySelector("#preferred-plan, #plan-interest")' in app
for key in ("apollo", "solaris", "atlas", "olympus"):
    assert key in app.lower()
assert "$149/month" not in app and "$399/month" not in app

# Admin-generated presentation briefs must reflect current pricing and expiry rules.
queue_start = admin.index("async function loadDemoRequests")
queue_end = admin.index("async function loadSupport", queue_start)
queue = admin[queue_start:queue_end]
for name, tier, price, minutes in plans:
    expected = f"{name} · {tier} — {price}/month — {minutes} included voice minutes"
    assert expected in queue, f"Admin presentation missing {expected}"
assert "$69.69" in queue
assert "$69 via PayPal" not in queue
assert "six- and twelve-month prepaid" not in queue
assert "12-month expiry" not in queue
assert "purchased and bonus Minute Vault minutes never expire" in queue

assert "Founding Five" in start and "Stripe checkout is currently unavailable" in start
print("PASS: four-plan public disclosures, current plan-prefill behavior, and Admin demo presentation terms.")
