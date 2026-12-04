(() => {
  "use strict";

  const consentKey = "star69ai-cookie-consent-v1";
  const containerId = "GTM-N7RBHG8K";
  const denied = {
    analytics_storage: "denied",
    ad_storage: "denied",
    ad_user_data: "denied",
    ad_personalization: "denied"
  };

  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  window.gtag("consent", "default", denied);
  window.gtag("js", new Date());

  let loaded = false;

  // Reuse the page footer link styling; do not alter the protected global header.
  const installPrivacyChoicesLink = () => {
    const footer = document.querySelector("footer") || document.body;
    if (footer.querySelector("[data-star69-privacy-choices]")) return;

    const link = document.createElement("a");
    link.href = "#privacy-choices";
    link.textContent = "Privacy choices";
    link.dataset.star69PrivacyChoices = "true";
    link.addEventListener("click", event => {
      event.preventDefault();
      window.gtag("consent", "update", denied);
      try {
        localStorage.removeItem(consentKey);
      } catch {}
      window.location.reload();
    });
    footer.appendChild(link);
  };


  const readChoice = () => {
    try {
      const choice = JSON.parse(localStorage.getItem(consentKey) || "null");
      return choice && choice.version === 1 && choice.analytics === true;
    } catch {
      return false;
    }
  };

  const loadAnalytics = () => {
    if (loaded || !readChoice()) return;

    // Queue the explicit grant before GTM is inserted. No GTM request is made
    // for visitors who have not opted in or who rejected optional analytics.
    window.gtag("consent", "update", {
      analytics_storage: "granted",
      ad_storage: "denied",
      ad_user_data: "denied",
      ad_personalization: "denied"
    });

    const existing = document.querySelector('script[data-star69ai-gtm="true"]');
    if (existing) {
      loaded = true;
      return;
    }

    const script = document.createElement("script");
    script.async = true;
    script.src = "https://www.googletagmanager.com/gtm.js?id=" + encodeURIComponent(containerId);
    script.dataset.star69aiGtm = "true";
    script.onerror = () => {
      loaded = false;
      script.remove();
    };
    loaded = true;
    document.head.appendChild(script);
  };

  window.addEventListener("star69ai:cookie-consent", event => {
    if (event.detail && event.detail.analytics === true) {
      loadAnalytics();
    } else {
      // Consent withdrawal prevents subsequent Google consent-mode collection.
      window.gtag("consent", "update", denied);
    }
  });

  installPrivacyChoicesLink();

  // Existing consent is honored on later page views; no choice means no GTM.
  loadAnalytics();
})();
