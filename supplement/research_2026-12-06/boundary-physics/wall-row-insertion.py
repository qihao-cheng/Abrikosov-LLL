"""One round of magnetic-translation splices at the buried crystalline interface."""
import argparse
import json
from pathlib import Path
import platform
import runpy
import socket
import time
import numpy as np
import scipy
from scipy.optimize import minimize, minimize_scalar
from scipy.special import expit

ROOT=Path(__file__).resolve().parent
api=runpy.run_path(str(ROOT/"wall-solver.py"))
Wall,unpack,ell=api["Wall"],api["unpack"],api["ELL"]


def splice(ref,model,k,yc,blend):
    M,T=model.M,model.T
    j=model.ids
    s=7*k
    q=int(np.floor(ref["zeta"]+s/M))
    zeta=ref["zeta"]+s/M-q
    y=j/T+zeta/model.P
    near=unpack(ref,j+s-M*q)
    far=unpack(ref,j-M*q)*np.exp(1j*np.pi*(q*j/M-q*q/2))
    weights=np.exp(-((y-yc)/.74)**2)
    dots=weights*far*near.conj()
    # Align the two identical locally oriented crystal pieces before blending.
    def overlap(dx):
        return np.sum(dots*np.exp(2j*np.pi*j*dx/T))
    xs=np.arange(512)*T/512
    loc=max(xs,key=lambda x:abs(overlap(x)))
    dx=minimize_scalar(lambda x:-abs(overlap(x)),bounds=(loc-T/512,loc+T/512),
                       method="bounded",options={"xatol":1.e-12}).x
    ph=np.angle(overlap(dx))
    near*=np.exp(1j*ph-2j*np.pi*j*dx/T)
    f=expit((y-yc)/blend)
    c=(1-f)*near+f*far
    return np.r_[c.real,c.imag,zeta],dict(k=k,normal_shift=s/T,q=q,zeta=zeta,
        splice_center=yc,splice_width=blend,dx=float(dx%T),phase=float(ph))


def measured(model,z):
    T=model.T
    j=model.js
    c=model.coeffs(z)
    yj=j/T+z[-1]/model.P
    edges=.55+np.arange(15)*np.sqrt(3)*ell/2
    g=c*np.exp(-np.pi*(edges[:,None]-yj)**2)
    counts=[]
    for size in (2048,4096):
        slots=np.zeros((len(edges),size),complex)
        slots[:,j%size]=g
        f=np.fft.fft(slots,axis=1)
        inc=np.angle(np.roll(f,-1,axis=1)/f)
        w=np.rint(inc.sum(axis=1)/(2*np.pi)).astype(int)
        counts.append((w[:-1]-w[1:]).tolist())
    if counts[0]!=counts[1]:
        raise ValueError("Inconsistent two-mesh winding")
    rho=lambda u:np.sqrt(2)/T*np.sum(abs(c)**2*np.exp(-2*np.pi*(u-yj)**2))
    ys=np.arange(0,15.01,.035)
    g=c*np.exp(-np.pi*(ys[:,None]-yj)**2)
    power=lambda n:abs(np.sum(g[:,n:]*g[:,:-n].conj(),axis=1))**2
    d=power(7)-power(4)
    pts=np.arange(.6,14.1,.05)
    vals=np.array([np.mean(d[abs(ys-u)<1/model.P]) for u in pts])
    ids=np.flatnonzero((vals[:-1]>0)&(vals[1:]<=0))
    crossings=[float(pts[i]+.05*vals[i]/(vals[i]-vals[i+1])) for i in ids]
    n=next((i for i,x in enumerate(counts[-1]) if x!=7),len(counts[-1]))
    return dict(counts=counts[-1],consecutive_seven=n,first_positive_to_negative_7_4=crossings,
                min_boundary_modulus=float(2**.25/np.sqrt(T)*abs(f).min()),
                max_phase_step=float(abs(inc).max()), density_at_wall=float(rho(0.)))


def continue_layers(args,known):
    seeds=json.loads((ROOT/"wall-row-insertion.json").read_bytes())["runs"]
    record=dict(host=socket.gethostname(),numpy=np.__version__,scipy=scipy.__version__,
                python=platform.python_version(),runs=[])
    then=time.monotonic()
    for n in (3,6,7):
        accepted=[r for r in seeds if abs(r["w"]-.09)<1e-12
                  and r["final"]["consecutive_seven"]==n and r["solver_success"]
                  and r["gradient_inf"]<2e-8]
        prior=min(accepted,key=lambda r:r["energy"])
        for w in (.09598,.09646,.10):
            model=Wall(prior["P"],4,22,w)
            z=np.r_[prior["c_re"],prior["c_im"],prior["zeta"]]
            opt=dict(ftol=1e-15,gtol=1.2e-8,maxcor=25,maxiter=3200)
            res=minimize(model.objective,z,jac=True,method="L-BFGS-B",
                         bounds=[(None,None)]*(len(z)-1)+[(0,1)],options=opt)
            z=res.x
            vals=measured(model,z)
            refs={}
            for branch in ("primitive","seven_seeded","eight_seeded"):
                other=min([r for r in known if r["width"]==22 and r["branch"]==branch],
                          key=lambda r:abs(r["w"]-w))
                other_model=Wall(prior["P"],other["M"],22,w)
                other_z=np.r_[other["c_re"],other["c_im"],other["zeta"]]
                refs[branch]=dict(at_width=other["w"],energy_at_target=other_model.objective(other_z)[0])
            data=dict(w=w,M=4,P=model.P,T=model.T,width=22,j0=int(model.ids[0]),
                      source_layers=n,source_width=prior["w"],source_energy=prior["energy"],
                      energy=float(res.fun),zeta=float(z[-1]),gradient_inf=float(np.max(abs(res.jac))),
                      solver_success=bool(res.success),iterations=int(res.nit),final=vals,
                      c_re=z[:model.na].tolist(),c_im=z[model.na:-1].tolist(),references=refs)
            record["runs"].append(data)
            print(n,w,vals["consecutive_seven"],res.fun,min(v["energy_at_target"] for v in refs.values()),
                  data["gradient_inf"],flush=True)
            prior=data
    record["elapsed_seconds"]=time.monotonic()-then
    args.output.write_text(json.dumps(record,separators=(",",":"))+"\n",encoding="utf8")


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--preview",action="store_true")
    ap.add_argument("--continue-layers",action="store_true")
    ap.add_argument("--output",type=Path,default=ROOT/"wall-row-insertion.json")
    args=ap.parse_args()
    raw=json.loads((ROOT/"wall-incommensurate-branches.json").read_bytes())["runs"]
    if args.continue_layers:
        continue_layers(args,raw)
        return
    out=dict(host=socket.gethostname(),numpy=np.__version__,scipy=scipy.__version__,
             python=platform.python_version(),runs=[])
    then=time.monotonic()
    for w in [0.,.09]:
        for name,k in [("seven_seeded",1),("eight_seeded",1),("eight_seeded",2),
                       ("eight_seeded",-1),("eight_seeded",-2)]:
            ref=next(r for r in raw if r["width"]==22 and abs(r["w"]-w)<1e-10 and r["branch"]==name)
            wall=Wall(ref["P"],4,22,w)
            middle=2.+.45*k
            # Two splice heights in the shared reconstructed crystal.
            for y0,width in [(middle,.24),(middle+.55,.36)]:
                z,method=splice(ref,wall,k,y0,width)
                initial=measured(wall,z)
                if args.preview:
                    print(w,name,k,y0,initial["consecutive_seven"],
                          np.round(initial["first_positive_to_negative_7_4"],2),flush=True)
                    continue
                time0=time.monotonic()
                # Registry is optimized. If the unconstrained best crosses its
                # chosen unit interval, reindex using the bulk-period character.
                opt=dict(ftol=3.e-15,gtol=1.4e-8,maxcor=25,maxiter=2800)
                res=minimize(wall.objective,z,jac=True,method="L-BFGS-B",options=opt)
                zz=res.x.copy()
                q=int(np.floor(zz[-1]))
                if q:
                    old=dict(M=4,j0=int(wall.ids[0]),c_re=zz[:wall.na].tolist(),c_im=zz[wall.na:-1].tolist())
                    ce=unpack(old,wall.ids-q*4)*np.exp(1j*np.pi*(q*wall.ids/4-q*q/2))
                    zz=np.r_[ce.real,ce.imag,zz[-1]-q]
                if q or np.max(abs(res.jac))>1e-7:
                    res=minimize(wall.objective,zz,jac=True,method="L-BFGS-B",
                                 bounds=[(None,None)]*(len(zz)-1)+[(0,1)],
                                 options=dict(opt,maxiter=1800))
                    zz=res.x
                vals=measured(wall,zz)
                data=dict(w=w,branch=name,width=22,M=4,P=wall.P,T=wall.T,j0=int(wall.ids[0]),
                          input_energy=ref["energy"],method=method,initial_energy=wall.objective(z)[0],
                          initial=initial,energy=float(res.fun),zeta=float(zz[-1]),final=vals,
                          gradient_inf=float(np.max(abs(res.jac))),solver_success=bool(res.success),
                          c_re=zz[:wall.na].tolist(),c_im=zz[wall.na:-1].tolist(),
                          seconds=time.monotonic()-time0)
                out["runs"].append(data)
                print(w,name,k,y0,initial["consecutive_seven"],vals["consecutive_seven"],
                      data["energy"],data["gradient_inf"],flush=True)
    out["elapsed_seconds"]=time.monotonic()-then
    if not args.preview:
        args.output.write_text(json.dumps(out,separators=(",",":"))+"\n",encoding="utf8")


if __name__=="__main__":
    main()
