# Reproducible simulation methodology

## Established baseline

The repository's historical logs identify LTspice 26.0.1 and nominal 27 °C. The main 6T deck uses VDD = 1.8 V, NMOS W/L = 2 µm / 0.18 µm, PMOS W/L = 1 µm / 0.18 µm, and generic Level-1 MOSFET models:

```spice
.model NM NMOS (LEVEL=1 VTO=0.45 KP=200u LAMBDA=0.02)
.model PM PMOS (LEVEL=1 VTO=-0.45 KP=100u LAMBDA=0.02)
```

These model cards are educational. They are not calibrated to a foundry process and do not provide predictive modern short-channel behaviour.

## Functional sequence

The main transient source deck applies a write stimulus, a hold interval with precharge control asserted during part of that interval, a read stimulus and a final hold interval. See [01_6T_SRAM](../01_6T_SRAM/README.md). Intended phases are not proof of the resulting node state. Q/QB/BL/BLB behaviour remains NOT YET VERIFIED and the numerical table remains NOT YET EXTRACTED.

## Butterfly construction and SNM geometry

A butterfly is formed by combining two inverter transfer characteristics in common coordinates. Define rotated coordinates:

`u = (x - y) / √2`, `v = (x + y) / √2`.

The vertical gap `|Δv|` between transformed curves is the diagonal of a square oriented at 45° in the original voltage plane. The square side is `|Δv| / √2`. Determine the largest inscribed square in each lobe and report the smaller lobe's side length.

The script in [Analysis_Scripts](../02_SRAM_SNM/Analysis_Scripts/README.md) performs a numerical geometry operation on supplied curves. It cannot verify the source deck, bias, device topology or coordinate mapping. It must not be used to label a single-inverter VTC as full-cell SNM.

## Evidence-gated run sequence

1. Review literature and state the metric definition.
2. Inspect the 6T netlist and model declarations.
3. Check functional operation under hold/read/write bias.
4. Confirm baseline state behaviour is correct and repeatable.
5. Only then extract stability/writeability metrics.
6. Perform controlled VDD and sizing/fin-count sweeps only after baseline validation.
7. Add PVT/statistical work only with appropriate model support.
8. Introduce power-gating and assist techniques only after a stable baseline exists.
9. Preserve a reproducible research record for each result.

## Reproduction

Analysis scripts and tests are documented under [02_SRAM_SNM/Analysis_Scripts](../02_SRAM_SNM/Analysis_Scripts/README.md). Running those scripts does not execute LTspice. New SPICE work must retain the netlist, log and raw waveform with the simulator version and model card recorded.

## Limitations

No foundry 16-nm FinFET PDK or Cadence flow has been used. Full-cell HSNM, RSNM and WSNM runs are NOT YET RUN / NOT VALIDATED. No VDD optimisation, fin-count sweep, PVT, Monte Carlo, power-gating, assist or silicon result exists.

## Evidence status legend

See [Glossary](../docs/GLOSSARY.md#evidence-status-legend).

[Back to root](../README.md) · [Validation audit](Validation_Audit.md)
