"""Continue the two sharp-wall 30 degree branches through small logistic widths."""
from pathlib import Path
import argparse
import json
import runpy
import socket
import time
import numpy as np
from scipy.optimize import brentq, minimize

api=runpy.run_path(str(Path(__file__).with_name("wall-challenge.py")))
Wall,opt=api["Wall"],api["opt"]
roots=api["roots_and_density"]

def main(width,output):
    start=time.monotonic()
    baseline=Path("wall-nested.json")
    if not baseline.exists():
        baseline=Path("wall-data.json")
    bulk=next(r for r in json.loads(baseline.read_text())["runs"]
             if (r["angle"],r["w"],r["width"],r["M"])==(30,0,14,1))
    recon=next(r for r in json.loads(Path("wall-challenge.json").read_text())["runs"]
             if (r["angle"],r["w"],r["width"],r["M"])==(30,0,14,4))
    primitives={0.:bulk}
    layers={0.:recon}
    imported={1:[bulk],4:[recon]}
    if width!=14:
        previous=json.loads(Path("wall-crossing.json").read_text())["runs"]
        imported={m:[r for r in previous if r["M"]==m] for m in (1,4)}
        primitives,layers={},{}
    def solve_at(w):
        if w not in layers:
            for M,cache in [(1,primitives),(4,layers)]:
                prev=min(list(cache.values())+imported[M],key=lambda r:abs(r["w"]-w))
                obj=Wall(bulk["P"],M,width,w)
                guess=obj.start(0.,0,0.,prev)
                # First allow the registry to cross a unit-cell endpoint.
                free=minimize(obj.objective,guess,jac=True,method="L-BFGS-B",
                              options={"ftol":5e-15,"gtol":3e-8,"maxcor":20,"maxiter":2100})
                z=free.x.copy()
                shift=int(np.floor(z[-1]))
                if shift:
                    tmp=dict(j0=int(obj.ids[0]),M=M,c_re=z[:obj.na].tolist(),c_im=z[obj.na:-1].tolist())
                    shifted=api["unpack"](tmp,obj.ids-shift*M)*np.exp(
                            1j*np.pi*(shift*obj.ids/M-shift**2/2))
                    z=np.r_[shifted.real,shifted.imag,z[-1]-shift]
                res=opt(obj,z,1900)
                if max(abs(res.jac))>3e-7:
                    res=opt(obj,res.x,2200)
                z=res.x
                c=z[:obj.na]+1j*z[obj.na:-1]; yc=(obj.ids+M*z[-1])/obj.T
                v=(yc>=-1)&(yc<=4)
                r=dict(angle=30,width=width,M=M,P=obj.P,T=obj.T,j0=int(obj.ids[0]),
                       w=w,zeta=z[-1],energy=float(res.fun),c_re=c.real.tolist(),c_im=c.imag.tolist(),
                       projected_grad_inf=float(max(abs(res.jac))),registry_gradient=float(res.jac[-1]),
                       fraction_mass_outside_primitive_rows=float(sum(abs(c[(obj.ids%M!=0)&v])**2)/
                                                                sum(abs(c[v])**2)))
                cache[w]=r
                assert abs(r["registry_gradient"]) < 1e-5,(w,M,r["registry_gradient"])
        diff=layers[w]["energy"]-primitives[w]["energy"]
        print(w,diff,layers[w].get("fraction_mass_outside_primitive_rows",0.),flush=True)
        return diff
    grid=np.r_[0.,np.arange(.01,.131,.01),.15,.175,.20] if width==14 else np.array([0,.09,.10,.2])
    gaps=[solve_at(float(w)) for w in grid]
    brackets=[(a,b) for a,b,g,h in zip(grid[:-1],grid[1:],gaps[:-1],gaps[1:]) if g*h<0]
    crossings=[brentq(solve_at,float(a),float(b),xtol=2e-7) for a,b in brackets]
    data=dict(host=socket.gethostname(),elapsed_seconds=time.monotonic()-start,
              width=width,brackets=brackets,crossings=crossings,
              runs=[r for x in sorted(layers) for r in (primitives[x],layers[x])])
    Path(output).write_text(json.dumps(data,separators=(",",":"))+"\n")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--width",type=float,default=14)
    parser.add_argument("--output",default="wall-crossing.json")
    args=parser.parse_args()
    if args.width!=14 and Path(args.output).name=="wall-crossing.json":
        parser.error("choose a separate output for the width control")
    main(args.width,args.output)
