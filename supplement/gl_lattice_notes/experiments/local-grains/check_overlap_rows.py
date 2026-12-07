"""Single-core Parseval and row-projection checks for m = 3, 4, 6."""
import cmath
import json
import math
from pathlib import Path
import platform
import random
import time

SEED = 20261118


def cases(m, rng):
    n = m*m
    def row(b, values):
        c = [0j]*n
        c[b::m] = values
        return c

    def phase():
        return cmath.exp(2j*math.pi*rng.random())

    zero = row(0, [1]*m)
    shifted = row(m-1, [cmath.exp(2j*math.pi*2*t/m) for t in range(m)])
    arbitrary = row(1, [phase() for _ in range(m)])
    mixed = [math.sqrt(.75)*x + math.sqrt(.25)*y for x,y in zip(zero, shifted)]
    heterogeneous = row(1, [(.3 + (t+1)/m)*phase() for t in range(m)])
    almost = [y + .06*x for x,y in zip(zero, heterogeneous)]
    random_state = [complex(rng.gauss(0,1), rng.gauss(0,1)) for _ in range(n)]
    one = [0j]*n
    one[m+1] = 1
    return [('single-row',zero), ('affine-shifted',shifted), ('single-row-random-phases',arbitrary),
            ('two-rows',mixed), ('unequal-magnitudes',heterogeneous), ('perturbed-row',almost),
            ('random-complex',random_state), ('single-site',one), ('full-uniform',[1]*n)]


def verify(m, name, coeffs):
    n = m*m
    length = math.sqrt(math.fsum(abs(z)**2 for z in coeffs))
    c = [z/length for z in coeffs]
    probs = [abs(z)**2 for z in c]
    masses = [math.fsum(probs[b::m]) for b in range(m)]
    clock = [cmath.exp(-2j*math.pi*j/n) for j in range(n)]

    def weyl(k, s):
        return abs(sum(c[j]*c[(j-s) % n].conjugate()*clock[k*j % n] for j in range(n)))**2

    q_axis = [weyl(k,0) for k in range(n)]
    b_clock = math.fsum(q_axis[::m])/m
    variance_clock = math.fsum(q_axis)/m-b_clock
    b_row = math.fsum(x*x for x in masses)
    variance_row = m*math.fsum((p-masses[j%m]/m)**2 for j,p in enumerate(probs))
    error_b = abs(b_clock-b_row)
    error_var = abs(variance_clock-variance_row)
    assert max(error_b,error_var) < 3e-12
    energy = 1-b_clock+variance_clock
    b = max(range(m), key=masses.__getitem__)
    v = [0j]*n
    for j in range(b,n,m):
        v[j] = (c[j]/abs(c[j]) if c[j] else 1.)/math.sqrt(m)
    dist2 = math.fsum(abs(x-y)**2 for x,y in zip(c,v))
    assert abs(math.fsum(abs(z)**2 for z in v)-1) < 1e-14
    assert dist2 <= 7*energy + 3e-12
    out = dict(m=m, case=name, B_clock=b_clock, B_row=b_row, variance_clock=variance_clock,
               variance_row=variance_row, E=energy, chosen_row=b, row_mass=masses[b],
               distance_squared=dist2, seven_E_minus_distance_squared=7*energy-dist2,
               absolute_B_error=error_b, absolute_variance_error=error_var)
    if name in ('single-row','affine-shifted'):
        q = [[weyl(k,s) for s in range(n)] for k in range(n)]
        defect = max(abs(q[k][s] - int(k%m == 0 and s%m == 0)) for k in range(n) for s in range(n))
        factor = -2*math.pi/math.sqrt(3)
        g = range(-6*m,6*m+1)
        beta = math.fsum(math.exp(factor*(k*k-k*s+s*s)/n)*q[k%n][s%n] for k in g for s in g)
        tri = math.fsum(math.exp(factor*(k*k-k*s+s*s)) for k in range(-9,10) for s in range(-9,10))
        assert max(defect, abs(beta-tri)) < 3e-12
        out.update(full_weyl_indicator_error=defect, beta_cutoff=beta, theta_cutoff=tri,
                   absolute_gaussian_error=abs(beta-tri))
    return out


def run_checks():
    start = time.perf_counter()
    rng = random.Random(SEED)
    data = [verify(m,name,coeffs) for m in (3,4,6) for name,coeffs in cases(m,rng)]
    return dict(command="python check_overlap_rows.py", seed=SEED,
                python=platform.python_version(), platform=platform.system(),
                libraries="Python standard library; scalar loops", sizes=[3,4,6],
                seconds=time.perf_counter()-start, evidence="numerical-evidence", data=data)

if __name__ == "__main__":
    result = run_checks()
    Path(__file__).with_name("overlap-rows.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"{len(result['data'])} cases, {result['seconds']:.3f} seconds")
