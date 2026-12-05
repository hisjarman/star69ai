/* Star69AI Command Center progressive-enhancement controls.
   No API calls or business actions live here; existing Admin Console handlers remain authoritative. */
(()=>{
  const init=()=>{
    const help=document.getElementById("operator-help");
    if(!help)return;
    const openHelp=(focus)=>{
      help.classList.remove("hidden");
      document.querySelectorAll(".cc-help-grid article").forEach((card,index)=>{
        const selected=(focus==="daily"&&index===0)||(focus==="onboarding"&&index===1)||(focus==="receptionist"&&index===2)||(focus==="billing"&&index===3)||(focus==="compliance"&&index===4)||(focus==="platform"&&index===5);
        card.classList.toggle("is-highlighted",selected);
      });
      document.querySelectorAll("[data-open-help]").forEach(button=>button.setAttribute("aria-expanded","true"));
      help.scrollIntoView({behavior:window.matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth",block:"start"});
      const target=help.querySelector(".is-highlighted h3")||help.querySelector("h2");
      target?.setAttribute("tabindex","-1");
      target?.focus({preventScroll:true});
    };
    const closeHelp=()=>{
      help.classList.add("hidden");
      document.querySelectorAll("[data-open-help]").forEach(button=>button.setAttribute("aria-expanded","false"));
    };
    document.querySelectorAll("[data-open-help]").forEach(button=>{
      button.setAttribute("aria-expanded","false");
      button.addEventListener("click",()=>openHelp(button.dataset.openHelp||"overview"));
    });
    document.querySelectorAll("[data-close-help]").forEach(button=>button.addEventListener("click",closeHelp));
    document.querySelectorAll("[data-scroll-target]").forEach(button=>{
      button.addEventListener("click",()=>{
        const target=document.getElementById(button.dataset.scrollTarget);
        target?.scrollIntoView({behavior:window.matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth",block:"start"});
      });
    });
    const mirrorCount=(sourceId,targetId)=>{
      const source=document.getElementById(sourceId),target=document.getElementById(targetId);
      if(!source||!target)return;
      const update=()=>{target.textContent=source.textContent||"—"};
      update();
      new MutationObserver(update).observe(source,{childList:true,characterData:true,subtree:true});
    };
    mirrorCount("demo-count","demo-count-brief");
    mirrorCount("support-count","support-count-brief");
  };
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",init,{once:true});
  else init();
})();
