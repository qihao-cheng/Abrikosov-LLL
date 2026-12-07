"""Sharp crystalline wall: extend the reconstructed coefficients in depth and tangential period."""
import argparse
import hashlib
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
S=runpy.run_path(str(ROOT/"wall-solver.py"))
Wall,unpack,roots=S["Wall"],S["unpack"],S["roots_and_density"]


def embed(run, model):
    k=model.M//run["M"]
    assert k>=1 and model.M%run["M"]==0
    ids=model.ids
    c=np.zeros(len(ids),complex)
    yes=ids%k==0
    c[yes]=np.sqrt(k)*unpack(run,ids[yes]//k)
    return c


def row_coefficients(run,T,ids):
    multiple=round(T/run["T"])
    c=np.zeros(len(ids),complex)
    yes=ids%multiple==0
    c[yes]=np.sqrt(multiple)*unpack(run,ids[yes]//multiple)
    return c


def harmonics(run, T, ys, labels):
    P,zeta=run["P"],run["zeta"]
    ids=np.arange(-int(6*T)-5,int((max(ys)+6)*T)+5)
    c=row_coefficients(run,T,ids)
    centers=ids/T+zeta/P
    g=c*np.exp(-np.pi*(ys[:,None]-centers)**2)
    return np.array([np.sqrt(2)/T*np.sum(g[:,n:]*g[:,:-n].conj(),axis=1) if n
                     else np.sqrt(2)/T*np.sum(abs(g)**2,axis=1) for n in labels])


def winding_rows(run):
    T=run["T"]
    edges=np.array([.55,1.48,2.43,3.36,4.11])
    ids=np.arange(-int(6*T)-5,int((max(edges)+6)*T)+5)
    c=unpack(run,ids)
    g=c*np.exp(-np.pi*(edges[:,None]-(ids/run["T"]+run["zeta"]/run["P"]))**2)
    results=[]
    for size in (1024,2048):
        slots=np.zeros((len(edges),size),complex)
        slots[:,ids%size]=g
        values=np.fft.fft(slots,axis=1)
        inc=np.angle(np.roll(values,-1,axis=1)/values)
        w=np.rint(inc.sum(axis=1)/(2*np.pi)).astype(int)
        results.append((w[:-1]-w[1:]).tolist())
    assert results[0]==results[1] and np.max(abs(inc))<np.pi/2
    return dict(horizontal_cuts=edges.tolist(),counts=results[-1],
                min_boundary_modulus=float(2**.25/np.sqrt(T)*abs(values).min()),
                max_phase_step=float(abs(inc).max()))


def image(run, original):
    T=run["T"]
    ys=np.linspace(0,4,201)
    ns=np.arange(int(np.ceil(4*T))+1)
    a,b=harmonics(run,T,ys,ns),harmonics(original,T,ys,ns)
    wt=np.ones(len(ys))
    wt[[0,-1]]=.5
    scale=np.r_[1.,np.repeat(2.,len(ns)-1)]
    def power(q):
        return (abs(q)**2*wt).sum(axis=1)
    def err(x):
        return np.sum(scale*power(a-np.exp(2j*np.pi*x*ns/T)[:,None]*b))
    dxs=np.linspace(0,T,257)[:-1]
    dx=min(dxs,key=err)
    fx=minimize_scalar(err,bounds=(dx-T/256,dx+T/256),method="bounded",
                       options={"xatol":1e-13})
    mass=scale*power(a)
    mult=run["M"]//4
    yy=np.arange(0,min(20,run["width"])+.01,.25)
    h=harmonics(run,T,yy,ns)
    nonprimitive=(abs(h[ns%run["M"]!=0])**2).sum(axis=0)
    total=(abs(h[1:])**2).sum(axis=0)
    off=nonprimitive/np.maximum(total,1e-20)
    return dict(aligned_relative_l2=float(np.sqrt(fx.fun/(scale@power(b)))),
                aligned_shift=float(fx.x%T), surface_fraction_doubled_only=float(mass[ns%mult!=0].sum()/mass[1:].sum()),
                first_seven_harmonic_share=float(mass[7*mult]/mass[1:].sum()),
                profile_heights=yy.tolist(), local_off_primitive_diffraction_fraction=off.tolist())


def run_start(model,reference,label,settings,original,other=None):
    c=embed(reference,model)
    a=reference["zeta"]
    y=model.ids/model.T+a/model.P
    if other is not None:
        near=embed(other,model)
        near*=np.exp(-2j*np.pi*settings["dx"]*model.ids/model.T)
        ov=np.vdot(near*np.exp(-((y-2)/3)**2),c)
        near*=np.exp(1j*(np.angle(ov)+settings["relative_phase"]))
        difference=(near-c)*expit((7-y)/.8)
        xx=np.arange(1024)/1024
        mask=(1+np.tanh(3*np.cos(2*np.pi*xx)))/2
        h=np.fft.fft(mask)/len(mask)
        addition=np.zeros_like(c)
        for k in range(-25,26):
            factor=h[k]*np.exp(-np.pi*(k/model.T)**2/2)
            if k>0:
                addition[k:]+=factor*difference[:-k]
            elif k<0:
                addition[:k]+=factor*difference[-k:]
            else:
                addition+=factor*difference
        c+=addition
    if "move" in settings:
        shift=settings["move"]*2*model.M
        c0=unpack(reference,model.ids-shift)
        f=expit((y-3.2)/.45)
        c=(1-f)*c+f*c0
    if "seed" in settings:
        rng=np.random.default_rng(settings["seed"])
        mask=model.ids%2==1
        p=settings["noise"]*np.exp(-((y-settings["center"])/3.)**2)
        c[mask]+=p[mask]*(rng.normal(size=mask.sum())+1j*rng.normal(size=mask.sum()))
    z=np.r_[c.real,c.imag,a]
    Ei=model.objective(z)[0]
    start=time.monotonic()
    res=minimize(model.objective,z,jac=True,method="L-BFGS-B",
                 bounds=[(None,None)]*(len(z)-1)+[(0,1)],
                 options={"ftol":4e-15,"gtol":2e-8,"maxiter":settings.get("steps",1900),"maxcor":24})
    z=res.x
    c=z[:model.na]+1j*z[model.na:2*model.na]
    rec=dict(P=model.P,T=model.T,M=model.M,w=model.w,angle=30,width=settings["H"],zeta=float(z[-1]),
             j0=int(model.ids[0]),c_re=c.real.tolist(),c_im=c.imag.tolist(),
             energy=float(res.fun),initial_energy=float(Ei),projected_grad_inf=float(np.max(abs(res.jac))),
             start=label,settings=settings,solver_success=bool(res.success),iterations=int(res.nit),
             seconds=float(time.monotonic()-start))
    rec["edge_zeros"],rec["mean_density_at_wall"]=roots(rec)
    rec["winding"]=winding_rows(rec)
    rec["surface_diffraction"]=image(rec,original)
    print(label,rec["energy"],rec["projected_grad_inf"],rec["winding"]["counts"],
          rec["surface_diffraction"]["aligned_relative_l2"],flush=True)
    return rec


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--phase",choices=["depth","move","double","polish","cross"],default="depth")
    ap.add_argument("--output",type=Path,default=ROOT/"wall-reconstruction-depth.json")
    args=ap.parse_args()
    raw=(ROOT/"wall-challenge.json").read_bytes()
    original=next(r for r in json.loads(raw)["runs"] if (r["angle"],r["w"],r["M"])==(30,0,4))
    prior=original
    runs=[]
    if args.phase=="depth":
        for H in (20,22,28):
            model=Wall(prior["P"],4,H,0)
            prior=run_start(model,prior,f"M4-H{H}-continue",dict(H=H),original)
            runs.append(prior)
    elif args.phase=="cross":
        inputs=json.loads((ROOT/"wall-crossing.json").read_bytes())["runs"]
        for w in (.09,.10):
            pair=[r for r in inputs if abs(r["w"]-w)<1e-9]
            base,rec=sorted(pair,key=lambda r:r["M"])
            model=Wall(base["P"],8,14,w)
            for ref in [base,rec]:
                for seed,noise in ((25971,.18),(6281,.35)):
                    runs.append(run_start(model,ref,f"w{w}-M{ref['M']}-odd{seed}",
                                          dict(H=14,seed=seed,noise=noise,center=3.,steps=2300),rec))
            for ref,alt,dx,ph in [(base,rec,0.,0.),(rec,base,.29,1.1)]:
                runs.append(run_start(model,ref,f"w{w}-splice-M{ref['M']}",
                                      dict(H=14,dx=dx,relative_phase=ph,steps=3500),rec,alt))
    else:
        depths=json.loads((ROOT/"wall-reconstruction-depth.json").read_bytes())["runs"]
        if args.phase=="move":
            target=next(r for r in depths if r["width"]==22)
            model=Wall(target["P"],4,22,0)
            for shift in (-1,1,2,4):
                runs.append(run_start(model,target,f"M4-H22-shift{shift}",dict(H=22,move=shift),original))
        elif args.phase=="polish":
            previous=json.loads((ROOT/"wall-reconstruction-depth-move.json").read_bytes())["runs"]
            for target in previous:
                model=Wall(target["P"],4,22,0)
                runs.append(run_start(model,target,target["start"]+"-polish",dict(H=22,steps=4800),original))
        else:
            for H in (14,20):
                target=original if H==14 else next(r for r in depths if r["width"]==20)
                model=Wall(target["P"],8,H,0)
                for seed,noise,center in ((1197,.045,2.),(33217,.21,3.5),(8751,.45,6.)):
                    runs.append(run_start(model,target,f"M8-H{H}-seed{seed}",
                                          dict(H=H,seed=seed,noise=noise,center=center),original))
    output=dict(host=socket.gethostname(),python=platform.python_version(),numpy=np.__version__,
                scipy=scipy.__version__,phase=args.phase,input_sha256=hashlib.sha256(raw).hexdigest(),
                input_energy=original["energy"],runs=runs)
    args.output.write_text(json.dumps(output,separators=(",",":"))+"\n",encoding="utf8")


if __name__=="__main__":
    main()
