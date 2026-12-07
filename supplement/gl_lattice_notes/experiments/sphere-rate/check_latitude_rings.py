"""Independent small checks of deterministic latitude-ring identities."""
import json
import platform
import time
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss

OUT = Path(__file__).resolve().parent


def sites(x, count, shift):
    angles = (np.arange(count)+shift)*2*np.pi/count
    height = 2*x-1
    radius = 2*np.sqrt(x*(1-x))
    return np.column_stack((radius*np.cos(angles),radius*np.sin(angles),np.full(count,height)))


def averaged_kernel(x,y):
    return -np.log(2.)-.5*np.log(np.maximum(x,y))-.5*np.log1p(-np.minimum(x,y))


def radial_check():
    lo, hi = .17, .48
    mid, width = (lo+hi)/2, hi-lo
    nodes, weights = leggauss(24)
    nodes, weights = (nodes+1)/2, weights/2

    def integrate(f,a,b):
        return (b-a)*sum(w*f(a+(b-a)*s) for s,w in zip(nodes,weights))

    single = (integrate(lambda x: averaged_kernel(x,mid),lo,mid)+
              integrate(lambda x: averaged_kernel(x,mid),mid,hi))/width
    double = 2*integrate(lambda y: integrate(lambda x:averaged_kernel(x,y),lo,y),lo,hi)/width**2
    signed = averaged_kernel(mid,mid)-2*single+double
    saw = (integrate(lambda x: ((x-lo)/width)**2/(2*x*(1-x)),lo,mid)+
           integrate(lambda x: ((hi-x)/width)**2/(2*x*(1-x)),mid,hi))
    return dict(kernel_energy=signed,saw_energy=saw,residual=signed-saw)


def run():
    start=time.perf_counter()
    triangle_height=np.sqrt(3)/2
    spacing=1/np.sqrt(triangle_height)
    k=np.arange(1,17)
    coefficient=(np.log(spacing/np.sqrt(np.pi))+np.pi*triangle_height/6
                 -2*np.log1p(-(-1.)**k*np.exp(-2*np.pi*triangle_height*k)).sum())
    ja=2*coefficient+np.euler_gamma+np.log(np.pi)-np.log(4*np.pi)
    ref=json.loads((OUT/"moments.json").read_text())
    tests=[]
    m=11
    for gap in (1,2,3):
        t,x=.34,.34+gap*.04
        a=sites(t,m,0.)
        b=sites(x,m,gap/2)
        ds=np.linalg.norm(a[:,None,:]-b[None,:,:],axis=-1)
        direct=-2*np.log(ds).sum()-2*m*m*averaged_kernel(t,x)
        dlog=(np.log(x/(1-x))-np.log(t/(1-t)))/2
        predicted=-2*m*np.log1p(-(-1.)**gap*np.exp(-m*dlog))
        tests.append(dict(gap=gap,direct=direct,product=predicted,residual=direct-predicted))
    d=np.linalg.norm(a[:,None,:]-a[None,:,:],axis=-1)
    self_term=-np.log(d[~np.eye(m,dtype=bool)]).sum()-m*(m-1)*averaged_kernel(t,t)
    self_residual=self_term+m*np.log(m)
    radial=radial_check()
    errs=[abs(x["residual"]) for x in tests]+[abs(self_residual),abs(radial["residual"]),
          abs(coefficient-ref["ordered_log_coefficient"]),abs(ja-ref["J_A"])]
    assert max(errs)<1e-11
    result=dict(command="python check_latitude_rings.py",seconds=time.perf_counter()-start,
        seed=None,python=platform.python_version(),numpy=np.__version__,fourier_terms=len(k),
        coefficient=coefficient,coefficient_residual=coefficient-ref["ordered_log_coefficient"],
        J_A=ja,J_A_residual=ja-ref["J_A"],m=m,ring_pairs=tests,same_ring_residual=self_residual,
        radial_identity=radial,max_absolute_residual=max(errs),evidence_level="numerical-evidence")
    (OUT/"latitude-ring-checks.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
    record_path=OUT/"results.json"
    record=json.loads(record_path.read_text())
    record["latitude_ring_check"]={k:result[k] for k in ("command","seconds","seed","python",
                                                         "numpy","max_absolute_residual")}
    record["latitude_ring_check"]["data_file"]="latitude-ring-checks.json"
    record_path.write_text(json.dumps(record,indent=2),encoding="utf-8")
    print(json.dumps(result))


if __name__=="__main__":
    run()
