#!/usr/bin/env python3
"""New customer payments must fail closed until the PayPal-only flow is ready."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
worker = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
pricing = (ROOT / "pricing.html").read_text(encoding="utf-8")
start = (ROOT / "get-started.html").read_text(encoding="utf-8")

assert "function rejectNewStripeBilling(){throw Error(\"paypal_membership_billing_not_ready\")}" in worker
auto_topup = worker[worker.index("async function processCustomerAutoTopup("):worker.index("async function paypalWebhook(")]
assert 'return {attempted:false,reason:"paypal_vault_not_ready"};' in auto_topup
assert 'if(p.enabled===true)rejectNewStripeBilling();' in worker
for signature in (
    "async function createCheckout(",
    "async function createPublicStripeSession(",
    "async function createCustomerControlledCheckout(",
    "async function createCustomerControlledAddonCheckout(",
):
    section = worker[worker.index(signature):]
    first_body = section.index("{")
    assert "rejectNewStripeBilling();" in section[first_body:first_body + 100], signature

assert 'm==="paypal_membership_billing_not_ready"' in worker
# Existing billing records and renewal webhooks remain available for existing agreements.
assert "async function stripeWebhook(" in worker
assert 'path==="/webhooks/stripe"' in worker
assert "paypal-only checkout is currently unavailable" in pricing.lower()
assert "paypal billing is being completed" in start.lower()
assert "page does not collect payment" in pricing.lower()

print("PASS: new Stripe billing is blocked; existing Stripe reconciliation is preserved; public copy explains PayPal checkout is unavailable.")
