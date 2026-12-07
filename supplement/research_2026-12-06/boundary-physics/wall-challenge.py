"""Finite-amplitude wetting, interface and random trials for the optical wall."""
from pathlib import Path
import argparse
import json
import runpy
import socket
import sys
import time
import numpy as np
import scipy
from scipy.special import expit
from scipy.optimize import minimize

s=runpy.run_path(str(Path(__file__).with_name("wall-solver.py")))
Wall,unpack,roots_and_density=s["Wall"],s["unpack"],s["roots_and_density"]

def profile(wall,far,near,near_mult,depth,thickness,dx,phase):
    z=wall.start(0.,0,0.,far)
    active=wall.ids
    farc=z[:wall.na]+1j*z[wall.na:2*wall.na]
    zeta=z[-1]
    offset=int(np.rint(near_mult*near["zeta"]-wall.M*zeta))
    yc=(active+wall.M*zeta)/wall.T
    nearc=np.zeros(wall.na,complex)
    mask=(active-offset)%near_mult==0
    nearc[mask]=np.sqrt(near_mult)*unpack(near,(active[mask]-offset)//near_mult)
    nearc*=np.exp(1j*phase-2j*np.pi*dx*yc)
    t=expit((depth-yc)/thickness)
    coeff=farc*(1-t)+nearc*t
    return np.r_[coeff.real,coeff.imag,zeta]

def opt(wall,z,nit):
    return minimize(wall.objective,z,jac=True,method="L-BFGS-B",
                    bounds=[(None,None)]*(len(z)-1)+[(0,1)],
                    options={"ftol":6e-15,"gtol":3e-8,"maxcor":20,"maxiter":nit})

def run(args):
    old=json.loads(Path(args.baseline).read_text())["runs"]
    out=Path(args.output)
    data=json.loads(out.read_text()) if out.exists() else dict(host=socket.gethostname(),
        python=sys.version.split()[0],numpy=np.__version__,scipy=scipy.__version__,
        criterion="finite-amplitude reorientation and strong random perturbations",runs=[])
    began=time.monotonic()
    total=data.get("elapsed_seconds",0.)
    for angle,M,near_mult in [(30,4,7),(0,7,4)]:
        for w in args.walls:
            if any(r["angle"]==angle and r["w"]==w for r in data["runs"]):continue
            far=next(r for r in old if (r["angle"],r["w"],r["width"],r["M"])==(angle,w,14,1))
            near=next(r for r in old if (r["angle"],r["w"],r["width"],r["M"])==(30-angle,w,14,1))
            wall=Wall(far["P"],M,14,w)
            initial=[("unperturbed",wall.start(0.,0,0.,far))]
            # Distinct depths, interface widths, lateral shifts and relative condensate phases.
            for depth,thick,dx,phase in [(1.1,.20,0.,0.),(1.5,.37,.21,1.6),
                     (2.2,.22,.48,0.),(3.,.55,.33,1.1),(4.,.26,.13,-1.3),
                     (5.,.65,.27,2.5),(7.,.33,0.,0.)]:
                name=f"layer-H{depth}-mix{thick}-dx{dx}-phase{phase}"
                initial.append((name,profile(wall,far,near,near_mult,depth,thick,dx,phase)))
            for seed,noise in [(190922,.65),(527101,1.35),(68709,2.15)]:
                z=wall.start(0.,seed,0.,far)
                rng=np.random.default_rng(seed)
                y=(wall.ids+M*z[-1])/wall.T
                e=noise*np.exp(-((y-1.4)/2.1)**2)
                z[:wall.na]+=e*rng.standard_normal(wall.na)
                z[wall.na:2*wall.na]+=e*rng.standard_normal(wall.na)
                initial.append((f"random-{seed}-{noise}",z))
            prior=[r for r in data["runs"] if r["angle"]==angle]
            if prior:
                nn=min(prior,key=lambda r:abs(r["w"]-w))
                initial.append((f"continuation-w{nn['w']}",wall.start(0.,1,0.,nn)))
            sols=[]
            for name,z in initial:
                res=opt(wall,z,args.iterations)
                sols.append((name,res))
                print(angle,w,name,res.nit,res.fun,flush=True)
            for k in sorted(range(len(sols)),key=lambda k:sols[k][1].fun)[:3]:
                name,res=sols[k]
                if np.max(abs(res.jac))>2e-7:
                    sols[k]=(name,opt(wall,res.x,args.polish))
            name,best=min(sols,key=lambda p:p[1].fun)
            z=best.x
            gf=best.jac.copy()
            if (z[-1]<1e-12 and gf[-1]>0) or (z[-1]>1-1e-12 and gf[-1]<0):
                gf[-1]=0.
            c=z[:wall.na]+1j*z[wall.na:2*wall.na]
            yc=(wall.ids+M*z[-1])/wall.T
            vmask=(yc>=-1)&(yc<=4)
            arg=dict(angle=angle,w=w,width=14.,P=wall.P,T=wall.T,M=M,near_mult=near_mult,
                     best_start=name,zeta=z[-1],j0=int(wall.ids[0]),energy=float(best.fun),
                     c_re=c.real.tolist(),c_im=c.imag.tolist(),registry_gradient=float(best.jac[-1]),
                     projected_grad_inf=float(max(abs(gf))),
                     fraction_mass_outside_primitive_rows=float((abs(c[(wall.ids%M!=0)&vmask])**2).sum()/(abs(c[vmask])**2).sum()),
                     repetitions=[dict(start=n,E=float(r.fun),steps=int(r.nit),success=bool(r.success)) for n,r in sols])
            arg["edge_zeros"],arg["mean_density_at_wall"]=roots_and_density(arg)
            data["runs"].append(arg)
            data["elapsed_seconds"]=total+time.monotonic()-began
            dest=out.with_suffix(".partial")
            dest.write_text(json.dumps(data,separators=(",",":"))+"\n")
            dest.replace(out)
            print("BEST",angle,w,name,arg["energy"],arg["fraction_mass_outside_primitive_rows"],flush=True)

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--baseline",default="wall-data.json")
    ap.add_argument("--output",default="wall-challenge.json")
    ap.add_argument("--walls",nargs="+",type=float,default=[0,.2,.5])
    ap.add_argument("--iterations",type=int,default=1200)
    ap.add_argument("--polish",type=int,default=2600)
    run(ap.parse_args())
