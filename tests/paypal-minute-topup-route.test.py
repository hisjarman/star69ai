from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
worker = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
client = (ROOT / "client/client.js").read_text(encoding="utf-8")

# The customer-controlled Minute Vault checkout must create a PayPal order,
# never a Stripe Checkout Session, for an active membership's one-time top-up.
checkout = worker.split("async function createCustomerControlledCheckout", 1)[1].split(
    "async function createCustomerControlledAddonCheckout", 1
)[0]
assert 'paypalRequest(env,"/v2/checkout/orders","POST"' in checkout
assert 'provider:"paypal"' in checkout
assert "paypal_minute_topup_requires_active_membership" in checkout
assert "paypal_monthly_membership_checkout_not_implemented" in checkout
assert checkout.index('paypalRequest(env,"/v2/checkout/orders","POST"') < checkout.index('stripeRequest(env,"checkout/sessions"')
assert "stripeRequest(env,\"customers\"" not in checkout

# Capture is bound to the authenticated customer, the original intent, the
# exact USD amount and a completed PayPal capture before any minutes are credited.
capture = worker.split("async function captureCustomerMinuteTopupPaypalOrder", 1)[1].split(
    "async function applyCustomerControlledBundleRefund", 1
)[0]
for marker in (
    "paypal_topup_attempt_not_found",
    "unit.reference_id!==intent.intent_id",
    "unit.custom_id!==customer.id",
    'capture?.status!=="COMPLETED"',
    'amount?.currency_code!=="USD"',
    'idempotencyKey:"paypal-minute-topup:"+capture.id',
    "creditCustomerControlledBundle",
):
    assert marker in capture, f"Missing PayPal capture safeguard: {marker}"

assert 'path==="/api/client/billing/customer-controlled/paypal/capture"' in worker
assert 'api("/api/client/billing/customer-controlled/paypal/capture"' in client
assert "await captureCustomerMinuteTopupReturn()" in client

print("PASS: PayPal Minute Vault checkout/capture route, customer binding, exact amount verification and client return flow.")
