-- Align the Stripe customer-controlled membership catalog with the founder-confirmed
-- four-plan public offer. Existing Stripe IDs are preserved for the three paid catalog
-- rows; Apollo is deliberately draft-only until its Stripe test product/price are created.
-- Apply to isolated staging first. Never use this migration as production approval.

UPDATE avr_billing_catalog
SET display_name='Solaris · Growth',
    description='Managed AI receptionist membership. 400 included voice minutes each paid monthly period; one standard business phone number and onboarding included. Monthly minutes reset at renewal.',
    amount_cents=9900,
    minutes_granted=400,
    status='draft',
    is_public=0,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),
      '$.plan','Solaris · Growth',
      '$.included_minutes',400,
      '$.setup_fee_cents',0,
      '$.standard_number_included',true,
      '$.pricing_model_version','2026-12-10.1'),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='membership_starter' AND item_type='membership';

UPDATE avr_billing_catalog
SET display_name='Atlas · Scale',
    description='Managed AI receptionist membership. 1,000 included voice minutes each paid monthly period; one standard business phone number and onboarding included. Monthly minutes reset at renewal.',
    amount_cents=24900,
    minutes_granted=1000,
    status='draft',
    is_public=0,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),
      '$.plan','Atlas · Scale',
      '$.included_minutes',1000,
      '$.setup_fee_cents',0,
      '$.standard_number_included',true,
      '$.pricing_model_version','2026-12-10.1'),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='membership_growth' AND item_type='membership';

UPDATE avr_billing_catalog
SET display_name='Olympus · Enterprise',
    description='Managed AI receptionist membership. 2,000 included voice minutes each paid monthly period; one standard business phone number and onboarding included. Monthly minutes reset at renewal.',
    amount_cents=49900,
    minutes_granted=2000,
    status='draft',
    is_public=0,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),
      '$.plan','Olympus · Enterprise',
      '$.included_minutes',2000,
      '$.setup_fee_cents',0,
      '$.standard_number_included',true,
      '$.pricing_model_version','2026-12-10.1'),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='membership_scale' AND item_type='membership';

-- Create missing catalog rows as non-public drafts. In particular, staging must not
-- inherit live Stripe price IDs from historical migrations or silently become purchasable.
INSERT OR IGNORE INTO avr_billing_catalog
(catalog_key,item_type,display_name,description,billing_type,amount_cents,currency,
 interval_unit,interval_count,minutes_granted,entitlement_key,stripe_product_id,
 stripe_price_id,status,is_public,commissionable,sort_order,version,metadata_json)
VALUES
('membership_starter','membership','Solaris · Growth',
 'Managed AI receptionist membership. 400 included voice minutes each paid monthly period; one standard business phone number and onboarding included. Monthly minutes reset at renewal.',
 'recurring',9900,'usd','month',1,400,'starter',NULL,NULL,'draft',0,0,10,1,
 '{"plan":"Solaris · Growth","included_minutes":400,"setup_fee_cents":0,"standard_number_included":true,"pricing_model_version":"2026-12-10.1","requires_stripe_test_product_and_price":true}'),
('membership_growth','membership','Atlas · Scale',
 'Managed AI receptionist membership. 1,000 included voice minutes each paid monthly period; one standard business phone number and onboarding included. Monthly minutes reset at renewal.',
 'recurring',24900,'usd','month',1,1000,'growth',NULL,NULL,'draft',0,0,20,1,
 '{"plan":"Atlas · Scale","included_minutes":1000,"setup_fee_cents":0,"standard_number_included":true,"pricing_model_version":"2026-12-10.1","requires_stripe_test_product_and_price":true}'),
('membership_scale','membership','Olympus · Enterprise',
 'Managed AI receptionist membership. 2,000 included voice minutes each paid monthly period; one standard business phone number and onboarding included. Monthly minutes reset at renewal.',
 'recurring',49900,'usd','month',1,2000,'pro',NULL,NULL,'draft',0,0,30,1,
 '{"plan":"Olympus · Enterprise","included_minutes":2000,"setup_fee_cents":0,"standard_number_included":true,"pricing_model_version":"2026-12-10.1","requires_stripe_test_product_and_price":true}');

INSERT OR IGNORE INTO avr_billing_catalog
(catalog_key,item_type,display_name,description,billing_type,amount_cents,currency,
 interval_unit,interval_count,minutes_granted,entitlement_key,stripe_product_id,
 stripe_price_id,status,is_public,commissionable,sort_order,version,metadata_json)
VALUES
('membership_apollo','membership','Apollo · Launch',
 'Managed AI receptionist membership. 200 included voice minutes each paid monthly period; one standard business phone number and onboarding included. Monthly minutes reset at renewal. Draft until a Stripe test product and price are created and verified.',
 'recurring',6900,'usd','month',1,200,'apollo',NULL,NULL,'draft',0,0,5,1,
 '{"plan":"Apollo · Launch","included_minutes":200,"setup_fee_cents":0,"standard_number_included":true,"pricing_model_version":"2026-12-10.1","requires_stripe_test_product_and_price":true}');

-- Fail closed if any expected legacy catalog row was missing; the acceptance test
-- separately verifies exact row counts, IDs and prices after this migration.


-- Founder-approved Apollo price correction: $69/month for 200 minutes.
-- Keep the row hidden until Stripe test-mode and staging acceptance are complete.
UPDATE avr_billing_catalog
SET amount_cents=6900,
    description='Managed AI receptionist membership. 200 included voice minutes each paid monthly period; one standard business phone number and onboarding included. Optional features and bespoke work are separately scoped and quoted. Monthly minutes reset at renewal.',
    status='draft',
    is_public=0,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),
      '$.plan','Apollo · Launch',
      '$.included_minutes',200,
      '$.optional_addons_separately_quoted',true,
      '$.pricing_model_version','2026-12-11.2'),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='membership_apollo' AND item_type='membership';
