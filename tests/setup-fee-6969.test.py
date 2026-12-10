#!/usr/bin/env python3
"""Regression contract: no new setup fee; historical payment records remain auditable."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
worker = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
migration = (ROOT / "cloudflare/migrations/20261207_setup_fee_6969.sql").read_text(encoding="utf-8")
pricing = (ROOT / "pricing.html").read_text(encoding="utf-8")
fair = (ROOT / "fair-pricing.html").read_text(encoding="utf-8")
portal = (ROOT / "client/client.js").read_text(encoding="utf-8")

# Legacy PayPal setup checkout is fail-closed. Stripe is also closed pending acceptance tests.
paypal_start = worker.index("async function createPublicPaypalOrder(")
paypal_body = worker[paypal_start:paypal_start + 300]
assert 'throw Error("paypal_membership_checkout_retired_stripe_checkout_not_yet_enabled")' in paypal_body
assert 'function rejectNewStripeBilling(){throw Error("stripe_membership_billing_not_ready")}' in worker

# Public pricing must not advertise the retired setup fee.
for page in (pricing, fair):
    assert "$69.69" not in page
    assert "no setup fee" in page.lower()
assert "$69.69" not in portal.lower()

# Historical migration and payment records are retained; no new customer charge is created.
assert "ALTER TABLE avr_customer_setup_fee_payments RENAME TO avr_customer_setup_fee_payments_legacy" in migration
assert "setup_fee_updated_to_69_69" in migration

print("PASS: no new setup fee or PayPal checkout; historical setup payment records remain auditable.")
