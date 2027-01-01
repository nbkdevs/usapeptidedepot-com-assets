# Lab Solution Molarity & Dilution Calculator (lab-molarity-calc)

Analytical chemistry utility for in-vitro laboratory solution preparation. Compute mass-to-volume stock concentration (mg/mL, µg/mL, µg/µL), molarity (mM, µM, nM), serial dilution volumes (C1*V1 = C2*V2), and theoretical amino acid sequence molecular weight (Da) plus Kyte-Doolittle hydropathy.

Available as a Go module, npm package, and Python package.

> **Disclaimer:** For laboratory research use only. Not medical advice.

## Capabilities

- **Stock Concentration:** Convert lyophilized vial mass (mg) and solvent volume (mL) to mg/mL, µg/mL, and µg/µL.
- **Molarity:** Calculate mM, µM, and nM from mass, volume, and molecular weight (Da / g/mol).
- **Serial Dilution (C1V1 = C2V2):** Determine exact stock volume and diluent volume for target assay concentrations.
- **Sequence Molecular Weight:** Estimate average molecular weight (Da), residue count, net charge at pH 7.4, and mean hydropathy from single-letter amino acid sequences.

## Quick Start

- Go: `go get github.com/nbkdevs/lab-molarity-calc@v1.0.0`
- npm: `npm install lab-molarity-calc`
- PyPI: `pip install lab-molarity-calc`

## Reference

- Reference catalog: [research peptides USA](https://www.usapeptidedepot.com/)

## License

MIT — see [LICENSE](LICENSE).
