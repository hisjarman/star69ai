from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
WORKER=(ROOT/"cloudflare"/"platform-worker.js").read_text(encoding="utf-8")
HTML=(ROOT/"client"/"index.html").read_text(encoding="utf-8")
JS=(ROOT/"client"/"client.js").read_text(encoding="utf-8")
SQL=(ROOT/"cloudflare"/"migrations"/"20261205_crew_operations_engine.sql").read_text(encoding="utf-8")
for route in ("/api/client/crew/tasks","/api/admin/crew/tasks"):
 assert route in WORKER, f"missing {route}"
for role in ("eli","dex","guardian","relay"):
 assert f'data-crew-run="{role}:' in HTML, f"missing {role} task control"
assert "customerFor(u,env)" in WORKER
assert "WHERE customer_id=?" in WORKER
assert "approved_for_human_execution" in WORKER
assert "human_fulfillment_only" in WORKER
assert "avr_crew_task_events_no_update" in SQL and "avr_crew_task_events_no_delete" in SQL
assert 'api("/api/client/crew/tasks"' in JS
assert "idempotencyKey" in JS and "Promise.allSettled" in JS
print("Crew operations engine contract: PASS")
