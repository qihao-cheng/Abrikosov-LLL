"""Two selected rotating-LLL edge branches at a Gaussian-blurred step."""
from pathlib import Path
import json
import runpy
import socket
import sys
import time
import numpy as np
import scipy
from scipy.optimize import brentq, minimize
from scipy.special import erfc, ndtri
from numpy.polynomial.legendre import leggauss

HERE=Path(__file__).resolve().parent
api=runpy.run_path(str(HERE/"wall-challenge.py"))
Wall,opt=api["Wall"],api["opt"]
audit=runpy.run_path(str(HERE/"optical-wall-check.py"))
MU=api["s"]["MU"]
SCALE=2*ndtri(.9)*np.sqrt(2*np.pi)  # d10-90 / lB = SCALE * s in vortex-area units

def orbital_wall(y,s,derivative=False):
    sd=np.sqrt(s*s+1/(4*np.pi))
    if derivative:
        return -MU*np.sqrt(2/np.pi)/sd*np.exp(-.5*(y/sd)**2)
    return MU*erfc(y/(np.sqrt(2)*sd))

def relax(H,tot_width,M,prev):
    s=tot_width/SCALE
    wall=Wall(prev["P"],M,H,s)
    z=wall.start(0.,0,0.,prev)
    free=minimize(wall.objective,z,jac=True,method="L-BFGS-B",
        options={"maxiter":2400,"gtol":2e-8,"ftol":4e-15,"maxcor":20})
    z=free.x.copy()
    shift=int(np.floor(z[-1]))
    if shift:
        tmp=dict(M=M,j0=int(wall.ids[0]),c_re=z[:wall.na].tolist(),c_im=z[wall.na:-1].tolist())
        c=api["unpack"](tmp,wall.ids-shift*M)*np.exp(1j*np.pi*(shift*wall.ids/M-shift**2/2))
        z=np.r_[c.real,c.imag,z[-1]-shift]
    res=opt(wall,z,2500)
    if np.max(abs(res.jac))>3e-7:
        res=opt(wall,res.x,3000)
    z=res.x
    c=z[:wall.na]+1j*z[wall.na:-1]
    y=(wall.ids+M*z[-1])/wall.T
    use=(y>=-1)&(y<=4)
    assert abs(res.jac[-1])<1e-5
    return dict(width=H,d10_90_over_lB=tot_width,s=s,P=wall.P,T=wall.T,M=M,
                j0=int(wall.ids[0]),zeta=z[-1],energy=float(res.fun),angle=30,
                projected_grad_inf=float(np.max(abs(res.jac))),
                registry_gradient=float(res.jac[-1]),c_re=c.real.tolist(),c_im=c.imag.tolist(),
                off_primitive_mass=float(sum(abs(c[(wall.ids%M!=0)&use])**2)/sum(abs(c[use])**2)))

def check(row):
    s=row["s"]
    p=audit["Profile"](dict(row,w=s))
    y0=p.Y
    nodes,gw=leggauss(12)
    ends=[min(-8.,p.k[0]-5),0.,y0,y0+1/p.P]
    e=f=ds=0.
    nx=2**int(np.ceil(np.log2(2*len(p.j)+3)))
    for a,b in zip(ends[:-1],ends[1:]):
        grid=np.linspace(a,b,int(np.ceil((b-a)/.20))+1)
        y=((grid[:-1,None]+grid[1:,None])/2+np.diff(grid)[:,None]/2*nodes).ravel()
        weights=(np.diff(grid)[:,None]/2*gw).ravel()
        for i in range(0,len(y),96):
            yy,wt=y[i:i+96],weights[i:i+96]
            rsq=abs(p.fields_grid(yy,nx))**2
            den=rsq.mean(axis=1)
            v=MU*erfc(yy/(np.sqrt(2)*s)) if s else 2*MU*(yy<0)
            vforce=MU*np.sqrt(2/np.pi)/s*np.exp(-.5*(yy/s)**2) if s else np.zeros_like(yy)
            mask=np.clip(1-p.P*(yy-y0),0,1)
            e+=wt@(mask*(.5*(rsq**2).mean(axis=1)+(v-MU)*den+MU/2*(yy>0)))
            f+=wt@(vforce*den)
            if s:ds+=wt@((yy/s)*vforce*den/SCALE)
    if not s:f=2*MU*p.mean_density(0.)
    return dict(energy=float(e),orbital_energy_error=float(e-row["energy"]),pressure_error=float(f-MU/2),
                d_sigma_d_width_over_lB=ds if s else None)

def main():
    start=time.monotonic()
    # The coefficient objective is unchanged except for its physical optical potential.
    Wall.objective.__globals__["wall_avg"]=orbital_wall
    baseline=HERE/"wall-nested.json"
    if not baseline.exists():baseline=HERE/"wall-data.json"
    orig=json.loads(baseline.read_text())["runs"]
    orig+=json.loads((HERE/"wall-challenge.json").read_text())["runs"]
    sharp={m:next(r for r in orig if (r["angle"],r["M"],r["w"],r["width"])==(30,m,0,14)) for m in (1,4)}
    records={}
    data=dict(profile="V(y)=mu erfc(y/(sqrt(2)*s))",host=socket.gethostname(),python=sys.version.split()[0],
              numpy=np.__version__,scipy=scipy.__version__,solver="deterministic adjacent-state warm starts",depths=[])
    for H in (14,22):
        store={}
        def gap(D):
            D=float(D)
            if D not in store:
                candidates=[(abs(d-D),pair) for d,pair in store.items()]
                if H==22:candidates+= [(abs(d-D),p) for d,p in records[14].items()]
                candidates.append((abs(D),sharp))
                prev=min(candidates,key=lambda p:p[0])[1]
                store[D]={m:relax(H,D,m,prev[m]) for m in (1,4)}
            pair=store[D]
            return pair[4]["energy"]-pair[1]["energy"]
        grid=list(np.arange(0,1.61,.1)) if H==14 else [0.,1.,1.1,1.2,1.4]
        gaps=[gap(d) for d in grid]
        bracket=next((a,b) for a,b,g,h in zip(grid[:-1],grid[1:],gaps[:-1],gaps[1:]) if g*h<0)
        cross=brentq(gap,*bracket,xtol=1.5e-7)
        records[H]=store
        controls=[0.,float(bracket[0]),float(bracket[1]),cross]
        for d in controls:
            for r in store[d].values():r["realspace"]=check(r)
        out=dict(H=H,bracket=bracket,crossing_d10_90_over_lB=cross,s_at_crossing=cross/SCALE,
                 sharp_gap=gap(0.),bracket_gaps=[gap(d) for d in bracket],
                 crossing_slope_difference=store[cross][4]["realspace"]["d_sigma_d_width_over_lB"]-
                                           store[cross][1]["realspace"]["d_sigma_d_width_over_lB"],
                 controls=controls,runs=[p for d in sorted(store) for p in store[d].values()])
        data["depths"].append(out)
        data["elapsed_seconds"]=time.monotonic()-start
        (HERE/"wall-erf.json").write_text(json.dumps(data,separators=(",",":"))+"\n")
        print(H,cross,cross/SCALE,out["bracket_gaps"],out["crossing_slope_difference"],flush=True)

if __name__=="__main__":
    main()
