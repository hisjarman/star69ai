/* Homepage interactive client-portal preview. All displayed figures are illustrative sample data. */
(() => {
  "use strict";
  const banner=document.querySelector(".s69-home-banner");
  if(banner)banner.addEventListener("s69:arrival-complete",()=>{
    banner.classList.add("is-arrival-complete");
    const overlay=document.querySelector(".s69-arrival-overlay");
    const reduced=window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    let departed=false;
    const depart=()=>{
      if(departed)return;
      departed=true;
      banner.removeEventListener("transitionend",onRiseComplete);
      if(!overlay)return;
      overlay.classList.add("is-departing");
      window.setTimeout(()=>overlay.remove(),reduced?80:1900);
    };
    const onRiseComplete=event=>{
      if(event.target===banner&&event.propertyName==="margin-bottom")depart();
    };
    if(reduced){window.setTimeout(depart,80);return;}
    banner.addEventListener("transitionend",onRiseComplete);
    window.setTimeout(depart,2150);
  },{once:true});

  // After the arrival has completed, a deliberate pull-down from the top edge
  // restores the full panorama. Touch pull-down and desktop mouse drag are
  // deliberate gestures; ordinary scrolling elsewhere remains unchanged.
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
    // Desktop users can perform the same intentional pull-down with a mouse:
    // press at the very top edge, drag down at least 84px, then release.
    let mousePullStartY=null,mousePullStartX=null;
    const clearMousePull=()=>{mousePullStartY=null;mousePullStartX=null;};
    document.addEventListener("pointerdown",event=>{
      if(event.pointerType!=="mouse"||event.button!==0||window.scrollY>2||
         !banner.classList.contains("is-arrival-complete")||banner.classList.contains("is-banner-revealed")||
         event.clientY>24)return;
      mousePullStartY=event.clientY;
      mousePullStartX=event.clientX;
    },true);
    document.addEventListener("pointermove",event=>{
      if(mousePullStartY===null||event.pointerType!=="mouse")return;
      const deltaY=event.clientY-mousePullStartY;
      const deltaX=Math.abs(event.clientX-mousePullStartX);
      if(deltaY>12&&deltaY>deltaX){
        event.preventDefault();
        if(deltaY>=pullThreshold){clearMousePull();revealBanner();}
      }else if(deltaY< -12||deltaX>40){clearMousePull();}
    },{passive:false});
    document.addEventListener("pointerup",clearMousePull,{passive:true});
    document.addEventListener("pointercancel",clearMousePull,{passive:true});




  }

  // The homepage Explore action opens a single-choice widget. Only the selected
  // Mission Control or live-call experience is loaded into the dialog.
  const experienceDialog=document.getElementById("homepage-experience-dialog");
  const experienceOpen=document.getElementById("homepage-experience-open");
  const experienceClose=document.getElementById("homepage-experience-close");
  const experienceChooser=document.getElementById("homepage-experience-chooser");
  const experienceView=document.getElementById("homepage-experience-view");
  const experienceFrame=document.getElementById("homepage-experience-frame");
  const experienceTitle=document.getElementById("homepage-experience-title");
  const experienceCurrent=document.getElementById("homepage-experience-current");
  const experienceBack=document.getElementById("homepage-experience-back");
  if(experienceDialog&&experienceOpen&&experienceClose&&experienceChooser&&experienceView&&experienceFrame){
    const resetExperience=()=>{
      experienceFrame.src="about:blank";
      experienceView.hidden=true;
      experienceChooser.hidden=false;
      experienceTitle.textContent="Choose your experience.";
      experienceCurrent.textContent="";
    };
    experienceOpen.addEventListener("click",()=>{
      if(typeof experienceDialog.showModal==="function")experienceDialog.showModal();
      else window.location.href="./demos.html";
    });
    experienceClose.addEventListener("click",()=>experienceDialog.close());
    experienceDialog.addEventListener("click",event=>{if(event.target===experienceDialog)experienceDialog.close();});
    experienceDialog.addEventListener("close",resetExperience);
    experienceChooser.addEventListener("click",event=>{
      const choice=event.target.closest("[data-experience-choice]");
      if(!choice)return;
      const view=choice.dataset.experienceChoice;
      if(view!=="dashboard"&&view!=="call")return;
      const isCall=view==="call";
      experienceTitle.textContent=isCall?"Talk to the live AI receptionist.":"Explore Mission Control.";
      experienceCurrent.textContent=isCall?"LIVE AI RECEPTIONIST":"MISSION CONTROL";
      experienceFrame.title=isCall?"Live Star69AI AI receptionist call demonstration":"Interactive Star69AI Mission Control preview";
      experienceFrame.src="./demos.html?embed="+view;
      experienceChooser.hidden=true;
      experienceView.hidden=false;
    });
    if(experienceBack)experienceBack.addEventListener("click",resetExperience);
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
