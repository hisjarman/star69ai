-- Founder-approved Atlas allowance increase and membership-rate minute top-up policy.
-- Additive and deliberately keeps catalog entries hidden until Stripe price verification
-- and all billing acceptance gates are complete. Apply to isolated staging only.
UPDATE avr_billing_catalog
SET minutes_granted=1200,
    description='Managed AI receptionist membership. 1,200 included voice minutes each paid monthly period; one standard business phone number included. Monthly minutes reset at renewal.',
    metadata_json=json_set(COALESCE(metadata_json,'{}'),
      '$.included_minutes',1200,
      '$.effective_included_rate_cents_numerator',26900,
      '$.effective_included_rate_minutes_denominator',1200,
      '$.pricing_model_version','2026-12-12.1'),
    status='draft', is_public=0,
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='membership_growth' AND item_type='membership';

-- Runtime checkout calculates customer-specific price_data from the current plan.
-- The legacy custom_minutes row is no longer a fixed-price bundle or public product.
UPDATE avr_billing_catalog
SET display_name='Additional AI voice minutes',
    description='Customer-selected additional voice minutes priced at the customer membership effective per-minute rate. Purchased minutes do not expire. No bonus minutes.',
    amount_cents=0, stripe_price_id=NULL, stripe_product_id=NULL,
    status='draft', is_public=0,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),
      '$.pricing_model','membership_effective_rate',
      '$.bonus_minutes',0, '$.expires',0, '$.never_expires',json('true'),
      '$.customer_specific_price_data',true,
      '$.pricing_model_version','2026-12-12.1'),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='custom_minutes' AND item_type='minute_bundle';