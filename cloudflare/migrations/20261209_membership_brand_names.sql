-- Update public membership display names while preserving internal catalog keys and all customer agreements.
-- This is a catalog-label migration only; it does not change prices, entitlements, provider IDs or subscriptions.
UPDATE avr_billing_catalog
SET display_name='Solaris · Growth',
    description='Managed AI receptionist service with 400 included minutes each monthly billing period. Monthly included minutes reset at renewal and do not roll over.',
    metadata_json=json_set(COALESCE(metadata_json,'{}'),'$.plan','Atlas'),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='membership_starter';

UPDATE avr_billing_catalog
SET display_name='Atlas · Scale',
    description='Managed AI receptionist service with 1,000 included minutes each monthly billing period. Monthly included minutes reset at renewal and do not roll over.',
    metadata_json=json_set(COALESCE(metadata_json,'{}'),'$.plan','Solaris'),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='membership_growth';

UPDATE avr_billing_catalog
SET display_name='Olympus · Enterprise',
    description='Managed AI receptionist service with 2,000 included minutes each monthly billing period. Monthly included minutes reset at renewal and do not roll over.',
    metadata_json=json_set(COALESCE(metadata_json,'{}'),'$.plan','Olympus'),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE catalog_key='membership_scale';
