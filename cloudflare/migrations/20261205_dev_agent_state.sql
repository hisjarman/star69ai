-- Isolated autonomous development-agent scheduling state; never apply to production customer D1.
CREATE TABLE IF NOT EXISTS dev_agent_state (
  key TEXT PRIMARY KEY,
  value TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
