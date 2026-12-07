"""Single optical wall in a rotating, contact-interacting LLL gas."""
from functools import lru_cache
from pathlib import Path
import argparse
import json
import socket
import sys
import time
import numpy as np
import scipy
from scipy.interpolate import CubicSpline
from scipy.special import expit, erfc, roots_hermite, roots_legendre
from scipy.optimize import minimize

ELL=(2/np.sqrt(3.))**.5
THETA=sum(np.exp(-np.pi*ELL**2*(p*p+p*q+q*q))
          for p in range(-8,9) for q in range(-8,9))
MU=THETA


@lru_cache(maxsize=8)
def potential_table(w):
    lo,hi=min(-40.,-40*w-10),max(95.,40*w+80)
    ys=np.linspace(lo,hi,int(np.ceil((hi-lo)/.005))+1)
    vals=np.empty_like(ys)
    if w<.16:
        # Put the narrow wall in the measure, where its transition has
        # unit scale. Its cumulative Gaussian is smooth even for w -> 0.
        x,weights=roots_legendre(192)
        t=42*x
        weights=42*weights*expit(t)*expit(-t)
        for i in range(0,len(ys),1200):
            vals[i:i+1200]=MU*erfc(np.sqrt(2*np.pi)*(ys[i:i+1200,None]-w*t))@weights
    else:
        x,weights=roots_hermite(112)
        for i in range(0,len(ys),2000):
            args=ys[i:i+2000,None]+x/np.sqrt(2*np.pi)
            vals[i:i+2000]=2*MU*(expit(-args/w)@weights)/np.sqrt(np.pi)
    return CubicSpline(ys,vals)


def wall_avg(y,w,derivative=False):
    if w==0:
        if derivative:
            return -2*np.sqrt(2)*MU*np.exp(-2*np.pi*y*y)
        return MU*erfc(np.sqrt(2*np.pi)*y)
    return potential_table(w)(y,nu=int(derivative))


def bulk(j,M):
    j=np.asarray(j)
    return np.where(j%M==0,np.sqrt(M)*np.where((j//M)%2==0,1.+0j,1j),0j)


class Wall:
    def __init__(self,P,M,width,w):
        self.P,self.M,self.T,self.w=P,M,P*M,w
        T=self.T
        # Embed a primitive profile at exactly the same guiding centres.
        self.J=M*int(np.ceil(width*P))
        self.ids=np.arange(-self.J,self.J+1)
        self.na=len(self.ids)
        # All changing pairs are retained up to exp(-62), with constant
        # cancellations farther inside. Positivity of quadratic confinement
        # also makes the omitted soft-potential tail exponentially small.
        dmax=int(np.ceil(np.sqrt(124/np.pi)*T))
        nmax=2*self.J+dmax+2
        n=np.arange(-nmax,nmax+1)
        d=np.arange(-dmax,dmax+1)
        nn,dd=np.meshgrid(n,d,indexing="ij")
        good=(nn+dd)%2==0
        nn,dd=nn[good],dd[good]
        j,l=(nn+dd)//2,(nn-dd)//2
        self.ni=nn+nmax
        self.ncount=len(n)
        self.wpair=np.exp(-np.pi*(dd/T)**2/2)
        self.offset=-min(np.min(j),np.min(l),-self.J)
        high=max(int(np.max(j)),int(np.max(l)),int(np.ceil(T*(width+max(10.,35*w))))+3)
        self.js=np.arange(-self.offset,high+1)
        self.ji=j+self.offset
        self.li=l+self.offset
        self.active=self.ids+self.offset
        self.free_shift=np.flatnonzero((j>=-self.J)&(j<=self.J))
        self.fj=j[self.free_shift]+self.J
        self.bg=bulk(self.js,M)
        self.base=np.where(self.js>=0,self.bg,0j)
        self.bulk_mass=(np.abs(self.base)**2)
        fullq=self.pairs(self.bg)
        self.bulk_pair=np.where(n>=0,np.abs(fullq)**2,0.)
        self.q0,self.q1=abs(fullq[nmax])/M,abs(fullq[nmax+M])/M
        theta_num=(self.q0**2+self.q1**2)/P
        assert abs(theta_num-THETA)<2e-13,(theta_num,THETA)
        self.fast_offset=-(MU/P)/2 + self.q0**2/(4*P**2)
        self.offset_slope=MU/P-(self.q0**2+self.q1**2)/(2*P**2)

    def pairs(self,c):
        terms=self.wpair*c[self.ji]*c[self.li]
        return (np.bincount(self.ni,weights=terms.real,minlength=self.ncount)
                +1j*np.bincount(self.ni,weights=terms.imag,minlength=self.ncount))

    def coeffs(self,z):
        c=self.base.copy()
        c[self.active]=z[:self.na]+1j*z[self.na:2*self.na]
        return c

    def objective(self,z):
        a=z[-1]
        c=self.coeffs(z)
        mass=abs(c)**2
        q=self.pairs(c)
        y=(self.js+self.M*a)/self.T
        pot=wall_avg(y,self.w)
        energy=(-MU*(mass-self.bulk_mass).sum()+pot@mass)/self.T
        energy+=(np.abs(q)**2-self.bulk_pair).sum()/(2*self.T**2)
        energy+=self.fast_offset+self.offset_slope*a
        gradient=2*(pot[self.active]-MU)*c[self.active]/self.T
        h=self.free_shift
        gradq=self.wpair[h]*q[self.ni[h]]*np.conj(c[self.li[h]])
        g2=(np.bincount(self.fj,weights=gradq.real,minlength=self.na)
            +1j*np.bincount(self.fj,weights=gradq.imag,minlength=self.na))
        gradient+=2*g2/self.T**2
        ga=wall_avg(y,self.w,derivative=True)@mass/(self.T*self.P)+self.offset_slope
        return energy, np.r_[gradient.real,gradient.imag,ga]

    def start(self,a,seed,noise,prior=None):
        if prior:
            c=unpack(prior,self.ids*self.M//prior["M"]) if self.M==prior["M"] else np.zeros(self.na,complex)
            if self.M!=prior["M"]:
                factor=self.M//prior["M"]
                assert self.M==factor*prior["M"]
                mask=self.ids%factor==0
                c[mask]=np.sqrt(factor)*unpack(prior,self.ids[mask]//factor)
            a=prior["zeta"]
        else:
            y=(self.ids+self.M*a)/self.T
            envelope=np.sqrt(expit((y-.10)/max(.20,.75*self.w)))
            c=bulk(self.ids,self.M)*envelope
        if noise:
            rng=np.random.default_rng(seed)
            y=(self.ids+self.M*a)/self.T
            c+=noise*np.exp(-(y/(2+1.5*self.w))**2)*(rng.normal(size=self.na)+1j*rng.normal(size=self.na))
        return np.r_[c.real,c.imag,a]

    def solve(self,z):
        bounds=[(None,None)]*(len(z)-1)+[(0,1)]
        return minimize(self.objective,z,jac=True,method="L-BFGS-B",bounds=bounds,
                options={"gtol":3e-8,"ftol":3e-14,"maxcor":15,"maxiter":650})


def unpack(run,j):
    j=np.asarray(j)
    active=j-run["j0"]
    stored=np.asarray(run["c_re"])+1j*np.asarray(run["c_im"])
    result=np.where(active<0,0j,bulk(j,run["M"]))
    ok=(active>=0)&(active<len(stored))
    result[ok]=stored[active[ok]]
    return result


def roots_and_density(run):
    T,P,M,zeta=run["T"],run["P"],run["M"],run["zeta"]
    j=np.arange(min(run["j0"],int(-10*T)),max(int(15*T),-run["j0"]+10))
    c=unpack(run,j)
    yc=(j+M*zeta)/T
    def density(y):
        return np.sqrt(2)/T*sum(abs(c)**2*np.exp(-2*np.pi*(y-yc)**2))
    winners=[]
    # Each polynomial is formed about its own height. Only central roots are used.
    for y0 in np.arange(-1.5,4.6,.5):
        take=(abs(yc-y0)<=4.2)
        v=c[take]*np.exp(-np.pi*(yc[take]-y0)**2)
        for z in np.roots(v[::-1]):
            if abs(z)<1e-10: continue
            y=y0+T*np.log(abs(z))/(2*np.pi)
            if abs(y-y0)>.27 or y< -1.5 or y>4.5: continue
            x=(-T*np.angle(z)/(2*np.pi))%T
            if any(np.hypot((x-x2+T/2)%T-T/2,y-y2)<1e-4 for x2,y2 in winners):continue
            residual=abs(np.sum(c*np.exp(-np.pi*(y-yc)**2-2j*np.pi*x*yc)))
            if residual<1e-7:
                winners.append((x,y))
    roots=[dict(x=float(x),y=float(y),row_mean_density=float(density(y)),
                  visible=bool(density(y)>=0.1)) for x,y in sorted(winners,key=lambda v:v[1])]
    return roots,float(density(0))


def run_grid(args):
    path=Path(args.output)
    data={"model":"fixed chemical potential g=n=1, B=2pi, negative y vacuum",
          "host":socket.gethostname(),"python":sys.version.split()[0],"numpy":np.__version__,
          "scipy":scipy.__version__,"theta":THETA,"runs":[]}
    if path.exists(): data=json.loads(path.read_text())
    elapsed_before=data.get("elapsed_seconds",0.)
    data.setdefault("commands",[]).append(sys.argv[1:])
    data["wall_rows"]="J=M*ceil(width*P)"
    began=time.monotonic()
    for w in args.walls:
        for angle,P in ((0,ELL),(30,ELL*np.sqrt(3))):
            for width in args.widths:
                for M in args.periods:
                    key=dict(angle=angle,w=w,width=width,M=M)
                    if any(all(r[k]==v for k,v in key.items()) for r in data["runs"]):continue
                    wall=Wall(P,M,width,w)
                    alternatives=[r for r in data["runs"] if r["angle"]==angle and r["w"]==w and
                                ((r["M"]==M and r["width"]<width) or (r["M"]<M and M%r["M"]==0 and r["width"]==width))]
                    initial=[wall.start(a,1000+37*j,M>1 and .075 or 0.) for j,a in enumerate((.08,.48,.87))]
                    if alternatives:
                        for prior in sorted(alternatives,key=lambda r:r["energy"])[:2]:
                            initial+= [wall.start(0.,1887,0.,prior),wall.start(0.,1999,.055,prior)]
                    if M>1:
                        initial+=[wall.start(.32,20261206,.27),wall.start(.71,6985,.19)]
                    if args.fast:
                        initial=initial[:1]+initial[-1:]
                    sims=[wall.solve(z) for z in initial]
                    best=min(sims,key=lambda r:r.fun)
                    z=best.x
                    # Report the projected gradient for the bounded registry coordinate.
                    grad=best.jac.copy()
                    if z[-1]<1e-12 and grad[-1]>0 or z[-1]>1-1e-12 and grad[-1]<0:grad[-1]=0.
                    run=dict(**key,P=P,T=M*P,zeta=float(z[-1]),energy=float(best.fun),j0=int(wall.ids[0]),
                        c_re=z[:wall.na].tolist(),c_im=z[wall.na:2*wall.na].tolist(),
                        projected_grad_inf=float(np.max(abs(grad))),registry_gradient=float(best.jac[-1]),
                        repetitions=[dict(E=float(s.fun),steps=int(s.nit),success=bool(s.success)) for s in sims])
                    run["edge_zeros"],run["mean_density_at_wall"]=roots_and_density(run)
                    data["runs"].append(run)
                    data["seconds_last_invocation"]=time.monotonic()-began
                    data["elapsed_seconds"]=elapsed_before+data["seconds_last_invocation"]
                    tmp=path.with_suffix(".partial")
                    tmp.write_text(json.dumps(data,separators=(",",":"))+"\n",encoding="utf-8")
                    tmp.replace(path)
                    print(angle,w,width,M,run["energy"],run["zeta"],run["projected_grad_inf"],flush=True)
    return data


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--walls",type=float,nargs="+",default=[0,.2,.5,1.,1.5])
    parser.add_argument("--widths",type=float,nargs="+",default=[6.,10.,14.])
    parser.add_argument("--periods",type=int,nargs="+",default=[1,2])
    parser.add_argument("--output",default="wall-data.json")
    parser.add_argument("--fast",action="store_true")
    run_grid(parser.parse_args())
