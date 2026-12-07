"""Continue the primitive, seven-seeded and new eight-seeded trials in softness and depth."""
import argparse
import json
from pathlib import Path
import runpy
import time

import numpy as np
from scipy.optimize import brentq

HERE=Path(__file__).resolve().parent
base=runpy.run_path(str(HERE/"wall-incommensurate.py"))


def save(path,data):
    tmp=path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data,separators=(",",":"))+"\n")
    tmp.replace(path)


def surface_fourier(row,unpack,T,ys):
    mul=round(T/row["T"])
    js=np.arange(-int(6*T)-5,int((ys[-1]+6)*T)+5)
    c=np.zeros(len(js),complex)
    fit=js%mul==0
    c[fit]=np.sqrt(mul)*unpack(row,js[fit]//mul)
    g=c*np.exp(-np.pi*(ys[:,None]-(js[None,:]/T+row["zeta"]/row["P"]))**2)
    return np.array([np.sqrt(2)/T*np.sum(g[:,n:]*g[:,:-n].conj(),axis=1) if n else
                     np.sqrt(2)/T*np.sum(abs(g)**2,axis=1) for n in range(1+int(np.ceil(4*T)))])


def characterize(row,api,check):
    T=row["T"]
    h=surface_fourier(row,api["unpack"],T,np.linspace(0,4,101))
    wt=np.ones(h.shape[1]); wt[[0,-1]]=.5
    power=np.sum(abs(h[1:])**2*wt,axis=1)
    n=int(np.argmax(power))+1
    prof=check(row)
    roots=prof.visible_zeros(lo=0.,hi=3.8,threshold=.1)
    # Fixed physical cuts allow comparisons even when a row is corrugated.
    edges=[.55,1.48,2.43,3.36]
    first=[r[1] for r in roots if edges[0]<=r[1]<edges[1]]
    return dict(leading_harmonic=n,leading_harmonic_share=float(power[n-1]/power.sum()),
                roots=roots,band_edges=edges,
                roots_per_band=[sum(a<=r[1]<b for r in roots) for a,b in zip(edges,edges[1:])],
                first_band_range=[min(first),max(first)] if first else [],
                realspace=prof.check(panelsize=.25))


def run(src):
    api=runpy.run_path(str(src/"wall-challenge.py"))
    check=runpy.run_path(str(HERE/"optical-wall-check.py"))["Profile"]
    crossing=json.loads((src/"wall-crossing.json").read_text())["runs"]
    raw=json.loads((HERE/"wall-incommensurate.json").read_text())["runs"]
    fresh=next(r for r in raw if r["M"]==4 and r["target"]==8 and r["w"]==.09)
    origins={"primitive":[r for r in crossing if r["M"]==1],
             "seven_seeded":[r for r in crossing if r["M"]==4],
             "eight_seeded":[fresh]}
    path=HERE/"wall-incommensurate-branches.json"
    series=HERE/"wall-incommensurate-series.json"
    data=json.loads(path.read_text()) if path.exists() else {"runs":[],"crossings":[]}
    clock=time.perf_counter()
    def persist():
        save(path,data)
        simple=[{k:r[k] for k in ["w","M","width","branch","energy","grad_inf","registry_gradient",
                                  "leading_harmonic","leading_harmonic_share","roots_per_band",
                                  "first_band_range"]} for r in data["runs"]]
        save(series,{"runs":sorted(simple,key=lambda s:(s["width"],s["w"],s["branch"])),
                     "crossings":data["crossings"]})
    for H in [14,22,30]:
        wgrid=[.09,.08,.07,.05,.025,0.,.095,.09645,.10,.11,.12,.15] if H==14 else [
            .09,.08,.07,0.,.095,.09645,.10,.11,.12,.15]
        if H==30:
            wgrid=[.09,.095,.096,.09645,.10]
        def solve_at(label,w):
            allrows=[r for r in data["runs"] if r["branch"]==label]
            for r in allrows:
                if r["width"]==H and abs(r["w"]-w)<1e-10:
                    return r
            same=[r for r in allrows if r["width"]==H]
            lower=[r for r in allrows if r["width"]<H]
            sources=origins[label]+lower+same
            # If two source records are equally close use the later, deeper one.
            prev=min(reversed(sources),key=lambda r:abs(r["w"]-w))
            obj=api["Wall"](fresh["P"],1 if label=="primitive" else 4,H,w)
            guess=obj.start(0.,0,0.,prev)
            res=base["solve"](obj,guess,api)
            out=base["info"](obj,res,w)
            out.update(width=H,branch=label)
            out.update(characterize(out,api,check))
            data["runs"].append(out); persist()
            return out
        def diff(pair,w):
            l,r=pair
            return solve_at(l,float(w))["energy"]-solve_at(r,float(w))["energy"]
        pairs=[("eight_seeded","primitive"),("eight_seeded","seven_seeded"),("seven_seeded","primitive")]
        for w in wgrid:
            rows=[solve_at(label,w) for label in origins]
            print(H,w,[(r["branch"],round(r["energy"],10),r["leading_harmonic"],r["roots_per_band"]) for r in rows],flush=True)
        for pair in pairs:
            grid=sorted(wgrid)
            for a,b in zip(grid,grid[1:]):
                ga,gb=diff(pair,a),diff(pair,b)
                if ga*gb>=0 or min(abs(ga),abs(gb))<2e-9:
                    continue
                root=brentq(lambda x:diff(pair,x),a,b,xtol=2e-8)
                obj=dict(width=H,first=pair[0],second=pair[1],bracket=[a,b],root=float(root))
                if obj not in data["crossings"]:
                    data["crossings"].append(obj)
                # All three energies at crossings support a lower-envelope plot.
                for label in origins: solve_at(label,root)
                persist()
                print("CROSS",obj,flush=True)
    data["elapsed_seconds"]=time.perf_counter()-clock
    persist()


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--source",type=Path,default=HERE)
    run(parser.parse_args().source)
