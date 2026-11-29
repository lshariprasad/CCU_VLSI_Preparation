# Project reports

## Purpose

Source documents, build scripts and inventory for generated reports.

## Contents

| File | What it is | Evidence status |
|---|---|---|
| [sources/README.md](sources/README.md) | Report source guide | Documentation |
| [sources/build_reports.py](sources/build_reports.py) | Report build helper | Script |
| [PROGRESS.md](PROGRESS.md) | Existing report build/progress notes | Historical documentation |
| PDF outputs | No PDF reports are present on `main` | NOT PRESENT ON MAIN |

## How to reproduce

The separate [build-portfolio workflow](../.github/workflows/build-portfolio.yml) runs on `portfolio-upgrade` and commits generated report artefacts to that branch. Its behaviour is unchanged by this portfolio documentation work.

## Limitations

PDF page counts, build dates and source commit identifiers cannot be listed for outputs absent from `main`. No missing PDF is linked. The historical report workflow has write permissions and commits its generated artefacts; review its permissions and branch scope before manually triggering it.

## Evidence status legend

See [Glossary](../docs/GLOSSARY.md#evidence-status-legend).

[Back to root](../README.md) · [Previous: references](../05_References/README.md)