// Laboratory cold-chain storage excursion analyzer.
// For laboratory research use only. Not medical advice.
export const BANDS = {
  lyophilized_freezer: { label: "Lyophilized Freezer (-25 to -15 °C)", min: -25, max: -15, baseDays: 365 },
  refrigerated_stock:  { label: "Refrigerated Stock (2 to 8 °C)", min: 2, max: 8, baseDays: 30 },
  ambient_transit:     { label: "Ambient Transit (15 to 25 °C)", min: 15, max: 25, baseDays: 7 },
};
export function evaluateLog(band, readings) {
  const cfg = BANDS[band];
  if (!cfg) throw new Error("Unknown storage band: " + band);
  let totalHours = 0, excursionHours = 0, excursionCount = 0;
  for (const r of readings) {
    const t = Number(r.tempC), h = Math.max(0, Number(r.hours));
    totalHours += h;
    if (t < cfg.min || t > cfg.max) { excursionHours += h; excursionCount += 1; }
  }
  const status = excursionCount === 0 ? "OK" : excursionHours <= 4 ? "WATCH" : "EXCURSION";
  const penalty = Math.round(excursionHours * (band === "refrigerated_stock" ? 2 : 5));
  return { band, label: cfg.label, totalHours: Math.round(totalHours * 100) / 100, excursionHours: Math.round(excursionHours * 100) / 100, excursionCount, status, estRemainingDays: Math.max(0, cfg.baseDays - penalty) };
}
