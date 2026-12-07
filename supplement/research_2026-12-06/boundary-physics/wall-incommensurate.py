"""Test other optical-wall terminations near the crossing of two 30-degree branches."""
import argparse
import hashlib
import json
import platform
from pathlib import Path
import runpy
import time

import numpy as np
import scipy
from scipy.optimize import minimize

HERE=Path(__file__).resolve().parent


def canonical(obj,z,unpack):
    shift=int(np.floor(z[-1]))
    if not shift:
        return z.copy()
    tmp=dict(j0=int(obj.ids[0]),M=obj.M,c_re=z[:obj.na],c_im=z[obj.na:-1])
    c=unpack(tmp,obj.ids-shift*obj.M)*np.exp(1j*np.pi*(shift*obj.ids/obj.M-shift**2/2))
    return np.r_[c.real,c.imag,z[-1]-shift]


def solve(obj,z,api):
    # With free registry, the optimizer can continue smoothly across a unit-cell boundary.
    free=minimize(obj.objective,z,jac=True,method="L-BFGS-B",
                  options={"ftol":1.2e-14,"gtol":3e-8,"maxcor":17,"maxiter":1100})
    res=api["opt"](obj,canonical(obj,free.x,api["unpack"]),1400)
    if max(abs(res.jac))>4e-7:
        retry=minimize(obj.objective,res.x,jac=True,method="L-BFGS-B",
                       options={"ftol":4e-15,"gtol":2e-8,"maxcor":20,"maxiter":2000})
        res=api["opt"](obj,canonical(obj,retry.x,api["unpack"]),1800)
    return res


def info(obj,res,w):
    z=res.x
    c=z[:obj.na]+1j*z[obj.na:-1]
    yc=(obj.ids+obj.M*z[-1])/obj.T
    mask=(yc>=-1)&(yc<=4)
    return dict(angle=30,width=14.,P=obj.P,T=obj.T,M=obj.M,w=w,
                zeta=float(z[-1]),j0=int(obj.ids[0]),energy=float(res.fun),
                c_re=c.real.tolist(),c_im=c.imag.tolist(),
                grad_inf=float(max(abs(res.jac))),registry_gradient=float(res.jac[-1]),
                off_primitive_mass=float(np.sum(abs(c[(obj.ids%obj.M!=0)&mask])**2)/np.sum(abs(c[mask])**2)))


def run(src):
    files=["wall-solver.py","wall-challenge.py","wall-crossing.json","wall-data.json"]
    api=runpy.run_path(str(src/"wall-challenge.py"))
    crossings=json.loads((src/"wall-crossing.json").read_text())["runs"]
    endpoints=json.loads((src/"wall-data.json").read_text())["runs"]
    path=HERE/"wall-incommensurate.json"
    data=json.loads(path.read_text()) if path.exists() else {
        "python":platform.python_version(),"numpy":np.__version__,"scipy":scipy.__version__,
        "source_sha256":{f:hashlib.sha256((src/f).read_bytes()).hexdigest() for f in files},
        "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),"runs":[]}
    near={}
    for w in (.09,.10):
        old=min((r for r in endpoints if r["angle"]==0 and r["width"]==14 and r["M"]==1),
                key=lambda r:abs(r["w"]-w))
        obj=api["Wall"](old["P"],1,14,w)
        near[w]=info(obj,solve(obj,obj.start(0.,0,0.,old),api),w)
    for M,target in [(7,12),(3,5),(4,6),(4,8)]:
        for w in (.09,.10):
            if any(r["M"]==M and r["w"]==w and r["target"]==target for r in data["runs"]):
                continue
            start=time.perf_counter()
            branches={k:next(r for r in crossings if r["M"]==k and abs(r["w"]-w)<1e-8)
                      for k in (1,4)}
            far=branches[1]
            obj=api["Wall"](far["P"],M,14,w)
            seeds=[("primitive",obj.start(0.,0,0.,far))]
            if M==4:
                seeds.append(("known seven-row branch",obj.start(0.,0,0.,branches[4])))
            for depth,thickness,dx,phase in [(1.15,.23,0.,0.),(2.25,.26,.46,0.),
                                             (3.1,.47,.29,1.3),(5.0,.49,.16,-1.3)]:
                seeds.append((f"target {target}, depth {depth}, thickness {thickness}, dx {dx}, phase {phase}",
                              api["profile"](obj,far,near[w],target,depth,thickness,dx,phase)))
            for old in data["runs"]:
                if old["M"]==M and old["target"]==target and old["w"]!=w:
                    # Testing a reconstructed continuation even when the primitive was best is essential.
                    if old["lowest_off_primitive"] is not None:
                        seeds.append(("continued reconstructed branch",obj.start(0.,0,0.,old["lowest_off_primitive"])))
            sols=[]
            for label,z in seeds:
                res=solve(obj,z,api)
                d=info(obj,res,w)
                sols.append((label,d,int(res.nit),bool(res.success)))
                gain=d["energy"]-min(v["energy"] for v in branches.values())
                if gain< -2e-7:
                    print("LOWER",M,target,w,label,d["energy"],gain,d["grad_inf"],flush=True)
            best=min(sols,key=lambda s:s[1]["energy"])
            recs=[s for s in sols if s[1]["off_primitive_mass"]>.005]
            result=dict(best[1],target=target,best_seed=best[0],
                        primitive=float(branches[1]["energy"]),seven_on_four=float(branches[4]["energy"]),
                        lowest_off_primitive=min(recs,key=lambda s:s[1]["energy"])[1] if recs else None,
                        trials=[dict(label=l,energy=d["energy"],gradient=d["grad_inf"],
                                     off_primitive=d["off_primitive_mass"],nit=nit,success=ok)
                                for l,d,nit,ok in sols],seconds=time.perf_counter()-start)
            data["runs"].append(result)
            tmp=path.with_suffix(".tmp")
            tmp.write_text(json.dumps(data,separators=(",",":"))+"\n")
            tmp.replace(path)
            print("BEST",M,target,w,best[0],result["energy"],
                  result["energy"]-min(result["primitive"],result["seven_on_four"]),
                  result["grad_inf"],round(result["seconds"],2),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--source",type=Path,default=HERE)
    run(p.parse_args().source)
