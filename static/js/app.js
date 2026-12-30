const $ = id => document.getElementById(id);
// Example picker, clear button and character counter
const box = $("description");
if (box) {
  const count = () => $("count").textContent = box.value.length + " / 2000 characters";
  box.addEventListener("input", count);
  $("example").onchange = e => { if (e.target.value) box.value = e.target.value; count(); };
  $("clear").onclick = () => { box.value = ""; $("example").value = ""; count(); box.focus(); };
  count();
}
// Delete confirmation and loading spinner
document.addEventListener("submit", e => {
  const msg = e.target.dataset.confirm;
  if (msg && !confirm(msg)) return e.preventDefault();
  if (e.target.id === "analyze" || e.target.classList.contains("sample")) $("loader").hidden = false;
});
window.addEventListener("pageshow", () => $("loader").hidden = true);
// Toasts disappear after 4 seconds
setTimeout(() => document.querySelectorAll(".toast").forEach(t => t.remove()), 4000);
// Charts: data comes from the database through data-* attributes
const colors = {Phishing: "#22d3ee", Malware: "#a78bfa", "Unauthorized Access": "#fbbf24", Uncertain: "#8fa3c4"};
document.querySelectorAll("canvas[data-type]").forEach(c => {
  if (!window.Chart) return c.replaceWith("Chart library could not load. Check your internet connection.");
  Chart.defaults.color = "#8fa3c4";
  const type = c.dataset.type, labels = JSON.parse(c.dataset.labels);
  const fill = type === "line" ? "#22d3ee" : labels.map(l => colors[l]);
  new Chart(c, {type, data: {labels, datasets: [{label: "Incidents", data: JSON.parse(c.dataset.values),
    backgroundColor: fill, borderColor: type === "line" ? fill : "#08101f"}]},
    options: {plugins: {legend: {display: type === "pie" || type === "doughnut"}},
      scales: type === "bar" || type === "line" ? {y: {beginAtZero: true, ticks: {precision: 0}}} : {}}});
});
