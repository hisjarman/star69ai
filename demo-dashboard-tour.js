/* Interactive, read-only guided tour mirroring the real client portal navigation. */
(() => {
  const root = document.querySelector("#dashboard-showcase");
  if (!root) return;
  const nav = [...root.querySelectorAll("[data-tour-page]")];
  const title = root.querySelector("#tour-title");
  const description = root.querySelector("#tour-description");
  const content = root.querySelector("#tour-content");
  const feedback = root.querySelector("#tour-feedback");
  const refresh = root.querySelector("#tour-refresh");
  const pages = {
    overview: {
      title: "Mission Control",
      description: "A clear view of your receptionist and business activity.",
      html: `<div class="cockpit-tour-grid">
        <article class="cockpit-tour-card"><small>MONTHLY PLAN</small><strong>Growth</strong><em>Sample account</em></article>
        <article class="cockpit-tour-card"><small>MINUTES USED</small><strong>126</strong><em>of 600 sample minutes</em></article>
        <article class="cockpit-tour-card"><small>CALLS THIS MONTH</small><strong>42</strong><em>Illustrative call records</em></article>
        <article class="cockpit-tour-card"><small>RECEPTIONIST</small><strong>Active</strong><em>Sample status only</em></article>
      </div><div class="cockpit-tour-panels">
        <section class="cockpit-tour-panel"><h4>Receptionist performance</h4><p>Calls over the last 14 days · illustrative sample activity</p><div class="cockpit-tour-bars" aria-label="Illustrative daily call chart"><i class="cockpit-tour-bar" style="height:28%"></i><i class="cockpit-tour-bar" style="height:43%"></i><i class="cockpit-tour-bar" style="height:36%"></i><i class="cockpit-tour-bar" style="height:61%"></i><i class="cockpit-tour-bar" style="height:49%"></i><i class="cockpit-tour-bar" style="height:76%"></i><i class="cockpit-tour-bar" style="height:58%"></i><i class="cockpit-tour-bar" style="height:84%"></i><i class="cockpit-tour-bar" style="height:67%"></i><i class="cockpit-tour-bar" style="height:48%"></i><i class="cockpit-tour-bar" style="height:72%"></i><i class="cockpit-tour-bar" style="height:91%"></i><i class="cockpit-tour-bar" style="height:63%"></i><i class="cockpit-tour-bar" style="height:78%"></i></div><div class="cockpit-tour-legend"><span>14 DAYS AGO</span><span>RECENT</span></div></section>
        <section class="cockpit-tour-panel"><h4>Quick status</h4><p>Managed service overview</p><div class="cockpit-tour-list"><div class="cockpit-tour-row"><span><b>Receptionist setup</b><small>Managed by your Star69AI Crew</small></span><span class="cockpit-tour-pill">READY</span></div><div class="cockpit-tour-row"><span><b>Call summaries</b><small>Available in call activity</small></span><span class="cockpit-tour-pill blue">VIEW</span></div><div class="cockpit-tour-row"><span><b>Support</b><small>Ask the Crew for help</small></span><span class="cockpit-tour-pill">OPEN</span></div></div></section>
      </div><section class="cockpit-tour-panel"><h4>Recent call activity</h4><p>Example records from a fictional business account</p><div class="cockpit-tour-table-wrap"><table class="cockpit-tour-table"><thead><tr><th>CALLER</th><th>DATE</th><th>DURATION</th><th>OUTCOME</th></tr></thead><tbody><tr><td>(•••) •••-0142</td><td>Today · 10:42</td><td>03:12</td><td><span class="cockpit-tour-pill">Lead captured</span></td></tr><tr><td>(•••) •••-0188</td><td>Today · 09:16</td><td>02:04</td><td><span class="cockpit-tour-pill blue">Message</span></td></tr><tr><td>(•••) •••-0115</td><td>Yesterday</td><td>01:48</td><td><span class="cockpit-tour-pill amber">Follow-up</span></td></tr></tbody></table></div></section>`
    },
    receptionist: {
      title: "Your receptionist",
      description: "Review your assigned AI receptionist and managed configuration.",
      html: `<section class="cockpit-tour-panel"><div class="cockpit-tour-row"><span><b>Your AI receptionist</b><small>Star69AI configures, tests and maintains the live agent.</small></span><span class="cockpit-tour-pill">CREW MANAGED</span></div><div class="cockpit-tour-grid" style="margin-top:13px"><article class="cockpit-tour-card"><small>AGENT STATUS</small><strong>Ready</strong><em>Illustrative</em></article><article class="cockpit-tour-card"><small>CALL ROUTING</small><strong>Configured</strong><em>Sample setup</em></article><article class="cockpit-tour-card"><small>LANGUAGE</small><strong>English</strong><em>Example setting</em></article><article class="cockpit-tour-card"><small>MODE</small><strong>Inbound</strong><em>Example setting</em></article></div><h4 style="margin-top:18px">Business phone numbers</h4><p>Assigned numbers and routing status appear here when your service is configured.</p><button class="cockpit-tour-action" data-tour-action="change">Request a configuration change</button></section><section class="cockpit-tour-panel"><h4>View-only configuration</h4><p>Your receptionist's business-facing instructions are managed by Star69AI. You can review the setup and ask the Crew to make changes; you do not need to edit prompts or operate the AI platform.</p></section>`
    },
    integrations: {
      title: "Integrations",
      description: "Ask the Crew to review connections to your existing business tools.",
      html: `<section class="cockpit-tour-panel"><h4>Connected business systems</h4><p>These are examples from the real integration catalog. Availability and scope are confirmed before setup.</p><div class="cockpit-tour-grid" style="margin-top:13px"><article class="cockpit-tour-card"><small>CRM</small><strong>HubSpot</strong><em>Request review</em></article><article class="cockpit-tour-card"><small>CRM</small><strong>Salesforce</strong><em>Request review</em></article><article class="cockpit-tour-card"><small>FIELD SERVICE</small><strong>Jobber</strong><em>Compatibility review</em></article><article class="cockpit-tour-card"><small>CALENDAR</small><strong>Calendars</strong><em>Scope confirmed first</em></article></div><button class="cockpit-tour-action" data-tour-action="integration">Request an integration review</button></section><section class="cockpit-tour-panel"><h4>Managed connection—not DIY setup</h4><p>You authorize access through the provider's official consent process. Star69AI configures and tests approved connections. No passwords or API keys should be pasted into the portal.</p></section>`
    },
    billing: {
      title: "Plan & billing",
      description: "Review your plan, usage, payment settings and business profile.",
      html: `<div class="cockpit-tour-grid"><article class="cockpit-tour-card"><small>CURRENT PLAN</small><strong>Growth</strong><em>Sample account</em></article><article class="cockpit-tour-card"><small>MONTHLY USAGE</small><strong>126 min</strong><em>of 600 illustrative minutes</em></article><article class="cockpit-tour-card"><small>MINUTE VAULT</small><strong>84 min</strong><em>Sample balance only</em></article><article class="cockpit-tour-card"><small>BILLING STATUS</small><strong>Current</strong><em>Example status</em></article></div><section class="cockpit-tour-panel"><h4>Plan & subscription</h4><p>In the real portal, customers can review the current subscription, open available self-service billing options and review their account profile. Exact options depend on the account and payment provider.</p><button class="cockpit-tour-action" data-tour-action="billing">Explore billing controls</button></section><section class="cockpit-tour-panel"><h4>Usage visibility</h4><p>Usage, included minutes, Minute Vault and any applicable overage information are shown according to the customer's actual plan and billing configuration. These sample figures are not an offer or invoice.</p></section>`
    },
    addons: {
      title: "Upgrades",
      description: "Request optional custom work when your business needs something beyond standard setup.",
      html: `<section class="cockpit-tour-panel"><h4>Optional custom work</h4><p>Ask Star69AI to scope additional capabilities. You receive a written estimate and approve the work before any additional charge.</p><div class="cockpit-tour-list"><div class="cockpit-tour-row"><span><b>Custom AI workflow</b><small>Specialized call handling or automation.</small></span><span class="cockpit-tour-pill blue">QUOTE</span></div><div class="cockpit-tour-row"><span><b>Custom business integration</b><small>CRM, calendar, field-service or private system.</small></span><span class="cockpit-tour-pill blue">QUOTE</span></div><div class="cockpit-tour-row"><span><b>Directory Operator</b><small>Advanced directory search and routing logic.</small></span><span class="cockpit-tour-pill blue">QUOTE</span></div></div><button class="cockpit-tour-action" data-tour-action="upgrade">Request a custom-work estimate</button></section>`
    },
    intelligence: {
      title: "Receptionist Intelligence",
      description: "See call insights that help the Crew identify missed lead-capture opportunities.",
      html: `<div class="cockpit-tour-grid"><article class="cockpit-tour-card"><small>ANALYZED CALLS</small><strong>38</strong><em>Illustrative sample</em></article><article class="cockpit-tour-card"><small>MISSED OPPORTUNITIES</small><strong>4</strong><em>Sample findings</em></article><article class="cockpit-tour-card"><small>PARTIAL LEAD CAPTURE</small><strong>6</strong><em>Sample findings</em></article><article class="cockpit-tour-card"><small>IMPROVEMENT IDEAS</small><strong>3</strong><em>Sample recommendations</em></article></div><section class="cockpit-tour-panel"><h4>Conversation diagnostics</h4><div class="cockpit-tour-list"><div class="cockpit-tour-row"><span><b>Service-area question not fully captured</b><small>Suggested improvement: confirm ZIP code before ending the call.</small></span><span class="cockpit-tour-pill amber">REVIEW</span></div><div class="cockpit-tour-row"><span><b>Caller requested a same-day callback</b><small>Suggested improvement: clarify urgency and preferred contact time.</small></span><span class="cockpit-tour-pill blue">INSIGHT</span></div></div><p style="margin-top:12px">Insights are AI-assisted assessments, not verified sales or bookings. Business-critical settings are not changed silently.</p></section>`
    },
    "call-shield": {
      title: "Call Shield",
      description: "Review repeat-caller protection and call-duration safeguards.",
      html: `<section class="cockpit-tour-panel"><div class="cockpit-tour-row"><span><b>Protection mode</b><small>Standard · balanced protection (sample setting)</small></span><span class="cockpit-tour-pill">ACTIVE</span></div><div class="cockpit-tour-grid" style="margin-top:13px"><article class="cockpit-tour-card"><small>CALLS SCREENED</small><strong>18</strong><em>Sample · 30 days</em></article><article class="cockpit-tour-card"><small>REPEAT CALLS REJECTED</small><strong>2</strong><em>Sample · 30 days</em></article><article class="cockpit-tour-card"><small>MAX ATTEMPTS</small><strong>6</strong><em>Illustrative setting</em></article><article class="cockpit-tour-card"><small>COOLDOWN</small><strong>15 min</strong><em>Illustrative setting</em></article></div><p>Customers can review protection settings. Permanent caller blocks require a request to the Crew; temporary cooldowns are automatic.</p><button class="cockpit-tour-action" data-tour-action="shield">Review protection settings</button></section>`
    },
    calls: {
      title: "Call activity",
      description: "Search recent calls, review summaries and manage call-summary notifications.",
      html: `<section class="cockpit-tour-panel"><h4>Recent calls</h4><p>Example records. Real accounts display their own call details and available transcripts or recordings.</p><div class="cockpit-tour-table-wrap"><table class="cockpit-tour-table"><thead><tr><th>CALLER</th><th>AGENT</th><th>DURATION</th><th>RESULT</th></tr></thead><tbody><tr><td>(•••) •••-0142</td><td>Main Receptionist</td><td>03:12</td><td><span class="cockpit-tour-pill">Lead captured</span></td></tr><tr><td>(•••) •••-0188</td><td>Main Receptionist</td><td>02:04</td><td><span class="cockpit-tour-pill blue">Message</span></td></tr><tr><td>(•••) •••-0115</td><td>After-hours</td><td>01:48</td><td><span class="cockpit-tour-pill amber">Follow-up</span></td></tr></tbody></table></div></section><section class="cockpit-tour-panel"><h4>Email call summaries</h4><p>Choose authorized recipients to receive analyzed call summaries automatically. You can change this preference in the real portal.</p><button class="cockpit-tour-action" data-tour-action="calls">Explore call notifications</button></section>`
    },
    support: {
      title: "Crew Support",
      description: "Request a receptionist change, report an issue or ask the team for help.",
      html: `<section class="cockpit-tour-panel"><h4>We're here to help</h4><p>Support requests stay attached to your business account so the Crew can follow up with context.</p><div class="cockpit-tour-list"><div class="cockpit-tour-row"><span><b>Change request</b><small>Update greetings, business hours, call flows or routing.</small></span><span class="cockpit-tour-pill blue">REQUEST</span></div><div class="cockpit-tour-row"><span><b>Technical support</b><small>Get help with your receptionist or account.</small></span><span class="cockpit-tour-pill blue">SUPPORT</span></div><div class="cockpit-tour-row"><span><b>Urgent service issue</b><small>Tell us if your receptionist is unavailable.</small></span><span class="cockpit-tour-pill amber">URGENT</span></div></div><button class="cockpit-tour-action" data-tour-action="support">Preview support request</button></section>`
    },
    knowledge: {
      title: "Knowledge center",
      description: "Find plain-language guides to your receptionist, usage, billing and support.",
      html: `<section class="cockpit-tour-panel"><h4>Your receptionist, explained.</h4><p>Browse customer guides written for business owners—no technical background required.</p><div class="cockpit-tour-grid" style="margin-top:13px"><article class="cockpit-tour-card"><small>GUIDE 01</small><strong>Getting started</strong><em>Launch checklist</em></article><article class="cockpit-tour-card"><small>GUIDE 02</small><strong>Calls & alerts</strong><em>Call activity</em></article><article class="cockpit-tour-card"><small>GUIDE 03</small><strong>Usage & billing</strong><em>Plan guidance</em></article><article class="cockpit-tour-card"><small>GUIDE 04</small><strong>Help & support</strong><em>Contact the Crew</em></article></div><label for="tour-knowledge-search" style="display:block;margin-top:15px;color:#eaf2ff;font-size:11px;font-weight:750">Search the client library</label><input id="tour-knowledge-search" type="search" placeholder="Try “call summaries” or “billing”" style="width:100%;margin-top:7px;padding:11px;border:1px solid #40516a;border-radius:9px;background:#0c1728;color:#fff"><p id="tour-knowledge-result" style="margin-top:8px">Search is a preview only.</p></section>`
    }
  };
  function activate(key) {
    const page = pages[key] || pages.overview;
    nav.forEach(button => {
      const active = button.dataset.tourPage === key;
      button.classList.toggle("active", active);
      if (active) button.setAttribute("aria-current", "page");
      else button.removeAttribute("aria-current");
    });
    title.textContent = page.title;
    description.textContent = page.description;
    content.innerHTML = page.html;
    feedback.textContent = "Previewing " + page.title + ". This is a read-only demonstration; no account settings are changed.";
  }
  nav.forEach(button => button.addEventListener("click", () => activate(button.dataset.tourPage)));
  content.addEventListener("click", event => {
    const action = event.target.closest("[data-tour-action]");
    if (action) feedback.textContent = "In your real client portal, this opens the relevant request or account workflow. The public tour does not submit changes.";
  });
  content.addEventListener("input", event => {
    if (event.target.id === "tour-knowledge-search") {
      const q = event.target.value.trim();
      const result = content.querySelector("#tour-knowledge-result");
      if (result) result.textContent = q ? "Your signed-in Knowledge center can search guides for “" + q.replace(/[<>]/g, "") + "”. This preview does not query customer data." : "Search is a preview only.";
    }
  });
  refresh?.addEventListener("click", () => {
    feedback.textContent = "Preview refreshed. All displayed values remain fictional sample data.";
  });
  activate("overview");
})();
