"""Gaussian-blurred wall check with a separately discovered four-period solution."""
import json
from pathlib import Path
import runpy
import socket
import time
import numpy as np
from scipy.optimize import brentq

root=Path(__file__).resolve().parent
ef=runpy.run_path(str(root/"wall-erf.py"))
ef["Wall"].objective.__globals__["wall_avg"]=ef["orbital_wall"]
relax=ef["relax"]
prior=json.loads((root/"wall-erf.json").read_text())["depths"]
seed=next(r for r in json.loads((root/"wall-incommensurate.json").read_text())["runs"]
          if r["M"]==4 and r["target"]==8 and r["w"]==.09)
began=time.monotonic()
out=dict(host=socket.gethostname(),source_seed=dict(M=4,target=8,original_logistic_w=.09,
                initial_energy=seed["energy"]),depths=[])
olddepth={}
for case in prior:
    H=case["H"]
    old1=[r for r in case["runs"] if r["M"]==1]
    old7=[r for r in case["runs"] if r["M"]==4]
    history={}
    def get(D):
        if D not in history:
            g={}
            candidates=[(abs(d-D),r["alternative"]) for d,r in history.items()]
            if H!=14:candidates+= [(abs(d-D),r["alternative"]) for d,r in olddepth.items()]
            candidates.append((abs(D-1.)+.005,seed))
            for label,pool in [("primitive",old1),("first",old7)]:
                near=min(pool,key=lambda r:abs(r["d10_90_over_lB"]-D))
                g[label]=near if near["d10_90_over_lB"]==D else relax(H,D,near["M"],near)
            g["alternative"]=relax(H,D,4,min(candidates,key=lambda x:x[0])[1])
            history[D]=g
        return history[D]
    def diff(D):
        g=get(float(D))
        return g["alternative"]["energy"]-g["primitive"]["energy"]
    for D in (1.,1.06,1.1,1.12,1.124,1.13,1.14,1.17,1.2,.96,.9,.8,.7,.6,.5,.4,.3,.2,.1,0.):
        g=get(D)
        print(H,D,diff(D),g["alternative"]["energy"]-g["first"]["energy"],flush=True)
    a,b=next((a,b) for a,b in zip(sorted(history)[:-1],sorted(history)[1:]) if diff(a)*diff(b)<0)
    x=brentq(diff,a,b,xtol=1.5e-7)
    def reconstructed_gap(D):
        r=get(float(D))
        return r["alternative"]["energy"]-r["first"]["energy"]
    dd=sorted(history)
    switches=[brentq(reconstructed_gap,left,right,xtol=5e-7)
              for left,right in zip(dd[:-1],dd[1:]) if reconstructed_gap(left)*reconstructed_gap(right)<0]
    direct=[]
    for D in sorted(set([0.,1.,1.1,1.12,case["crossing_d10_90_over_lB"],x,1.13,1.2]+switches)):
        group=get(D)
        for label,r in group.items():
            d=ef["check"](r)
            direct.append(dict(D=D,branch=label,**d))
    row=dict(H=H,crossing_alternative_primitive=x,crossing_original_primitive=case["crossing_d10_90_over_lB"],
             source_bracket=[a,b],crossings_alternative_first=switches,direct_checks=direct,
             runs=[dict(d10_90_over_lB=d,**history[d]) for d in sorted(history)])
    out["depths"].append(row)
    olddepth=history
    out["elapsed_seconds"]=time.monotonic()-began
    (root/"wall-erf-registry.json").write_text(json.dumps(out,separators=(",",":"))+"\n")
    print("cross",H,x,flush=True)
