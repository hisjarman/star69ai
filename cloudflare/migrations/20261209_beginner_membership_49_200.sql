-- Add the founder-approved Apollo Launch membership without changing existing customer agreements.
-- PayPal is the only approved processor for new customer payments. Stripe identifiers
-- are intentionally NULL; the PayPal subscription lifecycle must be completed before checkout opens.

INSERT INTO avr_billing_catalog
(catalog_key,item_type,display_name,description,billing_type,amount_cents,currency,
 interval_unit,interval_count,minutes_granted,stripe_product_id,stripe_price_id,status,
 is_public,commissionable,sort_order,version,metadata_json)
VALUES
('membership_beginner','membership','Apollo Launch','Managed AI receptionist service with 200 included minutes each monthly billing period. Monthly included minutes reset at renewal and do not roll over.','recurring',4900,'usd','month',1,200,NULL,NULL,'active',1,1,5,1,
 '{"plan":"Apollo","tier":"Launch","included_minutes":200,"monthly_minutes_expire_at_renewal":true,"setup_fee_cents":6969,"pricing_model_version":"2026-12-09.1","payment_provider":"paypal"}')
ON CONFLICT(catalog_key) DO UPDATE SET
 display_name=excluded.display_name,
 description=excluded.description,
 amount_cents=excluded.amount_cents,
 currency=excluded.currency,
 interval_unit=excluded.interval_unit,
 interval_count=excluded.interval_count,
 minutes_granted=excluded.minutes_granted,
 stripe_product_id=NULL,
 stripe_price_id=NULL,
 status='active',
 is_public=1,
 commissionable=1,
 sort_order=excluded.sort_order,
 version=excluded.version,
 metadata_json=excluded.metadata_json,
 updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now');
