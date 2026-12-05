-- Production release migration for the founder-approved Star69AI bundle ladder.
-- The Stripe products/prices referenced below were created and verified in LIVE mode.
-- Apply only to the production D1 catalog paired with the live Stripe account.
-- Customer-controlled billing launch approval is a separate Worker secret binding.
-- No tax is added by this catalog migration; Checkout currently does not enable automatic_tax.

UPDATE avr_billing_catalog
SET amount_cents=2450,
    stripe_product_id='prod_VjCf6O8RVSW1IS',
    stripe_price_id='price_1UjJbrHY3UnchZwdI2YKQpvC',
    status='active',is_public=1,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),
      '$.price_status','live','$.unit_price_cents_per_minute',49),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='minutes_50' AND item_type='minute_bundle'
  AND minutes_granted=50 AND currency='usd';

UPDATE avr_billing_catalog
SET amount_cents=4500,
    stripe_product_id='prod_VjCfDrmB00euM8',
    stripe_price_id='price_1UjJbtHY3UnchZwduNjsipZ3',
    status='active',is_public=1,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),
      '$.price_status','live','$.unit_price_cents_per_minute',45),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='minutes_100' AND item_type='minute_bundle'
  AND minutes_granted=100 AND currency='usd';

UPDATE avr_billing_catalog
SET amount_cents=11000,
    stripe_product_id='prod_VjCf0psoH0LLLK',
    stripe_price_id='price_1UjJbvHY3UnchZwdyFWrzzGL',
    status='active',is_public=1,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),
      '$.price_status','live','$.unit_price_cents_per_minute',37),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='minutes_300' AND item_type='minute_bundle'
  AND minutes_granted=300 AND currency='usd';

UPDATE avr_billing_catalog
SET amount_cents=16000,
    stripe_product_id='prod_VjCfWuD5xecohh',
    stripe_price_id='price_1UjJbxHY3UnchZwd0azxrlom',
    status='active',is_public=1,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),
      '$.price_status','live','$.unit_price_cents_per_minute',27),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='minutes_600' AND item_type='minute_bundle'
  AND minutes_granted=600 AND currency='usd';

UPDATE avr_billing_catalog
SET amount_cents=25000,
    stripe_product_id='prod_VjCfjhnfZxCqqC',
    stripe_price_id='price_1UjJbzHY3UnchZwdpnLAtpzb',
    status='active',is_public=1,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),
      '$.price_status','live','$.unit_price_cents_per_minute',21),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='minutes_1200' AND item_type='minute_bundle'
  AND minutes_granted=1200 AND currency='usd';

INSERT OR IGNORE INTO avr_billing_catalog
(catalog_key,item_type,display_name,description,billing_type,amount_cents,currency,
 interval_unit,interval_count,minutes_granted,stripe_product_id,stripe_price_id,
 status,is_public,commissionable,sort_order,metadata_json)
VALUES
('minutes_2500','minute_bundle','2,500-minute bundle',
 'One-time purchased voice-minute service bundle.','one_time',47500,'usd',
 NULL,NULL,2500,'prod_VkpGS1Lb20i1Yu','price_1UjJc0HY3UnchZwdDjTBreiq',
 'active',1,0,160,
 '{"price_status":"live","unit_price_cents_per_minute":19}');

UPDATE avr_billing_catalog
SET amount_cents=47500,
    stripe_product_id='prod_VkpGS1Lb20i1Yu',
    stripe_price_id='price_1UjJc0HY3UnchZwdDjTBreiq',
    status='active',is_public=1,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),
      '$.price_status','live','$.unit_price_cents_per_minute',19),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='minutes_2500' AND item_type='minute_bundle'
  AND minutes_granted=2500 AND currency='usd';

-- Activate the single $99/month membership required for initial customer-controlled checkout.
UPDATE avr_billing_catalog
SET status='active',is_public=1,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),'$.price_status','live'),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='membership_standard' AND item_type='membership'
  AND amount_cents=9900
  AND stripe_product_id='prod_VjCfx5gl4xrU1p'
  AND stripe_price_id='price_1UiOscHY3UnchZwdx5vDRrPU';
