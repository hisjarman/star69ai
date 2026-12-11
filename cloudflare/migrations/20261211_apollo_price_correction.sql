-- Founder-approved Apollo price correction: $69/month for 200 minutes.
-- Additive follow-up because the original four-plan catalog migration may already
-- have been applied to isolated staging. Keep Apollo hidden until Stripe and
-- Worker end-to-end acceptance is complete.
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
