#!/usr/bin/env python3
"""Regression contract for Star69AI's $69.69 one-time setup fee."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
worker = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
migration = (ROOT / "cloudflare/migrations/20261207_setup_fee_6969.sql").read_text(encoding="utf-8")
pricing = (ROOT / "pricing.html").read_text(encoding="utf-8")
fair = (ROOT / "fair-pricing.html").read_text(encoding="utf-8")
portal = (ROOT / "client/client.js").read_text(encoding="utf-8")

# New charges must use 6,969 cents in all payment paths.
assert "amountCents=6969" in worker
assert "expectedSetupFeeCents=Number(customer.setup_fee_paid)===1||onboarding.setup_status===\"paid\"?0:6969" in worker
assert "setupFeeCents=membership&&Number(customer.setup_fee_paid)!==1?6969:0" in worker
assert "Number(amount?.value)!==69.69" in worker
assert "amount_due_cents IN (6900,6969)" in worker  # Historical $69 payments remain valid.

# Historical completed ledger entries survive; stale $69 pending orders are canceled.
assert "ALTER TABLE avr_customer_setup_fee_payments RENAME TO avr_customer_setup_fee_payments_legacy" in migration
assert "CASE WHEN status='pending' AND amount_cents=6900 THEN 'canceled' ELSE status END" in migration
assert "setup_fee_updated_to_69_69" in migration

# Public pricing surfaces show the setup fee and clearly distinguish setup payment from the later activation charge.
for page in (pricing, fair):
    assert "$69.69" in page
for total in ("$118.69", "$168.69", "$318.69", "$568.69"):
    assert total in fair
assert "These are totals across two different stages, not a single combined checkout charge" in fair
assert "first monthly membership payment is due only when the receptionist and assigned number are activated and ready" in fair
assert "$69.69" in portal

print("PASS: new setup charges are $69.69; historical $69 payments are preserved.")
