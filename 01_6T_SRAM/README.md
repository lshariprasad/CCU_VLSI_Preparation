# 6T SRAM Cell — Write, Hold, Precharge and Read Study

Historical LTspice transient experiment for a conventional six-transistor SRAM cell. The netlist topology contains two cross-coupled CMOS inverters and two NMOS access devices. Historical LTspice log/raw/PNG artifacts are retained at their original paths.

## Circuit diagram

![6T SRAM cell](../docs/assets/6t_sram_concept.svg)

[SVG](../docs/assets/6t_sram_concept.svg) · [PDF](../docs/assets/6t_sram_concept.pdf) · [PNG](../docs/assets/6t_sram_concept.png)

## Circuit and baseline parameters

| Parameter | Value in historical deck |
|---|---:|
| Cell | 6T SRAM |
| VDD | 1.8 V |
| NMOS W/L | 2 µm / 0.18 µm |
| PMOS W/L | 1 µm / 0.18 µm |
| Model | Generic Level-1 NMOS/PMOS |
| Temperature | 27 °C in historical log |
| Switch Ron/Roff | 10 Ω / 1 GΩ |
| Switch Vt/Vh | 0.9 V / 0.05 V |
| BL capacitance | 20 fF per bitline |
| Transient interval | 0–16 ns |
| Maximum timestep | 5 ps |
| Simulator | LTspice 26.0.1 (historical log) |

## Timing encoded in source

The PWL sources schedule a write interval (WL/WE high), a hold interval (WL low), precharge control (PRE high), and read interval (WL high, WE low). These are intended operations encoded by the sources, not measured outcomes.

## Validation status

The historical transient log reports simulation completion and that the operating point was skipped per the transient/UIC setup. It does not contain numeric node voltages. The original `.raw` is binary LTspice waveform data and has not been independently decoded in this work.

| Behavior | Status |
|---|---|
| Q/QB write flip | NOT YET VERIFIED |
| Hold retention | NOT YET VERIFIED |
| BL/BLB precharge | NOT YET VERIFIED |
| Read bitline differential | NOT YET VERIFIED |
| Q/QB/BL/BLB at exact times | NOT YET EXTRACTED |

Do not infer successful write/read from the PWL schedule, screenshot or completed solver log. A measured-values table must come from an exported numerical waveform with exact time points and column names recorded.

## Circuit diagrams

See the Circuit_Design folder for conceptual vector diagrams. They are explanatory assets, not transistor-level layout or foundry schematics.

## Reproduction

Open the historical `6T_SRAM_Write_Read_Hold.cir` in LTspice and run transient analysis. On Windows, adapt this batch command to the actual installation:

```powershell
& "$env:LOCALAPPDATA\Programs\ADI\LTspice\LTspice.exe" -b .\01_6T_SRAM\6T_SRAM_Write_Read_Hold.cir
```

Export V(Q), V(QB), V(WL), V(BL), V(BLB), V(WE) and V(PRE) to CSV/TSV and retain the exported data, log and plots with the experiment.

## Limitations

Generic Level-1 models are educational and not a foundry PDK. The circuit does not include mismatch statistics, PVT corner characterization, realistic layout parasitics or a sense amplifier. A transient sequence is not an SNM extraction.
