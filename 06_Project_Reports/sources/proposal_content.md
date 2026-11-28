# 22 — VLSI Research Proposal

## Design and Stability Analysis of 6T SRAM Cells Using CMOS Circuit Simulation

**Applicant:** L S Hari Prasad  
**Programme:** Third-year undergraduate, Electrical and Electronics Engineering  
**Institution:** Saveetha Institute of Medical and Technical Sciences (SIMATS), Chennai, India  
**Expected graduation:** May 2028

## Abstract

This proposal outlines a reproducible circuit-simulation study of a conventional six-transistor SRAM bit cell, focusing on hold stability, read disturbance, writeability and device-strength trade-offs. The proposed work will begin by validating the circuit topology and baseline model, then develop separate full-cell testbenches for hold-mode and read-mode noise margins and a clearly defined writeability metric. A numerical analysis workflow will construct butterfly curves and extract maximum-square SNM with explicit interpolation and convergence checks. A controlled sizing investigation will examine pull-down/access and pull-up/access strength ratios and supply-voltage dependence. The existing portfolio contains educational LTspice files using generic Level-1 MOSFET models. These are not calibrated process models; the current files do not yet establish validated full-cell HSNM, RSNM or WSNM. The research therefore proposes methods and hypotheses rather than claiming completed numerical outcomes. The work will remain simulation-based unless a legitimate PDK and fabrication/measurement access are separately obtained.

## 1. Background

![Conventional 6T SRAM cell](../../docs/assets/6t_sram_concept.png)

*Figure 1. Functional 6T SRAM bit-cell architecture; conceptual illustration.*

Static RAM bit cells store data through positive feedback. The conventional 6T cell uses two cross-coupled CMOS inverters and two access transistors. Its design involves competing requirements: strong pull-down devices help prevent read disturb; access devices must be strong enough for write access; pull-up devices support data retention but can oppose writing. The Static Noise Margin (SNM) provides a useful measure of the cell's ability to tolerate DC noise under specified bias conditions.

## 2. Problem statement

A small educational set of LTspice experiments exists, but several current testbenches are insufficient for cell-level stability claims. One butterfly exercise is a single inverter with a behavioral mirror, the hold DC sweep is decoupled from the full cell, and the read sweep forces a storage node. A scientifically defensible stability study needs correct full-cell transfer characteristics under hold/read conditions, a validated numerical extraction method and evidence that the circuit is operating as intended.

## 3. Research gap

The literature establishes SRAM stability metrics and the sensitivity of SNM to device parameters, supply voltage, temperature and variation. The portfolio-level gap is narrower and practical: implement a transparent, reproducible educational flow that moves from a correctly biased transistor-level cell to exported numerical data, a verified butterfly representation and an independently checked margin calculation. This proposal does not claim a new device architecture or a foundry-calibrated result.

## 4. Objectives

1. Verify the conventional six-device topology and body connections.
2. Develop distinct, full-cell HSNM and RSNM extraction testbenches.
3. Define and implement a writeability metric with clear sign and threshold conventions.
4. Validate the butterfly construction and maximum-square algorithm using synthetic/analytic test cases before use on circuit data.
5. Investigate the effect of pull-down/access and pull-up/access strength ratios.
6. Examine supply-voltage sensitivity within the limits of the selected model.
7. Publish netlists, logs, raw/exported data, scripts, plots and limitations for reproducibility.

## 5. Research questions

- How do the hold- and read-mode transfer characteristics differ for the same 6T cell under defined bitline and wordline conditions?
- How does the pull-down-to-access strength ratio influence read stability in the selected model?
- How does pull-up-to-access strength influence writeability?
- How sensitive are the extracted metrics to supply voltage and numerical resolution?
- Which parts of the result are robust to the educational model's assumptions, and which require a foundry-calibrated model?

## 6. Literature review

Seevinck, List and Lohstroh introduced a widely cited analytical and simulation method for static-noise margin analysis of MOS SRAM cells, relating stability to device parameters and supply voltage (IEEE Journal of Solid-State Circuits, 1987, DOI 10.1109/JSSC.1987.1052809). Calhoun and Chandrakasan studied SNM variation in subthreshold 65 nm SRAM and examined sizing, supply voltage, temperature and threshold variation (IEEE Journal of Solid-State Circuits, 2006, DOI 10.1109/JSSC.2006.873215). Their results motivate treating nominal SNM and statistical robustness as separate questions. Pavlov and Sachdev provide a book-length treatment of CMOS SRAM circuit design, cell stability, parametric test and process-aware SRAM design (Springer, 2008, DOI 10.1007/978-1-4020-8363-1). Calhoun and Chandrakasan's ESSCIRC 2005 paper discusses SNM analysis for subthreshold SRAM (DOI 10.1109/ESSC.2005.1541635).

The above publications are established literature. They do not validate the applicant's current netlists or imply that the present generic models reproduce any cited technology.

## 7. Proposed methodology

![Mode-specific stability testbench conditions](../../docs/assets/snm_testbench_modes.png)

*Figure 2. Proposed hold/read/writeability conditions; no simulation result is implied.*

![Butterfly and maximum-square SNM concept](../../docs/assets/snm_max_square_method.png)

*Figure 3. Schematic SNM geometry; not measured VTC data.*

### 7.1 Topology and baseline verification

Use a conventional 6T cell with two cross-coupled inverters and two NMOS access transistors. Audit gate, drain, source and body connections; identify all voltage sources; confirm both stored polarities and static operating points. Retain the current generic Level-1 cell as a teaching baseline, with its parameters clearly stated.

### 7.2 Hold stability

Set WL low and define the hold bitline bias. Use a complete cell and a documented transfer/noise-injection strategy to obtain both inverter characteristics. Do not equate an isolated inverter VTC mirrored by coordinate exchange with full-cell HSNM. Verify both stable lobes and calculate the limiting largest square.

### 7.3 Read stability

Precharge both bitlines to the specified initial high level and assert WL for read bias. Obtain the two cell transfer characteristics under read loading using a validated testbench. Check whether the read disturb shifts the low storage node and whether the stored state remains stable. Extract RSNM only after validating the curve construction and geometric calculation.

### 7.4 Writeability

Define a write metric explicitly, such as a write trip point or N-curve-based write margin, and document polarity and sign convention. Simulate both write polarities where the testbench permits. Do not infer WSNM from a hold/read butterfly.

### 7.5 Transistor sizing

Vary pull-down/access and pull-up/access device strength parameters in controlled sweeps. Compare metrics at fixed model, supply and temperature, and record the full parameter grid. Geometry ratios may be reported as geometry ratios, but transistor current ratios require operating-point conditions and model-based current evaluation.

### 7.6 Numerical analysis and validation

Export tabular data and use a scripted pipeline for cleaning, interpolation, coordinate transformation, plotting and square search. Unit tests will cover known analytic curves, square containment and convergence with sampling density. Results will be checked independently against a plot or second calculation. The algorithm currently present in the repository is exploratory and must not be used for result reporting until these tests pass.

## 8. Circuit architecture

The proposed core is a conventional 6T bit cell. Peripheral blocks may be represented in simplified form for precharge, differential write drive and observation. The project does not currently target a complete SRAM array or custom sense amplifier.

## 9. Simulation environment

Baseline evidence is from LTspice 26.0.1 for Windows at 27 °C. Several netlists use VDD = 1.8 V, NMOS W/L = 2 µm/0.18 µm and PMOS W/L = 1 µm/0.18 µm, with generic Level-1 models. The baseline environment in the current automation session lacks both ngspice and LTspice executables, so proposed validation runs remain NOT YET RUN until executed on an installed simulator.

## 10. Device model selection and justification

Generic Level-1 MOSFET models may be used for initial learning because their equations and parameters are accessible. Their limitations must be explicit: no foundry calibration, inadequate predictive short-channel representation for modern nodes, no statistical mismatch model, and no guaranteed accurate parasitic/leakage/corner behavior. A foundry PDK is preferable for process-relevant results, but only when a legitimate model deck and permitted access are provided. No PDK access is claimed in this proposal.

## 11. HSNM, RSNM and write-stability analyses

HSNM and RSNM will be extracted from correctly biased cell transfer curves with verified common coordinates and a validated maximum-square method. Writeability will use a separately selected and documented metric. For all three, raw/exported data, scripts, plots, logs, model assumptions and tolerances will be archived. No numerical outcomes are claimed at proposal stage.

## 12. Expected outcomes and hypotheses

Expected deliverables are verified netlists, reproducible analysis scripts, test coverage for geometric extraction, parameter-sweep datasets, technical plots and documentation. Hypotheses to test include: increasing pull-down strength relative to access strength tends to improve read stability in a conventional 6T cell; increasing access strength relative to pull-up strength can improve writeability but may affect read stability; supply voltage changes stability margins. These are literature-informed hypotheses, not established results of this project. Actual trends and magnitudes must be measured in simulation and checked for the chosen models.

## 13. Limitations

The initial work is educational and model-limited. It does not establish advanced process-node behavior, statistical yield, Monte Carlo mismatch, full PVT characterization, layout parasitics, extracted interconnect, silicon measurement, foundry access or fabricated SRAM. If simulator execution is unavailable, netlists and commands can be prepared, but results remain NOT YET RUN.

## 14. Future scope

Future extensions may compare conventional 6T cells with read-decoupled 7T/8T/10T variants, assist techniques, low-voltage operation, subthreshold design, array/periphery effects and process-variation-aware sizing. Such work requires suitable models and a separately scoped methodology.

## 15. Proposed timeline

| Period | Activity | Output |
|---|---|---|
| Weeks 1–2 | Literature review and baseline topology audit | Referenced background and verified netlist map |
| Weeks 3–4 | Hold-mode testbench design and validation | HSNM-ready circuit and exported traces |
| Weeks 5–6 | Read-mode testbench design and validation | RSNM-ready circuit and exported traces |
| Weeks 7–8 | Writeability metric and testbench | Defined write margin data |
| Weeks 9–10 | Sizing and supply sweeps | Parameterized datasets |
| Weeks 11–12 | Analysis algorithm tests and result verification | Validated post-processing code and plots |
| Weeks 13–14 | Report, proposal and portfolio documentation | Final reproducible technical package |

## References

1. E. Seevinck, F. J. List and J. Lohstroh, “Static-noise margin analysis of MOS SRAM cells,” *IEEE Journal of Solid-State Circuits*, vol. 22, no. 5, pp. 748–754, 1987. DOI: 10.1109/JSSC.1987.1052809.
2. B. H. Calhoun and A. P. Chandrakasan, “Static Noise Margin Variation for Sub-threshold SRAM in 65-nm CMOS,” *IEEE Journal of Solid-State Circuits*, vol. 41, no. 7, pp. 1673–1679, 2006. DOI: 10.1109/JSSC.2006.873215.
3. A. Pavlov and M. Sachdev, *CMOS SRAM Circuit Design and Parametric Test in Nano-Scaled Technologies*. Springer, 2008. DOI: 10.1007/978-1-4020-8363-1.
4. B. H. Calhoun and A. P. Chandrakasan, “Analyzing Static Noise Margin for Sub-threshold SRAM in 65nm CMOS,” ESSCIRC 2005, pp. 363–366. DOI: 10.1109/ESSC.2005.1541635.

## Evidence status and expected outcomes

The established literature provides methods and prior analysis of SRAM noise margin. This project has not yet generated a validated full-cell HSNM, RSNM, or WSNM result. Those are proposed experiments, not outcomes. The historical 0.6442 V remains a mirrored single-inverter VTC estimate only.

| Proposed result | Status |
|---|---|
| Hold-mode full-cell butterfly and HSNM | NOT YET RUN |
| Read-mode full-cell butterfly and RSNM | NOT YET RUN |
| Write margin / write trip point | NOT YET RUN |
| Cell-ratio and pull-up-ratio sweep | NOT YET RUN |
| VDD sensitivity sweep | NOT YET RUN |

All proposed simulations currently use generic educational Level-1 models in the supplied netlists. No foundry PDK, process node, silicon validation, or fabrication data is claimed.
