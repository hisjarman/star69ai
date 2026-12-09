import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import {
  BILLING_CATALOG, planInfo, SETUP_FEE_CENTS, MINUTE_VAULT_RATE_CENTS, MEMBERSHIP_CATALOG,
  assertCanonicalMembershipCatalog, quoteMinuteVaultPurchase, paypalConfig, paypalAccessToken, paypalWebhook
} from "../cloudflare/platform-worker.js";

test("four published memberships and setup fee match the server catalog", () => {
  assert.equal(SETUP_FEE_CENTS, 6969);\n  assert.equal(BILLING_CATALOG.minuteVault.rateCents, 33);\n  assert.equal(BILLING_CATALOG.minuteVault.bonusMinimumBaseMinutes, 600);\n  assert.equal(BILLING_CATALOG.minuteVault.bonusRate, 0.10);
  assert.deepEqual(
    Object.fromEntries(Object.entries(MEMBERSHIP_CATALOG).map(([key, v]) => [key, [v.name, v.priceCents, v.minutes]])),
    {
      membership_beginner: ["Apollo", 4900, 200],
      membership_starter: ["Solaris", 9900, 400],
      membership_growth: ["Atlas", 24900, 1000],
      membership_scale: ["Olympus", 49900, 2000]
    }
  );
  assert.deepEqual(
    [planInfo.beginner, planInfo.starter, planInfo.growth, planInfo.pro].map(p => [p.name, p.price, p.minutes]),
    [["Apollo", 49, 200], ["Solaris", 99, 400], ["Atlas", 249, 1000], ["Olympus", 499, 2000]]
  );
});

test("database membership rows must match the server-side catalog", () => {
  for (const [catalog_key, spec] of Object.entries(MEMBERSHIP_CATALOG)) {
    assert.equal(assertCanonicalMembershipCatalog({
      catalog_key, amount_cents: spec.priceCents, minutes_granted: spec.minutes,
      currency: "usd", interval_unit: "month", interval_count: 1
    }), spec);
  }
  assert.throws(() => assertCanonicalMembershipCatalog({
    catalog_key: "membership_beginner", amount_cents: 1, minutes_granted: 999,
    currency: "usd", interval_unit: "month", interval_count: 1
  }), /membership_catalog_configuration_mismatch/);
});

test("Minute Vault pricing is whole-minute at 33 cents with 600-minute bonus boundary", () => {
  assert.equal(MINUTE_VAULT_RATE_CENTS, 33);
  assert.deepEqual(quoteMinuteVaultPurchase(599), {
    baseMinutes: 599, bonusMinutes: 0, totalMinutes: 599, amountCents: 19767, currency: "USD", expires: false
  });
  assert.equal(quoteMinuteVaultPurchase(600).bonusMinutes, 60);
  assert.equal(quoteMinuteVaultPurchase(601).bonusMinutes, 60);
  assert.equal(quoteMinuteVaultPurchase(600).amountCents, 19800);
  assert.throws(() => quoteMinuteVaultPurchase(0), /positive_whole_number/);
  assert.throws(() => quoteMinuteVaultPurchase(1.5), /positive_whole_number/);
});

test("Minute Vault cap includes the bonus and permits exactly 5,000 committed minutes", () => {
  assert.equal(quoteMinuteVaultPurchase(600, 4340).totalMinutes + 4340, 5000);
  assert.throws(() => quoteMinuteVaultPurchase(600, 4341), /balance_limit_exceeded/);
  assert.throws(() => quoteMinuteVaultPurchase(5001, 0), /balance_limit_exceeded/);
});

test("PayPal credentials, API host and webhook ID are selected as one environment", () => {
  const live = paypalConfig({
    PAYPAL_MODE: "live", PAYPAL_CLIENT_ID: "live-id", PAYPAL_CLIENT_SECRET: "live-secret",
    PAYPAL_WEBHOOK_ID: "live-hook", PAYPAL_SANDBOX_CLIENT_ID: "sandbox-id",
    PAYPAL_SANDBOX_CLIENT_SECRET: "sandbox-secret", PAYPAL_SANDBOX_WEBHOOK_ID: "sandbox-hook"
  });
  const sandbox = paypalConfig({
    PAYPAL_MODE: "sandbox", PAYPAL_CLIENT_ID: "live-id", PAYPAL_CLIENT_SECRET: "live-secret",
    PAYPAL_WEBHOOK_ID: "live-hook", PAYPAL_SANDBOX_CLIENT_ID: "sandbox-id",
    PAYPAL_SANDBOX_CLIENT_SECRET: "sandbox-secret", PAYPAL_SANDBOX_WEBHOOK_ID: "sandbox-hook"
  });
  assert.deepEqual([live.mode, live.base, live.clientId, live.clientSecret, live.webhookId],
    ["live", "https://api-m.paypal.com", "live-id", "live-secret", "live-hook"]);
  assert.deepEqual([sandbox.mode, sandbox.base, sandbox.clientId, sandbox.clientSecret, sandbox.webhookId],
    ["sandbox", "https://api-m.sandbox.paypal.com", "sandbox-id", "sandbox-secret", "sandbox-hook"]);
  assert.throws(() => paypalConfig({ PAYPAL_MODE: "staging" }), /paypal_mode_invalid/);
  assert.equal(paypalConfig({ PAYPAL_MODE: "sandbox", PAYPAL_CLIENT_ID: "live-only" }).clientId, undefined);
});

function webhookEnv({ mode = "sandbox", verification = "SUCCESS", duplicate = false } = {}) {
  const sql = [];
  const env = {
    PAYPAL_MODE: mode,
    PAYPAL_SANDBOX_CLIENT_ID: "sandbox-id",
    PAYPAL_SANDBOX_CLIENT_SECRET: "sandbox-secret",
    PAYPAL_SANDBOX_WEBHOOK_ID: "sandbox-hook",
    PAYPAL_CLIENT_ID: "live-id",
    PAYPAL_CLIENT_SECRET: "live-secret",
    PAYPAL_WEBHOOK_ID: "live-hook",
    DB: {
      prepare(statement) {
        sql.push(statement);
        return {
          bind() { return this; },
          async first() { return duplicate ? { event_id: "evt-1" } : null; },
          async run() { return { meta: { changes: 1 } }; }
        };
      }
    }
  };
  return { env, sql, verification };
}

async function withFetch(verification, fn) {
  const original = globalThis.fetch;
  let calls = 0;
  globalThis.fetch = async (url) => {
    calls++;
    if (String(url).endsWith("/v1/oauth2/token")) return new Response(JSON.stringify({ access_token: "test-token" }), { status: 200 });
    return new Response(JSON.stringify({ verification_status: verification }), { status: 200 });
  };
  try { return await fn(() => calls); }
  finally { globalThis.fetch = original; }
}

function signedRequest({ id = "evt-1", type = "PAYMENT.CAPTURE.COMPLETED", certHost = "api.sandbox.paypal.com" } = {}) {
  return new Request("https://worker.test/api/paypal/webhook", {
    method: "POST",
    headers: {
      "PAYPAL-AUTH-ALGO": "SHA256withRSA",
      "PAYPAL-CERT-URL": "https://" + certHost + "/v1/notifications/certs/CERT-1",
      "PAYPAL-TRANSMISSION-ID": "transmission-1",
      "PAYPAL-TRANSMISSION-SIG": "signature",
      "PAYPAL-TRANSMISSION-TIME": "2026-12-09T12:00:00Z"
    },
    body: JSON.stringify({ id, event_type: type, resource: { id: "resource-1" } })
  });
}

test("PayPal token retrieval fails closed when selected-environment credentials are absent", async () => {
  const original = globalThis.fetch;
  let calls = 0;
  globalThis.fetch = async () => { calls++; return new Response("{}", { status: 200 }); };
  try {
    await assert.rejects(
      paypalAccessToken({ PAYPAL_MODE: "sandbox", PAYPAL_CLIENT_ID: "live-id", PAYPAL_CLIENT_SECRET: "live-secret" }),
      /paypal_sandbox_credentials_missing/
    );
    assert.equal(calls, 0);
  } finally {
    globalThis.fetch = original;
  }
});

test("PayPal webhook fails closed for missing webhook ID and wrong-environment certificate", async () => {
  const missing = webhookEnv();
  delete missing.env.PAYPAL_SANDBOX_WEBHOOK_ID;
  await assert.rejects(paypalWebhook(signedRequest(), missing.env), /webhook_id_missing/);
  const mismatch = webhookEnv();
  await assert.rejects(paypalWebhook(signedRequest({ certHost: "api.paypal.com" }), mismatch.env), /environment_mismatch/);
  assert.equal(mismatch.sql.length, 0);
});

test("PayPal webhook fails closed on invalid signature without recording an event", async () => {
  const { env, sql } = webhookEnv({ verification: "FAILURE" });
  await withFetch("FAILURE", async () => {
    await assert.rejects(paypalWebhook(signedRequest(), env), /invalid_paypal_webhook_signature/);
  });
  assert.equal(sql.some(statement => /INSERT INTO avr_webhook_events/i.test(statement)), false);
});

test("PayPal webhook deduplicates retries and does not grant entitlements for unsupported lifecycle events", async () => {
  const duplicate = webhookEnv({ duplicate: true });
  await withFetch("SUCCESS", async () => {
    const result = await paypalWebhook(signedRequest(), duplicate.env);
    assert.equal(result.duplicate, true);
  });
  assert.equal(duplicate.sql.some(statement => /INSERT INTO avr_webhook_events/i.test(statement)), false);

  for (const type of [
    "PAYMENT.CAPTURE.COMPLETED", "PAYMENT.CAPTURE.DENIED", "PAYMENT.CAPTURE.REFUNDED",
    "BILLING.SUBSCRIPTION.CANCELLED", "BILLING.SUBSCRIPTION.PAYMENT.FAILED",
    "BILLING.SUBSCRIPTION.PAYMENT.COMPLETED"
  ]) {
    const state = webhookEnv();
    await withFetch("SUCCESS", async () => {
      const result = await paypalWebhook(signedRequest({ id: "evt-" + type, type }), state.env);
      assert.equal(result.processed, false);
    });
    assert.equal(state.sql.some(statement => /UPDATE avr_customer_memberships|INSERT INTO avr_customer_memberships|INSERT INTO avr_minute_ledger|UPDATE avr_minute_balances/i.test(statement)), false);
  }
});

test("authenticated customer billing derives the tenant from Clerk, not browser customer IDs", async () => {
  const source = await readFile(new URL("../cloudflare/platform-worker.js", import.meta.url), "utf8");
  assert.match(source, /clerkUser\(req,env\),c=await customerFor\(u,env\)/);
  assert.match(source, /async function createCustomerControlledCheckout\(user,customer,p,env\)/);
  assert.match(source, /rejectNewStripeBilling\(\)/);
});
