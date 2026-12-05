-- Founder-approved draft prices for the complete minute-bundle ladder.
-- This migration only updates draft, non-public catalog rows. It does not
-- create Stripe Prices, publish catalog items, or enable checkout.

UPDATE avr_billing_catalog
SET amount_cents = 2450,
    metadata_json = json_set(COALESCE(metadata_json, '{}'),
      '$.price_status', 'founder_approved_margin_and_provider_setup_pending',
      '$.unit_price_cents_per_minute', 49),
    updated_at = strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key = 'minutes_50' AND item_type = 'minute_bundle'
  AND minutes_granted = 50 AND currency = 'usd'
  AND status = 'draft' AND is_public = 0;

UPDATE avr_billing_catalog
SET amount_cents = 4500,
    metadata_json = json_set(COALESCE(metadata_json, '{}'),
      '$.price_status', 'founder_approved_margin_and_provider_setup_pending',
      '$.unit_price_cents_per_minute', 45),
    updated_at = strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key = 'minutes_100' AND item_type = 'minute_bundle'
  AND minutes_granted = 100 AND currency = 'usd'
  AND status = 'draft' AND is_public = 0;

UPDATE avr_billing_catalog
SET amount_cents = 11000,
    metadata_json = json_set(COALESCE(metadata_json, '{}'),
      '$.price_status', 'founder_approved_margin_and_provider_setup_pending',
      '$.unit_price_cents_per_minute', 37),
    updated_at = strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key = 'minutes_300' AND item_type = 'minute_bundle'
  AND minutes_granted = 300 AND currency = 'usd'
  AND status = 'draft' AND is_public = 0;

UPDATE avr_billing_catalog
SET amount_cents = 16000,
    metadata_json = json_set(COALESCE(metadata_json, '{}'),
      '$.price_status', 'founder_approved_margin_and_provider_setup_pending',
      '$.unit_price_cents_per_minute', 27),
    updated_at = strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key = 'minutes_600' AND item_type = 'minute_bundle'
  AND minutes_granted = 600 AND currency = 'usd'
  AND status = 'draft' AND is_public = 0;

UPDATE avr_billing_catalog
SET amount_cents = 25000,
    metadata_json = json_set(COALESCE(metadata_json, '{}'),
      '$.price_status', 'founder_approved_margin_and_provider_setup_pending',
      '$.unit_price_cents_per_minute', 21),
    updated_at = strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key = 'minutes_1200' AND item_type = 'minute_bundle'
  AND minutes_granted = 1200 AND currency = 'usd'
  AND status = 'draft' AND is_public = 0;

INSERT OR IGNORE INTO avr_billing_catalog
(catalog_key,item_type,display_name,description,billing_type,amount_cents,currency,
 interval_unit,interval_count,minutes_granted,status,is_public,commissionable,
 sort_order,metadata_json)
VALUES
('minutes_2500','minute_bundle','2,500-minute bundle',
 'One-time purchased voice-minute service bundle.','one_time',47500,'usd',
 NULL,NULL,2500,'draft',0,0,160,
 '{"price_status":"founder_approved_margin_and_provider_setup_pending","unit_price_cents_per_minute":19}');
