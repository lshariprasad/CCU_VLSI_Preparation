#!/usr/bin/env python3
"""Build three PDF portfolio documents using Pandoc + XeLaTeX."""
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[2]
SRC = Path(__file__).resolve().parent
REPORTS = [
    ("report_content.md", "18_VLSI_Project_Report.pdf"),
    ("portfolio_content.md", "21_GitHub_Portfolio.pdf"),
    ("proposal_content.md", "22_VLSI_Research_Proposal.pdf"),
]
if not shutil.which("pandoc") or not shutil.which("xelatex"):
    raise SystemExit("BLOCKED: pandoc and xelatex are required to build PDFs")
for source, output in REPORTS:
    cmd = [
        "pandoc", str(SRC / source), "-o", str(ROOT / "06_Project_Reports" / output),
        "--pdf-engine=xelatex", "--toc",
        "--resource-path=06_Project_Reports/sources:.",
        "-H", str(SRC / "portfolio_preamble.tex"),
        "-V", "geometry:margin=0.75in",
        "-V", "fontsize=10pt",
        "-V", "mainfont=DejaVu Serif",
        "-V", "monofont=DejaVu Sans Mono",
    ]
    subprocess.run(cmd, cwd=ROOT, check=True)
    print("BUILT", output)
