(() => {
  "use strict";
  const homePath=location.pathname.replace(/index\.html$/,"").replace(/\/$/,"")||"/";
  if(homePath!=="/")return;
  const banner=document.querySelector(".s69-home-banner");
  if(!banner||document.querySelector(".s69-arrival-overlay"))return;

  // Lift the brand line into its own overlay so it stays legible above the
  // homepage content after the page glides upward over the full-size artwork.
  const bannerBrand=banner.querySelector(".s69-home-banner__content");
  let brandOverlay=null;
  if(bannerBrand){
    brandOverlay=document.createElement("div");
    brandOverlay.className="s69-banner-brand-overlay";
    brandOverlay.appendChild(bannerBrand);
    document.body.appendChild(brandOverlay);
    const positionBrand=()=>{
      const brandRect=banner.getBoundingClientRect();
      brandOverlay.style.top=(brandRect.top+window.scrollY)+"px";
      brandOverlay.style.height=brandRect.height+"px";
    };
    positionBrand();
    window.addEventListener("resize",positionBrand,{passive:true});
  }
  const routes=[
    {startX:"calc(100vw + 180px)",startY:"-38px",midX:"calc(72vw - 50%)",midY:"-52px",flip:"1",duration:"4.2s"},
    {startX:"-190px",startY:"34px",midX:"calc(27vw - 50%)",midY:"-46px",flip:"-1",duration:"4.5s"},
    {startX:"calc(100vw + 180px)",startY:"38px",midX:"calc(76vw - 50%)",midY:"-26px",flip:"1",duration:"4s"},
    {startX:"-190px",startY:"-48px",midX:"calc(23vw - 50%)",midY:"32px",flip:"-1",duration:"4.4s"}
  ];
  const route=routes[Math.floor(Math.random()*routes.length)];
  const reduced=window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const wait=ms=>new Promise(resolve=>window.setTimeout(resolve,ms));
  const paint=()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)));
  async function waitForArtwork(){
    const image=new Image();image.src="/assets/image_hero.webp";
    if(image.decode){try{await Promise.race([image.decode(),wait(9000)]);return}catch(_){}}
    if(!image.complete)await Promise.race([new Promise(resolve=>{image.onload=resolve;image.onerror=resolve}),wait(9000)]);
  }
  function complete(){banner.classList.add("is-arrival-complete");banner.dispatchEvent(new CustomEvent("s69:arrival-complete"));}
  async function start(){
    await waitForArtwork();await paint();await wait(900);
    const rect=banner.getBoundingClientRect(),height=Math.max(banner.offsetHeight,rect.height);
    const overlay=document.createElement("div");overlay.className="s69-arrival-overlay";overlay.setAttribute("aria-hidden","true");
    overlay.style.top=(rect.top+window.scrollY)+"px";overlay.style.height=height+"px";overlay.style.setProperty("--s69-banner-height",height+"px");
    const ship=document.createElement("img");ship.className="s69-visitor-ship";ship.src="/assets/visitorspaceship.png";ship.alt="";ship.draggable=false;ship.decoding="async";
    ship.style.setProperty("--s69-start-x",route.startX);ship.style.setProperty("--s69-start-y",route.startY);ship.style.setProperty("--s69-mid-x",route.midX);ship.style.setProperty("--s69-mid-y",route.midY);ship.style.setProperty("--s69-flip",route.flip);ship.style.setProperty("--s69-duration",route.duration);
    const flag=document.createElement("span");flag.className="s69-landing-flag";const visitorFlag=document.querySelector(".site-global-arrival-flag");flag.textContent=visitorFlag&&!visitorFlag.hidden&&visitorFlag.textContent.trim()?visitorFlag.textContent.trim():"🚩";flag.style.setProperty("--s69-duration",route.duration);
    document.addEventListener("s69:visitor-flag-updated",event=>{if(event.detail?.flag)flag.textContent=String(event.detail.flag)});
    overlay.append(ship,flag);document.body.appendChild(overlay);
    const plant=()=>{flag.classList.add("is-planted");if(reduced){complete();return}flag.addEventListener("animationend",e=>{if(e.animationName==="s69-flag-pop")complete()},{once:true});window.setTimeout(complete,1100)};
    if(reduced){ship.classList.add("is-flying");flag.classList.add("is-planted");complete();return}
    ship.addEventListener("animationend",e=>{if(e.animationName==="s69-visitor-flight")plant()});
    ship.addEventListener("error",()=>{ship.remove();plant()},{once:true});
    const fly=()=>ship.classList.add("is-flying");ship.addEventListener("load",fly,{once:true});if(ship.complete&&ship.naturalWidth>0)fly();
  }
  start().catch(()=>complete());
})();