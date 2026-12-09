import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
source = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
start = source.find("function quoteMinuteVaultPurchase(")
assert start >= 0, "canonical Worker quote helper is missing"
end = source.find("\\n}", start)
assert end >= 0, "canonical Worker quote helper is incomplete"
js = source[start:end + 2] + r"""
const assert = (condition, message) => { if (!condition) throw new Error(message); };
let q = quoteMinuteVaultPurchase(1, 0);
assert(q.amountCents === 33 && q.totalMinutes === 1 && q.bonusMinutes === 0, "one-minute quote");
q = quoteMinuteVaultPurchase(599, 0);
assert(q.amountCents === 599 * 33 && q.totalMinutes === 599 && q.bonusMinutes === 0, "599-minute threshold");
q = quoteMinuteVaultPurchase(600, 0);
assert(q.amountCents === 19800 && q.bonusMinutes === 0 && q.totalMinutes === 600, "exactly 600 does not qualify");
q = quoteMinuteVaultPurchase(601, 0);
assert(q.bonusMinutes === 60 && q.totalMinutes === 661, "more than 600 earns 10%, floored to whole minutes");
q = quoteMinuteVaultPurchase(100, 4900);
assert(q.totalMinutes === 100, "exact cap is allowed");
for (const [minutes, committed, expected] of [
  [0, 0, "minute_purchase_quantity_must_be_positive_whole_number"],
  [1.5, 0, "minute_purchase_quantity_must_be_positive_whole_number"],
  [-1, 0, "minute_purchase_quantity_must_be_positive_whole_number"],
  [1, -1, "minute_commitment_invalid"],
  [600, 4400, "customer_minute_balance_limit_exceeded"],
  [1, 5000, "customer_minute_balance_limit_exceeded"]
]) {
  let actual = "";
  try { quoteMinuteVaultPurchase(minutes, committed); } catch (e) { actual = e.message; }
  assert(actual === expected, "expected " + expected + ", received " + actual);
}
console.log("PASS: Worker Minute Vault quote pricing, whole-minute validation, more-than-600 bonus and 5,000-minute cap.");
"""
subprocess.run(["node", "-e", js], check=True)
