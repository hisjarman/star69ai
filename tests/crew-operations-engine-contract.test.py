from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
WORKER=(ROOT/"cloudflare"/"platform-worker.js").read_text(encoding="utf-8")
HTML=(ROOT/"client"/"index.html").read_text(encoding="utf-8")
JS=(ROOT/"client"/"client.js").read_text(encoding="utf-8")
ADMIN_HTML=(ROOT/"admin"/"index.html").read_text(encoding="utf-8")
ADMIN_JS=(ROOT/"admin"/"admin.js").read_text(encoding="utf-8")
SQL=(ROOT/"cloudflare"/"migrations"/"20261205_crew_operations_engine.sql").read_text(encoding="utf-8")
for route in ("/api/client/crew/tasks","/api/admin/crew/tasks"):
 assert route in WORKER, f"missing {route}"
for role in ("eli","dex","guardian","relay"):
 assert f'data-crew-run="{role}:' in HTML, f"missing {role} task control"
assert "customerFor(u,env)" in WORKER
assert "WHERE customer_id=?" in WORKER
assert "approved_for_human_execution" in WORKER
assert "human_fulfillment_only" in WORKER
assert "avr_crew_task_events_no_update" in SQL
assert "DROP TRIGGER IF EXISTS avr_crew_task_events_no_delete" in (ROOT/"cloudflare"/"migrations"/"20261205_crew_operations_engine_retention.sql").read_text(encoding="utf-8")
assert 'api("/api/client/crew/tasks"' in JS
assert "idempotencyKey" in JS and "Promise.allSettled" in JS
assert 'data-tab="crew-operations"' in ADMIN_HTML
assert 'id="tab-crew-operations"' in ADMIN_HTML
assert 'api("/api/admin/crew/tasks")' in ADMIN_JS
assert "loadCrewOperationsAdmin" in ADMIN_JS
# Ensure customer-provided values cannot select arbitrary role tool names.
assert 'if(taskType!=="managed_change_request"&&!(allowed[role]||[]).includes(taskType))' in WORKER
print("Crew operations engine contract: PASS")
