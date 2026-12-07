"""Depth-resolved density harmonics, zero counts and periodic Delaunay defects."""
from pathlib import Path
import argparse
import json
import runpy
import time

import numpy as np
from scipy.spatial import Delaunay
from scipy.optimize import root,linear_sum_assignment

HERE=Path(__file__).resolve().parent
scan=runpy.run_path(str(HERE/"wall-incommensurate-branches.py"))
Profile=runpy.run_path(str(HERE/"optical-wall-check.py"))["Profile"]


def coordination(roots,T,jitter):
    xy=np.asarray([r[:2] for r in roots])
    rng=np.random.default_rng(20261206)
    xy=xy+jitter*rng.standard_normal(xy.shape)
    copies=np.vstack([xy+[s*T,0.] for s in range(-2,3)])
    n=len(xy)
    tr=Delaunay(copies)
    indptr,indices=tr.vertex_neighbor_vertices
    out=[]
    for i,(x,y) in enumerate(xy):
        if not 1.48<y<12.:continue
        ix=2*n+i
        deg=indptr[ix+1]-indptr[ix]
        if deg!=6:
            out.append(dict(ix=i,x=float(roots[i][0]),y=float(roots[i][1]),degree=int(deg)))
    return out


def winding(prof,edges):
    grid=2048
    g=prof.c*np.exp(-np.pi*(edges[:,None]-prof.k)**2)
    slots=np.zeros((len(edges),grid),dtype=complex)
    slots[:,prof.j%grid]=g
    modes=np.fft.fft(slots,axis=1)
    inc=np.angle(np.roll(modes,-1,axis=1)/modes)
    w=np.rint(inc.sum(axis=1)/(2*np.pi)).astype(int)
    return (w[:-1]-w[1:]).tolist(),float(np.max(abs(inc)))


def roots_in_depth(prof,top,refinement=0):
    # Remove the local tangential magnetic phase before reading plaquette
    # windings. Raw Landau-gauge phases oscillate faster with depth.
    T=prof.T
    nx=max(96,int((26+9*refinement)*T))
    xx=(np.arange(nx+1)+(.183+.227*refinement))*T/nx
    yy=np.arange(.12+.006*refinement,top+.061,.035/(1+.28*refinement))
    g=prof.norm*prof.c*np.exp(-np.pi*(yy[:,None]-prof.k)**2)
    u=g@np.exp(-2j*np.pi*prof.k[:,None]*xx)
    midpoint=(yy[1:]+yy[:-1])/2
    compensator=np.exp(2j*np.pi*midpoint[:,None]*(T/nx))
    arg=np.angle
    winding=(arg(u[:-1,1:]*u[:-1,:-1].conj()*compensator)
             +arg(u[1:,1:]*u[:-1,1:].conj())
             +arg(u[1:,:-1]*u[1:,1:].conj()*compensator.conj())
             +arg(u[:-1,:-1]*u[1:,:-1].conj()))/(2*np.pi)
    found=[]
    for iy,ix in np.argwhere(winding>.5):
        x0=(xx[ix]+xx[ix+1])/2; y0=midpoint[iy]
        def coeff(xy):
            x,y=xy
            return prof.norm*prof.c*np.exp(-np.pi*(y-prof.k)**2-2j*np.pi*(prof.k-y0)*x)
        def fun(xy):
            val=coeff(xy).sum(); return [val.real,val.imag]
        def jac(xy):
            vals=coeff(xy); y=xy[1]
            dx=(-2j*np.pi*(prof.k-y0)*vals).sum()
            dy=(-2*np.pi*(y-prof.k)*vals).sum()
            return [[dx.real,dy.real],[dx.imag,dy.imag]]
        pos=root(fun,[x0,y0],jac=jac,tol=1e-11).x
        residual=sum(v*v for v in fun(pos))**.5
        x,y=pos
        if residual<1e-9 and abs(y-y0)<.09 and abs(x-x0)<.12:
            mean=float(prof.mean_density(y))
            if mean>=.1 and not any(abs((x-v[0]+T/2)%T-T/2)<1e-5 and abs(y-v[1])<1e-5 for v in found):
                found.append([float(x%T),float(y),mean])
    return sorted(found,key=lambda p:(p[1],p[0]))


def physics(row,unpack):
    H,T,P=row["width"],row["T"],row["P"]
    ys=np.arange(0,min(H,16)+.001,.035)
    h=scan["surface_fourier"](row,unpack,T,ys)
    p=abs(h)**2
    filtered=[]
    for z in np.arange(.6,min(H-1,15)+.001,.05):
        take=abs(ys-z)<=1/P
        a=p[:,take].mean(axis=1)
        filtered.append(dict(y=float(z),seven=float(a[7]/a[1:].sum()),
                             four=float(a[4]/a[1:].sum()),abs7=float(a[7]),abs4=float(a[4])))
    crosses=[]
    for x,y in zip(filtered,filtered[1:]):
        dx,dy=x["seven"]-x["four"],y["seven"]-y["four"]
        if dx*dy<0:crosses.append(x["y"]-dx*(y["y"]-x["y"])/(dy-dx))
    prof=Profile(row)
    edges=.55+np.arange(14)*np.sqrt(3)*np.sqrt(2/np.sqrt(3))/2
    counts,step=winding(prof,edges)
    assert step<np.pi*.7
    roots=[]
    for refinement in range(3):
        for r in roots_in_depth(prof,16.3,refinement):
            if not any(abs((q[0]-r[0]+T/2)%T-T/2)<1e-5 and abs(q[1]-r[1])<1e-5 for q in roots):
                roots.append(r)
        actual=[sum(lo<=r[1]<hi for r in roots) for lo,hi in zip(edges[:-1],edges[1:])]
        if actual==counts:break
    assert actual==counts,(row["branch"],row["width"],row["w"],actual,counts)
    roots.sort(key=lambda r:(r[1],r[0]))
    defect=coordination(roots,T,0.)
    jitter=coordination(roots,T,1e-5)
    return dict(roots=roots,defects=defect,jitter_stable=[(d["ix"],d["degree"]) for d in defect]==
                [(d["ix"],d["degree"]) for d in jitter],band_edges=edges.tolist(),counts=counts,
                max_cut_phase_step=step,seven_four_crossovers=crosses,filtered_power=filtered)


def main(src):
    unf=runpy.run_path(str(src/"wall-solver.py"))["unpack"]
    raw=json.loads((HERE/"wall-incommensurate-branches.json").read_text())["runs"]
    selected=[r for r in raw if r["branch"] in ("seven_seeded","eight_seeded")
              and any(abs(r["w"]-w)<1e-9 for w in (0.,.09,.09645,.1))]
    start=time.perf_counter()
    out=[]
    for r in selected:
        p=physics(r,unf)
        out.append({k:r[k] for k in ["width","w","M","branch","zeta","energy"]}|p)
        if abs(r["w"]-.09)<1e-9:
            print(r["width"],r["branch"],p["seven_four_crossovers"],p["counts"],
                  [(d["degree"],round(d["y"],2)) for d in p["defects"]],flush=True)
    matches=[]
    for r in out:
        if r["branch"]!="seven_seeded": continue
        other=next(s for s in out if s["width"]==r["width"] and s["w"]==r["w"] and s["branch"]=="eight_seeded")
        a=[s for s in r["defects"] if 2<s["y"]<6.4]
        b=[s for s in other["defects"] if 2<s["y"]<6.4]
        if len(a)!=len(b) or len(a)==0: continue
        T=4*np.sqrt(3)*np.sqrt(2/np.sqrt(3))
        x=np.array([s["x"] for s in a]); y=np.array([s["y"] for s in a])
        xx=np.array([s["x"] for s in b]); yy=np.array([s["y"] for s in b])
        deg=np.array([s["degree"] for s in a]); dg=np.array([s["degree"] for s in b])
        dy=float(np.mean(yy)-np.mean(y))
        records=[]
        for dx in xx[dg==deg[0]]-x[0]:
            for refine in range(2):
                rx=(xx[None,:]-x[:,None]-dx+T/2)%T-T/2
                ry=yy[None,:]-y[:,None]-dy
                cost=rx**2+ry**2+10000*(deg[:,None]!=dg[None,:])
                i,j=linear_sum_assignment(cost)
                if refine==0:dx+=np.mean(rx[i,j])
            records.append((np.mean(cost[i,j])**.5,dx%T,max(np.sqrt(cost[i,j]))))
        rms,shift,mx=min(records)
        matches.append(dict(width=r["width"],w=r["w"],n=len(a),number_five=int(np.sum(deg==5)),
                            number_seven=int(np.sum(deg==7)),shift_x=float(shift),
                            shift_y=dy,rms=float(rms),max_error=float(mx)))
    (HERE/"wall-incommensurate-depth.json").write_text(
        json.dumps({"seconds":time.perf_counter()-start,"runs":out,"interface_matches":matches},
                   separators=(",",":"))+"\n")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--source",type=Path,default=HERE)
    main(ap.parse_args().source)
