"""Normal-depth diagnostics of previously saved fields, without optimization."""
from pathlib import Path
import json
import numpy as np
from scipy.integrate import cumulative_trapezoid

root=Path(__file__).resolve().parent
source=json.loads((root/"wall-pell-test.json").read_text())
result=[]
for r in source["runs"]:
    T,M,P=r["T"],r["M"],r["P"]
    j=np.arange(r["j0"],int(15*T)+10)
    rid=j-r["j0"]
    c=np.where(j%M==0,np.sqrt(M)*np.where((j//M)%2==0,1.+0j,1j),0j)
    a=np.asarray(r["c_re"])+1j*np.asarray(r["c_im"])
    c[rid<len(a)]=a
    centers=(j+M*r["zeta"])/T
    y=np.linspace(-.5,10.,1051)
    g=c[None,:]*np.exp(-np.pi*(y[:,None]-centers[None,:])**2)
    power=lambda k:abs(np.sqrt(2)/T*np.sum(g[:,k:]*g[:,:-k].conj(),axis=1))**2
    p26,p15=power(26),power(15)
    win=1/P
    def average(v):
        f=cumulative_trapezoid(v,y,initial=0)
        return (np.interp(y+win/2,y,f)-np.interp(y-win/2,y,f))/win
    def zeros(v):
        ids=np.flatnonzero((v[:-1]*v[1:]<0)&(y[:-1]>=.55)&(y[1:]<=9))
        return [float(y[k]-v[k]*(y[k+1]-y[k])/(v[k+1]-v[k])) for k in ids]
    edges=np.array([.55,1.48,2.43,3.36,4.30,5.23,6.16,7.09,8.02,8.95])
    ge=c*np.exp(-np.pi*(edges[:,None]-centers[None,:])**2)
    counts=[]
    for n in (2048,4096,8192):
        slab=np.zeros((len(edges),n),complex)
        slab[:,j%n]=ge
        field=np.fft.fft(slab,axis=1)
        jump=np.angle(np.roll(field,-1,axis=1)*field.conj())
        ww=np.rint(jump.sum(axis=1)/(2*np.pi)).astype(int)
        counts.append((ww[:-1]-ww[1:]).tolist())
    result.append(dict(label=r["label"],crossings_raw= zeros(p26-p15),
        crossings_averaged=zeros(average(p26)-average(p15)),window_width=win,
        edges=edges.tolist(),winding_counts=counts[-1],grid_stability=(counts[-1]==counts[-2]==counts[-3]),
        minimum_cut_modulus=float(2**.25/np.sqrt(T)*abs(field).min()),
        max_phase_jump=float(abs(jump).max()),sample_y=y[::5].tolist(),
        pow26=average(p26)[::5].tolist(),pow15=average(p15)[::5].tolist()))
    print(r["label"],result[-1]["crossings_averaged"],result[-1]["crossings_raw"],counts[-1],
          result[-1]["minimum_cut_modulus"],result[-1]["grid_stability"])
(root/"wall-pell-test-depth.json").write_text(json.dumps(result,separators=(",",":"))+"\n")
