# Full-cell RSNM testbench

**Status: NOT YET RUN.** No numerical RSNM is reported.

The historical Experiment 2E deck directly forces storage node Q with an ideal voltage source while the latch remains cross-coupled. This constrained-node sweep is not a pair of independently measured physical inverter-half transfer characteristics in common coordinates, and is not accepted as validated RSNM extraction.

The replacement left/right decks retain both inverter halves and both access devices, set WL = VDD and BL = BLB = VDD, and break the feedback at the inverter-gate inputs using independent DC sources. Sweep QIN and QBIN separately, export both responses, and map them into common Q/QB coordinates. Confirm simulator operation and coordinate mapping before interpreting an extracted margin.

| Parameter | Value |
|---|---:|
| VDD / WL / BL / BLB | 1.8 V / 1.8 V / 1.8 V / 1.8 V |
| NMOS W/L | 2 µm / 0.18 µm |
| PMOS W/L | 1 µm / 0.18 µm |
| Model | Generic Level-1 |
| Temperature | 27 °C |
| Sweep | 0–1.8 V, 1 mV |
| Simulator | ngspice or LTspice; NOT YET RUN |

```bash
ngspice -b -o rsnm_left.log -r rsnm_left.raw full_cell_rsnm_left.cir
ngspice -b -o rsnm_right.log -r rsnm_right.raw full_cell_rsnm_right.cir
```

No full-cell RSNM value is currently available.