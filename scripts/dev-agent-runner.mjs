import { execFileSync } from "node:child_process";
import { mkdirSync, writeFileSync } from "node:fs";
import { dirname } from "node:path";

const fail = (message) => { console.error(message); process.exit(1); };
const taskRaw = process.env.STAR69AI_TASK_JSON;
const token = process.env.GITHUB_TOKEN;
const repo = process.env.GITHUB_REPOSITORY;
if (!taskRaw || !token || repo !== "hisjarman/star69ai") fail("Required runner context is missing.");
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
  "- [x] No application code, production configuration, customer data, billing, telephony, or deployment settings were changed.",
  "- [ ] Pull request review and merge are intentionally not performed by this smoke test.",
  "",
  "This report is an execution record, not evidence that autonomous code generation or production readiness is complete.",
  ""
].join("\n");
mkdirSync(dirname(reportPath), { recursive: true });
writeFileSync(reportPath, report, { flag: "wx" });
git(["add", reportPath]);
git(["-c", "user.name=star69ai-dev-agent[bot]", "-c", "user.email=star69ai-dev-agent[bot]@users.noreply.github.com", "commit", "-m", "chore(agent): record isolated runner dry run"]);
git(["push", "origin", "HEAD:" + branch]);

const response = await fetch("https://api.github.com/repos/" + repo + "/pulls", {
  method: "POST",
  headers: {
    authorization: "Bearer " + token,
    accept: "application/vnd.github+json",
    "content-type": "application/json",
    "x-github-api-version": "2022-11-28",
    "user-agent": "Star69AI-Development-Agent"
  },
  body: JSON.stringify({
    title: "chore(agent): verify isolated development runner",
    head: branch,
    base: "main",
    body: [
      "## Purpose",
      "Verify the isolated GitHub Actions runner using a fixed, documentation-only task.",
      "",
      "## Scope",
      "- Adds one generated dry-run execution record under `docs/agent-runner/`.",
      "- Does not change application/runtime code, production configuration, customer data, billing, telephony, secrets, or deployment workflows.",
      "",
      "## Validation",
      "- `node --check cloudflare/dev-agent-worker.js`",
      "- Runner accepted only the hard-coded `docs_dry_run` task class and exact acceptance criteria.",
      "",
      "## Release boundary",
      "No merge or deployment is performed by this workflow. Review the run and PR manually."
    ].join("\n")
  })
});
if (!response.ok) {
  const detail = await response.text();
  fail("Pull request creation failed: HTTP " + response.status + " " + detail.slice(0, 400));
}
const pr = await response.json();
console.log(JSON.stringify({ taskId: id, branch, reportPath, pullRequest: pr.html_url, pullRequestNumber: pr.number }));
