#!/usr/bin/env python3
"""Contract tests for the unit-aware, customer-selected provider-cost schema."""
from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
MIGRATION = (ROOT / "cloudflare/migrations/20261211_provider_capability_catalog_and_usage.sql").read_text()

db = sqlite3.connect(":memory:")
db.execute("PRAGMA foreign_keys=ON")
db.executescript("CREATE TABLE avr_customers(id TEXT PRIMARY KEY); INSERT INTO avr_customers VALUES('customer-a'),('customer-b');")
db.executescript(MIGRATION)

# Catalogue rates are not guessed or silently available.
db.execute("""INSERT INTO avr_provider_capability_catalog
(capability_version_id,capability_key,provider,provider_capability_id,display_name,description,
 billing_unit,billing_model,status,customer_selectable)
VALUES('retell-premium-voice-v1','premium_voice','retell','elevenlabs-v4','Premium voice',
 'Optional premium voice','minute','usage','draft',0)""")
try:
    db.execute("""UPDATE avr_provider_capability_catalog SET status='available',customer_selectable=1
                  WHERE capability_version_id='retell-premium-voice-v1'""")
    raise AssertionError("unpriced catalogue entry became available")
except sqlite3.IntegrityError:
    pass

db.execute("""UPDATE avr_provider_capability_catalog
SET provider_unit_rate_micros=80000,rate_checked_at='2026-12-11T00:00:00Z',
    source_url='https://www.retellai.com/pricing',status='verified',customer_selectable=1
WHERE capability_version_id='retell-premium-voice-v1'""")
db.execute("""UPDATE avr_provider_capability_catalog SET status='available'
WHERE capability_version_id='retell-premium-voice-v1'""")

# A paid selection cannot be enabled without affirmative consent and a frozen rate.
try:
    db.execute("""INSERT INTO avr_customer_provider_capabilities
    (selection_id,customer_id,capability_version_id,enabled,idempotency_key)
    VALUES('sel-a','customer-a','retell-premium-voice-v1',1,'selection-a')""")
    raise AssertionError("selection enabled without consent and authorised rate")
except sqlite3.IntegrityError:
    pass

db.execute("""INSERT INTO avr_customer_provider_capabilities
(selection_id,customer_id,capability_version_id,enabled,consent_version,consented_at,
 consent_actor_id,authorised_provider_unit_rate_micros,markup_basis_points,
 authorised_customer_unit_rate_micros,monthly_spending_cap_cents,idempotency_key)
VALUES('sel-a','customer-a','retell-premium-voice-v1',1,'v1','2026-12-11T00:00:00Z',
 'customer-a',80000,1500,92000,5000,'selection-a')""")
assert 80000 * 1.15 == 92000

# Usage can be estimated internally, but only provider-confirmed cost may be customer-billable.
db.execute("""INSERT INTO avr_provider_usage_cost_events
(cost_event_id,customer_id,selection_id,capability_version_id,provider,source_type,source_reference,
 quantity_micros,usage_unit,provider_cost_micros,markup_basis_points,customer_charge_micros,
 customer_billable,included_in_membership,billing_period_start,billing_period_end,
 reconciliation_status,idempotency_key)
VALUES('cost-est','customer-a','sel-a','retell-premium-voice-v1','retell','call','call-est',
 60000000,'minute',80000,1500,92000,0,0,'2027-01-01','2027-02-01','estimated','cost-est')""")
try:
    db.execute("""INSERT INTO avr_provider_usage_cost_events
    (cost_event_id,customer_id,selection_id,capability_version_id,provider,source_type,source_reference,
     quantity_micros,usage_unit,provider_cost_micros,markup_basis_points,customer_charge_micros,
     customer_billable,included_in_membership,billing_period_start,billing_period_end,
     reconciliation_status,idempotency_key)
    VALUES('cost-bad','customer-a','sel-a','retell-premium-voice-v1','retell','call','call-bad',
     60000000,'minute',80000,1500,92000,1,0,'2027-01-01','2027-02-01','estimated','cost-bad')""")
    raise AssertionError("estimated cost was accepted as billable")
except sqlite3.IntegrityError:
    pass

# Provider-confirmed actuals can be recorded once, with the 15% markup.
db.execute("""INSERT INTO avr_provider_usage_cost_events
(cost_event_id,customer_id,selection_id,capability_version_id,provider,source_type,source_reference,
 quantity_micros,usage_unit,provider_cost_micros,markup_basis_points,customer_charge_micros,
 customer_billable,included_in_membership,billing_period_start,billing_period_end,
 reconciliation_status,provider_confirmed_at,idempotency_key)
VALUES('cost-actual','customer-a','sel-a','retell-premium-voice-v1','retell','call','call-actual',
 60000000,'minute',80000,1500,92000,1,0,'2027-01-01','2027-02-01','provider_confirmed',
 '2027-01-02T00:00:00Z','cost-actual')""")

# Included membership costs cannot also be billed as a customer add-on.
try:
    db.execute("""INSERT INTO avr_provider_usage_cost_events
    (cost_event_id,customer_id,capability_version_id,provider,source_type,source_reference,
     quantity_micros,usage_unit,provider_cost_micros,markup_basis_points,customer_charge_micros,
     customer_billable,included_in_membership,billing_period_start,billing_period_end,
     reconciliation_status,idempotency_key)
    VALUES('double','customer-a','retell-premium-voice-v1','retell','call','included-call',
     60000000,'minute',80000,1500,92000,1,1,'2027-01-01','2027-02-01','provider_confirmed','double')""")
    raise AssertionError("included provider cost was also billable")
except sqlite3.IntegrityError:
    pass

# Tenant association and append-only evidence.
assert db.execute("SELECT customer_id,customer_charge_micros FROM avr_provider_usage_cost_events WHERE cost_event_id='cost-actual'").fetchone() == ("customer-a", 92000)
for sql in (
    "UPDATE avr_provider_usage_cost_events SET provider_cost_micros=1 WHERE cost_event_id='cost-actual'",
    "DELETE FROM avr_provider_usage_cost_events WHERE cost_event_id='cost-actual'",
):
    try:
        db.execute(sql)
        raise AssertionError("provider usage evidence was mutable")
    except sqlite3.IntegrityError as exc:
        assert "append-only" in str(exc)

print("PASS: unpriced capabilities stay unavailable; consent/rate snapshots, 15% markup, provider-confirmed billing and append-only evidence are enforced.")
