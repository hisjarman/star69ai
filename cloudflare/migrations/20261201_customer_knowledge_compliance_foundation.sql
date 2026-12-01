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
