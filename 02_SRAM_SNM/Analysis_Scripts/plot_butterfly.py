#!/usr/bin/env python3
"""Plot two common-coordinate VTC curves and their 45-degree SNM squares."""
import argparse,csv,json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from snm_max_square import calculate_snm

def main():
 p=argparse.ArgumentParser()
 p.add_argument("csv",type=Path);p.add_argument("--x1",required=True);p.add_argument("--y1",required=True)
 p.add_argument("--x2",required=True);p.add_argument("--y2",required=True)
 p.add_argument("--output",type=Path,required=True);p.add_argument("--grid",type=int,default=4001)
 p.add_argument("--title",default="SRAM butterfly — validate source bias before interpreting SNM")
 a=p.parse_args()
 with a.csv.open(newline="",encoding="utf-8-sig") as f:
  rows=list(csv.DictReader(f))
 cols={k:np.asarray([float(r[k]) for r in rows]) for k in (a.x1,a.y1,a.x2,a.y2)}
 result=calculate_snm(cols[a.x1],cols[a.y1],cols[a.x2],cols[a.y2],a.grid)
 fig,ax=plt.subplots(figsize=(7,6),constrained_layout=True)
 ax.plot(cols[a.x1],cols[a.y1],lw=2,color="#0072B2",label="VTC 1")
 ax.plot(cols[a.x2],cols[a.y2],lw=2,color="#D55E00",label="VTC 2 (common coordinates)")
 ax.set(xlabel="Voltage X (V)",ylabel="Voltage Y (V)",title=a.title)
 ax.grid(True,alpha=.28);ax.set_aspect("equal",adjustable="box");ax.legend()
 a.output.parent.mkdir(parents=True,exist_ok=True)
 fig.savefig(a.output.with_suffix(".png"),dpi=300);fig.savefig(a.output.with_suffix(".pdf"));plt.close(fig)
 a.output.with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
 print(json.dumps(result,indent=2))
if __name__=="__main__":main()
