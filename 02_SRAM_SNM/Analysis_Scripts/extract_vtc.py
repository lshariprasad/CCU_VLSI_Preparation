#!/usr/bin/env python3
"""Convert exported LTspice/ngspice CSV/TSV or basic ASCII raw data to CSV.

Binary LTspice raw data are not decoded here: export required traces in the
simulator first. Basic ASCII real ngspice raw files are supported.
"""
from __future__ import annotations
import argparse,csv,re
from pathlib import Path
import numpy as np

def read_table(path: Path):
    lines=[x for x in path.read_text(encoding="utf-8-sig",errors="replace").splitlines()
           if x.strip() and not x.lstrip().startswith(("#",";"))]
    if not lines: raise ValueError("No table data")
    delim="\t" if "\t" in lines[0] else "," if "," in lines[0] else None
    if delim is None: raise ValueError("Expected comma- or tab-separated export")
    rows=list(csv.reader(lines,delimiter=delim))
    headers=[h.strip().strip('"') for h in rows[0]]
    cols={h:[] for h in headers}
    for row in rows[1:]:
        if len(row)!=len(headers): continue
        try: values=[float(v.strip().strip('"')) for v in row]
        except ValueError: continue
        for h,v in zip(headers,values): cols[h].append(v)
    out={k:np.asarray(v,dtype=float) for k,v in cols.items()}
    if not out or not any(len(v) for v in out.values()): raise ValueError("No numeric data rows")
    return out

def read_ascii_raw(path: Path):
    text=path.read_text(encoding="ascii",errors="strict")
    if "Binary:" in text or "Flags: real" not in text:
        raise ValueError("Only ASCII real raw is supported; export binary LTspice raw to CSV/TSV")
    mv=re.search(r"No\. Variables:\s*(\d+)",text); mp=re.search(r"No\. Points:\s*(\d+)",text)
    if not (mv and mp): raise ValueError("Malformed raw header")
    nv,npnt=int(mv.group(1)),int(mp.group(1))
    vs=re.search(r"Variables:\s*\n(.*?)\nValues:",text,re.S)
    ds=re.search(r"Values:\s*\n(.*)",text,re.S)
    if not (vs and ds): raise ValueError("Missing Variables/Values sections")
    names=[]
    for ln in vs.group(1).splitlines():
        p=ln.split()
        if len(p)>=3: names.append(p[1])
    if len(names)!=nv: raise ValueError("Variable count mismatch")
    vals=[]
    for ln in ds.group(1).splitlines():
        p=ln.split()
        if len(p)>=2:
            try: vals.append(float(p[-1]))
            except ValueError: pass
    if len(vals)!=nv*npnt: raise ValueError("Point count mismatch or complex raw format")
    a=np.asarray(vals).reshape(npnt,nv)
    return {name:a[:,i] for i,name in enumerate(names)}

def load(path:Path):
    return read_ascii_raw(path) if path.suffix.lower()==".raw" else read_table(path)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",type=Path);p.add_argument("--output",type=Path,required=True)
    p.add_argument("--columns",nargs="*")
    a=p.parse_args();data=load(a.input);keys=a.columns or list(data)
    missing=[k for k in keys if k not in data]
    if missing: raise SystemExit(f"Missing columns {missing}; available: {list(data)}")
    n=min(len(data[k]) for k in keys);a.output.parent.mkdir(parents=True,exist_ok=True)
    with a.output.open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f);w.writerow(keys)
        for i in range(n): w.writerow([f"{data[k][i]:.12g}" for k in keys])
    print(f"Wrote {n} rows to {a.output}")
if __name__=="__main__":main()
