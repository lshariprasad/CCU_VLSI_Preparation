# 21 — GitHub Technical Portfolio

## 6T SRAM Circuit Simulation and Stability Study

**Repository:** https://github.com/lshariprasad/CCU_VLSI_Preparation  
**Author:** L S Hari Prasad · EEE undergraduate · SIMATS, Chennai, India

## Portfolio overview

![Conventional 6T SRAM cell](../../docs/assets/6t_sram_concept.png)

*Figure 1. Functional 6T bit-cell architecture.*

![SRAM macro and peripheral architecture](../../docs/assets/sram_array_periphery.png)

*Figure 2. Conceptual SRAM macro context.*

This portfolio documents a developing, evidence-focused study of a conventional 6T SRAM bit cell using LTspice and generic Level-1 MOSFET models. Its strength is the combination of circuit topology, explicit simulator artifacts and a candid validation audit. The existing files are educational baseline work; full-cell HSNM, RSNM and write-margin results are not yet validated.

## Structure and navigation

- `01_6T_SRAM/` — six-transistor transient sequence, baseline LTspice log/raw data and original waveform screenshot.
- `02_SRAM_SNM/` — experiments 2A–2E covering inverter VTC, behavioral complementary curves, mirrored inverter, hold-mode study and read-mode study.
- `03_SRAM_Optimization/` — reserved for future parameter sweeps; no fabricated optimization results.
- `04_Research_Documentation/` — methodology and technical validation audit.
- `05_References/` — verified reference list and BibTeX source.
- `06_Project_Reports/` — project report, research proposal, portfolio PDF and progress/change records.
- `scripts/` — data-analysis entry point, reproduction guidance and repository checks.
- `docs/assets/` — shared generated documentation assets.

## Experiment summaries

### Experiment 1 — Conventional 6T transient sequence

The original `.cir` deck contains two cross-coupled CMOS inverters, two WL-controlled access transistors, ideal write switches, precharge switches and bitline capacitances. Baseline parameters include VDD = 1.8 V, NMOS W/L = 2 µm/0.18 µm and PMOS W/L = 1 µm/0.18 µm. The original LTspice log records transient completion. The exact write flip, hold retention, precharge levels and read differential still require numerical waveform verification.

### Experiment 2A — CMOS inverter VTC

A single inverter is swept from 0 V to 1.8 V at 1 mV resolution. The exported data contains 1,801 samples. This supports a single-inverter transfer characteristic only.

### Experiment 2B — Behavioral curves

Behavioral logistic sources generate idealized complementary curves. The existing observations correctly scope this as a teaching example, not a physical SRAM butterfly.

### Experiment 2C — Transistor-level mirrored inverter

The `.cir` contains one CMOS inverter and a behavioral voltage source implementing a mirrored output. It is not a complete six-transistor SRAM cell. The legacy name “Actual SRAM Butterfly Curve” is therefore not accepted as proof of full-cell analysis.

### Experiment 2D — Hold study

![Butterfly and maximum-square method](../../docs/assets/snm_max_square_method.png)

*Figure 3. Schematic SNM geometry, not measured data.*

The DC sweep deck contains an isolated inverter VTC arrangement, while a separate transient deck contains the complete 6T cell with WL = 0 V and both bitlines at 1.8 V. The LTspice log records operating-point convergence. The full-cell HSNM is not established. The historical 0.6442 V estimate is only a mirrored single-inverter VTC estimate.

### Experiment 2E — Read study

The deck biases WL high and both bitlines high, but the Q node is directly driven by the swept voltage source. This is not accepted as a validated read-SNM testbench. No verified numerical RSNM is recorded.

## Existing evidence summary

| Artifact | Location | Status |
|---|---|---|
| Main 6T transient netlist/log/raw/PNG | `01_6T_SRAM/` | Present; actual operation levels require waveform validation |
| Single-inverter VTC data | Experiment 2A and 2D folders | Present; not cell SNM |
| Behavioral complementary curve outputs | Experiment 2B folder | Present; educational only |
| Single-inverter mirror outputs | Experiment 2C folder | Present; not full 6T cell butterfly |
| Hold transient deck/log/raw/PNG | Experiment 2D folder | Present; run logged, exact node data not validated here |
| Read-mode forced-node sweep/log/raw/PNG | Experiment 2E folder | Present; no accepted RSNM |
| Numerical full-cell HSNM/RSNM/WSNM | — | Not available / not validated |

## Reproducibility

```bash
git clone https://github.com/lshariprasad/CCU_VLSI_Preparation.git
cd CCU_VLSI_Preparation
python scripts/validate_repository.py
python scripts/check_links.py
python scripts/generate_all.py
```

Run the legacy transient simulation with LTspice on Windows (adjust executable path):

```powershell
& "$env:LOCALAPPDATA\Programs\ADI\LTspice\LTspice.exe" -b .\01_6T_SRAM\6T_SRAM_Write_Read_Hold.cir
```

No new simulation run is claimed by this portfolio update because neither LTspice nor ngspice was available in the build environment. The numerical SNM script requires reviewed full-cell CSV/TSV exports and explicit column mappings.

## Honest technical scope

All current MOS models are generic Level-1 educational models. There is no demonstrated foundry PDK, specific process node, silicon validation, PVT/Monte Carlo yield, statistical mismatch, extracted layout parasitics, sense amplifier or full SRAM macro. The repository deliberately preserves the distinction between historical single-inverter estimation and full-cell HSNM.

## Future work

1. Design and validate full-cell HSNM and RSNM methods.
2. Implement a separate writeability metric and testbench.
3. Verify and strengthen the numerical largest-square extraction with analytic fixtures.
4. Run transistor sizing and VDD sweeps with a simulator, and archive the raw evidence.
5. Add reviewed transistor-level schematics and plots derived from validated numerical exports.
6. Extend to process-aware models or alternative 7T/8T/10T cells only with proper models and references.

## Results status

The existing repository contains historical inverter VTC and behavioral-curve LTspice artifacts. Experiment 2C is a single inverter plus behavioral mirrored response. Experiment 2D includes a decoupled inverter VTC export of 1,801 data points and a separate 6T hold transient verification circuit. Experiment 2E's historical direct-Q sweep is not accepted as RSNM. The earlier 0.6442 V figure is a mirrored single-inverter VTC estimate only, not a validated full-cell HSNM.

Full-cell HSNM, RSNM, WSNM, sizing sweeps, and transient Q/QB/BL/BLB measured tables are NOT YET RUN or NOT YET VERIFIED.
