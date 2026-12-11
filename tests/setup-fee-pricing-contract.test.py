#!/usr/bin/env python3
"""Regression contract for the founder-approved one-time setup-fee disclosure."""
from pathlib import Path

pricing = Path("pricing.html").read_text(encoding="utf-8")
readme = Path("README.md").read_text(encoding="utf-8")
handoff = Path("project-context/PROJECT_HANDOFF.md").read_text(encoding="utf-8")
truth = Path("docs/knowledge-base/PRODUCT_TRUTH_AND_CLAIMS.md").read_text(encoding="utf-8")

assert "$69.69" in pricing, "Public pricing must disclose the one-time setup fee"
assert "not repeated on monthly renewals" in handoff
assert "checkout is not yet enabled" in pricing.lower()
assert "no payment is collected on this page" in pricing.lower()
assert "$69.69 one-time setup fee" in readme
assert "charged once and not repeated on monthly renewals" in truth
assert "No setup fee." not in pricing, "Pricing page must not contradict the approved setup fee"
assert "at no setup fee" not in pricing, "Footer must not claim setup is free"

print("PASS: $69.69 one-time setup disclosure is consistent and checkout remains explicitly closed.")
