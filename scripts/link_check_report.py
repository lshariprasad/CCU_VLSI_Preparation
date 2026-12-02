#!/usr/bin/env python3
"""Create a repository-relative Markdown link report."""

from pathlib import Path
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
errors = []
checked = 0
scanned = 0
pattern = re.compile(
    r"!\[[^\]]*\]\(([^\s]+)(?:\s+[^)]*)?\)"
    r"|(?<!!)\[[^\]]*\]\(([^\s]+)(?:\s+[^)]*)?\)"
)

for markdown_file in ROOT.rglob("*.md"):
    if any(
        part in {".git", "__pycache__", ".venv"}
        for part in markdown_file.parts
    ):
        continue

    scanned += 1
    content = markdown_file.read_text(encoding="utf8", errors="replace")
    for match in pattern.finditer(content):
        raw = (match.group(1) or match.group(2)).strip().strip("<>").rstrip(")")
        target = unquote(raw)
        if not target or target.startswith(("http://", "https://", "mailto:", "#")):
            continue

        relative_path = target.split("#", 1)[0]
        if not relative_path:
            continue

        checked += 1
        destination = (markdown_file.parent / relative_path).resolve()
        try:
            destination.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(
                f"{markdown_file.relative_to(ROOT)}: escapes repository: {target}"
            )
            continue

        if not destination.exists():
            errors.append(
                f"{markdown_file.relative_to(ROOT)}: missing {target}"
            )

report_path = ROOT / "06_Project_Reports" / "LINK_CHECK_REPORT.md"
report_path.write_text(
    "# Markdown link check\n\n"
    f"- Markdown files scanned: {scanned}\n"
    f"- Repository-relative links checked: {checked}\n"
    f"- Broken links: {len(errors)}\n\n"
    + (
        "## Errors\n" + "\n".join(f"- {error}" for error in errors) + "\n"
        if errors
        else "No broken repository-relative links were found.\n"
    ),
    encoding="utf-8",
)
print(report_path.read_text())
raise SystemExit(1 if errors else 0)
