import json
import sqlite3
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIGRATION = ROOT / "cloudflare/migrations/20261208_customer_minute_balance_cap_5000.sql"

BASE_SCHEMA = """
CREATE TABLE avr_customers (id TEXT PRIMARY KEY);
CREATE TABLE avr_minute_balances (
  customer_id TEXT PRIMARY KEY, available_seconds INTEGER NOT NULL DEFAULT 0,
  reserved_seconds INTEGER NOT NULL DEFAULT 0, disputed_seconds INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE avr_included_minute_periods (
  customer_id TEXT NOT NULL, status TEXT NOT NULL, ends_at TEXT NOT NULL,
  available_seconds INTEGER NOT NULL DEFAULT 0, reserved_seconds INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE avr_customer_memberships (
  customer_id TEXT NOT NULL, membership_key TEXT NOT NULL, status TEXT NOT NULL,
  current_period_end TEXT, updated_at TEXT NOT NULL
);
CREATE TABLE avr_billing_catalog (catalog_key TEXT PRIMARY KEY, minutes_granted INTEGER NOT NULL);
CREATE TABLE avr_billing_checkout_intents (
  customer_id TEXT NOT NULL, status TEXT NOT NULL, expires_at TEXT, price_snapshot_json TEXT NOT NULL
);
CREATE TABLE avr_customer_auto_topup_attempts (
  customer_id TEXT NOT NULL, status TEXT NOT NULL, total_minutes INTEGER NOT NULL
);
"""

class MinuteCommitmentCapTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.db.executescript(BASE_SCHEMA)
        self.db.executescript(MIGRATION.read_text(encoding="utf-8"))
        self.db.execute("INSERT INTO avr_customers(id) VALUES('customer-a')")
        self.db.execute("INSERT INTO avr_customers(id) VALUES('customer-b')")

    def tearDown(self):
        self.db.close()

    def add_pending_bundle(self, customer_id, minutes):
        snapshot = json.dumps({"bundle": {"totalMinutes": minutes}})
        self.db.execute(
            "INSERT INTO avr_billing_checkout_intents(customer_id,status,expires_at,price_snapshot_json) VALUES(?,'pending',NULL,?)",
            (customer_id, snapshot),
        )

    def test_pending_checkout_exactly_at_cap_is_allowed_and_next_minute_rejected(self):
        self.db.execute("INSERT INTO avr_billing_catalog(catalog_key,minutes_granted) VALUES('apollo',4340)")
        self.db.execute(
            "INSERT INTO avr_customer_memberships(customer_id,membership_key,status,current_period_end,updated_at) VALUES('customer-a','apollo','active',NULL,'2026-12-09T00:00:00Z')"
        )
        self.add_pending_bundle("customer-a", 660)
        with self.assertRaisesRegex(sqlite3.IntegrityError, "customer_minute_balance_limit_exceeded"):
            self.add_pending_bundle("customer-a", 1)

    def test_one_customers_pending_minutes_do_not_consume_another_customers_capacity(self):
        self.add_pending_bundle("customer-a", 5000)
        self.add_pending_bundle("customer-b", 5000)
        with self.assertRaisesRegex(sqlite3.IntegrityError, "customer_minute_balance_limit_exceeded"):
            self.add_pending_bundle("customer-a", 1)

    def test_balance_exactly_at_cap_is_allowed_and_over_cap_update_rejected(self):
        self.db.execute(
            "INSERT INTO avr_minute_balances(customer_id,available_seconds,reserved_seconds,disputed_seconds) VALUES('customer-b',299940,60,0)"
        )
        with self.assertRaisesRegex(sqlite3.IntegrityError, "customer_minute_balance_limit_exceeded"):
            self.db.execute(
                "UPDATE avr_minute_balances SET available_seconds=300000 WHERE customer_id='customer-b'"
            )

    def test_reserved_and_disputed_seconds_count_toward_cap(self):
        self.db.execute(
            "INSERT INTO avr_minute_balances(customer_id,available_seconds,reserved_seconds,disputed_seconds) VALUES('customer-b',299880,60,60)"
        )
        with self.assertRaisesRegex(sqlite3.IntegrityError, "customer_minute_balance_limit_exceeded"):
            self.db.execute(
                "UPDATE avr_minute_balances SET available_seconds=299940 WHERE customer_id='customer-b'"
            )

if __name__ == "__main__":
    unittest.main()
