-- Stripe-backed 30-active-day membership clock.
-- Additive only: preserves the existing Stripe catalog, memberships, and customer records.
-- This migration is intentionally NOT applied by this commit.
--
-- The Worker must update these fields transactionally with Stripe API/webhook outcomes.
-- A pause freezes active_seconds_remaining; resume restarts active_clock_started_at.
-- Do not rely on Stripe calendar-month periods as the source of truth for customer active days.

ALTER TABLE avr_customer_memberships
  ADD COLUMN active_seconds_remaining INTEGER NOT NULL DEFAULT 0
  CHECK(active_seconds_remaining >= 0);

ALTER TABLE avr_customer_memberships
  ADD COLUMN active_clock_started_at TEXT;

ALTER TABLE avr_customer_memberships
  ADD COLUMN service_activated_at TEXT;

ALTER TABLE avr_customer_memberships
  ADD COLUMN service_paused_at TEXT;

ALTER TABLE avr_customer_memberships
  ADD COLUMN next_active_renewal_due_at TEXT;

ALTER TABLE avr_customer_memberships
  ADD COLUMN last_successful_renewal_at TEXT;

ALTER TABLE avr_customer_memberships
  ADD COLUMN pause_count INTEGER NOT NULL DEFAULT 0
  CHECK(pause_count >= 0);

CREATE TABLE IF NOT EXISTS avr_stripe_membership_cycles (
  cycle_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  membership_id TEXT NOT NULL REFERENCES avr_customer_memberships(membership_id) ON DELETE RESTRICT,
  stripe_subscription_id TEXT NOT NULL,
  stripe_invoice_id TEXT NOT NULL UNIQUE,
  stripe_payment_intent_id TEXT,
  cycle_number INTEGER NOT NULL CHECK(cycle_number > 0),
  amount_cents INTEGER NOT NULL CHECK(amount_cents > 0),
  currency TEXT NOT NULL DEFAULT 'usd' CHECK(currency='usd'),
  cycle_started_at TEXT NOT NULL,
  cycle_due_at TEXT NOT NULL,
  paid_at TEXT NOT NULL,
  included_minutes_granted INTEGER NOT NULL DEFAULT 0 CHECK(included_minutes_granted >= 0),
  status TEXT NOT NULL CHECK(status IN ('paid','partially_refunded','refunded','disputed','reversed')),
  webhook_event_id TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  CHECK(cycle_due_at > cycle_started_at)
);

CREATE UNIQUE INDEX IF NOT EXISTS avr_stripe_membership_cycles_sequence_uq
  ON avr_stripe_membership_cycles(membership_id, cycle_number);

CREATE INDEX IF NOT EXISTS avr_stripe_membership_cycles_customer_idx
  ON avr_stripe_membership_cycles(customer_id, paid_at DESC);

-- Post-migration checks (run in staging only after explicit approval):
-- PRAGMA foreign_key_check;
-- PRAGMA table_info('avr_customer_memberships');
-- SELECT name FROM sqlite_master WHERE type='table' AND name='avr_stripe_membership_cycles';
