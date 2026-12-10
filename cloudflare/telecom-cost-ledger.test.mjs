import test from "node:test";
import assert from "node:assert/strict";
import { normalizeRetellCallCostSnapshot, retellWebhookEventKey } from "./telecom-cost-ledger.mjs";

test("normal call cost is captured as provider-confirmed cents", () => {
  const result = normalizeRetellCallCostSnapshot({
    call_id: "call-1",
    disconnection_reason: "user_hangup",
    call_cost: {
      combined_cost: 73,
      total_duration_seconds: 42,
      product_costs: [{ product: "voice", cost: 73 }]
    }
  }, "call_ended");
  assert.equal(result.ok, true);
  assert.equal(result.snapshot.providerCostCents, 73);
  assert.equal(result.snapshot.snapshotStage, "final");
  assert.equal(result.snapshot.totalDurationSeconds, 42);
});

test("transfer call cost remains provisional until transfer_ended", () => {
  const result = normalizeRetellCallCostSnapshot({
    call_id: "call-2",
    disconnection_reason: "call_transfer",
    call_cost: { combined_cost: 100, total_duration_seconds: 60 }
  }, "call_ended");
  assert.equal(result.ok, true);
  assert.equal(result.snapshot.snapshotStage, "provisional");
});

test("transfer_ended creates a distinct final snapshot for each transfer leg", () => {
  const first = retellWebhookEventKey("transfer_ended", {
    call_id: "call-3", transfer_end_timestamp: 1000
  }, { transfer_destination: { number: "+12125550100" } });
  const second = retellWebhookEventKey("transfer_ended", {
    call_id: "call-3", transfer_end_timestamp: 2000
  }, { transfer_destination: { number: "+12125550100" } });
  assert.notEqual(first, second);
  const result = normalizeRetellCallCostSnapshot({
    call_id: "call-3",
    transfer_end_timestamp: 2000,
    call_cost: { combined_cost: 155, total_duration_seconds: 90 }
  }, "transfer_ended");
  assert.equal(result.ok, true);
  assert.equal(result.snapshot.snapshotStage, "final");
  assert.equal(result.snapshot.transferEndTimestamp, 2000);
});

test("missing, estimated, fractional, and negative costs are rejected", () => {
  for (const combined_cost of [undefined, "estimate", 1.5, -1]) {
    const result = normalizeRetellCallCostSnapshot({
      call_id: "call-4",
      call_cost: { combined_cost }
    }, "call_ended");
    assert.equal(result.ok, false);
  }
});

test("transfer_ended without a transfer timestamp is rejected", () => {
  const result = normalizeRetellCallCostSnapshot({
    call_id: "call-5",
    call_cost: { combined_cost: 10 }
  }, "transfer_ended");
  assert.equal(result.ok, false);
  assert.equal(result.reason, "transfer_end_timestamp_missing");
});

import { calculateTelecomChargeCents } from "./telecom-cost-ledger.mjs";

test("15 percent markup is calculated in integer cents with half-up rounding", () => {
  assert.deepEqual(calculateTelecomChargeCents(1000), {
    providerCostCents: 1000, markupBasisPoints: 1500,
    markupCents: 150, customerChargeCents: 1150
  });
  assert.equal(calculateTelecomChargeCents(1).customerChargeCents, 1);
  assert.equal(calculateTelecomChargeCents(10).customerChargeCents, 12);
});

test("markup cannot be silently changed and invalid costs are rejected", () => {
  assert.throws(() => calculateTelecomChargeCents(-1), RangeError);
  assert.throws(() => calculateTelecomChargeCents(100, 1400), RangeError);
});
