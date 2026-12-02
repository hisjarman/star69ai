(() => {
  "use strict";
  const endpoint = "https://concierge.star69ai.com/api/chat";
  const stations = {
    communications: {
      kicker: "01 / COMMUNICATIONS",
      title: "Every incoming call gets a conversation.",
      description: "A Star69AI receptionist can answer incoming calls, handle approved business questions and capture useful lead details—even when your team is busy or closed.",
      points: ["Answers using your approved business information", "Captures the details your crew needs to follow up", "Follows your configured transfer and escalation rules"],
      prompt: "Guide me through the Communications station. Explain how an incoming call can be answered, qualified and handed off, using a simple example for a local service business."
    },
    intelligence: {
      kicker: "02 / INTELLIGENCE",
      title: "Make every conversation easier to review.",
      description: "Call activity, summaries and Receptionist Intelligence can help a business understand what callers needed and whether useful lead details were captured.",
      points: ["Review available call activity and summaries", "Look for missed details and recurring caller needs", "Use the findings to request thoughtful call-flow improvements"],
      prompt: "Guide me through the Intelligence station. Explain call summaries and Receptionist Intelligence, and clearly distinguish available reporting from any changes that require human review."
    },
    security: {
      kicker: "03 / CALL SHIELD",
      title: "Set boundaries for unwanted calls.",
      description: "Call Shield provides configurable call-protection controls such as limits, cooldowns and blocking rules, according to the active configuration.",
      points: ["Configure call limits and cooldown behavior", "Review and manage available block controls", "Keep human review and business rules in the loop"],
      prompt: "Guide me through the Call Shield station. Explain configurable limits, cooldowns and blocking without promising perfect spam prevention or carrier-level security."
    },
    operations: {
      kicker: "04 / OPERATIONS",
      title: "A managed service—not another platform to run.",
      description: "Star69AI's Crew configures, customizes, tests and maintains the receptionist with the business owner. You do not have to build prompts or manage the underlying AI platform.",
      points: ["Discover your call flow and business requirements", "Configure and test approved scenarios before launch", "Maintain the service and review requested changes within scope"],
      prompt: "Guide me through the Operations station. Explain the done-for-you managed-service model from discovery through configuration, testing, launch and ongoing maintenance."
    }
  };

  const stationButtons = [...document.querySelectorAll("[data-station]")];
  const kicker = document.getElementById("cc-station-kicker");
  const title = document.getElementById("cc-station-title");
  const description = document.getElementById("cc-station-description");
  const points = document.getElementById("cc-station-points");
  const askStation = document.querySelector("[data-ask-station]");
  const messages = document.getElementById("cc-messages");
  const quickPrompts = document.getElementById("cc-quick-prompts");
  const form = document.getElementById("cc-chat-form");
  const input = document.getElementById("cc-prompt");
  const send = document.getElementById("cc-send");
  const status = document.getElementById("cc-chat-status");
  if (!stationButtons.length || !messages || !form || !input || !send) return;

  let activeStation = "communications";
  let history = [];
  let busy = false;

  function selectStation(name) {
    const station = stations[name];
    if (!station) return;
    activeStation = name;
    stationButtons.forEach(button => {
      const active = button.dataset.station === name;
      button.classList.toggle("is-active", active);
      button.setAttribute("aria-pressed", String(active));
    });
    kicker.textContent = station.kicker;
    title.textContent = station.title;
    description.textContent = station.description;
    points.replaceChildren(...station.points.map(text => {
      const item = document.createElement("li");
      item.textContent = text;
      return item;
    }));
    askStation.dataset.prompt = station.prompt;
  }

  function addMessage(text, role, pending = false) {
    const bubble = document.createElement("div");
    bubble.className = "cc-message " + (role === "user" ? "cc-message-user" : "cc-message-guide");
    if (pending) bubble.classList.add("is-pending");
    bubble.textContent = text;
    messages.appendChild(bubble);
    messages.scrollTop = messages.scrollHeight;
    return bubble;
  }

  async function ask(raw) {
    const question = String(raw || "").trim().slice(0, 500);
    if (!question || busy) return;
    busy = true;
    quickPrompts.hidden = true;
    addMessage(question, "user");
    input.value = "";
    send.disabled = true;
    send.textContent = "…";
    const pending = addMessage("Your Navigator is checking the signal…", "guide", true);
    const station = stations[activeStation];
    const guidedMessage = [
      "You are guiding a visitor through the hidden Star69AI Explorer Command Deck.",
      "Current station: " + station.kicker + " — " + station.title,
      "Station overview: " + station.description,
      "Station details: " + station.points.join("; "),
      "Visitor question: " + question,
      "Respond as the visitor's personal Star69AI Navigator. Be warm, cinematic but clear, concise, and helpful. Explain only verified Star69AI capabilities. Label hypothetical call examples as illustrative. Never claim to perform actions, access customer accounts, place calls, book appointments, or change settings."
    ].join("\n");
    try {
      const response = await fetch(endpoint, {
        method: "POST",
        mode: "cors",
        credentials: "omit",
        headers: { "Content-Type": "application/json", "Accept": "application/json" },
        body: JSON.stringify({ message: guidedMessage, history: history.slice(-6), mode: "command-center-tour" })
      });
      let data = {};
      try { data = await response.json(); } catch (_) {}
      if (!response.ok) throw new Error(data.error || "The Navigator is temporarily unavailable. Please try again shortly.");
      const reply = String(data.reply || "I couldn't form a clear response. Please ask me another way.");
      pending.textContent = reply;
      pending.classList.remove("is-pending");
      history.push({ role: "user", content: question }, { role: "assistant", content: reply });
      history = history.slice(-6);
      status.textContent = "AI-generated guidance. Avoid sharing private or sensitive information.";
    } catch (error) {
      pending.textContent = error.message || "The connection is temporarily unavailable. Please try again.";
      pending.classList.remove("is-pending");
      status.textContent = "If the Navigator is unavailable, explore the live demos or request a custom demonstration below.";
    } finally {
      busy = false;
      send.disabled = false;
      send.textContent = "↑";
      input.focus();
      messages.scrollTop = messages.scrollHeight;
    }
  }

  stationButtons.forEach(button => button.addEventListener("click", () => selectStation(button.dataset.station)));
  askStation.addEventListener("click", () => ask(askStation.dataset.prompt || stations[activeStation].prompt));
  quickPrompts.addEventListener("click", event => {
    const button = event.target.closest("[data-prompt]");
    if (button) ask(button.dataset.prompt);
  });
  form.addEventListener("submit", event => {
    event.preventDefault();
    ask(input.value);
  });
  selectStation(activeStation);
})();