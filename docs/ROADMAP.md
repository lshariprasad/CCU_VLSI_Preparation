# P9 research roadmap

This roadmap maps the present educational repository to the proposed project stages. It records repository evidence, not project completion.

| Stage | Status | Evidence and entry condition |
|---|---|---|
| Baseline 6T cell and functional checks | In progress | Generic Level-1 LTspice models, a CMOS inverter VTC and a 6T hold-mode transient were studied. Main transient node behaviour remains NOT YET VERIFIED. |
| Stability extraction | Not started | Full-cell HSNM, RSNM and WSNM are NOT YET RUN / NOT VALIDATED. |
| VDD and fin-count sweeps | Not started | Sizing and VDD optimisation are NOT YET RUN. No fin-based model is present. |
| PVT and Monte Carlo | Not started | No foundry PDK, statistical model cards or corresponding runs. |
| Power gating | Not started | No virtual-VDD rail, header switch or simulation has been implemented. |
| Assist techniques | Not started | No wordline/bitline assist implementation or evaluation exists. |

The present work is preparation using generic Level-1 MOSFET models; it contains no 16-nm FinFET or power-gating results.

[Back to root](../README.md) · [Methodology](../04_Research_Documentation/Methodology.md) · [Validation audit](../04_Research_Documentation/Validation_Audit.md)
