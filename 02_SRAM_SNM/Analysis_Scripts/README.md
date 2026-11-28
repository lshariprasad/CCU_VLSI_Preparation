# SRAM SNM Analysis Scripts

These utilities process exported CSV/TSV or basic ASCII real raw data, calculate left/right lobe margins after a 45-degree coordinate rotation, and plot VTC curves with both candidate SNM squares. They do not validate the input testbench topology or bias. Only use them with reviewed full-cell curves in common coordinates.

## Installation

```bash
python -m pip install -r requirements.txt
```

## Export and parse

Binary LTspice raw data should first be exported to CSV/TSV using the simulator. Basic ASCII real raw data (including SPICE continuation lines) are supported by the parser.

```bash
python extract_vtc.py exported_data.txt --output normalized.csv
```

## SNM method

Rotate coordinates using u=(x-y)/sqrt(2) and v=(x+y)/sqrt(2). The transformed vertical gap is the diagonal of a square; side length = abs(delta_v)/sqrt(2). Evaluate u<0 and u>0 lobes separately, then use the smaller maximum. Check sampling convergence and independently validate curve mapping. The algorithm returns a geometry estimate only.

## Plot

```bash
python plot_butterfly.py butterfly.csv --x1 Q --y1 QB --x2 QB2 --y2 Q2 --output ../../Butterfly_Curves/hold
```

Produces PNG at 300 dpi, vector PDF and JSON summary. The plot includes left/right candidate squares when both lobes exist. The data source must already be mapped into common coordinates. The output does not establish physical HSNM/RSNM unless the topology and mode bias have been validated independently.

## Tests

```bash
python -m unittest discover -s . -p 'test_*.py' -v
```

Tests include CSV/TSV import, basic ASCII raw continuation-line import and an analytically defined rotated-parabola geometry case. They are not transistor simulation results.