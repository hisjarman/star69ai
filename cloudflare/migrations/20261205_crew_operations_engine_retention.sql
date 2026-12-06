-- Allow customer/task retention cleanup to cascade while keeping task events immutable.
-- The application exposes no update/delete route for task events.
DROP TRIGGER IF EXISTS avr_crew_task_events_no_delete;
