-- Retell-managed number requests with manual Star69AI fulfillment.
-- Retell is the sole phone-number provider. Customers request a supported country/area code;
-- Solomon purchases the number in Retell, then records and assigns it here.
-- No number purchase, provider API mutation, or customer charge is performed by this migration.
CREATE TABLE IF NOT EXISTS avr_phone_number_orders (
  id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL,
  requested_country_code TEXT NOT NULL DEFAULT 'US' CHECK (requested_country_code IN ('US','CA')),
  requested_area_code TEXT,
  requested_number_type TEXT NOT NULL DEFAULT 'local' CHECK (requested_number_type IN ('local','toll_free')) CHECK (requested_number_type <> 'toll_free' OR requested_country_code='US'),
  number_preference TEXT,
  provider_monthly_cents INTEGER,
  provider_currency TEXT NOT NULL DEFAULT 'USD',
  star69_monthly_cents INTEGER,
  quote_expires_at TEXT,
  customer_note TEXT,
  status TEXT NOT NULL DEFAULT 'requested' CHECK (status IN ('requested','reviewing','quoted','customer_approved','awaiting_purchase','purchased','assignment_pending','active','declined','cancelled','failed')),
  admin_note TEXT,
  customer_message TEXT,
  purchased_number TEXT,
  provider_number_id TEXT,
  assigned_agent_id TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  updated_at TEXT NOT NULL DEFAULT (datetime('now')),
  quoted_at TEXT,
  accepted_at TEXT,
  purchased_at TEXT,
  activated_at TEXT,
  billing_confirmed_at TEXT,
  inbound_test_passed_at TEXT
);
CREATE INDEX IF NOT EXISTS idx_phone_number_orders_status_created
  ON avr_phone_number_orders(status, created_at);
CREATE INDEX IF NOT EXISTS idx_phone_number_orders_customer_created
  ON avr_phone_number_orders(customer_id, created_at);
CREATE INDEX IF NOT EXISTS idx_phone_number_orders_purchased_number
  ON avr_phone_number_orders(purchased_number);
CREATE UNIQUE INDEX IF NOT EXISTS idx_phone_number_orders_one_open_per_customer
  ON avr_phone_number_orders(customer_id)
  WHERE status NOT IN ('active','declined','cancelled','failed');
