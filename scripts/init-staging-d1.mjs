import { readFile } from "node:fs/promises";

const ACCOUNT = process.env.CLOUDFLARE_ACCOUNT_ID || "";
const TOKEN = process.env.CLOUDFLARE_STAGING_API_TOKEN || "";
const DATABASE = "8d360443-2052-459c-b12c-62e5998ba51f";
const BASE = `https://api.cloudflare.com/client/v4/accounts/${ACCOUNT}/d1/database/${DATABASE}/query`;
if (!/^[a-f0-9]{32}$/.test(ACCOUNT) || !TOKEN) throw new Error("Staging Cloudflare account/token is missing.");
const schema = JSON.parse(await readFile("cloudflare/staging-schema.json", "utf8"));
const objects = schema.objects;
const expected = new Set(objects.map(item => item.name));
async function query(sql) {
  const response = await fetch(BASE, {
    method: "POST",
    headers: { Authorization: "Bearer " + TOKEN, "Content-Type": "application/json" },
    body: JSON.stringify({ sql })
  });
  const payload = await response.json();
  if (!response.ok || !payload.success) throw new Error("Staging D1 query failed: " + JSON.stringify(payload.errors || response.status));
  return payload.result?.[0]?.results || [];
}
const present = await query("SELECT type,name FROM sqlite_master WHERE type IN ('table','index','trigger') AND sql IS NOT NULL AND name NOT LIKE 'sqlite_%' AND name<>'_cf_KV'");
const unexpected = present.filter(item => !expected.has(item.name));
if (unexpected.length) throw new Error("Staging D1 contains unexpected schema objects; refusing initialization.");
const tables = present.filter(item => item.type === "table");
for (const table of tables) {
  const count = await query('SELECT COUNT(*) AS rows FROM "' + table.name.replaceAll('"', '""') + '"');
  if (Number(count[0]?.rows || 0) !== 0) throw new Error("Staging D1 is not empty; refusing initialization.");
}
function idempotent(sql, type) {
  return sql.replace(/^CREATE TABLE /i, "CREATE TABLE IF NOT EXISTS ")
    .replace(/^CREATE UNIQUE INDEX /i, "CREATE UNIQUE INDEX IF NOT EXISTS ")
    .replace(/^CREATE INDEX /i, "CREATE INDEX IF NOT EXISTS ")
    .replace(/^CREATE TRIGGER /i, "CREATE TRIGGER IF NOT EXISTS ");
}
for (const item of objects) await query(idempotent(item.sql, item.type));
const final = await query("SELECT type,name FROM sqlite_master WHERE type IN ('table','index','trigger') AND sql IS NOT NULL AND name NOT LIKE 'sqlite_%' AND name<>'_cf_KV'");
const missing = [...expected].filter(name => !final.some(item => item.name === name));
if (missing.length) throw new Error("Staging D1 initialization incomplete; missing: " + missing.join(", "));
console.log("Isolated staging D1 schema initialized. No rows or provider secrets were copied.");
