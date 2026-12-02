#!/usr/bin/env python3
"""Check required documentation and profile-repository reference scope."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
required = [
    "README.md",
    "01_6T_SRAM/README.md",
    "02_SRAM_SNM/README.md",
    "04_Research_Documentation/Validation_Audit.md",
    "05_References/references.bib",
    "05_References/references.md",
    "06_Project_Reports/PROGRESS.md",
]
missing = [path for path in required if not (ROOT / path).exists()]
print(
    "Required-file check:",
    "PASS" if not missing else f"FAIL {missing}",
)

profile_mentions = []
for path in ROOT.rglob("*"):
    if not path.is_file() or any(
        part in {".git", "__pycache__"} for part in path.parts
    ):
        continue
    try:
        content = path.read_text(encoding="utf8")
    except (UnicodeDecodeError, OSError):
        continue

    if (
        "lshariprasad/lshariprasad" in content
        and path.name not in {"PROGRESS.md", "validate_repository.py"}
    ):
        profile_mentions.append(str(path.relative_to(ROOT)))

print(
    "Profile repository reference scan:",
    "PASS" if not profile_mentions else f"CHECK {profile_mentions}",
)
sys.exit(1 if missing else 0)
