-- Persist whether a quoted Retell number consumes the membership's included standard-number benefit.
-- The flag is frozen into the customer-approved quote and reused at activation.
ALTER TABLE avr_phone_number_orders
  ADD COLUMN included_standard_number INTEGER NOT NULL DEFAULT 0
  CHECK(included_standard_number IN (0,1));
