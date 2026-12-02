# Experiment 2C — Single-Inverter VTC with Behavioural Mirror

**Scope:** one physical CMOS inverter plus a behavioural voltage source that mirrors its output. This is not a complete 6T SRAM butterfly and does not produce a validated SNM result.

The legacy netlist contains one NMOS/PMOS inverter and a behavioral source implementing a reflected output. The historical title "Actual SRAM Butterfly Curve" overstates the circuit scope; this README states its actual scope while preserving the legacy file path for backward compatibility.

| Setting | Value |
|---|---:|
| VDD | 1.8 V |
| NMOS W/L | 2 µm / 0.18 µm |
| PMOS W/L | 4 µm / 0.18 µm |
| Model | Generic Level-1 |
| Temperature | 27 °C in historical log |
| Sweep | 0–1.8 V, 1 mV |
| Simulator | LTspice 26.0.1 in historical log |

No HSNM, RSNM or WSNM value is reported from this experiment.

## Evidence status legend

Evidence labels used in this directory are defined in the [repository glossary](../../docs/GLOSSARY.md#evidence-status-legend). Historical artefacts are retained source material; scripted checks validate software only; proposed work has not been run; planned work has no corresponding run.
