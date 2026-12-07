"""Intermediate rational crystal directions for the optical wall in wall-solver.py."""
import argparse
from fractions import Fraction
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import platform
import time

import numpy as np
import scipy
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("strip_solver", HERE / "wall-solver.py")
strip = importlib.util.module_from_spec(spec)
spec.loader.exec_module(strip)


def geometry(m, n):
    """Return a positively oriented unimodular companion and the tangent offset."""
    detnorm = m*m + m*n + n*n
    candidates = [(r, s) for r in range(-m-1, m+2) for s in range(-m-1, m+2)
                  if m*s-n*r == 1]
    r, s = min(candidates, key=lambda rs: rs[0]**2 + rs[1]**2)
    tau = Fraction((2*m+n)*r+(m+2*n)*s, 2*detnorm)
    angle = math.degrees(math.atan2(math.sqrt(3)*n, 2*m+n))
    return r, s, tau, strip.ELL*math.sqrt(detnorm), angle


def chirp(tau):
    def bulk(indices, period_multiple):
        indices = np.asarray(indices, dtype=np.int64)
        sites = indices // period_multiple
        phase = (tau.numerator * sites**2) % (2*tau.denominator)
        return np.where(indices % period_multiple == 0,
                        np.sqrt(period_multiple)*np.exp(1j*np.pi*phase/tau.denominator), 0j)
    return bulk


def solve(wall, guess):
    bounds = [(None, None)]*(len(guess)-1) + [(0, 1)]
    return minimize(wall.objective, guess, jac=True, method="L-BFGS-B", bounds=bounds,
                    options={"gtol": 2e-8, "ftol": 2e-14, "maxcor": 18, "maxiter": 1000})


def projected_norm(result):
    grad = result.jac.copy()
    if (result.x[-1] < 1e-10 and grad[-1] > 0) or (result.x[-1] > 1-1e-10 and grad[-1] < 0):
        grad[-1] = 0
    return float(np.max(np.abs(grad)))


def record(path, data):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, separators=(",", ":"))+"\n", encoding="utf8")
    temporary.replace(path)


def run(path, stage):
    data = json.loads(path.read_text()) if path.exists() else {
        "geometry": {}, "runs": [], "units": "B=2pi, mean interior density=g=1, mu=Theta",
        "python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__,
        "environment": {k: os.environ.get(k) for k in
                        ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS")},
        "source_sha256": {s: hashlib.sha256((HERE/s).read_bytes()).hexdigest()
                          for s in ("angle-scan.py", "wall-solver.py")},
    }
    grid = {
        "primary": [(m,n,w,h,1) for h in (6,10) for w in (0.,.2,.5) for m,n in ((2,1),(3,1))],
        "expanded": [(m,n,w,14,1) for w in (0.,.2,.5) for m,n in ((2,1),(3,1))]
                   + [(m,n,w,10,2) for w in (0.,.5) for m,n in ((2,1),(3,1))],
        "third": [(3,2,w,h,1) for h in (6,10) for w in (0.,.2,.5)],
        "stress": [(3,2,w,14,1) for w in (0.,.2,.5)]
                + [(m,n,w,10,2) for w in (0.,.2,.5) for m,n in ((2,1),(3,1),(3,2))]
                + [(3,2,w,14,2) for w in (0.,.2,.5)],
    }[stage]
    data.setdefault("stage_source_sha256", {})[stage] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    for m,n,w,h,M in grid:
        key = dict(m=m,n=n,w=w,width=h,M=M)
        if any(all(row[k] == v for k,v in key.items()) for row in data["runs"]):
            continue
        r,s,tau,P,angle = geometry(m,n)
        strip.bulk = chirp(tau)
        wall = strip.Wall(P,M,h,w)
        data["geometry"][f"{m},{n}"] = dict(r=r,s=s,tau=str(tau),P=P,angle_deg=angle)
        start = time.perf_counter()
        # No conjugacy constraint on the complex coefficients in any start.
        seed_specs = [(0.06,101,0.), (.47,132,.09), (.86,177,.16)]
        guesses = [(f"registry {a}, seed {seed}, noise {noise}", wall.start(a,seed,noise))
                   for a,seed,noise in seed_specs]
        for oldM in {1, M}:
            old = [row for row in data["runs"] if row["m"] == m and row["n"] == n and
                   row["w"] == w and row["M"] == oldM and row["width"] <= h and
                   (row["M"] != M or row["width"] != h)]
            if old:
                best = min(old, key=lambda row:row["energy"])
                for noise,seed in [(0.,201),(.07,223)]:
                    guesses.append((f"prior M={oldM}, H={best['width']}, noise {noise}, seed {seed}",
                                    wall.start(0.,seed,noise,best)))
        outcomes = [(label,solve(wall,g)) for label,g in guesses]
        label,best = min(outcomes,key=lambda p:p[1].fun)
        result = dict(**key,angle_deg=angle,P=P,T=P*M,zeta=float(best.x[-1]),j0=int(wall.ids[0]),
                      energy=float(best.fun),projected_gradient=projected_norm(best),winning_seed=label,
                      c_re=best.x[:wall.na].tolist(),c_im=best.x[wall.na:2*wall.na].tolist(),
                      bulk_beta_check=(wall.q0**2+wall.q1**2)/P,
                      seconds=time.perf_counter()-start,
                      repetitions=[dict(label=lab,energy=float(res.fun),gradient=projected_norm(res),
                                        steps=int(res.nit),success=bool(res.success),reason=str(res.message))
                                   for lab,res in outcomes])
        data["runs"].append(result)
        record(path,data)
        print(m,n,w,h,M,format(result["energy"],".12g"),result["projected_gradient"],
              round(result["seconds"],2),flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", choices=["primary","expanded","third","stress"], default="primary")
    parser.add_argument("--output", type=Path, default=Path("angle-scan-data.json"))
    args = parser.parse_args()
    run(args.output,args.stage)
