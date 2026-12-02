# 6T SRAM transient study

## Purpose

Historical LTspice stimulus deck for a conventional six-transistor SRAM cell with write, hold, precharge and read intervals.

## Contents

| File | What it is | Evidence status |
|---|---|---|
| [6T_SRAM_Write_Read_Hold.cir](6T_SRAM_Write_Read_Hold.cir) | Main 6T netlist and PWL stimulus | HISTORICAL ARTEFACT |
| `6T_SRAM_Write_Read_Hold.log` | Historical simulator log | HISTORICAL ARTEFACT |
| `6T_SRAM_Write_Read_Hold.raw` | Historical binary waveform | HISTORICAL ARTEFACT; NOT YET EXTRACTED |
| `SRAM_Waveforms.png` | Historical waveform screenshot | HISTORICAL ARTEFACT |
| [Circuit_Design](Circuit_Design/README.md) | Circuit documentation | DOCUMENTATION |

## Baseline

| Parameter | Deck value |
|---|---:|
| VDD | 1.8 V |
| NMOS W/L | 2 µm / 0.18 µm |
| PMOS W/L | 1 µm / 0.18 µm |
| BL and BLB capacitance | 20 fF each |
| Switch Ron / Roff | 10 Ω / 1 GΩ |
| Switch Vt / Vh | 0.9 V / 0.05 V |
| Transient stop / maximum step | 16 ns / 5 ps |

## PWL timing schedule

Intervals below are read from the unchanged source deck. Control high is 1.8 V and low is 0 V. The table summarises stable periods; finite transitions occur around the interval edges.

| Interval | WL | WE | PRE | Intended operation |
|---|---:|---:|---:|---|
| 0–1 ns | 0 V | 0 V | 0 V | Initial condition / idle |
| 1–4.9 ns | 1.8 V | 1.8 V | 0 V | Write; BLSRC=0 V and BLBSRC=1.8 V |
| 5–6 ns | 0 V | 0 V | 0 V | Hold |
| 6.1–8.9 ns | 0 V | 0 V | 1.8 V | Hold with bitline precharge enabled |
| 9.1–12.9 ns | 1.8 V | 0 V | 0 V | Read |
| 13–16 ns | 0 V | 0 V | 0 V | Hold |

The initial conditions in the deck are Q=1.8 V, QB=0 V and BL=BLB=1.8 V. The access/source switches use Ron=10 Ω, Roff=1 GΩ, Vt=0.9 V and Vh=0.05 V. The transient directive is `.tran 0 16n 0 5p uic`.

## Behavioural evidence status

| Behaviour | Status |
|---|---|
| Q/QB write flip | NOT YET VERIFIED |
| Hold retention | NOT YET VERIFIED |
| BL/BLB precharge | NOT YET VERIFIED |
| Read bitline differential | NOT YET VERIFIED |
| Main transient Q/QB/BL/BLB numeric table | NOT YET EXTRACTED |

The historical binary raw file has not been decoded and cross-checked against the historical log and screenshot in this review. No node voltages or timing samples are inferred from the screenshot.

## How to reproduce

Open the historical netlist in LTspice 26.0.1 and run transient analysis. Record simulator version, model card, netlist hash and exact run command. Export Q, QB, BL, BLB, WL, WE and PRE with the time column to CSV/TSV before drawing new numeric plots.

## Limitations

Generic Level-1 MOSFET models only. The stimulus schedule describes intended phases, not demonstrated logic operation. No full-cell SNM metric is extracted from this transient.

## Evidence status legend

See [Glossary](../docs/GLOSSARY.md#evidence-status-legend).

[Back to root](../README.md) · [Next: SNM experiments](../02_SRAM_SNM/README.md)