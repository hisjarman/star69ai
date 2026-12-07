#!/usr/bin/env python3
"""Static contract tests for Star69AI's Retell $0.15/minute cost guard."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKER = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
POLICY = (ROOT / "docs/RETELL_COST_CONTROL_POLICY.md").read_text(encoding="utf-8")

def require(fragment, source=WORKER):
    assert fragment in source, f"missing required cost guard fragment: {fragment}"

require('ceilingUsdPerMinute:0.15')
require('voiceInfrastructureUsdPerMinute:0.055')
require('"gpt-5-mini":0.008')
require('"gpt-5-nano":0.0016')
require("demoCeilingUsdPerMinute:0.10")
require('demoDefaultLlmModel:"gpt-5-nano"')
require('"tell-1":0.035')
require('"gpt-6.1-terra":0.032')
require('"gpt-6-sol":0.064')
require('"claude-5.5-sonnet":0.064')
require('knowledgeBase:0.005')
require('advancedDenoising:0.005')
require('safetyGuardrails:0.005')
require('piiRemoval:0.01')
require('aiQualityAssurance:0.10')
require('concurrencyBurst:0.10')
require('if(tier!=="standard")throw Error("retell_fast_tier_not_approved")')
require('if(!estimate.withinCeiling)throw Error("retell_agent_cost_exceeds_0_15_ceiling")')
require('defaultLlmModel:"gpt-5-mini"')
assert 'model:"gpt-4.1"' not in WORKER, "legacy expensive default must not remain in agent creation"
assert WORKER.count('assertRetellCostCeiling({llmModel:RETELL_COST_POLICY.defaultLlmModel') >= 1, "paid onboarding must use guarded GPT-5 mini default"

# The paid-onboarding estimate is referenced after the optional LLM-creation branch.
onboarding_start = WORKER.index("async function maybeProvisionPaidOnboarding")
onboarding_end = WORKER.find("\nasync function ", onboarding_start + 10)
onboarding = WORKER[onboarding_start:onboarding_end if onboarding_end >= 0 else len(WORKER)]
paid_cost_decl = onboarding.index("const retellCost=assertRetellCostCeiling")
llm_creation_guard = onboarding.index("if(!llmId)")
paid_cost_use = onboarding.index("_avr_cost_estimate:retellCost")
assert paid_cost_decl < llm_creation_guard < paid_cost_use, "paid-onboarding cost estimate must be in scope for both existing and newly created LLMs"
assert 'assertRetellCostCeiling({llmModel:RETELL_COST_POLICY.demoDefaultLlmModel' in WORKER, "public demo creation must use guarded GPT-5 nano default"
assert 'ceilingUsdPerMinute:RETELL_COST_POLICY.demoCeilingUsdPerMinute' in WORKER, "public demo creation must enforce the lower $0.10 ceiling"
assert 'retellCostEstimateFromConfiguration(demoConfig,{ceilingUsdPerMinute:RETELL_COST_POLICY.demoCeilingUsdPerMinute})' in WORKER, "every public demo call must verify the live agent configuration"

# Verify the LIVE gate performs provider configuration and cost validation before activation.
go_live = WORKER.index('const goLiveMatch=')
cost_check = WORKER.index('retellCostEstimateFromConfiguration(retellConfig', go_live)
activate = WORKER.index("UPDATE avr_customers SET account_lifecycle_status='live'", go_live)
assert cost_check < activate, "LIVE activation must be blocked until provider cost is verified"
assert 'retellCostEstimate:retellCost' in WORKER[go_live:activate + 12000]
assert '_avr_cost_estimate:costEstimate' in WORKER, "Retell sync must attach cost estimates"
assert 'estimated_usd:estimatedProviderCostUsd' in WORKER, "call-ended webhook must retain estimated per-call provider cost"
assert 'retell_cost_estimate_unavailable' in WORKER, "missing estimates must be visible"

# Independently verify the published planning arithmetic.
base = 0.055 + 0.008 + 0.015 + 0.015
assert round(base, 3) == 0.093
assert round(0.055 + 0.0016 + 0.015 + 0.015, 4) == 0.0866
assert round(base + 0.005 + 0.005 + 0.005, 3) == 0.108
assert round(base + 0.005 + 0.005 + 0.005 + 0.010, 3) == 0.118
assert round(base + 0.100, 3) == 0.193
assert round((0.055 + 0.035 + 0.015 + 0.015) + 0.015, 3) == 0.135
assert "Strictly less than **$0.15 per connected voice minute**" in POLICY
assert "The earlier $0.070 estimate omitted the text-to-speech voice fee." in POLICY
assert "Strictly less than **$0.10 per connected voice minute**" in POLICY
assert "GPT-5 nano Standard" in POLICY
assert "does not yet perform a full account-wide allocation" in POLICY
print("PASS: Retell defaults, pricing arithmetic, fail-closed model/tier checks, LIVE gate ordering and per-call cost telemetry.")
