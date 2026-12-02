# Validation audit: live repository review

**Scope:** static review of the public repository's `main` branch before this upgrade branch was created. The supplied ZIP and research-plan PDF were not attached to this conversation, so their contents and Section 10 wording could not be independently audited. No simulator execution was performed.

## Executive finding

The repository evidences generic Level-1 LTspice model use, a CMOS inverter VTC and a 6T hold-mode transient. Full-cell HSNM, RSNM and WSNM remain NOT YET RUN / NOT VALIDATED. The historical 0.6442 V quantity is a mirrored single-inverter VTC estimate only, not full-cell HSNM. The project has not yet used a foundry 16-nm FinFET PDK or a Cadence flow.

## Six-deck review

Line numbers refer to the unchanged historical deck contents on `main`. The observations below are static review questions and are not simulator-confirmed defects. No deck changes are applied.

| File | Line(s) | Issue / question | Why it matters | Proposed follow-up | Status |
|---|---:|---|---|---|---|
| `01_6T_SRAM/6T_SRAM_Write_Read_Hold.cir` | 8–14, 17–21, 42–43 | WL/WE/PRE have PWL transitions; PRE is asserted during part of the nominal hold interval. | Intended phase labels do not prove successful write, retention, precharge or read behaviour. | Run with LTspice, inspect Q/QB/BL/BLB and export exact samples. | NOT APPLIED - needs simulator validation |
| `02_SRAM_SNM/HSNM/full_cell_hsnm_left.cir` | 7–18 | Both inverter halves and access devices are instantiated; the unswept input is held at 0 V. | The fixed input can constrain the other half and affect the intended complementary curve construction. | Verify device operating points, isolation assumption and common-coordinate mapping. | NOT APPLIED - needs simulator validation |
| `02_SRAM_SNM/HSNM/full_cell_hsnm_right.cir` | 7–17 | Complementary input sweep; the other input is held at 0 V. | Same fixed-state and pairing concern as the left deck. | Review paired curves and state assumptions in simulator. | NOT APPLIED - needs simulator validation |
| `02_SRAM_SNM/RSNM/full_cell_rsnm_left.cir` | 6–17 | WL, BL and BLB are set to VDD; the other inverter input is held at 0 V. | Read disturb depends on stored state and access/pull-down path; a clamped input can change interpretation. | Verify read state and loaded inverter response. | NOT APPLIED - needs simulator validation |
| `02_SRAM_SNM/RSNM/full_cell_rsnm_right.cir` | 6–16 | Complementary input sweep with the other input fixed at 0 V. | Same common-coordinate and read-state concern. | Validate the pair and coordinate mapping. | NOT APPLIED - needs simulator validation |
| `02_SRAM_SNM/WSNM/write_margin_bitline_sweep.cir` | 6–7, 19–20 | The deck combines `.ic` with a `.dc` sweep. LTspice's treatment must be verified; write-trip may also be sweep-direction dependent. | The initial state and hysteresis can determine the observed switching point; a DC operating point may not represent a transient write event. | Confirm simulator semantics; evaluate forward/reverse sweep or a justified transient method. | NOT APPLIED - needs simulator validation |

## Bias review

| Bench | Declared bias | Static reading |
|---|---|---|
| HSNM | WL = 0; BL = BLB = VDD | Hold bias is consistent with access devices disabled. Fixed-input and pair interpretation remain open. |
| RSNM | WL = VDD; BL = BLB = VDD | Nominal read bias is declared. Fixed-input/state loading requires review. |
| WSNM | WL = VDD; one bitline is swept through a resistor; complementary bitline is at VDD | Write stimulus is scaffolded; DC/initial-state/sweep-direction semantics need simulator validation. |

## Historical VTC evidence

The exported file `02_SRAM_SNM/Experiment 2D Hold Static Noise Margin (SNM) Analysis of a 6T SRAM Cell Using LTspice/04_Hold_SNM_VTC.txt` is a decoupled single-inverter VTC. It is not a full-cell butterfly. The exported table has one header and 1,801 numeric points. The corresponding figure must retain the data's original values without smoothing or resampling.

## Required integrity statements

- I used LTspice with generic Level-1 MOSFET models.
- I studied a CMOS inverter VTC and a 6T hold-mode transient.
- Full-cell HSNM, RSNM and WSNM runs are NOT YET RUN / NOT VALIDATED.
- The earlier mirrored-inverter estimate is not a full-cell noise margin.
- I have not yet used a foundry 16-nm FinFET PDK or a Cadence flow.

## Simulator status

No LTspice executable or simulator session was available to this audit. No new deck execution, convergence result, DC sweep, transient waveform or numeric cell stability result is asserted.

## Evidence status legend

See [Glossary](../docs/GLOSSARY.md#evidence-status-legend).

[Back to root](../README.md) · [Methodology](Methodology.md)
