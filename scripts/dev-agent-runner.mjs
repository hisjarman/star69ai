import { execFileSync } from "node:child_process";
import { mkdirSync, writeFileSync, existsSync } from "node:fs";
import { dirname, resolve, sep } from "node:path";

const fail = (message) => { console.error(message); process.exit(1); };
const raw = process.env.STAR69AI_TASK_JSON;
if (!raw || process.env.GITHUB_REPOSITORY !== "hisjarman/star69ai") fail("Missing or untrusted runner context.");
let task;
try { task = JSON.parse(raw); } catch { fail("Invalid task payload."); }
if (task.taskClass !== "ai_code_change" || !/^[0-9a-f-]{36}$/i.test(task.id || "") ||
    !Array.isArray(task.files) || task.files.length < 1 || task.files.length > 5) fail("Task is outside the AI code-change contract.");

const id = task.id.toLowerCase();
const branch = "agent/ai-task-" + id;
const git = (args) => execFileSync("git", args, { stdio: "inherit" });
const output = (args) => execFileSync("git", args, { encoding: "utf8" }).trim();
if (output(["status", "--porcelain"])) fail("Runner checkout is not clean.");
git(["switch", "-c", branch]);

const seen = new Set();
const changed = [];
for (const file of task.files) {
  if (!file || typeof file.path !== "string" || typeof file.content !== "string") fail("Malformed generated file.");
  const path = file.path.replaceAll("\\", "/");
  if (path.startsWith("/") || path.split("/").some(part => !part || part === "." || part === "..") ||
      path.startsWith(".git/") || path.startsWith(".github/") ||
      /(^|\/)(\.env|secrets?)(\/|$)/i.test(path) ||
      /(^|\/)(wrangler\.toml|\.dev\.vars)$/i.test(path) ||
      !/\.(html|css|js|mjs|cjs|json|md|py|sql|yml|yaml|svg|txt)$/i.test(path)) fail("Generated path is not allowlisted: " + path);
  if (seen.has(path)) fail("Duplicate generated path: " + path);
  seen.add(path);
  if (Buffer.byteLength(file.content, "utf8") > 18000) fail("Generated file exceeds the per-file size limit.");
  const target = resolve(process.cwd(), path);
  if (!target.startsWith(process.cwd() + sep)) fail("Path escaped repository root.");
  mkdirSync(dirname(target), { recursive: true });
  writeFileSync(target, file.content, { encoding: "utf8" });
  changed.push(path);
}
if (changed.reduce((n, p) => n + Buffer.byteLength(p, "utf8"), 0) > 30000) fail("Generated change set exceeds the file-path budget.");

for (const path of changed) {
  if (/\.(mjs|cjs|js)$/i.test(path)) execFileSync("node", ["--check", path], { stdio: "inherit" });
  if (/\.py$/i.test(path)) execFileSync("python", ["-m", "py_compile", path], { stdio: "inherit" });
}
if (changed.some(path => path === "package.json" || path === "package-lock.json") && existsSync("package-lock.json")) {
  execFileSync("npm", ["ci", "--ignore-scripts", "--no-audit", "--no-fund"], { stdio: "inherit", timeout: 600000 });
}
git(["diff", "--check"]);
git(["add", "--", ...changed]);
git(["-c", "user.name=star69ai-dev-agent[bot]", "-c", "user.email=star69ai-dev-agent[bot]@users.noreply.github.com", "commit", "-m", "feat(agent): implement " + String(task.title || "approved task").slice(0, 60)]);
git(["push", "origin", "HEAD:" + branch]);
console.log(JSON.stringify({ taskId: id, branch, changedFiles: changed, summary: task.summary || "" }));
