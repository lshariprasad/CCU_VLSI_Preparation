# Read static noise margin decks

## Purpose

Proposed read-bias inverter-half DC sweep decks. They have not been run or validated.

## Contents

| File | What it is | Evidence status |
|---|---|---|
| [full_cell_rsnm_left.cir](full_cell_rsnm_left.cir) | Sweep the left inverter input under read bias | PROPOSED / NOT YET RUN |
| [full_cell_rsnm_right.cir](full_cell_rsnm_right.cir) | Sweep the complementary inverter input | PROPOSED / NOT YET RUN |

## How to reproduce

There is no simulation result to reproduce. Validate the read operating point, stored-state interpretation and coordinate mapping in LTspice before calculating any margin.

## Limitations

Declared read bias is WL=VDD and BL=BLB=VDD. The unswept inverter input is fixed at 0 V in each deck; read loading and the validity of the paired curves remain open questions.

## Evidence status legend

See [Glossary](../../docs/GLOSSARY.md#evidence-status-legend).

[Back to root](../../README.md) · [Previous: HSNM](../HSNM/README.md) · [Next: WSNM](../WSNM/README.md)