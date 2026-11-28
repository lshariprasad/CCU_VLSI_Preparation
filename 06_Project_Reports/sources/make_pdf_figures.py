#!/usr/bin/env python3
"""Render authored SVG diagrams as vector PDFs and 300-dpi PNGs."""
from pathlib import Path
import cairosvg
ROOT=Path(__file__).resolve().parents[2]
ASSETS=ROOT/'docs/assets'
for svg in ASSETS.glob('*.svg'):
 cairosvg.svg2pdf(url=str(svg),write_to=str(svg.with_suffix('.pdf')))
 cairosvg.svg2png(url=str(svg),write_to=str(svg.with_suffix('.png')),scale=3)
 print('rendered',svg.name)
