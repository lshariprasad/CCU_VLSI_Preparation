# Documentation and figure index

This directory contains the research roadmap, glossary, figure source area and the existing conceptual SVG assets.

## Current figure catalogue

| Figure | File | Where used | Source / data | Evidence status |
|---|---|---|---|---|
| 6T bitcell concept | [6t_sram_concept.svg](assets/6t_sram_concept.svg) | Root README | Existing diagram; compare device/node labels with the main 6T netlist | HISTORICAL DOCUMENTATION |
| SRAM periphery concept | [sram_array_periphery.svg](assets/sram_array_periphery.svg) | Existing documentation only | Existing SVG | CONCEPTUAL |
| Hold/read/write modes | [snm_testbench_modes.svg](assets/snm_testbench_modes.svg) | Root README | Existing SVG; bias definitions documented in methodology | CONCEPTUAL, NOT SIMULATED |

## Planned figures — not yet delivered

The following are planned figure outputs, not files currently present in this branch: detailed transistor-level schematic redraw, butterfly-construction teaching diagram, 2D exported single-inverter VTC plot, full-cell butterfly status card, validation workflow, repository map, README banner and GitHub social-preview graphic.

No full-cell butterfly plot is available because full-cell HSNM / RSNM / WSNM runs are NOT YET RUN / NOT VALIDATED. The historical 2D VTC can only support a single-inverter plot. Any future VTC plot must be generated from all native samples of the committed export, without smoothing or resampling, and must name the source path and plotting script.

## Existing source assets

The three currently tracked SVG files are retained at their current paths. The detailed source-generator project is not yet committed. Do not treat a missing figure source, PNG fallback or social preview as a completed item.

## Roadmap and terminology

- [P9 roadmap](ROADMAP.md)
- [Glossary and evidence-status legend](GLOSSARY.md)

## Limitations

The figures currently tracked in `assets/` are explanatory graphics. They are not foundry schematics, extracted layout, simulated SNM curves or evidence of circuit validation.

[Back to root](../README.md) · [Roadmap](ROADMAP.md)

## Evidence status legend

Evidence labels used in this directory are defined in the [repository glossary](GLOSSARY.md#evidence-status-legend). Historical artefacts are retained source material; scripted checks validate software only; proposed work has not been run; planned work has no corresponding run.
