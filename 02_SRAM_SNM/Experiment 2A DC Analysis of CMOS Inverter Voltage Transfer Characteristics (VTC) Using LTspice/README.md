# Experiment 2A — CMOS Inverter VTC

**Status: historical LTspice run artifacts are present.**

The netlist is one CMOS inverter with NMOS W/L = 2 µm / 0.18 µm and PMOS W/L = 1 µm / 0.18 µm. It sweeps VIN from 0 V to 1.8 V with a 1 mV step using generic Level-1 MOSFET models. Historical log/raw/PNG/observations are retained.

| Setting | Value |
|---|---:|
| VDD | 1.8 V |
| NMOS W/L | 2 µm / 0.18 µm |
| PMOS W/L | 1 µm / 0.18 µm |
| Model | Generic Level-1 |
| Temperature | 27 °C in historical log |
| Sweep | 0–1.8 V, 1 mV |
| Simulator | LTspice 26.0.1 in historical log |

This is an inverter VTC, not an SRAM butterfly or SNM result. The historical observation places its switching transition near 0.75 V; this is a qualitative observation from the archived experiment, not a new result.

## Evidence status legend

Evidence labels used in this directory are defined in the [repository glossary](../../docs/GLOSSARY.md#evidence-status-legend). Historical artefacts are retained source material; scripted checks validate software only; proposed work has not been run; planned work has no corresponding run.
