"""Cross-check finite-cell counts exactly and shear conventions in binary64."""
import json
import math
import platform
import sys
import time
from pathlib import Path


def norm(z):
    x, y = z
    return x*x - x*y + y*y


def mul(z, w):
    x, y = z
    a, b = w
    return x*a-y*b, x*b+y*a-y*b


def conj(z):
    return z[0]-z[1], -z[1]


def ideal_generator(z, w):
    while w != (0, 0):
        x, y = mul(z, conj(w))
        den = norm(w)
        remainders = []
        for i in (x//den, x//den+1):
            for j in (y//den, y//den+1):
                a, b = mul((i, j), w)
                remainders.append((z[0]-a, z[1]-b))
        rem = min(remainders, key=norm)
        assert norm(rem) < den
        z, w = w, rem
    return z


def product_formula(n):
    d, count = 2, 1
    while d*d <= n:
        power = 0
        while n % d == 0:
            n //= d
            power += 1
        if d % 3 == 1:
            count *= power+1
        d += 1
    return count*(2 if n % 3 == 1 and n > 1 else 1)


def vector_count(z, w):
    # q*z has the same norm as z. Test integrality of q*w directly.
    den = norm(z)
    edge = math.isqrt(4*den//3)
    factor = mul(w, conj(z))
    n = 0
    for s in range(-edge, edge+1):
        discr = 4*den-3*s*s
        t = math.isqrt(discr)
        if t*t != discr or (s+t) % 2:
            continue
        for r in {(s+t)//2, (s-t)//2}:
            coords = mul((r, s), factor)
            n += all(x % den == 0 for x in coords)
    assert n % 6 == 0
    return n//6


def check_cells(max_index):
    tested = 0
    for a in range(1, max_index+1):
        for c in range(1, max_index//a+1):
            for b in range(a):
                z, w = (a, 0), (b, c)
                predicted = product_formula(norm(ideal_generator(z, w)))
                assert predicted == vector_count(z, w)
                tested += 1
    examples = {}
    for m in (2, 7, 13, 49):
        orientations = vector_count((m, 0), (0, m))
        examples[str(m)] = [orientations, m*m*orientations]
    return {"max_index":max_index, "Hermite_normal_forms_checked":tested,
            "homothetic_examples_orientations_and_rays":examples}


def check_elasticity(truncation):
    pi = math.pi
    ell = math.sqrt(2/math.sqrt(3))
    points = [(ell*(r+s/2), s/ell)
              for r in range(-truncation,truncation+1)
              for s in range(-truncation,truncation+1)]
    def moment(j):
        return math.fsum(r2**(j/2)*math.exp(-pi*r2)
                         for x,y in points for r2 in [x*x+y*y])
    theta = moment(0)
    kappa = pi**4*moment(4)-pi*pi*theta
    modulus = kappa/(8*pi*pi)
    finite_diff = {}
    for g in (0.04, 0.02, 0.01, 0.005, 0.0025):
        vals = [math.fsum(math.exp(-pi*((x+sign*g*y)**2+y*y))
                          for x,y in points) for sign in (1,-1)]
        finite_diff[str(g)] = (sum(vals)/2-theta)/(2*g*g)
    assert abs(2*pi*moment(2)-theta) < 1e-13
    assert abs(finite_diff["0.0025"]-modulus) < 2e-6
    return {"box_halfwidth":truncation, "theta":theta, "kappa":kappa,
            "C2_over_gn2":modulus, "shear_finite_difference":finite_diff}


def square_cells():
    ell = math.sqrt(2/math.sqrt(3))
    points = [(ell*(i+j/2),j/ell) for i in range(-9,10) for j in range(-9,10)]
    def theta(t):
        return math.fsum(math.exp(-math.pi*(math.exp(2*t)*x*x+math.exp(-2*t)*y*y))
                         for x,y in points)
    theta0=theta(0)
    p,q=1,0
    pell=[]
    for _ in range(4):
        p,q=2*p+3*q,p+2*q
        n=2*p*q
        assert (p*p+3*q*q)**2-3*n*n == 1
        t=0.5*math.asinh(ell**2/(2*n))
        pell.append({"p":p,"q":q,"N":n,"integer_gap":1,
                     "N_squared_times_trial_excess":n*n*(theta(t)-theta0)})
    gap_examples={}
    for n in (6, 100, 1000, 1001):
        floor=math.isqrt(3*n*n)
        gap_examples[str(n)]=(floor+1)**2-3*n*n
    return {"Pell_square_trials":pell,
            "lower_bound_on_integer_gap_for_any_Bravais_state":gap_examples}


if __name__ == "__main__":
    start = time.perf_counter()
    report = {"command":"python check_observables.py", "python":sys.version,
              "platform":platform.platform(), "random_seed":None,
              "exact_orientation_check":check_cells(64),
              "binary64_elasticity_checks":[check_elasticity(t) for t in (6,10)],
              "square_checks":square_cells(),
              "scope":"Integer enumeration is exact. Floating-point checks illustrate the analytic shear identity."}
    report["elapsed_seconds"] = time.perf_counter()-start
    (Path(__file__).parent/"computation-record.json").write_text(
        json.dumps(report, indent=2)+"\n", encoding="utf-8")
    print(report["exact_orientation_check"], report["binary64_elasticity_checks"][-1])
