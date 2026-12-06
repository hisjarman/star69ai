-- Star69AI's customer-controlled billing is minute-bundle only.
-- Existing customer profiles cannot authorize automatic overage or automatic bundle renewal.
UPDATE avr_customer_billing_profiles
SET overage_enabled=0,
    overage_cap_cents=0,
    auto_bundle_renewal_enabled=0,
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE billing_model='customer_controlled_v1';
