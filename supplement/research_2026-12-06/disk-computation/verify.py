"""Certified disk response bounds. Python 3, standard library, no data files."""
from fractions import Fraction as F
from math import comb, factorial, isqrt
from pathlib import Path
import argparse
import json


BASE = 2**1024
RING = 14
LEVEL = 120


def ceildiv(p, q):
    return -((-p) // q)


class I:
    """Interval with integer endpoints in units of 1/BASE."""

    def __init__(self, lo, hi):
        assert lo <= hi
        self.lo, self.hi = lo, hi

    @classmethod
    def rational(cls, x):
        x = F(x)
        return cls(BASE*x.numerator // x.denominator,
                   ceildiv(BASE*x.numerator, x.denominator))

    def __add__(self, y):
        return I(self.lo + y.lo, self.hi + y.hi)

    def scale(self, p):
        return I(min(p*self.lo, p*self.hi), max(p*self.lo, p*self.hi))

    def divint(self, q):
        assert q > 0
        return I(self.lo // q, ceildiv(self.hi, q))

    def __mul__(self, y):
        endpoints = [x*z for x in (self.lo, self.hi) for z in (y.lo, y.hi)]
        return I(min(endpoints)//BASE, ceildiv(max(endpoints),BASE))

    def __truediv__(self, y):
        assert y.lo > 0
        return self * I(BASE**2//y.hi, ceildiv(BASE**2,y.lo))

    def sqrt(self):
        assert self.lo >= 0
        hi = isqrt(BASE*self.hi)
        return I(isqrt(BASE*self.lo), hi + int(hi**2 < BASE*self.hi))

    def absolute(self):
        lo = 0 if self.lo <= 0 <= self.hi else min(abs(self.lo), abs(self.hi))
        return I(lo, max(abs(self.lo), abs(self.hi)))

    def power(self, n):
        assert n >= 0
        v, out = self, I.rational(1)
        while n:
            if n % 2:
                out = out * v
            n //= 2
            if n:
                v = v * v
        return out

    def outward(self, digits):
        scale = 10**digits
        def decimal(i):
            return f"{i//scale}.{i%scale:0{digits}d}"
        assert self.lo >= 0
        return [decimal(self.lo*scale//BASE), decimal(ceildiv(self.hi*scale,BASE))]


def atan_reciprocal(q):
    total = sum((F((-1)**n, (2*n+1)*q**(2*n+1)) for n in range(256)), F(0))
    return I(I.rational(total).lo, I.rational(total + F(1,513*q**513)).hi)


def exp_minus_c(c):
    x = c.scale(-1).divint(8)
    assert x.absolute().hi < BASE//2
    term = total = I.rational(1)
    for j in range(1,201):
        term = (term*x).divint(j)
        total = total+term
    assert 2*BASE < 2**201*factorial(201)
    return (total+I(-1,1)).power(8)


def multiply_eisenstein(s, t):
    # Coordinates in the basis (1, exp(i*pi/3)).
    a,b = s
    c,d = t
    return a*c-b*d, a*d+b*c+b*d


def compute():
    zero, one = I.rational(0), I.rational(1)
    pi = atan_reciprocal(5).scale(16) + atan_reciprocal(239).scale(-4)
    c = pi.scale(2) / I.rational(3).sqrt()
    q = exp_minus_c(c)
    halfq = q.sqrt()
    theta, theta_half = zero, zero
    moments = {n: zero for n in range(6,LEVEL+1,6)}
    # Unitless point p+s*exp(i*pi/3). Its imaginary parts cancel by reflection.
    for p in range(-RING,RING+1):
        for s in range(-RING,RING+1):
            if abs(p+s) > RING:
                continue
            m = p*p+p*s+s*s
            weight = q.power(m)
            theta += weight
            theta_half += halfq.power(m)
            sixth = (1,0)
            for _ in range(6):
                sixth = multiply_eisenstein(sixth, (p,s))
            power = (1,0)
            for n in moments:
                power = multiply_eisenstein(power,sixth)
                moments[n] += weight.scale(2*power[0]+power[1]).divint(2)
    cutoff = I.rational(F(1,10**60))
    theta += I(0,cutoff.hi)
    theta_half += I(0,cutoff.hi)
    norm = theta*theta.sqrt()
    responses = {}
    source_norm_squared = zero
    for n,moment in moments.items():
        a = (c.power(n//2) * moment) / (norm * I.rational(factorial(n)).sqrt())
        a += I(-cutoff.hi,cutoff.hi)
        weight = I.rational(F(comb(2*n,n),4**n*(2*n-1)))
        mass = a.absolute().power(2)
        source_norm_squared += mass
        responses[n] = mass*weight
    surface = sum(responses.values(), zero)
    remainder = I.rational(676*F(3,4)**(LEVEL+1))
    surface += I(0,remainder.hi)
    source_norm_squared += I(0,remainder.hi)
    finite_radius_error = source_norm_squared / (I.rational(2).sqrt()*pi)
    M = (theta_half / theta).sqrt()
    cap1 = I.rational(2)/(I.rational(3)*I.rational(3).sqrt())
    cap2 = M*(M.power(2)+one.scale(-1))
    G = I(max(cap1.lo,cap2.lo), max(cap1.hi,cap2.hi))
    C = (M.power(2)+one).scale(2)+(M+G).scale(2).power(2)
    beta_bound = theta.power(2)*surface.scale(4)/(pi*C)
    assert beta_bound.lo*10**12 > 66815917*BASE
    assert responses[6].lo*1000 > surface.hi*996
    # Improve the sup bound using the exact first-shell Weyl sign.
    sharp_M = ((theta_half+halfq.scale(-3))/theta).sqrt()
    cap2 = sharp_M*(sharp_M.power(2)+one.scale(-1))
    sharp_G = I(max(cap1.lo,cap2.lo),max(cap1.hi,cap2.hi))
    A2 = sharp_M.power(2).scale(6)+one.scale(-2)
    A3 = (sharp_M*sharp_G).scale(8)
    A4 = sharp_G.power(2).scale(4)
    def derivative(x):
        return one.scale(4) + (A2*x).scale(-2) + (A3*x.power(2)).scale(-3) + (A4*x.power(3)).scale(-4)
    assert A2.lo>0 and derivative(one).hi<0
    lo,hi = 0,BASE
    for _ in range(90):
        m = (lo+hi)//2
        d = derivative(I(m,m))
        if d.lo>0:
            lo=m
        elif d.hi<0:
            hi=m
        else:
            break
    t=I(lo,hi)
    trial_gain=t.scale(4)+(A2*t.power(2)).scale(-1)+(A3*t.power(3)).scale(-1)+(A4*t.power(4)).scale(-1)
    better_beta=theta.power(2)*surface*trial_gain/pi
    assert better_beta.lo*10**12 > 254381473*BASE
    examples = {}
    for R in (5,10,20):
        gain = surface.divint(R)+finite_radius_error.divint(R**3).scale(-1)
        x = theta*trial_gain*gain/pi
        assert x.lo>0
        examples[str(R)] = (theta*x/(one+x)).outward(12)
    # Independent trace check from the cubic moment of the real-space density.
    shell = [(p,s,p*p+p*s+s*s) for p in range(-6,7) for s in range(-6,7)
             if abs(p+s)<=6]
    counts = {}
    for p,s,m in shell:
        for x,y,n in shell:
            i,j = p+x,s+y
            exponent = m+n+i*i+i*j+j*j
            counts[exponent] = counts.get(exponent,0) + (1 if (p*y-s*x)%2==0 else -1)
    cubic = sum((halfq.power(k).scale(v) for k,v in counts.items()),zero)
    err = I.rational(F(1,10**18))
    cubic += I(-err.hi,err.hi)
    independent_norm = cubic/theta.power(3)+(one/theta).scale(-1)
    assert max(source_norm_squared.lo,independent_norm.lo) <= min(source_norm_squared.hi,independent_norm.hi)
    return {"precision_bits":1024, "hexagon_radius":RING, "largest_level":LEVEL,
            "theta":theta.outward(14), "response":surface.outward(12),
            "response_from_level_six":responses[6].outward(12),
            "trial_lower_bound_for_beta_coefficient":beta_bound.outward(12),
            "sharp_density_trial_supremum_bound_M":sharp_M.outward(12),
            "best_step_in_refined_polynomial_bound":t.outward(12),
            "refined_trial_gain":trial_gain.outward(12),
            "refined_trial_lower_bound_for_beta_coefficient":better_beta.outward(12),
            "guaranteed_ratio_defect_bound_at_selected_radii":examples,
            "squared_cell_norm_of_source": source_norm_squared.outward(12),
            "independent_squared_norm_from_density":independent_norm.outward(12),
            "finite_radius_error_Q":finite_radius_error.outward(12),
            "positive_gain_radius":(finite_radius_error/surface).sqrt().outward(9),
            "quadratic_bound_C":C.outward(12)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output",type=Path)
    args = parser.parse_args()
    result = json.dumps(compute(), indent=2)
    if args.output:
        args.output.write_text(result+"\n",encoding="utf-8")
    print(result)
