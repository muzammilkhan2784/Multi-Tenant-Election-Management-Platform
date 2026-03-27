const API_BASE_URL = "http://localhost:3000/api";
const params = new URLSearchParams(window.location.search);
const electionId = params.get("id");

const officeResults = document.getElementById("office-results");
const initiativeResults = document.getElementById("initiative-results");

function groupBy(rows, key) {
  return rows.reduce((acc, row) => {
    const groupKey = row[key];
    if (!acc[groupKey]) acc[groupKey] = [];
    acc[groupKey].push(row);
    return acc;
  }, {});
}

async function loadResults() {
  const response = await fetch(`${API_BASE_URL}/elections/${electionId}/results`, {
    credentials: "include"
  });
  if (!response.ok) {
    throw new Error("Could not load results.");
  }
  const data = await response.json();

  const officeGroups = groupBy(data.offices, "office_id");
  officeResults.innerHTML = Object.values(officeGroups).map((rows) => `
    <article class="card">
      <h3>${rows[0].title}</h3>
      ${rows.map((r) => `<p>${r.name}: <strong>${r.votes}</strong></p>`).join("")}
    </article>
  `).join("");

  const initiativeGroups = groupBy(data.initiatives, "initiative_id");
  initiativeResults.innerHTML = Object.values(initiativeGroups).map((rows) => `
    <article class="card">
      <h3>${rows[0].title}</h3>
      ${rows.map((r) => `<p>${r.label}: <strong>${r.votes}</strong></p>`).join("")}
    </article>
  `).join("");
}

loadResults().catch((error) => {
  officeResults.innerHTML = `<p class="form-error">${error.message}</p>`;
});
