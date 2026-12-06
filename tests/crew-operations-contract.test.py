from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "client" / "index.html").read_text(encoding="utf-8")
JS = (ROOT / "client" / "client.js").read_text(encoding="utf-8")
WORKER = (ROOT / "cloudflare" / "platform-worker.js").read_text(encoding="utf-8")

# The four crew roles must have live status and an actionable route.
for role in ("eli", "dex", "guardian", "relay"):
    assert f'id="crew-{role}-status"' in HTML, f"missing {role} live status"
assert 'id="crew-ask-eli"' in HTML
for page in ("intelligence", "call-shield", "phone-numbers"):
    assert f'data-page="{page}"' in HTML, f"missing route to {page}"

# The Crew Directory reads only the existing authenticated customer APIs.
for endpoint in (
    "/api/client/intelligence",
    "/api/client/call-shield",
    "/api/client/phone-number-orders",
):
    assert endpoint in JS, f"missing client call to {endpoint}"
    assert f'path==="{endpoint}"' in WORKER, f"missing Worker route {endpoint}"

assert 'if(page==="crew")loadCrewOperations();' in JS
assert 'Promise.allSettled([' in JS
print("Crew operations contract: PASS")
