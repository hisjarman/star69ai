import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const [worker, demoHtml, demoClient, adminHtml, adminJs] = await Promise.all([
  readFile(new URL("../cloudflare/platform-worker.js", import.meta.url), "utf8"),
  readFile(new URL("../demos.html", import.meta.url), "utf8"),
  readFile(new URL("../demo-live.js", import.meta.url), "utf8"),
  readFile(new URL("../admin/index.html", import.meta.url), "utf8"),
  readFile(new URL("../admin/admin.js", import.meta.url), "utf8"),
]);

const crewStart = worker.indexOf('if(path==="/api/client/crew/assistant"&&req.method==="POST"){');
const crewEnd = worker.indexOf('if(path==="/api/client/crew/tasks"&&req.method==="GET"){', crewStart);
assert.ok(crewStart >= 0 && crewEnd > crewStart, "authenticated Crew chat endpoint remains present");
const crewRoute = worker.slice(crewStart, crewEnd);
assert.ok(crewRoute.includes("runCrewAssistantInference(env,"), "customer chat uses shared Workers AI inference wrapper");
assert.ok(crewRoute.includes("PUBLIC_WRITE_LIMITER.limit("), "customer chat is rate limited before inference");

const adminStart = worker.indexOf('if(path.startsWith("/api/admin/")){');
const adminEnd = worker.indexOf('if(path==="/api/admin/crew/assistant-health"&&req.method==="POST"){', adminStart);
assert.ok(adminStart >= 0 && adminEnd > adminStart, "admin routes are authenticated before diagnostics");
assert.ok(worker.includes('path==="/api/admin/crew/assistant-health"&&req.method==="POST"'), "live Crew inference audit endpoint exists");
assert.ok(worker.includes('path==="/api/admin/demo-agents/health"&&req.method==="POST"'), "Retell demo-agent audit endpoint exists");
assert.ok(worker.includes('retellApi(env,"/get-agent/"+encodeURIComponent(row.agent_id))'), "demo audit reads actual Retell agent configuration");
assert.ok(worker.includes("agent.is_published===true"), "demo audit verifies publication");
assert.ok(worker.includes("env.AI.run(model"), "Crew audit invokes live Workers AI");
for (const role of ["eli", "dex", "guardian", "relay"]) {
  assert.ok(worker.includes(role+':{name:'), role+" has a dedicated assistant profile");
}
const specsBlock = worker.slice(worker.indexOf("const PUBLIC_DEMO_SPECS=["), worker.indexOf("const ADDITIONAL_PUBLIC_DEMO_SPECS="));
const workerSlugs = [...specsBlock.matchAll(/\{slug:"([^"]+)"/g)].map(x=>x[1]).sort();
const htmlSlugs = [...demoHtml.matchAll(/data-industry="([^"]+)"/g)].map(x=>x[1]).sort();
assert.deepEqual(htmlSlugs, workerSlugs, "every public demo card maps to exactly one server-side demo profile");
assert.ok(!workerSlugs.includes("dental"), "retired Dental demo is not in the public source allowlist");
for (const slug of workerSlugs) {
  assert.ok(demoClient.includes('"'+slug+'":{') || demoClient.includes(slug+':{'), slug+" has a live demo client profile");
}
assert.ok(adminHtml.includes('id="run-ai-acceptance-audit"'), "Command Center exposes the acceptance audit");
assert.ok(adminHtml.includes('id="ai-acceptance-results"'), "Command Center displays detailed acceptance results");
assert.ok(adminJs.includes('api("/api/admin/crew/assistant-health"'), "admin runs Crew inference checks");
assert.ok(adminJs.includes('api("/api/admin/demo-agents/health"'), "admin runs Retell agent checks");
assert.ok(demoClient.includes("/api/public/demo-agents/") && demoClient.includes("/call"), "live demo calls use the protected server-side Retell proxy");
console.log("AI acceptance audit source checks passed.");
