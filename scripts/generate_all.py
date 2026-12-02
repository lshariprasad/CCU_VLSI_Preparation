#!/usr/bin/env python3
"""Build vector diagrams and PDFs, then run repository checks and unit tests.

This does not run SPICE simulations. It will not fabricate simulator output.
"""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
commands = [
    [
        sys.executable,
        str(ROOT / "06_Project_Reports/sources/make_pdf_figures.py"),
    ],
    [
        sys.executable,
        str(ROOT / "06_Project_Reports/sources/build_reports.py"),
    ],
    [sys.executable, str(ROOT / "scripts/validate_repository.py")],
    [sys.executable, str(ROOT / "scripts/check_links.py")],
    [sys.executable, str(ROOT / "scripts/link_check_report.py")],
    [
        sys.executable,
        "-m",
        "unittest",
        "discover",
        "-s",
        str(ROOT / "02_SRAM_SNM/Analysis_Scripts"),
        "-p",
        "test_*.py",
        "-v",
    ],
]

for command in commands:
    print("+", " ".join(command), flush=True)
    subprocess.run(command, cwd=ROOT, check=True)

print(
    "Completed document/figure build and local tests. "
    "No SPICE simulations were run."
)
