# Repository scripts

- `check_links.py` checks repository-relative Markdown links and images.
- `link_check_report.py` writes a Markdown summary of local-link checking.
- `validate_repository.py` checks the required documentation files.
- `generate_all.py` regenerates documentation figures/PDFs and runs local validation and analysis tests.

These scripts do not run ngspice or LTspice. Run SPICE decks separately and preserve the simulator logs, raw data and exports.