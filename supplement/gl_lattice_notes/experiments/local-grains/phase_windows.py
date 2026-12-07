"""Check the comb energy identity on smooth displacements and rough phases."""
import json
import math
import platform
import sys
import time
from pathlib import Path

import numpy as np


def energy(f):
    m = len(f)
    p = np.fft.fftfreq(m)
    jx = np.arange(-10, 11)[:, None]
    kappa = 2 * math.pi / math.sqrt(3)
    gap = 0.
    theta = 0.
    for r in range(-8, 9):
        def kernel(x):
            return np.exp(-kappa*((jx+x)**2-(jx+x)*r+r*r)).sum(axis=0)
        a = np.fft.fft(f * np.roll(f.conj(),r)) / m
        assert abs((abs(a)**2).sum()-1) < 2e-13
        ref = kernel(0)[0]
        gap += (kernel(p)-ref) @ abs(a)**2
        theta += ref
    return theta, gap


def main():
    start = time.perf_counter()
    seed = 20261118
    rng = np.random.default_rng(seed)
    rows = []
    for m in (16,32,64,128,256,512,1024):
        t = np.arange(m)
        for name, phase in (("affine",2*math.pi*3*t/m),
                            ("displacement",m*.009*np.cos(2*math.pi*t/m)),
                            ("iid",rng.uniform(-math.pi,math.pi,m))):
            f = np.exp(1j*phase)
            h = f*np.roll(f.conj(),1)
            S = np.mean(abs(np.roll(h,-1)-h)**2)
            theta, gap = energy(f)
            kappa = 2*math.pi/math.sqrt(3)
            q = math.exp(-math.pi*math.sqrt(3)/2)
            P = math.sqrt(math.pi/kappa)
            U = sum(n*n*q**(n*n) for n in range(2,10))
            assert abs(theta-1.159595266963928) < 1e-13
            assert P*q*q*S-2e-13 <= gap <= 2*P*(q+U)**2*S+2e-13
            rows.append(dict(m=m,state=name,S=float(S),gap=float(gap),m2gap=float(m*m*gap)))
    rec=dict(command="python phase_windows.py",python=sys.version,numpy=np.__version__,
             platform=platform.platform(),seed=seed,seconds=time.perf_counter()-start,
             evidence="numerical-evidence",cutoffs=dict(r=8,h=10),data=rows)
    Path(__file__).with_name("results.json").write_text(json.dumps(rec,indent=2),encoding="utf8")


if __name__ == "__main__":
    main()
