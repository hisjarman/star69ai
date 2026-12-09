// Executable (not source-string) tests for the canonical billing catalog,
// Minute Vault quote and PayPal environment/webhook guards.
//
// The production Worker deliberately has no extra named exports. This harness
// copies the source to a temporary module, appends a test-only export line and
// imports it, with every network call mocked. Nothing here contacts PayPal.
import test from "node:test";
import assert from "node:assert/strict";
import { readFile, writeFile, mkdtemp } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { pathToFileURL } from "node:url";

const source = await readFile(new URL("../cloudflare/platform-worker.js", import.meta.url), "utf8");
const dir = await mkdtemp(join(tmpdir(), "s69-worker-"));
const modulePath = join(dir, "worker-under-test.mjs");
await writeFile(modulePath, source + "\nexport {BILLING_CATALOG,planInfo,SETUP_FEE_CENTS,MINUTE_VAULT_RATE_CENTS,MEMBERSHIP_CATALOG,assertCanonicalMembershipCatalog,quoteMinuteVaultPurchase,paypalConfig,paypalWebhook};\n");
const W = await import(pathToFileURL(modulePath).href);

test("server catalog matches the canonical four memberships and $69.69 setup fee", () => {
  assert.equal(W.SETUP_FEE_CENTS, 6969);
  assert.deepEqual(
    Object.fromEntries(Object.entries(W.MEMBERSHIP_CATALOG).map(([k, v]) => [k, [v.name, v.tier, v.priceCents, v.minutes, v.planKey]])),
    {
      membership_beginner: ["Apollo", "Launch", 4900, 200, "beginner"],
      membership_starter: ["Solaris", "Growth", 9900, 400, "starter"],
      membership_growth: ["Atlas", "Scale", 24900, 1000, "growth"],
      membership_scale: ["Olympus", "Enterprise", 49900, 2000, "pro"]
    }
  );
  // planInfo keys are the internal plan_key values stored on avr_customers.
  assert.deepEqual(
    ["beginner", "starter", "growth", "pro"].map(k => [W.planInfo[k].name, W.planInfo[k].price, W.planInfo[k].minutes]),
    [["Apollo", 49, 200], ["Solaris", 99, 400], ["Atlas", 249, 1000], ["Olympus", 499, 2000]]
  );
  // Each planInfo entry must point back at its own catalog row.
  for (const [key, spec] of Object.entries(W.MEMBERSHIP_CATALOG)) assert.equal(W.planInfo[spec.planKey].priceCents, spec.priceCents, key);
});

test("legacy Stripe price bindings are preserved so existing Stripe subscriptions still map to a plan", () => {
  assert.deepEqual(
    Object.fromEntries(Object.entries(W.planInfo).map(([k, v]) => [k, v.priceEnv])),
    {
      beginner: "",
      starter: "STRIPE_PRICE_MEMBERSHIP_MONTHLY",
      growth: "STRIPE_PRICE_MEMBERSHIP_GROWTH",
      pro: "STRIPE_PRICE_MEMBERSHIP_SCALE",
      membership_99: "STRIPE_PRICE_MEMBERSHIP_MONTHLY"
    }
  );
  // Replay the legacy webhook's lookup: a Growth/Scale Stripe Price ID must resolve to its plan key.
  const env = { STRIPE_PRICE_MEMBERSHIP_MONTHLY: "price_m", STRIPE_PRICE_MEMBERSHIP_GROWTH: "price_g", STRIPE_PRICE_MEMBERSHIP_SCALE: "price_s" };
  const lookup = priceId => priceId === env.STRIPE_PRICE_MEMBERSHIP_MONTHLY ? "membership_99"
    : Object.entries(W.planInfo).filter(([k]) => k !== "membership_99").find(([, v]) => [env[v.priceEnv]].filter(Boolean).includes(priceId))?.[0] || null;
  assert.deepEqual(["price_m", "price_g", "price_s", "price_unknown"].map(lookup), ["membership_99", "growth", "pro", null]);
});

test("D1 membership rows must match the server catalog exactly", () => {
  const row = (catalog_key, over = {}) => {
    const s = W.MEMBERSHIP_CATALOG[catalog_key];
    return { catalog_key, amount_cents: s?.priceCents, minutes_granted: s?.minutes, currency: "usd", interval_unit: "month", interval_count: 1, ...over };
  };
  for (const key of Object.keys(W.MEMBERSHIP_CATALOG)) assert.equal(W.assertCanonicalMembershipCatalog(row(key)), W.MEMBERSHIP_CATALOG[key]);
  const bad = [
    row("membership_beginner", { amount_cents: 9900 }),
    row("membership_beginner", { minutes_granted: 400 }),
    row("membership_starter", { currency: "eur" }),
    row("membership_growth", { interval_unit: "year" }),
    row("membership_scale", { interval_count: 6 }),
    row("membership_prepaid_12"),
    {}
  ];
  for (const r of bad) assert.throws(() => W.assertCanonicalMembershipCatalog(r), /membership_catalog_configuration_mismatch/);
});

test("Minute Vault: $0.33 per base minute, floored 10% bonus from 600, any whole quantity", () => {
  assert.equal(W.MINUTE_VAULT_RATE_CENTS, 33);
  assert.deepEqual(W.quoteMinuteVaultPurchase(1), { baseMinutes: 1, bonusMinutes: 0, totalMinutes: 1, amountCents: 33, currency: "USD", expires: false });
  assert.deepEqual(W.quoteMinuteVaultPurchase(599), { baseMinutes: 599, bonusMinutes: 0, totalMinutes: 599, amountCents: 19767, currency: "USD", expires: false });
  assert.deepEqual(W.quoteMinuteVaultPurchase(600), { baseMinutes: 600, bonusMinutes: 60, totalMinutes: 660, amountCents: 19800, currency: "USD", expires: false });
  assert.equal(W.quoteMinuteVaultPurchase(601).bonusMinutes, 60);
  assert.equal(W.quoteMinuteVaultPurchase(609).bonusMinutes, 60);
  assert.equal(W.quoteMinuteVaultPurchase(610).bonusMinutes, 61);
  for (const q of [0, -1, 1.5, "10", NaN, Infinity, null, undefined]) assert.throws(() => W.quoteMinuteVaultPurchase(q), /positive_whole_number/, String(q));
});

test("Minute Vault cap counts the bonus and allows exactly 5,000 committed minutes", () => {
  assert.equal(W.quoteMinuteVaultPurchase(600, 4340).totalMinutes + 4340, 5000);
  assert.throws(() => W.quoteMinuteVaultPurchase(600, 4341), /customer_minute_balance_limit_exceeded/);
  assert.throws(() => W.quoteMinuteVaultPurchase(5000, 0), /limit_exceeded/); // 5,000 base earns 500 bonus = 5,500
  assert.equal(W.quoteMinuteVaultPurchase(4545, 0).totalMinutes, 4999); // 4,545 + 454
  assert.equal(W.quoteMinuteVaultPurchase(599, 4401).totalMinutes, 599);
  assert.throws(() => W.quoteMinuteVaultPurchase(10, -1), /minute_commitment_invalid/);
});

test("PayPal mode selects credentials, host and webhook ID as one environment and fails closed", () => {
  const env = {
    PAYPAL_CLIENT_ID: "live-id", PAYPAL_CLIENT_SECRET: "live-secret", PAYPAL_WEBHOOK_ID: "live-wh",
    PAYPAL_SANDBOX_CLIENT_ID: "sb-id", PAYPAL_SANDBOX_CLIENT_SECRET: "sb-secret", PAYPAL_SANDBOX_WEBHOOK_ID: "sb-wh"
  };
  const live = W.paypalConfig(env);
  assert.equal(live.mode, "live");
  assert.equal(live.base, "https://api-m.paypal.com");
  assert.equal(live.webhookId, "live-wh");
  assert.equal(W.paypalConfig({ ...env, PAYPAL_MODE: " LIVE " }).mode, "live");
  const sb = W.paypalConfig({ ...env, PAYPAL_MODE: "sandbox" });
  assert.deepEqual([sb.mode, sb.base, sb.clientId, sb.webhookId], ["sandbox", "https://api-m.sandbox.paypal.com", "sb-id", "sb-wh"]);
  for (const mode of ["production", "test", "sandbox2"]) assert.throws(() => W.paypalConfig({ ...env, PAYPAL_MODE: mode }), /paypal_mode_invalid/);
});

// ---- webhook guard tests (fetch + D1 mocked) ----
function webhookRequest(event, certUrl = "https://api.paypal.com/v1/notifications/certs/CERT-abc") {
  return new Request("https://api.example/api/paypal/webhook", {
    method: "POST",
    headers: {
      "PAYPAL-AUTH-ALGO": "SHA256withRSA", "PAYPAL-CERT-URL": certUrl,
      "PAYPAL-TRANSMISSION-ID": "t-1", "PAYPAL-TRANSMISSION-SIG": "sig", "PAYPAL-TRANSMISSION-TIME": "2026-12-09T00:00:00Z"
    },
    body: JSON.stringify(event)
  });
}
function fakeDb() {
  const seen = new Set();
  return {
    seen,
    prepare(sql) {
      return {
        bind(...args) {
          return {
            async first() { return sql.startsWith("SELECT") && seen.has(args[0]) ? { event_id: args[0] } : null; },
            async run() {
              if (sql.startsWith("INSERT OR IGNORE INTO avr_webhook_events")) {
                if (seen.has(args[0])) return { meta: { changes: 0 } };
                seen.add(args[0]); return { meta: { changes: 1 } };
              }
              throw new Error("unexpected write: " + sql);
            }
          };
        }
      };
    }
  };
}
function mockPaypal(verificationStatus) {
  const calls = [];
  globalThis.fetch = async (url, init) => {
    calls.push(String(url));
    if (String(url).endsWith("/v1/oauth2/token")) return Response.json({ access_token: "tok" });
    if (String(url).endsWith("/v1/notifications/verify-webhook-signature")) return Response.json({ verification_status: verificationStatus });
    throw new Error("unexpected fetch " + url);
  };
  return calls;
}
const liveEnv = db => ({ DB: db, PAYPAL_CLIENT_ID: "id", PAYPAL_CLIENT_SECRET: "s", PAYPAL_WEBHOOK_ID: "wh" });
const event = { id: "WH-1", event_type: "PAYMENT.CAPTURE.COMPLETED", resource: { id: "CAP-1" } };

test("verified webhook is recorded once, never processed, and replays are duplicates", async () => {
  const db = fakeDb(); mockPaypal("SUCCESS");
  const first = await W.paypalWebhook(webhookRequest(event), liveEnv(db));
  assert.deepEqual([first.verified, first.duplicate, first.processed], [true, false, false]);
  const replay = await W.paypalWebhook(webhookRequest(event), liveEnv(db));
  assert.equal(replay.duplicate, true);
  assert.equal(db.seen.size, 1);
});

test("failed signature verification records nothing", async () => {
  const db = fakeDb(); mockPaypal("FAILURE");
  await assert.rejects(W.paypalWebhook(webhookRequest(event), liveEnv(db)), /invalid_paypal_webhook_signature/);
  assert.equal(db.seen.size, 0);
});

test("certificate URL from the wrong environment or a foreign host is rejected before any PayPal call", async () => {
  for (const cert of [
    "https://api.sandbox.paypal.com/v1/notifications/certs/CERT-abc",
    "https://evil.example/v1/notifications/certs/CERT-abc",
    "https://api.paypal.com.evil.example/certs/x",
    "http://api.paypal.com/v1/notifications/certs/CERT-abc",
    "not a url"
  ]) {
    const db = fakeDb(), calls = mockPaypal("SUCCESS");
    await assert.rejects(W.paypalWebhook(webhookRequest(event, cert), liveEnv(db)), /paypal_invalid_webhook_(environment|cert_url)/, cert);
    assert.equal(calls.length, 0, cert);
    assert.equal(db.seen.size, 0, cert);
  }
  // The api-m host variant is accepted for Live.
  const db = fakeDb(); mockPaypal("SUCCESS");
  assert.equal((await W.paypalWebhook(webhookRequest(event, "https://api-m.paypal.com/v1/notifications/certs/CERT-abc"), liveEnv(db))).verified, true);
});

test("missing webhook ID or signature headers fail closed", async () => {
  mockPaypal("SUCCESS");
  await assert.rejects(W.paypalWebhook(webhookRequest(event), { DB: fakeDb(), PAYPAL_CLIENT_ID: "id", PAYPAL_CLIENT_SECRET: "s" }), /paypal_webhook_id_missing/);
  const req = new Request("https://api.example/api/paypal/webhook", { method: "POST", body: JSON.stringify(event) });
  await assert.rejects(W.paypalWebhook(req, liveEnv(fakeDb())), /signature_headers_missing/);
});
