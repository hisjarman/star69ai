-- Store the exact customer-approved recurring price for each additional number.
-- Stripe renewal invoice items must use this frozen approved price, not a later estimate.
ALTER TABLE avr_customer_phone_numbers
  ADD COLUMN customer_monthly_price_cents INTEGER
  CHECK(customer_monthly_price_cents IS NULL OR customer_monthly_price_cents >= 0);
