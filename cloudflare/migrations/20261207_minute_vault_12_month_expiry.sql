-- Purchased Minute Vault credits expire 12 calendar months after the successful purchase.
-- Existing monthly included allowances retain their separate end-of-period expiry.
-- The production billing database was verified to contain no bundle purchase rows before this migration.
ALTER TABLE avr_minute_bundle_purchases ADD COLUMN expires_at TEXT;
ALTER TABLE avr_minute_bundle_purchases ADD COLUMN available_seconds INTEGER NOT NULL DEFAULT 0 CHECK (available_seconds >= 0);
ALTER TABLE avr_minute_bundle_purchases ADD COLUMN reserved_seconds INTEGER NOT NULL DEFAULT 0 CHECK (reserved_seconds >= 0);
ALTER TABLE avr_minute_bundle_purchases ADD COLUMN consumed_seconds INTEGER NOT NULL DEFAULT 0 CHECK (consumed_seconds >= 0);
ALTER TABLE avr_minute_bundle_purchases ADD COLUMN expired_seconds INTEGER NOT NULL DEFAULT 0 CHECK (expired_seconds >= 0);

UPDATE avr_minute_bundle_purchases
SET expires_at = strftime('%Y-%m-%dT%H:%M:%fZ', COALESCE(purchased_at, created_at), '+12 months'),
    available_seconds = CASE WHEN status = 'paid' THEN seconds_granted ELSE 0 END
WHERE expires_at IS NULL;

CREATE INDEX IF NOT EXISTS avr_minute_bundle_purchases_expiry_idx
  ON avr_minute_bundle_purchases(customer_id, status, expires_at, available_seconds);

CREATE TABLE IF NOT EXISTS avr_minute_bundle_reservations (
  call_id TEXT NOT NULL,
  purchase_id TEXT NOT NULL REFERENCES avr_minute_bundle_purchases(purchase_id) ON DELETE RESTRICT,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  reserved_seconds INTEGER NOT NULL CHECK (reserved_seconds > 0),
  status TEXT NOT NULL CHECK (status IN ('reserved','settled','released','expired')),
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  PRIMARY KEY (call_id, purchase_id)
);

CREATE INDEX IF NOT EXISTS avr_minute_bundle_reservations_customer_status_idx
  ON avr_minute_bundle_reservations(customer_id, status, created_at);

-- Keep the public catalog aligned with the single monthly membership offer.
UPDATE avr_billing_catalog SET status='retired', is_public=0, updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key IN ('membership_prepaid_6','membership_prepaid_12') AND status='draft';

UPDATE avr_billing_catalog
SET description='Retired. This prepaid membership offer is no longer available for purchase.',
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key IN ('membership_prepaid_6','membership_prepaid_12');

UPDATE avr_billing_catalog
SET description='One-time purchase. Expires 12 months after successful purchase; oldest-expiring credits are consumed first.',
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE item_type='minute_bundle' AND minutes_granted IN (100,300,600);
