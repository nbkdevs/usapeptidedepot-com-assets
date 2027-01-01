RESIDUE_MASS = {
    "A": 71.0788, "R": 156.1875, "N": 114.1038, "D": 115.0886, "C": 103.1388,
    "E": 129.1155, "Q": 128.1307, "G": 57.0519, "H": 137.1411, "I": 113.1594,
    "L": 113.1594, "K": 128.1741, "M": 131.1926, "F": 147.1766, "P": 97.1167,
    "S": 87.0782, "T": 101.1051, "W": 186.2132, "Y": 163.1760, "V": 99.1326,
}
HYDROPATHY = {
    "A": 1.8, "R": -4.5, "N": -3.5, "D": -3.5, "C": 2.5,
    "E": -3.5, "Q": -3.5, "G": -0.4, "H": -3.2, "I": 4.5,
    "L": 3.8, "K": -3.9, "M": 1.9, "F": 2.8, "P": -1.6,
    "S": -0.8, "T": -0.7, "W": -0.9, "Y": -1.3, "V": 4.2,
}

def calc_concentration(mass_mg: float, volume_ml: float) -> dict:
    if mass_mg <= 0 or volume_ml <= 0:
        raise ValueError("mass_mg and volume_ml must be positive")
    mg_ml = mass_mg / volume_ml
    return {"mg_per_ml": round(mg_ml, 4), "ug_per_ml": round(mg_ml * 1000.0, 4), "ug_per_ul": round(mg_ml, 4)}

def calc_molarity(mass_mg: float, volume_ml: float, mw_da: float) -> dict:
    if mw_da <= 0:
        raise ValueError("mw_da must be positive")
    conc = calc_concentration(mass_mg, volume_ml)
    mm = ((mass_mg / volume_ml) / mw_da) * 1000.0
    return {"concentration": conc, "mm": round(mm, 4), "um": round(mm * 1000.0, 4), "nm": round(mm * 1e6, 4)}

def calc_dilution(stock_conc: float, target_conc: float, final_volume: float) -> dict:
    if stock_conc <= 0 or target_conc <= 0 or final_volume <= 0:
        raise ValueError("All dilution parameters must be positive")
    if target_conc > stock_conc:
        raise ValueError("target_conc cannot exceed stock_conc")
    v1 = (target_conc * final_volume) / stock_conc
    return {"stock_volume": round(v1, 4), "diluent_volume": round(final_volume - v1, 4), "dilution_ratio": round(stock_conc / target_conc, 4)}

def analyze_sequence(seq: str) -> dict:
    clean = (seq or "").strip().upper()
    if not clean:
        raise ValueError("Sequence cannot be empty")
    mw, hydro, charge = 18.01528, 0.0, 0.0
    for ch in clean:
        if ch not in RESIDUE_MASS:
            raise ValueError(f"Unknown amino acid residue: {ch}")
        mw += RESIDUE_MASS[ch]
        hydro += HYDROPATHY[ch]
        if ch in ("K", "R"): charge += 1.0
        elif ch == "H": charge += 0.1
        elif ch in ("D", "E"): charge -= 1.0
    mean_hydro = hydro / len(clean)
    sol = "aqueous-friendly"
    if mean_hydro > 0.5: sol = "hydrophobic (organic co-solvent recommended)"
    elif charge > 0.5: sol = "basic (dilute acetic acid or water)"
    elif charge < -0.5: sol = "acidic (basic buffer or dilute NH4OH)"
    return {"sequence": clean, "length": len(clean), "molecular_weight_da": round(mw, 4), "net_charge_ph74": round(charge, 4), "mean_hydropathy": round(mean_hydro, 4), "solubility_class": sol}
