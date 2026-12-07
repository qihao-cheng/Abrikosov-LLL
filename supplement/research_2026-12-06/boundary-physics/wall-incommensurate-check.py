"""Integrate the winning larger-period wall trials directly in physical space."""
from pathlib import Path
import argparse
import hashlib
import json
import runpy
import time

HERE=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument("--source",type=Path,default=HERE)
args=parser.parse_args()
checker=args.source/"optical-wall-check.py"
Profile=runpy.run_path(str(checker))["Profile"]
path=HERE/"wall-incommensurate.json"
data=json.loads(path.read_text())
start=time.perf_counter()
samples=[]
for r in data["runs"]:
    choices=[("best",r)]
    rec=r["lowest_off_primitive"]
    if rec is not None and abs(rec["energy"]-r["energy"])>1e-8:
        choices.append(("lowest off-primitive",rec))
    for kind,case in choices:
        prof=Profile(case)
        a=prof.check(panelsize=.26)
        b=prof.check(panelsize=.19)
        roots=prof.visible_zeros(lo=0.,hi=2.2,threshold=.1)
        samples.append({k:r[k] for k in ["M","target","w"]}|
                       {"branch":kind,"energy":case["energy"],"roots_y_0_to_2.2":roots,
                        "quad_energy_refinement":abs(a["grand_energy_realspace"]-b["grand_energy_realspace"])}|b)
out=dict(input_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
         checker_sha256=hashlib.sha256(checker.read_bytes()).hexdigest(),
         seconds=time.perf_counter()-start,checks=samples)
(HERE/"wall-incommensurate-realspace.json").write_text(json.dumps(out,indent=2)+"\n")
print(len(samples),"independent energy checks",max(abs(s["difference"]) for s in samples),
      "force error",max(abs(s["pressure_error"]) for s in samples))
