![6T SRAM Stability Analysis banner](docs/assets/portfolio_banner.svg)

# 6T SRAM Stability Analysis

LTspice - CMOS - Static Noise Margin

[![Simulator](https://img.shields.io/badge/simulator-LTspice%2026.0.1-315A78)](https://www.analog.com/ltspice) [![MOS model](https://img.shields.io/badge/model-generic%20Level--1-596579)](#baseline-parameters) [![License](https://img.shields.io/badge/license-MIT-237A57)](LICENSE) [![CI](https://github.com/lshariprasad/CCU_VLSI_Preparation/actions/workflows/ci.yml/badge.svg?branch=main)](.github/workflows/ci.yml) [![Full-cell SNM](https://img.shields.io/badge/full--cell%20SNM-NOT%20YET%20RUN-C47B16)](#results-status)

An educational study of a conventional six-transistor SRAM bitcell, inverter voltage-transfer characteristics and evidence requirements for hold/read/write stability extraction.

## Start here

1. Overview — this page and the [documentation index](docs/README.md).
2. [01 — transient study](01_6T_SRAM/README.md).
3. [02 — SNM experiments](02_SRAM_SNM/README.md).
4. [Methodology](04_Research_Documentation/Methodology.md).
5. [Validation audit](04_Research_Documentation/Validation_Audit.md).
6. [References](05_References/references.md).
7. [P9 roadmap](docs/ROADMAP.md).

## At a glance

| Exists | Evidence at the stated scope | Not yet done |
|---|---|---|
| 6T transistor-level LTspice netlist and historical transient artefacts | CMOS inverter VTC export exists as historical data | Full-cell HSNM / RSNM / WSNM extraction |
| Generic Level-1 NMOS/PMOS model cards | A decoupled inverter VTC text export is available for exact plotting | Main transient Q/QB/BL/BLB numeric table |
| Rotated-coordinate SNM geometry routine and synthetic tests | Netlist topology and declared stimulus timing can be inspected | Sizing and VDD optimisation sweeps |
| HSNM, RSNM and WSNM deck scaffolds | Historical logs identify simulator/version metadata | 16-nm FinFET PDK, Cadence, PVT/Monte Carlo and silicon work |

## Integrity and scope

I used LTspice with generic Level-1 MOSFET models. I studied a CMOS inverter VTC and a 6T hold-mode transient. Full-cell HSNM, RSNM and WSNM runs are **NOT YET RUN / NOT VALIDATED**. The historical **0.6442 V** quantity is a mirrored single-inverter VTC estimate only; it is not a full-cell noise margin. I have not yet used a foundry 16-nm FinFET PDK or a Cadence flow. No PVT-corner, Monte Carlo, power-gating, assist-circuit or silicon results are claimed.

All pre-existing circuit, log, raw, text-export and screenshot artefacts are retained at their original paths. A completed solver log or conceptual diagram is not evidence of correct stored-node behaviour.

## Contents

- [Technical background](#technical-background)
- [Figures and data provenance](#figures-and-data-provenance)
- [Experiment map](#experiment-map)
- [Results status](#results-status)
- [Baseline parameters](#baseline-parameters)
- [Reproduction and checks](#reproduction-and-checks)
- [P9 roadmap](#p9-roadmap)
- [Limitations](#limitations)
- [References and citation](#references-and-citation)
- [Licence and author](#licence-and-author)

## Technical background

### 6T bitcell operation

A conventional 6T SRAM bitcell contains two cross-coupled CMOS inverters and two NMOS access transistors. Storage nodes Q and QB hold complementary logic states. M5 and M6 connect the storage nodes to BL and BLB when WL is asserted. PMOS pull-up bodies are tied to VDD and NMOS bodies to GND in the educational netlist.

During **hold**, WL is low and the access devices are off. During **read**, BL and BLB are precharged high before WL is asserted; the stored-low side discharges its bitline through an access device and pull-down transistor, creating read disturb. During **write**, WL is asserted and one bitline is driven low to force the corresponding storage node down against cell feedback.

### Static noise margin

The butterfly method overlays the two inverter voltage-transfer characteristics in common coordinates. For each lobe, SNM is the side length of the largest square inscribed in that lobe. Both lobes are evaluated and the **smaller** margin is reported. See [Methodology](04_Research_Documentation/Methodology.md).

This definition follows E. Seevinck, F. J. List and J. Lohstroh, “Static-noise margin analysis of MOS SRAM cells,” *IEEE Journal of Solid-State Circuits*, vol. 22, no. 5, 1987, pp. 748–754, [DOI: 10.1109/JSSC.1987.1052809](https://doi.org/10.1109/JSSC.1987.1052809).

## Figures and data provenance

### 6T bitcell topology

![Six-transistor SRAM bitcell schematic with MOSFET symbols and node labels](docs/assets/6t_sram_concept.svg)

*Figure 1. Device-level teaching schematic following the terminal order in `01_6T_SRAM/6T_SRAM_Write_Read_Hold.cir`. Generic Level-1 model; body connections are stated in the figure. Not a foundry schematic or layout.*

### Hold, read and write conditions

![Conceptual hold, read and write bias conditions](docs/assets/snm_testbench_modes.svg)

*Figure 2. Bias conditions for discussion. Conceptual, not simulated.*

### Butterfly construction

*A butterfly-construction teaching figure is planned but is not yet included. The mathematical method is documented in [Methodology](04_Research_Documentation/Methodology.md).*

*Figure 3. Illustrative geometry only; no measured full-cell butterfly is available.*

### Historical exported inverter VTC

*A plotted VTC figure is planned. The source export contains 1,801 samples, but no newly generated plot is included in this branch. The source is a decoupled single-inverter VTC, not a full-cell butterfly.*

*Figure 4. Decoupled single-inverter VTC, generic Level-1 model, nominal 27 °C. Source: `02_SRAM_SNM/Experiment 2D Hold Static Noise Margin (SNM) Analysis of a 6T SRAM Cell Using LTspice/04_Hold_SNM_VTC.txt`. Generator: `docs/figures_src/generate_figures.py`. The 1,801 exported samples are plotted without smoothing or resampling. Single inverter only, not a full-cell butterfly.*

### Full-cell butterfly status

![Full-cell butterfly placeholder showing not yet run status](docs/assets/full_cell_butterfly_not_run.svg)

*Figure 5. Full-cell HSNM / RSNM / WSNM: NOT YET RUN. No placeholder curve is plotted.*

### Validation-gated workflow

![Validation-gated research workflow from literature to evidence-backed report](docs/assets/validation_workflow.svg)

*Figure 6. Proposed research sequence. Each stage is gated by evidence and simulator validation.*

### Repository map

![Repository structure grouped by historical, proposed and planned evidence](docs/assets/repository_map.svg)

*Figure 7. Folder map with evidence labels stated in text as well as colour.*

## Experiment map

| Entry | Scope | Evidence status |
|---|---|---|
| [01 — 6T transient](01_6T_SRAM/README.md) | Write, hold, precharge and read stimulus | Historical netlist/log/raw/PNG; node behaviour NOT YET VERIFIED |
| [2A — inverter VTC](02_SRAM_SNM/Experiment%202A%20DC%20Analysis%20of%20CMOS%20Inverter%20Voltage%20Transfer%20Characteristics%20%28VTC%29%20Using%20LTspice/README.md) | One CMOS inverter DC sweep | Historical artefacts |
| [2B — behavioural curves](02_SRAM_SNM/Experiment%202B%20%E2%80%94%20SRAM%20Butterfly%20Curve%20Generation/README.md) | Behavioural complementary curves | Illustration only |
| [2C — mirrored inverter](02_SRAM_SNM/Experiment%202C%20-%20Actual%20SRAM%20Butterfly%20Curve/README.md) | One physical inverter and behavioural mirror | Not a full-cell butterfly; PMOS W = 4 µm |
| [2D — hold study](02_SRAM_SNM/Experiment%202D%20Hold%20Static%20Noise%20Margin%20%28SNM%29%20Analysis%20of%20a%206T%20SRAM%20Cell%20Using%20LTspice/README.md) | Decoupled VTC export and separate 6T hold transient | Historical single-inverter export; no validated full-cell HSNM |
| [2E — read exercise](02_SRAM_SNM/Experiment%202E%20%E2%80%94%20Read%20Static%20Noise%20Margin%20%28RSNM%29%20Analysis%20of%20a%206T%20SRAM%20Cell%20Using%20LTspice/README.md) | Historically forced-Q read exercise | Not accepted as validated RSNM |
| [HSNM scaffolds](02_SRAM_SNM/HSNM/README.md) | Hold-bias inverter-half DC decks | PROPOSED / NOT YET RUN |
| [RSNM scaffolds](02_SRAM_SNM/RSNM/README.md) | Read-bias inverter-half DC decks | PROPOSED / NOT YET RUN |
| [WSNM scaffold](02_SRAM_SNM/WSNM/README.md) | Bitline writeability sweep | PROPOSED / NOT YET RUN |

## Results status

| Result | Status | Evidence source |
|---|---|---|
| CMOS inverter VTC | HISTORICAL ARTEFACT | Experiment 2A netlist, log, raw and PNG |
| Decoupled inverter VTC | HISTORICAL ARTEFACT; 1,801 exported data points | Experiment 2D `04_Hold_SNM_VTC.txt` |
| 0.6442 V | Mirrored single-inverter VTC estimate only; not full-cell HSNM | Historical Experiment 2D observations |
| Full-cell HSNM | **NOT YET RUN / NOT VALIDATED** | Proposed decks under `02_SRAM_SNM/HSNM/` |
| Full-cell RSNM | **NOT YET RUN / NOT VALIDATED** | Proposed decks under `02_SRAM_SNM/RSNM/` |
| Full-cell WSNM | **NOT YET RUN / NOT VALIDATED** | Proposed deck under `02_SRAM_SNM/WSNM/` |
| Main transient Q/QB/BL/BLB table | **NOT YET EXTRACTED** | Historical binary raw file; no numerical extraction committed |
| Sizing and VDD optimisation | **NOT YET RUN** | `03_SRAM_Optimization/` |

## Baseline parameters

| Parameter | Value | Scope / source |
|---|---:|---|
| Supply voltage | 1.8 V | Main 6T transient deck and common exercises |
| NMOS W/L | 2 µm / 0.18 µm | Main cell netlist |
| PMOS W/L | 1 µm / 0.18 µm | Main cell netlist |
| NMOS model | Level-1; VTO = 0.45 V, KP = 200 µ, LAMBDA = 0.02 | Main cell netlist |
| PMOS model | Level-1; VTO = −0.45 V, KP = 100 µ, LAMBDA = 0.02 | Main cell netlist |
| Temperature | 27 °C | Historical LTspice logs |
| Simulator | LTspice 26.0.1 | Historical LTspice logs |
| Experiment 2C exception | PMOS W = 4 µm | Experiment 2C netlist |

## Reproduction and checks

Python 3.10 or later is recommended. Analysis utilities require NumPy and Matplotlib; pinned test tools are listed in `requirements-dev.txt`.

Windows PowerShell:

```powershell
py -3 -m pip install -r .\02_SRAM_SNM\Analysis_Scripts\requirements.txt
py -3 -m pip install -r requirements-dev.txt
py -3 -m pytest
py -3 scripts\check_all.py
```

Linux/macOS:

```bash
python3 -m pip install -r 02_SRAM_SNM/Analysis_Scripts/requirements.txt
python3 -m pip install -r requirements-dev.txt
python3 -m pytest
python3 scripts/check_all.py
```

Convenience targets: `make links`, `make tests`, `make check`. These checks do not run LTspice. To reproduce historical SPICE simulations, open the relevant existing `.cir` deck in LTspice 26.0.1; the commands above are software checks only.

## P9 roadmap

The [roadmap](docs/ROADMAP.md) maps current generic Level-1 baseline work and proposed measurement scaffolds to the research stages.

## Limitations

Generic Level-1 MOSFET models are educational and are not predictive foundry compact models. No 16-nm FinFET PDK, Cadence flow, PVT-corner or Monte Carlo run, power-gating/assist implementation, extracted layout, fabricated macro or silicon measurement is included. A 6T transient sequence does not itself establish HSNM, RSNM or WSNM. A geometric algorithm does not validate the provenance or bias of its input curves.

## References and citation

See [verified reference register](05_References/references.md), [BibTeX database](05_References/references.bib) and [CITATION.cff](CITATION.cff).

## Licence and author

Released under the [MIT Licence](LICENSE).

Author: **[FULL NAME AS ON PASSPORT]** (identity spelling requires manual confirmation). Repository maintainer: [@lshariprasad](https://github.com/lshariprasad).
