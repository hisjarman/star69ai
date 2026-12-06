-- Durable, tenant-scoped Crew task queue and append-only task history.
CREATE TABLE IF NOT EXISTS avr_crew_tasks (
 id TEXT PRIMARY KEY,
 customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE CASCADE,
 role TEXT NOT NULL CHECK(role IN ('eli','dex','guardian','relay')),
 task_type TEXT NOT NULL CHECK(task_type IN ('customer_guidance','performance_review','security_review','communications_review','managed_change_request')),
 status TEXT NOT NULL CHECK(status IN ('running','completed','approval_required','approved_for_human_execution','rejected','failed')),
 requested_by TEXT NOT NULL,
 idempotency_key TEXT,
 request_summary TEXT NOT NULL,
 result_json TEXT,
 reviewed_by TEXT,
 reviewed_at TEXT,
 review_note TEXT,
 created_at TEXT NOT NULL,
 updated_at TEXT NOT NULL,
 completed_at TEXT,
 UNIQUE(customer_id,idempotency_key)
);
CREATE INDEX IF NOT EXISTS avr_crew_tasks_customer_created_idx ON avr_crew_tasks(customer_id,created_at DESC);
CREATE INDEX IF NOT EXISTS avr_crew_tasks_status_created_idx ON avr_crew_tasks(status,created_at DESC);
CREATE TABLE IF NOT EXISTS avr_crew_task_events (
 id TEXT PRIMARY KEY,
 task_id TEXT NOT NULL REFERENCES avr_crew_tasks(id) ON DELETE CASCADE,
 customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE CASCADE,
 event_type TEXT NOT NULL,
 actor_id TEXT NOT NULL,
 detail_json TEXT NOT NULL DEFAULT '{}',
 created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS avr_crew_task_events_task_created_idx ON avr_crew_task_events(task_id,created_at);
CREATE TRIGGER IF NOT EXISTS avr_crew_task_events_no_update BEFORE UPDATE ON avr_crew_task_events BEGIN SELECT RAISE(ABORT,'crew task events are append-only'); END;
CREATE TRIGGER IF NOT EXISTS avr_crew_task_events_no_delete BEFORE DELETE ON avr_crew_task_events BEGIN SELECT RAISE(ABORT,'crew task events are append-only'); END;
