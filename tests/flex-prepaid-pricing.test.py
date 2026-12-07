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
assert worker.count("rateCentsPerMinute:FLEX_RATE_CENTS_PER_MINUTE") == 2
assert "Number(balance?.balance_cents||0)>=FLEX_RATE_CENTS_PER_MINUTE" in worker
assert "flexStartedMinuteRate:FLEX_RATE_CENTS_PER_MINUTE" in worker
assert "$0.49/minute" in worker
assert "$0.65/minute" not in worker

# The retired Flex purchase surface is no longer offered in the client portal.
# Preserve the legacy rate/ledger logic for historical wallet settlement only.
assert "money(0.49)+\" / minute\"" in client_js
assert "$0.49 per AI voice minute" not in client_html
assert "$0.49 per started minute" not in client_html
assert 'id="flex-wallet-panel"' not in client_html
assert 'if(path==="/api/client/payg-wallet/topup"&&req.method==="POST")throw Error("legacy_flex_topups_retired")' in worker
assert "legacy_flex_topups_retired" in worker
assert "$0.65" not in client_js
assert "$0.65" not in client_html

# PayPal capture is verified server-side before wallet credit is inserted.
capture = worker[worker.index('if(path==="/api/client/payg-wallet/topup/capture"'):][:5000]
for check in [
    "orderId!==topup.paypal_order_id",
    'order.status!=="COMPLETED"',
    "purchase.reference_id!==topup.id",
    "purchase.custom_id!==c.id",
    'amount?.currency_code!=="USD"',
    "Number(amount?.value)!==Number(topup.amount_cents)/100",
    "INSERT OR IGNORE INTO avr_payg_wallet_ledger",
]:
    assert check in capture, check

# Flex remains prepaid-only and fail-closed unless the ingress gate is explicitly enabled.
gate = worker[worker.index('if(isFlexCustomer(customer)){'):]
assert 'env.PAYG_INGRESS_GATE_ENABLED!=="true"' in gate
assert "call_usage" in worker
assert "No postpaid billing" in spec
print("PASS: Flex rate, reserve/debit math, portal disclosure, PayPal top-up constraints and fail-closed prepaid controls are consistent.")
