"""Independent small checks and nonlinear soft-direction observations."""
import json
import numpy as np
from torus_stability import (A, HERE, SEED, THETA, ambiguity, beta, bloch,
                             curvature, group, mode_block, symplectic_matrix, weights)


def direct_ambiguity(c):
    n = len(c)
    return np.array([[sum(c[j]*np.conj(c[(j-s) % n])
                         * np.exp(-2j*np.pi*p*j/n) for j in range(n))
                      for s in range(n)] for p in range(n)])


def band_weights(m, maximum, false_shell=False):
    n = m*m
    cell = m*A
    # s=(sqrt(3)/2)|k|^2. Bound each j_i=(D^T k)_i separately.
    radius = np.sqrt(maximum/(np.sqrt(3)/2))
    radii = np.ceil(radius*np.linalg.norm(cell, axis=0)).astype(int)
    axes = [np.arange(-r, r+1) for r in radii]
    j = np.array(np.meshgrid(*axes, indexing="ij")).reshape(2, -1).T
    k = j @ np.linalg.inv(cell)
    s = np.sqrt(3)/2*np.sum(k*k, axis=1)
    if false_shell:
        value = ((s >= 39.75) & (s <= 40.25)).astype(float)
    else:
        lim = int(np.ceil(np.sqrt(2*maximum)))+3
        true = sorted({a*a-a*b+b*b for a in range(-lim, lim+1)
                       for b in range(-lim, lim+1)})
        distance = np.min(np.abs(s[:, None]-np.array(true)[None, :]), axis=1)
        value = distance**2*((s >= .25) & (s <= maximum+1e-10))
    ids = (j[:, 0] % n)*n+j[:, 1] % n
    return np.bincount(ids, weights=value, minlength=n*n)


def crossblock_check(m, rng):
    c = bloch(m, 0, 0)
    w = weights(m*A, m*m)
    seen = set()
    x = np.zeros(m*m, complex)
    predicted = 0.
    for a in range(m):
        for b in range(m):
            if (a, b) == (0, 0) or (a, b) in seen:
                continue
            neg = ((-a) % m, (-b) % m)
            seen.update([(a, b), neg])
            u = (rng.normal()+1j*rng.normal())*bloch(m, a, b)
            if neg != (a, b):
                u += (rng.normal()+1j*rng.normal())*bloch(m, *neg)
            x += u
            predicted += curvature(c, u, w)
    direct = curvature(c, x, w)
    return {"m": m, "direct_quadratic_form": direct,
            "block_sum": predicted, "absolute_difference": abs(direct-predicted)}


def nonlinear(m):
    n = m*m
    c = bloch(m, 0, 0)
    w = weights(m*A, n)
    choices = [(*mode_block(m, a, b, w, c), [a, b])
               for a, b in [(1, 0), (0, 1), (1, 1)]]
    eig, x, label = min(choices, key=lambda choice: choice[0][0])
    c2 = float(eig[0])
    b0, bx = beta(c, w), beta(x, w)
    quartic = bx-b0-2*c2
    bands = {"shell_distance_second_moment_s_le_10": band_weights(m, 10.),
             "shell_distance_second_moment_s_le_45": band_weights(m, 45.),
             "mass_false_band_39.75_40.25": band_weights(m, 40.25, True)}
    rows = []
    for eps in [.001, .01, .05, .1]:
        delta = beta(c+eps*x, w)-b0
        delta_minus = beta(c-eps*x, w)-b0
        # Exact even part for this normalized affine path, up to fp roundoff.
        rational = (c2*eps**2+(bx-b0)*eps**4)/(1+eps**2)**2
        obs = {name: beta(c+eps*x, wb) for name, wb in bands.items()}
        rows.append({"epsilon": eps, "deficit": delta,
                     "even_deficit": (delta+delta_minus)/2,
                     "odd_half_difference": (delta-delta_minus)/2,
                     "exact_even_rational_formula": rational,
                     "even_formula_error": abs((delta+delta_minus)/2-rational),
                     "infidelity_to_base": eps**2/(1+eps**2),
                     "observables": obs,
                     "observable_over_deficit": {k: v/delta for k, v in obs.items()}})
    return {"m": m, "N": n, "direction_label": label, "quadratic_coefficient": c2,
            "beta_of_tangent_state": bx, "quartic_taylor_coefficient": quartic,
            "direction_norm_error": float(abs(np.vdot(x, x)-1)),
            "orthogonality_error": float(abs(np.vdot(c, x))), "paths": rows}


def main():
    rng = np.random.default_rng(SEED+1)
    result = {"direct_formula_checks": [], "crossblock_checks": [], "nonlinear_paths": [],
              "m7_cyclic_triangular_stabilizers": []}
    for n in [4, 9]:
        c = rng.normal(size=n)+1j*rng.normal(size=n)
        c /= np.linalg.norm(c)
        q = abs(ambiguity(c, c))**2
        g = group(n)
        result["direct_formula_checks"].append({"N": n,
            "fft_vs_direct_max_error": float(np.max(abs(ambiguity(c, c)-direct_ambiguity(c)))),
            "sum_q_error": float(abs(q.sum()-n)),
            "selfduality_error": float(np.max(abs(symplectic_matrix(g, g, n)@q.ravel()-q.ravel())))})
    for m in [3, 7]:
        result["crossblock_checks"].append(crossblock_check(m, rng))
    n = 49
    g = group(n)
    j = np.arange(n)
    for slope in [19, 31]:
        phase = (slope*((n+1)//2)*j*j) % n
        c = np.exp(2j*np.pi*phase/n)/np.sqrt(n)
        q = (abs(ambiguity(c, c))**2).ravel()
        target = (g[:, 0]-slope*g[:, 1]) % n == 0
        result["m7_cyclic_triangular_stabilizers"].append({"slope": slope,
            "q_indicator_max_error": float(np.max(abs(q-target))),
            "beta": beta(c, weights(7*A, n))})
    for m in [7, 10, 14, 20]:
        result["nonlinear_paths"].append(nonlinear(m))
        row = result["nonlinear_paths"][-1]
        print("nonlinear", m, "quartic", row["quartic_taylor_coefficient"], flush=True)
    (HERE/"extended-results.json").write_text(json.dumps(result, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    assert max(x["absolute_difference"] for x in result["crossblock_checks"]) < 1e-9
    assert max(x["selfduality_error"] for x in result["direct_formula_checks"]) < 1e-12
    assert max(p["even_formula_error"] for x in result["nonlinear_paths"] for p in x["paths"]) < 1e-12


if __name__ == "__main__":
    main()
