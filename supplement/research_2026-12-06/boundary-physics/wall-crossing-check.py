"""Real-space energy and force at the bracket endpoints and branch crossing."""
from pathlib import Path
import json
import runpy
import sys
import time
import numpy as np
import scipy

folder=Path(__file__).resolve().parent
api=runpy.run_path(str(folder/"optical-wall-check.py"))
began=time.monotonic()
out=dict(method="independent FFT tangential integral and piecewise 12-point Gaussian real-space integral",
         python=sys.version.split()[0],numpy=np.__version__,scipy=scipy.__version__,branches=[])
for fname in ["wall-crossing.json","wall-crossing-depth22.json"]:
    data=json.loads((folder/fname).read_text())
    levels=[0,.09,.10,data["crossings"][0]]
    for wanted in levels:
        ws=sorted({r["w"] for r in data["runs"]})
        tested=min(ws,key=lambda w:abs(w-wanted))
        assert abs(tested-wanted)<2e-7
        rows=[]
        for r in data["runs"]:
            if r["w"]!=tested:continue
            field=api["Profile"](r)
            chk=field.check(panelsize=.20)
            tight=field.check(panelsize=.12)
            chk.update(M=r["M"],registry=r["zeta"],
                       panel_refinement_energy=tight["grand_energy_realspace"]-chk["grand_energy_realspace"],
                       panel_refinement_pressure=tight["normal_force"]-chk["normal_force"])
            rows.append(chk)
        a,b=sorted(rows,key=lambda r:r["M"])
        out["branches"].append(dict(H=data["width"],w=tested,runs=[a,b],
            gap_realspace=b["grand_energy_realspace"]-a["grand_energy_realspace"],
            gap_slope=b["d_sigma_dw"]-a["d_sigma_dw"] if tested else None))
out["elapsed_seconds"]=time.monotonic()-began
rows=[r for b in out["branches"] for r in b["runs"]]
out["max_abs_energy_mismatch"]=max(abs(r["difference"]) for r in rows)
out["max_abs_pressure_residual"]=max(abs(r["pressure_error"]) for r in rows)
out["max_abs_refinement_change"]=max(max(abs(r["panel_refinement_energy"]),abs(r["panel_refinement_pressure"])) for r in rows)
(folder/"wall-crossing-check.json").write_text(json.dumps(out,indent=2)+"\n")
print(len(rows),out["max_abs_energy_mismatch"],out["max_abs_pressure_residual"],out["max_abs_refinement_change"])
for b in out["branches"]:
    print(b["H"],b["w"],b["gap_realspace"],b["gap_slope"])
