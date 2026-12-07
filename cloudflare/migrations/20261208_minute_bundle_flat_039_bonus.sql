-- Founder-approved flat $0.39 purchased-minute rate and 10% volume bonus.
-- Apply after the matching Stripe Price IDs and Worker bonus-credit logic are deployed.
UPDATE avr_billing_catalog
SET display_name='100-minute bundle',
    description='One-time purchase: 100 AI voice minutes at $0.39 per minute ($39). Purchased minutes expire 12 months after purchase.',
    amount_cents=3900,
    minutes_granted=100,
    stripe_product_id='prod_VjCfDrmB00euM8',
    stripe_price_id='price_1Uk4q5HY3UnchZwdFM8BReB8',
    status='active',
    is_public=1,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),'$.price_per_minute_cents','39','$.bonus_percent','0','$.expiry_months','12'),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='minutes_100' AND item_type='minute_bundle';

UPDATE avr_billing_catalog
SET display_name='300-minute bundle',
    description='One-time purchase: 300 AI voice minutes at $0.39 per minute ($117). Purchased minutes expire 12 months after purchase.',
    amount_cents=11700,
    minutes_granted=300,
    stripe_product_id='prod_VjCf0psoH0LLLK',
    stripe_price_id='price_1Uk4q8HY3UnchZwdEgtZnn2m',
    status='active',
    is_public=1,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),'$.price_per_minute_cents','39','$.bonus_percent','0','$.expiry_months','12'),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='minutes_300' AND item_type='minute_bundle';

UPDATE avr_billing_catalog
SET display_name='600-minute bundle',
    description='One-time purchase: 600 AI voice minutes at $0.39 per minute ($234), plus 60 bonus minutes at no extra charge (660 total). Purchased and bonus minutes expire 12 months after purchase.',
    amount_cents=23400,
    minutes_granted=600,
    stripe_product_id='prod_VjCfWuD5xecohh',
    stripe_price_id='price_1Ujr2THY3UnchZwdndTj1tF7',
    status='active',
    is_public=1,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),'$.price_per_minute_cents','39','$.bonus_percent','10','$.bonus_threshold_minutes','600','$.expiry_months','12'),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='minutes_600' AND item_type='minute_bundle';
