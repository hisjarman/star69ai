#!/usr/bin/env python3
"""Regression checks for Star69AI Flex prepaid pricing and customer disclosures."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
worker = (ROOT / "cloudflare" / "platform-worker.js").read_text(encoding="utf-8")
client_js = (ROOT / "client" / "client.js").read_text(encoding="utf-8")
client_html = (ROOT / "client" / "index.html").read_text(encoding="utf-8")
spec = (ROOT / "project-context" / "FLEX_PAYG_IMPLEMENTATION.md").read_text(encoding="utf-8")

# One server-side constant drives reservation, usage debit and API disclosures.
assert "const FLEX_RATE_CENTS_PER_MINUTE=49;" in worker
assert "Number(balanceCents||0))/FLEX_RATE_CENTS_PER_MINUTE" in worker
assert "actualMinutes)*FLEX_RATE_CENTS_PER_MINUTE" in worker
assert "flexStartedMinuteRate:FLEX_RATE_CENTS_PER_MINUTE" in worker
assert "$0.49/minute" in worker
assert "$0.65/minute" not in worker

# The retired Flex purchase surface is no longer offered in the client portal.
# Preserve the legacy rate/ledger logic for historical wallet settlement only.
assert "money(0.49)+\" / minute\"" in client_js
assert "$0.49 per AI voice minute" not in client_html
assert "$0.49 per started minute" not in client_html
assert 'id="flex-wallet-panel"' not in client_html
assert 'if(path==="/api/client/payg-wallet"||path.startsWith("/api/client/payg-wallet/"))throw Error("legacy_flex_wallet_retired")' in worker
assert "legacy_flex_wallet_retired" in worker
assert "/api/client/payg-wallet/topup/capture" not in worker
assert "legacy_flex_topups_retired" not in worker
assert "$0.65" not in client_js
assert "$0.65" not in client_html

# Legacy Flex wallet endpoints are retired; no PayPal top-up/capture path remains public.
assert 'if(path==="/api/client/payg-wallet"||path.startsWith("/api/client/payg-wallet/"))throw Error("legacy_flex_wallet_retired")' in worker

# Flex remains prepaid-only and fail-closed unless the ingress gate is explicitly enabled.
gate = worker[worker.index('if(isFlexCustomer(customer)){'):]
assert 'env.PAYG_INGRESS_GATE_ENABLED!=="true"' in gate
assert "call_usage" in worker
assert "No postpaid billing" in spec
print("PASS: legacy Flex wallet endpoints are retired; historical call-ledger controls remain fail-closed.")
