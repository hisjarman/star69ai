export function retellWebhookEventKey(event, call = {}, payload = {}) {
  const callId = String(call.call_id || payload.call_id || "").trim();
  if (!callId) return "";
  if (String(event).startsWith("transfer_")) {
    const stamp = event === "transfer_ended"
      ? (call.transfer_end_timestamp ?? payload.transfer_end_timestamp ?? call.end_timestamp)
      : (call.transfer_start_timestamp ?? payload.transfer_start_timestamp ?? payload.start_timestamp);
    const destination = payload.transfer_destination?.number
      || payload.transfer_destination?.sip_uri
      || (typeof payload.transfer_destination === "string" ? payload.transfer_destination : "")
      || call.transfer_destination
      || "";
    return [callId, event, stamp ?? "unknown", String(destination)].join(":");
  }
  return callId + ":" + String(event || "unknown");
}

export function normalizeRetellCallCostSnapshot(call = {}, event, payload = {}) {
  const callId = String(call.call_id || payload.call_id || "").trim();
  if (!callId) return { ok: false, reason: "call_id_missing" };
  if (!["call_ended", "call_analyzed", "transfer_ended"].includes(event)) {
    return { ok: false, reason: "unsupported_cost_event" };
  }

  const cost = call.call_cost || call.callCost || {};
  const combined = cost.combined_cost ?? cost.combinedCost;
  const combinedCostCents = Number(combined);
  if (combined === undefined || combined === null || combined === ""
      || !Number.isFinite(combinedCostCents) || combinedCostCents < 0) {
    return { ok: false, reason: "provider_confirmed_combined_cost_missing_or_invalid" };
  }
  // Retell expresses costs in cents, but combined_cost can contain fractional
  // cents. Preserve six decimal places of a cent (microcents) for reconciliation.
  const providerCostMicros = Math.round(combinedCostCents * 1_000_000);
  if (!Number.isSafeInteger(providerCostMicros)) {
    return { ok: false, reason: "provider_cost_exceeds_safe_integer_precision" };
  }

  const durationValue = cost.total_duration_seconds ?? cost.totalDurationSeconds;
  const duration = durationValue === undefined || durationValue === null
    ? null : Number(durationValue);
  if (duration !== null && (!Number.isFinite(duration) || duration < 0)) {
    return { ok: false, reason: "provider_duration_invalid" };
  }

  const transferEnd = call.transfer_end_timestamp ?? payload.transfer_end_timestamp ?? null;
  if (event === "transfer_ended" && (!Number.isSafeInteger(Number(transferEnd)) || Number(transferEnd) <= 0)) {
    return { ok: false, reason: "transfer_end_timestamp_missing" };
  }

  const transferCall = call.disconnection_reason === "call_transfer";
  const snapshotStage = event === "transfer_ended" ? "final"
    : transferCall ? "provisional" : "final";
  const products = Array.isArray(cost.product_costs || cost.productCosts)
    ? (cost.product_costs || cost.productCosts).map(item => {
        const productCostCents = Number(item?.cost);
        const costMicros = Number.isFinite(productCostCents) && productCostCents >= 0
          ? Math.round(productCostCents * 1_000_000) : null;
        return {
          product: String(item?.product || "").slice(0, 120),
          cost_micros: Number.isSafeInteger(costMicros) ? costMicros : null,
          is_transfer_leg_cost: item?.is_transfer_leg_cost === true
        };
      })
    : [];

  const sourceEventKey = retellWebhookEventKey(event, call, payload);
  if (!sourceEventKey) return { ok: false, reason: "source_event_key_missing" };

  return {
    ok: true,
    snapshot: {
      callId,
      eventType: event,
      sourceEventKey,
      providerCostCents: Math.round(combinedCostCents),
      providerCostMicros,
      totalDurationSeconds: duration,
      transferEndTimestamp: transferEnd === null ? null : Number(transferEnd),
      snapshotStage,
      productCosts: products
    }
  };
}

export function calculateTelecomChargeCents(providerCostCents, markupBasisPoints = 1500) {
  const costCents = Number(providerCostCents);
  if (!Number.isFinite(costCents) || costCents < 0) {
    throw new RangeError("provider_cost_cents_must_be_a_non_negative_number");
  }
  if (markupBasisPoints !== 1500) {
    throw new RangeError("star69ai_telecom_markup_must_be_1500_basis_points");
  }
  const costMicros = Math.round(costCents * 1_000_000);
  if (!Number.isSafeInteger(costMicros)) {
    throw new RangeError("provider_cost_exceeds_safe_integer_precision");
  }
  const micros = BigInt(costMicros);
  const totalCents = (micros * 11500n + 5_000_000_000n) / 10_000_000_000n;
  const roundedProviderCents = (micros + 500_000n) / 1_000_000n;
  const markupCents = totalCents - roundedProviderCents;
  if (totalCents > BigInt(Number.MAX_SAFE_INTEGER)) {
    throw new RangeError("telecom_charge_exceeds_safe_integer_cents");
  }
  return {
    providerCostMicros: costMicros,
    providerCostCentsRounded: Number(roundedProviderCents),
    markupBasisPoints,
    markupCents: Number(markupCents),
    customerChargeCents: Number(totalCents)
  };
}
