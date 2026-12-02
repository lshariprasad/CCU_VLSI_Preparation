# Hold static noise margin decks

## Purpose

Proposed hold-mode inverter-half DC sweep decks. They have not been run or validated.

## Contents

| File | What it is | Evidence status |
|---|---|---|
| [full_cell_hsnm_left.cir](full_cell_hsnm_left.cir) | Sweep the left inverter input | PROPOSED / NOT YET RUN |
| [full_cell_hsnm_right.cir](full_cell_hsnm_right.cir) | Sweep the complementary inverter input | PROPOSED / NOT YET RUN |

## How to reproduce

There is no simulation result to reproduce. Open each deck in LTspice and verify device operating points, fixed-input loading, and paired-curve coordinate mapping before interpreting any outputs.

## Limitations

Declared hold bias is WL=0 and BL=BLB=VDD. Both inverter halves and both access devices are present; the unswept input source is fixed at 0 V. This arrangement requires simulator validation and independent review of the resulting common-coordinate transfer curves.

## Evidence status legend

See [Glossary](../../docs/GLOSSARY.md#evidence-status-legend).

[Back to root](../../README.md) · [Previous: analysis scripts](../Analysis_Scripts/README.md) · [Next: RSNM](../RSNM/README.md)