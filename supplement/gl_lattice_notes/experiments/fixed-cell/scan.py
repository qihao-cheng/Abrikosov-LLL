"""Scan Bloch characters; the proved lower bound excludes most labels on large cells."""
import json
import platform
import time
from pathlib import Path

import mpmath as mp
import numpy as np
import scipy
from scipy.linalg import null_space

HERE = Path(__file__).resolve().parent
mp.mp.dps = 55
ell = mp.sqrt(2/mp.sqrt(3))
omega = mp.exp(mp.j*mp.pi/3)
sites = [ell*(p+q*omega) for p in range(-6,7) for q in range(-6,7) if abs(p+q)<=6]
weights = [mp.exp(-mp.pi*abs(a)**2) for a in sites]
theta = sum(weights)
cache = {}


def branches(x, y, den):
    # Integer symmetry key; coefficients are invariant under conjugation and all rotations.
    from fractions import Fraction
    x, y = Fraction(int(x), den), Fraction(int(y), den)
    variants = []
    for _ in range(6):
        variants.extend(((x, y), (x+y, -y)))
        x, y = -y, x+y
    key = min(variants)
    if key not in cache:
        u, v = [mp.mpf(q.numerator)/q.denominator for q in key]
        t = ell*(u+v*omega)
        S, C = mp.mpf(0), mp.mpc(0)
        for a, g in zip(sites, weights):
            prod = a.conjugate()*t
            arg = 2*mp.pi*prod.imag
            S += g*mp.cos(arg)
            C += g*mp.exp(-2*mp.pi*prod.real+mp.j*arg)
        C *= mp.exp(-mp.pi*abs(t)**2)
        cache[key] = tuple(float(4*S-2*theta+sign*2*abs(C)) for sign in (-1,1))
    return cache[key]


def scan(m, n, s, full=False):
    den = m*n
    if den == 1:
        return dict(m=m,n=n,s=s,N=1,real_tangent_dimension=0)
    # t/A = ((s*i+m*j)/N, n*i/N). Enumerate the inverse group in batches.
    # For a minimum only candidates with r<6*rho are needed when the checked UB permits.
    chunksize = 100000
    def pieces():
        for start in range(1, den, chunksize):
            ids = np.arange(start, min(start+chunksize,den), dtype=np.int64)
            i,j = ids//n, ids%n
            x = (s*i+m*j+den//2)%den-den//2
            y = (n*i+den//2)%den-den//2
            best = x*x+x*y+y*y
            bx, by = x.copy(), y.copy()
            for dx, dy in ((den,0),(-den,0),(0,den),(0,-den)):
                u,v = x+dx,y+dy
                d = u*u+u*v+v*v
                mask = d<best
                bx[mask],by[mask],best[mask] = u[mask],v[mask],d[mask]
            yield ids,bx,by,best
    shortest = min(int(q.min()) for _,_,_,q in pieces())
    rho = float(ell)*np.sqrt(shortest)/den
    candidates = []
    for ids,x,y,qq in pieces():
        for idx in np.flatnonzero(np.ones(len(ids),dtype=bool) if full else qq<=36*shortest):
            lo,hi = branches(x[idx],y[idx],den)
            candidates.append([int(ids[idx]//n),int(ids[idx]%n),int(x[idx]),int(y[idx]),lo,hi])
    best = min(candidates,key=lambda row: row[-2])
    if not full:
        assert best[-2] < (6*rho)**4/100*.99
    out = dict(m=m,n=n,s=s,N=den,real_tangent_dimension=2*(den-1),rho=float(rho),
               soft=best[-2],soft_over_rho4=best[-2]/rho**4,best=best,
               computed_labels=len(candidates))
    if full:
        out["spectrum"] = candidates
    return out


def direct(m,n,angles):
    """Finite Weyl matrices in a fixed basis with twisted powers; no theta-symbol formula."""
    N=m*n
    a=float(ell)
    D=a*np.array([[m,n/2],[0,n*np.sqrt(3)/2]])
    grid=np.arange(-int(9*max(m,n)),int(9*max(m,n))+1)
    labels=np.array(np.meshgrid(grid,grid,indexing="ij")).reshape(2,-1).T
    k=labels@np.linalg.inv(D)
    gw=np.exp(-np.pi*np.sum(k*k,axis=1))
    weights=np.bincount((labels[:,0]%N)*N+labels[:,1]%N,weights=gw,minlength=N*N)
    v=np.zeros(N,complex); v[::n]=1/np.sqrt(m)
    orth=null_space(v.conj()[None,:])
    basis=np.concatenate((orth,1j*orth),axis=1)
    matrix=np.zeros((2*N-2,2*N-2))
    for p in range(N):
        for s in range(N):
            U=np.roll(np.eye(N,dtype=complex),s,axis=0)*np.exp(2j*np.pi*p*np.arange(N)/N)
            U*=np.exp(1j*(angles[0]*p+angles[1]*s)/N)
            uv=U@v
            vuv=np.vdot(v,uv)
            d=basis.conj().T@uv+v.conj()@U@basis
            b=basis.conj().T@U@basis
            matrix+=weights[p*N+s]*(np.real(np.outer(d.conj(),d))
                +2*np.real(vuv.conjugate()*b)-2*abs(vuv)**2*np.eye(2*N-2))
    return np.linalg.eigvalsh((matrix+matrix.T)/2)


if __name__ == "__main__":
    start=time.perf_counter()
    cells={(N,1,0) for N in range(1,33)}
    cells.update((m,m,0) for m in (2,3,4,6,8,16,32,64,128,256,512,1024,2048))
    cells.update((N,1,0) for N in (64,256,1024,4096,65536,1048576))
    cells.update((2*m,m,m//2) for m in (4,8,16,64,256,1024))
    rows=[scan(m,n,s,full=(m*n<=36)) for m,n,s in sorted(cells)]
    checks=[]
    for m,n in ((2,2),(3,2),(5,1)):
        row=scan(m,n,0,full=True)
        predicted=sorted(float(v) for t in row["spectrum"] for v in t[-2:])
        for phase in ((0,0),(.37,-1.21),(2.4,.84)):
            eig=direct(m,n,phase)
            err=float(np.max(np.abs(eig-predicted)))
            assert err<2e-12, (m,n,phase,err)
            checks.append(dict(m=m,n=n,generator_twist_angles=phase,maximum_error=err))
    fits={}
    for name,keep in (("homothetic",lambda r:r["m"]==r["n"]),
                      ("strip",lambda r:r["n"]==1),
                      ("sheared",lambda r:r["s"]>0)):
        group=sorted((r for r in rows if keep(r) and r["N"]>=64),key=lambda r:r["N"])[-4:]
        fits[name]=dict(fluxes=[r["N"] for r in group],
                       slope=float(np.polyfit(np.log([r["N"] for r in group]),
                                              np.log([r["soft"] for r in group]),1)[0]))
    out=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
             mpmath=mp.__version__,dps=mp.mp.dps,seed=None,rows=rows,checks=checks,
             fits=fits,elapsed_seconds=time.perf_counter()-start)
    (HERE/"spectra.json").write_text(json.dumps(out,indent=1)+"\n",encoding="utf8")
    print(fits, "max direct error",max(t["maximum_error"] for t in checks),"seconds",out["elapsed_seconds"])
