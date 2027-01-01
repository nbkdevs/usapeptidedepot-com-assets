// Package molarity provides analytical chemistry calculations for in-vitro
// laboratory stock solution preparation, molarity, serial dilution, and amino
// acid sequence molecular weight estimation.
//
// For laboratory research use only. Not medical advice.
package molarity

import (
	"errors"
	"math"
	"strings"
)

type ConcentrationResult struct {
	MgPerMl float64 `json:"mg_per_ml"`
	UgPerMl float64 `json:"ug_per_ml"`
	UgPerUl float64 `json:"ug_per_ul"`
}

type MolarityResult struct {
	Concentration ConcentrationResult `json:"concentration"`
	Millimolar    float64             `json:"mm"`
	Micromolar    float64             `json:"um"`
	Nanomolar     float64             `json:"nm"`
}

type DilutionResult struct {
	StockVolume   float64 `json:"stock_volume"`
	DiluentVolume float64 `json:"diluent_volume"`
	DilutionRatio float64 `json:"dilution_ratio"`
}

type SequenceResult struct {
	Sequence        string  `json:"sequence"`
	Length          int     `json:"length"`
	MolecularWeight float64 `json:"molecular_weight_da"`
	NetChargePH74   float64 `json:"net_charge_ph74"`
	MeanHydropathy  float64 `json:"mean_hydropathy"`
	SolubilityClass string  `json:"solubility_class"`
}

var residueMass = map[rune]float64{
	'A': 71.0788, 'R': 156.1875, 'N': 114.1038, 'D': 115.0886, 'C': 103.1388,
	'E': 129.1155, 'Q': 128.1307, 'G': 57.0519, 'H': 137.1411, 'I': 113.1594,
	'L': 113.1594, 'K': 128.1741, 'M': 131.1926, 'F': 147.1766, 'P': 97.1167,
	'S': 87.0782, 'T': 101.1051, 'W': 186.2132, 'Y': 163.1760, 'V': 99.1326,
}

var kyteDoolittle = map[rune]float64{
	'A': 1.8, 'R': -4.5, 'N': -3.5, 'D': -3.5, 'C': 2.5,
	'E': -3.5, 'Q': -3.5, 'G': -0.4, 'H': -3.2, 'I': 4.5,
	'L': 3.8, 'K': -3.9, 'M': 1.9, 'F': 2.8, 'P': -1.6,
	'S': -0.8, 'T': -0.7, 'W': -0.9, 'Y': -1.3, 'V': 4.2,
}

func round4(v float64) float64 { return math.Round(v*10000) / 10000 }

func CalcConcentration(massMg, volumeMl float64) (ConcentrationResult, error) {
	if massMg <= 0 || volumeMl <= 0 {
		return ConcentrationResult{}, errors.New("massMg and volumeMl must be positive")
	}
	mgPerMl := massMg / volumeMl
	return ConcentrationResult{MgPerMl: round4(mgPerMl), UgPerMl: round4(mgPerMl * 1000.0), UgPerUl: round4(mgPerMl)}, nil
}

func CalcMolarity(massMg, volumeMl, mwDa float64) (MolarityResult, error) {
	if mwDa <= 0 {
		return MolarityResult{}, errors.New("mwDa must be positive")
	}
	conc, err := CalcConcentration(massMg, volumeMl)
	if err != nil {
		return MolarityResult{}, err
	}
	mM := (massMg / volumeMl) / mwDa * 1000.0
	return MolarityResult{Concentration: conc, Millimolar: round4(mM), Micromolar: round4(mM * 1000.0), Nanomolar: round4(mM * 1000000.0)}, nil
}

func CalcDilution(stockConc, targetConc, finalVolume float64) (DilutionResult, error) {
	if stockConc <= 0 || targetConc <= 0 || finalVolume <= 0 {
		return DilutionResult{}, errors.New("all values must be positive")
	}
	if targetConc > stockConc {
		return DilutionResult{}, errors.New("targetConc cannot exceed stockConc")
	}
	v1 := (targetConc * finalVolume) / stockConc
	return DilutionResult{StockVolume: round4(v1), DiluentVolume: round4(finalVolume - v1), DilutionRatio: round4(stockConc / targetConc)}, nil
}

func AnalyzeSequence(seq string) (SequenceResult, error) {
	clean := strings.ToUpper(strings.TrimSpace(seq))
	if len(clean) == 0 {
		return SequenceResult{}, errors.New("sequence cannot be empty")
	}
	mw := 18.01528
	hydro := 0.0
	charge := 0.0
	for _, r := range clean {
		m, ok := residueMass[r]
		if !ok {
			return SequenceResult{}, errors.New("invalid amino acid code: " + string(r))
		}
		mw += m
		hydro += kyteDoolittle[r]
		switch r {
		case 'K', 'R':
			charge += 1.0
		case 'H':
			charge += 0.1
		case 'D', 'E':
			charge -= 1.0
		}
	}
	meanHydro := hydro / float64(len(clean))
	sol := "aqueous-friendly"
	if meanHydro > 0.5 {
		sol = "hydrophobic (organic co-solvent recommended)"
	} else if charge > 0.5 {
		sol = "basic (dilute acetic acid or water)"
	} else if charge < -0.5 {
		sol = "acidic (basic buffer or dilute NH4OH)"
	}
	return SequenceResult{
		Sequence: clean, Length: len(clean), MolecularWeight: round4(mw),
		NetChargePH74: round4(charge), MeanHydropathy: round4(meanHydro), SolubilityClass: sol,
	}, nil
}
