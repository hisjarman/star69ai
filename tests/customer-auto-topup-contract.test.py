#!/usr/bin/env python3
"""Contract confirming automatic minute top-ups are not offered."""
from pathlib import Path

root=Path(__file__).resolve().parents[1]
worker=(root/"cloudflare/platform-worker.js").read_text(encoding="utf-8")
client=(root/"client/client.js").read_text(encoding="utf-8")
html=(root/"client/index.html").read_text(encoding="utf-8")
pricing=(root/"pricing.html").read_text(encoding="utf-8")

start=worker.index("async function processCustomerAutoTopup(")
end=worker.index("\nasync function ",start+10)
fn=worker[start:end]
assert 'reason:"automatic_topups_not_offered"' in fn
assert "stripeRequest" not in fn
assert "payment_intents" not in fn
assert 'id="cc-auto-topup-panel"' in html
assert 'id="cc-auto-topup-note"' in html
assert 'id="cc-auto-topup-package"' not in html
assert 'id="cc-auto-topup-enabled"' not in html
assert 'id="cc-auto-topup-save"' not in html
assert "minutes_100" not in html and "minutes_300" not in html and "minutes_600" not in html
assert "Automatic minute top-ups are not offered" in html
assert "automatic_topups_not_offered" not in client
assert "Automatic minute top-ups are not offered" in client
assert "custom_quantity" in (root/"cloudflare/migrations/20261208_authoritative_custom_minute_pricing.sql").read_text(encoding="utf-8")
assert "membership's effective per-minute rate" in pricing
assert "purchased minutes never expire" in pricing.lower()
assert "topup-plan" in pricing
assert "MAX_CUSTOMER_MINUTES=5000" in worker
print("PASS: automatic top-ups are disabled; manual membership-rate minute purchases remain the only extra-minute path.")
