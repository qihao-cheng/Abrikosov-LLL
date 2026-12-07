"""Outward interval enclosures and exact integer grid test for the triangular symbol."""
import json
import math
import platform
import time
from fractions import Fraction
from pathlib import Path

import gmpy2
import numpy as np
import mpfr_intervals as iv

HERE = Path(__file__).resolve().parent
pi = iv.pi
ell = iv.sqrt(2 / iv.sqrt(3))
UNIT = 2**26
GRID = 256
ERR = Fraction(1, 100000)


def points(order):
    for p in range(-order, order + 1):
        for q in range(-order, order + 1):
            if abs(p + q) <= order:
                yield ell * (p + iv.mpf(q) / 2), ell * iv.sqrt(3) * q / 2


def analytic_bounds():
    theta, second, fourth, sixth, hol, c2 = [iv.mpf(0) for _ in range(6)]
    for x, y in points(12):
        r = iv.sqrt(x*x + y*y)
        g = iv.exp(-pi*r*r)
        z = 2*pi*r
        theta += g
        second += g*r**2
        fourth += g*r**4
        sixth += g*r**6
        hol += g*(z**6/math.factorial(6) + z**12*iv.exp(z/4)/(4**6*math.factorial(12)))
        lower = max(iv.mpf(0), r - iv.mpf(7)/10)
        c2 += (4*pi**2*(r + iv.mpf(7)/10)**2 + 2*pi)*iv.exp(-pi*lower**2)
    # Tail j>=13 is bounded in the proof for each individual positive sum.
    tail = iv.mpf([0, 1]) / 10**12
    theta, second, fourth, sixth, hol, c2 = [a + tail for a in (theta, second, fourth, sixth, hol, c2)]
    kappa = pi**4*fourth - pi**2*theta
    small = kappa - (4*(2*pi)**6*sixth/720 + 2*hol)/16
    curvature = 4*(2*pi)**2*second + 2*c2
    assert small > 1 and curvature < 1200 and theta < iv.mpf(116)/100
    return dict(kappa=str(kappa), near_origin_lower=str(small), second_derivative_bound=str(curvature))


def quantize(v):
    v = v * UNIT
    q = round(float(v.mid))
    assert abs(q) <= UNIT and v >= q - 1 and v <= q + 1
    return q


def factors(axis, axis_center, cross_center, shifted):
    real, imag = [], []
    for t in axis:
        g = iv.exp(-pi*(axis_center + (t if shifted else 0))**2)
        angle = 2*pi*cross_center*t
        real.append(quantize(g * iv.cos(angle)))
        imag.append(quantize(g * iv.sin(angle)))
    return np.array(real, np.int64), np.array(imag, np.int64)


def outer_certificate():
    # Rectangle contains a closed dihedral sector of the triangular Voronoi cell.
    ix, iy = range(140), range(81)
    assert ell/2 < iv.mpf(139)/GRID and ell/(2*iv.sqrt(3)) < iv.mpf(80)/GRID
    assert 139**2+80**2 < (Fraction(7,10)*GRID)**2
    xs, ys = ([iv.mpf(i)/GRID for i in axis] for axis in (ix, iy))
    shape = (len(ix), len(iy))
    s, cr, ci = [np.zeros(shape, np.int64) for _ in range(3)]
    sites = list(points(4))
    assert len(sites) == 61 and 2*len(sites)*UNIT**2 < 2**63
    assert Fraction(4*len(sites), UNIT) + Fraction(1,10**10) < ERR
    for ax, ay in sites:
        for shifted in (False, True):
            xr, xi = factors(xs, ax, -ay, shifted)
            yr, yi = factors(ys, ay, ax, shifted)
            real = np.outer(xr, yr) - np.outer(xi, yi)
            if shifted:
                cr += real
                ci += np.outer(xr, yi) + np.outer(xi, yr)
            else:
                s += real
    # Any rectangle intersecting r>=1/4 has all vertices at r>=1/4-sqrt(2)/GRID>0.244.
    assert iv.mpf(1)/4 - iv.sqrt(2)/GRID > iv.mpf(244)/1000
    theta_upper = Fraction(116, 100)
    tested = 0
    for i in ix:
        for j in iy:
            if i*i+j*j < (GRID*Fraction(244, 1000))**2:
                continue
            diag = 4*(Fraction(int(s[i,j]), UNIT**2)-ERR)-2*theta_upper-Fraction(1,100)
            re = Fraction(abs(int(cr[i,j])), UNIT**2)+ERR
            im = Fraction(abs(int(ci[i,j])), UNIT**2)+ERR
            assert diag > 0 and diag**2 > 4*(re**2+im**2), (i,j)
            tested += 1
    interpolated = Fraction(1,100)-Fraction(1200,4*GRID**2)
    assert interpolated > Fraction(1,100)*Fraction(7,10)**4
    return dict(grid=GRID, quantization=UNIT, points_per_sum=len(sites),
                tested_vertices=tested, certified_outer_lower=str(interpolated))


if __name__ == "__main__":
    start = time.perf_counter()
    out = dict(analytic=analytic_bounds(), outer=outer_certificate(), seed=None,
               python=platform.python_version(), gmpy2=gmpy2.version(), mpfr=gmpy2.mpfr_version(),
               precision_bits=iv.BITS, numpy=np.__version__)
    out["elapsed_seconds"] = time.perf_counter()-start
    (HERE/"symbol-certificate.json").write_text(json.dumps(out, indent=2)+"\n", encoding="utf8")
    print(out)
