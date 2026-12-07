"""Local relaxation of the spherical logarithmic energy and Voronoi degree audit."""
import argparse
import csv
import json
import math
import os
from collections import Counter
from itertools import combinations
from pathlib import Path

# The dense products below have inner dimension three. A single BLAS thread is
# faster for these narrow products and avoids oversubscribing the workstation.
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
import numpy as np

OUT = Path(__file__).resolve().parent
SIZES = (128, 500, 1024, 1600)
SEEDS = (0, 47)
TOL = 2e-4
ITERATIONS = 650


def unit(x):
    return x / np.linalg.norm(x, axis=1)[:, None]


def starting_points(n, seed):
    i = np.arange(n) + 0.5
    z = 1.0 - 2.0 * i / n
    theta = math.pi * (3.0 - math.sqrt(5.0)) * i
    radial = np.sqrt(1.0 - z*z)
    x = np.column_stack((radial*np.cos(theta), radial*np.sin(theta), z))
    if seed:
        rng = np.random.default_rng(seed)
        x = unit(x + 0.8 * rng.standard_normal((n, 3)) / math.sqrt(n))
    return x


def energy_gradient(y):
    """Unordered energy evaluated at the radial projections of ambient variables."""
    r = np.linalg.norm(y, axis=1)
    x = y / r[:, None]
    d2 = 2.0 * (1.0 - x @ x.T)
    np.fill_diagonal(d2, 1.0)
    if np.min(d2) <= 0:
        raise ValueError("Coincident projected points")
    energy = -0.25 * np.log(d2).sum()
    w = np.reciprocal(d2)
    np.fill_diagonal(w, 0.0)
    grad = w @ x
    grad -= x * np.sum(grad*x, axis=1)[:, None]
    return energy, grad / r[:, None]


def lbfgs_direction(g, pairs, n):
    v = g.copy()
    alphas = []
    for s, y, rho in reversed(pairs):
        alpha = rho * np.vdot(s, v)
        alphas.append(alpha)
        v -= alpha*y
    scale = 1.0 / n
    if pairs:
        s, y, _ = pairs[-1]
        scale = np.vdot(s, y) / np.vdot(y, y)
    v *= scale
    for (s, y, rho), alpha in zip(pairs, reversed(alphas)):
        v += s*(alpha - rho*np.vdot(y, v))
    return -v


def relax(n, seed):
    y = starting_points(n, seed)
    f, g = energy_gradient(y)
    f0 = f
    pairs = []
    for it in range(ITERATIONS + 1):
        physical_grad = np.linalg.norm(y, axis=1) * np.linalg.norm(g, axis=1)
        rms = np.sqrt(np.mean(physical_grad**2))
        if rms <= TOL or it == ITERATIONS:
            return unit(y), it, float(rms), float(physical_grad.max()), float(f0)
        direction = lbfgs_direction(g, pairs, n)
        slope = np.vdot(direction, g)
        if slope >= 0:
            raise ArithmeticError("Lost descent direction")
        step = 1.0
        for _ in range(45):
            new_y = y + step * direction
            new_f, new_g = energy_gradient(new_y)
            if new_f <= f + 1e-4 * step * slope:
                break
            step *= 0.5
        else:
            raise ArithmeticError("Armijo line search stalled")
        displacement = new_y - y
        change = new_g - g
        curvature = np.vdot(displacement, change)
        if curvature > 1e-15:
            pairs.append((displacement, change, 1.0 / curvature))
            pairs = pairs[-12:]
        y, f, g = new_y, new_f, new_g


def direct_energy(x):
    """Independent chord-difference sum, without diagonal or cosine cancellation."""
    return math.fsum(float(-0.5 * np.log(np.sum((x[i+1:] - xi)**2, axis=1)).sum())
                     for i, xi in enumerate(x[:-1]))


def degrees(x):
    """Enumerate supporting hull triangles locally, certifying completeness by count."""
    n = len(x)
    dots = x @ x.T
    np.fill_diagonal(dots, -np.inf)
    near = np.argpartition(dots, -14, axis=1)[:, -14:]
    candidate = set()
    for i, neighbors in enumerate(near):
        for j, k in combinations(neighbors.tolist(), 2):
            candidate.add(tuple(sorted((i, j, k))))
    triples = np.asarray(sorted(candidate))
    faces = []
    min_gap = np.inf
    for block in np.array_split(triples, max(1, len(triples)//256)):
        a, b, c = x[block[:, 0]], x[block[:, 1]], x[block[:, 2]]
        normal = unit(np.cross(b-a, c-a))
        height = np.sum(normal*a, axis=1)
        normal[height < 0] *= -1
        margin = np.abs(height)[:, None] - normal @ x.T
        np.put_along_axis(margin, block, np.inf, axis=1)
        gap = margin.min(axis=1)
        selected = gap > 1e-11
        if selected.any():
            faces.extend(block[selected].tolist())
            min_gap = min(min_gap, gap[selected].min())
    edges = Counter(tuple(sorted(e)) for f in faces for e in combinations(f, 2))
    assert len(faces) == 2*n-4 and len(edges) == 3*n-6 and set(edges.values()) == {2}
    degree = np.bincount([v for edge in edges for v in edge], minlength=n)
    assert len(degree) == n and np.sum(6-degree) == 12
    assert np.all(degree >= 3)
    return dict(sorted(Counter(degree.tolist()).items())), float(min_gap)


def self_check():
    tetra = unit(np.array([(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)], dtype=float))
    f, g = energy_gradient(tetra)
    assert abs(f + 3*math.log(8/3)) < 1e-12 and np.max(abs(g)) < 1e-12
    x = starting_points(18, 47)
    d = np.cos(np.arange(x.size).reshape(x.shape))
    _, grad = energy_gradient(x)
    eps = 1.e-6
    deriv = (energy_gradient(x+eps*d)[0]-energy_gradient(x-eps*d)[0]) / (2*eps)
    assert abs(deriv-np.vdot(grad,d)) < 1e-6


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sizes", type=int, nargs="+", default=SIZES)
    args = parser.parse_args()
    self_check()
    rows = []
    for n in args.sizes:
        for seed in SEEDS:
            x, iterations, rms, peak, initial = relax(n, seed)
            f = direct_energy(x)
            assert abs(f-energy_gradient(x)[0]) < 1.e-8 and f <= initial
            hist, min_gap = degrees(x)
            assert rms <= TOL, (n, seed, rms)
            row = dict(n=n, seed=seed, iterations=iterations, rms_gradient=rms,
                       max_gradient=peak, initial_energy_unordered=initial,
                       energy_unordered=f, ordered_linear_coefficient=(
                           2*f-(0.5-math.log(2))*n*n+0.5*n*math.log(n))/n,
                       nonhexagonal=n-hist.get(6, 0), nonhex_fraction=1-hist.get(6, 0)/n,
                       degrees=json.dumps(hist), min_supporting_plane_gap=min_gap,
                       energy_above_Lai_500=(f+24933.3757645 if n==500 else ""))
            rows.append(row)
            np.savetxt(OUT / f"points-{n}-{seed}.txt", x, fmt="%.17g")
            with (OUT/"results.csv").open("w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
            print(n, seed, iterations, f, rms, hist, flush=True)


if __name__ == "__main__":
    main()
