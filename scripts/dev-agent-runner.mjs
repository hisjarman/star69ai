import { execFileSync } from "node:child_process";
import { mkdirSync, writeFileSync } from "node:fs";
import { dirname } from "node:path";

const fail = (message) => { console.error(message); process.exit(1); };
const taskRaw = process.env.STAR69AI_TASK_JSON;
const repo = process.env.GITHUB_REPOSITORY;
if (!taskRaw || repo !== "hisjarman/star69ai") fail("Required runner context is missing.");
let task;
try { task = JSON.parse(taskRaw); } catch { fail("Task payload is invalid JSON."); }
if (task.taskClass !== "docs_dry_run" ||
    task.title !== "Autonomous runner dry-run verification" ||
    !/^[0-9a-f-]{36}$/i.test(task.id || "") ||
    !Array.isArray(task.acceptanceCriteria) ||
    task.acceptanceCriteria.length !== 4) {
  fail("Task is outside the fixed documentation-only dry-run allowlist.");
}
const expected = [
  "Only create a dry-run report under docs/agent-runner/",
  "Run the fixed repository source syntax check",
  "Open a pull request targeting main",
  "Do not merge or deploy"
];
if (task.acceptanceCriteria.some((item, i) => item !== expected[i])) fail("Dry-run acceptance criteria do not match the allowlist.");

const id = task.id.toLowerCase();
const branch = `agent/docs-dry-run-${id}`;
const reportPath = `docs/agent-runner/dry-run-${id}.md`;
const runUrl = process.env.GITHUB_SERVER_URL + "/" + repo + "/actions/runs/" + process.env.GITHUB_RUN_ID;

const git = (args) => execFileSync("git", args, { stdio: "inherit" });
const output = (args) => execFileSync("git", args, { encoding: "utf8" }).trim();
if (output(["status", "--porcelain"])) fail("Runner checkout is not clean.");
git(["switch", "-c", branch]);
execFileSync("node", ["--check", "cloudflare/dev-agent-worker.js"], { stdio: "inherit" });

const report = [
  "# Star69AI development-agent runner dry run",
  "",
  "- Task ID: `" + id + "`",
  "- Runner: GitHub Actions hosted runner",
  "- Scope: documentation-only validation",
  "- Workflow run: " + runUrl,
  "",
  "## Verified steps",
  "",
  "- [x] Authenticated task dispatch reached the repository workflow.",
  "- [x] The runner accepted only the fixed documentation dry-run task class.",
  "- [x] The development Worker source passed Node syntax validation.",
  "- [x] The runner committed and pushed one report branch.",
  "- [ ] The orchestrator must verify the pushed branch and create the pull request.",
  "- [ ] No merge or deployment is performed by this smoke test.",
  "",
  "This report is an execution record, not evidence that autonomous code generation or production readiness is complete.",
  ""
].join("\n");
mkdirSync(dirname(reportPath), { recursive: true });
writeFileSync(reportPath, report, { flag: "wx" });
git(["add", reportPath]);
git(["-c", "user.name=star69ai-dev-agent[bot]", "-c", "user.email=star69ai-dev-agent[bot]@users.noreply.github.com", "commit", "-m", "chore(agent): record isolated runner dry run"]);
git(["push", "origin", "HEAD:" + branch]);

console.log(JSON.stringify({ taskId: id, branch, reportPath, pullRequest: "orchestrator_reconciliation_pending" }));
