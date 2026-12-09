#!/usr/bin/env python3
"""Static regression contract for environment-specific, fail-closed PayPal webhooks."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
worker = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")

config_start = worker.index("function paypalConfig(env){")
config_end = worker.index("function paypalBase(env){", config_start)
config = worker[config_start:config_end]

# Sandbox and Live must each select their own credentials and webhook ID.
assert 'String(env.PAYPAL_MODE||"live").trim().toLowerCase()' in config
# An unrecognised mode must fail closed instead of silently selecting Live.
assert 'if(raw!=="live"&&raw!=="sandbox")throw Error("paypal_mode_invalid")' in config
assert 'certHosts:["api.paypal.com","api-m.paypal.com"]' in config
assert 'certHosts:["api.sandbox.paypal.com","api-m.sandbox.paypal.com"]' in config
assert 'webhookId:env.PAYPAL_SANDBOX_WEBHOOK_ID' in config
assert 'webhookId:env.PAYPAL_WEBHOOK_ID' in config
assert 'clientId:env.PAYPAL_SANDBOX_CLIENT_ID' in config
assert 'clientSecret:env.PAYPAL_SANDBOX_CLIENT_SECRET' in config
assert 'clientId:env.PAYPAL_CLIENT_ID' in config
assert 'clientSecret:env.PAYPAL_CLIENT_SECRET' in config

start = worker.index("async function paypalWebhook(req,env){")
end = worker.index("async function stripeWebhook(req,env){", start)
handler = worker[start:end]

# Missing selected webhook ID and missing signature headers fail closed.
assert "const config=paypalConfig(env),webhookId=String(config.webhookId||\"\").trim()" in handler
# The certificate URL must belong to the selected PayPal environment before verification.
assert 'if(!config.certHosts.includes(certHost))throw Error("paypal_invalid_webhook_environment")' in handler
assert handler.index("config.certHosts.includes(certHost)") < handler.index('"/v1/notifications/verify-webhook-signature"')
assert 'if(!webhookId)throw Error("paypal_webhook_id_missing")' in handler
for header in (
    "PAYPAL-AUTH-ALGO",
    "PAYPAL-CERT-URL",
    "PAYPAL-TRANSMISSION-ID",
    "PAYPAL-TRANSMISSION-SIG",
    "PAYPAL-TRANSMISSION-TIME",
):
    assert f'req.headers.get("{header}")' in handler
assert "Object.values(headers).some(value=>!value)" in handler
assert '"/v1/notifications/verify-webhook-signature"' in handler
assert 'verification.verification_status!=="SUCCESS"' in handler
assert 'throw Error("invalid_paypal_webhook_signature")' in handler

# No event is marked received until after PayPal signature verification succeeds.
verify_at = handler.index('verification.verification_status!=="SUCCESS"')
insert_at = handler.index("INSERT OR IGNORE INTO avr_webhook_events(provider,event_id)")
assert verify_at < insert_at
assert "provider='paypal'" in handler
assert "if(existing)return {received:true,verified:true,duplicate:true" in handler
assert "processed:false" in handler

# Health reporting must reflect the selected environment's webhook binding.
assert "paypalWebhook:!!paypalConfig(env).webhookId" in worker
assert 'path==="/api/paypal/webhook"&&req.method==="POST"' in worker

print("PASS: sandbox/live webhook selection, missing-ID and signature fail-closed guards, post-verification event recording, and duplicate guard.")
print("LIMIT: static source contract only; no PayPal Sandbox/Live API call or signed webhook was executed.")
