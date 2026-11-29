# SRAM VTC and SNM analysis scripts

## Purpose

Python utilities for exported table parsing and rotated-coordinate SNM geometry. They do not run SPICE or validate circuit bias.

## Contents

| File | What it is | Evidence status |
|---|---|---|
| [extract_vtc.py](extract_vtc.py) | CSV/TSV and basic ASCII real-raw parser | SCRIPT |
| [snm_max_square.py](snm_max_square.py) | Rotated-coordinate lobe calculation | SCRIPT; synthetic data test only |
| [plot_butterfly.py](plot_butterfly.py) | Plotting helper for user-supplied curves | SCRIPT |
| [test_extract_vtc.py](test_extract_vtc.py) | Parser tests | SCRIPTED CHECK |
| [test_snm_max_square.py](test_snm_max_square.py) | Rotated-curve tests | SCRIPTED CHECK |
| [requirements.txt](requirements.txt) | Runtime Python dependencies | SOFTWARE INPUT |
| [run_all.sh](run_all.sh) / [run_all.ps1](run_all.ps1) | Platform test runners | SCRIPT |

## Input-format specification

- CSV or TSV, one header row followed by numeric rows.
- Header labels are case-sensitive and retained as column names.
- Existing parser ignores blank lines and lines beginning with `#` or `;`.
- Basic ASCII real raw is supported; binary LTspice raw is not. Export binary raw to CSV/TSV in LTspice before parsing.
- Retain native sample values, column names, units and sweep/time values. Do not smooth or resample measurements.

Example from repository root:

```bash
python 02_SRAM_SNM/Analysis_Scripts/extract_vtc.py "02_SRAM_SNM/Experiment 2D Hold Static Noise Margin (SNM) Analysis of a 6T SRAM Cell Using LTspice/04_Hold_SNM_VTC.txt" --output /tmp/vtc.csv --columns VSW "V(qb)" "V(qin)"
```

## SNM method

The numerical routine transforms each curve using u=(x−y)/√2 and v=(x+y)/√2. It calculates a transformed vertical gap for each half-plane and returns the smaller lobe value. The result is geometry-only. Input curves must first be independently validated and placed in common coordinates.

## Tests and reproduction

```bash
python -m unittest discover -s 02_SRAM_SNM/Analysis_Scripts -p "test_*.py" -v
python -m pytest 02_SRAM_SNM/Analysis_Scripts -q
```

These commands do not invoke a SPICE simulator.

## Evidence status legend

See [Glossary](../../docs/GLOSSARY.md#evidence-status-legend).

[Back to root](../../README.md) · [Previous: SNM overview](../README.md) · [Next: HSNM decks](../HSNM/README.md)