"""Compute the short-pair moment and scalar recovery comparison of trial sets."""
import csv
import json
import math
import platform
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.special import exp1
from scipy.spatial import cKDTree

HERE = Path(__file__).resolve().parent
OLD = HERE.parents[2] / "fourier_stability_proposal" / "experiments" / "sphere"


def main():
    started = time.perf_counter()
    b = math.sqrt(3)/2
    j_a = -1.
    for p in range(-12,13):
        for q in range(-12,13):
            if (p,q) != (0,0):
                u = math.pi / b * (p*p+p*q+q*q)
                j_a += math.exp(-u)/u + exp1(u)
    scalar = math.log(2) + (j_a - np.euler_gamma)/2
    with (OLD/"results.csv").open() as f:
        sets = [(int(r["n"]),int(r["seed"]),2*float(r["energy_unordered"])) for r in csv.DictReader(f)]
    record_path = HERE/"results.json"
    record = json.loads(record_path.read_text())
    sets.extend((r["n"],r["seed"],r["ordered_energy"]) for r in record["data"])
    rows = []
    for n,seed,h in sets:
        saved = HERE/f"points-{n}-{seed}.npz"
        x = np.load(saved)["xyz"] if saved.exists() else np.loadtxt(OLD/f"points-{n}-{seed}.txt")
        factor = b*n/(4*math.pi)
        indices = cKDTree(x).query_pairs(1/math.sqrt(factor),output_type="ndarray")
        u = factor * ((x[indices[:,0]]-x[indices[:,1]])**2).sum(axis=1)
        moment = 2*np.sum(np.maximum(0.,1-u)**2)/n
        trial = 2*((h - (.5-math.log(2))*n*n)/n+.5*math.log(n)-scalar)
        rows.append(dict(n=n,seed=seed,moment=float(moment),ordered_short_pairs=2*len(u),trial_J_minus_JA=trial))
    out = dict(command="python measure_moments.py",seconds=time.perf_counter()-started,numpy=np.__version__,
               scipy=scipy.__version__,python=platform.python_version(),seed=None,J_A=j_a,
               ordered_log_coefficient=scalar,theta_sum_cutoff=12,data=rows)
    (HERE/"moments.json").write_text(json.dumps(out,indent=2),encoding="utf8")
    record["moment_check"] = {k:v for k,v in out.items() if k!="data"}
    record_path.write_text(json.dumps(record,indent=2),encoding="utf8")


if __name__ == "__main__":
    main()
