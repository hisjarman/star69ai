from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
WORKER = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")

class CallDataPrivacyTests(unittest.TestCase):
    def test_paid_onboarding_retell_agent_defaults_to_basic_attributes_only(self):
        self.assertIn('data_storage_setting:"basic_attributes_only"', WORKER)

    def test_retell_webhook_persists_only_minimized_metadata(self):
        start = WORKER.index("async function retellWebhook(req,env){")
        end = WORKER.index("\n}\n\nconst PUBLIC_DEMO_SPECS", start)
        webhook = WORKER[start:end]
        self.assertIn("const metadataPayload={event,call:", webhook)
        self.assertIn("const metadataJson=JSON.stringify(metadataPayload)", webhook)
        self.assertIn(".bind(eventKey,event,id,agent,cid,metadataJson)", webhook)
        self.assertIn("null,null,null,null,call.disconnection_reason||null,metadataJson", webhook)
        self.assertIn("content_retained:false", webhook)
        self.assertNotIn("call.transcript", webhook)
        self.assertNotIn("call.recording_url", webhook)
        self.assertNotIn("call.call_analysis", webhook)
        self.assertNotIn("JSON.stringify(p)", webhook)
        self.assertNotIn("analyzeCallIntelligence(", webhook)
        self.assertNotIn("sendAutomaticCallSummary(", webhook)

    def test_billing_settlement_remains_independent_of_call_content(self):
        start = WORKER.index("async function retellWebhook(req,env){")
        end = WORKER.index("\n}\n\nconst PUBLIC_DEMO_SPECS", start)
        webhook = WORKER[start:end]
        self.assertIn('if(event==="call_ended")', webhook)
        self.assertIn("settleCustomerControlledCall(env,controlledReservation.customer_id,id,duration,eventKey)", webhook)
        self.assertIn("avr_payg_wallet_ledger", webhook)
        self.assertIn("avr_minute_reservations", webhook)
        self.assertIn('"call_usage"', webhook)
        self.assertNotIn("refreshMinuteVault(env,customer)", webhook)
        self.assertNotIn("billSubscriptionOverage", webhook)
        self.assertNotIn("sendOverageProtectionNotice", webhook)

if __name__ == "__main__":
    unittest.main()
