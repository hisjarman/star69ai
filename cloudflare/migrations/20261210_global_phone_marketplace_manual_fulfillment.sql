-- Global phone marketplace with manual Star69AI fulfillment.
-- No provider purchase or customer charge is performed by these tables/routes.
CREATE TABLE IF NOT EXISTS avr_phone_number_orders (
  id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL,
  selected_number TEXT NOT NULL,
  country_code TEXT NOT NULL,
  number_type TEXT NOT NULL,
  locality TEXT,
  region TEXT,
  capabilities_json TEXT NOT NULL DEFAULT '{}',
  address_requirements TEXT NOT NULL DEFAULT 'unknown',
  provider_monthly_cents INTEGER NOT NULL,
  provider_currency TEXT NOT NULL DEFAULT 'USD',
  star69_monthly_cents INTEGER,
  quote_expires_at TEXT,
  customer_note TEXT,
  status TEXT NOT NULL DEFAULT 'requested',
  admin_note TEXT,
  provider_number_sid TEXT,
  assigned_agent_id TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  updated_at TEXT NOT NULL DEFAULT (datetime('now')),
  quoted_at TEXT,
  accepted_at TEXT,
  purchased_at TEXT,
  activated_at TEXT,
  UNIQUE(customer_id, selected_number, status)
);
CREATE INDEX IF NOT EXISTS idx_phone_number_orders_status_created
  ON avr_phone_number_orders(status, created_at);
CREATE INDEX IF NOT EXISTS idx_phone_number_orders_customer_created
  ON avr_phone_number_orders(customer_id, created_at);
CREATE INDEX IF NOT EXISTS idx_phone_number_orders_number
  ON avr_phone_number_orders(selected_number);
