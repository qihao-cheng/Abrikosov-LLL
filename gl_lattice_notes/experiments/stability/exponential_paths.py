"""Slow guiding-center phase paths: sparse-comb reduction to an m x m FFT.

N=m^2, c[m*t]=m^(-1/2) exp(i eps sqrt(2) cos(2 pi t/m)).
For s not divisible by m the original ambiguity vanishes. For s=m*r,
A_N(p,m*r)=A_m(p mod m,r), so the Gaussian weights can be aggregated.
No continuum approximation is used by this reduction.
"""
import json
import numpy as np
from scipy.special import j0
from torus_stability import A, HERE, beta, bloch, curvature, weights


def reduced_weights(m, cutoff=8.):
    cell = m*A
    radii = np.ceil(cutoff*np.linalg.norm(cell, axis=0)).astype(int)
    axis1 = np.arange(-radii[0], radii[0]+1)
    axis2 = m*np.arange(-(radii[1]//m), radii[1]//m+1)
    j = np.array(np.meshgrid(axis1, axis2, indexing="ij")).reshape(2, -1).T
    k = j @ np.linalg.inv(cell)
    gaussian = np.exp(-np.pi*np.sum(k*k, axis=1))
    ids = (j[:, 0] % m)*m+(j[:, 1]//m) % m
    return np.bincount(ids, weights=gaussian, minlength=m*m)


def path(m, epsilon):
    return np.exp(1j*epsilon*np.sqrt(2)*np.cos(2*np.pi*np.arange(m)/m))/np.sqrt(m)


def main():
    result = {"normalization": "N=m^2; unit normalized sparse comb; beta equals exact reduced FFT sum up to Gaussian truncation and floating-point roundoff",
              "checks": [], "powers_of_two": [],
              "rigidity_scope": "For m a power of 2, Q(j)=0 mod m^2 forces j in m Z_N^2 by repeated evenness. All triangular stabilizers are the Bloch basis for this subgroup. This uses the zero-support necessity in the conditional certificate; the computed path energy itself is unconditional."}
    for m in [7, 20]:
        rw = reduced_weights(m)
        for eps in [.1, .5]:
            full = np.zeros(m*m, complex)
            full[m*np.arange(m)] = path(m, eps)
            original, reduced = beta(full, weights(m*A, m*m)), beta(path(m, eps), rw)
            result["checks"].append({"m": m, "epsilon": eps,
                                      "original_beta": original, "reduced_beta": reduced,
                                      "absolute_difference": abs(original-reduced)})
    for m in [4, 8, 16, 32, 64, 128]:
        rw = reduced_weights(m)
        base = path(m, 0.)
        b0 = beta(base, rw)
        v = 1j*np.sqrt(2)*np.cos(2*np.pi*np.arange(m)/m)*base
        c2 = curvature(base, v, rw)
        rows = []
        for eps in [.1, .3, .5]:
            c = path(m, eps)
            delta = beta(c, rw)-b0
            fidelity = abs(np.fft.fft(c))**2/m
            max_f = float(np.max(fidelity))
            rows.append({"epsilon": eps, "deficit": delta,
                         "N_squared_times_deficit": m**4*delta,
                         "deficit_over_quadratic_prediction": delta/(c2*eps**2),
                         "maximum_fidelity_to_triangular_stabilizers": max_f,
                         "infidelity_to_all_triangular_stabilizers": 1-max_f,
                         "squared_Hilbert_distance_to_all_triangular_stabilizers": 2-2*np.sqrt(max_f),
                         "maximizing_bloch_phase": int(np.argmax(fidelity)),
                         "limiting_infidelity_Bessel": float(1-j0(np.sqrt(2)*eps)**2)})
        result["powers_of_two"].append({"m": m, "N": m*m, "base_beta": b0,
                                         "quadratic_coefficient": c2,
                                         "N_squared_times_quadratic_coefficient": m**4*c2,
                                         "truncation_8_vs_10_max_weight_difference": float(np.max(abs(rw-reduced_weights(m, 10.)))),
                                         "paths": rows})
        print("exponential", m, "epsilon .5", rows[-1]["deficit"], rows[-1]["infidelity_to_all_triangular_stabilizers"], flush=True)
    assert max(x["absolute_difference"] for x in result["checks"]) < 1e-12
    (HERE/"exponential-results.json").write_text(json.dumps(result, indent=2, allow_nan=False)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
