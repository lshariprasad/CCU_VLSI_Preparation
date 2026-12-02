# SRAM stability and VTC experiments

## Purpose

Historical CMOS inverter exercises, exported VTC data and proposed full-cell stability decks.

## Contents and experiment comparison

| Experiment | Circuit / stimulus | Measurement or representation | Full-cell scope | Evidence status |
|---|---|---|---|---|
| [2A — inverter VTC](Experiment%202A%20DC%20Analysis%20of%20CMOS%20Inverter%20Voltage%20Transfer%20Characteristics%20%28VTC%29%20Using%20LTspice/README.md) | One CMOS inverter DC sweep | Inverter output versus input | One inverter only | HISTORICAL ARTEFACT |
| [2B — complementary curves](Experiment%202B%20%E2%80%94%20SRAM%20Butterfly%20Curve%20Generation/README.md) | Behavioural logistic curves | Illustrative complementary curves | Behavioural sources, not six-transistor latch | HISTORICAL ARTEFACT; ILLUSTRATION |
| [2C — mirrored inverter](Experiment%202C%20-%20Actual%20SRAM%20Butterfly%20Curve/README.md) | One physical inverter plus behavioural mirror | Mirrored single-inverter response | No complete 6T feedback | HISTORICAL ARTEFACT; NOT FULL CELL |
| [2D — hold study](Experiment%202D%20Hold%20Static%20Noise%20Margin%20%28SNM%29%20Analysis%20of%20a%206T%20SRAM%20Cell%20Using%20LTspice/README.md) | Decoupled inverter VTC export and separate 6T hold transient | Single-inverter VTC and separate transient deck | Export is not paired full-cell butterfly data | HISTORICAL ARTEFACT |
| [2E — read exercise](Experiment%202E%20%E2%80%94%20Read%20Static%20Noise%20Margin%20%28RSNM%29%20Analysis%20of%20a%206T%20SRAM%20Cell%20Using%20LTspice/README.md) | Historical forced storage-node sweep | Forced-Q transfer exercise | Forced node alters feedback conditions; no validated RSNM result | HISTORICAL ARTEFACT; NOT VALIDATED |
| [HSNM decks](HSNM/README.md) | Two inverter-half DC decks, WL=0 | Proposed hold-mode curves | Fixed un-swept input and pairing require simulator review | PROPOSED / NOT YET RUN |
| [RSNM decks](RSNM/README.md) | Two inverter-half DC decks, WL=VDD | Proposed read-mode curves | Fixed un-swept input and read loading require review | PROPOSED / NOT YET RUN |
| [WSNM deck](WSNM/README.md) | Bitline source DC sweep | Proposed writeability trip study | Initial-condition and sweep-direction semantics require review | PROPOSED / NOT YET RUN |
| [Analysis scripts](Analysis_Scripts/README.md) | CSV/TSV parser and rotated-curve geometry | Data parsing and numerical geometry | Software cannot validate topology or bias | SCRIPTED CHECK only |

## Results status

| Metric | Status |
|---|---|
| Full-cell HSNM | NOT YET RUN / NOT VALIDATED |
| Full-cell RSNM | NOT YET RUN / NOT VALIDATED |
| Full-cell WSNM | NOT YET RUN / NOT VALIDATED |
| Single-inverter VTC export (2D) | HISTORICAL ARTEFACT |
| 0.6442 V | Mirrored single-inverter VTC estimate only; not full-cell HSNM |

## Known issues

See the six-deck review in [Validation_Audit.md](../04_Research_Documentation/Validation_Audit.md). The HSNM/RSNM benches contain both inverter halves and both access devices while fixing the unswept inverter input at 0 V; whether that produces valid complementary transfer characteristics is unresolved. The WSNM deck combines `.ic` with `.dc`; simulator handling and sweep-direction dependence must be checked. No circuit deck was changed by this audit.

## How to reproduce

Install the Python requirements and run the analysis unit tests. Binary LTspice raw data must first be exported to CSV/TSV using LTspice. There is no full-cell stability simulation to reproduce yet.

## Limitations

Generic Level-1 MOSFET models are used. No foundry PDK, FinFET, Cadence, PVT, Monte Carlo, power-gating or silicon work is present.

## Evidence status legend

See [Glossary](../docs/GLOSSARY.md#evidence-status-legend).

[Back to root](../README.md) · [Previous: 6T transient](../01_6T_SRAM/README.md) · [Next: optimisation](../03_SRAM_Optimization/README.md)