from pathlib import Path

source = Path("cloudflare/platform-worker.js").read_text(encoding="utf-8")
start = source.index("async function screenInboundCaller(")
end = source.index("async function retellInboundWebhook(", start)
screening = source[start:end]

assert 'return {blocked:true,reason:"screening_unavailable"}' in screening, "screening errors must reject inbound calls"
assert 'blocked:prior.decision!=="allowed"' in screening, "unknown prior decisions must fail closed"
assert 'blocked:duplicate?.decision!=="allowed"' in screening, "unknown duplicate decisions must fail closed"
assert 'if(screening.blocked)return {call_inbound:{reject:true}};' in source, "inbound handler must reject when screening blocks"
assert "call_shield_screening_unavailable" in screening, "screening failures must remain observable"
print("Call Shield fail-closed contract checks passed.")
