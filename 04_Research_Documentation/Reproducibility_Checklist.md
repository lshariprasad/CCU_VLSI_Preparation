# Reproducibility checklist

Complete one record for every simulator-derived result. A value is not reportable until its source, simulator, model, run log, numerical data and plotting procedure can be independently identified.

- [ ] Simulator name, exact version, operating system and run date
- [ ] Model card text, model source/licence and model revision
- [ ] Netlist path, SHA-256 and repository commit hash
- [ ] Exact simulator command and analysis directives
- [ ] Simulator log retained and reviewed for warnings/errors
- [ ] Raw waveform retained; identify binary/ASCII format
- [ ] CSV/TSV export retained with header, units, sweep/time points and export settings
- [ ] Analysis script path and script commit hash
- [ ] Plot generated from committed export; exact source path in caption
- [ ] Circuit topology and mode bias conditions reviewed independently
- [ ] Sweep direction, initial state and convergence dependence recorded
- [ ] Result scope labelled: inverter-only, half-cell, full-cell, array or macro
- [ ] Limitations, failed attempts and deviations documented

## Evidence status legend

See [Glossary](../docs/GLOSSARY.md#evidence-status-legend).

[Back to root](../README.md) · [Methodology](Methodology.md) · [Validation audit](Validation_Audit.md)