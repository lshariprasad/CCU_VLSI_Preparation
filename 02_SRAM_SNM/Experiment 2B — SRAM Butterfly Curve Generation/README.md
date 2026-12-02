# Experiment 2B — Behavioural Complementary-Curve Illustration

**Status: educational illustration only; not a transistor-level SRAM butterfly and not an SNM measurement.**

## Objective
Generate two complementary inverter-like curves with behavioural voltage sources to learn how a butterfly-style overlay is drawn.

## Circuit scope
The netlist `02_SRAM_Butterfly.cir` contains two behavioural sources:

```spice
B1 Y1 0 V=1.8/(1+exp((V(X)-0.75)/0.04))
B2 Y2 0 V=1.8/(1+exp((0.75-V(X))/0.04))
```

These are logistic functions. They do not model six MOSFETs, cross-coupled latch feedback, access devices, or cell stability under hold/read bias.

## Existing artifacts
- `02_SRAM_Butterfly.cir` — behavioural source netlist
- `02_SRAM_Butterfly.log` — historical LTspice run log
- `02_SRAM_Butterfly.raw` — historical LTspice data
- `02_Complementary_Inverter_Curves.png` — historical plot
- `02_Complementary_Curves_Observations.txt` — experiment observations

## Interpretation
The archived log and plot establish only that the behavioural illustration was run and plotted in LTspice. They do not establish physical SRAM SNM. No HSNM, RSNM, or write-margin value is reported from this experiment.

## Reproduction
Open `02_SRAM_Butterfly.cir` in LTspice and run the DC sweep. Use it only as a behavioural plotting exercise.

## Limitations
The curve centre and transition sharpness are parameters in the behavioural equations, not values extracted from a MOSFET cell. Use Experiments 2D/2E and their future validated full-cell testbenches for stability analysis.

## Evidence status legend

Evidence labels used in this directory are defined in the [repository glossary](../../docs/GLOSSARY.md#evidence-status-legend). Historical artefacts are retained source material; scripted checks validate software only; proposed work has not been run; planned work has no corresponding run.
