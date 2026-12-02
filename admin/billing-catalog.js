(()=>{
const API="https://api.star69ai.com";
const $=s=>document.querySelector(s);
let clerk=null,catalogState=null;
function status(message,error=false){const el=$("#catalog-status");el.textContent=message||"";el.className="catalog-status"+(error?" error":" success")}
function safe(value){return String(value??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]))}
function money(cents,currency="usd"){return new Intl.NumberFormat("en-US",{style:"currency",currency:String(currency||"usd").toUpperCase()}).format(Number(cents||0)/100)}
async function api(path,options={}){
 if(!clerk||!clerk.isSignedIn)throw Error("Please sign in again.");
 const token=await clerk.session?.getToken();if(!token)throw Error("Your secure session is still initializing.");
 const response=await fetch(API+path,{...options,headers:{Accept:"application/json",...(options.body?{"Content-Type":"application/json"}:{}),Authorization:"Bearer "+token,...(options.headers||{})}});
 const data=await response.json().catch(()=>({}));
 if(!response.ok)throw Error(data.error||"Request failed ("+response.status+")");
 return data;
}
function renderGates(data){
 const gates=[
  ["Stripe environment",data.stripeTestMode?"TEST MODE":"NOT TEST MODE",!!data.stripeTestMode],
  ["Tax treatment",data.taxConfigured?"CONFIRMED":"AWAITING FOUNDER",!!data.taxConfigured],
  ["Catalog writes",data.catalogWritesEnabled?"ENABLED":"DISABLED",!!data.catalogWritesEnabled]
 ];
 $("#catalog-gates").innerHTML=gates.map(g=>'<div class="catalog-gate"><span class="small">'+safe(g[0])+'</span><strong class="'+(g[2]?"status active":"status pending")+'">'+safe(g[1])+'</strong></div>').join("");
 const canWrite=!!data.stripeTestMode&&!!data.taxConfigured&&!!data.catalogWritesEnabled;
 $("#catalog-note").textContent=canWrite
  ?"Draft-only controls are enabled for the Stripe test account. Creating a product or price does not publish it. Activation is a separate, explicit action."
  :"Product/price creation and activation are locked. Confirm the company's tax collection treatment, configure the approved tax behavior, verify the Worker is using a Stripe test secret, and explicitly enable catalog administration before creating anything. Safe test-mode deactivation remains available when catalog writes are enabled.";
 return {canWrite,canDeactivate:!!data.stripeTestMode&&!!data.catalogWritesEnabled};
}
function card(item,canWrite,canDeactivate){
 const key=safe(item.catalog_key),isQuote=item.billing_type==="quote"||item.item_type==="one_time_service",active=item.status==="active"&&Number(item.is_public)===1;
 const productId=item.stripe_product_id||"",priceId=item.stripe_price_id||"";
 const amount=item.amount_cents===null||item.amount_cents===undefined?"":(Number(item.amount_cents)/100).toFixed(2);
 let actions="";
 if(!productId)actions+='<div class="catalog-actions"><label>Stripe tax code (optional, use only the approved code)<input data-tax-code="'+key+'" maxlength="80" placeholder="txcd_… or leave blank"></label><button class="btn secondary" data-action="product" data-key="'+key+'" '+(!canWrite?"disabled":"")+'>Create draft Stripe product</button></div>';
 else actions+='<div class="catalog-id">Product: '+safe(productId)+'</div>';
 if(isQuote)actions+='<p class="small">Quote-only service. Create a Stripe product for later invoicing; do not create a fixed price.</p>';
 else if(!priceId&&productId)actions+='<div class="catalog-actions"><label>Approved amount (USD)<input type="number" min="0.50" max="1000000" step="0.01" data-amount="'+key+'" value="'+safe(amount)+'" placeholder="Founder-approved price"></label><label>Stripe tax behavior<select data-tax-behavior="'+key+'"><option value="unspecified">Unspecified — only if tax treatment confirms</option><option value="exclusive">Tax added at checkout (exclusive)</option><option value="inclusive">Tax included in displayed price (inclusive)</option></select></label><button class="btn secondary" data-action="price" data-key="'+key+'" '+(!canWrite?"disabled":"")+'>Create inactive Stripe price</button></div>';
 else if(priceId)actions+='<div class="catalog-id">Price: '+safe(priceId)+' · '+money(item.amount_cents,item.currency)+'</div>';
 if(active)actions+='<button class="btn secondary" data-action="deactivate" data-key="'+key+'" '+(!canDeactivate?"disabled":"")+'>Hide from customer catalog</button>';
 else if(!isQuote&&productId&&priceId)actions+='<button class="btn" data-action="activate" data-key="'+key+'" '+(!canWrite?"disabled":"")+'>Activate customer catalog item</button>';
 return '<article class="catalog-card"><div class="eyebrow">'+safe(item.item_type)+' · '+safe(item.billing_type)+'</div><h3>'+safe(item.display_name)+'</h3><p>'+safe(item.description||"No description supplied.")+'</p><div class="catalog-meta"><span class="catalog-chip">'+safe(item.catalog_key)+'</span><span class="catalog-chip">'+safe(item.status)+(active?" · public":" · hidden")+'</span><span class="catalog-chip">'+(item.commissionable?"Commission eligible":"Not commission eligible")+'</span></div><div class="catalog-id">'+(item.interval_unit?safe(item.interval_count||1)+" "+safe(item.interval_unit)+" billing":"No recurring interval")+'</div>'+actions+'</article>';
}
function renderCatalog(data){
 catalogState=data;const canWrite=renderGates(data),items=data.items||[];
 if(!items.length){$("#catalog-sections").innerHTML='<div class="catalog-empty">No catalog entries were returned.</div>';return}
 const groups=[["membership","Memberships"],["minute_bundle","Voice-minute bundles"],["recurring_addon","Recurring add-ons"],["one_time_service","Quote-only services"]];
 $("#catalog-sections").innerHTML=groups.map(([type,title])=>{
  const rows=items.filter(x=>x.item_type===type);
  return rows.length?'<section class="catalog-section"><h2>'+title+'</h2><div class="catalog-list">'+rows.map(x=>card(x,canWrite,canDeactivate)).join("")+'</div></section>':"";
 }).join("");
 $("#catalog-sections").querySelectorAll("[data-action]").forEach(button=>button.addEventListener("click",()=>runAction(button)));
}
async function loadCatalog(){
 $("#catalog-sections").innerHTML='<div class="catalog-empty">Loading Stripe catalog records…</div>';
 try{const data=await api("/api/admin/billing/catalog");renderCatalog(data);status("Loaded "+(data.items||[]).length+" catalog entries. No products or prices were created by this page load.")}
 catch(error){$("#catalog-sections").innerHTML='<div class="catalog-empty">'+safe(error.message)+'</div>';status(error.message,true)}
}
async function runAction(button){
 const action=button.dataset.action,key=button.dataset.key;
 if(!catalogState) return;
 const item=(catalogState.items||[]).find(x=>x.catalog_key===key);if(!item)return;
 let payload={confirm:true};
 if(action==="product"){
  const taxCode=$("[data-tax-code='"+key+"']")?.value?.trim();if(taxCode)payload.taxCode=taxCode;
  if(!confirm("Create an INACTIVE draft Stripe product for "+item.display_name+" in test mode? It will not be published or purchasable."))return;
 }else if(action==="price"){
  const amount=Number($("[data-amount='"+key+"']")?.value),taxBehavior=$("[data-tax-behavior='"+key+"']")?.value;
  if(!Number.isFinite(amount)||amount<0.50){status("Enter an approved price of at least $0.50.",true);return}
  payload.amountCents=Math.round(amount*100);payload.taxBehavior=taxBehavior;
  if(!confirm("Create an INACTIVE Stripe price of "+money(payload.amountCents,item.currency)+" for "+item.display_name+"? Confirm this amount and tax treatment have been approved."))return;
 }else if(action==="activate"){
  if(!confirm("Publish "+item.display_name+" to the customer catalog at "+money(item.amount_cents,item.currency)+"? This enables checkout for eligible customers."))return;
 }else if(action==="deactivate"){
  if(!confirm("Hide "+item.display_name+" from new customer purchases? Existing subscriptions are not canceled."))return;
 }
 button.disabled=true;const original=button.textContent;button.textContent="Working…";
 try{
  const result=await api("/api/admin/billing/catalog/"+encodeURIComponent(key)+"/"+action,{method:"POST",body:JSON.stringify(payload)});
  status(action+" completed for "+key+". "+JSON.stringify(result));await loadCatalog();
 }catch(error){status(error.message||"Catalog action failed.",true);button.disabled=false;button.textContent=original}
}
async function activate(){
 if(!clerk?.isSignedIn){$("#app").classList.add("hidden");$("#auth").classList.remove("hidden");$("#session-pill").textContent="Signed out";return}
 $("#auth").classList.add("hidden");$("#app").classList.remove("hidden");$("#session-pill").textContent="Session active";
 if(!$("#user-button").children.length)clerk.mountUserButton($("#user-button"));
 await loadCatalog();
}
async function init(){
 try{
  if(!window.Clerk)throw Error("Clerk failed to load.");
  await window.Clerk.load({ui:{ClerkUI:window.__internal_ClerkUICtor},appearance:{variables:{colorPrimary:"#43B4FE",colorPrimaryForeground:"#071523",colorBackground:"#142831",colorForeground:"#eaf1f2",colorInput:"#203943",colorInputForeground:"#eaf1f2",colorBorder:"#38535c",colorMuted:"#203943",colorMutedForeground:"#b6c3c7",colorRing:"#43B4FE",borderRadius:"12px",fontFamily:'"DM Sans",sans-serif'}}});
  clerk=window.Clerk;
  if(clerk.isSignedIn)await activate();else{$("#auth").classList.remove("hidden");$("#session-pill").textContent="Signed out"}
  clerk.addListener(()=>{void activate()});
 }catch(error){$("#auth").classList.remove("hidden");$("#session-pill").textContent="Sign-in unavailable";$("#auth-notice").textContent="Clerk initialization failed: "+error.message;$("#auth-notice").classList.remove("hidden")}
}
$("#admin-sign-in").onclick=()=>clerk?.openSignIn();
init();
})();