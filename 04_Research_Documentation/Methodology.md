# Reproducible Simulation Methodology

## Baseline

Historical logs identify LTspice 26.0.1 for Windows and nominal temperature 27 °C. Several exercises use VDD = 1.8 V, NMOS W/L = 2 µm / 0.18 µm, PMOS W/L = 1 µm / 0.18 µm, and generic Level-1 models:

```spice
.model NM NMOS (LEVEL=1 VTO=0.45 KP=200u LAMBDA=0.02)
.model PM PMOS (LEVEL=1 VTO=-0.45 KP=100u LAMBDA=0.02)
```

These are educational models, not foundry-calibrated compact models. They do not provide predictive short-channel behavior, process/mismatch variation, statistical yield, detailed leakage, PVT corners or layout parasitics.

## Workflow

1. Record source netlist path and commit identifier.
2. Check device terminal connectivity, model names, units and bias sources.
3. Run the declared simulator and record its version and exact command.
4. Preserve logs and raw waveforms.
5. Export traces to CSV/TSV for independent analysis.
6. Generate figures from committed numeric data with the generating script.
7. Report metrics only after validating topology, bias, convergence and extraction assumptions.

## Butterfly and SNM

A butterfly is made from the two cross-coupled inverter transfer characteristics represented in common coordinates. The standard rotated-coordinate transformation is u=(x−y)/√2 and v=(x+y)/√2. The vertical gap between the transformed curves is the diagonal of an inscribed square; the square side is |Δv|/√2. Evaluate both lobes and report the smaller maximum.

The analysis routine is geometry-only: it cannot determine whether the source curves represent a correctly biased full-cell hold or read testbench. Validate topology and common-coordinate mapping independently.

## Reproduction commands

ngspice:

```bash
ngspice -b -o run.log -r run.raw circuit.cir
```

LTspice for Windows (adapt executable path):

```powershell
& "$env:LOCALAPPDATA\Programs\ADI\LTspice\LTspice.exe" -b .\circuit.cir
```

No new SPICE results are claimed until corresponding logs/raw exports are committed.