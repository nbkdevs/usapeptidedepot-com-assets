// Analytical chemistry molarity, serial dilution, and sequence MW utilities.
// For laboratory research use only. Not medical advice.
const RESIDUE_MASS = {
  A: 71.0788, R: 156.1875, N: 114.1038, D: 115.0886, C: 103.1388,
  E: 129.1155, Q: 128.1307, G: 57.0519, H: 137.1411, I: 113.1594,
  L: 113.1594, K: 128.1741, M: 131.1926, F: 147.1766, P: 97.1167,
  S: 87.0782, T: 101.1051, W: 186.2132, Y: 163.1760, V: 99.1326,
};
const HYDROPATHY = {
  A: 1.8, R: -4.5, N: -3.5, D: -3.5, C: 2.5,
  E: -3.5, Q: -3.5, G: -0.4, H: -3.2, I: 4.5,
  L: 3.8, K: -3.9, M: 1.9, F: 2.8, P: -1.6,
  S: -0.8, T: -0.7, W: -0.9, Y: -1.3, V: 4.2,
};
const r4 = (n) => Math.round(n * 10000) / 10000;

export function calcConcentration(massMg, volumeMl) {
  if (!(massMg > 0) || !(volumeMl > 0)) throw new RangeError("massMg and volumeMl must be positive numbers");
  const mgPerMl = massMg / volumeMl;
  return { mgPerMl: r4(mgPerMl), ugPerMl: r4(mgPerMl * 1000), ugPerUl: r4(mgPerMl) };
}

export function calcMolarity(massMg, volumeMl, mwDa) {
  if (!(mwDa > 0)) throw new RangeError("mwDa must be a positive number");
  const concentration = calcConcentration(massMg, volumeMl);
  const mm = ((massMg / volumeMl) / mwDa) * 1000;
  return { concentration, mm: r4(mm), um: r4(mm * 1000), nm: r4(mm * 1e6) };
}

export function calcDilution(stockConc, targetConc, finalVolume) {
  if (!(stockConc > 0) || !(targetConc > 0) || !(finalVolume > 0)) throw new RangeError("All dilution parameters must be positive");
  if (targetConc > stockConc) throw new RangeError("targetConc cannot exceed stockConc");
  const stockVolume = (targetConc * finalVolume) / stockConc;
  return { stockVolume: r4(stockVolume), diluentVolume: r4(finalVolume - stockVolume), dilutionRatio: r4(stockConc / targetConc) };
}

export function analyzeSequence(seq) {
  const clean = String(seq || "").trim().toUpperCase();
  if (!clean) throw new Error("Sequence cannot be empty");
  let mw = 18.01528, hydro = 0, charge = 0;
  for (const ch of clean) {
    if (!(ch in RESIDUE_MASS)) throw new Error("Unknown amino acid residue: " + ch);
    mw += RESIDUE_MASS[ch];
    hydro += HYDROPATHY[ch];
    if (ch === "K" || ch === "R") charge += 1;
    else if (ch === "H") charge += 0.1;
    else if (ch === "D" || ch === "E") charge -= 1;
  }
  const meanHydropathy = hydro / clean.length;
  let solubilityClass = "aqueous-friendly";
  if (meanHydropathy > 0.5) solubilityClass = "hydrophobic (organic co-solvent recommended)";
  else if (charge > 0.5) solubilityClass = "basic (dilute acetic acid or water)";
  else if (charge < -0.5) solubilityClass = "acidic (basic buffer or dilute NH4OH)";
  return { sequence: clean, length: clean.length, molecularWeightDa: r4(mw), netChargePH74: r4(charge), meanHydropathy: r4(meanHydropathy), solubilityClass };
}
