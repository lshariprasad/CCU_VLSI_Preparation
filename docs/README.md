# Documentation and figure index

This directory contains the project roadmap, glossary, visual assets and their reproducible source scripts.

## Figure catalogue

| Figure | Asset | Used in | Generator | Data source | Evidence status |
|---|---|---|---|---|---|
| F1 — 6T bitcell | [6t_sram_concept.svg](assets/6t_sram_concept.svg) | Root README and 01 cell-design folder | Existing SVG asset | Main 6T netlist topology | Conceptual device diagram |
| F2 — bias modes | [snm_testbench_modes.svg](assets/snm_testbench_modes.svg) | Root README | Existing SVG asset | Declared hold/read/write bias conditions | Conceptual, not simulated |
| F3 — butterfly method | [butterfly_method.svg](assets/butterfly_method.svg) | Root README and methodology | Not generated in this branch | Analytic teaching construction | Illustrative, not measured |
| F4 — inverter VTC | [decoupled_inverter_vtc.svg](assets/decoupled_inverter_vtc.svg) | Root README | Not generated in this branch | 2D `04_Hold_SNM_VTC.txt` export | Historical single-inverter VTC only |
| F5 — full-cell placeholder | [full_cell_butterfly_not_run.svg](assets/full_cell_butterfly_not_run.svg) | Root README | Not generated in this branch | No full-cell dataset | NOT YET RUN |
| F6 — validation workflow | [validation_workflow.svg](assets/validation_workflow.svg) | Root README and roadmap | Not generated in this branch | Proposed evidence-gated method | Proposed |
| F7 — repository map | [repository_map.svg](assets/repository_map.svg) | Root README | Not generated in this branch | Current folder structure | Documentation |
| F8 — banner | [portfolio_banner.svg](assets/portfolio_banner.svg) | Root README | Not generated in this branch | Original vector artwork required | Pending figure production |
| F9 — social preview | [social_preview.svg](assets/social_preview.svg) | GitHub social-preview setting | Not generated in this branch | Original vector artwork required | Pending; upload manually |

**Important:** the listed new figure assets are design targets only until the files exist and have been checked. They must not be referenced as completed outputs. The repository's existing conceptual SVGs remain in place. No measured full-cell butterfly is available.

## Roadmap and terminology

- [P9 roadmap](ROADMAP.md)
- [Glossary and evidence-status legend](GLOSSARY.md)

## Reproduction and limitations

There is currently no committed source generator for the proposed figure set. A real-data plot must be generated directly from the committed 2D TSV export without smoothing, resampling or data alteration, and its caption must state the exact source file, generating script and single-inverter scope.

Static SVGs and explanatory diagrams do not establish circuit simulation or full-cell stability.

[Back to root](../README.md) · [Roadmap](ROADMAP.md)