-- AIVirtualReceptionist platform tables; run against existing avr-trust-lab D1.
CREATE TABLE IF NOT EXISTS avr_customers (id TEXT PRIMARY KEY, business_name TEXT NOT NULL, contact_name TEXT, email TEXT NOT NULL, phone TEXT, clerk_user_id TEXT UNIQUE, status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','active','suspended','closed')), plan_key TEXT CHECK(plan_key IN ('starter','growth','pro')), stripe_customer_id TEXT UNIQUE, stripe_subscription_id TEXT, subscription_status TEXT, current_period_end TEXT, included_minutes INTEGER NOT NULL DEFAULT 0, admin_notes TEXT, created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')), updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')));
CREATE TABLE IF NOT EXISTS avr_agents (agent_id TEXT PRIMARY KEY, agent_name TEXT, customer_id TEXT, voice_id TEXT, language TEXT, status TEXT NOT NULL DEFAULT 'active', raw_json TEXT, synced_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')));
CREATE TABLE IF NOT EXISTS avr_numbers (phone_number TEXT PRIMARY KEY, nickname TEXT, customer_id TEXT, agent_id TEXT, phone_number_type TEXT, raw_json TEXT, synced_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')));
CREATE TABLE IF NOT EXISTS avr_calls (call_id TEXT PRIMARY KEY, customer_id TEXT, agent_id TEXT, phone_number TEXT, from_number TEXT, to_number TEXT, direction TEXT, call_status TEXT, duration_ms INTEGER, start_timestamp INTEGER, end_timestamp INTEGER, transcript TEXT, recording_url TEXT, call_summary TEXT, user_sentiment TEXT, disconnection_reason TEXT, raw_json TEXT, created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')));
CREATE INDEX IF NOT EXISTS avr_calls_customer_date_idx ON avr_calls(customer_id,start_timestamp DESC);
CREATE TABLE IF NOT EXISTS avr_billing_events (event_id TEXT PRIMARY KEY, customer_id TEXT, event_type TEXT NOT NULL, event_created INTEGER, payload_json TEXT, processed_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')));
CREATE TABLE IF NOT EXISTS avr_webhook_events (provider TEXT NOT NULL, event_id TEXT NOT NULL, received_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')), PRIMARY KEY(provider,event_id));
CREATE TABLE IF NOT EXISTS avr_admin_audit (id TEXT PRIMARY KEY, admin_user_id TEXT NOT NULL, action TEXT NOT NULL, customer_id TEXT, detail_json TEXT, created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')));
-- Run once against the existing avr-trust-lab D1 database before deploying the updated Worker.
CREATE TABLE IF NOT EXISTS avr_call_email_settings (
  customer_id TEXT PRIMARY KEY REFERENCES avr_customers(id) ON DELETE CASCADE,
  enabled INTEGER NOT NULL DEFAULT 0 CHECK(enabled IN (0,1)),
  recipients_json TEXT NOT NULL DEFAULT '[]',
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);

CREATE TABLE IF NOT EXISTS avr_demo_requests (
 id TEXT PRIMARY KEY, contact_name TEXT NOT NULL, email TEXT NOT NULL, phone TEXT NOT NULL,
 business_name TEXT NOT NULL, industry TEXT NOT NULL, details TEXT,
 lead_source TEXT NOT NULL DEFAULT 'Website demo request',
 status TEXT NOT NULL DEFAULT 'new' CHECK(status IN ('new','reviewing','approved','creating_demo','demo_created','demo_presented','converted','declined')),
 agent_id TEXT, llm_id TEXT, customer_id TEXT, admin_notes TEXT, discovery_json TEXT, discovery_complete INTEGER NOT NULL DEFAULT 0 CHECK(discovery_complete IN (0,1)),
 created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
 updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE UNIQUE INDEX IF NOT EXISTS avr_demo_requests_customer_unique_idx ON avr_demo_requests(customer_id) WHERE customer_id IS NOT NULL;
CREATE INDEX IF NOT EXISTS avr_demo_requests_status_created_idx ON avr_demo_requests(status,created_at DESC);
CREATE INDEX IF NOT EXISTS avr_demo_requests_email_created_idx ON avr_demo_requests(email,created_at DESC);

-- Append-only legal acceptance and checkout evidence for Star69AI.
CREATE TABLE IF NOT EXISTS avr_checkout_evidence_events (
  event_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL,
  onboarding_id TEXT,
  event_type TEXT NOT NULL CHECK(event_type IN ('purchase_terms_accepted','payment_confirmed')),
  email TEXT NOT NULL,
  business_name TEXT NOT NULL,
  plan_key TEXT NOT NULL,
  billing_cadence TEXT NOT NULL,
  terms_version TEXT NOT NULL,
  privacy_version TEXT NOT NULL,
  service_disclosure_version TEXT NOT NULL,
  plan_snapshot_json TEXT NOT NULL,
  acceptance_json TEXT NOT NULL,
  agreement_sha256 TEXT NOT NULL,
  turnstile_hostname TEXT,
  turnstile_action TEXT,
  ip_address TEXT,
  user_agent TEXT,
  provider TEXT,
  provider_reference TEXT,
  server_timestamp TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS avr_checkout_evidence_customer_idx ON avr_checkout_evidence_events(customer_id, server_timestamp DESC);
CREATE INDEX IF NOT EXISTS avr_checkout_evidence_onboarding_idx ON avr_checkout_evidence_events(onboarding_id, server_timestamp DESC);
CREATE TRIGGER IF NOT EXISTS avr_checkout_evidence_no_update BEFORE UPDATE ON avr_checkout_evidence_events BEGIN SELECT RAISE(ABORT, 'checkout evidence is append-only'); END;
CREATE TRIGGER IF NOT EXISTS avr_checkout_evidence_no_delete BEFORE DELETE ON avr_checkout_evidence_events BEGIN SELECT RAISE(ABORT, 'checkout evidence is append-only'); END;


-- Public live demonstration agents. Also defined in migration 20261125_public_live_demo_agents.sql.
CREATE TABLE IF NOT EXISTS avr_public_demo_agents (
  slug TEXT PRIMARY KEY,
  label TEXT NOT NULL,
  agent_id TEXT NOT NULL UNIQUE,
  active INTEGER NOT NULL DEFAULT 1 CHECK(active IN (0,1)),
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS avr_public_demo_call_events (
  id TEXT PRIMARY KEY,
  visitor_hash TEXT NOT NULL,
  demo_slug TEXT NOT NULL,
  call_id TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_public_demo_visitor_rate_idx ON avr_public_demo_call_events(visitor_hash, created_at DESC);
CREATE INDEX IF NOT EXISTS avr_public_demo_global_rate_idx ON avr_public_demo_call_events(demo_slug, created_at DESC);

-- Customer knowledge management and lifecycle compliance evidence. Mirrored from migration 20261201_customer_knowledge_compliance_foundation.sql.
-- Additive customer knowledge management and lifecycle audit foundation.
-- Safe to review in source only. Do NOT apply to production until the complete
-- Worker/API implementation, tenant-isolation tests and rollout plan are approved.

CREATE TABLE IF NOT EXISTS avr_customer_knowledge_sources (
  id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  source_type TEXT NOT NULL CHECK(source_type IN ('manual','website_url','document','crew_note')),
  title TEXT NOT NULL,
  source_url TEXT,
  object_key TEXT,
  mime_type TEXT,
  file_size_bytes INTEGER CHECK(file_size_bytes IS NULL OR file_size_bytes >= 0),
  content_sha256 TEXT,
  extracted_text TEXT,
  status TEXT NOT NULL DEFAULT 'draft' CHECK(status IN ('draft','submitted','in_review','approved','published','rejected','archived','failed')),
  version INTEGER NOT NULL DEFAULT 1 CHECK(version >= 1),
  submitted_by_type TEXT NOT NULL CHECK(submitted_by_type IN ('customer','admin','system')),
  submitted_by_id TEXT,
  reviewed_by TEXT,
  reviewed_at TEXT,
  approved_by TEXT,
  approved_at TEXT,
  published_at TEXT,
  last_error_code TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  UNIQUE(customer_id, id)
);
CREATE INDEX IF NOT EXISTS avr_knowledge_sources_customer_status_idx
  ON avr_customer_knowledge_sources(customer_id, status, updated_at DESC);
CREATE INDEX IF NOT EXISTS avr_knowledge_sources_customer_type_idx
  ON avr_customer_knowledge_sources(customer_id, source_type, created_at DESC);

CREATE TABLE IF NOT EXISTS avr_customer_knowledge_items (
  id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  category TEXT NOT NULL CHECK(category IN ('business_profile','service','product','policy','procedure','faq','agent_instruction')),
  title TEXT NOT NULL,
  question TEXT,
  answer TEXT,
  content_text TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'draft' CHECK(status IN ('draft','submitted','in_review','approved','published','rejected','archived')),
  source_id TEXT,
  current_version INTEGER NOT NULL DEFAULT 1 CHECK(current_version >= 1),
  effective_from TEXT,
  effective_until TEXT,
  created_by_type TEXT NOT NULL CHECK(created_by_type IN ('customer','admin','system')),
  created_by_id TEXT,
  approved_by TEXT,
  approved_at TEXT,
  published_at TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  UNIQUE(customer_id, id),
  FOREIGN KEY(customer_id, source_id) REFERENCES avr_customer_knowledge_sources(customer_id, id) ON DELETE RESTRICT
);
CREATE INDEX IF NOT EXISTS avr_knowledge_items_customer_category_idx
  ON avr_customer_knowledge_items(customer_id, category, status, updated_at DESC);
CREATE INDEX IF NOT EXISTS avr_knowledge_items_customer_status_idx
  ON avr_customer_knowledge_items(customer_id, status, updated_at DESC);

CREATE TABLE IF NOT EXISTS avr_customer_knowledge_revisions (
  revision_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  item_id TEXT NOT NULL,
  version INTEGER NOT NULL CHECK(version >= 1),
  snapshot_json TEXT NOT NULL,
  snapshot_sha256 TEXT NOT NULL,
  changed_by_type TEXT NOT NULL CHECK(changed_by_type IN ('customer','admin','system')),
  changed_by_id TEXT,
  change_note TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  UNIQUE(item_id, version),
  FOREIGN KEY(customer_id, item_id) REFERENCES avr_customer_knowledge_items(customer_id, id) ON DELETE RESTRICT
);
CREATE INDEX IF NOT EXISTS avr_knowledge_revisions_customer_item_idx
  ON avr_customer_knowledge_revisions(customer_id, item_id, version DESC);
CREATE TRIGGER IF NOT EXISTS avr_knowledge_revisions_no_update
  BEFORE UPDATE ON avr_customer_knowledge_revisions
  BEGIN SELECT RAISE(ABORT, 'knowledge revisions are append-only'); END;
CREATE TRIGGER IF NOT EXISTS avr_knowledge_revisions_no_delete
  BEFORE DELETE ON avr_customer_knowledge_revisions
  BEGIN SELECT RAISE(ABORT, 'knowledge revisions are append-only'); END;

CREATE TABLE IF NOT EXISTS avr_customer_knowledge_events (
  event_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  entity_type TEXT NOT NULL CHECK(entity_type IN ('source','item','agent','test')),
  entity_id TEXT NOT NULL,
  event_type TEXT NOT NULL,
  actor_type TEXT NOT NULL CHECK(actor_type IN ('customer','admin','system','provider')),
  actor_id TEXT,
  payload_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_knowledge_events_customer_date_idx
  ON avr_customer_knowledge_events(customer_id, created_at DESC);
CREATE INDEX IF NOT EXISTS avr_knowledge_events_entity_idx
  ON avr_customer_knowledge_events(customer_id, entity_type, entity_id, created_at DESC);
CREATE TRIGGER IF NOT EXISTS avr_knowledge_events_no_update
  BEFORE UPDATE ON avr_customer_knowledge_events
  BEGIN SELECT RAISE(ABORT, 'knowledge events are append-only'); END;
CREATE TRIGGER IF NOT EXISTS avr_knowledge_events_no_delete
  BEFORE DELETE ON avr_customer_knowledge_events
  BEGIN SELECT RAISE(ABORT, 'knowledge events are append-only'); END;

-- General customer lifecycle evidence. Keep this separate from the existing
-- checkout-only event table so its historical CHECK constraint remains intact.
CREATE TABLE IF NOT EXISTS avr_customer_compliance_events (
  event_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  event_type TEXT NOT NULL,
  document_type TEXT,
  document_version TEXT,
  document_snapshot TEXT,
  document_sha256 TEXT,
  affirmative_action TEXT,
  outcome TEXT,
  actor_type TEXT NOT NULL CHECK(actor_type IN ('customer','admin','system','provider')),
  actor_id TEXT,
  related_entity_type TEXT,
  related_entity_id TEXT,
  request_reference TEXT,
  payload_json TEXT NOT NULL DEFAULT '{}',
  server_timestamp TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_customer_compliance_customer_date_idx
  ON avr_customer_compliance_events(customer_id, server_timestamp DESC);
CREATE INDEX IF NOT EXISTS avr_customer_compliance_type_date_idx
  ON avr_customer_compliance_events(customer_id, event_type, server_timestamp DESC);
CREATE INDEX IF NOT EXISTS avr_customer_compliance_related_idx
  ON avr_customer_compliance_events(customer_id, related_entity_type, related_entity_id);
CREATE TRIGGER IF NOT EXISTS avr_customer_compliance_no_update
  BEFORE UPDATE ON avr_customer_compliance_events
  BEGIN SELECT RAISE(ABORT, 'customer compliance evidence is append-only'); END;
CREATE TRIGGER IF NOT EXISTS avr_customer_compliance_no_delete
  BEFORE DELETE ON avr_customer_compliance_events
  BEGIN SELECT RAISE(ABORT, 'customer compliance evidence is append-only'); END;
