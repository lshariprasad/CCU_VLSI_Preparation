# Experiment 2E — Read-mode stability study

**Status: historical forced-node DC sweep is not accepted as validated RSNM; full-cell RSNM is NOT YET RUN.**

The historical deck sets WL=VDD and BL=BLB=VDD, but directly forces storage node Q while the feedback loop remains coupled. That constrained-node sweep does not provide two independent physical half-cell transfer characteristics in a clearly defined common coordinate system. It cannot justify a numerical RSNM claim.

A replacement methodological scaffold is in `../../RSNM/`. It retains read bias WL=VDD and BL=BLB=VDD while breaking the inverter gate feedback at a defined interface and recording the physical inverter response. It must be completed as a paired-curve extraction and simulator-validated before reporting RSNM.

| Parameter | Value |
|---|---:|
| VDD / WL / BL / BLB | 1.8 V / 1.8 V / 1.8 V / 1.8 V |
| NMOS W/L | 2 µm / 0.18 µm |
| PMOS W/L | 1 µm / 0.18 µm |
| Models | Generic Level-1 |
| Temperature | 27 °C in historical log |
| Sweep | Historical: 0–1.8 V, 1 mV |
| Simulator | LTspice 26.0.1 in historical log |

No numerical RSNM is currently reported.

## Evidence status legend

Evidence labels used in this directory are defined in the [repository glossary](../../docs/GLOSSARY.md#evidence-status-legend). Historical artefacts are retained source material; scripted checks validate software only; proposed work has not been run; planned work has no corresponding run.
