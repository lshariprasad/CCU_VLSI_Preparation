# SRAM SNM Analysis Scripts

These utilities process exported CSV/TSV or basic ASCII real raw data, compute a 45-degree rotated-coordinate VTC-gap estimate, and create butterfly PNG/PDF plots. They do not validate the input testbench topology or bias. Only use them with reviewed full-cell curves in common coordinates.

## Installation

```bash
python -m pip install -r requirements.txt
```

## Export and parse

Binary LTspice raw data should be exported to CSV/TSV using the simulator. Basic ASCII real raw is supported by the parser. Example:

```bash
python extract_vtc.py exported_data.txt --output normalized.csv
```

## SNM method

Rotate coordinates using u=(x−y)/√2 and v=(x+y)/√2. The transformed vertical gap is the square diagonal; side length = |Δv|/√2. Evaluate u<0 and u>0 lobes separately, then use the smaller maximum. Check sampling convergence and independently validate curve mapping.

## Plot

```bash
python plot_butterfly.py butterfly.csv --x1 Q --y1 QB --x2 QB2 --y2 Q2 --output ../../Butterfly_Curves/hold
```

Produces PNG at 300 dpi, vector PDF and JSON summary. The output status is a geometry estimate only and does not establish physical HSNM/RSNM.

## Tests

```bash
python -m unittest discover -s . -p 'test_*.py' -v
```

The synthetic test uses two analytically defined parabolic curves in the rotated coordinate system. It validates geometry math only, not any transistor simulation.