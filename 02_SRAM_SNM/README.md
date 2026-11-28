# SRAM Stability and VTC Experiments

This folder contains historical LTspice educational exercises and proposed full-cell stability testbenches. Existing binary and text artifacts remain at their original experiment paths. No cell-level HSNM/RSNM/WSNM result is reported until the method and data have been validated.

## Circuit and method illustrations

![Cross-coupled inverter latch](../docs/assets/cross_coupled_inverters.svg)

![Mode-specific HSNM RSNM and writeability conditions](../docs/assets/snm_testbench_modes.svg)

![Butterfly maximum-square method](../docs/assets/snm_max_square_method.svg)

All figures are conceptual explanations, not simulated results. The proposed testbenches remain NOT YET RUN.

## Experiment map

| Experiment | Actual scope | Evidence status |
|---|---|---|
| 2A — CMOS inverter VTC | One inverter DC sweep | Historical LTspice artifacts exist |
| 2B — complementary curves | Behavioral logistic sources | Illustration only, not transistor-level SRAM butterfly |
| 2C — inverter + mirror | One physical inverter plus behavioral reflected output | Not full-cell SRAM butterfly |
| 2D — hold | Decoupled inverter VTC plus separate full-cell transient deck | No validated full-cell HSNM |
| 2E — read | Historical coupled cell with Q directly forced by a voltage source | Not accepted as validated RSNM |
| HSNM | Paired physical inverter-half sweep with hold bias | NOT YET RUN |
| RSNM | Paired physical inverter-half sweep with read bias | NOT YET RUN |
| WSNM | Bitline writeability sweep scaffold | NOT YET RUN |

## Baseline parameters

The common educational baseline is VDD = 1.8 V, NMOS W/L = 2 µm / 0.18 µm, PMOS W/L = 1 µm / 0.18 µm, generic Level-1 MOSFET models, and nominal 27 °C as recorded in historical logs. Check each source deck before comparison; historical Experiment 2C has PMOS W = 4 µm.

## SNM analysis scripts

See Analysis_Scripts/README.md. The tools parse CSV/TSV and basic ASCII raw input, calculate left/right lobe margins after 45° rotation, and plot the source curves. Binary LTspice raw files must first be exported. The extraction code does not validate whether an input dataset came from a correctly biased full-cell testbench.

## Results status

- The historical 0.6442 V value is a mirrored single-inverter VTC estimate only, not full-cell HSNM.
- The historical 2D exported text file contains 1,801 data points from 0 to 1.8 V with 1 mV increments; it represents a decoupled inverter VTC.
- Full-cell HSNM, RSNM and WSNM remain NOT YET RUN.
- Main transient Q/QB/BL/BLB values remain NOT YET independently extracted.

## Reproduction

Install dependencies:

```bash
python -m pip install -r Analysis_Scripts/requirements.txt
```

Run parser/geometry tests and local checks:

```bash
bash Analysis_Scripts/run_all.sh
```

For future SPICE runs, use the commands in the HSNM/RSNM/WSNM READMEs. Preserve netlists, simulator logs, raw data, CSV exports and plots together.

## Model limitations

Generic Level-1 models are educational and lack predictive modern short-channel behavior, statistical mismatch/variability, PVT corners, realistic leakage and extracted layout parasitics. Do not claim foundry process or silicon validation.
