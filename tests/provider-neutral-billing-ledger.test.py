import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sql = (ROOT / "cloudflare/migrations/20261208_provider_neutral_billing_ledger.sql").read_text(encoding="utf-8")
db = sqlite3.connect(":memory:")
db.execute("PRAGMA foreign_keys=ON")
db.execute("CREATE TABLE avr_customers(id TEXT PRIMARY KEY)")
db.execute("INSERT INTO avr_customers(id) VALUES('customer-a')")
db.executescript(sql)

db.execute("""INSERT INTO avr_billing_consents
(consent_id,customer_id,provider,consent_type,terms_version,terms_sha256,catalog_key,
 recurring_amount_cents,interval_unit,interval_count,acceptance_source,accepted_at)
VALUES('consent-a','customer-a','paypal','recurring_membership','v1',?, 'membership_starter',9900,'month',1,'checkout','2026-12-08T00:00:00Z')""", ("a" * 64,))
db.execute("""INSERT INTO avr_billing_payment_methods
(payment_method_id,customer_id,provider,provider_token_ciphertext,provider_token_fingerprint,source_type,consent_id)
VALUES('pm-a','customer-a','paypal','encrypted-token-a','hmac-fingerprint-a','paypal','consent-a')""")
db.execute("""INSERT INTO avr_billing_agreements
(agreement_id,customer_id,provider,payment_method_id,consent_id,catalog_key,amount_cents,interval_unit)
VALUES('agreement-a','customer-a','paypal','pm-a','consent-a','membership_starter',9900,'month')""")
db.execute("""INSERT INTO avr_billing_payment_attempts
(attempt_id,customer_id,provider,payment_method_id,agreement_id,purpose,idempotency_key,amount_cents)
VALUES('attempt-a','customer-a','paypal','pm-a','agreement-a','initial_membership','paypal:initial:a',16869)""")

for statement in [
    "UPDATE avr_billing_consents SET terms_version='changed' WHERE consent_id='consent-a'",
    "DELETE FROM avr_billing_consents WHERE consent_id='consent-a'",
]:
    try:
        db.execute(statement)
        raise AssertionError("Consent evidence mutation unexpectedly succeeded")
    except sqlite3.IntegrityError:
        pass

try:
    db.execute("""INSERT INTO avr_billing_payment_methods
    (payment_method_id,customer_id,provider,provider_token_ciphertext,provider_token_fingerprint,source_type,consent_id)
    VALUES('pm-duplicate','customer-a','paypal','encrypted-token-a','hmac-fingerprint-a','paypal','consent-a')""")
    raise AssertionError("Duplicate provider token unexpectedly succeeded")
except sqlite3.IntegrityError:
    pass

try:
    db.execute("""INSERT INTO avr_billing_payment_attempts
    (attempt_id,customer_id,provider,purpose,idempotency_key,amount_cents)
    VALUES('attempt-bad','customer-a','unknown','membership_renewal','bad-key',9900)""")
    raise AssertionError("Unsupported payment provider unexpectedly succeeded")
except sqlite3.IntegrityError:
    pass

assert db.execute("SELECT COUNT(*) FROM avr_billing_payment_methods").fetchone()[0] == 1
assert db.execute("SELECT COUNT(*) FROM avr_billing_agreements").fetchone()[0] == 1
assert db.execute("SELECT COUNT(*) FROM avr_billing_payment_attempts").fetchone()[0] == 1
print("PASS: provider-neutral billing ledger schema, foreign keys, uniqueness and append-only consent guards.")
