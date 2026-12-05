import { execFileSync } from "node:child_process";
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve, sep } from "node:path";

const fail = (message) => { console.error(message); process.exit(1); };
const raw = process.env.STAR69AI_TASK_JSON;
if (!raw || process.env.GITHUB_REPOSITORY !== "hisjarman/star69ai") fail("Missing or untrusted runner context.");
let task;
try { task = JSON.parse(raw); } catch { fail("Invalid task payload."); }
if (task.taskClass !== "ai_code_change" || !/^[0-9a-f-]{36}$/i.test(task.id || "") ||
    typeof task.patch !== "string" || !task.patch.startsWith("diff --git ") ||
    Buffer.byteLength(task.patch, "utf8") > 55000) fail("Task is outside the AI unified-diff contract.");

const id = task.id.toLowerCase();
const branch = "agent/ai-task-" + id;
const git = (args) => execFileSync("git", args, { stdio: "inherit" });
const output = (args) => execFileSync("git", args, { encoding: "utf8" }).trim();
if (output(["status", "--porcelain"])) fail("Runner checkout is not clean.");

const patchPaths = [...task.patch.matchAll(/^\+\+\+ b\/(.+)$/gm)].map(match => match[1]);
const sections = [...task.patch.matchAll(/^diff --git a\/(.+?) b\/(.+)$/gm)];
if (patchPaths.length < 1 || patchPaths.length > 5 || sections.length !== patchPaths.length ||
    /GIT binary patch|^(?:new|old) file mode|^new file mode 120000/m.test(task.patch)) fail("Patch must contain one to five ordinary text-file changes.");
for (let i = 0; i < patchPaths.length; i++) {
  const path = patchPaths[i];
  const section = sections[i];
  if (!section || section[1] !== path || section[2] !== path ||
      path.startsWith("/") || /\\s/.test(path) || path.split("/").some(part => !part || part === "." || part === "..") ||
      path.startsWith(".git/") || path.startsWith(".github/") ||
      /(^|\/)(\.env|secrets?)(\/|$)/i.test(path) ||
      /(^|\/)(wrangler\.toml|\.dev\.vars)$/i.test(path) ||
      !/\.(html|css|js|mjs|cjs|json|md|py|sql|yml|yaml|svg|txt)$/i.test(path)) fail("Patch path is not allowlisted: " + path);
  if (new RegExp("^--- a/" + path.replace(/[.*+?^${}()|[\]\\]/g, "\\const patchPaths = [...task.patch.matchAll(/^\+\+\+ b\/(.+)$/gm)].map(match => match[1]);
if (patchPaths.length < 1 || patchPaths.length > 5) fail("Patch must change between one and five files.");
for (const path of patchPaths) {
  if (path.startsWith("/") || path.split("/").some(part => !part || part === "." || part === "..") ||
      path.startsWith(".git/") || path.startsWith(".github/") ||
      /(^|\/)(\.env|secrets?)(\/|$)/i.test(path) ||
      /(^|\/)(wrangler\.toml|\.dev\.vars)$/i.test(path) ||
      !/\.(html|css|js|mjs|cjs|json|md|py|sql|yml|yaml|svg|txt)$/i.test(path)) fail("Patch path is not allowlisted: " + path);
}
if (new Set(patchPaths).size !== patchPaths.length) fail("Patch contains duplicate file targets.");
") + "$", "m").test(task.patch) === false) {
    const isNewFile = new RegExp("^new file mode ", "m").test(task.patch);
    if (!isNewFile) fail("Patch source path does not match its target.");
  }
}
if (new Set(patchPaths).size !== patchPaths.length) fail("Patch contains duplicate file targets.");

const patchFile = join(tmpdir(), "star69ai-" + id + ".patch");
writeFileSync(patchFile, task.patch, "utf8");
git(["apply", "--check", patchFile]);
git(["switch", "-c", branch]);
git(["apply", patchFile]);
const changed = output(["diff", "--name-only"]).split("\n").filter(Boolean);
if (!changed.length || changed.some(path => !patchPaths.includes(path))) fail("Applied diff differs from the reviewed file allowlist.");
for (const path of changed) {
  const fullPath = resolve(process.cwd(), path);
  if (!fullPath.startsWith(process.cwd() + sep)) fail("Changed path escaped repository root.");
  if (/\.(mjs|cjs|js)$/i.test(path)) execFileSync("node", ["--check", path], { stdio: "inherit" });
  if (/\.py$/i.test(path)) execFileSync("python", ["-m", "py_compile", path], { stdio: "inherit" });
}
if (existsSync("package.json")) {
  if (existsSync("package-lock.json")) execFileSync("npm", ["ci", "--ignore-scripts", "--no-audit", "--no-fund"], { stdio: "inherit", timeout: 600000 });
  execFileSync("npm", ["test", "--if-present"], { stdio: "inherit", timeout: 600000 });
  execFileSync("npm", ["run", "build", "--if-present"], { stdio: "inherit", timeout: 600000 });
}
git(["diff", "--check"]);
git(["add", "--", ...changed]);
git(["-c", "user.name=star69ai-dev-agent[bot]", "-c", "user.email=star69ai-dev-agent[bot]@users.noreply.github.com", "commit", "-m", "feat(agent): implement " + String(task.title || "approved task").slice(0, 60)]);
git(["push", "origin", "HEAD:" + branch]);
console.log(JSON.stringify({ taskId: id, branch, changedFiles: changed, summary: task.summary || "" }));
