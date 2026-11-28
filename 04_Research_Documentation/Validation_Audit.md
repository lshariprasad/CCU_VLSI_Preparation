# Technical Validation Audit

**Audit date:** 28 November 2026  
**Repository:** lshariprasad/CCU_VLSI_Preparation  
**Branch:** portfolio-upgrade  
**Evidence reviewed:** initial GitHub tree, netlists, historical logs, observation text, exported 2D VTC text table and documented plot/raw artifact names. No new SPICE execution was available.

## Executive finding

The existing repository demonstrates a conventional 6T cell topology and several educational CMOS transfer-characteristic exercises. It does not establish a validated full-cell HSNM, RSNM, WSNM, or numerically verified transient read/write result. The historical 0.6442 V value is a mirrored single-inverter VTC estimate only and is not full-cell HSNM.

## Pass/fail audit

| Check | Result | Evidence / explanation |
|---|---|---|
| 6T transistor topology | PASS | Main netlist has two cross-coupled CMOS inverters and two NMOS access transistors. Pull-down NMOS devices connect storage nodes to ground, PMOS pull-ups connect to VDD, and access devices connect Q/QB to BL/BLB. |
| Transistor gate/drain/body mapping | PASS with naming clarification | M1/M3 are pull-down NMOS, M2/M4 pull-up PMOS, M5/M6 access NMOS; NMOS bodies are grounded and PMOS bodies tied to VDD. |
| Hold bias | PASS at boundary level | Historical hold-verification deck uses WL = 0 V, BL = BLB = 1.8 V, VDD = 1.8 V. The log reports operating-point convergence but does not prove exact retained node values. |
| 2D DC sweep is full-cell HSNM | FAIL | Historical 2D VTC deck is a decoupled inverter arrangement with a swept source on the inverter input; it is not the full cross-coupled six-device cell characteristic. |
| 2E sweep is valid RSNM | FAIL | Historical 2E deck directly forces node Q using an ideal voltage source while feedback remains coupled. It constrains a storage node and does not independently measure both inverter half-cell transfer curves in common coordinates. |
| 2C is actual full-cell butterfly | FAIL | Its netlist contains one CMOS inverter and a behavioral mirror source (1.8 − V(OUT)); no six-device latch. The PMOS width in that deck is 4 µm. |
| 2B behavioral curve scope | PASS as illustration only | Logistic behavioral sources demonstrate complementary curves, not a transistor-level SRAM cell or SNM testbench. |
| Maximum-square implementation | PARTIALLY IMPLEMENTED | A 45° rotated VTC-gap routine and analytic synthetic geometry test are present. It can calculate geometric margins from supplied curves; it does not prove circuit bias, topology or coordinate correctness. |
| Both butterfly lobes evaluated | PASS in script | Script evaluates u<0 and u>0 peaks separately and returns the smaller margin. It must only be used after source curves are validated. |
| Transient write/read behavior | NOT YET VERIFIED | Historical log records transient execution and UIC/skip-op-point behavior but does not contain Q/QB/BL/BLB values. Binary raw data must be exported and measured. |
| Device model declarations | PASS with limitations | Generic Level-1 NMOS/PMOS models are explicitly declared; historical logs warn that device width/length is shorter/narrower than recommended for Level-1 MOSFETs. |
| W/L consistency | PASS with per-experiment exception | Common cell decks use NMOS 2 µm/0.18 µm and PMOS 1 µm/0.18 µm. Experiment 2C has PMOS W = 4 µm. |
| Temperature | PASS as historical metadata | Historical LTspice logs report nominal 27 °C. Proposed decks specify .temp 27. |
| β and γ strength ratios | NOT QUANTIFIED | Width ratios alone are not drive-strength ratios; derive from device current at declared bias. No characterization sweep is yet run. |
| 0.6442 V caveat | PASS, preserved | The number remains a mirrored single-inverter VTC estimate, never described as validated full-cell HSNM. |

## Data evidence

The historical 2D exported text file contains one header plus 1,801 numeric samples over 0–1.8 V at 1 mV step. It records a single inverter-like falling VTC response. It is not a full-cell butterfly dataset.

Historical log files identify LTspice 26.0.1 on Windows and 27 °C. Solver convergence is not proof of correct logic-level operation. Main transient raw data and plot screenshots remain historical artifacts; exact numeric Q/QB/BL/BLB values at specified times are not available in this audit.

## Corrective actions in this branch

- Re-labelled 2B as a behavioral illustration only.
- Re-labelled 2C as one physical inverter plus a behavioral mirrored response.
- Added paired HSNM/RSNM physical inverter-half DC sweep scaffolds with independent input sources and explicit hold/read bias.
- Added a WSNM bitline sweep scaffold and separate metric definition.
- Added CSV/TSV and basic ASCII real raw parser, 45° rotated VTC-gap calculator, plot utility and synthetic geometry tests.
- Updated 6T observation notes to avoid unsupported claims about successful write, hold, precharge and read operation.
- Preserved the 0.6442 V single-inverter estimate caveat.

## Remaining limitations

1. The proposed SPICE benches have NOT YET RUN; check simulator syntax and confirm intended cell/testbench topology before interpreting output.
2. The paired half-cell DC characterization must be simulator-tested and its common-coordinate mapping independently checked.
3. Main binary LTspice raw files must be exported to CSV/TSV to produce exact transient measurements.
4. No validated full-cell HSNM, RSNM, WSNM or optimized β/γ metric exists yet.
5. Generic Level-1 models are not foundry-calibrated and omit predictive modern short-channel effects, mismatch, statistical variability, PVT corners, leakage detail and layout parasitics.
6. No process node, silicon measurement, extracted layout or fabricated macro is claimed.

## Commands

ngspice batch mode (once installed):

```bash
ngspice -b -o run.log -r run.raw circuit.cir
```

LTspice batch mode on Windows (adapt path):

```powershell
& "$env:LOCALAPPDATA\Programs\ADI\LTspice\LTspice.exe" -b .\circuit.cir
```

Analysis unit tests:

```bash
python -m unittest discover -s 02_SRAM_SNM/Analysis_Scripts -p "test_*.py" -v
```
