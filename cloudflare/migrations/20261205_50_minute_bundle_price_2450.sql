-- Founder-approved 50-minute bundle price: $24.50 ($0.49/min).
-- Keep the catalog row draft and non-public until Stripe setup and launch gates pass.
UPDATE avr_billing_catalog
SET amount_cents = 2450,
    metadata_json = json_set(
      COALESCE(metadata_json, '{}'),
      '$.price_status', 'founder_approved_provider_setup_pending',
      '$.unit_price_cents_per_minute', 49
    ),
    updated_at = strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key = 'minutes_50'
  AND item_type = 'minute_bundle'
  AND minutes_granted = 50
  AND currency = 'usd'
  AND status = 'draft'
  AND is_public = 0;
