"""Reproduce log energy, degree counts and finite-sample fits on the unit sphere."""
import csv
import importlib.util
import json
import math
import os
import platform
import sys
import time
from pathlib import Path

os.environ.update(MKL_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", NUMBA_NUM_THREADS="4")
import numba
import numpy as np
import scipy
from scipy.spatial import ConvexHull

OUT = Path(__file__).resolve().parent
OLD = OUT.parents[2] / "fourier_stability_proposal" / "experiments" / "sphere"
spec = importlib.util.spec_from_file_location("previous_sphere", OLD / "run.py")
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)


@numba.njit(parallel=True)
def pair_sums(x):
    n = len(x)
    values = np.empty(n)
    gradient = np.empty_like(x)
    for i in numba.prange(n):
        total = gx = gy = gz = 0.0
        for j in range(n):
            if j == i:
                continue
            dx = x[j, 0] - x[i, 0]
            dy = x[j, 1] - x[i, 1]
            dz = x[j, 2] - x[i, 2]
            sq = dx*dx + dy*dy + dz*dz
            total += math.log(sq)
            inv = 1 / sq
            gx += dx*inv
            gy += dy*inv
            gz += dz*inv
        values[i] = -total / 4
        gradient[i, 0], gradient[i, 1], gradient[i, 2] = gx, gy, gz
    return values, gradient


def evaluate(y):
    r = np.linalg.norm(y, axis=1)
    x = y / r[:, None]
    values, g = pair_sums(x)
    return values.sum(), (g - x*np.sum(g*x, axis=1)[:, None]) / r[:, None]


def measure(x):
    hull = ConvexHull(x)
    f = hull.simplices
    n = len(x)
    degree = np.bincount(f.ravel(), minlength=n)
    hist = {int(d): int((degree == d).sum()) for d in np.unique(degree)}
    # Test the fourth vertex across every hull edge for coplanarity.
    margin = np.inf
    for j in range(3):
        neigh = f[hull.neighbors[:, j]]
        fourth = np.where(~(neigh[:, :, None] == f[:, None, :]).any(axis=2))[1]
        assert len(fourth) == len(f)
        coords = x[neigh[np.arange(len(f)), fourth]]
        gap = -np.sum(hull.equations[:, :3] * coords, axis=1) - hull.equations[:, 3]
        margin = min(margin, gap.min())
    assert len(f) == 2*n-4 and (6-degree).sum() == 12 and margin > 1e-11
    return hist, float(margin)


def main():
    start = time.monotonic()
    reference = old.energy_gradient
    y = old.starting_points(19, 47)
    v0, g0 = reference(y)
    v, g = evaluate(y)
    assert abs(v-v0) < 1e-10 and np.max(abs(g-g0)) < 1e-10
    old.energy_gradient = evaluate
    old.ITERATIONS = 1800
    old.self_check()
    with (OLD / "results.csv").open(encoding="utf-8") as f:
        rows = [dict(n=int(r["n"]), seed=int(r["seed"]), nonhex=int(r["nonhexagonal"]),
                     ordered_energy=2*float(r["energy_unordered"])) for r in csv.DictReader(f)]
    record = dict(command="python relax_sphere.py", python=sys.version, platform=platform.platform(),
                  numpy=np.__version__, scipy=scipy.__version__, numba=numba.__version__,
                  seeds=[0, 47], numba_threads=numba.get_num_threads(), tol=old.TOL,
                  max_iterations=old.ITERATIONS, reference_source=str((OLD/"run.py").relative_to(OUT.parents[2])),
                  data=[], evidence="numerical-evidence")
    for n in (2500, 4096):
        for seed in record["seeds"]:
            ts = time.monotonic()
            x, it, rms, peak, initial = old.relax(n, seed)
            f = evaluate(x)[0]
            hist, margin = measure(x)
            direct = old.direct_energy(x)
            assert abs(f-direct) < 2e-7 and f < initial
            row = dict(n=n, seed=seed, nonhex=n-hist.get(6, 0), ordered_energy=2*f,
                       hist=hist, abs_charge=sum(abs(6-d)*k for d,k in hist.items()),
                       net_charge=12, min_fourth_vertex_gap=margin, iterations=it,
                       rms_gradient=rms, max_gradient=peak, initial_ordered=2*initial,
                       direct_energy_residual=abs(f-direct), seconds=time.monotonic()-ts)
            np.savez_compressed(OUT / f"points-{n}-{seed}.npz", xyz=x)
            rows.append(row)
            record["data"].append(row)
            record["seconds"]=time.monotonic()-start
            (OUT / "results.json").write_text(json.dumps(record,indent=2),encoding="utf-8")
            print(n,seed,row["nonhex"],rms,it,flush=True)
    fits = {}
    for group in ("best",0,47):
        subset = [min((r for r in rows if r["n"]==n and (group=="best" or r["seed"]==group)),
                      key=lambda r:r["ordered_energy"]) for n in sorted({r["n"] for r in rows})]
        fits[str(group)] = {str(lo):float(np.polyfit([np.log(r["n"]) for r in subset if r["n"]>=lo],
                 [np.log(r["nonhex"]) for r in subset if r["n"]>=lo],1)[0]) for lo in (128,500,1024)}
    record.update(fit_slopes=fits,seconds=time.monotonic()-start)
    (OUT / "results.json").write_text(json.dumps(record,indent=2),encoding="utf-8")


if __name__ == "__main__":
    main()
