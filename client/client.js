(()=> {
 // Respect Chrome desktop-site mode: Android desktop UA commonly reports X11/Linux x86_64 even if UA Client Hints still reports a mobile device.
 const ua=navigator.userAgent||'', uaLooksDesktop=/Windows NT|Macintosh|X11|Linux x86_64|CrOS/i.test(ua), uaLooksMobile=/Android.*Mobile|iPhone|iPad|iPod|Mobile/i.test(ua);
 const desktopSiteMode=uaLooksDesktop||(!!navigator.userAgentData&&!navigator.userAgentData.mobile)||!uaLooksMobile;
 if(desktopSiteMode) document.documentElement.classList.add("cockpit-desktop-mode");
 const API="https://api.star69ai.com";
 const $=s=>document.querySelector(s);
 let clerk=null,customer=null,loading=false,usageRefreshInFlight=false,usageRefreshTimer=null,allCalls=[],callEmailDefault="",flexCanReceiveCalls=false,customerControlledBillingState=null,customerControlledCatalog=[];
 function note(t,e=false){const n=$("#notice");n.textContent=t;n.classList.remove("hidden","error");if(e)n.classList.add("error")}
 async function api(path,opts={}){const token=await clerk.session?.getToken();if(!token)throw Error("Please sign in again.");const r=await fetch(API+path,{...opts,headers:{Accept:"application/json",...(opts.body?{"Content-Type":"application/json"}:{}),Authorization:"Bearer "+token,...(opts.headers||{})}});const d=await r.json().catch(()=>({}));if(!r.ok){const error=new Error(d.error||"Request failed ("+r.status+")");error.referenceId=d.referenceId||null;error.providerCode=d.providerCode||null;error.providerStatus=d.providerStatus||r.status;throw error}return d}
 function safe(s){return String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]))}
 function fmtDate(v){if(!v)return "—";const n=Number(v);const d=new Date(Number.isFinite(n)?(n>1e12?n:n*1000):v);return Number.isNaN(d.getTime())?"—":d.toLocaleString()}
 function safeHttps(v){try{const u=new URL(v);return u.protocol==="https:"?u.href:""}catch{return ""}}
 function money(v){return new Intl.NumberFormat("en-US",{style:"currency",currency:"USD"}).format(v)}
 function showPage(page){
  const labels={overview:["Mission Control","A clear view of your receptionist and business activity."],integrations:["Integrations","Connect your existing business tools through Star69AI-managed setup."],intelligence:["Receptionist Intelligence","Call analysis, missed opportunities and receptionist improvements."],"call-shield":["Call Shield","Configure repeat-caller protection and maximum call duration."],receptionist:["Agents","Review your assigned AI receptionist and request managed configuration changes."],"phone-numbers":["Phone Numbers","View business numbers assigned to your workspace and check deployment readiness."],billing:["Plan & billing","Manage your subscription, usage and business profile."],addons:["Upgrades & add-ons","Extend your receptionist with additional capabilities."],calls:["Call activity","Review recent calls, summaries, transcripts and recordings."],support:["Crew Support","Open a channel with our Crew, request changes and track your support requests."],crew:["Crew Directory","Meet the specialist roles behind your Star69AI managed service and learn what each one does."],knowledge:["Knowledge center","Guides to your receptionist, features, usage, billing and support."]};
  document.querySelectorAll("[data-page-panel]").forEach(p=>p.classList.toggle("active",p.dataset.pagePanel===page));
  document.querySelectorAll(".client-nav-item").forEach(b=>{const active=b.dataset.page===page;b.classList.toggle("active",active);if(active)b.setAttribute("aria-current","page");else b.removeAttribute("aria-current")});
  document.querySelectorAll(".cockpit-top-tab").forEach(b=>{const active=b.dataset.page===page;b.classList.toggle("active",active);if(active)b.setAttribute("aria-current","page");else b.removeAttribute("aria-current")});
  $("#workspace")?.classList.remove("cockpit-drawer-open");document.body.classList.remove("cockpit-drawer-active");$("#cockpit-menu-toggle")?.setAttribute("aria-expanded","false");
  const label=labels[page]||labels.overview;$("#client-page-title").textContent=label[0];$("#client-page-description").textContent=label[1];
  try{history.replaceState(null,"",page==="overview"?"#overview":"#"+page)}catch{}
  if(page==="knowledge")initKnowledgeSearch();
  if(page==="crew")loadCrewOperations();
 }
 function initKnowledgeSearch(){
  const input=$("#knowledge-search"),status=$("#knowledge-search-status"),articles=[...document.querySelectorAll(".knowledge-article")],groups=[...document.querySelectorAll(".knowledge-group")];
  if(!input||input.dataset.bound)return;
  input.dataset.bound="1";
  input.addEventListener("input",()=>{
    const q=input.value.trim().toLowerCase();let matches=0;
    articles.forEach(article=>{const hit=!q||article.textContent.toLowerCase().includes(q);article.hidden=!hit;if(q&&hit){article.open=true;matches++}});
    groups.forEach(group=>{group.hidden=!!q&&!group.querySelector(".knowledge-article:not([hidden])")});
    if(status)status.textContent=q?(matches+" matching guide"+(matches===1?"":"s")+" found. Clear the search to browse every topic."):"Browse the guides below or search for a topic.";
  });
}
document.addEventListener("click",e=>{const link=e.target.closest(".knowledge-category-grid a");if(link){const target=document.querySelector(link.getAttribute("href"));if(target){document.querySelectorAll(".knowledge-group").forEach(g=>g.hidden=false);const input=$("#knowledge-search");if(input){input.value="";input.dispatchEvent(new Event("input"))}}}});

 function showSignedOut(){$("#auth").classList.remove("hidden");$("#app").classList.add("hidden");$("#session-pill").textContent="Signed out";$("#eli-widget")?.setAttribute("hidden","")}
 function renderOnboarding(onboarding){
  const root=$("#onboarding-panel");if(!root)return;
  const stage=$("#onboarding-stage"),message=$("#onboarding-message"),approve=$("#approve-demo"),subscribe=$("#start-subscription"),setup=$("#pay-setup-fee");
  approve.hidden=true;subscribe.hidden=true;setup.hidden=true;
  if(!onboarding){root.hidden=true;return}root.hidden=false;
  const ready=!!onboarding.agent_id&&onboarding.status==="provisioned",approved=!!onboarding.demoApproved,paid=onboarding.plan_payment_status==="paid",setupPaid=onboarding.setup_status==="paid"||onboarding.setup_status==="not_required",monthly=onboarding.billing_cadence==="monthly";
  const paymentSteps=monthly?[["Single secure payment: $69.69 setup + first month",paid&&setupPaid]]:[["Membership payment confirmed",paid],["Setup fee confirmed",setupPaid]];
  const steps=[["Demo receptionist prepared",ready],["Demo approved",approved],...paymentSteps,["Managed live setup and call testing",false]];
  const currentStep=steps.findIndex(step=>!step[1]);
  const stepRoot=$("#onboarding-steps");
  if(stepRoot)stepRoot.innerHTML=steps.map((step,index)=>"<li class=\"launch-step "+(step[1]?"complete":index===currentStep?"current":"upcoming")+"\" data-state=\""+(step[1]?"complete":index===currentStep?"current":"upcoming")+"\"><span class=\"launch-step-marker\">"+(step[1]?"✓":String(index+1))+"</span><span>"+safe(step[0])+"</span><small>"+(step[1]?"Complete":index===currentStep?"Next step":"Up next")+"</small></li>").join("");
  if(!ready){stage.textContent="Demo in preparation";message.textContent="We are building your personalized demo receptionist and preparing your client account. Refresh this page shortly.";return}
  if(!approved){stage.textContent="Demo ready for review";message.textContent="Your personalized demo receptionist is ready. Review it in the Receptionist section. When you are satisfied, approve the demo to continue. No payment has been taken.";approve.hidden=false;return}
  if(!paid){stage.textContent="Payment due";message.textContent=monthly?"Your demo is approved. Complete one secure checkout for your selected monthly plan plus the one-time $69.69 managed setup fee. No separate setup checkout is required.":"Your demo is approved. Complete your selected service checkout to continue.";subscribe.hidden=false;return}
  if(!setupPaid){stage.textContent="Payment verification required";message.textContent="We are confirming your initial membership and one-time setup payment. Refresh this page shortly or contact support if the status does not update.";return}
  stage.textContent="Payments verified";message.textContent="Your demo is approved and required payments are verified. Our Crew can now complete live agent configuration, phone-number assignment and final call testing. Your receptionist will not answer production calls until that work is complete.";
 }
 async function handleOnboardingAction(button,path,successMessage){
  button.disabled=true;const original=button.textContent;button.textContent="Please wait…";
  try{const d=await api(path,{method:"POST",body:"{}"});if(d.approvalUrl)location.assign(d.approvalUrl);else if(d.stripeUrl)location.assign(d.stripeUrl);else if(d.completeUrl)location.assign(d.completeUrl);else{note(successMessage||"Updated.");await load()}}
  catch(e){note(e.message,true);button.disabled=false;button.textContent=original}
 }
   async function captureCustomerMinuteTopupReturn(){
   const q=new URLSearchParams(location.search);
   if(q.get("cc_minute_topup_cancelled")==="1"){history.replaceState(null,"",location.pathname+"#billing");note("Minute Vault purchase cancelled. No minutes were added.");return}
   if(q.get("cc_minute_topup")!=="1"||!q.get("token"))return;
   note("PayPal approved your Minute Vault purchase. Verifying payment before crediting minutes…");
   try{const d=await api("/api/client/billing/customer-controlled/paypal/capture",{method:"POST",body:JSON.stringify({orderId:q.get("token")})});history.replaceState(null,"",location.pathname+"#billing");note("PayPal verified. "+Number(d.minutes||0).toLocaleString()+" minutes have been added to your Minute Vault.");}
   catch(e){note("PayPal verification did not complete: "+e.message,true)}
  }
async function captureSetupReturn(){
  const q=new URLSearchParams(location.search);
  if(q.has("cc_setup_payment")||q.has("cc_setup_payment_cancelled")||q.has("setup_payment")||q.has("setup_payment_cancelled")){
   history.replaceState(null,"",location.pathname+"#overview");
   showPage("overview");
   note("Separate setup-fee payments are retired. Your $69.69 setup fee is now collected together with the first monthly payment in one secure checkout.");
  }
 }
 async function captureWalletTopupReturn(){
  const q=new URLSearchParams(location.search);
  if(q.get("payg_topup_cancelled")==="1"){note("The PayPal top-up was cancelled. No wallet credit was added.");history.replaceState(null,"",location.pathname+"#billing");return}
  if(q.get("payg_topup")!=="1"||!q.get("token")||!q.get("topup_id"))return;
  note("PayPal approved your wallet top-up. Verifying the payment before adding credit…");
  try{const d=await api("/api/client/payg-wallet/topup/capture",{method:"POST",body:JSON.stringify({topupId:q.get("topup_id"),orderId:q.get("token")})});history.replaceState(null,"",location.pathname+"#billing");note("PayPal verified. "+money(Number(d.amountCents||0)/100)+" has been added to your Flex wallet.")}
  catch(e){note("Wallet top-up verification did not complete: "+e.message,true)}
 }
 async function loadFlexWallet(){
  const panel=$("#flex-wallet-panel");flexCanReceiveCalls=false;if(!panel)return;
  if(customer?.plan!=="flex"){panel.hidden=true;return}
  panel.hidden=false;
  try{
   const d=await api("/api/client/payg-wallet");flexCanReceiveCalls=!!d.canReceiveCalls;
   $("#flex-wallet-balance").textContent=money(Number(d.balanceCents||0)/100);
   $("#flex-wallet-status").textContent=d.walletStatus||"not funded";
   $("#flex-wallet-eligibility").textContent=d.canReceiveCalls?"Ready":"Paused";$("#flex-wallet-note").textContent=d.activationNote||"Star69AI must assign your receptionist and phone number before live calls can connect.";
   const rows=d.transactions||[];
   $("#flex-wallet-history").innerHTML=rows.length?'<table><thead><tr><th>DATE</th><th>ACTIVITY</th><th>AMOUNT</th><th>DETAIL</th></tr></thead><tbody>'+rows.map(x=>'<tr><td>'+safe(fmtDate(x.created_at))+'</td><td>'+safe(x.entry_type||"wallet")+'</td><td>'+money(Number(x.amount_cents||0)/100)+'</td><td>'+safe(x.note||x.source_ref||"—")+'</td></tr>').join("")+'</tbody></table>':'<div class="empty">No wallet activity yet. Add credit to enable Flex calls.</div>';
  }catch(e){flexCanReceiveCalls=false;$("#flex-wallet-history").innerHTML='<div class="empty">'+safe(e.message)+'</div>'}
 }

 function renderUsage(usage,included,plan){
  const used=Math.max(0,Number(usage.minutes||0)),allowance=Math.max(0,Number(included||0)),vault=Math.max(0,Number(usage.vaultMinutes||0)),vaultUsed=Math.max(0,Number(usage.vaultUsedThisMonth||0)),pct=allowance?Math.min(100,used/allowance*100):0;
  const includedRemaining=Math.max(0,allowance-used),totalRemaining=includedRemaining+vault;
  const breakdown=$("#usage-breakdown");if(breakdown)breakdown.hidden=String(plan||"").toLowerCase()==="flex";
  const setMetric=(id,value)=>{const node=$(id);if(node)node.textContent=value};
  setMetric("#usage-included-used",used.toLocaleString()+" min");
  setMetric("#usage-included-remaining",includedRemaining.toLocaleString()+" min");
  setMetric("#usage-vault-available",vault.toLocaleString()+" min");
  setMetric("#usage-vault-used",vaultUsed.toLocaleString()+" min");
  setMetric("#usage-overage-used","Not offered");
  setMetric("#usage-overage-remaining","Not offered");
  $("#usage-percent").textContent=Math.round(pct)+"%";
  const fill=$("#usage-fill"),track=$(".usage-track");
  fill.style.width=pct+"%";
  fill.classList.remove("usage-warn-50","usage-warn-75","usage-warn-90","over-limit");
  if(pct>=90)fill.classList.add("usage-warn-90");
  else if(pct>=75)fill.classList.add("usage-warn-75");
  else if(pct>=50)fill.classList.add("usage-warn-50");
  if(track)track.setAttribute("aria-valuenow",String(Math.round(pct)));
  const threshold=$("#usage-threshold-notice");
  if(threshold){
   threshold.classList.remove("warning","critical");
   if(pct>=90){threshold.textContent="You have used at least 90% of this month's included minutes. Purchase a one-time minute bundle if you need more call capacity.";threshold.classList.add("critical")}
   else if(pct>=75){threshold.textContent="You have used at least 75% of this month's included minutes. Your purchased Minute Vault balance remains available.";threshold.classList.add("warning")}
   else if(pct>=50){threshold.textContent="You have used at least 50% of this month's included minutes. Your included and purchased balances are shown below.";threshold.classList.add("warning")}
   else{threshold.textContent="Usage is below 50% of your included monthly minutes."}
  }
  $("#usage-left").textContent=totalRemaining.toLocaleString()+" total minutes remaining";
  $("#usage-total").textContent=used.toLocaleString()+" of "+allowance.toLocaleString()+" included minutes used";
  if($("#vault-balance"))$("#vault-balance").textContent=vault.toLocaleString();
  if($("#vault-used"))$("#vault-used").textContent=vaultUsed.toLocaleString()+" min";
  if($("#vault-overage"))$("#vault-overage").textContent="Not offered";
  if($("#overage-rate"))$("#overage-rate").textContent=String(plan||"").toLowerCase()==="flex"?money(0.49)+" / minute":"Not offered";
  const protection=$("#overage-protection-note");
  if(protection)protection.textContent="No automatic overages or surprise usage charges. New calls pause when included and purchased minutes are exhausted. Purchase a one-time minute bundle to resume service.";
  $("#minutes-used").textContent=used.toLocaleString();
  $("#minutes-included").textContent=allowance.toLocaleString()+" included minutes";
 }
function renderCalls(calls,defaultEmail=""){
  allCalls=Array.isArray(calls)?calls:[];
  callEmailDefault=defaultEmail||"";
  const select=$("#call-status-filter"),current=select?.value||"";
  if(select){
   const statuses=[...new Set(allCalls.map(c=>String(c.call_status||"").trim()).filter(Boolean))].sort((a,b)=>a.localeCompare(b));
   select.innerHTML='<option value="">All statuses</option>'+statuses.map(status=>'<option value="'+safe(status.toLowerCase())+'">'+safe(status)+'</option>').join("");
   select.value=statuses.some(status=>status.toLowerCase()===current)?current:"";
  }
  renderFilteredCalls();
 }
 function renderFilteredCalls(){
  const root=$("#calls-table");if(!root)return;
  const count=$("#calls-filter-count");
  if(!allCalls.length){root.innerHTML='<div class="empty">No calls have been recorded for your account yet.</div>';if(count)count.textContent="No calls yet";return}
  const query=($("#call-search")?.value||"").trim().toLowerCase(),statusFilter=$("#call-status-filter")?.value||"";
  const calls=allCalls.filter(c=>{
   const haystack=[c.from_number,c.to_number,c.call_summary,c.transcript,c.call_status,c.direction].map(v=>String(v||"")).join(" ").toLowerCase();
   return (!query||haystack.includes(query))&&(!statusFilter||String(c.call_status||"").toLowerCase()===statusFilter);
  });
  if(count)count.textContent="Showing "+calls.length+" of "+allCalls.length+" calls";
  if(!calls.length){root.innerHTML='<div class="empty">No calls match those search and status filters. Try a different search or choose All statuses.</div>';return}
  root.innerHTML='<table><thead><tr><th>DATE</th><th>CALLER</th><th>STATUS</th><th>DURATION</th><th>SUMMARY</th><th></th></tr></thead><tbody>'+calls.map((c,i)=>{
   const summary=c.call_summary||"No summary available",transcript=c.transcript||"",recording=safeHttps(c.recording_url);
   const callId=String(c.call_id||"");
   const detail='<div class="call-detail-grid"><div><section class="call-insight-panel"><div class="eyebrow">CALL AT A GLANCE</div><div class="call-insight-grid"><div><small>CALLER</small><b>'+safe(c.from_number||"Unknown")+'</b></div><div><small>CALL RESULT</small><b>'+safe(c.call_status||"Not reported")+'</b></div><div><small>SENTIMENT</small><b>'+safe(c.user_sentiment||"Not reported")+'</b></div><div><small>DIRECTION</small><b>'+safe(c.direction||"Not reported")+'</b></div><div><small>DURATION</small><b>'+Math.ceil(Number(c.duration_ms||0)/60000)+' min</b></div><div><small>DISCONNECTION</small><b>'+safe(c.disconnection_reason||"Not reported")+'</b></div></div><h4>What the caller discussed</h4><p>'+safe(summary)+'</p><p class="small">Callback requests and lead urgency are not separate structured fields in the current call record. Review the transcript before deciding on follow-up.</p></section><form class="call-email-form" data-call-id="'+safe(callId)+'"><label class="small" for="call-email-'+i+'">Send call details to email</label><div class="row"><input id="call-email-'+i+'" name="email" type="email" value="'+safe(callEmailDefault)+'" placeholder="name@business.com" required><button class="btn secondary" type="submit">Email details</button></div><label class="small"><input type="checkbox" name="authorized" required> I confirm this recipient is authorized to receive this call information.</label><span class="small email-status" role="status"></span></form></div><div><b>Transcript</b><pre class="transcript">'+safe(transcript||"No transcript available for this call.")+'</pre>'+(recording?'<audio class="call-audio" controls preload="none" src="'+safe(recording)+'">Your browser does not support audio playback.</audio><a class="small recording-link" href="'+safe(recording)+'" target="_blank" rel="noopener noreferrer">Open recording in new tab ↗</a>':'<span class="small">No recording available</span>')+'</div></div>';
   return '<tr><td>'+safe(fmtDate(c.start_timestamp))+'</td><td>'+safe(c.from_number||"Unknown")+'</td><td><span class="status">'+safe(c.call_status||"—")+'</span></td><td>'+Math.ceil((c.duration_ms||0)/60000)+' min</td><td><div class="call-summary">'+safe(summary)+'</div></td><td><button class="btn secondary call-toggle" type="button" data-call-index="'+i+'" aria-expanded="false">Details</button></td></tr><tr class="call-detail-row hidden" data-detail-index="'+i+'"><td colspan="6">'+detail+'</td></tr>';
  }).join("")+'</tbody></table>';
  root.querySelectorAll(".call-toggle").forEach(b=>b.addEventListener("click",()=>{const row=root.querySelector('[data-detail-index="'+b.dataset.callIndex+'"]');const open=row.classList.toggle("hidden")===false;b.setAttribute("aria-expanded",String(open));b.textContent=open?"Hide":"Details"}));
  root.querySelectorAll(".call-email-form").forEach(form=>form.addEventListener("submit",async e=>{
   e.preventDefault();const button=form.querySelector('button[type="submit"]'),status=form.querySelector(".email-status"),email=form.elements.email.value.trim();
   if(!form.elements.authorized.checked){status.textContent="Please confirm the recipient is authorized.";return}
   button.disabled=true;status.textContent="Sending…";
   try{await api("/api/client/calls/"+encodeURIComponent(form.dataset.callId)+"/email",{method:"POST",body:JSON.stringify({email})});status.textContent="Call details emailed successfully."}
   catch(err){
    const emailErrors={
     email_sender_not_configured_check_resend:"Email sending is not configured correctly. Please contact support.",
     email_provider_rate_limited_try_again:"The email service is temporarily rate-limiting requests. Please wait a moment and try again.",
     email_provider_temporarily_unavailable_try_again:"The email service could not confirm delivery. Please wait a moment and try again.",
     email_provider_rejected_request_contact_support:"The email service rejected this request. Please contact support so we can investigate."
    };
    status.textContent=(emailErrors[err.message]||err.message)+(err.referenceId?" Reference: "+err.referenceId:"")+(err.providerCode?" (provider code: "+err.providerCode+")":"");button.disabled=false
   }
  }));
 }
 async function loadCallEmailSettings(){
  const enabled=$("#call-email-enabled"),recipients=$("#call-email-recipients"),status=$("#call-email-settings-status");
  if(!enabled||!recipients)return;
  try{const d=await api("/api/client/call-email-settings");enabled.checked=!!d.enabled;recipients.value=(d.recipients||[]).join("\n");renderCallEmailSummary(d.enabled,d.recipients||[]);if(status)status.textContent=""}
  catch(e){if(status)status.textContent=e.message}
 }
 function renderCallEmailSummary(enabled,recipients){
  const node=$("#call-email-preference-summary");if(!node)return;
  const count=Array.isArray(recipients)?recipients.length:0;
  node.textContent=enabled?"Automatic summaries are ON · "+count+" authorized recipient"+(count===1?"":"s")+".":"Automatic summaries are OFF · No automatic call emails will be sent.";
  node.dataset.state=enabled?"enabled":"disabled";
 }
 async function saveCallEmailSettings(e){
  e.preventDefault();const button=$("#save-call-email-settings"),status=$("#call-email-settings-status");
  button.disabled=true;status.textContent="Saving…";
  try{const recipients=$("#call-email-recipients").value.split(";").join(",").split(",").join("\n").split("\n").map(x=>x.trim()).filter(Boolean);
   if(recipients.length>10)throw Error("You can add up to 10 email recipients.");
   if(recipients.some(x=>x.length>254||x.indexOf("@")<1||x.lastIndexOf(".")<x.indexOf("@")+2))throw Error("Check the recipient email addresses and try again.");
   if($("#call-email-enabled").checked&&!recipients.length)throw Error("Add at least one authorized recipient before enabling automatic summaries.");
   const saved=await api("/api/client/call-email-settings",{method:"PUT",body:JSON.stringify({enabled:$("#call-email-enabled").checked,recipients})});
   renderCallEmailSummary(saved.enabled,saved.recipients||recipients);status.textContent="Email preferences saved."}
  catch(err){status.textContent=err.message}
  finally{button.disabled=false}
 }

 const ticketCategory={change_request:"Change request",technical_support:"Technical support",concern:"Concern or complaint",billing:"Billing question",general:"General question"};
 const ticketStatus={open:"Open",in_progress:"In progress",waiting_on_customer:"Waiting on you",resolved:"Resolved",closed:"Closed"};
 function renderTickets(items){const root=$("#support-ticket-list");if(!root)return;if(!items.length){root.innerHTML='<div class="support-empty"><span>✳</span><b>No support requests yet</b><p>When you submit a request, you can track its status and our replies here.</p></div>';return}root.innerHTML=items.map(t=>'<article class="support-ticket"><div class="support-ticket-top"><div><span class="support-ticket-category">'+safe(ticketCategory[t.category]||t.category)+'</span><h4>'+safe(t.subject)+'</h4></div><span class="ticket-status '+safe(t.status)+'">'+safe(ticketStatus[t.status]||t.status)+'</span></div><p class="support-ticket-description">'+safe(t.description)+'</p><div class="support-ticket-meta"><span>Ticket #'+safe(String(t.id).slice(0,8).toUpperCase())+'</span><span>'+safe(fmtDate(t.created_at))+'</span><span class="ticket-priority '+safe(t.priority)+'">'+safe(t.priority)+' priority</span></div>'+(t.admin_reply?'<div class="support-reply"><b>Reply from support</b><p>'+safe(t.admin_reply)+'</p><span>'+safe(fmtDate(t.updated_at))+'</span></div>':'')+'</article>').join("")}
 async function loadTickets(){const root=$("#support-ticket-list");if(!root)return;root.innerHTML='<div class="empty">Loading support requests…</div>';try{const d=await api("/api/client/support-tickets");renderTickets(d.tickets||[])}catch(e){root.innerHTML='<div class="empty">'+safe(e.message)+'</div>'}}
 async function submitTicket(e){e.preventDefault();const form=e.currentTarget,button=$("#support-submit"),status=$("#support-form-status");button.disabled=true;status.textContent="Submitting securely…";try{const p=Object.fromEntries(new FormData(form).entries());await api("/api/client/support-tickets",{method:"POST",body:JSON.stringify(p)});form.reset();status.textContent="Your request has been submitted. You can track it below.";await loadTickets()}catch(err){status.textContent=err.message}finally{button.disabled=false}}

 const addonNames={custom_ai_workflow:"Custom AI Workflow",custom_integration:"Custom Business Integration",directory_operator:"Intelligent Directory Operator"};
 function addonStatus(v){return ({requested:"Request received",approved:"Approved",in_progress:"In progress",active:"Active",declined:"Not approved",cancelled:"Cancelled"})[v]||v}
 async function refreshUsageSummary(){
  if(!customer||document.hidden||usageRefreshInFlight)return;
  usageRefreshInFlight=true;
  try{
   const data=await api("/api/client/usage-summary");
   if(!data.available)return;
   const set=(selector,value)=>{const node=$(selector);if(node)node.textContent=value};
   const used=Math.max(0,Number(data.usedMinutes||0)),available=Math.max(0,Number(data.availableMinutes||0)),reserved=Math.max(0,Number(data.reservedMinutes||0));
   if(data.billingModel==="customer_controlled_v1"){
    set("#cc-used-minutes",used.toFixed(2));
    set("#cc-total-remaining",available.toFixed(2));
    set("#cc-available-minutes",Math.max(0,Number(data.vaultAvailableMinutes||0)).toFixed(2));
    set("#cc-included-minutes",Math.max(0,Number(data.includedAvailableMinutes||0)).toFixed(2));
    set("#cc-reserved-minutes",reserved.toFixed(2));
    set("#cc-usage-updated","Updated "+new Date(data.updatedAt||Date.now()).toLocaleTimeString());
   }else{
    set("#usage-included-used",used.toFixed(2)+" min");
    set("#usage-included-remaining",Math.max(0,Number(data.includedAvailableMinutes||0)).toFixed(2)+" min");
    set("#usage-vault-available",Math.max(0,Number(data.vaultAvailableMinutes||0)).toFixed(2)+" min");
    set("#usage-left",available.toFixed(2)+" minutes available");
    set("#minutes-used",used.toFixed(2));
   }
  }catch(error){console.warn("Usage refresh unavailable",error)}
  finally{usageRefreshInFlight=false}
 }
 async function loadCustomerControlledBilling(){
  const query=new URLSearchParams(window.location.search),billingReturn=query.get("billing"),returnIntentId=query.get("intent_id");
  if(billingReturn==="customer-controlled-cancelled"||billingReturn==="addon-cancelled"){
   try{
    const result=returnIntentId?await api("/api/client/billing/customer-controlled/cancel-checkout",{method:"POST",body:JSON.stringify({intentId:returnIntentId})}):{canceled:false,status:"unknown"};
    if(result.canceled)note("Checkout canceled. No payment was taken; you can return whenever you're ready.");
    else if(result.status==="complete")note("Your checkout is complete. We're confirming the payment and updating your account.");
    else note("Checkout status: "+(result.status||"unknown")+". Please check your billing history or contact support if needed.");
   }catch(error){note(error.message||"We could not confirm the checkout status. Please contact support before trying again.",true)}
   window.history.replaceState({},document.title,window.location.pathname);
  }else if(billingReturn==="customer-controlled-success"||billingReturn==="addon-success"){
   note("Checkout returned successfully. Your payment is being securely confirmed and your account is updating; refresh in a moment if the new details are not visible yet.");
   window.history.replaceState({},document.title,window.location.pathname);
  }
  const panel=$("#customer-controlled-billing-panel");if(!panel)return;
  const legacyUsage=$("#legacy-usage-panel"),legacyOnboarding=$("#legacy-onboarding-panel"),legacyBilling=$("#legacy-plan-billing-panel"),flexPanel=$("#flex-wallet-panel"),overview=$("#cc-overview-summary"),addonPanel=$("#customer-addon-marketplace");
  const restoreLegacy=(state={})=>{
   panel.hidden=false;if(overview)overview.hidden=false;if(addonPanel)addonPanel.hidden=false;
   if(legacyUsage)legacyUsage.hidden=true;if(legacyBilling)legacyBilling.hidden=true;if(flexPanel)flexPanel.hidden=true;
   const status=$("#cc-billing-status"),checkout=$("#cc-checkout"),message=$("#cc-checkout-status"),market=$("#customer-addon-marketplace-items");
   const existingAgreement=!!state.legacyCustomer,loadFailed=!!state.error,gateNotice=$("#cc-billing-gate-notice"),purchasePanel=$("#cc-bundle-purchase"),autoTopupPanel=$("#cc-auto-topup-panel"),portal=$("#billing-portal"),callsToggle=$("#cc-calls-toggle");
   if(status){status.textContent=loadFailed?"STATUS CHECK FAILED":existingAgreement?"LEGACY BILLING · REVIEW":"ACTIVATION PENDING";status.className="pill billing-gated";}
   if(gateNotice){gateNotice.hidden=false;const heading=gateNotice.querySelector("h3"),copy=gateNotice.querySelector("p");if(heading)heading.textContent=loadFailed?"Billing status could not be loaded":existingAgreement?"Your existing billing agreement is preserved":"Billing activation is not complete";if(copy)copy.textContent=loadFailed?"We could not securely retrieve your billing information. No checkout or billing changes are available until this connection is restored. Refresh later or contact support.":existingAgreement?"Your existing agreement and payment history are being preserved. Retired plans are not available for new checkout; contact our Crew to review your current arrangement.":"Your account is safe. Self-service checkout is temporarily locked while Star69AI completes payment and account-verification checks. No new charge can be started from this dashboard.";}
   if(purchasePanel)purchasePanel.hidden=true;if(autoTopupPanel)autoTopupPanel.hidden=true;
   if(checkout)checkout.disabled=true;
   if(portal&&!existingAgreement){portal.disabled=true;portal.title="Billing portal becomes available after your billing account is linked";}
   if(callsToggle)callsToggle.hidden=true;
   ["#cc-included-minutes","#cc-used-minutes","#cc-total-remaining","#cc-available-minutes","#cc-reserved-minutes"].forEach(id=>{const node=$(id);if(node)node.textContent="—"});
   const membership=$("#cc-membership-name"),period=$("#cc-membership-period");if(membership)membership.textContent=existingAgreement?"Existing agreement":"Not connected";if(period)period.textContent="Contact support to verify account billing";
   if(message)message.textContent=loadFailed?"Billing information could not be loaded. No payment action is available.":existingAgreement?"Your existing billing agreement is preserved. New plan or minute purchases are paused until our Crew reviews your account.":"Checkout is locked while the payment launch gate remains closed. No payment method or active membership is assumed.";
   if(market)market.innerHTML='<div class="empty">Optional paid add-ons are not available until billing activation and catalog verification are complete. You can request custom work in Upgrades &amp; add-ons.</div>';
  };
  try{
   const data=await api("/api/client/billing/customer-controlled");
   if(!data.available){customerControlledBillingState=null;customerControlledCatalog=[];restoreLegacy(data);return}
   customerControlledBillingState=data;
   const gateNotice=$("#cc-billing-gate-notice"),purchasePanel=$("#cc-bundle-purchase"),autoTopupPanel=$("#cc-auto-topup-panel"),portal=$("#billing-portal"),callsToggle=$("#cc-calls-toggle");if(gateNotice){gateNotice.hidden=false;const heading=gateNotice.querySelector("h3"),copy=gateNotice.querySelector("p");if(heading)heading.textContent="PayPal checkout is not available yet";if(copy)copy.textContent="PayPal is the only payment method for new billing. Checkout is unavailable while the PayPal flow is completed and verified. Existing agreements remain unchanged. Contact billing support for account-specific help."}if(purchasePanel)purchasePanel.hidden=true;if(autoTopupPanel)autoTopupPanel.hidden=true;if(portal){portal.disabled=false;portal.removeAttribute("title")}if(callsToggle)callsToggle.hidden=false;
   panel.hidden=false;if(overview)overview.hidden=false;if(addonPanel)addonPanel.hidden=false;
   if(legacyUsage)legacyUsage.hidden=true;if(legacyBilling)legacyBilling.hidden=true;if(flexPanel)flexPanel.hidden=true;
   const vault=data.minuteVault||{},availableSeconds=Math.max(0,Number(vault.availableSeconds||0)),reservedSeconds=Math.max(0,Number(vault.reservedSeconds||0)),includedAvailableSeconds=Math.max(0,Number(vault.includedAvailableSeconds||0)),includedReservedSeconds=Math.max(0,Number(vault.includedReservedSeconds||0)),disputedSeconds=Math.max(0,Number(vault.disputedSeconds||0));
   const minutes=(availableSeconds/60).toFixed(2),reserved=(reservedSeconds/60).toFixed(2);
   $("#cc-available-minutes").textContent=minutes;$("#cc-reserved-minutes").textContent=reserved;$("#cc-overview-minutes").textContent=minutes;$("#cc-included-minutes").textContent=(includedAvailableSeconds/60).toFixed(2);$("#cc-included-reset").textContent=vault.includedNextGrantAt?"Monthly included minutes reset on "+fmtDate(vault.includedNextGrantAt)+"; unused minutes do not roll over":"Monthly included minutes reset at renewal; unused minutes do not roll over";
   const membership=data.membership||null,membershipStatus=membership?.status||"not started",activeMembership=!!membership&&["active","trialing"].includes(membership.status)&&data.serviceStatus==="active",pendingMembership=!!membership&&membership.status!=="canceled"&&!activeMembership,setupFeePaid=data.setupFeePaid===true,setupPaymentAvailable=data.setupPaymentAvailable===true;
   if(legacyOnboarding)legacyOnboarding.hidden=setupFeePaid;
   const setupButton=$("#cc-pay-setup-fee");if(setupButton){setupButton.hidden=true;setupButton.disabled=true}
   const statusLabel=data.canReceiveCalls?"READY":membershipStatus==="past_due"?"PAYMENT ACTION REQUIRED":membership&&["active","trialing"].includes(membershipStatus)&&data.serviceStatus!=="active"?"BILLING REVIEW REQUIRED":"CALLS PAUSED";
   $("#cc-billing-status").textContent=statusLabel;
   $("#cc-billing-status").className="pill "+(data.canReceiveCalls?"active":"");
   $("#cc-membership-period").textContent="Status: "+membershipStatus+(membership?.currentPeriodEnd?" · Renews/ends "+fmtDate(membership.currentPeriodEnd):"");
   $("#cc-disputed-note").hidden=disputedSeconds<=0;
   $("#cc-calls-toggle").textContent=data.callsEnabled?"Pause incoming calls":"Resume incoming calls";
   $("#cc-calls-toggle").disabled=!data.callsEnabled&&(!activeMembership||(availableSeconds+includedAvailableSeconds)<1||disputedSeconds>0);
   const membershipNames={membership_beginner:"Apollo · Launch",membership_starter:"Solaris · Growth",membership_growth:"Atlas · Scale",membership_scale:"Olympus · Enterprise",membership_standard:"Retired legacy membership",membership_prepaid_6:"Retired prepaid plan",membership_prepaid_12:"Retired prepaid plan"};
   $("#cc-membership-name").textContent=membership?membershipNames[membership.key]||membership.key:"Choose a membership";
   if(customer){$("#plan-name").textContent=membership?membershipNames[membership.key]||"Managed membership":"Managed membership";$("#plan-price").textContent="Membership and purchased minutes are billed separately";$("#subscription-status").textContent=membershipStatus}
   const catalogData=await api("/api/client/billing/customer-controlled/catalog");
   customerControlledCatalog=Array.isArray(catalogData.items)?catalogData.items:[];
   const membershipItems=customerControlledCatalog.filter(x=>x.item_type==="membership");
   const addonItems=customerControlledCatalog.filter(x=>x.item_type==="recurring_addon"&&x.billing_type==="recurring"),addonRoot=$("#customer-addon-marketplace-items"),activeEntitlements=(data.addons||[]).filter(x=>["pending","active","past_due","paused"].includes(x.status));
   if(addonRoot){
    if(disputedSeconds>0)addonRoot.innerHTML='<div class="empty">Your Minute Vault balance is under review. New add-on purchases are paused until the review is resolved.</div>';
    else if(!activeMembership)addonRoot.innerHTML='<div class="empty">'+(membership?'Your membership needs attention before optional add-ons can be activated. Review your billing status or contact Star69AI support.':'Optional managed add-ons unlock after your Star69AI membership is active. Choose a membership above to get started.')+'</div>';
    else if(!addonItems.length)addonRoot.innerHTML='<div class="empty">No priced optional add-ons are currently published. You can request custom work in Upgrades &amp; add-ons; no charge or work begins without a written quote and your approval.</div>';
    else{
     const pricedMarkup=addonItems.map(item=>{
      const entitlement=activeEntitlements.find(x=>x.catalog_key===item.catalog_key),price=money(Number(item.amount_cents||0)/100),interval=Number(item.interval_count||1)===1?"month":Number(item.interval_count||1)+" "+(item.interval_unit||"month")+"s";
      if(entitlement){
       const label=entitlement.status==="active"?"Active":entitlement.status==="past_due"?"Payment action required":entitlement.status==="paused"?"Paused":"Activation pending";
       return '<article class="addon-card"><div class="addon-icon">✧</div><h3>'+safe(item.display_name)+'</h3><p>'+safe(item.description||"Optional managed service.")+'</p><strong>'+price+' / '+safe(interval)+'</strong><span class="cc-addon-state">'+safe(label)+'</span>'+(entitlement.status==="past_due"?'<button type="button" class="btn secondary" data-addon-portal>Update billing</button>':'<p class="small">Manage or cancel this recurring add-on through your billing portal.</p>')+'</article>';
      }
      return '<article class="addon-card"><div class="addon-icon">✧</div><h3>'+safe(item.display_name)+'</h3><p>'+safe(item.description||"Optional managed service.")+'</p><strong>'+price+' / '+safe(interval)+'</strong><label class="cc-addon-consent"><input type="checkbox" data-addon-consent="'+safe(item.catalog_key)+'"> I authorize this recurring charge and have reviewed any separately disclosed usage or provider costs.</label><button type="button" class="btn addon-request" data-addon-buy="'+safe(item.catalog_key)+'">Add this service</button></article>';
     }).join("");
     addonRoot.innerHTML=pricedMarkup;
    }
    addonRoot.querySelectorAll("[data-addon-buy]").forEach(button=>button.addEventListener("click",async()=>{
     const key=button.dataset.addonBuy,consent=Array.from(addonRoot.querySelectorAll("[data-addon-consent]")).find(x=>x.dataset.addonConsent===key);
     if(!consent?.checked){note("Confirm the recurring add-on charge before continuing.",true);return}
     button.disabled=true;const original=button.textContent;button.textContent="Preparing checkout…";
     try{const result=await api("/api/client/billing/customer-controlled/addon-checkout",{method:"POST",body:JSON.stringify({addonKey:key,termsAccepted:true,billingAuthorizationAccepted:true,recurringAddonAccepted:true,idempotencyKey:crypto.randomUUID()})});if(!result.url)throw Error("Secure add-on checkout could not be created.");window.location.assign(result.url)}
     catch(error){note(error.message||"Add-on checkout could not be started.",true);button.disabled=false;button.textContent=original}
    }));

    addonRoot.querySelectorAll("[data-addon-portal]").forEach(button=>button.addEventListener("click",async()=>{try{const portal=await api("/api/billing/portal",{method:"POST",body:"{}"});if(portal.url)window.location.assign(portal.url)}catch(error){note(error.message||"Could not open billing portal.",true)}}));
   }
   let bundleItems=customerControlledCatalog.filter(x=>x.item_type==="minute_bundle"&&x.catalog_key!=="custom_minutes");
   if(!activeMembership)bundleItems=bundleItems.filter(x=>x.billing_type==="one_time");
   const membershipSelect=$("#cc-membership-select"),bundleSelect=$("#cc-bundle-select"),customTopupInput=$("#cc-custom-topup-minutes"),minuteCapNote=$("#cc-minute-cap-note");
   const balanceCapacity=Math.max(0,Math.min(5000,Number(data.minuteBalanceRemaining??5000)||0));
   const purchaseRoom=()=>Math.max(0,balanceCapacity-(activeMembership?0:Number(membershipItems.find(x=>x.catalog_key===membershipSelect.value)?.minutes_granted||0)));
   const customBaseCapacity=()=>{const room=purchaseRoom();return room>=660?Math.floor(room/1.1):Math.min(room,599);};
   const customMinutes=()=>{const value=Number(customTopupInput?.value||0);return Number.isSafeInteger(value)&&value>0&&value<=customBaseCapacity()?value:0;};
   const updateMinuteCapNote=()=>{const max=customBaseCapacity();if(customTopupInput)customTopupInput.max=String(max);if(minuteCapNote)minuteCapNote.textContent="Maximum custom purchase right now: "+max.toLocaleString()+" base minutes. Any 10% bonus also counts toward the 5,000-minute account limit.";};
   membershipSelect.innerHTML='<option value="">Select a membership</option>'+membershipItems.map(x=>{const count=Number(x.interval_count||1),unit=x.interval_unit||"month",period=count===1?"/ "+unit:"/ "+count+" "+unit+"s";return '<option value="'+safe(x.catalog_key)+'">'+safe(x.display_name)+' — '+money(Number(x.amount_cents||0)/100)+' '+period+'</option>'}).join("");
   bundleSelect.innerHTML='<option value="">Select a bundle</option>'+bundleItems.map(x=>{const base=Number(x.minutes_granted||0),bonus=base>=600?Math.floor(base*0.10):0;return '<option value="'+safe(x.catalog_key)+'" data-billing-type="'+safe(x.billing_type)+'">'+safe(x.display_name)+' — '+money(Number(x.amount_cents||0)/100)+(bonus?" · "+(base+bonus)+" minutes incl. "+bonus+" bonus":"")+(x.billing_type==="recurring"?" / month":" one time")+'</option>'}).join("");
   const updateCheckoutSummary=()=>{
    const selectedMembership=membershipItems.find(x=>x.catalog_key===membershipSelect.value),selectedBundle=bundleItems.find(x=>x.catalog_key===bundleSelect.value);
    updateMinuteCapNote();
    const rawCustom=String(customTopupInput?.value||"").trim();
    if(rawCustom&&(!/^\\d+$/.test(rawCustom)||Number(rawCustom)<1||Number(rawCustom)>customBaseCapacity())){$("#cc-checkout-summary").textContent="Your custom amount exceeds the remaining 5,000-minute account capacity, including any bonus.";return}
    const requestedBase=customMinutes()||Number(selectedBundle?.minutes_granted||0),requestedBonus=requestedBase>=600?Math.floor(requestedBase*0.10):0;
    if((rawCustom||selectedBundle)&&requestedBase+requestedBonus>purchaseRoom()){$("#cc-checkout-summary").textContent="This selection exceeds your remaining 5,000-minute account capacity. Choose a smaller amount.";return}
    if(activeMembership){
     const custom=customMinutes();
     if(custom>0&&selectedBundle){$("#cc-checkout-summary").textContent="Choose either a quick top-up package or a custom minute amount, not both.";return}
     const base=custom>0?custom:Number(selectedBundle?.minutes_granted||0),bonus=base>=600?Math.floor(base*0.10):0,amount=custom>0?custom*33:Number(selectedBundle?.amount_cents||0);
     $("#cc-checkout-summary").textContent=custom>0?"Due today: "+money(amount/100)+" for "+custom+" custom minutes"+(bonus?" plus "+bonus+" bonus minutes":"")+".":"Select a one-time minute bundle or enter a custom amount to see its exact charge.";
     return;
    }
    if(!selectedMembership){$("#cc-checkout-summary").textContent="Choose a membership to see the exact amount due today, setup fee and renewal cadence.";return}
    const custom=customMinutes();
    if(custom>0&&selectedBundle){$("#cc-checkout-summary").textContent="Choose either a quick top-up package or a custom minute amount, not both.";return}
    const months=Number(selectedMembership.interval_count||1),amount=Number(selectedMembership.amount_cents||0),monthly=selectedMembership.interval_unit==="month"&&months===1,setupFeeCents=monthly&&!setupFeePaid?6969:0,bundleAmount=custom>0?custom*33:Number(selectedBundle?.amount_cents||0),due=amount+bundleAmount+setupFeeCents,bonus=custom>=600?Math.floor(custom*0.10):custom===0&&Number(selectedBundle?.minutes_granted||0)>=600?Math.floor(Number(selectedBundle.minutes_granted)*0.10):0;
    let cadence=months===1?"Then "+money(amount/100)+" monthly; first renewal is 30 days after your receptionist is marked LIVE.":"Prepaid for "+months+" months; renews at "+money(amount/100)+" every "+months+" months unless canceled.";
    let benefit=months===6?" One month free.":months===12?" Two months free.":"";
    let detail=monthly?(setupFeePaid?" The one-time $69.69 managed setup fee is already paid.":" Includes the one-time $69.69 managed setup fee in this same secure checkout."):" Setup fee waived.";
    if(custom>0)detail+=" Includes a one-time custom "+custom+"-minute top-up"+(bonus?" with "+bonus+" bonus minutes":"")+".";
    else if(selectedBundle)detail+=" Includes a one-time "+money(bundleAmount/100)+" minute bundle.";
    $("#cc-checkout-summary").textContent="Due today through secure checkout: "+money(due/100)+". "+money(amount/100)+" membership."+detail+benefit+" "+cadence;
   };
   membershipSelect.addEventListener("change",updateCheckoutSummary);
   bundleSelect.addEventListener("change",()=>{if(bundleSelect.value&&customTopupInput)customTopupInput.value="";updateCheckoutSummary()});
   customTopupInput?.addEventListener("input",()=>{if(customMinutes()>0)bundleSelect.value="";updateCheckoutSummary()});
   updateCheckoutSummary();
   $("#cc-membership-choice").hidden=activeMembership||pendingMembership;
   const checkoutButton=$("#cc-checkout");
   checkoutButton.disabled=(!activeMembership&&!membershipItems.length)||(activeMembership&&!bundleItems.length)||pendingMembership||disputedSeconds>0;
   if(pendingMembership)$("#cc-checkout-status").textContent="Your membership is "+membershipStatus+". Resolve the existing billing status before starting another membership.";
   else if(!activeMembership&&!membershipItems.length)$("#cc-checkout-status").textContent="The approved membership catalog is not active yet. Your current billing terms remain unchanged.";
   else if(!activeMembership&&!setupFeePaid&&membershipItems.length>0)$("#cc-checkout-status").textContent="Your first secure checkout includes the selected monthly plan and the one-time $69.69 managed setup fee.";
   else $("#cc-checkout-status").textContent=activeMembership?"Choose an optional one-time minute bundle, then review its exact price in secure checkout.":"Choose your membership. Additional minute bundles are optional; review the exact total in secure checkout.";
   const renderRecurringConsent=()=>{const selected=bundleSelect.selectedOptions[0],recurring=selected?.dataset.billingType==="recurring";$("#cc-recurring-choice").hidden=!recurring;if(!recurring)$("#cc-recurring-opt-in").checked=false};
   if(!bundleSelect.dataset.bound){bundleSelect.dataset.bound="1";bundleSelect.addEventListener("change",renderRecurringConsent)}
   renderRecurringConsent();
   const purchases=Array.isArray(data.purchases)?data.purchases:[];
   $("#cc-purchase-history").innerHTML=purchases.length?purchases.slice(0,10).map(x=>{let detail={};try{detail=JSON.parse(x.metadata_json||"{}")}catch{}const base=Number(detail.baseMinutes||x.minutes_granted||0),bonus=Number(detail.bonusMinutes||0);return '<div class="cc-history-row"><div><b>'+safe(x.minutes_granted+' minutes'+(bonus?' ('+base+' + '+bonus+' bonus)':'')+' · '+(x.purchase_type==="recurring"?"Recurring bundle":"One-time bundle"))+'</b><small>'+safe(fmtDate(x.purchased_at||x.created_at))+' · '+safe(x.status)+' · '+(x.expires_at?'expires '+safe(fmtDate(x.expires_at)):'never expires')+' · '+safe((Number(x.available_seconds||0)/60).toFixed(2))+' min available</small></div><strong>'+money(Number(x.amount_cents||0)/100)+'</strong></div>'}).join(""):'<p class="small">No minute bundles purchased yet.</p>';
   const ledger=Array.isArray(data.ledger)?data.ledger:[];
   const eventNames={bundle_credit:"Bundle purchased",usage_debit:"Call usage",refund_reversal:"Refund reversal",chargeback_reversal:"Payment dispute",admin_credit:"Crew adjustment",admin_debit:"Crew adjustment",legacy_migration_credit:"Legacy balance transfer",promotional_credit:"Promotional minutes",promotional_expiry:"Minute Vault credits expired",cancellation_forfeit:"Legacy cancellation adjustment",preserved_on_service_end:"Minute balance preserved"};
   $("#cc-ledger-history").innerHTML=ledger.length?ledger.slice(0,12).map(x=>{const seconds=Number(x.delta_seconds||0),value=(Math.abs(seconds)/60).toFixed(2)+" min",positive=seconds>0;return '<div class="cc-history-row"><div><b>'+safe(eventNames[x.event_type]||x.event_type)+'</b><small>'+safe(fmtDate(x.created_at))+'</small></div><strong class="'+(positive?"cc-history-credit":"cc-history-debit")+'">'+(positive?"+":"−")+safe(value)+'</strong></div>'}).join(""):'<p class="small">Your minute activity will appear here after your first bundle purchase or call.</p>';
   updateMinuteCapNote();
   if(!checkoutButton.dataset.bound){checkoutButton.dataset.bound="1";checkoutButton.addEventListener("click",async()=>{
    const rawCustomTopup=String(customTopupInput?.value||"").trim(),selectedBundle=bundleSelect.selectedOptions[0],chosenCustomMinutes=customMinutes(),bundleKey=chosenCustomMinutes?null:bundleSelect.value,mode="one_time",membershipKey=activeMembership?null:membershipSelect.value;
    if(rawCustomTopup&&(!/^\\d+$/.test(rawCustomTopup)||Number(rawCustomTopup)<1||Number(rawCustomTopup)>customBaseCapacity())){note("Your custom purchase must fit within the remaining 5,000-minute account capacity, including any bonus minutes.",true);return}
    if(chosenCustomMinutes>0&&bundleKey){note("Choose either a quick package or a custom minute amount, not both.",true);return}
    const selectedBase=chosenCustomMinutes||Number(bundleItems.find(x=>x.catalog_key===bundleKey)?.minutes_granted||0),selectedBonus=selectedBase>=600?Math.floor(selectedBase*0.10):0;
    if(selectedBase>0&&selectedBase+selectedBonus>purchaseRoom()){note("That purchase would exceed the 5,000-minute account limit after bonuses and membership minutes. Choose a smaller amount.",true);return}
    if((activeMembership&&!bundleKey&&!chosenCustomMinutes)||(!activeMembership&&!membershipKey)){note(activeMembership?"Select a quick package or enter a custom minute amount before continuing.":"Select a membership; an additional minute purchase is optional.",true);return}

    if(!$("#cc-terms-accepted").checked||!$("#cc-billing-authorized").checked){note("Please confirm the service terms and billing authorization.",true);return}
        const original=checkoutButton.textContent;checkoutButton.disabled=true;checkoutButton.textContent="Preparing secure checkout…";
    try{const result=await api("/api/client/billing/customer-controlled/checkout",{method:"POST",body:JSON.stringify({membershipKey,bundleKey:bundleKey||null,bundleMinutes:chosenCustomMinutes||0,bundlePurchaseMode:mode,termsAccepted:true,billingAuthorizationAccepted:true,recurringBundleAccepted:false,idempotencyKey:crypto.randomUUID()})});if(!result.url)throw Error("Secure checkout could not be created.");window.location.assign(result.url)}
    catch(error){$("#cc-checkout-status").textContent=error.message||"Checkout could not be started.";note(error.message||"Checkout could not be started.",true);checkoutButton.disabled=false;checkoutButton.textContent=original}
   })}
   const toggle=$("#cc-calls-toggle");
   if(!toggle.dataset.bound){toggle.dataset.bound="1";toggle.addEventListener("click",async()=>{
    if(!customerControlledBillingState)return;
    const next=!customerControlledBillingState.callsEnabled;toggle.disabled=true;
    try{await api("/api/client/billing/customer-controlled/controls",{method:"PATCH",body:JSON.stringify({callsEnabled:next})});note(next?"Incoming AI calls resumed.":"New incoming AI calls paused.");await loadCustomerControlledBilling()}
    catch(error){note(error.message||"Could not update call controls.",true);toggle.disabled=false}
   })}
   const autoEnabled=$("#cc-auto-topup-enabled"),autoConsent=$("#cc-auto-topup-consent"),autoSave=$("#cc-auto-topup-save");
   try{
    const autoData=await api("/api/client/billing/customer-controlled/auto-topup"),auto=autoData.settings||{};
    if(autoEnabled)autoEnabled.checked=Number(auto.enabled)===1;
    if(autoConsent)autoConsent.checked=Number(auto.enabled)===1;
    if($("#cc-auto-topup-threshold"))$("#cc-auto-topup-threshold").value=String(auto.threshold_minutes||50);
    if($("#cc-auto-topup-cap"))$("#cc-auto-topup-cap").value=String(auto.monthly_limit_cents||50000);
    const cap=Number(auto.monthly_limit_cents||50000),spent=Number(auto.current_month_spent_cents||0);
    if($("#cc-auto-topup-spend"))$("#cc-auto-topup-spend").textContent=money(spent/100)+" of "+money(cap/100);
    const enabled=false; // PayPal Vault authorization is not yet implemented; never run legacy Stripe auto-charges.
    $("#cc-auto-topup-status").textContent=enabled?"ON":"OFF";
    $("#cc-auto-topup-status").className="pill "+(enabled?"active":"");
    if($("#cc-auto-topup-note"))$("#cc-auto-topup-note").textContent="Automatic top-up is temporarily unavailable until secure saved-payment authorization and payment verification are complete. Manual custom-quantity Minute Vault purchases remain the planned purchase method.";
    const attempts=Array.isArray(autoData.attempts)?autoData.attempts:[];
    $("#cc-auto-topup-history").innerHTML=attempts.length?attempts.map(x=>'<div class="cc-history-row"><div><b>'+safe(x.total_minutes+' minutes · '+(Number(x.bonus_minutes||0)>0?x.bonus_minutes+' bonus':'no bonus'))+'</b><small>'+safe(fmtDate(x.created_at))+' · '+safe(x.status)+(x.failure_message?' · '+safe(x.failure_message):'')+'</small></div><strong>'+money(Number(x.amount_cents||0)/100)+'</strong></div>').join(""):'<p class="small">No automatic top-ups yet.</p>';
   }catch(autoError){if($("#cc-auto-topup-note"))$("#cc-auto-topup-note").textContent="Automatic top-up settings could not be loaded: "+(autoError.message||"try again later");}
   if(autoSave&&!autoSave.dataset.bound){autoSave.dataset.bound="1";autoSave.addEventListener("click",async()=>{
    const enabled=!!autoEnabled?.checked;
    autoSave.disabled=true;const original=autoSave.textContent;autoSave.textContent="Saving…";
    try{
     if(enabled&&!autoConsent?.checked)throw Error("Confirm the automatic payment authorization before enabling this feature.");
     const payload=enabled?{enabled:true,catalogKey:$("#cc-auto-topup-package").value,thresholdMinutes:Number($("#cc-auto-topup-threshold").value),monthlyLimitCents:Number($("#cc-auto-topup-cap").value)}:{enabled:false};
     await api("/api/client/billing/customer-controlled/auto-topup",{method:"PATCH",body:JSON.stringify(payload)});
     note(enabled?"Automatic minute top-up is enabled.":"Automatic minute top-up is disabled.");
     autoSave.disabled=false;autoSave.textContent=original;
     await loadCustomerControlledBilling();
    }catch(error){note(error.message||"Automatic top-up settings could not be saved.",true);autoSave.disabled=false;autoSave.textContent=original}
   })}
  }catch(error){restoreLegacy({error:error.message});customerControlledBillingState=null;customerControlledCatalog=[];console.warn("Customer-controlled billing unavailable",error)}
 }

 async function loadAddons(){
  const root=$("#addon-orders");if(!root)return;
  try{const d=await api("/api/client/addons");root.innerHTML=d.orders.length?d.orders.map(o=>'<div class="resource addon-order"><div><b>'+safe(o.addon_name||addonNames[o.addon_key]||o.addon_key)+'</b><span class="small">Requested '+safe(fmtDate(o.created_at))+'</span>'+(o.customer_note?'<p class="small">'+safe(o.customer_note)+'</p>':'')+'</div><span class="status '+safe(o.status)+'">'+safe(addonStatus(o.status))+'</span></div>').join(""):'<div class="empty">You have not requested any upgrades yet.</div>'}
  catch(e){root.innerHTML='<div class="empty">'+safe(e.message)+'</div>'}
 }
 async function requestAddon(key,button){
  if(button.disabled)return;
  const original=button.textContent;button.disabled=true;button.textContent="Submitting…";
  try{await api("/api/client/addons",{method:"POST",body:JSON.stringify({addonKey:key,note:$("#addon-note")?.value||""})});note("Upgrade request submitted. Our Crew will confirm pricing and availability before any charge.");if($("#addon-note"))$("#addon-note").value="";await loadAddons();button.textContent="Request received"}
  catch(e){note(e.message,true);button.disabled=false;button.textContent=original}
 }

 const agentOptionCatalog=[{"key":"voice","title":"A different voice","description":"Choose a voice style that better represents your business.","type":"voice"},{"key":"knowledge_base","title":"More business knowledge","description":"Add approved FAQs, service areas, services and business documents.","type":"knowledge_base"},{"key":"denoising","title":"Clearer calls in noisy places","description":"Improve how your receptionist handles background noise.","type":"denoising"},{"key":"safety","title":"Additional response safeguards","description":"Add extra rules for supported situations and sensitive call flows.","type":"safety"},{"key":"privacy","title":"Personal-information protection","description":"Explore additional redaction of personal information in supported call processing.","type":"privacy"},{"key":"sms","title":"Text message follow-ups","description":"Request appointment confirmations, follow-up messages or other approved business texts.","type":"sms"},{"key":"phone","title":"Additional phone number","description":"Add another business number or route calls differently.","type":"phone"},{"key":"other","title":"More simultaneous calls","description":"Increase simultaneous call capacity if your business regularly receives overlapping calls.","type":"other"},{"key":"other","title":"Different AI response engine","description":"Review a different balance of response quality, speed and operating cost.","type":"other"},{"key":"workflow","title":"Calendar, CRM or business workflow","description":"Connect supported scheduling, customer-management or business systems.","type":"workflow"}];
 function renderAgentOptions(){
  const root=$("#agent-improvement-options");if(!root)return;
  root.innerHTML=agentOptionCatalog.map(o=>'<article class="agent-option-card"><h4>'+safe(o.title)+'</h4><p>'+safe(o.description)+'</p><p class="small">Pricing and any third-party pass-through costs are confirmed in a written quote before work begins.</p><button type="button" class="btn secondary agent-option-request" data-request-type="'+safe(o.type)+'">Request this improvement</button></article>').join("");
  root.querySelectorAll(".agent-option-request").forEach(b=>b.addEventListener("click",()=>{$("#agent-change-type").value=b.dataset.requestType;toggleSmsFields();$("#agent-change-details").focus();$("#agent-change-details").scrollIntoView({behavior:"smooth",block:"center"})}));
 }
 function toggleSmsFields(){
  const box=$("#sms-business-details"),sms=$("#agent-change-type")?.value==="sms";
  if(box)box.hidden=!sms;
  if(box)box.querySelectorAll("[data-sms-required]").forEach(x=>x.required=sms);
 }
 function renderAgentConfiguration(configurations){
  const root=$("#agent-configuration");if(!root)return;
  if(!Array.isArray(configurations)||!configurations.length){root.innerHTML='<div class="empty">Your configuration details will appear here after your receptionist is assigned and synced.</div>';return}
  root.innerHTML=configurations.map(config=>{
   const fields=[["Language",config.language],["Voice",config.voiceLabel],["AI model",config.modelLabel],["Voice speed",config.voiceSpeed],["Voice temperature",config.voiceTemperature],["Response responsiveness",config.responsiveness],["Backchannel audio",config.backchannel],["Ambient sound",config.ambientSound],["Opening greeting",config.greeting],["Knowledge sources",config.knowledgeBaseCount===null?"Not reported":String(config.knowledgeBaseCount)],["Configured capabilities",config.toolNames?.length?config.toolNames.join(", "):"No tools reported"]];
   const prompt=config.clientVisiblePromptAvailable&&config.clientVisiblePrompt?'<section class="agent-prompt-preview"><div class="agent-prompt-head"><div><small>YOUR BUSINESS-SPECIFIC AI INSTRUCTIONS</small><h3>Complete published receptionist instructions</h3></div><span class="read-only-tag">Read only</span></div><pre>'+safe(config.clientVisiblePrompt)+'</pre><p class="small">This is the complete business-specific instruction set Star69AI has published for your receptionist. It is read-only; request a change below and our Crew will review, test and publish approved updates.</p></section>':'<section class="agent-prompt-preview"><div class="agent-prompt-head"><div><small>YOUR BUSINESS-SPECIFIC AI INSTRUCTIONS</small><h3>Instructions not yet published</h3></div><span class="read-only-tag">Read only</span></div><p class="small">Your receptionist is managed by Star69AI. Our Crew must review and publish the complete business-specific instructions before they appear here.</p></section>';
   return '<section class="agent-config-unit"><div class="agent-config-heading"><b>'+safe(config.agentName||"Assigned receptionist")+'</b><span class="small">'+safe(config.status||"Active")+' · synced '+safe(fmtDate(config.syncedAt))+'</span></div><div class="agent-config-cards">'+fields.filter(x=>x[1]).map(x=>'<article><small>'+safe(x[0])+'</small><b>'+safe(x[1])+'</b></article>').join("")+'</div>'+prompt+'</section>';
  }).join("")+'<p class="small agent-config-privacy">Your configuration is view-only. Request changes below; our Crew reviews, tests and applies approved updates. Credentials, webhook URLs and internal operating instructions remain private.</p>';
 }
function renderAgentRequests(items){
  const root=$("#agent-change-requests");if(!root)return;
  const labels={submitted:"Submitted",reviewing:"Being reviewed",quoted:"Quote ready",approved:"Approved",in_progress:"In progress",completed:"Completed",declined:"Not proceeding"};
  const hub=$("#integration-request-list");
  if(hub){
   const integrations=(items||[]).filter(r=>r.request_type==="workflow"&&/integration request:/i.test(String(r.details||"")));
   const labels={submitted:"Submitted",reviewing:"Being reviewed",quoted:"Quote ready",approved:"Approved",in_progress:"In progress",completed:"Setup complete",declined:"Not proceeding"};
   hub.innerHTML=integrations.length?integrations.map(r=>'<article class="resource integration-request-item"><div><b>'+safe(r.title||"Integration request")+'</b><p class="small">'+safe(r.details)+'</p><span class="small">Submitted '+safe(fmtDate(r.created_at))+'</span>'+(r.admin_note?'<p class="small">Crew update: '+safe(r.admin_note)+'</p>':'')+(r.quote_summary?'<p class="small integration-quote">'+safe(r.quote_summary)+'</p>':'')+'</div><span class="status">'+safe(labels[r.status]||r.status)+'</span></article>').join(""):'<div class="empty">No integration requests yet. Choose a system above and our Crew will review the connection path with you.</div>';
  }
  if(!items?.length){root.innerHTML='<div class="empty">You have not submitted any configuration requests yet.</div>';return}
  root.innerHTML=items.map(r=>'<article class="resource agent-request-item"><div><b>'+safe(r.title||r.request_type)+'</b><p class="small">'+safe(r.details)+'</p><span class="small">Submitted '+safe(fmtDate(r.created_at))+'</span>'+(r.admin_note?'<p class="small">Crew update: '+safe(r.admin_note)+'</p>':'')+(r.quote_summary?'<p class="small agent-quote">'+safe(r.quote_summary)+'</p>':'')+(r.status==="quoted"&&r.quote_summary?'<button type="button" class="btn agent-approve-quote" data-approve-request="'+safe(r.id)+'">Approve this quote</button>':'')+'</div><span class="status">'+safe(labels[r.status]||r.status)+'</span></article>').join("");root.querySelectorAll("[data-approve-request]").forEach(b=>b.addEventListener("click",async()=>{if(!confirm("Approve this written quote? This authorizes our Crew to proceed with the quoted configuration work and any charges explicitly listed in that quote."))return;b.disabled=true;try{await api("/api/client/agent-change-requests/"+encodeURIComponent(b.dataset.approveRequest)+"/approve",{method:"POST",body:"{}"});await loadAgentConfiguration();note("Quote approved. Our Crew can now proceed with the agreed change.")}catch(e){note(e.message,true);b.disabled=false}}));
 }
 async function loadAgentConfiguration(){
  try{const [c,r]=await Promise.all([api("/api/client/agent-configuration"),api("/api/client/agent-change-requests")]);renderAgentConfiguration(c.configuration);renderAgentRequests(r.requests||[])}
  catch(e){const root=$("#agent-configuration");if(root)root.innerHTML='<div class="empty">'+safe(e.message)+'</div>';const req=$("#agent-change-requests");if(req)req.innerHTML='<div class="empty">'+safe(e.message)+'</div>'}
 }
 async function requestIntegration(provider,button){
  if(!provider)return;
  const original=button.textContent;button.disabled=true;button.textContent="Sending…";
  try{
   const details="Integration request: "+provider+". Please review provider support and the secure client-authorized connection path. Before any access is established, show me the provider account, exact requested scopes, read-only versus write permissions, data accessed, setup scope and third-party costs. I will authorize through the provider's official consent screen; do not ask me to send passwords, API keys or tokens.";
   await api("/api/client/agent-change-requests",{method:"POST",body:JSON.stringify({requestType:"workflow",priority:"normal",details})});
   note("Review request submitted. No provider account has been connected and no access has been granted. Our Crew will confirm the provider's authorization screen, exact permissions, data access and any charges before asking you to approve access.");
   await loadAgentConfiguration();
  }catch(e){note(e.message,true)}
  finally{button.disabled=false;button.textContent=original}
 }
 async function submitAgentChange(e){
  e.preventDefault();const button=$("#agent-change-submit"),status=$("#agent-change-status");button.disabled=true;status.textContent="Submitting securely…";
  try{const requestType=$("#agent-change-type").value,priority=$("#agent-change-priority").value,details=$("#agent-change-details").value.trim();if(details.length<10)throw Error("Please provide at least 10 characters of detail.");const keys=["legalName","businessType","businessAddress","website","contactName","contactTitle","contactEmail","contactPhone","industry","taxIdStatus","smsUseCase","optInMethod","optInDisclosure","optOutMethod","helpMethod","sampleMessage1","sampleMessage2","messageIncludesLinks","messageIncludesPhone","targetCountries","monthlyVolume","phoneNumberType"];const businessInfo=requestType==="sms"?Object.fromEntries(keys.map(k=>[k,$("#sms-"+k)?.value?.trim()||""])):null;if(requestType==="sms"&&Object.values(businessInfo).some(v=>!v))throw Error("Complete all required SMS business and messaging fields before submitting.");await api("/api/client/agent-change-requests",{method:"POST",body:JSON.stringify({requestType,priority,details,businessInfo})});$("#agent-change-form").reset();toggleSmsFields();status.textContent="Request sent. We’ll review it and provide a quote if additional costs apply.";await loadAgentConfiguration()}
  catch(err){status.textContent=err.message}
  finally{button.disabled=false}
 }
 function renderReceptionistStatus(data){
  const agents=Array.isArray(data.agents)?data.agents:[],numbers=Array.isArray(data.numbers)?data.numbers:[];
  const hasDemo=agents.some(a=>String(a.status||"").toLowerCase()==="demo");
  const hasAgent=agents.length>0;
  const assignedLive=numbers.some(n=>n.agent_id&&agents.some(a=>a.agent_id===n.agent_id&&String(a.status||"").toLowerCase()!=="demo"));
  const prepaid=["six_month","annual"].includes(customer?.billingCadence);
  const subscriptionReady=["active","trialing"].includes(String(customer?.subscriptionStatus||"").toLowerCase())||prepaid;
  const liveReady=customer?.plan==="flex"?flexCanReceiveCalls:customer?.status==="active"&&subscriptionReady&&assignedLive;
  const pill=$("#receptionist-live-status");
  if(pill){
   const state=liveReady?"live":hasDemo?"demo":assignedLive?"setup":"preparing";
   pill.dataset.state=state;
   pill.textContent=liveReady?"LIVE SETUP":hasDemo?"DEMO READY":assignedLive?"LAUNCH CHECK":"PREPARING";
   pill.setAttribute("aria-label","Receptionist status: "+pill.textContent);
  }
  const status=$("#receptionist-status");
  if(status){
   status.innerHTML=liveReady?'<b>Live receptionist setup is ready</b><p class="small">Your account is active, a production receptionist is assigned to your business number, and the plan or prepaid wallet is eligible for calls.</p>':assignedLive?'<b>Production receptionist assigned — launch check required</b><p class="small">Your agent and business number are assigned, but the account or billing eligibility is not yet confirmed for live calls. Star69AI will complete the required checks.</p>':hasDemo?'<b>Demo receptionist ready</b><p class="small">Your personalized demo agent is available for review. It is not connected to a live production number.</p><p class="small">Next: approve the demo and complete the managed launch steps.</p>':hasAgent?'<b>Receptionist configuration in progress</b><p class="small">Your receptionist is being prepared. Star69AI will confirm the live number and launch status here.</p>':'<b>Demo receptionist in preparation</b><p class="small">Your personalized demo agent will appear here when provisioning is complete.</p>';
  }
  return {liveReady,hasDemo,hasAgent,assignedLive};
 }
 function renderPerformance(data){
  const current=data.current||{},previous=data.previous||{},daily=Array.isArray(data.daily)?data.daily:[];
  const count=Math.max(0,Number(current.calls||0)),prior=Math.max(0,Number(previous.calls||0)),minutes=Math.max(0,Number(current.minutes||0));
  const average=Math.max(0,Number(current.averageSeconds||0)),positive=Math.max(0,Number(current.positive||0)),neutral=Math.max(0,Number(current.neutral||0)),negative=Math.max(0,Number(current.negative||0)),known=positive+neutral+negative;
  const set=(id,value)=>{const el=$(id);if(el)el.textContent=value};
  set("#performance-calls",count.toLocaleString());
  const delta=count-prior,trend=prior?((delta>0?"+":"")+delta.toLocaleString()+" vs. last month"):(count?"No previous-month baseline":"No previous-month calls");
  set("#performance-calls-trend",trend);
  set("#performance-minutes",minutes.toLocaleString(undefined,{maximumFractionDigits:1})+" min");
  set("#performance-average","Average call "+(average?Math.floor(average/60)+"m "+Math.round(average%60)+"s":"—"));
  set("#performance-positive",known?Math.round(positive/known*100)+"%":"—");
  set("#performance-sentiment-note",known?known.toLocaleString()+" calls with analyzed sentiment":"No analyzed sentiment yet");
  set("#performance-sentiment-total",known.toLocaleString()+" analyzed");
  set("#sentiment-positive-count",positive.toLocaleString());set("#sentiment-neutral-count",neutral.toLocaleString());set("#sentiment-negative-count",negative.toLocaleString());
  [["#sentiment-positive-bar",positive],["#sentiment-neutral-bar",neutral],["#sentiment-negative-bar",negative]].forEach(([id,value])=>{const el=$(id);if(el)el.style.width=(known?value/known*100:0)+"%"});
  const chart=$("#performance-daily-chart");
  if(chart){
   const today=new Date(),days=[];
   for(let i=13;i>=0;i--){const d=new Date(Date.UTC(today.getUTCFullYear(),today.getUTCMonth(),today.getUTCDate()-i));const key=d.toISOString().slice(0,10);const row=daily.find(x=>x.day===key);days.push({key,label:d.toLocaleDateString("en-US",{month:"short",day:"numeric",timeZone:"UTC"}),calls:Math.max(0,Number(row?.calls||0))})}
   const max=Math.max(1,...days.map(x=>x.calls)),total=days.reduce((sum,x)=>sum+x.calls,0);
   set("#performance-daily-total",total.toLocaleString()+" calls");
   chart.innerHTML=days.map(day=>'<div class="performance-day" title="'+safe(day.label+": "+day.calls+" calls")+'"><div class="performance-bar-wrap"><span class="performance-bar" style="height:'+Math.max(day.calls?5:2,day.calls/max*100)+'%" aria-hidden="true"></span></div><small>'+safe(day.label)+'</small></div>').join("");
   chart.setAttribute("aria-label","Daily call volume over the last 14 days, "+total+" calls total");
  }
  set("#performance-data-note",count?"Based on all recorded calls in the current UTC calendar month; daily bars show the last 14 days. Bookings, qualified leads and revenue are not yet captured as structured outcomes.":"No calls are recorded for the current month yet. Once calls arrive, this panel will show verified activity and provider-analyzed sentiment.");
 }

 async function loadCallShield(){
  const status=$("#call-shield-status"),events=$("#call-shield-events");if(!events)return;
  try{
   const d=await api("/api/client/call-shield"),s=d.settings||{};
   $("#shield-mode").value=s.mode||"standard";$("#shield-attempts").value=s.maxAttempts||8;$("#shield-window").value=s.windowMinutes||10;$("#shield-cooldown").value=s.cooldownMinutes||15;$("#shield-duration").value=s.maxCallDurationMinutes||20;
   $("#shield-screened").textContent=Number(d.totals?.screened||0).toLocaleString();$("#shield-rejected").textContent=Number(d.totals?.rejected||0).toLocaleString();status.textContent="Protection active";
   const rows=d.events||[];
   events.innerHTML=rows.length?rows.map(e=>'<div class="resource"><b>'+safe(e.decision==="rejected"?"Repeat attempt rejected":"Call screened")+'</b><span class="small">'+safe(String(e.reason||"").replaceAll("_"," "))+' · '+safe(fmtDate(e.created_at))+'</span></div>').join(""):'<div class="empty">No screening events recorded in the last 30 days.</div>';
  }catch(e){status.textContent="Protection settings unavailable";events.innerHTML='<div class="empty">'+safe(e.message||"Could not load Call Shield settings.")+'</div>'}
 }
 async function loadIntelligence(){
  const status=$("#intelligence-status"),root=$("#intelligence-list");if(!root)return;
  try{
   const d=await api("/api/client/intelligence"),t=d.totals||{};
   $("#intel-total").textContent=Number(t.calls||0).toLocaleString();$("#intel-missed").textContent=Number(t.missed||0).toLocaleString();$("#intel-partial").textContent=Number(t.partial||0).toLocaleString();$("#intel-recommendations").textContent=Number(t.recommendations||0).toLocaleString();$("#intel-blocked").textContent=Number(t.blockedRepeatCalls30d||0).toLocaleString();
   if(!d.configured){status.textContent="Call analysis is waiting for the Cloudflare Workers AI binding. Existing call records remain available in Call Activity.";return}
   status.textContent=d.items?.length?"Analyzed "+d.items.length+" completed calls. New Retell call_analyzed events are processed automatically.":"No analyzed calls yet. Once Retell sends a completed call analysis, it will appear here.";
   const items=d.items||[];
   root.innerHTML=items.length?items.map(item=>{
    const recs=(item.recommendations||[]).map(r=>'<li><b>'+safe(r.title)+'</b><p>'+safe(r.reason)+'</p><small>Suggested: '+safe(r.suggested_change)+'</small><span class="intel-risk risk-'+safe(r.risk_level)+'">'+safe(r.risk_level)+' risk · Crew review</span></li>').join("");
    const friction=(item.frictionPoints||[]).map(x=>'<li>'+safe(x)+'</li>').join("");
    const lead=String(item.leadCaptureStatus||"unclear");
    const callerRisk=String(item.callerRiskAssessment||"unclear");
    const riskSignals=(item.callerRiskSignals||[]).map(x=>'<li>'+safe(x)+'</li>').join("");
    const riskBlock=callerRisk!=="unclear"?'<div class="intel-subhead">CALLER RISK ASSESSMENT · '+safe(callerRisk.replace("_"," "))+'</div>'+(riskSignals?'<ul>'+riskSignals+'</ul>':'<p class="small">No additional risk signals were returned.</p>')+'<small>Advisory AI assessment only · does not automatically block callers</small>':"";
    return '<article class="intelligence-call"><div class="intelligence-call-head"><div><small>'+safe(fmtDate(item.callDate||item.analyzedAt))+'</small><h4>'+safe(item.intent||"Caller intent not identified")+'</h4></div><span class="intel-lead intel-'+safe(lead)+'">'+safe(lead.replace("-"," "))+'</span></div><p>'+safe(item.outcome||"Call outcome not determined")+'</p>'+riskBlock+(friction?'<div class="intel-subhead">FRICTION POINTS</div><ul>'+friction+'</ul>':"")+(recs?'<div class="intel-subhead">RECOMMENDED IMPROVEMENTS</div><ul class="intel-recommendations">'+recs+'</ul>':'<p class="small">No specific improvement was supported by this call.</p>')+'<small>AI confidence: '+Math.round(Number(item.confidence||0)*100)+'% · Review before changing live behavior</small></article>';
   }).join(""):'<div class="empty">No intelligence reports yet. The system analyzes each call when Retell marks it call_analyzed.</div>';
  }catch(e){status.textContent="Could not load intelligence: "+e.message;root.innerHTML='<div class="empty">Intelligence data is temporarily unavailable.</div>'}
 }
 async function loadCrewTasks(){
  const root=$("#crew-task-list");if(!root)return;
  try{const d=await api("/api/client/crew/tasks"),tasks=d.tasks||[];
   const labels={running:"Running",completed:"Completed",approval_required:"Awaiting Star69AI review",approved_for_human_execution:"Approved for human fulfillment",rejected:"Not approved",failed:"Could not complete"};
   root.innerHTML=tasks.length?tasks.map(t=>'<article class="resource"><div><b>'+safe(t.role.toUpperCase())+' · '+safe(t.task_type.replaceAll("_"," "))+'</b><span class="small">'+safe(t.request_summary)+'</span><span class="small">Status: '+safe(labels[t.status]||t.status)+' · '+safe(new Date(t.created_at).toLocaleString())+'</span>'+(t.result?.summary?'<p>'+safe(t.result.summary)+'</p>':t.result?.finding?'<p>'+safe(t.result.finding)+'</p>':t.result?.guidance?'<p>'+safe(t.result.guidance)+'</p>':"")+'</div></article>').join(""):'<div class="empty">No Crew activity yet. Run a read-only review or submit a managed request.</div>';
  }catch(e){root.innerHTML='<div class="empty">Crew activity unavailable: '+safe(e.message)+'</div>'}
 }
 async function submitCrewTask(role,taskType,summary){
  const status=$("#crew-task-status");if(status)status.textContent="Crew is processing the task…";
  try{const d=await api("/api/client/crew/tasks",{method:"POST",body:JSON.stringify({role,taskType,summary,idempotencyKey:"crew-"+crypto.randomUUID()})});
   if(status)status.textContent=d.status==="approval_required"?"Request sent to Star69AI for human review.":d.status==="completed"?"Task completed and recorded.": "Task status: "+d.status;
   await loadCrewTasks();
  }catch(e){if(status)status.textContent="Could not submit task: "+e.message;note(e.message,true)}
 }
 async function loadCrewOperations(){
  const set=(id,message)=>{const node=$("#"+id);if(node)node.textContent=message};
  set("crew-eli-status","Interactive, account-scoped Navigator assistant; AI availability is checked when opened.");
  $("#crew-task-list")?.querySelector(".empty")&&loadCrewTasks();
  document.querySelectorAll("[data-crew-run]").forEach(b=>{if(b.dataset.boundCrew==="1")return;b.dataset.boundCrew="1";b.addEventListener("click",()=>{const [role,type]=b.dataset.crewRun.split(":");b.disabled=true;submitCrewTask(role,type,"Run the standard read-only "+type.replaceAll("_"," ")+" for my account.").finally(()=>b.disabled=false)})});
  const form=$("#crew-change-request-form");if(form&&!form.dataset.bound){form.dataset.bound="1";form.addEventListener("submit",e=>{e.preventDefault();const b=$("#crew-change-submit");b.disabled=true;submitCrewTask($("#crew-change-role").value,"managed_change_request",$("#crew-change-summary").value.trim()).then(()=>{form.reset()}).finally(()=>b.disabled=false)})}
  loadCrewTasks();
  const [dex,guardian,relay]=await Promise.allSettled([
   api("/api/client/intelligence"),
   api("/api/client/call-shield"),
   api("/api/client/phone-number-orders")
  ]);
  if(dex.status==="fulfilled"){
   const d=dex.value,t=d.totals||{};
   set("crew-dex-status",d.configured
    ? Number(t.calls||0)+" analyzed calls · "+Number(t.recommendations||0)+" improvement recommendations · Cloudflare Workers AI"
    : "Analysis service is waiting for its AI configuration. Existing call records remain available.");
  }else set("crew-dex-status","Live intelligence status unavailable. Open Intelligence to retry.");
  if(guardian.status==="fulfilled"){
   const d=guardian.value,t=d.totals||{},s=d.settings||{};
   set("crew-guardian-status",Number(t.screened||0)+" calls screened · "+Number(t.rejected||0)+" repeat attempts rejected in the last 30 days · "+Number(s.maxCallDurationMinutes||20)+" min call limit");
  }else set("crew-guardian-status","Call Shield status unavailable. Open Call Shield to retry.");
  if(relay.status==="fulfilled"){
   const orders=relay.value.orders||[],active=orders.filter(x=>x.status==="active").length,pending=orders.filter(x=>!["active","declined","cancelled","failed"].includes(x.status)).length;
   set("crew-relay-status",active+" active number orders · "+pending+" requests in progress · "+orders.length+" total requests");
  }else set("crew-relay-status","Phone-number request status unavailable. Open Phone Numbers to retry.");
 }
 async function loadPhoneOrders(){
  const root=$("#phone-order-list");if(!root)return;
  try{const d=await api("/api/client/phone-number-orders");const orders=d.orders||[];
   const labels={requested:"Request received",reviewing:"Under review",quoted:"Quote ready",customer_approved:"Approved",awaiting_purchase:"Awaiting purchase",purchased:"Number purchased",assignment_pending:"Assignment pending",active:"Active",declined:"Declined",cancelled:"Cancelled",failed:"Needs attention"};
   root.innerHTML=orders.length?orders.map(o=>'<article class="resource"><div><b>'+safe(o.requested_country_code)+" · "+safe(o.requested_number_type.replace("_"," "))+'</b><span class="small">'+safe(o.requested_area_code?"Area code "+o.requested_area_code:"No area-code preference")+(o.purchased_number?" · "+safe(o.purchased_number):"")+'</span><span class="small">Status: '+safe(labels[o.status]||o.status)+'</span>'+(o.star69_monthly_cents!==null&&o.star69_monthly_cents!==undefined?'<p class="small">Quoted rental: '+money(Number(o.star69_monthly_cents)/100)+' / month</p><p class="small">Approving authorizes our team to purchase and assign the number at this monthly rental price. No payment is collected here; billing must be arranged separately before activation.</p>':"")+(o.status==="quoted"?'<button type="button" class="btn secondary" data-phone-approve="'+safe(o.id)+'">Approve quoted number</button>':"")+(o.customer_message?'<p class="small">'+safe(o.customer_message)+'</p>':"")+'</div></article>').join(""):'<div class="empty">No number requests yet. Submit a request above and our team will review it.</div>';
   root.querySelectorAll("[data-phone-approve]").forEach(b=>b.onclick=async()=>{b.disabled=true;try{await api("/api/client/phone-number-orders/"+b.dataset.phoneApprove+"/approve",{method:"POST",body:"{}"});await loadPhoneOrders()}catch(e){note(e.message,true)}finally{b.disabled=false}});
  }catch(e){root.innerHTML='<div class="empty">Could not load number requests: '+safe(e.message)+'</div>'}
 }
 $("#phone-country")?.addEventListener("change",()=>{const toll=$("#phone-type")?.querySelector('option[value="toll_free"]');if(toll){toll.disabled=$("#phone-country").value!=="US";if(toll.disabled&&$("#phone-type").value==="toll_free")$("#phone-type").value="local"}});
 $("#phone-number-request-form")?.addEventListener("submit",async e=>{
  e.preventDefault();const b=$("#phone-request-submit"),status=$("#phone-request-status");b.disabled=true;status.textContent="Submitting…";
  try{await api("/api/client/phone-number-orders",{method:"POST",body:JSON.stringify({countryCode:$("#phone-country").value,numberType:$("#phone-type").value,areaCode:$("#phone-area-code").value.trim(),preference:$("#phone-preference").value.trim(),customerNote:$("#phone-request-note").value.trim()})});status.textContent="Request received. No number was purchased and no charge was made.";e.currentTarget.reset();await loadPhoneOrders()}catch(err){status.textContent=err.message||"Could not submit request."}finally{b.disabled=false}
 });
 async function load(){await loadCallShield();
  if(loading)return;loading=true;$("#refresh-dashboard").disabled=true;
  try{
   await captureSetupReturn();await captureWalletTopupReturn();await captureCustomerMinuteTopupReturn();const d=await api("/api/client/dashboard");customer=d.customer;
   $("#auth").classList.add("hidden");$("#app").classList.remove("hidden");$("#session-pill").textContent="Signed in";
   if(!customer){$("#no-account").classList.remove("hidden");$("#workspace").classList.add("hidden");return}
   $("#no-account").classList.add("hidden");$("#workspace").classList.remove("hidden");
   $("#business-title").textContent=customer.businessName||"Your dashboard";
   const greetingName=(customer.contactName||"").trim().split(/\s+/)[0];
   $("#client-greeting").textContent="Welcome back"+(greetingName?", "+greetingName:"");
   $("#eli-widget")?.removeAttribute("hidden");
   renderOnboarding(d.onboarding);
   $("#account-status").textContent=customer.status||"Pending";$("#account-status").className="status "+(customer.status||"pending");
   const plans={beginner:"Apollo · Launch",starter:"Solaris · Growth",growth:"Atlas · Scale",pro:"Olympus · Enterprise",flex:"Flex"};
   $("#plan-name").textContent=plans[customer.plan]||"Not selected";
    const offerNote=$("#billing-offer-note");if(offerNote){const prepaid=["six_month","annual"].includes(d.onboarding?.billing_cadence);if(prepaid){offerNote.textContent="Your existing legacy prepaid agreement controls the price, setup fee and discount for this account. The new $99 membership offer does not silently change legacy billing.";}else if(customer.hasPartnerReferral&&customer.partnerOfferMode==="discount"){offerNote.textContent="Your existing legacy partner referral terms apply only to the subscription covered by that agreement. The new $99 membership offer does not inherit a legacy discount.";}else if(customer.hasPartnerReferral){offerNote.textContent="Your partner referral is recorded for attribution under the applicable legacy agreement. New-customer pricing and partner offers are governed by the current written checkout terms.";}else{offerNote.textContent="The AI Challenge is a learning game only. Completing levels earns learning achievements; no subscription discount, coupon code or billing credit is awarded.";}}
   const stripePrice=customer.stripePlanPrice;
   let planPriceLabel="Price details unavailable";
   if(customer.plan==="flex")planPriceLabel="$0.49 per AI minute";
   else if(customer.billingCadence==="six_month")planPriceLabel="6-month prepaid plan";
   else if(customer.billingCadence==="annual")planPriceLabel="12-month prepaid plan";
   else if(stripePrice&&Number.isFinite(Number(stripePrice.amountCents))){
    const currency=String(stripePrice.currency||"usd").toUpperCase(),amount=new Intl.NumberFormat("en-US",{style:"currency",currency}).format(Number(stripePrice.amountCents)/100);
    const interval=stripePrice.interval||"month",intervalCount=Math.max(1,Number(stripePrice.intervalCount||1));
    planPriceLabel=amount+" / "+(intervalCount>1?intervalCount+" ":"")+(interval==="month"?"month":interval);
   }
   $("#plan-price").textContent=planPriceLabel;
   renderUsage(d.usage||{},customer.includedMinutes||0,customer.plan);
   $("#calls-count").textContent=Number(d.usage?.calls||0).toLocaleString();
   renderPerformance(d.performance||{});
   $("#subscription-status").textContent=customer.subscriptionStatus||"Not active";

   $("#billing-portal").disabled=!customer.hasBillingAccount;
   $("#billing-portal").textContent=customer.hasBillingAccount?"Manage subscription":"Billing not started";
   const onboardingLocked=!!d.onboarding&&(!d.onboarding.demoApproved||d.onboarding.plan_payment_status!=="paid"||d.onboarding.setup_status==="pending");const isLegacyPlan=["starter","growth","pro"].includes(String(customer.plan||"").toLowerCase());
   $("#renewal-date").textContent=customer.periodEnd?"Period ends "+fmtDate(customer.periodEnd):"Manage billing below";
   $("#business-name").value=customer.businessName||"";
   $("#contact-name").value=customer.contactName||"";
   $("#contact-phone").value=customer.phone||"";
   $("#contact-email").value=customer.email||"";
   $("#agent-list").innerHTML=d.agents.length?d.agents.map(a=>{const isDemo=String(a.status||"").toLowerCase()==="demo";return '<div class="resource"><b>'+safe(a.agent_name||a.agent_id)+'</b><span class="small">'+(isDemo?'DEMO RECEPTIONIST · Not connected to a live phone number':'Live receptionist · '+safe(a.status||"Configured"))+'</span></div>'}).join(""):'<div class="empty">Your demo receptionist is being prepared. It will appear here when setup is complete.</div>';

   $("#number-list").innerHTML=d.numbers.length?d.numbers.map(n=>'<div class="resource"><b>'+safe(n.phone_number)+'</b><span class="small">'+safe(n.nickname||"Business line")+'</span></div>').join(""):'<div class="empty"><b>Phone number not assigned yet</b><p class="small">That is expected at this stage. Your demo can be reviewed before a business number is assigned. We will complete number assignment and live-call testing during managed launch.</p></div>';
   renderCalls(d.calls||[],customer.email||"");
   await loadPhoneOrders();
   await loadIntelligence();
   await Promise.all([loadAddons(),loadTickets(),loadCallEmailSettings(),loadAgentConfiguration(),loadCustomerControlledBilling(),loadAccountLifecycle()]);
   renderReceptionistStatus(d);
   renderAgentOptions();
   await refreshUsageSummary();
  }catch(e){note(e.message,true)}
  finally{loading=false;$("#refresh-dashboard").disabled=false}
 }
 async function init(){
  try{
   if(!window.Clerk)throw Error("Clerk failed to load.");
   await window.Clerk.load({ui:{ClerkUI:window.__internal_ClerkUICtor},appearance:{variables:{colorPrimary:"#70e1cb",colorPrimaryForeground:"#10252b",colorBackground:"#182831",colorForeground:"#eaf1f2",colorInput:"#203943",colorInputForeground:"#eaf1f2",colorBorder:"#38535c",colorMuted:"#203943",colorMutedForeground:"#b6c3c7",colorRing:"#70e1cb",borderRadius:"12px",fontFamily:'"DM Sans",sans-serif'}}});
   clerk=window.Clerk;
   if(clerk.isSignedIn){$("#auth").classList.add("hidden");clerk.mountUserButton($("#user-button"));await load();usageRefreshTimer=setInterval(refreshUsageSummary,30000)}else showSignedOut();
   clerk.addListener(()=>{if(clerk.isSignedIn){load();if(!usageRefreshTimer)usageRefreshTimer=setInterval(refreshUsageSummary,30000)}else{if(usageRefreshTimer){clearInterval(usageRefreshTimer);usageRefreshTimer=null}customer=null;showSignedOut()}});
   document.addEventListener("visibilitychange",()=>{if(!document.hidden)refreshUsageSummary()});
  }catch(e){note(e.message,true)}
 }
 document.querySelectorAll("[data-page]").forEach(b=>b.addEventListener("click",()=>showPage(b.dataset.page)));
 const previewRoot=$("#preview-app");
 $("#preview-dashboard")?.addEventListener("click",()=>{$("#auth").classList.add("hidden");$("#app").classList.add("hidden");previewRoot?.classList.remove("hidden");$("#session-pill").textContent="Preview mode";});
 $("#preview-exit")?.addEventListener("click",()=>{previewRoot?.classList.add("hidden");$("#auth").classList.remove("hidden");$("#session-pill").textContent=clerk?.isSignedIn?"Signed in":"Signed out";});
 document.querySelectorAll("[data-preview-page]").forEach(button=>button.addEventListener("click",()=>{const page=button.dataset.previewPage;document.querySelectorAll("[data-preview-page]").forEach(item=>{const active=item===button;item.classList.toggle("active",active);if(active)item.setAttribute("aria-current","page");else item.removeAttribute("aria-current")});document.querySelectorAll("[data-preview-panel]").forEach(panel=>{const active=panel.dataset.previewPanel===page;panel.hidden=!active;panel.classList.toggle("active",active)});}));
 $("#crew-ask-eli")?.addEventListener("click",()=>openCrewAssistant("eli"));
 
 const crewProfiles={
  eli:{name:"Eli",title:"Navigator AI",intro:"I’m Eli. I can guide you through Mission Control, explain your Star69AI service, and help you choose the next step.",launcher:"Ask Eli"},
  dex:{name:"Dex",title:"Systems Analyst AI",intro:"I’m Dex. I can explain your available call-intelligence and usage data, including what the numbers do—and do not—show.",launcher:"Ask Dex"},
  guardian:{name:"Guardian",title:"Security Officer AI",intro:"I’m Guardian. I can explain your Call Shield settings and available protection-event totals. I cannot block callers or change settings.",launcher:"Ask Guardian"},
  relay:{name:"Relay",title:"Communications AI",intro:"I’m Relay. I can explain phone-number requests, assigned numbers and communications setup. Purchases and routing changes remain human-reviewed.",launcher:"Ask Relay"}
 };
 document.querySelectorAll("[data-crew-open]").forEach(button=>button.addEventListener("click",()=>openCrewAssistant(button.dataset.crewOpen)));

 $("#refresh-intelligence")?.addEventListener("click",loadIntelligence);
 $("#call-shield-form")?.addEventListener("submit",async e=>{
  e.preventDefault();const b=e.currentTarget.querySelector('button[type="submit"]'),status=$("#call-shield-save-status");b.disabled=true;status.textContent="Saving…";
  try{const d=await api("/api/client/call-shield",{method:"PUT",body:JSON.stringify({mode:$("#shield-mode").value,maxAttempts:Number($("#shield-attempts").value),windowMinutes:Number($("#shield-window").value),cooldownMinutes:Number($("#shield-cooldown").value),maxCallDurationMinutes:Number($("#shield-duration").value)})});status.textContent="Saved. New inbound calls will use these settings.";$("#call-shield-status").textContent="Protection active";await loadCallShield()}catch(err){status.textContent=err.message||"Could not save settings."}finally{b.disabled=false}
 });
 $("#shield-mode")?.addEventListener("change",()=>{const p={standard:[8,10,15],strict:[5,10,30],business_friendly:[12,15,10]}[$("#shield-mode").value];if(p){$("#shield-attempts").value=p[0];$("#shield-window").value=p[1];$("#shield-cooldown").value=p[2]}});

 const cockpitMenu=$("#cockpit-menu-toggle"),cockpitBackdrop=$("#cockpit-drawer-backdrop");
 const setCockpitDrawer=open=>{
  const workspace=$("#workspace");if(!workspace)return;
  workspace.classList.toggle("cockpit-drawer-open",open);
  document.body.classList.toggle("cockpit-drawer-active",open);
  cockpitMenu?.setAttribute("aria-expanded",String(open));
 };
 cockpitMenu?.addEventListener("click",()=>setCockpitDrawer(!$("#workspace")?.classList.contains("cockpit-drawer-open")));
 cockpitBackdrop?.addEventListener("click",()=>setCockpitDrawer(false));
 document.addEventListener("keydown",event=>{
  if(event.key==="Escape"&&$("#workspace")?.classList.contains("cockpit-drawer-open")){
   setCockpitDrawer(false);cockpitMenu?.focus();
  }
 });
 const eliWidget=$("#eli-widget"),eliPanel=$("#eli-panel"),eliLauncher=$("#eli-launcher"),eliClose=$("#eli-close");
 const crewChatMessages=$("#crew-chat-messages"),crewChatForm=$("#crew-chat-form"),crewChatInput=$("#crew-chat-input"),crewChatSend=$("#crew-chat-send");
 let activeCrewRole="eli",crewChatHistory=[];
 function renderCrewChatMessage(role,content){
  if(!crewChatMessages)return;
  const node=document.createElement("div");
  node.className="crew-chat-message "+(role==="user"?"user":"assistant");
  node.textContent=String(content||"");
  crewChatMessages.appendChild(node);
  crewChatMessages.scrollTop=crewChatMessages.scrollHeight;
 }
 function openCrewAssistant(role){
  const profile=crewProfiles[role]||crewProfiles.eli;
  activeCrewRole=Object.prototype.hasOwnProperty.call(crewProfiles,role)?role:"eli";
  crewChatHistory=[];
  if(crewChatMessages){crewChatMessages.replaceChildren();const intro=document.createElement("p");intro.className="crew-chat-intro";intro.textContent=profile.intro;crewChatMessages.appendChild(intro);}
  const title=$("#eli-title"),subtitle=$("#crew-assistant-subtitle"),launcherTitle=$("#eli-launcher-title"),launcherSubtitle=$("#eli-launcher-subtitle");
  if(title)title.textContent=profile.name;
  if(subtitle)subtitle.textContent=profile.title+" · Account-scoped";
  if(launcherTitle)launcherTitle.textContent=profile.launcher;
  if(launcherSubtitle)launcherSubtitle.textContent=profile.title;
  const status=$("#crew-chat-status");if(status)status.textContent="Read-only assistance. Live changes require Star69AI human review. Do not share passwords or payment details.";
  setEliOpen(true);
 }
 function setEliOpen(open){
  if(!eliPanel||!eliLauncher)return;
  eliPanel.hidden=!open;
  eliPanel.setAttribute("aria-hidden",String(!open));
  eliLauncher.setAttribute("aria-expanded",String(open));
  eliLauncher.classList.toggle("is-open",open);
  if(open){crewChatInput?.focus()}else{eliLauncher.focus()}
 }
 eliLauncher?.addEventListener("click",()=>setEliOpen(eliPanel?.hidden!==false));
 eliClose?.addEventListener("click",()=>setEliOpen(false));
 crewChatForm?.addEventListener("submit",async event=>{
  event.preventDefault();
  const message=String(crewChatInput?.value||"").trim();
  if(!message||!crewChatSend||crewChatSend.disabled)return;
  crewChatHistory.push({role:"user",content:message});
  while(crewChatHistory.length>8)crewChatHistory.splice(0,2);
  renderCrewChatMessage("user",message);
  crewChatInput.value="";
  crewChatSend.disabled=true;
  if(crewChatInput)crewChatInput.disabled=true;
  const status=$("#crew-chat-status");if(status)status.textContent=crewProfiles[activeCrewRole].name+" is thinking…";
  try{
   const result=await api("/api/client/crew/assistant",{method:"POST",body:JSON.stringify({role:activeCrewRole,messages:crewChatHistory})});
   const answer=String(result.answer||"").trim();
   if(!answer)throw Error("No answer was returned.");
   crewChatHistory.push({role:"assistant",content:answer});
   crewChatHistory=crewChatHistory.slice(-8);
   renderCrewChatMessage("assistant",answer);
   if(status)status.textContent="Read-only assistance. Live changes require Star69AI human review.";
  }catch(error){
   const message=error.message==="crew_ai_not_configured"?"The AI service is not configured for this workspace yet. Please contact Crew Support.":"I could not reach the assistant just now. Please try again or contact Crew Support.";
   crewChatHistory.push({role:"assistant",content:message});
   while(crewChatHistory.length>8)crewChatHistory.splice(0,2);
   renderCrewChatMessage("assistant",message);
   if(status)status.textContent=message;
  }finally{
   crewChatSend.disabled=false;
   if(crewChatInput){crewChatInput.disabled=false;crewChatInput.focus()}
  }
 });
 const initialPage=location.hash.slice(1);showPage(["overview","receptionist","phone-numbers","integrations","billing","addons","calls","support","knowledge","intelligence","call-shield"].includes(initialPage)?initialPage:"overview");
 $("#sign-in").onclick=()=>clerk?.openSignIn();
 $("#sign-up").onclick=()=>clerk?.openSignUp();
 $("#refresh-dashboard").onclick=()=>load();



 $("#approve-demo")?.addEventListener("click",()=>handleOnboardingAction($("#approve-demo"),"/api/client/demo/approve","Demo approved."));
 $("#start-subscription")?.addEventListener("click",()=>handleOnboardingAction($("#start-subscription"),"/api/client/subscription/start","Preparing your plan payment."));


 $("#support-ticket-form")?.addEventListener("submit",submitTicket);
 $("#call-email-settings-form")?.addEventListener("submit",saveCallEmailSettings);
 $("#call-email-enabled")?.addEventListener("change",()=>renderCallEmailSummary($("#call-email-enabled").checked,$("#call-email-recipients").value.split(";").join(",").split(",").join("\n").split("\n").map(x=>x.trim()).filter(Boolean)));
 $("#call-search")?.addEventListener("input",renderFilteredCalls);
 $("#call-status-filter")?.addEventListener("change",renderFilteredCalls);
 $("#refresh-tickets")?.addEventListener("click",loadTickets);
 $("#profile-form").onsubmit=async e=>{e.preventDefault();try{await api("/api/client/profile",{method:"PATCH",body:JSON.stringify({businessName:$("#business-name").value,contactName:$("#contact-name").value,phone:$("#contact-phone").value})});note("Account details saved.");await load()}catch(e){note(e.message,true)}};
 const voiceModal=$("#voice-clone-modal");
 function closeVoiceModal(){voiceModal?.classList.remove("open");voiceModal?.setAttribute("aria-hidden","true");document.body.classList.remove("voice-modal-open")}
 $("#open-voice-clone")?.addEventListener("click",()=>{voiceModal?.classList.add("open");voiceModal?.setAttribute("aria-hidden","false");document.body.classList.add("voice-modal-open");voiceModal.querySelector(".voice-modal-panel")?.focus()});
 voiceModal?.querySelectorAll("[data-close-voice-modal]").forEach(b=>b.addEventListener("click",closeVoiceModal));
 document.addEventListener("keydown",e=>{if(e.key==="Escape"){if(eliPanel&&!eliPanel.hidden)setEliOpen(false);if(voiceModal?.classList.contains("open"))closeVoiceModal();if($("#workspace")?.classList.contains("cockpit-drawer-open")){$("#workspace").classList.remove("cockpit-drawer-open");cockpitMenu?.setAttribute("aria-expanded","false");cockpitMenu?.focus()}}});
 document.querySelectorAll(".addon-request").forEach(b=>b.onclick=()=>{closeVoiceModal();requestAddon(b.dataset.addon,b)});
 $("#refresh-addons")?.addEventListener("click",loadAddons);
 $("#agent-change-form")?.addEventListener("submit",submitAgentChange);$("#agent-change-type")?.addEventListener("change",toggleSmsFields);toggleSmsFields();
 $("#refresh-agent-requests")?.addEventListener("click",loadAgentConfiguration);
 $("#refresh-integration-requests")?.addEventListener("click",loadAgentConfiguration);
 document.querySelectorAll(".integration-request").forEach(b=>b.addEventListener("click",()=>requestIntegration(b.dataset.integration,b)));
 async function loadAccountLifecycle(){
 const status=$("#account-lifecycle-status");if(!status)return;
 try{
  const data=await api("/api/client/account/lifecycle"),requests=Array.isArray(data.requests)?data.requests:[];
  const deletion=requests.find(x=>x.request_type==="account_deletion"&&["pending","processing","needs_review"].includes(x.status));
  if(deletion){status.textContent="Deletion request "+deletion.status.replace("_"," ")+". Incoming calls are paused. Your data has not yet been erased; final confirmation follows provider cleanup and retention review.";$("#account-delete-submit").disabled=true;$("#cancel-membership").disabled=true;return}
  const completed=requests.find(x=>x.request_type==="account_deletion"&&x.status==="completed");
  if(completed){status.textContent="Account deletion fulfillment was completed on "+fmtDate(completed.completed_at)+". Please contact support if you need the completion record.";$("#account-delete-submit").disabled=true;$("#cancel-membership").disabled=true;return}
  const cancellation=requests.find(x=>x.request_type==="membership_cancel"&&x.status==="completed");
  status.textContent=cancellation?"Membership cancellation recorded. Check the paid-through date in your billing details.":"No open account deletion request.";
 }catch(error){status.textContent="Account controls are temporarily unavailable: "+(error.message||"Please contact support.")}
}
$("#cancel-membership")?.addEventListener("click",async()=>{
 const b=$("#cancel-membership");if(!confirm("Schedule cancellation of your recurring membership? Your membership will stop renewing after your current paid period. This does not delete your account."))return;
 b.disabled=true;
 try{const d=await api("/api/client/billing/cancel-membership",{method:"POST",body:"{}"});note(d.message||"Membership cancellation confirmed.");if(d.effectiveAt)note((d.message||"Membership cancellation confirmed.")+" Paid-through date: "+fmtDate(d.effectiveAt));await loadAccountLifecycle();await load()}
 catch(error){note(error.message||"Could not cancel membership. Please contact support.",true);b.disabled=false}
});
$("#export-account-data")?.addEventListener("click",async()=>{
 const b=$("#export-account-data");b.disabled=true;b.textContent="Preparing export…";
 try{const data=await api("/api/client/account/export"),blob=new Blob([JSON.stringify(data,null,2)],{type:"application/json"}),url=URL.createObjectURL(blob),a=document.createElement("a");a.href=url;a.download="star69ai-account-export-"+new Date().toISOString().slice(0,10)+".json";document.body.appendChild(a);a.click();a.remove();URL.revokeObjectURL(url);note("Your Star69AI account export has been prepared.")}
 catch(error){note(error.message||"Could not prepare your data export.",true)}
 finally{b.disabled=false;b.textContent="Download my data"}
});
$("#account-delete-form")?.addEventListener("submit",async event=>{
 event.preventDefault();const b=$("#account-delete-submit"),status=$("#account-lifecycle-status");
 if($("#account-delete-confirmation").value.trim()!=="DELETE MY ACCOUNT"){status.textContent="Type DELETE MY ACCOUNT exactly to continue.";return}
 if(!confirm("Final confirmation: submit a permanent account deletion request? Incoming calls will be paused and future membership renewals stopped where applicable. Star69AI will complete provider cleanup and retention review before erasing eligible data."))return;
 b.disabled=true;status.textContent="Submitting your deletion request…";
 try{
  const result=await api("/api/client/account/deletion-request",{method:"POST",body:JSON.stringify({confirmEmail:$("#account-delete-email").value,confirmation:$("#account-delete-confirmation").value})});
  status.textContent=result.message||"Deletion request submitted. Your account is now paused while the request is reviewed.";
  note("Account deletion request received. Final deletion confirmation will follow cleanup and retention review.");
  await loadAccountLifecycle();
 }catch(error){status.textContent=error.message||"Could not submit the deletion request.";b.disabled=false}
});
$("#billing-portal").onclick=async()=>{try{const d=await api("/api/billing/portal",{method:"POST",body:"{}"});location.href=d.url}catch(e){note(e.message,true)}};

 const params=new URLSearchParams(location.search);
 if(params.has("billing"))note(params.get("billing")==="success"?"Checkout completed. Your subscription will appear after secure payment confirmation.":"Checkout was cancelled.");
  init();
})();