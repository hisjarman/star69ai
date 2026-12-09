-- Star69AI authoritative pricing model, approved 2026-12-08.
-- New purchases use any whole-minute quantity at $0.33/base minute.
-- Purchases of 600+ base minutes earn a 10% bonus. Purchased/bonus credits never expire.
-- The 5,000-minute combined customer cap is enforced before payment.
UPDATE avr_billing_catalog
SET amount_cents=0,
    display_name='Retired legacy minute bundle',
    status='retired',
    is_public=0,
    stripe_product_id=NULL,
    stripe_price_id=NULL,
    description='Retired. Do not reactivate. Superseded by the December 8, 2026 custom-quantity Minute Vault pricing model.',
    metadata_json='{"retired":true,"reason":"superseded_by_december_8_2026_custom_minute_pricing","do_not_reactivate":true}',
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE item_type='minute_bundle' AND catalog_key<>'custom_minutes';

UPDATE avr_billing_catalog
SET display_name='Custom Minute Top-Up',
    description='Custom one-time Minute Vault purchase. Any whole-minute quantity at $0.33 per base minute. One purchase of 600+ base minutes receives 10% bonus minutes. Purchased and bonus minutes never expire. 5,000-minute total account cap enforced before payment.',
    amount_cents=33,
    minutes_granted=1,
    status='active',
    is_public=1,
    metadata_json='{"pricing_model_version":"2026-12-08.1","source_of_truth":"2026-12-08 founder-approved pricing","purchase_type":"one_time","price_per_minute_cents":33,"bonus_percent":10,"bonus_threshold_minutes":600,"expiry":"never","custom_quantity":true,"maximum_customer_balance_minutes":5000,"enforce_capacity_before_capture":true}',
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='custom_minutes' AND item_type='minute_bundle';

UPDATE avr_billing_catalog
SET metadata_json=json_set(COALESCE(metadata_json,'{}'),
  '$.pricing_model_version','2026-12-08.1',
  '$.source_of_truth','2026-12-08 founder-approved pricing'),
  updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key IN ('membership_starter','membership_growth','membership_scale');

-- Existing purchased lots are converted to non-expiring lots. The production
-- preflight for this migration found no existing purchase rows.
UPDATE avr_minute_bundle_purchases
SET expires_at=NULL,updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE status='paid' AND expires_at IS NOT NULL;


-- Permanently prohibit new fixed-size minute bundles and reactivation of retired rows.
CREATE TRIGGER IF NOT EXISTS avr_billing_catalog_no_fixed_minute_bundle_insert
BEFORE INSERT ON avr_billing_catalog
WHEN NEW.item_type='minute_bundle' AND NEW.catalog_key<>'custom_minutes'
BEGIN
  SELECT RAISE(ABORT,'fixed_minute_bundles_not_supported');
END;

CREATE TRIGGER IF NOT EXISTS avr_billing_catalog_no_fixed_minute_bundle_reactivation
BEFORE UPDATE OF catalog_key,item_type,status,is_public,amount_cents ON avr_billing_catalog
WHEN OLD.item_type='minute_bundle'
 AND OLD.catalog_key<>'custom_minutes'
 AND (
   NEW.item_type<>'minute_bundle'
   OR NEW.catalog_key<>OLD.catalog_key
   OR NEW.status<>'retired'
   OR NEW.is_public<>0
   OR NEW.amount_cents<>0
 )
BEGIN
  SELECT RAISE(ABORT,'retired_minute_bundle_do_not_reactivate');
END;
