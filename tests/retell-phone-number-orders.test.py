#!/usr/bin/env python3
"""SQLite and static smoke tests for Retell-only manual phone fulfillment."""
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIGRATION = ROOT / "cloudflare/migrations/20261203_global_phone_marketplace_manual_fulfillment.sql"
WORKER = ROOT / "cloudflare/platform-worker.js"

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE avr_customers(id TEXT PRIMARY KEY);
CREATE TABLE avr_agents(agent_id TEXT PRIMARY KEY, customer_id TEXT);
CREATE TABLE avr_numbers(phone_number TEXT PRIMARY KEY, customer_id TEXT, agent_id TEXT);
""")
db.executescript(MIGRATION.read_text(encoding="utf-8"))

columns = {row[1] for row in db.execute("PRAGMA table_info(avr_phone_number_orders)")}
required = {
    "id", "customer_id", "requested_country_code", "requested_area_code",
    "requested_number_type", "provider_monthly_cents", "star69_monthly_cents",
    "status", "customer_message", "purchased_number", "provider_number_id", "assigned_agent_id",
    "accepted_at", "purchased_at", "activated_at", "billing_confirmed_at", "inbound_test_passed_at",
}
assert required <= columns, required - columns

# Supported request values are bounded; international numbers cannot be claimed by this release.
db.execute("INSERT INTO avr_customers VALUES ('c1')")
db.execute("""INSERT INTO avr_phone_number_orders
(id,customer_id,requested_country_code,requested_number_type,status)
VALUES ('o1','c1','US','local','requested')""")
try:
    db.execute("""INSERT INTO avr_phone_number_orders
    (id,customer_id,requested_country_code,requested_number_type,status)
    VALUES ('o2','c1','US','local','requested')""")
    raise AssertionError("A customer created two simultaneous open requests")
except sqlite3.IntegrityError:
    pass

# Terminal requests permit a later new request.
db.execute("UPDATE avr_phone_number_orders SET status='declined' WHERE id='o1'")
db.execute("""INSERT INTO avr_phone_number_orders
(id,customer_id,requested_country_code,requested_number_type,status)
VALUES ('o3','c1','CA','local','requested')""")

for country, number_type in [("GB", "local"), ("CA", "toll_free"), ("US", "international")]:
    try:
        db.execute("""INSERT INTO avr_phone_number_orders
        (id,customer_id,requested_country_code,requested_number_type,status)
        VALUES (?,?,?,?, 'requested')""", (f"bad-{country}-{number_type}", "c1", country, number_type))
        raise AssertionError(f"Unsupported request accepted: {country}/{number_type}")
    except sqlite3.IntegrityError:
        pass

worker = WORKER.read_text(encoding="utf-8")
admin_js = (ROOT / "admin" / "admin.js").read_text(encoding="utf-8")
admin_html = (ROOT / "admin" / "index.html").read_text(encoding="utf-8")
checks = [
    "const id=path.match(",
    "customer_approval_required_before_purchase",
    "purchase_must_follow_customer_approval",
    "retell_phone_number_verification_failed",
    "/get-phone-number/",
    '/v2/list-phone-numbers","POST"',
    "confirm_number_rental_billing_before_activation",
    "confirm_successful_inbound_test_before_activation",
    "phone_number_already_assigned_to_another_customer",
    "agent_already_assigned_to_another_customer",
    "sync_and_assign_the_purchased_retell_number_to_this_customer_first",
    'inbound_agents:[],outbound_agents:[{agent_id:agentId,weight:1}],inbound_webhook_url:',
    'inbound_agents:[],inbound_webhook_url:',
    'retell_inbound_fail_closed_verification_failed',
    'RETELL_INBOUND_DEMO_ALLOWLIST.get(row.phone_number)===row.agent_id',
    '(row.customer_id&&row.agent_id)',
    'const verified=await retellApi(env,"/get-phone-number/"+encodeURIComponent(row.phone_number),"GET")',
    'const verified=await retellApi(env,"/get-phone-number/"+encodeURIComponent(phone),"GET")',
]
for check in checks:
    assert check in worker, f"Missing worker safety guard: {check}"
assert "inbound_agent_id" not in worker, "Deprecated Retell single-agent field must not be sent or read."

# Inbound authorization must fail closed: no static Retell agent may take over
# if the per-number Worker webhook fails or times out.
assert "Static inbound fallback cleared." in admin_js
assert "protectionSynced=d.failed===0" in admin_js
assert "Enforce fail-closed inbound routing" in admin_html

# The one explicitly provisioned public demo number may bypass customer lookup only
# when the stored Retell agent mapping matches, and remains rate-limited and short.
demo_guards = [
    'const RETELL_INBOUND_DEMO_ALLOWLIST=new Map([["+14698193737","agent_cfad219b5d2d7a1708483e5a21"]]);',
    'const demoAgentId=RETELL_INBOUND_DEMO_ALLOWLIST.get(phone);',
    'number?.agent_id!==demoAgentId',
    'incomingAgentId!==demoAgentId',
    'env.DEMO_REQUEST_LIMITER.limit({key:"retell-inbound-demo:"+phone+":"+callerNumber})',
    'env.DEMO_REQUEST_LIMITER.limit({key:"retell-inbound-demo-global:"+phone})',
    'max_call_duration_ms:180000',
    'const customerControlledMembershipEnabled=env=>env.CUSTOMER_CONTROLLED_BILLING_ENABLED==="true"&&env.CUSTOMER_CONTROLLED_BILLING_LAUNCH_APPROVED==="true";',
    'if(!customerControlledMembershipEnabled(env))',
    'customerControlledMembershipEnabled(env)',
]
assert worker.count('env.CUSTOMER_CONTROLLED_BILLING_ENABLED==="true"') == 1, "Legacy billing flag must appear only inside the dual-key helper."

for check in demo_guards:
    assert check in worker, f"Missing bounded demo inbound guard: {check}"

# The demo exception must be evaluated before the normal customer-ID fail-closed guard.
demo_branch = worker.index("const demoAgentId=RETELL_INBOUND_DEMO_ALLOWLIST.get(phone);")
customer_guard = worker.index("if(!number?.customer_id||!number.agent_id)return {call_inbound:{reject:true}};", demo_branch)
assert demo_branch < customer_guard, "Demo allowlist must be evaluated before customer-only rejection."

print("PASS: phone order schema, request constraints, worker safety guards, and bounded Retell demo inbound allowlist.")
