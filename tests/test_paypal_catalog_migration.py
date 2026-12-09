import sqlite3
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIGRATION = ROOT / "cloudflare/migrations/20261209_beginner_membership_49_200.sql"

CATALOG_SCHEMA = """
CREATE TABLE avr_billing_catalog (
  catalog_key TEXT PRIMARY KEY,
  item_type TEXT NOT NULL,
  display_name TEXT NOT NULL,
  description TEXT NOT NULL DEFAULT '',
  billing_type TEXT NOT NULL,
  amount_cents INTEGER,
  currency TEXT NOT NULL DEFAULT 'usd',
  interval_unit TEXT,
  interval_count INTEGER,
  minutes_granted INTEGER NOT NULL DEFAULT 0,
  stripe_product_id TEXT,
  stripe_price_id TEXT,
  status TEXT NOT NULL DEFAULT 'draft',
  is_public INTEGER NOT NULL DEFAULT 0,
  commissionable INTEGER NOT NULL DEFAULT 0,
  sort_order INTEGER NOT NULL DEFAULT 0,
  version INTEGER NOT NULL DEFAULT 1,
  metadata_json TEXT NOT NULL DEFAULT '{}',
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  CHECK((billing_type='recurring' AND interval_unit IS NOT NULL AND interval_count IS NOT NULL) OR (billing_type<>'recurring' AND interval_unit IS NULL AND interval_count IS NULL)),
  CHECK(commissionable=0 OR item_type='membership'),
  CHECK(status<>'active' OR (amount_cents IS NOT NULL AND stripe_product_id IS NOT NULL AND stripe_price_id IS NOT NULL)),
  CHECK(is_public=0 OR (status='active' AND amount_cents IS NOT NULL AND stripe_product_id IS NOT NULL AND stripe_price_id IS NOT NULL))
);
"""

class PaypalCatalogMigrationTests(unittest.TestCase):
    def test_apollo_paypal_catalog_migration_is_valid_without_stripe_ids(self):
        db = sqlite3.connect(":memory:")
        try:
            db.executescript(CATALOG_SCHEMA)
            db.executescript(MIGRATION.read_text(encoding="utf-8"))
            row = db.execute(
                "SELECT amount_cents,minutes_granted,stripe_product_id,stripe_price_id,status,is_public,commissionable "
                "FROM avr_billing_catalog WHERE catalog_key='membership_beginner'"
            ).fetchone()
            self.assertEqual(row, (4900, 200, None, None, "draft", 0, 0))
        finally:
            db.close()

if __name__ == "__main__":
    unittest.main()
