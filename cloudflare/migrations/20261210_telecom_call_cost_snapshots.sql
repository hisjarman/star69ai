-- Immutable Retell call-cost snapshots. Retell reports combined_cost in cents.
-- A transferred call's call_ended/call_analyzed snapshot is provisional: the
-- transfer leg may continue accruing telephony charges. transfer_ended provides
-- the later cumulative call_cost snapshot. Reconciliation must use the latest
-- provider snapshot for a call, never sum snapshots from the same call.
CREATE TABLE IF NOT EXISTS avr_telecom_call_cost_snapshots (
  snapshot_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  call_id TEXT NOT NULL,
  agent_id TEXT,
  phone_number TEXT,
  provider TEXT NOT NULL DEFAULT 'retell' CHECK(provider='retell'),
  event_type TEXT NOT NULL
    CHECK(event_type IN ('call_ended','call_analyzed','transfer_ended')),
  provider_cost_cents INTEGER NOT NULL CHECK(provider_cost_cents >= 0),
  provider_cost_micros INTEGER NOT NULL CHECK(provider_cost_micros >= 0),
  total_duration_seconds REAL CHECK(total_duration_seconds IS NULL OR total_duration_seconds >= 0),
  transfer_end_timestamp INTEGER,
  snapshot_stage TEXT NOT NULL CHECK(snapshot_stage IN ('provisional','final')),
  product_costs_json TEXT NOT NULL DEFAULT '[]',
  source_event_key TEXT NOT NULL UNIQUE,
  idempotency_key TEXT NOT NULL UNIQUE,
  metadata_json TEXT NOT NULL DEFAULT '{}',
  received_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_telecom_call_cost_snapshots_customer_call_idx
  ON avr_telecom_call_cost_snapshots(customer_id,call_id,received_at DESC);
CREATE INDEX IF NOT EXISTS avr_telecom_call_cost_snapshots_call_latest_idx
  ON avr_telecom_call_cost_snapshots(call_id,received_at DESC);

CREATE TRIGGER IF NOT EXISTS avr_telecom_call_cost_snapshots_no_update
  BEFORE UPDATE ON avr_telecom_call_cost_snapshots
  BEGIN SELECT RAISE(ABORT,'Retell cost snapshots are append-only'); END;
CREATE TRIGGER IF NOT EXISTS avr_telecom_call_cost_snapshots_no_delete
  BEFORE DELETE ON avr_telecom_call_cost_snapshots
  BEGIN SELECT RAISE(ABORT,'Retell cost snapshots are retained for audit'); END;
