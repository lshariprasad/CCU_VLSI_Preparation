#!/usr/bin/env python3
"""Calculate SRAM SNM geometry from two VTC polylines in common coordinates.

Rotate x-y by 45 degrees: u=(x-y)/sqrt(2), v=(x+y)/sqrt(2).
The vertical VTC gap in v is the diagonal of the inscribed square, so the
square side is abs(delta_v)/sqrt(2). Evaluate u<0 and u>0 lobes separately;
the smaller peak is the SNM geometry estimate. This does not validate circuit
topology, testbench bias, or coordinate mapping.
"""
import numpy as np

def rotated_lobe_margins(x1,y1,x2,y2,n=4001):
    pairs=[]
    for x,y in ((x1,y1),(x2,y2)):
        x=np.asarray(x,float);y=np.asarray(y,float)
        m=np.isfinite(x)&np.isfinite(y);x=x[m];y=y[m]
        if len(x)<3: raise ValueError("Each VTC requires at least three points")
        u=(x-y)/np.sqrt(2.0);v=(x+y)/np.sqrt(2.0)
        order=np.argsort(u);u=u[order];v=v[order]
        uu,inv=np.unique(u,return_inverse=True)
        vv=np.array([np.mean(v[inv==i]) for i in range(len(uu))])
        if len(uu)<3: raise ValueError("Insufficient unique rotated coordinates")
        pairs.append((uu,vv))
    lo=max(pairs[0][0].min(),pairs[1][0].min())
    hi=min(pairs[0][0].max(),pairs[1][0].max())
    if hi<=lo: raise ValueError("VTCs have no common rotated-coordinate interval")
    uq=np.linspace(lo,hi,n)
    v1=np.interp(uq,*pairs[0]);v2=np.interp(uq,*pairs[1])
    side=np.abs(v1-v2)/np.sqrt(2.0)
    left=uq<0;right=uq>0
    lm=float(np.max(side[left])) if left.any() else 0.0
    rm=float(np.max(side[right])) if right.any() else 0.0
    il=int(np.argmax(np.where(left,side,-np.inf))) if left.any() else 0
    ir=int(np.argmax(np.where(right,side,-np.inf))) if right.any() else 0
    return {
      "left_lobe":{"snm_v":lm,"u_at_peak_v":float(uq[il]) if left.any() else None},
      "right_lobe":{"snm_v":rm,"u_at_peak_v":float(uq[ir]) if right.any() else None},
      "snm_v":min(lm,rm),
      "method":"45-degree rotated VTC gap; square side = abs(delta_v)/sqrt(2)",
      "grid_points":int(n),
      "status":"GEOMETRY_ONLY_REQUIRES_VALIDATED_FULL_CELL_VTCS_AND_MODE_BIAS"
    }

def calculate_snm(x1,y1,x2,y2,grid_n=4001):
    return rotated_lobe_margins(x1,y1,x2,y2,n=grid_n)
