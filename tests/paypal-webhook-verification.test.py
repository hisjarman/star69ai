from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
worker = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")

start = worker.index("async function paypalWebhook(req,env){")
end = worker.index("async function stripeWebhook(req,env){", start)
handler = worker[start:end]

assert 'env.PAYPAL_WEBHOOK_ID' in handler
assert 'req.headers.get("PAYPAL-AUTH-ALGO")' in handler
assert 'req.headers.get("PAYPAL-CERT-URL")' in handler
assert 'req.headers.get("PAYPAL-TRANSMISSION-ID")' in handler
assert 'req.headers.get("PAYPAL-TRANSMISSION-SIG")' in handler
assert 'req.headers.get("PAYPAL-TRANSMISSION-TIME")' in handler
assert '"/v1/notifications/verify-webhook-signature"' in handler
assert 'verification.verification_status!=="SUCCESS"' in handler
assert "INSERT OR IGNORE INTO avr_webhook_events(provider,event_id)" in handler
assert "provider='paypal'" in handler
assert "processed:false" in handler
assert 'path==="/api/paypal/webhook"&&req.method==="POST"' in worker
assert "paypalWebhook:!!env.PAYPAL_WEBHOOK_ID" in worker

print("PASS: PayPal webhook signature verification, endpoint routing and duplicate-event guard are present.")
print("NOTE: Verified events are recorded only; no membership activation or minute credit is performed.")
