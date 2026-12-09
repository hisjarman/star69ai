#!/usr/bin/env python3
"""Regression contract for the current managed membership and Minute Vault model."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
worker = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
schema = (ROOT / "cloudflare/schema.sql").read_text(encoding="utf-8")
pricing = (ROOT / "pricing.html").read_text(encoding="utf-8")
readme = (ROOT / "README.md").read_text(encoding="utf-8")

assert "MAX_CUSTOMER_MINUTES=5000" in worker
assert "expiresAt=null" in worker
assert "addTwelveMonthsIso" not in worker
assert "purchased and bonus Minute Vault credits never expire" in worker
assert "CREATE TABLE IF NOT EXISTS avr_minute_bundle_purchases" in schema
assert "expires_at TEXT" in schema
assert "includedNextGrantAt" in worker
assert "status='active' AND ends_at<=?" in worker
assert "New Stripe checkout is blocked" in readme
assert "PayPal-only checkout is currently unavailable" in pricing
assert "rejectNewStripeBilling();" in worker

subprocess.run(
    [sys.executable, str(ROOT / "tests/authoritative-custom-minute-pricing.test.py")],
    check=True,
)
print("PASS: managed billing keeps monthly expiry separate from permanent custom Minute Vault credits and blocks new Stripe billing.")
