/* Homepage interactive client-portal preview. All displayed figures are illustrative sample data. */
(() => {
  "use strict";
  const experienceFrames=[...document.querySelectorAll("[data-experience-frame]")];
  window.addEventListener("message",event=>{
    if(event.origin!==window.location.origin)return;
    if(event.data?.type!=="star69ai:demo-embed-height")return;
    const frame=experienceFrames.find(item=>item.contentWindow===event.source);
    if(!frame||frame.dataset.experienceView!==event.data.view)return;
    const height=Number(event.data.height);
    if(!Number.isFinite(height))return;
    frame.style.height=Math.max(560,Math.min(2200,height))+"px";
  });
  const banner=document.querySelector(".s69-home-banner");
  if(banner){
    const finishArrival=()=>banner.classList.add("is-arrival-complete");
    const reduced=window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const ship=banner.querySelector(".s69-visitor-ship");
    if(reduced)window.setTimeout(finishArrival,900);
    else{
      if(ship)ship.addEventListener("animationend",finishArrival,{once:true});
      window.setTimeout(finishArrival,6500);
    }
  }
  const root=document.querySelector("[data-home-dashboard]");
  if(!root)return;
  const tabs=[...root.querySelectorAll("[data-home-dashboard-tab]")];
  const panels=[...root.querySelectorAll("[data-home-dashboard-panel]")];
  if(!tabs.length||!panels.length)return;
  const activate=(name,focus=false)=>{
    tabs.forEach(tab=>{
      const active=tab.dataset.homeDashboardTab===name;
      tab.setAttribute("aria-selected",String(active));
      tab.tabIndex=active?0:-1;
      if(active&&focus)tab.focus();
    });
    panels.forEach(panel=>{panel.hidden=panel.dataset.homeDashboardPanel!==name;});
  };
  tabs.forEach((tab,index)=>{
    tab.addEventListener("click",()=>activate(tab.dataset.homeDashboardTab));
    tab.addEventListener("keydown",event=>{
      if(!["ArrowLeft","ArrowRight","Home","End"].includes(event.key))return;
      event.preventDefault();
      let next=index;
      if(event.key==="ArrowRight")next=(index+1)%tabs.length;
      if(event.key==="ArrowLeft")next=(index-1+tabs.length)%tabs.length;
      if(event.key==="Home")next=0;
      if(event.key==="End")next=tabs.length-1;
      activate(tabs[next].dataset.homeDashboardTab,true);
    });
  });
  activate("overview");
})();
