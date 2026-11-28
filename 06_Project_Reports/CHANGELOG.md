# Changelog

## 2026-11-28 — Visual system refresh

- Redrew the 6T SRAM cell, cross-coupled latch, SRAM macro/periphery, HSNM/RSNM/writeability conditions, and butterfly maximum-square method as a consistent editable SVG illustration set.
- Corrected the latch feedback illustration so Q and QB feed opposite inverter inputs without showing the two outputs shorted together.
- Added the diagrams to the root README, experiment documentation, report source, proposal source and portfolio source.
- Updated the PDF build pipeline to resolve and embed the SVG-derived images.

## 2026-11-28 — Portfolio development

- Reframed historical Experiments 2B/2C to accurately describe their behavioural/single-inverter scope.
- Added a 6T SRAM technical validation audit and reproducible methodology.
- Added full-cell hold/read paired inverter-half testbench scaffolds and a separate writeability bitline sweep scaffold; all are NOT YET RUN.
- Added export parsing, rotated-coordinate SNM geometry, plot utility and synthetic tests.
- Improved root, 6T and SRAM SNM documentation and result-status tables.
- Added MIT license, citation metadata and verified reference list.
- Full-cell simulation results and numeric transient node samples remain unavailable; no fabricated results are reported.