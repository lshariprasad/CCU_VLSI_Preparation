#!/usr/bin/env python3
"""Check repository-relative Markdown links with URL/Unicode normalisation."""
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(
    r"!\[[^\]]*\]\(([^\s)]+)(?:\s+[^)]*)?\)"
    r"|(?<!!)\[[^\]]*\]\(([^\s)]+)(?:\s+[^)]*)?\)"
)


def resolve_nfc(path: Path) -> Path:
    """Resolve a component even when the filesystem uses another Unicode form."""
    if path.exists():
        return path
    if not path.parent.exists():
        return path
    wanted = unicodedata.normalize("NFC", path.name)
    for child in path.parent.iterdir():
        if unicodedata.normalize("NFC", child.name) == wanted:
            return child
    return path


def main() -> int:
    errors: list[str] = []
    checked = 0
    for md in ROOT.rglob("*.md"):
        if any(part in {".git", "__pycache__", ".venv"} for part in md.parts):
            continue
        source = md.read_text(encoding="utf-8", errors="replace")
        for match in LINK.finditer(source):
            raw = (match.group(1) or match.group(2)).strip("<>")
            parsed = urlsplit(raw)
            if parsed.scheme or raw.startswith("#"):
                continue
            target = unquote(parsed.path)
            if not target:
                continue
            checked += 1
            path = md.parent
            for part in Path(target).parts:
                if part in {"", "."}:
                    continue
                if part == "..":
                    path = path.parent
                else:
                    path = resolve_nfc(path / part)
            path = path.resolve()
            try:
                path.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"{md.relative_to(ROOT)}: path escapes repository: {raw}")
                continue
            if not path.exists():
                errors.append(f"{md.relative_to(ROOT)}: missing {raw}")
    print(f"Checked {checked} local Markdown links; errors={len(errors)}")
    for error in errors:
        print(f"ERROR: {error}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
