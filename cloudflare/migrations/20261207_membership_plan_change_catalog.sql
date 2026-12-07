-- Keep the three public membership prices attached to distinct Stripe products.
-- This allows Stripe's customer portal to offer all three monthly choices without
-- duplicate-interval validation errors.
UPDATE avr_billing_catalog
SET stripe_product_id='prod_Vle8NqZr6aV1Lc', stripe_price_id='price_1Uk6qWHY3UnchZwdxQYqvMEU', updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='membership_growth' AND item_type='membership';

UPDATE avr_billing_catalog
SET stripe_product_id='prod_Vle8QIqwcFEx4Y', stripe_price_id='price_1Uk6qZHY3UnchZwd8rla5QqS', updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='membership_scale' AND item_type='membership';
