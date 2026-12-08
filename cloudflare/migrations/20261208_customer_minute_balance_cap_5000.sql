-- Enforce a hard 5,000-minute ceiling across purchased, included, reserved,
-- pending-checkout and pending-auto-top-up minutes. All values are seconds.
CREATE VIEW IF NOT EXISTS avr_customer_minute_commitments AS
SELECT
 c.id AS customer_id,
 COALESCE((SELECT available_seconds+reserved_seconds+disputed_seconds FROM avr_minute_balances b WHERE b.customer_id=c.id),0) AS vault_seconds,
 COALESCE((SELECT SUM(available_seconds+reserved_seconds) FROM avr_included_minute_periods ip WHERE ip.customer_id=c.id AND ip.status='active' AND ip.ends_at>strftime('%Y-%m-%dT%H:%M:%fZ','now')),0) AS included_seconds,
 COALESCE((SELECT bc.minutes_granted*60 FROM avr_customer_memberships m JOIN avr_billing_catalog bc ON bc.catalog_key=m.membership_key WHERE m.customer_id=c.id AND m.status IN ('active','trialing') AND (m.current_period_end IS NULL OR m.current_period_end>strftime('%Y-%m-%dT%H:%M:%fZ','now')) ORDER BY m.updated_at DESC LIMIT 1),0) AS plan_seconds,
 COALESCE((SELECT SUM(
   COALESCE(CAST(json_extract(i.price_snapshot_json,'$.bundle.totalMinutes') AS INTEGER),0)
   + COALESCE((SELECT minutes_granted FROM avr_billing_catalog WHERE catalog_key=json_extract(i.price_snapshot_json,'$.membership.catalogKey')),0)
  )*60 FROM avr_billing_checkout_intents i WHERE i.customer_id=c.id AND i.status='pending' AND (i.expires_at IS NULL OR i.expires_at>strftime('%Y-%m-%dT%H:%M:%fZ','now'))),0) AS pending_checkout_seconds,
 COALESCE((SELECT SUM(total_minutes*60) FROM avr_customer_auto_topup_attempts a WHERE a.customer_id=c.id AND a.status IN ('pending','processing','requires_action')),0) AS pending_auto_topup_seconds
FROM avr_customers c;

CREATE TRIGGER IF NOT EXISTS avr_minute_balance_cap_insert
BEFORE INSERT ON avr_minute_balances
WHEN NEW.available_seconds+NEW.reserved_seconds+NEW.disputed_seconds
 + MAX(COALESCE((SELECT included_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0),COALESCE((SELECT plan_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0))
 + COALESCE((SELECT pending_checkout_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)
 + COALESCE((SELECT pending_auto_topup_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)
 > 300000
BEGIN SELECT RAISE(ABORT,'customer_minute_balance_limit_exceeded'); END;

CREATE TRIGGER IF NOT EXISTS avr_minute_balance_cap_update
BEFORE UPDATE OF available_seconds,reserved_seconds,disputed_seconds ON avr_minute_balances
WHEN NEW.available_seconds+NEW.reserved_seconds+NEW.disputed_seconds
 + MAX(COALESCE((SELECT included_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0),COALESCE((SELECT plan_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0))
 + COALESCE((SELECT pending_checkout_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)
 + COALESCE((SELECT pending_auto_topup_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)
 > 300000
BEGIN SELECT RAISE(ABORT,'customer_minute_balance_limit_exceeded'); END;

CREATE TRIGGER IF NOT EXISTS avr_included_minute_cap_insert
BEFORE INSERT ON avr_included_minute_periods
WHEN NEW.status='active' AND NEW.ends_at>strftime('%Y-%m-%dT%H:%M:%fZ','now')
 AND COALESCE((SELECT vault_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)
 + MAX(
   COALESCE((SELECT included_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)+NEW.available_seconds+NEW.reserved_seconds,
   COALESCE((SELECT plan_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)
 )
 + COALESCE((SELECT pending_checkout_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)
 + COALESCE((SELECT pending_auto_topup_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)
 > 300000
BEGIN SELECT RAISE(ABORT,'customer_minute_balance_limit_exceeded'); END;

CREATE TRIGGER IF NOT EXISTS avr_included_minute_cap_update
BEFORE UPDATE OF available_seconds,reserved_seconds,status,ends_at ON avr_included_minute_periods
WHEN NEW.status='active' AND NEW.ends_at>strftime('%Y-%m-%dT%H:%M:%fZ','now')
 AND COALESCE((SELECT vault_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)
 + MAX(
   MAX(0,COALESCE((SELECT included_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)
     - CASE WHEN OLD.status='active' AND OLD.ends_at>strftime('%Y-%m-%dT%H:%M:%fZ','now') THEN OLD.available_seconds+OLD.reserved_seconds ELSE 0 END)
     + NEW.available_seconds+NEW.reserved_seconds,
   COALESCE((SELECT plan_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)
 )
 + COALESCE((SELECT pending_checkout_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)
 + COALESCE((SELECT pending_auto_topup_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)
 > 300000
BEGIN SELECT RAISE(ABORT,'customer_minute_balance_limit_exceeded'); END;

CREATE TRIGGER IF NOT EXISTS avr_minute_checkout_cap_insert
BEFORE INSERT ON avr_billing_checkout_intents
WHEN NEW.status='pending'
 AND COALESCE((SELECT vault_seconds+MAX(included_seconds,plan_seconds)+pending_checkout_seconds+pending_auto_topup_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)
 + (COALESCE(CAST(json_extract(NEW.price_snapshot_json,'$.bundle.totalMinutes') AS INTEGER),0)
   + COALESCE((SELECT minutes_granted FROM avr_billing_catalog WHERE catalog_key=json_extract(NEW.price_snapshot_json,'$.membership.catalogKey')),0))*60
 > 300000
BEGIN SELECT RAISE(ABORT,'customer_minute_balance_limit_exceeded'); END;

CREATE TRIGGER IF NOT EXISTS avr_minute_checkout_cap_update
BEFORE UPDATE OF status,price_snapshot_json,customer_id ON avr_billing_checkout_intents
WHEN NEW.status='pending'
 AND COALESCE((SELECT vault_seconds+MAX(included_seconds,plan_seconds)+pending_checkout_seconds+pending_auto_topup_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)
 - CASE WHEN OLD.status='pending' THEN
   (COALESCE(CAST(json_extract(OLD.price_snapshot_json,'$.bundle.totalMinutes') AS INTEGER),0)
    + COALESCE((SELECT minutes_granted FROM avr_billing_catalog WHERE catalog_key=json_extract(OLD.price_snapshot_json,'$.membership.catalogKey')),0))*60
   ELSE 0 END
 + (COALESCE(CAST(json_extract(NEW.price_snapshot_json,'$.bundle.totalMinutes') AS INTEGER),0)
   + COALESCE((SELECT minutes_granted FROM avr_billing_catalog WHERE catalog_key=json_extract(NEW.price_snapshot_json,'$.membership.catalogKey')),0))*60
 > 300000
BEGIN SELECT RAISE(ABORT,'customer_minute_balance_limit_exceeded'); END;

CREATE TRIGGER IF NOT EXISTS avr_minute_auto_topup_cap_insert
BEFORE INSERT ON avr_customer_auto_topup_attempts
WHEN NEW.status IN ('pending','processing','requires_action')
 AND COALESCE((SELECT vault_seconds+MAX(included_seconds,plan_seconds)+pending_checkout_seconds+pending_auto_topup_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)
 + NEW.total_minutes*60 > 300000
BEGIN SELECT RAISE(ABORT,'customer_minute_balance_limit_exceeded'); END;

CREATE TRIGGER IF NOT EXISTS avr_minute_auto_topup_cap_update
BEFORE UPDATE OF status,total_minutes,customer_id ON avr_customer_auto_topup_attempts
WHEN NEW.status IN ('pending','processing','requires_action')
 AND COALESCE((SELECT vault_seconds+MAX(included_seconds,plan_seconds)+pending_checkout_seconds+pending_auto_topup_seconds FROM avr_customer_minute_commitments WHERE customer_id=NEW.customer_id),0)
 - CASE WHEN OLD.status IN ('pending','processing','requires_action') THEN OLD.total_minutes*60 ELSE 0 END
 + NEW.total_minutes*60 > 300000
BEGIN SELECT RAISE(ABORT,'customer_minute_balance_limit_exceeded'); END;
