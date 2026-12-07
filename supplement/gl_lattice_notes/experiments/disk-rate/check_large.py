"""Evaluate saved large-radius trials by polar integration, independently of quartic weights."""
import json
from pathlib import Path

import numpy as np
from scipy.fft import ifft, next_fast_len
from scipy.special import gammainc, gammaln, roots_legendre

OUT = Path(__file__).resolve().parent


def direct(radius, coeff, order):
    nodes, weights = roots_legendre(order)
    r = (nodes+1)*radius/2
    area = np.pi*radius**2
    j = np.arange(len(coeff))
    angular = next_fast_len(2*len(j)+1)
    c = coeff/np.sqrt(gammainc(j+1,area))
    logs = gammaln(j+1)
    second = fourth = 0.
    for sl in range(0,order,8):
        z = r[sl:sl+8,None]
        t = np.pi*z**2
        scaled = np.exp((-t+j*np.log(t)-logs)/2)*c
        rho = abs(ifft(scaled,n=angular,axis=1)*angular)**2
        radial_weights = weights[sl:sl+8]*z[:,0]/radius
        second += np.dot(radial_weights,rho.mean(axis=1))
        fourth += np.dot(radial_weights,(rho*rho).mean(axis=1))
    return fourth/second**2, abs(second*area-1)


if __name__=="__main__":
    rows=[]
    for radius in (8,24,48,64):
        coeff=np.load(OUT/f"best-R{radius}-m5.npy")
        radius_record=json.loads((OUT/f"result-R{radius}-m5.json").read_text())
        val=min(x["beta"] for x in radius_record["starts"])
        for order in (6*radius+24,9*radius+32):
            quad,norm_error=direct(radius,coeff,order)
            rows.append(dict(R=radius,radial_order=order,ratio_difference=quad-val,
                             mass_error=norm_error))
    assert max(abs(x["ratio_difference"]) for x in rows)<2e-8, rows
    (OUT/"large-checks.json").write_text(json.dumps(rows,indent=2),encoding="utf-8")
    print(rows)
