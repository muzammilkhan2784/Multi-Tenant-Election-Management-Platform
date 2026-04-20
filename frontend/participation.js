import { renderNavbar, renderFooter, loadNavbarUser, showAlert } from "./components.js";

const API = "/api";

renderNavbar({ title: "Voter Participation", showBack: true, showUser: true });
renderFooter();

const listEl = document.getElementById("participation-list");

async function load() {
  const user = await loadNavbarUser();
  if (!user) return;
  if (!["officer", "admin"].includes(user.role)) {
    window.location.href = "./dashboard.html";
    return;
  }

  try {
    const res = await fetch(`${API}/elections/participation`, { credentials: "include" });
    if (!res.ok) {
      const body = await res.json().catch(() => ({}));
      throw new Error(body.message || `Error ${res.status}`);
    }
    const elections = await res.json();

    if (!elections.length) {
      listEl.innerHTML = `<p class="text-gray-400 text-sm">No active elections in your society.</p>`;
      return;
    }

    listEl.innerHTML = elections.map((e) => {
      const pct = e.total_eligible > 0
        ? Math.round((e.voted_count / e.total_eligible) * 100)
        : 0;
      return `
        <div class="bg-white rounded-xl border border-gray-100 shadow-sm p-6">
          <div class="flex items-start justify-between gap-4 mb-4">
            <div>
              <h3 class="font-semibold text-gray-800">${e.name}</h3>
              <p class="text-xs text-gray-400 mt-0.5">${e.start_date || ""} &rarr; ${e.end_date || ""}</p>
            </div>
            <span class="text-2xl font-bold text-indigo-600 whitespace-nowrap">${pct}%</span>
          </div>

          <!-- Progress bar -->
          <div class="w-full bg-gray-100 rounded-full h-3 mb-2">
            <div class="bg-indigo-500 h-3 rounded-full transition-all" style="width: ${pct}%"></div>
          </div>

          <p class="text-sm text-gray-500">
            <span class="font-medium text-gray-700">${e.voted_count}</span> of
            <span class="font-medium text-gray-700">${e.total_eligible}</span> eligible members have voted
          </p>
        </div>
      `;
    }).join("");
  } catch (err) {
    showAlert(err.message, "error");
    listEl.innerHTML = `<p class="text-red-500 text-sm">${err.message}</p>`;
  }
}

load();
