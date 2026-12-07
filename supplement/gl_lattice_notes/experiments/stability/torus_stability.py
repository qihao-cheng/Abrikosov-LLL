"""Bounded overlap-polytope and pure-state Hessian diagnostics.

Run with the already installed numpy/scipy Python. No external data/services.
All artifacts are written beside this file. Q(a,b)=a*a-a*b+b*b is the
reciprocal triangular quadratic form (equivalent to the plus-sign form).
"""
import json
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
SEED = 20261104
THETA = 1.159595266963928
NODE_RESIDUES = {0, 1, 3, 4, 7, 9, 12, 13, 16, 19, 21, 25, 27, 28, 31}
ALPHA = np.sqrt(2 / np.sqrt(3))
A = ALPHA * np.array([[1., .5], [0., np.sqrt(3) / 2]])
LP_OPTIONS = {"primal_feasibility_tolerance": 1e-9,
              "dual_feasibility_tolerance": 1e-9}


def group(n):
    return np.array([(a, b) for a in range(n) for b in range(n)], dtype=int)


def form(a, b):
    return a*a - a*b + b*b


def shell_support(m, check_aliases=True):
    n = m*m
    g = group(n)
    ids = np.flatnonzero(form(g[:, 0], g[:, 1]) % n == 0)
    # Q(j+N z)/N = Q(j)/N + (2j1-j2)z1 + (2j2-j1)z2 + N Q(z).
    # This is an integer polynomial periodic modulo 36 in each z coordinate.
    # Hence a 36x36 exact residue scan covers ALL aliases, not a truncation.
    if check_aliases:
        for idx in ids:
            a, b = map(int, g[idx])
            residues = {(form(a, b)//n + (2*a-b)*u + (2*b-a)*v
                         + n*form(u, v)) % 36
                        for u in range(36) for v in range(36)}
            assert residues <= NODE_RESIDUES, (m, a, b, residues)
    return g, ids


def lagrangian_subgroups(n, permitted):
    # All index-n lattices containing n Z^2 have column HNF [[a,b],[0,d]],
    # a*d=n, 0<=b<a. Their quotient has order n, and determinant n gives
    # pairwise symplectic orthogonality modulo n.
    allowed = set(map(int, permitted))
    result = []
    for a in range(1, n+1):
        if n % a:
            continue
        d = n//a
        for b in range(a):
            ids = sorted({((a*x+b*y) % n)*n + (d*y) % n
                          for x in range(d) for y in range(a)})
            assert len(ids) == n
            if set(ids) <= allowed:
                result.append({"hnf": [[a, b], [0, d]], "ids": ids})
    return result


def weights(cell, n, cutoff=8.):
    radii = np.ceil(cutoff*np.linalg.norm(cell, axis=0)).astype(int)
    axes = [np.arange(-r, r+1) for r in radii]
    j = np.array(np.meshgrid(*axes, indexing="ij")).reshape(2, -1).T
    k = j @ np.linalg.inv(cell)
    gaussian = np.exp(-np.pi*np.sum(k*k, axis=1))
    ids = (j[:, 0] % n)*n + j[:, 1] % n
    return np.bincount(ids, weights=gaussian, minlength=n*n)


def symplectic_matrix(g, cols, n):
    wedge = (g[:, 0, None]*cols[None, :, 1]
             - g[:, 1, None]*cols[None, :, 0]) % n
    return np.cos(2*np.pi*wedge/n)/n


def restricted_polytope(m, rng):
    start = time.perf_counter()
    n = m*m
    g, ids = shell_support(m)
    lag = lagrangian_subgroups(n, ids)
    f = symplectic_matrix(g, g[ids], n)
    f[ids, np.arange(len(ids))] -= 1
    eq = np.vstack([f, np.eye(1, len(ids))])
    rhs = np.r_[np.zeros(n*n), 1.]
    singular = np.linalg.svd(f, compute_uv=False)
    rank = int(np.count_nonzero(singular > 1e-9))
    indicators = np.array([[int(int(i) in set(row["ids"])) for row in lag]
                           for i in ids], dtype=float)
    indicator_residual = float(np.max(np.abs(f @ indicators)))
    exclusive = [sum(indicators[:, j]*(indicators.sum(axis=1) == 1))
                 for j in range(len(lag))]
    trials = []
    for _ in range(8):
        c = rng.normal(size=len(ids))
        opt = linprog(c, A_eq=eq, b_eq=rhs, bounds=(0, 1),
                      method="highs", options=LP_OPTIONS)
        assert opt.success, opt.message
        mix = np.linalg.lstsq(indicators, opt.x, rcond=None)[0]
        trials.append({"residual": float(np.max(np.abs(eq@opt.x-rhs))),
                       "mixture_residual": float(np.max(np.abs(indicators@mix-opt.x))),
                       "mixture_coefficients": mix.tolist()})
    return {"m": m, "N": n, "allowed_classes": len(ids),
            "all_alias_residues_verified": True,
            "lagrangian_hnfs": [r["hnf"] for r in lag],
            "selfdual_supported_nullity": len(ids)-rank,
            "indicator_rank": int(np.linalg.matrix_rank(indicators)),
            "indicator_selfduality_residual": indicator_residual,
            "exclusive_classes_per_indicator": exclusive,
            "smallest_nonzero_singular_value": float(singular[rank-1]) if rank else None,
            "largest_numerical_zero_singular_value": float(singular[rank]) if rank<len(ids) else None,
            "random_objective_lp_trials": trials,
            "elapsed_seconds": time.perf_counter()-start}


def full_lp(m):
    n = m*m
    g = group(n)
    w = weights(m*A, n)
    eq = symplectic_matrix(g, g, n)-np.eye(n*n)
    eq = np.vstack([eq, np.eye(1, n*n)])
    rhs = np.r_[np.zeros(n*n), 1.]
    opt = linprog(w, A_eq=eq, b_eq=rhs, bounds=(0, 1),
                  method="highs", options=LP_OPTIONS)
    assert opt.success, opt.message
    allowed = form(g[:, 0], g[:, 1]) % n == 0
    return {"m": m, "N": n, "minimum": float(opt.fun),
            "minus_theta": float(opt.fun-THETA),
            "off_zero_support_mass": float(opt.x[~allowed].sum()),
            "residual": float(np.max(np.abs(eq@opt.x-rhs)))}


def ambiguity(x, y):
    n = len(x)
    ix = (np.arange(n)[:, None]-np.arange(n)[None, :]) % n
    return np.fft.fft(x[:, None]*np.conj(y[ix]), axis=0)


def beta(c, w):
    return float(w @ (abs(ambiguity(c, c))**2).ravel() / np.vdot(c, c).real**2)


def curvature(c, x, w, a0=None):
    """Coefficient C of t^2 in beta((c+t*x)/||c+t*x||), x complex-orthogonal c."""
    if a0 is None:
        a0 = ambiguity(c, c)
    first = ambiguity(x, c)+ambiguity(c, x)
    second = ambiguity(x, x)
    raw = w @ (abs(first)**2 + 2*np.real(np.conj(a0)*second)).ravel()
    b0 = w @ (abs(a0)**2).ravel()
    return float(raw-2*b0*np.vdot(x, x).real)


def bloch(m, a, b):
    x = np.zeros(m*m, dtype=complex)
    x[a+m*np.arange(m)] = np.exp(2j*np.pi*b*np.arange(m)/m)/np.sqrt(m)
    return x


def mode_block(m, a, b, w, c):
    v = bloch(m, a, b)
    neg = ((-a) % m, (-b) % m)
    basis = [v, 1j*v]
    if neg != (a, b):
        u = bloch(m, *neg)
        basis += [u, 1j*u]
    a0 = ambiguity(c, c)
    diag = [curvature(c, v, w, a0) for v in basis]
    h = np.diag(diag)
    for j in range(len(basis)):
        for k in range(j):
            h[j, k] = h[k, j] = (curvature(c, basis[j]+basis[k], w, a0)
                                -diag[j]-diag[k])/2
    ev, vec = np.linalg.eigh(h)
    direction = sum(vec[j, 0]*basis[j] for j in range(len(basis)))
    return ev, direction


def hessian_scan(m, complete=False):
    n = m*m
    c = bloch(m, 0, 0)
    w = weights(m*A, n)
    wcheck = weights(m*A, n, 10.)
    checked = set()
    rows = []
    labels = [(a, b) for a in range(m) for b in range(m) if a or b] if complete else [(1, 0), (0, 1), (1, 1)]
    best = (float("inf"), None, None)
    for a, b in labels:
        if (a, b) in checked:
            continue
        checked.update([(a, b), ((-a) % m, (-b) % m)])
        eig, x = mode_block(m, a, b, w, c)
        rows.append({"label": [a, b], "quadratic_coefficients": eig.tolist()})
        if eig[0] < best[0]:
            best = (float(eig[0]), (a, b), x)
    coeff, label, x = best
    # Independent finite increments validate the analytic second variation.
    b0 = beta(c, w)
    fd = {str(t): (beta(c+t*x, w)+beta(c-t*x, w)-2*b0)/(2*t*t)
          for t in [1e-2, 3e-3, 1e-3]}
    q = (abs(ambiguity(c, c))**2).ravel()
    pure_res = None
    if n <= 49:
        g = group(n)
        pure_res = float(np.max(np.abs(symplectic_matrix(g, g, n) @ q-q)))
    return {"m": m, "N": n, "complete_bloch_pair_scan": complete,
            "base_beta": b0, "truncation_8_vs_10_max_weight_difference": float(np.max(abs(w-wcheck))),
            "base_pure_selfduality_residual": pure_res,
            "minimum_quadratic_coefficient": coeff,
            "N_squared_times_minimum_coefficient": float(n*n*coeff),
            "minimizing_label": list(label), "finite_difference_coefficient": fd,
            "blocks": rows}


def main():
    start = time.perf_counter()
    rng = np.random.default_rng(SEED)
    result = {"seed": SEED, "numpy": np.__version__, "scipy": scipy.__version__,
              "evidence": "numerical-evidence; integer support/alias enumeration is exact bounded-check",
              "support_enumeration": [], "restricted_polytopes": [], "full_LPs": [], "hessian": []}
    for m in [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13]:
        g, ids = shell_support(m)
        lag = lagrangian_subgroups(m*m, ids)
        result["support_enumeration"].append({"m": m, "N": m*m, "allowed_classes": len(ids),
                                             "allowed_lagrangian_subgroups": len(lag),
                                             "all_alias_residues_verified": True})
    print("exact support and all-alias enumeration complete", flush=True)
    for m in [2, 3, 4, 5, 7]:
        result["restricted_polytopes"].append(restricted_polytope(m, rng))
        print("restricted", m, result["restricted_polytopes"][-1]["selfdual_supported_nullity"], flush=True)
    for m in [2, 3, 4, 5]:
        result["full_LPs"].append(full_lp(m))
        print("full LP", m, result["full_LPs"][-1]["minimum"], flush=True)
    for m in [2, 3, 4, 5, 7, 10, 14, 20]:
        result["hessian"].append(hessian_scan(m, complete=(m <= 7)))
        print("Hessian", m, result["hessian"][-1]["minimum_quadratic_coefficient"], flush=True)
    result["elapsed_seconds"] = time.perf_counter()-start
    (HERE/"results.json").write_text(json.dumps(result, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    print("wrote", HERE/"results.json", "seconds", result["elapsed_seconds"], flush=True)


if __name__ == "__main__":
    main()
