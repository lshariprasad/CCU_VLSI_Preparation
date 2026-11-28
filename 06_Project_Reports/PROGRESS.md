# Project Progress

**Branch:** portfolio-upgrade  
**Last updated:** 28 November 2026

## Verified on GitHub branch

- Original repository audit and evidence-based validation audit.
- Experiment 2B relabelled as a behavioural illustration, not a transistor-level SRAM butterfly.
- Experiment 2C relabelled as one inverter plus a behavioural mirror.
- Experiment 2A, 2B, 2C, 2D and 2E documentation.
- Hold/read paired inverter-half sweep scaffolds and writeability bitline sweep scaffold. All new simulations are NOT YET RUN.
- CSV/TSV and basic ASCII real raw parser; rotated-coordinate SNM geometry script; plotting script that draws both candidate lobe squares; analytic geometry and parser tests.
- Root README, experiment READMEs, circuit diagrams in SVG, reference files, validation scripts, project-report Markdown sources and Windows PowerShell/CMD push helpers.
- MIT License, .gitignore and CITATION.cff.
- Text files added/updated on this branch were re-read from GitHub after writing. See commit history for per-file changes.

## Local validation completed

- Repository required-file validation: PASS.
- Markdown link checker: 15 repository-relative links checked; 0 broken.
- Unit tests: 3 passed (CSV/TSV parser, ASCII raw continuation parser, analytic rotated geometry fixture).
- Three PDFs built from committed Markdown source in local workspace; PDFs open and fonts are embedded.
- Diagrams rendered from authored SVG source as vector PDFs and 300-dpi PNGs.

These build checks do not run SPICE and do not establish any device/cell stability result.

## NOT YET RUN / NOT YET VALIDATED

- ngspice/LTspice execution of the new HSNM, RSNM and WSNM decks.
- Full-cell HSNM and RSNM extraction using simulated paired transfer data.
- Numerical WSNM/write trip point.
- Main 6T transient extraction of Q, QB, BL and BLB at documented time samples.
- Cell-ratio/pull-up-ratio and supply-voltage sweeps.
- Independent clean-clone reproduction on Windows.

## Evidence caveats

The historical 0.6442 V quantity remains a mirrored single-inverter VTC estimate only; it is not validated full-cell 6T SRAM HSNM. Original generic Level-1 MOSFET models are educational and not a foundry PDK. Historical solver logs are not proof of the intended functional behavior.

## Deployment status

The local execution environment cannot resolve github.com using shell Git; the GitHub connector can read and write text files on this repository/branch. Binary files (PDF and PNG outputs) cannot be uploaded through the connector's UTF-8 contents API and are included in the local export ZIP instead.

The export is an additive overlay, not a complete mirror of the repository: the original historical LTspice netlists, raw data, logs and screenshots are already on the remote branch and must be preserved in the clone. The Windows helper overlays the package without deleting those historical files and pushes only to origin/portfolio-upgrade after checking the exact remote and changed paths.

## Windows publish commands

From PowerShell (or run the CMD wrapper from Command Prompt), after cloning the permitted repository and checking out portfolio-upgrade:

```powershell
$env:PORTFOLIO_SOURCE = "$HOME\work\portfolio-export"
.\windows\push_to_github.ps1
```

From CMD, inside the repository root:

```cmd
windows\push_to_github.cmd "C:\Users\SRIKR\work\portfolio-export"
```

After push, re-read every uploaded file from GitHub and open a pull request into main for review. Do not merge until the remaining simulation and evidence validation has passed.
