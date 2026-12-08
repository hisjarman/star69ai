-- Retire the legacy Dental public demo. Keep its Retell resource and history intact.
UPDATE avr_public_demo_agents
SET active=0, updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
WHERE slug='dental' AND active<>0;
