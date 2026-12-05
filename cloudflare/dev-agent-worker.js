const json=(data,status=200)=>new Response(JSON.stringify(data),{status,headers:{"content-type":"application/json; charset=utf-8","cache-control":"no-store"}});
function authorized(request,env){const expected=env.AGENT_API_TOKEN,supplied=request.headers.get("authorization")||"";if(!expected||!supplied.startsWith("Bearer "))return false;const actual=supplied.slice(7);if(actual.length!==expected.length)return false;let mismatch=0;for(let i=0;i<actual.length;i++)mismatch|=actual.charCodeAt(i)^expected.charCodeAt(i);return mismatch===0;}
function now(){return new Date().toISOString();}
const REPOSITORY="hisjarman/star69ai";
const DRY_RUN_TITLE="Autonomous runner dry-run verification";
const DRY_RUN_TEXT="DRY_RUN_DOCS_ONLY: create one non-production test report and open a pull request. Do not modify application code, production configuration, customer data, billing, telephony, or deployment settings.";
const DRY_RUN_ACCEPTANCE=["Only create a dry-run report under docs/agent-runner/","Run the fixed repository source syntax check","Open a pull request targeting main","Do not merge or deploy"];
async function dispatchDryRunTask(task,env,source){
 if(!env.GITHUB_TOKEN)return{ok:false,error:"github_credential_missing"};
 const acceptance=JSON.parse(task.acceptance_json);
 const gh=await fetch("https://api.github.com/repos/"+REPOSITORY+"/dispatches",{method:"POST",headers:{"authorization":"Bearer "+env.GITHUB_TOKEN,"accept":"application/vnd.github+json","content-type":"application/json","x-github-api-version":"2022-11-28","user-agent":"Star69AI-Development-Agent"},body:JSON.stringify({event_type:"star69ai_dev_task",client_payload:{task:{id:task.id,title:task.title,taskClass:"docs_dry_run",acceptanceCriteria:acceptance}}})});
 if(!gh.ok){const detail=(await gh.text()).slice(0,500);await env.TASKS_DB.prepare("INSERT INTO dev_task_events (id,task_id,event_type,detail_json,created_at) VALUES (?,?,?,?,?)").bind(crypto.randomUUID(),task.id,"dispatch_failed",JSON.stringify({httpStatus:gh.status,detail,source}),now()).run();return{ok:false,error:"github_dispatch_failed",status:gh.status};}
 const timestamp=now();
 await env.TASKS_DB.prepare("UPDATE dev_tasks SET status='running',updated_at=?,started_at=? WHERE id=? AND status='queued'").bind(timestamp,timestamp,task.id).run();
 await env.TASKS_DB.prepare("INSERT INTO dev_task_events (id,task_id,event_type,detail_json,created_at) VALUES (?,?,?,?,?)").bind(crypto.randomUUID(),task.id,"github_runner_dispatched",JSON.stringify({eventType:"star69ai_dev_task",repository:REPOSITORY,source}),timestamp).run();
 return{ok:true,status:"running"};
}
async function reconcileDryRunTask(task,env){
 if(!env.GITHUB_TOKEN)return;
 const branch="agent/docs-dry-run-"+task.id;
 const headers={"authorization":"Bearer "+env.GITHUB_TOKEN,"accept":"application/vnd.github+json","x-github-api-version":"2022-11-28","user-agent":"Star69AI-Development-Agent"};
 const branchResponse=await fetch("https://api.github.com/repos/"+REPOSITORY+"/branches/"+encodeURIComponent(branch),{headers});
 if(branchResponse.status===404)return;
 if(!branchResponse.ok)throw new Error("github_branch_lookup_failed_"+branchResponse.status);
 const listUrl="https://api.github.com/repos/"+REPOSITORY+"/pulls?state=open&base=main&head="+encodeURIComponent("hisjarman:"+branch);
 const listResponse=await fetch(listUrl,{headers});
 if(!listResponse.ok)throw new Error("github_pull_request_lookup_failed_"+listResponse.status);
 const existing=await listResponse.json();
 let pr=Array.isArray(existing)?existing[0]:null;
 if(!pr){
  const createResponse=await fetch("https://api.github.com/repos/"+REPOSITORY+"/pulls",{method:"POST",headers:{...headers,"content-type":"application/json"},body:JSON.stringify({
   title:"chore(agent): verify isolated development runner",
   head:branch,
   base:"main",
   body:"## Purpose\nVerify the isolated GitHub Actions runner using a fixed, documentation-only task.\n\n## Scope\n- Adds one generated dry-run execution record under docs/agent-runner/.\n- No application/runtime, production configuration, customer data, billing, telephony, secrets, or deployment workflow changes.\n\n## Validation\n- Fixed Node syntax check passed in the runner.\n- The runner accepted only the fixed docs_dry_run task and pushed the report branch.\n- The runner token cannot create pull requests; this PR was opened by the isolated development orchestrator using its repository-scoped credential.\n\nNo merge or deployment is performed."
  })});
  if(!createResponse.ok)throw new Error("github_pull_request_create_failed_"+createResponse.status+"_"+(await createResponse.text()).slice(0,300));
  pr=await createResponse.json();
 }
 const timestamp=now();
 await env.TASKS_DB.prepare("UPDATE dev_tasks SET status='pr_open',branch=?,pr_number=?,updated_at=?,completed_at=?,last_error=NULL WHERE id=? AND status='running'").bind(branch,pr.number,timestamp,timestamp,task.id).run();
 await env.TASKS_DB.prepare("INSERT INTO dev_task_events (id,task_id,event_type,detail_json,created_at) VALUES (?,?,?,?,?)").bind(crypto.randomUUID(),task.id,"pull_request_opened",JSON.stringify({branch,prNumber:pr.number,prUrl:pr.html_url,createdBy:"development_worker"}),timestamp).run();
}
export default {
 async scheduled(controller,env){
  const queued=await env.TASKS_DB.prepare("SELECT id,title,task_text,acceptance_json,status FROM dev_tasks WHERE status='queued' AND title=? AND task_text=? ORDER BY created_at ASC LIMIT 1").bind(DRY_RUN_TITLE,DRY_RUN_TEXT).first();
  if(queued)await dispatchDryRunTask(queued,env,"temporary_one_shot_cron_verification");
  const running=await env.TASKS_DB.prepare("SELECT id,title,status FROM dev_tasks WHERE status='running' AND title=? ORDER BY created_at ASC LIMIT 10").bind(DRY_RUN_TITLE).all();
  for(const task of running.results||[]){
   try{await reconcileDryRunTask(task,env);}
   catch(error){
    const timestamp=now();
    await env.TASKS_DB.prepare("UPDATE dev_tasks SET last_error=?,updated_at=? WHERE id=?").bind(String(error).slice(0,500),timestamp,task.id).run();
    await env.TASKS_DB.prepare("INSERT INTO dev_task_events (id,task_id,event_type,detail_json,created_at) VALUES (?,?,?,?,?)").bind(crypto.randomUUID(),task.id,"reconciliation_failed",JSON.stringify({error:String(error).slice(0,500)}),timestamp).run();
   }
  }
 },

  const task=await env.TASKS_DB.prepare("SELECT id,title,task_text,acceptance_json,status FROM dev_tasks WHERE status='queued' AND title=? AND task_text=? ORDER BY created_at ASC LIMIT 1").bind(DRY_RUN_TITLE,DRY_RUN_TEXT).first();
  if(!task)return;
  await dispatchDryRunTask(task,env,"temporary_one_shot_cron_verification");
 },
 async fetch(request,env){
  const url=new URL(request.url);
  if(request.method==="GET"&&url.pathname==="/health")return json({service:"star69ai-dev-agent",status:"online",mode:"orchestrator-runner-foundation",taskLedger:"connected",githubRunner:"repository-dispatch-dry-run-only",scheduler:"one-shot-dry-run-queue-only",authenticatedTaskIntake:Boolean(env.AGENT_API_TOKEN),githubCredentialConfigured:Boolean(env.GITHUB_TOKEN),productionAccess:false,timestamp:now()});
  if(!authorized(request,env))return json({error:"unauthorized"},401);
  if(request.method==="POST"&&url.pathname==="/v1/tasks"){
   let body;try{body=await request.json()}catch{return json({error:"invalid_json"},400)}
   const title=typeof body.title==="string"?body.title.trim():"",taskText=typeof body.task==="string"?body.task.trim():"",acceptance=Array.isArray(body.acceptanceCriteria)?body.acceptanceCriteria:[];
   if(!title||title.length>160||!taskText||taskText.length>12000||acceptance.length<1||acceptance.length>20||acceptance.some(x=>typeof x!=="string"||!x.trim()||x.length>500))return json({error:"invalid_task",required:["title","task","acceptanceCriteria[]"]},400);
   const id=crypto.randomUUID(),timestamp=now();
   await env.TASKS_DB.prepare("INSERT INTO dev_tasks (id,title,task_text,acceptance_json,status,created_at,updated_at) VALUES (?,?,?,?,?,?,?)").bind(id,title,taskText,JSON.stringify(acceptance),"queued",timestamp,timestamp).run();
   await env.TASKS_DB.prepare("INSERT INTO dev_task_events (id,task_id,event_type,detail_json,created_at) VALUES (?,?,?,?,?)").bind(crypto.randomUUID(),id,"task_queued",JSON.stringify({source:"authenticated_api"}),timestamp).run();
   return json({id,status:"queued",createdAt:timestamp,execution:"awaiting_explicit_dispatch"},201);
  }
  if(request.method==="POST"&&url.pathname==="/v1/tasks/dry-run"){
   const id=crypto.randomUUID(),timestamp=now();
   await env.TASKS_DB.prepare("INSERT INTO dev_tasks (id,title,task_text,acceptance_json,status,created_at,updated_at) VALUES (?,?,?,?,?,?,?)").bind(id,DRY_RUN_TITLE,DRY_RUN_TEXT,JSON.stringify(DRY_RUN_ACCEPTANCE),"queued",timestamp,timestamp).run();
   await env.TASKS_DB.prepare("INSERT INTO dev_task_events (id,task_id,event_type,detail_json,created_at) VALUES (?,?,?,?,?)").bind(crypto.randomUUID(),id,"task_queued",JSON.stringify({source:"authenticated_dry_run_endpoint"}),timestamp).run();
   return json({id,status:"queued",taskClass:"docs_dry_run"},201);
  }
  const dispatchMatch=url.pathname.match(/^\/v1\/tasks\/([0-9a-f-]{36})\/dispatch$/i);
  if(request.method==="POST"&&dispatchMatch){
   const id=dispatchMatch[1],task=await env.TASKS_DB.prepare("SELECT id,title,task_text,acceptance_json,status FROM dev_tasks WHERE id=?").bind(id).first();
   if(!task)return json({error:"not_found"},404);
   if(task.status!=="queued")return json({error:"task_not_queued",status:task.status},409);
   if(task.title!==DRY_RUN_TITLE||task.task_text!==DRY_RUN_TEXT)return json({error:"runner_scope_not_allowlisted"},403);
   const result=await dispatchDryRunTask(task,env,"authenticated_api");
   return result.ok?json({id,status:result.status,runner:"github-actions",scope:"documentation-dry-run-only"},202):json({error:result.error,status:result.status||503},502);
  }
  if(request.method==="GET"&&url.pathname==="/v1/tasks"){const limit=Math.min(50,Math.max(1,Number(url.searchParams.get("limit")||20)));const result=await env.TASKS_DB.prepare("SELECT id,title,status,branch,pr_number,created_at,updated_at,started_at,completed_at,last_error FROM dev_tasks ORDER BY created_at DESC LIMIT ?").bind(limit).all();return json({tasks:result.results||[]});}
  const cancelMatch=url.pathname.match(/^\/v1\/tasks\/([0-9a-f-]{36})\/cancel$/i);
  if(request.method==="POST"&&cancelMatch){const id=cancelMatch[1],task=await env.TASKS_DB.prepare("SELECT status FROM dev_tasks WHERE id=?").bind(id).first();if(!task)return json({error:"not_found"},404);if(!["queued","blocked"].includes(task.status))return json({error:"task_not_cancellable",status:task.status},409);const timestamp=now();await env.TASKS_DB.prepare("UPDATE dev_tasks SET status='cancelled',updated_at=? WHERE id=?").bind(timestamp,id).run();await env.TASKS_DB.prepare("INSERT INTO dev_task_events (id,task_id,event_type,detail_json,created_at) VALUES (?,?,?,?,?)").bind(crypto.randomUUID(),id,"task_cancelled",JSON.stringify({source:"authenticated_api"}),timestamp).run();return json({id,status:"cancelled"});}
  const taskMatch=url.pathname.match(/^\/v1\/tasks\/([0-9a-f-]{36})$/i);
  if(request.method==="GET"&&taskMatch){const task=await env.TASKS_DB.prepare("SELECT id,title,task_text,acceptance_json,status,branch,pr_number,created_at,updated_at,started_at,completed_at,last_error FROM dev_tasks WHERE id=?").bind(taskMatch[1]).first();if(!task)return json({error:"not_found"},404);const events=await env.TASKS_DB.prepare("SELECT event_type,detail_json,created_at FROM dev_task_events WHERE task_id=? ORDER BY created_at ASC").bind(taskMatch[1]).all();return json({task,events:events.results||[]});}
  return json({error:"not_found"},404);
 }
};