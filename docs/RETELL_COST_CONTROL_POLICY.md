# Star69AI Retell Cost-Control Policy

**Status:** Internal production guardrail — implementation in review, not deployed  
**Owner:** Star69AI operations  
**Hard ceiling:** Strictly less than **$0.15 per connected voice minute**  
**Policy version:** `retell_cost_ceiling_v1`

## 1. Cost formula

Calculate the complete variable voice-agent rate, not just Retell infrastructure plus telephony:

`voice infrastructure + LLM + text-to-speech voice + telephony + enabled per-minute add-ons`

For an account-owned Retell standard phone number, the current planning baseline is:

| Component | USD / minute |
|---|---:|
| Retell voice infrastructure | $0.055 |
| Retell Platform voice | $0.015 |
| GPT-5 mini (standard tier) | $0.008 |
| Retell US telephony | $0.015 |
| **Variable baseline** | **$0.093** |

The earlier $0.070 estimate omitted the text-to-speech voice fee. A connected SIP trunk may remove Retell's telephony line item, but it does not make the carrier free; the actual carrier charge must be included.

The activation check also allocates the phone-number monthly fee across the plan's included monthly minutes as a forecast. It uses $2/month for a standard number, $5/month for toll-free, and $10/month for verified numbers. This is an estimate, not a guarantee of actual realized cost if usage is lower than the forecast.

## 2. Approved model and voice defaults

Use **GPT-5 mini, standard tier**, with a $0.015/minute approved voice as the default. The Worker must not create new agents with Fast-tier models.

Approved LLM cost inputs (USD/minute, standard tier):

| Model | Cost |
|---|---:|
| GPT-5 mini | $0.008 |
| GPT 6.1 Terra | $0.032 |
| Tell-1 | $0.035 |
| GPT 6 Sol | $0.064 |
| Claude 5.5 Sonnet | $0.064 |

Approved $0.015/minute voice families: Retell Platform, Cartesia, OpenAI, Minimax, Fish and Inworld. ElevenLabs Flash is $0.040/minute and may be used only when the complete combination remains below the ceiling. Other ElevenLabs models are not in the automatic approval list.

Unknown model IDs, voice providers, pricing tiers or add-on rates fail closed. Do not infer a provider price from a voice's display name.

## 3. Per-minute add-ons

| Add-on | Planning rate | Automatic policy |
|---|---:|---|
| Knowledge Base | $0.005/min | Include only when required |
| Advanced Denoising | $0.005/min | Include for noisy environments when justified |
| Safety Guardrails | $0.005/min | Include when appropriate |
| PII Removal | $0.010/min | Only for an approved data-handling need |
| AI Quality Assurance | $0.100/min | Off in production; cost check will normally reject it |
| Concurrency Burst | $0.100/min on overflow | Founder approval; do not enable automatically |

Batch dialing ($0.005/dial), branded outbound calls ($0.10/call), and SMS ($0.01/message) are event-based costs, not per-minute rates. They remain disabled unless separately approved and disclosed. Do not pretend these charges are covered by the per-minute calculation.

## 4. Example configurations

| Configuration | Estimated variable rate |
|---|---:|
| GPT-5 mini + standard voice + Retell telephony | $0.093/min |
| Above + Knowledge Base + Denoising + Safety Guardrails | $0.108/min |
| Above + PII Removal | $0.118/min |
| Tell-1 + standard voice + Retell telephony | $0.120/min |
| Tell-1 + three $0.005 add-ons | $0.135/min |
| GPT-5 mini + ElevenLabs Flash + Retell telephony | $0.118/min |
| GPT-5 mini + AI Quality Assurance | $0.193/min — blocked |
| GPT-5 mini + Concurrency Burst | $0.193/min — blocked |

The activation gate adds the monthly phone-number allocation to these variable rates. A configuration at exactly $0.150/minute is rejected: the policy is **below** $0.15, not at or below it.

## 5. Enforcement in Star69AI

- New paid-onboarding agents and public demo agents are created with GPT-5 mini standard and a $0.015/minute Retell Platform voice.
- The Worker calculates the estimate before creating those agents.
- Before an administrator marks a receptionist LIVE, the Worker retrieves the actual Retell agent and LLM configuration, checks the model tier and voice family, adds detected per-minute add-ons, allocates the monthly phone fee across forecast plan minutes, and rejects unknown or over-ceiling configurations.
- The verified estimate is stored with the agent and returned in the LIVE activation response.
- Retell call-ended webhook records the saved per-agent estimate and estimated cost for the call in operational metadata. Missing or over-ceiling estimates emit an operational alert.
- Retell sync stores cost estimates for existing agents; unknown or unapproved configurations are flagged rather than treated as compliant.
- Never enable QA, overflow concurrency, outbound dialing, branded calls, SMS, premium voices, or other usage-priced features merely because they are available in Retell.

## 6. Account-level fixed costs and ongoing controls

Retell currently lists 20 included concurrent calls and 10 included knowledge bases. Additional concurrency and knowledge bases are monthly account-level costs; they must be separately monitored and approved before purchase. Do not spread those fees invisibly across a customer's plan.

The agent activation estimate includes the phone-number monthly fee, but the current code does not yet perform a full account-wide allocation of extra concurrency or extra knowledge-base subscriptions. Those remain explicit founder-approval gates and must be added to account-level cost reporting before exceeding the included allowances.

Reconcile actual Retell invoices and carrier invoices against the estimates monthly. The saved per-call estimate is a cost-control estimate, not a provider invoice or accounting ledger. If actual usage rates change, update the policy constants and tests before deploying new agents.

## 7. Source pricing and verification

Planning inputs are based on Retell's published pricing page and cost-calculation guide, checked 2026-12-07:

- https://www.retellai.com/pricing
- https://www.retellai.com/learn/how-to-calculate-the-monthly-cost-of-running-an-ai-voice-agent

Retell prices and model availability can change. Reconfirm them in the live Retell account before changing the constants. No provider Live test calls or charges are required for this implementation.
