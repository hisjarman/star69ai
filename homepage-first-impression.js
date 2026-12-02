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
  if(banner)banner.addEventListener("s69:arrival-complete",()=>banner.classList.add("is-arrival-complete"),{once:true});

  // After the arrival has completed, a deliberate pull-down from the top edge
  // restores the full panorama. The interaction is touch-only and never hijacks
  // ordinary scrolling elsewhere on the page.
  if(banner){
    let pullStartY=null,pullStartX=null;
    const pullThreshold=84;
    const clearPull=()=>{pullStartY=null;pullStartX=null;};
    const revealBanner=()=>{
      if(!banner.classList.contains("is-arrival-complete")||banner.classList.contains("is-banner-revealed"))return;
      banner.classList.add("is-banner-revealed");
      const transmission=document.createElement("div");
      transmission.className="s69-secret-transmission";
      transmission.setAttribute("role","status");
      transmission.setAttribute("aria-live","polite");
      const eyebrow=document.createElement("span");
      eyebrow.textContent="CLASSIFIED TRANSMISSION  //  CREW ACCESS GRANTED";
      const message=document.createElement("strong");
      message.textContent="You found the hidden signal. Welcome aboard, explorer.";
      const entry=document.createElement("a");
      entry.className="s69-transmission-entry";
      entry.href="/command-center.html";
      entry.textContent="ENTER THE EXPLORER COMMAND DECK";
      transmission.append(eyebrow,message,entry);
      document.body.appendChild(transmission);
      requestAnimationFrame(()=>transmission.classList.add("is-active"));
      window.setTimeout(()=>{
        transmission.classList.remove("is-active");
        window.setTimeout(()=>transmission.remove(),500);
      },12000);
    };
    document.addEventListener("touchstart",event=>{
      if(!banner.classList.contains("is-arrival-complete")||banner.classList.contains("is-banner-revealed")||window.scrollY>2)return;
      const touch=event.touches[0];
      if(!touch||touch.clientY>150)return;
      pullStartY=touch.clientY;
      pullStartX=touch.clientX;
    },{passive:true});
    document.addEventListener("touchmove",event=>{
      if(pullStartY===null)return;
      const touch=event.touches[0];
      if(!touch){clearPull();return;}
      const deltaY=touch.clientY-pullStartY;
      const deltaX=Math.abs(touch.clientX-pullStartX);
      if(deltaY>12&&deltaY>deltaX){
        event.preventDefault();
        if(deltaY>=pullThreshold){clearPull();revealBanner();}
      }else if(deltaY< -12||deltaX>40){clearPull();}
    },{passive:false});
    document.addEventListener("touchend",clearPull,{passive:true});
    document.addEventListener("touchcancel",clearPull,{passive:true});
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
