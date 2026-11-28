#!/usr/bin/env python3
"""Plot two VTC curves and draw the left/right 45-degree SNM squares.

Input CSV must contain both curves already mapped into common coordinates.
The calculated values are geometric estimates only; source circuit bias and
coordinate mapping must be reviewed independently before calling them HSNM or
RSNM. The plotted figures are only as valid as their input CSV.
"""
import argparse
import csv
import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from snm_max_square import calculate_snm


def square_vertices(lobe):
    """Return square vertices transformed back into original x-y axes."""
    u = lobe["u_at_peak_v"]
    v_top = lobe["v1_at_peak_v"]
    v_bottom = lobe["v2_at_peak_v"]
    v_center = lobe["center_v"]
    if u is None or v_top is None or v_bottom is None:
        return None
    diagonal = abs(v_top - v_bottom)
    uv = np.array([
        [u, v_top],
        [u + diagonal / 2.0, v_center],
        [u, v_bottom],
        [u - diagonal / 2.0, v_center],
        [u, v_top],
    ])
    x = (uv[:, 0] + uv[:, 1]) / np.sqrt(2.0)
    y = (uv[:, 1] - uv[:, 0]) / np.sqrt(2.0)
    return x, y


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--x1", required=True)
    parser.add_argument("--y1", required=True)
    parser.add_argument("--x2", required=True)
    parser.add_argument("--y2", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--grid", type=int, default=4001)
    parser.add_argument("--title", default="SRAM butterfly — verify full-cell bias before interpreting SNM")
    args = parser.parse_args()

    with args.csv.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))
    names = (args.x1, args.y1, args.x2, args.y2)
    for name in names:
        if not rows or name not in rows[0]:
            raise SystemExit(f"Column {name!r} not found in {args.csv}")
    columns = {name: np.asarray([float(row[name]) for row in rows]) for name in names}
    result = calculate_snm(columns[args.x1], columns[args.y1],
                           columns[args.x2], columns[args.y2], args.grid)

    figure, axis = plt.subplots(figsize=(7.2, 6.2), constrained_layout=True)
    axis.plot(columns[args.x1], columns[args.y1], lw=2.0,
              color="#0072B2", label="VTC 1")
    axis.plot(columns[args.x2], columns[args.y2], lw=2.0,
              color="#D55E00", label="VTC 2 (common coordinates)")
    for key, label, color in (
        ("left_lobe", "Left-lobe square", "#009E73"),
        ("right_lobe", "Right-lobe square", "#CC79A7"),
    ):
        vertices = square_vertices(result[key])
        if vertices is not None:
            axis.plot(*vertices, "--", lw=1.8, color=color,
                      label=f"{label}: {result[key]['snm_v']:.5g} V")
    axis.set(xlabel="Voltage X (V)", ylabel="Voltage Y (V)", title=args.title)
    axis.grid(True, alpha=0.28)
    axis.set_aspect("equal", adjustable="box")
    axis.legend(loc="best")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(args.output.with_suffix(".png"), dpi=300)
    figure.savefig(args.output.with_suffix(".pdf"))
    plt.close(figure)
    result["input_csv"] = str(args.csv)
    result["plot_status"] = "DATA_DERIVED_GEOMETRY_ONLY_REQUIRES_VALIDATED_FULL_CELL_VTCS"
    args.output.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
