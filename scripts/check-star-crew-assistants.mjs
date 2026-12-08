import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const [worker, client, html] = await Promise.all([
  readFile(new URL("../cloudflare/platform-worker.js", import.meta.url), "utf8"),
  readFile(new URL("../client/client.js", import.meta.url), "utf8"),
  readFile(new URL("../client/index.html", import.meta.url), "utf8"),
]);

const routeStart = worker.indexOf('if(path==="/api/client/crew/assistant"&&req.method==="POST"){');
assert.notEqual(routeStart, -1, "authenticated Crew assistant route exists");
const routeEnd = worker.indexOf('if(path==="/api/client/crew/tasks"&&req.method==="GET"){', routeStart);
assert.notEqual(routeEnd, -1, "Crew assistant route is bounded before task routes");
const route = worker.slice(routeStart, routeEnd);

for (const role of ["eli", "dex", "guardian", "relay"]) {
  assert.ok(worker.includes(role+':{name:'), role+" has an explicit role profile");
  assert.ok(html.includes('data-crew-open="'+role+'"'), role+" has a dashboard launch action");
}
assert.ok(route.includes("clerkUser(req,env)"), "assistant route authenticates the Clerk user");
assert.ok(route.includes("customerFor(u,env)"), "assistant route resolves the signed-in customer workspace");
assert.ok(route.includes("getCrewAssistantContext(env,c,role)"), "assistant context is loaded server-side for the current tenant");
assert.ok(route.includes("runCrewAssistantInference(env,"), "assistant route uses the shared reliable inference wrapper");
assert.ok(route.includes("env.PUBLIC_WRITE_LIMITER.limit("), "assistant requests use the existing Cloudflare per-customer rate limiter");
assert.ok(route.indexOf("env.PUBLIC_WRITE_LIMITER.limit(")<route.indexOf("runCrewAssistantInference(env,"), "rate limiting occurs before paid AI inference");
assert.ok(route.includes("readOnly:true"), "assistant response is explicitly read-only");
assert.ok(worker.includes('const primary=String(env.CREW_ASSISTANT_MODEL||"@cf/ibm-granite/granite-4.0-h-micro")'), "Crew assistants default to the tested low-cost instruction model");
assert.ok(worker.includes('const fallback=String(env.CREW_ASSISTANT_FALLBACK_MODEL||"@cf/meta/llama-3.3-70b-instruct-fp8-fast")'), "Crew assistants have a tested fallback model");
assert.ok(worker.includes("crewAssistantResponseText(output)"), "assistant responses are normalized across Workers AI response shapes");
assert.ok(worker.includes("FROM avr_phone_number_orders WHERE customer_id=? AND status='active' AND purchased_number IS NOT NULL"), "Eli and Relay number counts use the tenant-scoped phone order ledger");
assert.ok(!route.includes("INSERT INTO") && !route.includes("UPDATE "), "assistant route does not write customer data");
assert.ok(client.includes('api("/api/client/crew/assistant"'), "client sends chat to the authenticated assistant endpoint");
assert.ok(client.includes("function openCrewAssistant(role)"), "all role buttons open the shared chat surface");
assert.ok(html.includes('id="crew-chat-form"') && html.includes('id="crew-chat-messages"'), "accessible chat form and message log exist");
assert.ok(!html.includes('id="eli-frame"') && !client.includes("eliFrame"), "legacy external Eli iframe is removed");
console.log("Star Crew assistant source checks passed.");
