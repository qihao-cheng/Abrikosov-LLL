"""Sharp optical-wall finite-amplitude tests at (M,m)=(15,26)."""
from pathlib import Path
import json
import runpy
import socket
import sys
import time
import numpy as np
import scipy

root=Path(__file__).resolve().parent
api=runpy.run_path(str(root/"wall-challenge.py"))
audit=runpy.run_path(str(root/"optical-wall-check.py"))

def diagnostics(r):
    field=audit["Profile"](r)
    zs=field.visible_zeros(lo=-.35,hi=2.7,threshold=.1)
    spaces={"outer":(.55,1.12),"surface_layer":(.55,1.48),"outer_four_units":(0.,4.)}
    power={}
    nx=2**int(np.ceil(np.log2(2*len(field.j)+3)))
    for key,(lo,hi) in spaces.items():
        h=np.linspace(lo,hi,81)
        density=abs(field.fields_grid(h,nx))**2
        coeff=np.fft.rfft(density,axis=1)/nx
        ps=np.trapezoid(abs(coeff[:,1:])**2,h,axis=0)
        ind=np.argsort(-ps)[:4]
        rows=[z for z in zs if lo<z[1]<hi]
        power[key]=dict(y=[lo,hi],zeros=len(rows) if hi<2.7 else None,
            zero_height_range=[min(z[1] for z in rows),max(z[1] for z in rows)] if rows and hi<2.7 else None,
            top_harmonics=[(int(i+1),float(ps[i]/sum(ps))) for i in ind],
            share26=float(ps[25]/sum(ps)),share15=float(ps[14]/sum(ps)))
    return dict(surface=power,visible_zeros=zs,realspace=field.check(panelsize=.3))

def main():
    t0=time.monotonic()
    f=root/"wall-nested.json"
    if not f.exists():f=root/"wall-data.json"
    allruns=json.loads(f.read_text())["runs"]
    pick=lambda angle:next(r for r in allruns if (r["angle"],r["M"],r["w"],r["width"])==(angle,1,0,10))
    far,near=pick(30),pick(0)
    H,M,m=10,15,26
    wall=api["Wall"](far["P"],M,H,0.)
    initial=[("primitive",0.,wall.start(0.,0,0.,far))]
    for d in (3.,5.,7.):
        initial.append((f"aligned-depth-{d}",d,api["profile"](wall,far,near,m,d,.37,.20,.40)))
    data=dict(host=socket.gethostname(),python=sys.version.split()[0],numpy=np.__version__,scipy=scipy.__version__,
              steps=600,H=H,M=M,m=m,mix_width=.37,lateral_shift=.20,relative_phase=.4,runs=[])
    for label,d,z in initial:
        er0,gr0=wall.objective(z)
        res=api["opt"](wall,z,600)
        z=res.x;c=z[:wall.na]+1j*z[wall.na:-1]
        r=dict(label=label,seed_depth=d,w=0.,angle=30,H=H,width=H,M=M,T=wall.T,P=wall.P,
               zeta=z[-1],j0=int(wall.ids[0]),c_re=c.real.tolist(),c_im=c.imag.tolist(),
               initial_energy=er0,initial_grad_inf=float(max(abs(gr0))),energy=float(res.fun),
               grad_inf=float(max(abs(res.jac))),registry_gradient=float(res.jac[-1]),
               status=str(res.message),steps=int(res.nit),success=bool(res.success))
        r.update(diagnostics(r))
        data["runs"].append(r)
        data["elapsed_seconds"]=time.monotonic()-t0
        (root/"wall-pell-test.json").write_text(json.dumps(data,separators=(",",":"))+"\n")
        print(label,er0,r["energy"],r["grad_inf"],r["steps"],r["surface"]["outer"],
              r["realspace"]["difference"],flush=True)

if __name__=="__main__":main()
