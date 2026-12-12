-- Founder-approved upper-tier price revision: Atlas $269 and Olympus $369 monthly.
-- Additive migration; preserve existing Stripe IDs and keep both products hidden
-- until new Stripe test prices and end-to-end acceptance are verified.
UPDATE avr_billing_catalog
SET amount_cents=26900,
    description='Managed AI receptionist membership. 1,000 included voice minutes each paid monthly period; one standard business phone number included. Monthly minutes reset at renewal.',
    status='draft', is_public=0,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),'$.plan','Atlas · Scale','$.included_minutes',1000,'$.pricing_model_version','2026-12-11.3'),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='membership_growth' AND item_type='membership';

UPDATE avr_billing_catalog
SET amount_cents=36900,
    description='Managed AI receptionist membership. 2,000 included voice minutes each paid monthly period; one standard business phone number included. Monthly minutes reset at renewal.',
    status='draft', is_public=0,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),'$.plan','Olympus · Enterprise','$.included_minutes',2000,'$.pricing_model_version','2026-12-11.3'),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='membership_scale' AND item_type='membership';
