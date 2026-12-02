# SRAM sizing and supply optimisation

## Purpose

Planned controlled studies of cell sizing and supply voltage. **No sweeps have been run.**

## Contents

| File | What it is | Evidence status |
|---|---|---|
| `README.md` | Scope, controlled parameters and entry conditions | PLANNED |
| [P9 roadmap](../docs/ROADMAP.md) | Project stage mapping | PLANNED |

## Planned controlled parameters

| Parameter | Planned variation | Acceptance condition before starting |
|---|---|---|
| Cell ratio (pull-down/access) | Device strength or W/L ratio | Functional hold/read baseline demonstrated and the stability method validated |
| Pull-up ratio (access/pull-up) | Device strength or W/L ratio | Validated hold stability and writeability methodology |
| Access sizing | Access-device W/L | Read-disturb and write-trip benches reviewed and simulator-validated |
| VDD | Supply voltage | Baseline operation and metric extraction repeatable at nominal supply |

No parameter values, optimal ratios or sweep results are asserted.

## How to reproduce

There is no optimisation run to reproduce. Once the acceptance conditions are met, create a controlled sweep deck and record simulator version, model, netlist hash, log, raw data, exported table, script and commit.

## Limitations

Current models are generic Level-1 MOSFETs. No fin-count sweep or foundry process result exists. Sizing and VDD optimisation remain NOT YET RUN.

## Evidence status legend

See [Glossary](../docs/GLOSSARY.md#evidence-status-legend).

[Back to root](../README.md) · [Previous: SNM experiments](../02_SRAM_SNM/README.md) · [Next: research documentation](../04_Research_Documentation/README.md)