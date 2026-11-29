# Writeability / write-margin scaffold

## Purpose

Proposed bitline sweep deck. It has not been run or validated.

## Contents

| File | What it is | Evidence status |
|---|---|---|
| [write_margin_bitline_sweep.cir](write_margin_bitline_sweep.cir) | Bitline voltage DC sweep under nominal write bias | PROPOSED / NOT YET RUN |

## How to reproduce

There is no simulation result to reproduce. Review the write-trip definition, initial conditions, sweep direction and LTspice handling of `.ic` during a `.dc` analysis before running.

## Limitations

Declared bias is WL=VDD, BL is driven through a resistor and swept, and BLB is held at VDD. Hysteresis and sweep direction may affect the observed switching threshold. This deck is a scaffold, not a WSNM measurement.

## Evidence status legend

See [Glossary](../../docs/GLOSSARY.md#evidence-status-legend).

[Back to root](../../README.md) · [Previous: RSNM](../RSNM/README.md) · [Next: optimisation](../../03_SRAM_Optimization/README.md)