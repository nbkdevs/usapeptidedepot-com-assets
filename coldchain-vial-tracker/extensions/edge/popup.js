import { evaluateLog } from "./core.js";
const out = document.getElementById("out");
function run() {
  try {
    const band = document.getElementById("band").value;
    const readings = document.getElementById("rows").value.trim().split(/\r?\n/).filter(Boolean).map((l) => { const [t, h] = l.split(",").map(Number); return { tempC: t, hours: h }; });
    const r = evaluateLog(band, readings);
    out.textContent = "";
    for (const line of [
      "Status: " + r.status,
      "Total Logged: " + r.totalHours + " h",
      "Excursions: " + r.excursionCount + " (" + r.excursionHours + " h)",
      "Est. Remaining Window: " + r.estRemainingDays + " days",
    ]) {
      const div = document.createElement("div");
      div.textContent = line;
      out.appendChild(div);
    }
  } catch (e) { out.textContent = e.message; }
}
document.getElementById("eval").addEventListener("click", run);
run();
