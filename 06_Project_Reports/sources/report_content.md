# 18 — VLSI Project Report

## Design and Educational Simulation of a Conventional 6T SRAM Cell

**Author:** L S Hari Prasad  
**Programme:** Electrical and Electronics Engineering, SIMATS, Chennai, India  
**Repository:** `lshariprasad/CCU_VLSI_Preparation`  
**Evidence cutoff:** 28 November 2026

## Abstract

This report documents an undergraduate study of a conventional six-transistor static random-access memory (6T SRAM) bit cell and a set of LTspice experiments concerning CMOS inverter voltage-transfer characteristics and SRAM stability concepts. The repository includes a six-device transient testbench with word-line, write-enable and bitline-precharge controls; single-inverter DC transfer curves; behavioral complementary curves; and attempted hold- and read-mode studies. The baseline model uses generic Level-1 MOSFET equations, an educational 1.8 V supply and nominal transistor dimensions of 2 µm/0.18 µm for NMOS and 1 µm/0.18 µm for PMOS in several experiments. These parameters are verified per deck and are not representative of a foundry process. The audit identifies that the historical 0.6442 V quantity is a mirrored single-inverter VTC estimate, not a validated full-cell 6T SRAM hold static noise margin. The available DC testbenches do not yet produce validated full-cell HSNM or RSNM, and the write/read behavior of the transient waveform has not been independently verified from numerical traces. The report therefore separates existing simulation artifacts from established theory and proposed validation work, and makes no claim of silicon measurement, PDK calibration or advanced-node implementation.

## Introduction to SRAM

Static RAM stores state using a regenerative bistable circuit while power is applied. Unlike DRAM, a conventional SRAM bit does not require periodic refresh to preserve data under its specified static operating conditions. SRAM arrays are used where fast access and integration with logic are important, while cell area and leakage remain design constraints.

## SRAM architecture

![SRAM array and peripheral architecture](../../docs/assets/sram_array_periphery.png)

*Figure 1. Conceptual SRAM macro organization; peripheral blocks are shown for context and are not implemented in the baseline netlist.*

An SRAM macro contains an array of bit cells and peripheral circuitry. A simplified organization includes row decoding and word-line drivers, bit lines and column selection, precharge/equalization devices, write drivers, sense amplifiers and control logic. This repository models a bit cell and simplified external bitline driving; it does not model a complete array or realistic sensing peripheral.

## Conventional 6T SRAM cell

![Conventional 6T SRAM cell](../../docs/assets/6t_sram_concept.png)

*Figure 2. Functional 6T bit-cell relationships and transistor roles.*

The conventional 6T cell consists of two cross-coupled CMOS inverters and two access NMOS devices. The inverter outputs are storage nodes Q and QB. The access devices connect those nodes to BL and BLB when WL is asserted. In the baseline netlist, M1/M3 are pull-down NMOS, M2/M4 are pull-up PMOS, and M5/M6 are access NMOS. NMOS body terminals are connected to ground and PMOS body terminals to VDD.

## CMOS transistor operation

For a long-channel ideal MOSFET, operation is commonly divided into cutoff, triode/linear and saturation regions. For an NMOS with overdrive `VOV = VGS − VTH`, the ideal square-law expressions are:

- Cutoff: `ID ≈ 0` when `VGS ≤ VTH` (ignoring subthreshold current).
- Triode: `ID = μn Cox (W/L) [(VGS−VTH)VDS − VDS²/2]` for `0 ≤ VDS < VOV`.
- Saturation: `ID = (1/2) μn Cox (W/L) (VGS−VTH)²` for `VDS ≥ VOV`, in the ideal long-channel model.

A simple channel-length modulation extension multiplies the saturation current by approximately `(1 + λVDS)`. These equations are first-order textbook models. The repository's Level-1 parameters are simulator model inputs and should not be interpreted as calibrated physical parameters for a specific technology.

## Cross-coupled inverter operation

![Cross-coupled inverter latch](../../docs/assets/cross_coupled_inverters.png)

*Figure 3. Q feeds inverter B; QB feeds inverter A. The outputs are distinct complementary nodes.*

Two inverters connected so each output drives the other input form a bistable latch. The feedback regenerates one of two stable complementary states. In a symmetric cell, Q and QB settle near opposite rails in either stored state. A transition between the stable points occurs through a metastable equilibrium. Mismatch and device strength affect the actual switching behavior, but no statistical mismatch study is included here.

## Hold operation

In hold mode, WL is low and the access devices are intended to be off. The cross-coupled inverters maintain the stored state. The 2D hold transient deck has WL = 0 V and BL = BLB = 1.8 V, which is a suitable nominal isolation bias in the stated idealized setup. Its LTspice log records operating-point convergence. The raw transient output still must be inspected to establish exact node values and retention.

## Read operation

A conventional 6T read begins with BL and BLB precharged and equalized high. WL is then asserted. The side storing a zero provides a discharge path through the access and pull-down devices, causing a small differential voltage to develop on the bitlines. The bitline differential must be sensed before destructive disturbance. The current main deck includes an intended read interval after precharge, but actual differential and storage-node disturbance are not independently verified in this report. The 2E DC sweep directly forces Q; it is not accepted as a validated RSNM method.

## Write operation

For a differential write, write drivers force complementary values on BL and BLB while WL is asserted. The access devices must overpower the cell feedback sufficiently to flip the state. The current transient deck drives BLSRC = 0 V and BLBSRC = 1.8 V during WE and WL assertion. The expected polarity must be checked from Q/QB waveforms; source drive alone does not demonstrate a successful flip. The present report does not state a measured write delay or write margin.

## Static Noise Margin fundamentals

![Butterfly curve and maximum-square method](../../docs/assets/snm_max_square_method.png)

*Figure 4. Schematic geometry only; the curves and squares are not simulation results.*

Static Noise Margin is commonly illustrated by the butterfly formed by two cross-coupled inverter transfer characteristics in a shared coordinate system. The geometric SNM is the side length of the largest square that fits between the two butterfly lobes. The classical method and its circuit stability interpretation are described by Seevinck, List and Lohstroh (1987).

## Hold Static Noise Margin

HSNM is evaluated with the cell in hold bias, typically WL low. The two actual cell transfer characteristics must be obtained under this bias and correctly transformed to the same axes. The existing 2D VTC deck is a decoupled inverter measurement, not a direct full-cell butterfly. Its exported table contains 1,801 points from 0 V to 1.8 V in 1 mV steps and demonstrates an inverter-like falling characteristic. The historical 0.6442 V mirrored-inverter estimate is not validated HSNM.

## Read Static Noise Margin

RSNM is evaluated under read-disturb conditions, typically WL high with BL and BLB initially precharged. The read bias changes the cell transfer curves because the access devices load the storage nodes. The 2E deck uses the intended read-side WL and bitline voltages, but it forces Q with an ideal DC voltage source. A validated full-cell read-noise methodology and numerical RSNM result are not currently available. No RSNM value is reported.

## Write margin concepts

Writeability is distinct from hold/read stability. Possible metrics include write trip point, write margin and N-curve measures. The chosen metric and sign convention must be stated before simulation. No WSNM or write margin is currently implemented or measured in this repository.

## LTspice simulation methodology

![HSNM, RSNM and writeability conditions](../../docs/assets/snm_testbench_modes.png)

*Figure 5. Distinct hold/read/writeability conditions; the new proposed benches remain NOT YET RUN.*

The baseline logs identify LTspice 26.0.1 on Windows, nominal temperature 27 °C, and normal solver. Some logs report warnings that the device width/length values are shorter/narrower than recommended for the Level-1 model. Such warnings should be retained in results metadata. A correct workflow captures the netlist, simulator version, log, raw data, numeric export, plots and post-processing script under the same commit.

## Circuit design and transistor sizing

Several baseline decks use NMOS W/L = 2 µm/0.18 µm and PMOS W/L = 1 µm/0.18 µm. Experiment 2C uses a 4 µm PMOS width and differs from that baseline. In a 6T cell, pull-down-to-access drive (often called cell ratio) influences read stability; pull-up-to-access drive affects writeability. Width ratios alone do not fully characterize strength unless the model and bias conditions are considered. No quantified β/γ strength sweep is included in the present results.

## Butterfly curve construction

1. Obtain the DC transfer characteristic of the first inverter from a defined cell/testbench.
2. Obtain the second inverter characteristic under the same cell bias and with feedback handled in a documented way.
3. Transform the second characteristic by exchanging the appropriate input/output coordinates so both curves share the same axes.
4. Plot the two curves over identical voltage ranges and inspect their two stable lobes.
5. Calculate the largest square that fits inside each valid lobe, accounting for interpolated boundaries.
6. Report the limiting square side length and state the numerical algorithm, grid/interpolation tolerance and convergence check.

Mirroring one isolated inverter VTC by coordinate exchange is an educational approximation under an identical-inverter assumption. It is not equivalent to measuring the complete cell under hold or read bias.

## Maximum-square method

The largest-square construction is a geometric optimization problem. A square can be represented by its center, orientation and side length. A numerically robust implementation must test that the entire square boundary/interior lies within the appropriate lobe, rather than checking only a few visual points. Both butterfly lobes must be evaluated and the limiting margin reported according to the selected definition. Numerical convergence should be tested by increasing sampling density and comparing interpolants. The current script in this repository is explicitly marked exploratory; it is not used to publish a numerical full-cell HSNM/RSNM result.

## Simulation parameters and device models

| Parameter | Baseline value found in several decks | Scope |
|---|---:|---|
| VDD | 1.8 V | Verify each deck |
| NMOS W/L | 2 µm / 0.18 µm | Common model geometry |
| PMOS W/L | 1 µm / 0.18 µm | 2C differs |
| NMOS VTO | 0.45 V | Generic Level-1 parameter |
| PMOS VTO | −0.45 V | Generic Level-1 parameter |
| NMOS KP | 200 µA/V² | Generic Level-1 parameter |
| PMOS KP | 100 µA/V² | Generic Level-1 parameter |
| LAMBDA | 0.02 | Generic model parameter |
| Temperature in baseline logs | 27 °C | Simulator log setting |

## Results and discussion

Existing simulation evidence includes a single-inverter VTC export with 1,801 data points, behavioral complementary curves, an inverter-plus-behavioral-mirror study, a complete 6T hold transient deck with an LTspice log recording operating-point convergence, and an intended 6T write/read/precharge transient deck with a completed LTspice log. The existing export and logs are evidence of simulator execution, not proof of all intended SRAM behaviors. Full-cell HSNM, RSNM and writeability remain unvalidated. The historical 0.6442 V figure is a mirrored single-inverter VTC estimate only.

## Limitations

The project uses generic Level-1 devices and is not calibrated to a foundry. There is no demonstration of a 16 nm FinFET process, PDK, silicon measurement, extracted layout, statistical variability, Monte Carlo mismatch, PVT-corner analysis, detailed leakage, realistic advanced-node short-channel effects, bitline coupling, sense-amplifier behavior or SRAM array. The available execution environment did not contain ngspice or LTspice executables, so no additional simulator runs were performed during this development pass.

## Future improvements

Implement validated full-cell HSNM and RSNM testbenches, define a separate writeability metric, validate numerical geometry algorithms on analytic test cases, run sizing and supply-voltage sweeps with an available simulator, add realistic device models only when properly licensed, and consider read-decoupled 7T/8T/10T architectures as literature-backed future work rather than results of this project.

## Conclusion

The repository provides an educational foundation for studying 6T SRAM cell topology and CMOS inverter transfer characteristics. It needs further testbench and extraction work before it can make numerical claims about full-cell HSNM, RSNM, WSNM or sizing optimization. Preserving this scope is essential for an academically credible technical portfolio.

## References

1. E. Seevinck, F. J. List and J. Lohstroh, “Static-noise margin analysis of MOS SRAM cells,” *IEEE Journal of Solid-State Circuits*, vol. 22, no. 5, pp. 748–754, 1987. DOI: 10.1109/JSSC.1987.1052809.
2. B. H. Calhoun and A. P. Chandrakasan, “Static Noise Margin Variation for Sub-threshold SRAM in 65-nm CMOS,” *IEEE Journal of Solid-State Circuits*, vol. 41, no. 7, pp. 1673–1679, 2006. DOI: 10.1109/JSSC.2006.873215.
3. A. Pavlov and M. Sachdev, *CMOS SRAM Circuit Design and Parametric Test in Nano-Scaled Technologies*. Springer, 2008. DOI: 10.1007/978-1-4020-8363-1.
4. B. H. Calhoun and A. P. Chandrakasan, “Analyzing Static Noise Margin for Sub-threshold SRAM in 65nm CMOS,” ESSCIRC 2005, pp. 363–366. DOI: 10.1109/ESSC.2005.1541635.

## Results status (repository evidence)

| Quantity | Status | Evidence file |
|---|---|---|
| Inverter VTC | Historical LTspice result | `02_SRAM_SNM/Experiment 2A.../01_Inverter_VTC.raw` and `.log` |
| Decoupled inverter VTC | Historical LTspice result; 1,801 exported samples | `02_SRAM_SNM/Experiment 2D.../04_Hold_SNM_VTC.txt` |
| 0.6442 V | Mirrored single-inverter VTC estimate only | `02_SRAM_SNM/Experiment 2D.../04_Hold_SNM_Observations.txt` |
| Full-cell HSNM / RSNM / WSNM | NOT YET RUN / NOT VALIDATED | Proposed benches in `02_SRAM_SNM/HSNM/`, `RSNM/`, `WSNM/` |
| Transient write/read measured node values | NOT YET EXTRACTED | Main binary `.raw` requires simulator export and a committed measurement table |

No new SPICE simulator execution was possible in the build environment: neither ngspice nor LTspice was installed. The included proposed benches are scaffolds and must be parsed, simulated, and validated before reporting any numerical stability margin.
