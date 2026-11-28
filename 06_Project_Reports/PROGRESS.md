# Project Progress

**Branch:** portfolio-upgrade  
**Date:** 28 November 2026

## Completed on this branch

- Audited original repository netlists, logs, observations and exported VTC data.
- Corrected Experiment 2B and 2C scope documentation.
- Updated root README, 6T SRAM README and observations, and SRAM SNM README.
- Added validation audit and simulation methodology documentation.
- Added HSNM paired inverter-half DC sweep scaffolds, RSNM paired read-bias scaffolds and WSNM bitline sweep scaffold.
- Added CSV/TSV/basic ASCII raw parser, rotated-coordinate SNM geometry method, plotting script and synthetic unit tests.
- Added experiment/folder READMEs and verified reference list.
- Added MIT license, .gitignore and CITATION.cff.

## NOT YET RUN / NOT YET VERIFIED

- ngspice/LTspice execution of new HSNM, RSNM and WSNM decks.
- Full-cell HSNM/RSNM extraction and validation against an independent method.
- WSNM numeric result.
- Main transient numerical extraction at exact Q/QB/BL/BLB sample times.
- Sizing and VDD optimization sweeps.
- End-to-end clean clone reproduction.

## Environment and deployment

The sandbox cannot resolve github.com (git ls-remote fails with DNS resolution error). GitHub connector writes to this repository/branch work sequentially when the correct contents API mode is used. Generated binary PDFs and PNG files cannot be transferred through the connector's UTF-8 contents write action; they remain in the local export package for a Windows Git push.

## Publish steps

On Windows PowerShell (not CMD), clone the repository, checkout portfolio-upgrade, extract the export package to a separate folder, set PORTFOLIO_SOURCE to that folder, and execute windows/push_to_github.ps1 from the clone root. The script checks the exact origin remote and branch before pushing. It creates logical commits and pushes only portfolio-upgrade. Re-fetch all files from GitHub after push; open a PR for review. Do not merge until final evidence checks pass.

## Important caveat

The historical 0.6442 V figure remains a mirrored single-inverter VTC estimate, not validated full-cell 6T SRAM HSNM. Generic Level-1 model scope must be stated in all technical documents.