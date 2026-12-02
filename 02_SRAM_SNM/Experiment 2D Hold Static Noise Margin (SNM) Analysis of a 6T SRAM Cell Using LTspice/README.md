# Experiment 2D — Hold-mode study

**Status: decoupled inverter VTC exists; full-cell HSNM is NOT YET RUN / NOT VALIDATED.**

`04_Hold_SNM_VTC.cir` drives an isolated inverter input and records its output with WL low. Its exported text data contain 1,801 points over 0–1.8 V at 1 mV. It is not a full-cell hold butterfly. `05_6T_SRAM_Hold_Verification.cir` is a separate complete 6T hold transient circuit; its historical log records operating-point convergence, but no validated SNM result.

**0.6442 V caveat:** this is a mirrored single-inverter VTC estimate only, not a validated full-cell 6T SRAM HSNM.

| Parameter | Value |
|---|---:|
| VDD | 1.8 V |
| NMOS W/L | 2 µm / 0.18 µm |
| PMOS W/L | 1 µm / 0.18 µm |
| Model | Generic Level-1 |
| Temperature | 27 °C in archived log |
| VTC sweep | 0–1.8 V, 1 mV |
| Simulator | LTspice 26.0.1 in archived log |

A full-cell loop-broken hold-bias scaffold is in `../../HSNM/`. It has NOT YET RUN and produces no result in this repository.

## Evidence status legend

Evidence labels used in this directory are defined in the [repository glossary](../../docs/GLOSSARY.md#evidence-status-legend). Historical artefacts are retained source material; scripted checks validate software only; proposed work has not been run; planned work has no corresponding run.
