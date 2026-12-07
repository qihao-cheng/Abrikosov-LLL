"""Summarize finished, per-radius runs and record the evidence needed to replay."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent
THETA = 1.1595952669639284


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    records = sorted((json.loads(p.read_text()) for p in OUT.glob("result-R*.json")),
                     key=lambda r: (r["margin"], r["radius"]))
    fits = []
    rows = []
    for record in records:
        r = record["radius"]
        best = min(record["starts"],key=lambda x:x["beta"])
        layer = best["optimized_layer"]
        gain = layer["edge_gain_per_disk_area"]+layer["core_gain_per_disk_area"]
        assert abs(gain-(1/best["beta"]-1/THETA)) < 1e-11
        tri = min(x["initial"] for x in record["starts"] if x["start"] != "random")
        rows.append(dict(R=r, margin=record["margin"], degree=record["degree"],
                         tri=tri, beta_best=best["beta"], start=best["start"],
                         signed_gap=best["signed_gap"], R_gain=-r*best["signed_gap"],
                         edge_share=layer["edge_gain_per_disk_area"]/gain,
                         gradient=best["gradient_l2"], niter=best["niter"],
                         iteration_cap=record["maxiter"], starts=len(record["starts"]),
                         seconds=record["seconds"]))
    for margin, low, high in [(5,2,64),(5,6,64),(5,12,48),(5,16,32),(5,2,16),(9,3,16)]:
        sample = [x for x in rows if x["margin"]==margin and low<=x["R"]<=high]
        if len(sample) < 3:
            continue
        xs = np.log([x["R"] for x in sample])
        ys = np.log([-x["signed_gap"] for x in sample])
        slope, intercept = np.polyfit(xs,ys,1)
        fits.append(dict(margin=margin, Rmin=sample[0]["R"], Rmax=sample[-1]["R"],
                         count=len(sample), p=-slope, prefactor=np.exp(intercept),
                         rms_log=np.sqrt(np.mean((ys-(intercept+slope*xs))**2))))
    with (OUT/"summary.csv").open("w",newline="",encoding="utf-8") as file:
        writer = csv.DictWriter(file,fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    (OUT/"fits.json").write_text(json.dumps(fits,indent=2),encoding="utf-8")
    from plot_disk import render
    figure_run = render()
    audit = json.loads((OUT/"checks.json").read_text())
    commands = [line for line in (OUT/"README.md").read_text(encoding="utf-8").splitlines()
                if line.startswith("python ")]
    err = "Absolute errors: "+", ".join(f"{k}={v:.3g}" for k,v in audit.items())
    paths = sorted(set(OUT.glob("*.py")) | set(OUT.glob("*.npy")) | set(OUT.glob("result-R*.json")) |
                   {OUT/"checks.json",OUT/"large-checks.json",OUT/"fits.json",OUT/"summary.csv",OUT/"disk-rate.pdf"})
    discovery = dict(mathematica=dict(candidate_implementations=["Nonlinear optimization and integration"],
                           existence_evidence="General numerical-optimization tools",
                           local_availability="unknown",availability_evidence="Not required for selected implementation"),
                     sagemath=dict(candidate_implementations=["SciPy integration and optimization"],
                           existence_evidence="Python-based numerical interface",
                           local_availability="unknown",availability_evidence="Not required for selected implementation"),
                     python=dict(candidate_implementations=["Numba weight contraction and scipy.optimize.minimize"],
                           existence_evidence="Direct imports and execution of optimization and independent controls",
                           local_availability="available",availability_evidence=str(records[-1]["versions"])))
    record = dict(schema_version="1.0",created_at_utc=datetime.now(timezone.utc).isoformat(),
                  task=dict(file="README.md",sha256=digest(OUT/"README.md"),
                            object="Free polynomial LLL disk trials and boundary discrepancy",
                            deliverables=["multistart minima", "Taylor trial ratios", "annulus decomposition", "fit ranges", "disk-rate.pdf"]),
                  mathematical_context=dict(domain="Centered disks, nonzero complex polynomials of the recorded degree",
                          assumptions=["magnetic field 2 pi","unit triangular primitive-cell area"],
                          precision=dict(mode="machine",working_digits=15,target_tolerance="controls 2e-7; no global optimizer tolerance")),
                  implementation_discovery=discovery,
                  decision=dict(selected_backend="python",backend_version=str(records[-1]["versions"]),
                                selection_reason="A compiled banded kernel permits multistart disk objectives and explicit gradients",
                                fallback_reason="not-required"),
                  execution=dict(status="complete",command_or_input="\n".join(commands),code_artifact="disk_opt.py",
                                 interface="local Windows CLI",base_seed=20261118,seed_rule="20261118+int(100*R)+int(10*margin)",
                                 per_radius_wall_seconds=[dict(R=r["radius"],margin=r["margin"],seconds=r["seconds"]) for r in records],
                                 versions=records[-1]["versions"],platform=records[-1]["platform"],figure_run=figure_run),
                  artifacts=[dict(role="code" if p.suffix==".py" else "result",path=p.name,sha256=digest(p)) for p in paths],
                  result=dict(status="complete",summary=f"{len(rows)} radius/degree experiments. Unweighted log fit over main series gives p={fits[0]['p']:.4f}.",
                              result_artifact="summary.csv"),
                  verification=dict(methods=["constant monomial identity","independent Gaussian polar quadrature",
                                             "finite difference gradient","Taylor sampling refinement",
                                             "unit-width discrepancy decomposition identity"],
                                    evidence_level="numerical-evidence",residual_or_error=err,
                                    limitations=["local optima and iteration limits","no interval enclosures",
                                                 "finite-degree infima may lie above entire-function infima"]))
    (OUT/"computation-record.json").write_text(json.dumps(record,indent=2,ensure_ascii=False),encoding="utf-8")
    print(json.dumps(fits))


if __name__=="__main__":
    main()
