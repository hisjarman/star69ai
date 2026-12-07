-- Star69AI setup fee correction: new customer charges are $69.69 (6,969 cents).
-- Preserve completed $69.00 legacy payments as historical evidence; retire pending $69.00 orders.
-- No customer balances, membership prices, or completed payment records are changed.
DROP INDEX IF EXISTS idx_customer_setup_fee_one_pending;
DROP INDEX IF EXISTS idx_customer_setup_fee_status;

ALTER TABLE avr_customer_setup_fee_payments RENAME TO avr_customer_setup_fee_payments_legacy;

CREATE TABLE avr_customer_setup_fee_payments (
  payment_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id),
  amount_cents INTEGER NOT NULL CHECK (amount_cents IN (6900,6969)),
  currency TEXT NOT NULL DEFAULT 'usd' CHECK (currency = 'usd'),
  status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','paid','failed','canceled')),
  paypal_order_id TEXT UNIQUE,
  paypal_capture_id TEXT UNIQUE,
  idempotency_key TEXT NOT NULL UNIQUE,
  failure_reason TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  paid_at TEXT
);

INSERT INTO avr_customer_setup_fee_payments (
  payment_id, customer_id, amount_cents, currency, status, paypal_order_id,
  paypal_capture_id, idempotency_key, failure_reason, created_at, updated_at, paid_at
)
SELECT
  payment_id, customer_id, amount_cents, currency,
  CASE WHEN status='pending' AND amount_cents=6900 THEN 'canceled' ELSE status END,
  CASE WHEN status='pending' AND amount_cents=6900 THEN NULL ELSE paypal_order_id END,
  paypal_capture_id, idempotency_key,
  CASE WHEN status='pending' AND amount_cents=6900 THEN 'setup_fee_updated_to_69_69' ELSE failure_reason END,
  created_at, strftime('%Y-%m-%dT%H:%M:%fZ','now'), paid_at
FROM avr_customer_setup_fee_payments_legacy;

DROP TABLE avr_customer_setup_fee_payments_legacy;

CREATE UNIQUE INDEX idx_customer_setup_fee_one_pending
  ON avr_customer_setup_fee_payments(customer_id)
  WHERE status = 'pending';
CREATE INDEX idx_customer_setup_fee_status
  ON avr_customer_setup_fee_payments(status, created_at);

UPDATE avr_billing_catalog
SET metadata_json=replace(metadata_json,'"setup_fee_cents":6900','"setup_fee_cents":6969'),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE metadata_json LIKE '%"setup_fee_cents":6900%';
