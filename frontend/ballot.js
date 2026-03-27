const API_BASE_URL = "http://localhost:3000/api";
const params = new URLSearchParams(window.location.search);
const electionId = params.get("id");
const form = document.getElementById("ballot-form");
const titleEl = document.getElementById("ballot-title");
const messageEl = document.getElementById("ballot-message");

function setMessage(text, isError = true) {
  messageEl.style.color = isError ? "#b91c1c" : "#166534";
  messageEl.textContent = text;
}

function render(data) {
  titleEl.textContent = data.election.name;
  const officeHtml = data.offices.map((office) => {
    const type = office.votes_allowed > 1 ? "checkbox" : "radio";
    const name = `office_${office.office_id}`;
    const candidates = office.candidates.map((c) => `
      <label class="vote-option">
        <input type="${type}" name="${name}" value="${c.candidate_id}" />
        <span>${c.name}</span>
      </label>
    `).join("");
    return `
      <section class="vote-section">
        <h3>${office.title}</h3>
        <p class="muted">Select up to ${office.votes_allowed}</p>
        <div>${candidates}</div>
      </section>
    `;
  }).join("");

  const initiativeHtml = data.initiatives.map((i) => {
    const options = i.options.map((o) => `
      <label class="vote-option">
        <input type="radio" name="initiative_${i.initiative_id}" value="${o.option_id}" />
        <span>${o.label}</span>
      </label>
    `).join("");
    return `
      <section class="vote-section">
        <h3>${i.title}</h3>
        <div>${options}</div>
      </section>
    `;
  }).join("");

  form.innerHTML = `
    ${officeHtml}
    ${initiativeHtml}
    <button class="btn-primary" type="submit">Submit Vote</button>
  `;
}

async function load() {
  try {
    const response = await fetch(`${API_BASE_URL}/elections/${electionId}`, { credentials: "include" });
    if (!response.ok) throw new Error("Unable to load election.");
    const data = await response.json();
    render(data);
  } catch (error) {
    setMessage(error.message);
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const officeVotes = [];
  const initiativeVotes = [];
  const officeGroups = [...new Set([...form.querySelectorAll("input[name^='office_']")].map((i) => i.name))];
  officeGroups.forEach((groupName) => {
    const officeId = Number(groupName.replace("office_", ""));
    const selected = [...form.querySelectorAll(`input[name='${groupName}']:checked`)].map((i) => Number(i.value));
    officeVotes.push({ office_id: officeId, candidate_ids: selected });
  });

  const initiativeGroups = [...new Set([...form.querySelectorAll("input[name^='initiative_']")].map((i) => i.name))];
  initiativeGroups.forEach((groupName) => {
    const selected = form.querySelector(`input[name='${groupName}']:checked`);
    if (!selected) return;
    initiativeVotes.push({
      initiative_id: Number(groupName.replace("initiative_", "")),
      option_id: Number(selected.value)
    });
  });

  try {
    const response = await fetch(`${API_BASE_URL}/elections/${electionId}/vote`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      credentials: "include",
      body: JSON.stringify({ office_votes: officeVotes, initiative_votes: initiativeVotes })
    });
    if (!response.ok) {
      const payload = await response.json();
      throw new Error(payload.message || "Vote failed.");
    }
    setMessage("Vote submitted successfully.", false);
    setTimeout(() => {
      window.location.href = "./dashboard.html";
    }, 1200);
  } catch (error) {
    setMessage(error.message);
  }
});

load();
