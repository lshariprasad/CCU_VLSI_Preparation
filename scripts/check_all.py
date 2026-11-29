#!/usr/bin/env python3
"""Repository QA for Markdown, relative paths, images and SVG metadata."""
from __future__ import annotations

import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(
    r"!\[([^\]]*)\]\(([^\s)]+)(?:\s+[^)]*)?\)"
    r"|(?<!!)\[[^\]]*\]\(([^\s)]+)(?:\s+[^)]*)?\)"
)
BANNED = re.compile(r"\b(?:FinFET results|Monte Carlo results|PDK results|silicon results)\b", re.I)
BAD_SNM = re.compile(
    r"\b(?:validated|validation of)\s+(?:full[- ]cell\s+)?(?:HSNM|RSNM|WSNM)\b",
    re.I,
)


def resolve_nfc(path: Path) -> Path:
    if path.exists():
        return path
    if path.parent.exists():
        wanted = unicodedata.normalize("NFC", path.name)
        for item in path.parent.iterdir():
            if unicodedata.normalize("NFC", item.name) == wanted:
                return item
    return path


def main() -> int:
    errors: list[str] = []
    markdown = [
        p for p in ROOT.rglob("*.md")
        if not any(part in {".git", ".venv", "__pycache__"} for part in p.parts)
    ]
    for md in markdown:
        text = md.read_text(encoding="utf-8", errors="replace")
        if len(re.findall(r"^#\s+.+$", text, re.M)) > 1:
            errors.append(f"{md.relative_to(ROOT)}: more than one H1")
        if md.name == "README.md" and md != ROOT / "README.md":
            if "Evidence status legend" not in text:
                errors.append(f"{md.relative_to(ROOT)}: missing evidence status legend")
        if re.search(r"\b(TODO|FIXME)\b", text):
            errors.append(f"{md.relative_to(ROOT)}: contains TODO/FIXME")
        for match in LINK.finditer(text):
            alt = match.group(1)
            if alt is not None:
                if not alt.strip():
                    errors.append(f"{md.relative_to(ROOT)}: image has empty alt text")
                raw = match.group(2)
            else:
                raw = match.group(3)
            parsed = urlsplit(raw)
            if parsed.scheme or raw.startswith("#"):
                continue
            target = unquote(parsed.path)
            if not target:
                continue
            path = md.parent
            for part in Path(target).parts:
                if part in {"", "."}:
                    continue
                path = path.parent if part == ".." else resolve_nfc(path / part)
            path = path.resolve()
            try:
                path.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"{md.relative_to(ROOT)}: link escapes repository: {raw}")
            else:
                if not path.exists():
                    errors.append(f"{md.relative_to(ROOT)}: missing relative link: {raw}")
        if BANNED.search(text):
            errors.append(f"{md.relative_to(ROOT)}: banned claim phrase")
        for match in BAD_SNM.finditer(text):
            context = text[max(0, match.start() - 30):match.end() + 40]
            if not re.search(r"not\s+(?:yet\s+)?validated", context, re.I):
                errors.append(f"{md.relative_to(ROOT)}: unqualified validated-SNM statement")

    for path in ROOT.rglob("*"):
        if not path.is_file() or any(part in {".git", ".venv", "__pycache__"} for part in path.parts):
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}:
            if path.stat().st_size > 500_000:
                errors.append(f"{path.relative_to(ROOT)}: image exceeds 500 KB")
        if path.suffix.lower() == ".svg":
            try:
                root = ET.parse(path).getroot()
                tags = {node.tag.rsplit("}", 1)[-1] for node in root.iter()}
                if not {"title", "desc"}.issubset(tags):
                    errors.append(f"{path.relative_to(ROOT)}: SVG missing title/desc")
            except ET.ParseError as exc:
                errors.append(f"{path.relative_to(ROOT)}: malformed SVG XML: {exc}")

    if errors:
        print(f"Repository QA FAILED: {len(errors)} issue(s)")
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"Repository QA PASS: inspected {len(markdown)} Markdown files and all image assets")
    return 0


if __name__ == "__main__":
    sys.exit(main())
