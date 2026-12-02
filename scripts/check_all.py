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
BANNED = re.compile(
    r"\b(?:FinFET results|Monte Carlo results|PDK results|silicon results)\b",
    re.I,
)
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


def is_negated_claim(text: str, start: int) -> bool:
    """Recognise explicit nearby negation so limitations are not false positives."""
    prefix = text[max(0, start - 90) : start]
    return bool(
        re.search(
            r"\b(?:no|not|never|without|none|neither)\b",
            prefix,
            re.I,
        )
    )


def main() -> int:
    errors: list[str] = []
    markdown = [
        path
        for path in ROOT.rglob("*.md")
        if not any(
            part in {".git", ".venv", "__pycache__"} for part in path.parts
        )
    ]

    for markdown_file in markdown:
        content = markdown_file.read_text(encoding="utf-8", errors="replace")
        relative_name = markdown_file.relative_to(ROOT)
        if len(re.findall(r"^#\s+.+$", content, re.M)) > 1:
            errors.append(f"{relative_name}: more than one H1")
        if markdown_file.name == "README.md" and markdown_file != ROOT / "README.md":
            if "Evidence status legend" not in content:
                errors.append(
                    f"{relative_name}: missing evidence status legend"
                )
        if re.search(r"\b(TODO|FIXME)\b", content):
            errors.append(f"{relative_name}: contains TODO/FIXME")

        for match in LINK.finditer(content):
            image_alt = match.group(1)
            if image_alt is not None:
                if not image_alt.strip():
                    errors.append(f"{relative_name}: image has empty alt text")
                raw_target = match.group(2)
            else:
                raw_target = match.group(3)

            parsed = urlsplit(raw_target)
            if parsed.scheme or raw_target.startswith("#"):
                continue
            target = unquote(parsed.path)
            if not target:
                continue

            resolved = markdown_file.parent
            for part in Path(target).parts:
                if part in {"", "."}:
                    continue
                resolved = (
                    resolved.parent
                    if part == ".."
                    else resolve_nfc(resolved / part)
                )
            resolved = resolved.resolve()
            try:
                resolved.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(
                    f"{relative_name}: link escapes repository: {raw_target}"
                )
            else:
                if not resolved.exists():
                    errors.append(
                        f"{relative_name}: missing relative link: {raw_target}"
                    )

        for match in BANNED.finditer(content):
            if not is_negated_claim(content, match.start()):
                errors.append(f"{relative_name}: banned claim phrase")

        for match in BAD_SNM.finditer(content):
            if not is_negated_claim(content, match.start()):
                errors.append(
                    f"{relative_name}: unqualified validated-SNM statement"
                )

    for path in ROOT.rglob("*"):
        if not path.is_file() or any(
            part in {".git", ".venv", "__pycache__"} for part in path.parts
        ):
            continue

        if path.suffix.lower() in {
            ".png",
            ".jpg",
            ".jpeg",
            ".webp",
            ".gif",
            ".svg",
        }:
            if path.stat().st_size > 500_000:
                errors.append(
                    f"{path.relative_to(ROOT)}: image exceeds 500 KB"
                )

        if path.suffix.lower() == ".svg":
            try:
                root = ET.parse(path).getroot()
                tags = {
                    node.tag.rsplit("}", 1)[-1] for node in root.iter()
                }
                if not {"title", "desc"}.issubset(tags):
                    errors.append(
                        f"{path.relative_to(ROOT)}: SVG missing title/desc"
                    )
            except ET.ParseError as exc:
                errors.append(
                    f"{path.relative_to(ROOT)}: malformed SVG XML: {exc}"
                )

    if errors:
        print(f"Repository QA FAILED: {len(errors)} issue(s)")
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    print(
        "Repository QA PASS: inspected "
        f"{len(markdown)} Markdown files and all image assets"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
