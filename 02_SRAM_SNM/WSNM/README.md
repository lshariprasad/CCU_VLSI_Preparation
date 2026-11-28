# Write stability / write margin study

**Status: NOT YET RUN.** No write-margin number is reported.

A proposed bitline sweep asserts WL and drives one bitline towards the opposite rail while monitoring Q/QB. Define initial stored polarity, driver impedance, sweep direction and write-trip criterion before simulation. Repeat for both stored polarities. A wordline sweep is an alternative, but the criterion must be stated. Write margin is a writeability metric and must not be inferred from a hold/read butterfly.

| Parameter | Value | Status |
|---|---:|---|
| VDD | 1.8 V | baseline |
| Pull-down/access NMOS W/L | 2 µm / 0.18 µm | baseline |
| Pull-up PMOS W/L | 1 µm / 0.18 µm | baseline |
| Models | Generic Level-1 | baseline |
| Temperature | 27 °C | nominal assumption |
| Bitline sweep | 0–1.8 V, 1 mV proposed | NOT YET RUN |
| Simulator | ngspice or LTspice | NOT YET RUN |

```bash
ngspice -b -o write_margin.log -r write_margin.raw write_margin_bitline_sweep.cir
```

A real state transition must be observed and documented with the source netlist, simulator log, raw data and exported measurements.