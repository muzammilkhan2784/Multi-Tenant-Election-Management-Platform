const API_BASE_URL = "/api";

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
  const statusColors = {
    active:    "bg-green-100 text-green-700",
    draft:     "bg-amber-100 text-amber-700",
    completed: "bg-gray-100 text-gray-500",
  };
  const badge = statusColors[e.status] || "bg-gray-100 text-gray-500";
  return `
    <article class="bg-white rounded-xl border border-gray-100 shadow-sm hover:shadow-md transition p-5 flex flex-col gap-3">
      <div class="flex items-start justify-between gap-2">
        <h3 class="font-semibold text-gray-800 text-base leading-snug">${e.name}</h3>
        <span class="text-xs font-medium px-2.5 py-1 rounded-full whitespace-nowrap ${badge}">${e.status}</span>
      </div>
      <div>
        <p class="text-sm text-gray-500">${e.society_name}</p>
        <p class="text-xs text-gray-400 mt-0.5">${e.start_date || ""} → ${e.end_date || ""}</p>
      </div>
      <div class="flex gap-2 mt-auto pt-2">
        <a class="flex-1 text-center bg-indigo-600 hover:bg-indigo-700 text-white text-sm font-medium py-2 rounded-lg transition"
           href="./ballot.html?id=${e.election_id}">Open Ballot</a>
        <a class="flex-1 text-center border border-gray-200 hover:bg-gray-50 text-gray-600 text-sm font-medium py-2 rounded-lg transition"
           href="./results.html?id=${e.election_id}">View Results</a>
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
        electionsListEl.innerHTML = `<p class="text-gray-400 col-span-3">No elections available.</p>`;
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
