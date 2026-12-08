#!/usr/bin/env python3
"""Regression checks for Retell phone-number weighted-agent migration."""
from pathlib import Path
import unittest

WORKER = Path(__file__).resolve().parents[1] / "cloudflare" / "platform-worker.js"

class RetellPhoneNumberMigrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = WORKER.read_text(encoding="utf-8")

    def test_worker_does_not_send_or_read_deprecated_single_agent_field(self):
        self.assertNotIn("inbound_agent_id", self.source)

    def test_protection_sync_uses_weighted_agent_array_and_webhook(self):
        self.assertIn("{inbound_agents:[],inbound_webhook_url:webhookUrl}", self.source)
        self.assertIn("verified?.inbound_agents", self.source)
        self.assertIn('verified?.inbound_webhook_url||""', self.source)

    def test_phone_assignment_keeps_outbound_agent_and_inbound_webhook(self):
        self.assertIn("{inbound_agents:[],outbound_agents:[{agent_id:agentId,weight:1}],inbound_webhook_url:webhookUrl}", self.source)

    def test_retell_call_webhook_route_remains_registered(self):
        self.assertIn('path==="/webhooks/retell"&&req.method==="POST"', self.source)
        self.assertIn('path==="/webhooks/retell/inbound"&&req.method==="POST"', self.source)

if __name__ == "__main__":
    unittest.main()
