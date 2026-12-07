"""Continuous normal-window power of saved stationary LLL fields, without refitting."""
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss

work = Path(__file__).resolve().parent
src = work
runs = json.loads((src / "wall-incommensurate-branches.json").read_text())["runs"]
old = json.loads((src / "wall-incommensurate-depth.json").read_text())["runs"]


def contrast(run, order):
    M, T, P = run["M"], run["T"], run["P"]
    active = np.array(run["c_re"]) + 1j*np.array(run["c_im"])
    j0 = run["j0"]
    j = np.arange(j0, max(j0 + len(active) + 1, int(30*T)))
    centers = (j+M*run["zeta"])/T
    c = np.zeros(len(j),complex)
    c[:len(active)] = active
    mask = (j >= j0+len(active)) & (j % M == 0)
    c[mask] = np.sqrt(M)*np.where((j[mask]//M)%2==0,1,1j)
    nodes, weights = leggauss(order)
    terms = []
    for n in (4,7):
        coeff = (np.sqrt(2)/T) * np.exp(-np.pi*(n/T)**2/2) * (c[:-n]*c[n:].conj())
        midpoint = (centers[:-n]+centers[n:])/2
        terms.append((coeff,midpoint))
    def calc(y):
        points=y+nodes/P
        S = []
        for coeff,mid in terms:
            h=np.sum(np.exp(-2*np.pi*(points[:,None]-mid[None,:])**2)*coeff,axis=1)
            S.append(np.sum(weights*abs(h)**2)/2)
        return (S[1]-S[0])/(S[1]+S[0])
    return calc


results={}
for H in (14,22):
    for name,key in (("four","seven_seeded"),("five","eight_seeded")):
        run=next(r for r in runs if (r["width"],r["branch"],r["w"])==(H,key,0.09))
        original=next(r for r in old if (r["width"],r["branch"],r["w"])==(H,key,0.09))
        for order in (32,64):
            Q=contrast(run,order)
            lo,hi=(4,4.5) if name=="four" else (5,5.5)
            assert Q(lo)>0>Q(hi)
            for i in range(45):
                mid=(lo+hi)/2
                if Q(mid)>0: lo=mid
                else: hi=mid
            print(H,name,order,"number of saved active orbitals",len(run["c_re"]),"crossing:",(lo+hi)/2,"original:",original["seven_four_crossovers"])
        if H==22:
            results[name]=[[k/10,Q(k/10)] for k in range(10,81)]
            results[name+"_root"]=(lo+hi)/2
print("shift at H=22:", results["five_root"]-results["four_root"])
(work/"density-readout.json").write_text(json.dumps(results,indent=2)+"\n")
