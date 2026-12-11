import test from "node:test";
import assert from "node:assert/strict";
import {
  calculateTelecomChargeCents,
  normalizeRetellCallCostSnapshot,
  retellWebhookEventKey
} from "./telecom-cost-ledger.mjs";

test("normal call cost preserves fractional provider cents as microcents", () => {
  const result = normalizeRetellCallCostSnapshot({
    call_id: "call-1",
    disconnection_reason: "user_hangup",
    call_cost: {
      combined_cost: 3.4466,
      total_duration_seconds: 42,
      product_costs: [{ product: "voice", cost: 3.4466 }]
    }
  }, "call_ended");
  assert.equal(result.ok, true);
  assert.equal(result.snapshot.providerCostMicros, 3446600);
  assert.equal(result.snapshot.providerCostCents, 3);
  assert.equal(result.snapshot.snapshotStage, "final");
  assert.equal(result.snapshot.totalDurationSeconds, 42);
  assert.equal(result.snapshot.productCosts[0].cost_micros, 3446600);
});

test("transfer call cost remains provisional until transfer_ended", () => {
  const result = normalizeRetellCallCostSnapshot({
    call_id: "call-2",
    disconnection_reason: "call_transfer",
    call_cost: { combined_cost: 1.004, total_duration_seconds: 60 }
  }, "call_ended");
  assert.equal(result.ok, true);
  assert.equal(result.snapshot.snapshotStage, "provisional");
  assert.equal(result.snapshot.providerCostMicros, 1004000);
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
    call_cost: { combined_cost: 1.5566, total_duration_seconds: 90 }
  }, "transfer_ended");
  assert.equal(result.ok, true);
  assert.equal(result.snapshot.snapshotStage, "final");
  assert.equal(result.snapshot.transferEndTimestamp, 2000);
});

test("missing, invalid, and negative costs are rejected", () => {
  for (const combined_cost of [undefined, "estimate", -1, Infinity]) {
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
    call_cost: { combined_cost: 0.1 }
  }, "transfer_ended");
  assert.equal(result.ok, false);
  assert.equal(result.reason, "transfer_end_timestamp_missing");
});

test("15 percent markup is calculated from fractional provider cents", () => {
  assert.equal(calculateTelecomChargeCents(1000).customerChargeCents, 1150);
  assert.equal(calculateTelecomChargeCents(3.4466).customerChargeCents, 4);
  assert.equal(calculateTelecomChargeCents(10).customerChargeCents, 12);
  assert.equal(calculateTelecomChargeCents(1).customerChargeCents, 1);
});

test("markup cannot be silently changed and invalid costs are rejected", () => {
  assert.throws(() => calculateTelecomChargeCents(-1), RangeError);
  assert.throws(() => calculateTelecomChargeCents(100, 1400), RangeError);
});
