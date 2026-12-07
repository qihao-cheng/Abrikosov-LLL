"""Independent physical-space quadrature for rational-angle wall profiles."""
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import time

import numpy as np

HERE = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


scan = load("angle-scan")
check = load("optical-wall-check")
start = time.perf_counter()
continuation = "--continuation" in sys.argv
raw = HERE / ("angle-scan-continuation.json" if continuation else "angle-scan-data.json")
data = json.loads(raw.read_text())
checks = []
for run in data["runs"]:
    if not continuation and run["width"] != 10:
        continue
    p = check.Profile(run)
    tau = scan.geometry(run["m"], run["n"])[2]
    # The independent endpoint checker implements b_even=1, b_odd=i.
    # Replace only the far bulk by the physical lattice required here.
    tail = p.j >= run["j0"]+len(run["c_re"])
    p.c[tail] = scan.chirp(tau)(p.j[tail], run["M"])
    a = p.check(panelsize=.31)
    b = p.check(panelsize=.21)
    checks.append({k: run[k] for k in ["m","n","w","width","M"]} |
                  b | {"quadrature_refinement": abs(a["grand_energy_realspace"]-
                                                     b["grand_energy_realspace"])})
source_files = ["angle-scan.py","wall-solver.py","angle-scan-audit.py","optical-wall-check.py"]
output = {"data_sha256": hashlib.sha256(raw.read_bytes()).hexdigest(),
          "source_sha256": {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest()
                            for f in source_files},
          "seconds": time.perf_counter()-start, "checks": checks}
filename = "angle-scan-reconstruction-check.json" if continuation else "angle-scan-realspace.json"
(HERE / filename).write_text(json.dumps(output, indent=2)+"\n")
print(len(checks), "physical-space checks; max energy difference",
      max(abs(i["difference"]) for i in checks), "max pressure error",
      max(abs(i["pressure_error"]) for i in checks))
