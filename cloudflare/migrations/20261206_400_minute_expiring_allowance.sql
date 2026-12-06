-- Star69AI approved membership allowance update: 400 included minutes per paid month.
-- Included allowance periods expire at their own paid-period boundary. Purchased
-- Minute Vault credits remain separate and have no time-based expiry.
UPDATE avr_billing_catalog
SET minutes_granted=400,
    description=replace(description,'200','400'),
    metadata_json=json_set(
      COALESCE(metadata_json,'{}'),
      '$.included_minutes_per_paid_month',400,
      '$.included_minutes_per_month',400
    ),
    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE item_type='membership'
  AND catalog_key IN ('membership_standard','membership_prepaid_6','membership_prepaid_12');
