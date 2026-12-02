-- Add six- and twelve-month prepaid membership catalog options.
-- Entries remain draft/non-public until verified Stripe recurring prices exist.
INSERT OR IGNORE INTO avr_billing_catalog
(catalog_key,item_type,display_name,description,billing_type,amount_cents,currency,interval_unit,interval_count,minutes_granted,status,is_public,commissionable,sort_order,metadata_json)
VALUES
('membership_prepaid_6','membership','Star69AI 6-Month Prepaid Membership','Six months prepaid for $495; one month free. Includes a separate 200-minute allowance for each paid month.','recurring',49500,'usd','month',6,200,'draft',0,1,11,'{"price_status":"founder_approved_provider_setup_pending","prepaid_months":6,"included_minutes_per_month":200,"setup_fee_waived":true}'),
('membership_prepaid_12','membership','Star69AI 12-Month Prepaid Membership','Twelve months prepaid for $990; two months free. Includes a separate 200-minute allowance for each paid month.','recurring',99000,'usd','month',12,200,'draft',0,1,12,'{"price_status":"founder_approved_provider_setup_pending","prepaid_months":12,"included_minutes_per_month":200,"setup_fee_waived":true}');
