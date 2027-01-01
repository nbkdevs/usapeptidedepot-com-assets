package molarity

import (
	"math"
	"testing"
)

func TestCalcMolarity(t *testing.T) {
	res, err := CalcMolarity(10, 2, 1000)
	if err != nil {
		t.Fatalf("unexpected error: %v", err)
	}
	if math.Abs(res.Concentration.MgPerMl-5.0) > 1e-4 || math.Abs(res.Millimolar-5.0) > 1e-4 {
		t.Fatalf("unexpected result: %+v", res)
	}
}

func TestCalcDilution(t *testing.T) {
	res, err := CalcDilution(10, 2, 500)
	if err != nil || res.StockVolume != 100 || res.DiluentVolume != 400 {
		t.Fatalf("unexpected dilution: %+v %v", res, err)
	}
}

func TestAnalyzeSequence(t *testing.T) {
	res, err := AnalyzeSequence("GHK")
	if err != nil || res.Length != 3 || res.MolecularWeight < 339 || res.MolecularWeight > 342 {
		t.Fatalf("unexpected GHK result: %+v %v", res, err)
	}
}
