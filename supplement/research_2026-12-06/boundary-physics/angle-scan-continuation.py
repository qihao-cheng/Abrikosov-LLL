"""Track doubled-period reconstructed branches across wall widths and orientations."""
from pathlib import Path
import importlib.util
import hashlib
import json
import math
import time

import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("scan", HERE/"angle-scan.py")
scan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scan)


def transfer(old, wall, tau):
    """Interpolate each residue separately after removing the bulk chirp."""
    assert wall.M == old["M"] == 2
    oldtau = scan.geometry(old["m"],old["n"])[2]
    js = np.arange(old["j0"], old["j0"]+len(old["c_re"]))
    c = np.asarray(old["c_re"]) + 1j*np.asarray(old["c_im"])
    a = old["zeta"]
    adjusted = np.zeros(wall.na,complex)
    for residue in (0,1):
        mask = js%2==residue
        dst = wall.ids%2==residue
        center = (js[mask]+2*a)/old["T"]
        chirp = np.exp(1j*np.pi*float(oldtau)*(js[mask]/2)**2)
        profile = c[mask]/chirp
        target = (wall.ids[dst]+2*a)/wall.T
        background = math.sqrt(2) if residue==0 else 0.
        adjusted[dst] = np.interp(target,center,profile,left=0j,right=background)*np.exp(
            1j*np.pi*float(tau)*(wall.ids[dst]/2)**2)
    return np.r_[adjusted.real,adjusted.imag,a]


def main():
    path = HERE/"angle-scan-continuation.json"
    source = HERE/"angle-scan-data.json"
    base=json.loads(source.read_text())["runs"]
    out=json.loads(path.read_text()) if path.exists() else {
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), "runs":[]}
    # Start with the lower reconstruction found in the hard-wall deep strip,
    # then follow it towards the soft walls, trying alternative registries.
    grid = ([(3,2,w,14) for w in (0.,.1,.2,.35,.5)]
            + [(3,2,w,10) for w in (0.,.2,.5)]
            + [(m,n,w,14) for m,n in ((2,1),(3,1)) for w in (0.,.2,.5)]
            + [(3,2,w,20) for w in (0.,.2,.5)]
            + [(3,1,0.,20),(3,1,0.,10)])
    for m,n,w,H in grid:
        key=dict(m=m,n=n,w=w,width=H,M=2)
        matches=lambda r: all(r[k]==v for k,v in key.items())
        existing=[r for r in out["runs"] if matches(r)]
        if existing and min(r["projected_gradient"] for r in existing) <= 5e-7:
            continue
        t0=time.perf_counter()
        _,_,tau,P,angle=scan.geometry(m,n)
        scan.strip.bulk=scan.chirp(tau)
        wall=scan.strip.Wall(P,2,H,w)
        archive=base+out["runs"]
        guesses=[]
        def add_prior(label, choices, cross=False):
            if not choices:
                return
            old=min(choices, key=lambda r:r["energy"])
            z=(transfer(old,wall,tau) if cross else wall.start(0.,0,0.,old))
            guesses.append((f"{label}: ({old['m']},{old['n']}) H={old['width']} w={old['w']}",z))
        add_prior("same case", [r for r in archive if matches(r)])
        add_prior("same angle and softness", [r for r in archive if r["m"]==m and r["n"]==n and r["M"]==2 and r["w"]==w])
        add_prior("hard reconstructed", [r for r in archive if r["m"]==3 and r["n"]==2 and r["M"]==2 and r["w"]==0.],cross=(m,n)!=(3,2))
        nearest=[r for r in archive if r["m"]==m and r["n"]==n and r["M"]==2 and r["w"]!=w]
        if nearest:
            wd=min(abs(r["w"]-w) for r in nearest)
            add_prior("nearby softness", [r for r in nearest if abs(abs(r["w"]-w)-wd)<1e-8])
        if (m,n)!=(3,2):
            add_prior("other direction",[r for r in archive if r["m"]==3 and r["n"]==2 and r["M"]==2 and r["w"]==w],True)
        for seed,a,noise in [(19413,.41,.31),(47811,.82,.57)]:
            guesses.append((f"noise {seed}/{a}/{noise}",wall.start(a,seed,noise)))
        seen=set()
        reps=[]
        for lab,z in guesses:
            k=z.tobytes()
            if k in seen: continue
            seen.add(k)
            reps.append((lab,scan.solve(wall,z)))
        lab,best=min(reps,key=lambda p:p[1].fun)
        for polish in range(3):
            if scan.projected_norm(best) <= 2e-7:
                break
            refined=scan.solve(wall,best.x)
            reps.append((f"polish {polish+1}",refined))
            if refined.fun > best.fun:
                break
            lab,best=f"polish {polish+1}",refined
        c=best.x[:wall.na]+1j*best.x[wall.na:2*wall.na]
        odd=wall.ids%2!=0
        y=(wall.ids+2*best.x[-1])/wall.T
        result=dict(**key,angle_deg=angle,P=P,T=wall.T,zeta=float(best.x[-1]),
                    j0=int(wall.ids[0]),c_re=c.real.tolist(),c_im=c.imag.tolist(),
                    energy=float(best.fun),winner=lab,projected_gradient=scan.projected_norm(best),
                    odd_mass_per_length=float(np.sum(np.abs(c[odd])**2)/wall.T),
                    odd_mass_past_three=float(np.sum(np.abs(c[odd&(y>3)])**2)/wall.T),
                    elapsed_seconds=time.perf_counter()-t0,
                    repetitions=[dict(label=l,energy=float(o.fun),gradient=scan.projected_norm(o),
                                      steps=int(o.nit),success=bool(o.success)) for l,o in reps])
        out["runs"]=[r for r in out["runs"] if not matches(r)]+[result]
        out["final_script_sha256"]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        scan.record(path,out)
        print((m,n),w,H,round(result["energy"],10),result["odd_mass_per_length"],
              result["projected_gradient"],round(result["elapsed_seconds"],2),flush=True)


if __name__=="__main__":
    main()
