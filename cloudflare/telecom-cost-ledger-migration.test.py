import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE_MIGRATION = ROOT / "migrations" / "20261210_telecom_cost_ledger_and_consent.sql"
SNAPSHOT_MIGRATION = ROOT / "migrations" / "20261210_telecom_call_cost_snapshots.sql"

db = sqlite3.connect(":memory:")
db.execute("PRAGMA foreign_keys = ON")
db.execute("CREATE TABLE avr_customers (id TEXT PRIMARY KEY)")
db.execute("INSERT INTO avr_customers(id) VALUES ('customer-1')")
db.executescript(BASE_MIGRATION.read_text(encoding="utf-8"))
db.executescript(SNAPSHOT_MIGRATION.read_text(encoding="utf-8"))

tables = {
    row[0] for row in db.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    )
}
required = {
    "avr_customer_phone_numbers",
    "avr_telecom_cost_events",
    "avr_customer_telecom_billing_preferences",
    "avr_telecom_invoice_batches",
    "avr_telecom_call_cost_snapshots",
}
assert required.issubset(tables), f"Missing migration tables: {required - tables}"

db.execute(
    """INSERT INTO avr_telecom_call_cost_snapshots
    (snapshot_id, customer_id, call_id, provider, event_type,
     provider_cost_cents, provider_cost_micros, snapshot_stage, source_event_key, idempotency_key)
    VALUES ('s1','customer-1','call-1','retell','call_ended',73,73000000,'final','retell:call_ended:call-1','retell:call_ended:call-1')"""
)
try:
    db.execute("UPDATE avr_telecom_call_cost_snapshots SET provider_cost_cents=99 WHERE snapshot_id='s1'")
    raise AssertionError("Cost snapshot update unexpectedly succeeded")
except sqlite3.IntegrityError:
    pass
try:
    db.execute("DELETE FROM avr_telecom_call_cost_snapshots WHERE snapshot_id='s1'")
    raise AssertionError("Cost snapshot delete unexpectedly succeeded")
except sqlite3.IntegrityError:
    pass

try:
    db.execute(
        """INSERT INTO avr_telecom_call_cost_snapshots
        (snapshot_id, customer_id, call_id, provider, event_type,
         provider_cost_cents, provider_cost_micros, snapshot_stage, source_event_key, idempotency_key)
        VALUES ('s2','customer-1','call-1','retell','call_ended',73,73000000,'final','retell:call_ended:call-1','retell:call_ended:call-1')"""
    )
    raise AssertionError("Duplicate provider event was not rejected")
except sqlite3.IntegrityError:
    pass

print("PASS: telecom migration creates required tables, enforces append-only snapshots, and rejects duplicate event keys.")
