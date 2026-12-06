import json, sqlite3
from pathlib import Path

schema = json.loads(Path("cloudflare/staging-schema.json").read_text(encoding="utf-8"))
db = sqlite3.connect(":memory:")
db.execute("PRAGMA foreign_keys = ON")
for item in schema["objects"]:
    try:
        db.execute(item["sql"])
    except sqlite3.Error as exc:
        raise SystemExit(f"Staging schema invalid at {item['type']} {item['name']}: {exc}")
names = {row[0] for row in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
required = {"avr_customers", "avr_agents", "avr_calls", "avr_numbers", "avr_demo_requests",
            "avr_billing_catalog", "avr_billing_checkout_intents", "avr_minute_reservations",
            "avr_account_lifecycle_requests"}
missing = sorted(required - names)
if missing:
    raise SystemExit("Staging schema missing required tables: " + ", ".join(missing))
if any(db.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0] for name in names if not name.startswith("sqlite_")):
    raise SystemExit("Staging baseline unexpectedly contains rows")
print(f"Validated {len(schema['objects'])} isolated schema objects and {len(names)} tables in memory.")
