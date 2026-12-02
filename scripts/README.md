# Repository scripts

- `check_links.py` checks repository-relative Markdown links and images.
- `link_check_report.py` writes a Markdown summary of local-link checking.
- `validate_repository.py` checks the required documentation files.
- `generate_all.py` regenerates documentation figures/PDFs and runs local validation and analysis tests.

These scripts do not run ngspice or LTspice. Run SPICE decks separately and preserve the simulator logs, raw data and exports.

## Evidence status legend

Evidence labels used in this directory are defined in the [repository glossary](../docs/GLOSSARY.md#evidence-status-legend). Historical artefacts are retained source material; scripted checks validate software only; proposed work has not been run; planned work has no corresponding run.
