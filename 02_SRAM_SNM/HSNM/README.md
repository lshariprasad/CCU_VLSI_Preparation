# Full-cell HSNM testbench

**Status: NOT YET RUN.** No full-cell HSNM value is reported.

The two decks retain both physical inverter halves and both access devices while opening the latch feedback at the inverter-gate interface. Independent DC sources drive QIN and QBIN in separate left/right runs. For hold mode, WL = 0 V and BL = BLB = VDD, so the access devices are intended to be off.

| Parameter | Value |
|---|---:|
| VDD | 1.8 V |
| NMOS W/L | 2 µm / 0.18 µm |
| PMOS W/L | 1 µm / 0.18 µm |
| Model | Generic Level-1 |
| Temperature | 27 °C |
| Sweep | 0–1.8 V, 1 mV |
| Simulator | ngspice or LTspice; NOT YET RUN |

Run both decks:

```bash
ngspice -b -o hsnm_left.log -r hsnm_left.raw full_cell_hsnm_left.cir
ngspice -b -o hsnm_right.log -r hsnm_right.raw full_cell_hsnm_right.cir
```

Export both transfer curves and validate their common-coordinate mapping and lobe geometry before extracting a number. The historical 0.6442 V remains a mirrored single-inverter VTC estimate only, not full-cell HSNM.