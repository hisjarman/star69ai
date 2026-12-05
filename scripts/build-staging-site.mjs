import { cp, mkdir, readFile, readdir, rm, writeFile } from "node:fs/promises";
import path from "node:path";

const root = process.cwd();
const out = path.join(root, "dist");
const apiBase = process.env.STAGING_API_BASE || "";
const clerkOrigin = process.env.STAGING_CLERK_FRONTEND_API || "";
const clerkKey = process.env.STAGING_CLERK_PUBLISHABLE_KEY || "";

function requireValue(ok, message) {
  if (!ok) throw new Error("Staging build blocked: " + message);
}
let api;
let clerk;
try { api = new URL(apiBase); } catch { api = null; }
try { clerk = new URL(clerkOrigin); } catch { clerk = null; }
requireValue(api?.protocol === "https:" && api.hostname === "avr-platform-api-staging.hisjarman.workers.dev",
  "STAGING_API_BASE must be the dedicated staging Worker URL.");
requireValue(clerk?.protocol === "https:" && clerk.hostname.endsWith(".clerk.accounts.dev") && clerk.hostname !== "clerk.accounts.dev",
  "STAGING_CLERK_FRONTEND_API must be the isolated Clerk development instance host.");
requireValue(/^pk_test_[A-Za-z0-9_-]+$/.test(clerkKey),
  "STAGING_CLERK_PUBLISHABLE_KEY must be a Clerk test-mode publishable key.");

await rm(out, { recursive: true, force: true });
await mkdir(out, { recursive: true });
const excluded = new Set([".git", ".github", "node_modules", "dist", "work", "outputs", "docs", "project-context", "scripts", "tests", "cloudflare", ".wrangler", "research"]);
const textExtensions = new Set([".html", ".js", ".mjs", ".css", ".json", ".xml", ".txt", ".webmanifest", ".svg"]);
async function copyTree(from, to) {
  for (const entry of await readdir(from, { withFileTypes: true })) {
    if (from === root && excluded.has(entry.name)) continue;
    const src = path.join(from, entry.name);
    const dst = path.join(to, entry.name);
    if (entry.isSymbolicLink()) continue;
    if (entry.isDirectory()) {
      await mkdir(dst, { recursive: true });
      await copyTree(src, dst);
      continue;
    }
    if (!entry.isFile()) continue;
    const ext = path.extname(entry.name).toLowerCase();
    if ([".md", ".py", ".sql", ".toml"].includes(ext)) continue;
    if (textExtensions.has(ext)) {
      let text = await readFile(src, "utf8");
      text = text
        .replaceAll("https://api.star69ai.com", apiBase)
        .replaceAll("https://trust.star69ai.com", apiBase)
        .replaceAll("https://clerk.star69ai.com", clerkOrigin)
        .replaceAll("https://concierge.star69ai.com", "https://concierge-staging.invalid")
        .replace(/pk_live_[A-Za-z0-9_-]+/g, clerkKey);
      if (ext === ".html") {
        text = text.replace(/<head([^>]*)>/i, '<head$1><meta name="robots" content="noindex,nofollow,noarchive"><meta name="star69ai-environment" content="staging">');
        text = text.replace(/<\/body>/i, '<div style="position:fixed;z-index:2147483647;right:8px;bottom:8px;padding:6px 10px;background:#8b1d1d;color:#fff;border-radius:8px;font:600 12px system-ui">ISOLATED STAGING</div></body>');
      }
      await writeFile(dst, text, "utf8");
    } else {
      await cp(src, dst);
    }
  }
}
await copyTree(root, out);

const forbidden = ["https://api.star69ai.com", "https://trust.star69ai.com", "https://clerk.star69ai.com", "https://concierge.star69ai.com"];
async function verifyTree(dir) {
  for (const entry of await readdir(dir, { withFileTypes: true })) {
    const file = path.join(dir, entry.name);
    if (entry.isDirectory()) { await verifyTree(file); continue; }
    if (!entry.isFile() || !textExtensions.has(path.extname(entry.name).toLowerCase())) continue;
    const text = await readFile(file, "utf8");
    requireValue(!forbidden.some(value => text.includes(value)), "production service URL remains in " + path.relative(out, file));
    requireValue(!/pk_live_[A-Za-z0-9_-]+/.test(text), "production Clerk key remains in " + path.relative(out, file));
  }
}
await verifyTree(out);
console.log("Isolated staging site built and production endpoint scan passed.");
