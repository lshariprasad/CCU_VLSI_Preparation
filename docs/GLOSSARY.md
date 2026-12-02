# Glossary

| Term | Meaning in this repository |
|---|---|
| SNM | Static Noise Margin; the smaller of the largest inscribed-square side lengths in the two butterfly lobes. |
| HSNM | Hold Static Noise Margin, evaluated with the word line low. Full-cell result: NOT YET RUN / NOT VALIDATED. |
| RSNM | Read Static Noise Margin, evaluated under read bias with precharged bitlines and word line asserted. Full-cell result: NOT YET RUN / NOT VALIDATED. |
| WSNM | Write Static Noise Margin / writeability metric; the operational definition must be stated. Result: NOT YET RUN / NOT VALIDATED. |
| VTC | Voltage Transfer Characteristic, commonly plotted as output voltage against input voltage. |
| Butterfly curve | Overlay of two inverter transfer characteristics in common coordinates, forming two lobes for SNM construction. |
| PVT | Process, Voltage and Temperature variation. No PVT-corner run is present. |
| PDK | Process Design Kit for a particular semiconductor process. No foundry 16-nm FinFET PDK is used here. |
| FinFET | Fin-shaped field-effect transistor. This repository contains no FinFET device model or result. |
| Virtual VDD | A gated supply rail that feeds a block through a header power switch. |
| Header switch | Typically a PMOS device between the real supply and a virtual supply rail. No header-switch simulation is present. |
| Write-trip | Bias point at which the cell changes state during a defined write stimulus; sweep direction and initial state matter. |
| N-curve | Current/voltage-based SRAM stability characterisation using a forced storage-node sweep and current response. |
| Level-1 model | Basic MOSFET model used here as a generic educational approximation, not a foundry-calibrated compact model. |
| Precharge | Charging bitlines to a defined starting level before a read or other operation. |
| Bitline | Column line BL or BLB connected to a storage node through an access transistor when WL is asserted. |

## Evidence status legend

| Label | Meaning |
|---|---|
| **HISTORICAL ARTEFACT** | Existing source deck, log, raw waveform, screenshot or exported data retained from an earlier run. |
| **SCRIPTED CHECK** | A software test or static check that has been executed; it does not establish SPICE circuit validity. |
| **PROPOSED / NOT YET RUN** | Netlist or analysis scaffold exists but has not been run and validated. |
| **PLANNED** | Research stage or experiment is described but no corresponding run is present. |

[Back to root](../README.md) · [Documentation index](README.md)
