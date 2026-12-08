import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const worker = readFileSync(new URL("../cloudflare/platform-worker.js", import.meta.url), "utf8");
const client = readFileSync(new URL("../client/client.js", import.meta.url), "utf8");

function section(source, start, end) {
  const a = source.indexOf(start);
  assert.notEqual(a, -1, `missing section start: ${start}`);
  const b = source.indexOf(end, a + start.length);
  assert.notEqual(b, -1, `missing section end: ${end}`);
  return source.slice(a, b);
}

test("membership launch approval is separate from optional billing extras", () => {
  assert.match(worker, /customerControlledMembershipEnabled=env=>env\.CUSTOMER_CONTROLLED_BILLING_ENABLED==="true"&&env\.CUSTOMER_CONTROLLED_BILLING_LAUNCH_APPROVED==="true"/);
  assert.match(worker, /customerControlledBillingEnabled=env=>customerControlledMembershipEnabled\(env\)&&env\.CUSTOMER_CONTROLLED_EXTRAS_LAUNCH_APPROVED==="true"/);
});

test("membership checkout can start without enabling minute purchases", () => {
  const checkout = section(worker, "async function createCustomerControlledCheckout", "async function createCustomerControlledAddonCheckout");
  assert.match(checkout, /customerControlledMembershipEnabled\(env\)/);
  assert.match(checkout, /if\(bundleKey&&!customerControlledBillingEnabled\(env\)\)throw Error\("minute_purchases_not_available_yet"\)/);
  assert.match(checkout, /const setupFeeCents=membership&&!setupFeePaid\?6969:0/);
});

test("add-ons and automatic top-ups remain behind the extras approval", () => {
  const addon = section(worker, "async function createCustomerControlledAddonCheckout", "async function processCustomerAutoTopup");
  const topup = section(worker, "async function processCustomerAutoTopup", "async function");
  assert.match(addon, /if\(!customerControlledBillingEnabled\(env\)\)throw Error\("customer_controlled_billing_not_enabled"\)/);
  assert.match(topup, /if\(!customerControlledBillingEnabled\(env\)\)return \{attempted:false,reason:"billing_disabled"\}/);
  assert.match(worker, /if\(!customerControlledBillingEnabled\(env\)\)throw Error\("customer_controlled_billing_not_enabled"\);[\s\S]{0,180}auto_topup_enabled_boolean_required/);
});

test("membership webhook processing and inbound call authorization use membership approval", () => {
  assert.match(worker, /invoice\.payment_succeeded"\)\&\&stripeCustomer\&\&customerControlledMembershipEnabled\(env\)/);
  assert.match(worker, /if\(!customerControlledMembershipEnabled\(env\)\|\|controlledProfile\.service_status/);
});

test("catalog exposes memberships separately from optional paid extras", () => {
  assert.match(worker, /const extrasAvailable=customerControlledBillingEnabled\(env\)/);
  assert.match(worker, /item_type='membership' OR \(\?=1 AND \(\(item_type='minute_bundle'/);
  assert.match(worker, /minutePurchasesAvailable:extrasAvailable,addonsAvailable:extrasAvailable/);
});

test("setup fee is recognized from historical paid records before another charge", () => {
  const helper = section(worker, "async function customerHasPaidSetupFee", "async function ensureCustomerControlledSubscriptionLinked");
  assert.match(helper, /setup_fee_paid/);
  assert.match(helper, /avr_paid_onboardings/);
  assert.match(helper, /avr_setup_invoices/);
  assert.match(helper, /avr_customer_setup_fee_payments/);
  assert.match(worker, /customerHasPaidSetupFee\(env,customer\)/);
});

test("client hides minute purchases, add-ons, and auto top-up unless extras are approved", () => {
  assert.match(client, /const extrasAvailable=catalogData\.extrasAvailable===true/);
  assert.match(client, /if\(bundleField\)bundleField\.hidden=!extrasAvailable/);
  assert.match(client, /if\(autoTopupPanel\)autoTopupPanel\.hidden=!extrasAvailable/);
  assert.match(client, /if\(addonPanel\)addonPanel\.hidden=!extrasAvailable/);
  assert.match(client, /let bundleItems=extrasAvailable\?/);
});
