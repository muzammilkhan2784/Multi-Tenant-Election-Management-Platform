const API_BASE_URL = "http://localhost:3000/api";

const whoamiEl = document.getElementById("whoami");
const electionsListEl = document.getElementById("elections-list");
const logoutBtn = document.getElementById("logout-btn");

async function fetchJson(url, options = {}) {
  const response = await fetch(url, { credentials: "include", ...options });
  if (!response.ok) {
    const message = await response.text();
    throw new Error(message || `Request failed with ${response.status}`);
  }
  return response.json();
}

function electionCard(e) {
  const statusClass = `badge badge-${e.status}`;
  return `
    <article class="card">
      <div class="card-top">
        <h3>${e.name}</h3>
        <span class="${statusClass}">${e.status}</span>
      </div>
      <p class="muted">${e.society_name}</p>
      <p class="muted">${e.start_date || ""} to ${e.end_date || ""}</p>
      <div class="card-actions">
        <a class="btn-link" href="./ballot.html?id=${e.election_id}">Open Ballot</a>
        <a class="btn-link" href="./results.html?id=${e.election_id}">View Results</a>
      </div>
    </article>
  `;
}

async function load() {
  try {
    const me = await fetchJson(`${API_BASE_URL}/me`);
    whoamiEl.textContent = `${me.first_name || ""} ${me.last_name || ""} (${me.role})`;

    const elections = await fetchJson(`${API_BASE_URL}/elections`);
    if (!elections.length) {
      electionsListEl.innerHTML = `<p class="muted">No elections available.</p>`;
      return;
    }
    electionsListEl.innerHTML = elections.map(electionCard).join("");
  } catch (_) {
    window.location.href = "./login.html";
  }
}

logoutBtn.addEventListener("click", async () => {
  try {
    await fetch(`${API_BASE_URL}/auth/logout`, {
      method: "POST",
      credentials: "include"
    });
  } finally {
    localStorage.removeItem("sessionUser");
    sessionStorage.removeItem("sessionUser");
    window.location.href = "./login.html";
  }
});

load();
