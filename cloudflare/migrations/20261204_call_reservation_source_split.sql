-- Persist the source split for each active call reservation so included
-- minutes can be released/settled independently from purchased Minute Vault time.
ALTER TABLE avr_minute_reservations ADD COLUMN included_period_id TEXT;
ALTER TABLE avr_minute_reservations ADD COLUMN included_reserved_seconds INTEGER NOT NULL DEFAULT 0 CHECK(included_reserved_seconds >= 0);
ALTER TABLE avr_minute_reservations ADD COLUMN bundle_reserved_seconds INTEGER NOT NULL DEFAULT 0 CHECK(bundle_reserved_seconds >= 0);
CREATE INDEX IF NOT EXISTS avr_minute_reservations_included_period_idx
  ON avr_minute_reservations(included_period_id,status);
