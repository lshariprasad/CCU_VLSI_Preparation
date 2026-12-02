# 6T SRAM Design and Stability Analysis — LTspice / CMOS

[![Simulator](https://img.shields.io/badge/simulator-LTspice-blue)](https://www.analog.com/ltspice) [![Model](https://img.shields.io/badge/MOSFET-generic%20Level--1-lightgrey)](#limitations) [![New SNM results](https://img.shields.io/badge/new%20SNM%20results-NOT%20YET%20RUN-orange)](#results-status)

[![ngspice CI](https://github.com/lshariprasad/CCU_VLSI_Preparation/actions/workflows/run-sram-simulations.yml/badge.svg?branch=main)](https://github.com/lshariprasad/CCU_VLSI_Preparation/actions/workflows/run-sram-simulations.yml?query=branch%3Amain) [![Results validation](https://github.com/lshariprasad/CCU_VLSI_Preparation/actions/workflows/validate-results-summary.yml/badge.svg?branch=main)](https://github.com/lshariprasad/CCU_VLSI_Preparation/actions/workflows/validate-results-summary.yml?query=branch%3Amain) [![Portfolio build](https://github.com/lshariprasad/CCU_VLSI_Preparation/actions/workflows/build-portfolio.yml/badge.svg?branch=portfolio-upgrade)](https://github.com/lshariprasad/CCU_VLSI_Preparation/actions/workflows/build-portfolio.yml?query=branch%3Aportfolio-upgrade)

Educational VLSI portfolio examining a conventional six-transistor SRAM cell, CMOS inverter transfer characteristics and static stability methodology. Existing historical LTspice experiments are retained; new benches and analysis scripts are added with unambiguous evidence status.

> **Integrity note:** the historical **0.6442 V** quantity is a mirrored single-inverter VTC estimate only. It is **not** validated full-cell 6T SRAM HSNM. No full-cell HSNM, RSNM or WSNM result is claimed.

## Objectives

1. Understand the transistor-level operation of a conventional 6T SRAM bitcell.
2. Study inverter VTCs and butterfly construction.
3. Develop correctly biased full-cell hold/read/write testbenches.
4. Build reproducible data parsing, analysis and plotting tools.
5. Separate existing simulation evidence, theoretical estimates and proposed work.

## Technical background

A conventional 6T SRAM bitcell contains two cross-coupled CMOS inverters and two NMOS access devices. The inverters store complementary values at Q and QB; the access devices connect them to BL and BLB when WL is asserted. Static Noise Margin (SNM) is geometrically represented by the side length of the largest square embedded in each valid lobe of the butterfly. Both lobes are evaluated and the smaller margin is reported.

## Tools and baseline parameters

| Parameter | Baseline evidence |
|---|---|
| Simulator | LTspice 26.0.1 (historical logs) |
| Temperature | 27 °C (historical logs) |
| Supply | 1.8 V in the main cell and several VTC exercises |
| NMOS W/L | 2 µm / 0.18 µm in common cell experiments |
| PMOS W/L | 1 µm / 0.18 µm in common cell experiments |
| NMOS model | Generic Level-1, VTO = 0.45 V, KP = 200 µA/V², LAMBDA = 0.02 |
| PMOS model | Generic Level-1, VTO = −0.45 V, KP = 100 µA/V², LAMBDA = 0.02 |
| New SPICE simulations in this environment | NOT YET RUN: no ngspice/LTspice executable available |

Check individual netlists: historical Experiment 2C uses a 4 µm PMOS width, not the common 1 µm baseline.

## Circuit diagrams

![Conceptual 6T SRAM cell](docs/assets/6t_sram_concept.svg)

*Figure 1. Conceptual 6T bitcell; explanatory diagram, not a foundry schematic or layout.*

![SRAM array/periphery](docs/assets/sram_array_periphery.svg)

*Figure 2. Conceptual SRAM array and peripheral circuitry.*

![Stability test modes](docs/assets/snm_testbench_modes.svg)

*Figure 3. Conceptual hold/read/write bias conditions; new testbenches remain unrun.*

## Experiment map and evidence

| Experiment | Scope | Status |
|---|---|---|
| [01 — 6T transient](01_6T_SRAM/README.md) | Write/hold/precharge/read timing | Historical netlist/log/raw/PNG exist; node behavior not independently verified |
| [2A — inverter VTC](02_SRAM_SNM/Experiment%202A%20DC%20Analysis%20of%20CMOS%20Inverter%20Voltage%20Transfer%20Characteristics%20%28VTC%29%20Using%20LTspice/README.md) | One inverter DC sweep | Historical artifacts exist |
| [2B — behavioural curves](02_SRAM_SNM/Experiment%202B%20%E2%80%94%20SRAM%20Butterfly%20Curve%20Generation/README.md) | Logistic behavioral sources | Illustration only, not transistor-level butterfly |
| [2C — inverter mirror](02_SRAM_SNM/Experiment%202C%20-%20Actual%20SRAM%20Butterfly%20Curve/README.md) | One inverter plus behavioral mirror | Not a complete SRAM butterfly |
| [2D — hold](02_SRAM_SNM/Experiment%202D%20Hold%20Static%20Noise%20Margin%20%28SNM%29%20Analysis%20of%20a%206T%20SRAM%20Cell%20Using%20LTspice/README.md) | Decoupled inverter VTC and separate 6T hold transient | No validated full-cell HSNM |
| [2E — read](02_SRAM_SNM/Experiment%202E%20%E2%80%94%20Read%20Static%20Noise%20Margin%20%28RSNM%29%20Analysis%20of%20a%206T%20SRAM%20Cell%20Using%20LTspice/README.md) | Historical forced-Q sweep | Not accepted as validated RSNM |
| [HSNM](02_SRAM_SNM/HSNM/README.md) | Paired full-cell inverter-half sweeps | NOT YET RUN |
| [RSNM](02_SRAM_SNM/RSNM/README.md) | Paired read-bias inverter-half sweeps | NOT YET RUN |
| [WSNM](02_SRAM_SNM/WSNM/README.md) | Bitline writeability sweep | NOT YET RUN |

## Results status

| Result | Status | Evidence |
|---|---|---|
| CMOS inverter VTC | Historical LTspice result | Experiment 2A netlist/log/raw/PNG |
| Decoupled inverter VTC | Historical result; 1,801 exported points | Experiment 2D `04_Hold_SNM_VTC.txt` |
| 0.6442 V | Mirrored single-inverter VTC estimate only | Historical 2D observations |
| Full-cell HSNM | NOT YET RUN / NOT VALIDATED | Proposed decks under `02_SRAM_SNM/HSNM/` |
| Full-cell RSNM | NOT YET RUN / NOT VALIDATED | Proposed decks under `02_SRAM_SNM/RSNM/` |
| WSNM | NOT YET RUN | Proposed deck under `02_SRAM_SNM/WSNM/` |
| Main transient Q/QB/BL/BLB measured table | NOT YET EXTRACTED | Historical binary raw must be decoded/exported |
| Sizing / VDD optimization | NOT YET RUN | `03_SRAM_Optimization/` |

## Reproduction

Install Python dependencies and execute local checks:

```bash
python -m pip install -r 02_SRAM_SNM/Analysis_Scripts/requirements.txt
bash 02_SRAM_SNM/Analysis_Scripts/run_all.sh
```

The parser accepts CSV/TSV and basic ASCII real raw data. Binary LTspice raw should first be exported from the simulator.

ngspice batch command, when installed:

```bash
ngspice -b -o run.log -r run.raw path/to/circuit.cir
```

LTspice batch command on Windows (adapt executable location):

```powershell
& "$env:LOCALAPPDATA\Programs\ADI\LTspice\LTspice.exe" -b .\path\to\circuit.cir
```

## Limitations

- Generic Level-1 MOSFET models are educational, not a foundry PDK.
- They do not provide predictive modern short-channel behavior, accurate leakage, statistical mismatch/variability, PVT corners, or layout/interconnect parasitics.
- No silicon measurement, extracted layout, full SRAM macro or sense-amplifier validation is claimed.
- Solver convergence logs do not prove correct functional behavior.
- The 0.6442 V quantity is not validated full-cell HSNM.
- New full-cell HSNM, RSNM, WSNM and sizing-sweep results remain NOT YET RUN.

## Future work

1. Execute and validate full-cell hold/read/write testbenches.
2. Export paired transfer curves and independently review the rotated SNM extraction.
3. Export the main transient raw data to produce measured Q/QB/BL/BLB values.
4. Run controlled transistor-sizing and VDD sweeps only after testbench validation.
5. Use predictive compact models/PDKs only when legitimately available.

## References

- E. Seevinck, F. J. List and J. Lohstroh, “Static-noise margin analysis of MOS SRAM cells,” *IEEE Journal of Solid-State Circuits*, 1987. DOI: [10.1109/JSSC.1987.1052809](https://doi.org/10.1109/JSSC.1987.1052809).
- Additional sources: [verified references](05_References/references.md) and [BibTeX](05_References/references.bib).

## Repository structure

```text
01_6T_SRAM/              Main 6T transient study and circuit diagrams
02_SRAM_SNM/             VTC, butterfly, HSNM, RSNM and WSNM
  Analysis_Scripts/      Export parser, rotated SNM, plotting, tests
  HSNM/                  Hold-mode full-cell bench scaffolds
  RSNM/                  Read-mode full-cell bench scaffolds
  WSNM/                  Bitline writeability scaffold
03_SRAM_Optimization/   Planned sizing and VDD sweeps
04_Research_Documentation/ Validation audit and methodology
05_References/           Verified DOI/official reference register
06_Project_Reports/      Three PDFs and source documents
scripts/                 Repository and link validation
windows/                 Windows PowerShell and Git Bash helpers
```


## Machine-readable results contract

[`results_summary.json`](results_summary.json) is the single machine-readable source for HSNM, RSNM, WSNM and write/read-trip metrics. Unvalidated values remain JSON `null` and are checked by the dedicated results-summary CI workflow. The historical 0.6442 V mirrored single-inverter VTC estimate is kept separately in `historical_reference`; it is not a full-cell SRAM stability metric. The ngspice run recorded in the JSON is a solver smoke test only, not functional write, hold, read or SNM validation.
