"""Evaluate the physical density modulation that breaks the primitive period."""
import hashlib
import json
import math
from pathlib import Path
import platform
import time

ROOT=Path(__file__).resolve().parent
source=ROOT/"angle-scan-continuation.json"
start=time.perf_counter()
rows=[]
for r in json.loads(source.read_text())["runs"]:
    if r["width"]!=14 or r["M"]!=2 or r["w"] not in [0.,.2,.5]:
        continue
    T=r["T"]
    spectrum=[]
    for iy in range(-5,51):
        y=iy/10
        b={}
        for i,(re,im) in enumerate(zip(r["c_re"],r["c_im"])):
            j=i+r["j0"]
            off=y-(j+2*r["zeta"])/T
            if abs(off)<=4.5:
                b[j]=complex(re,im)*math.exp(-math.pi*off*off)
        upper=max(b)-min(b)
        # The two signs of the frequency contribute equally. Advancing x by
        # T/2 multiplies the odd density harmonics by -1 and leaves the rest.
        odd_intensity=0.
        for k in range(1,upper+1,2):
            overlap=sum(z.conjugate()*b.get(j+k,0j) for j,z in b.items())
            odd_intensity+=abs(overlap)**2
        rms=4*math.sqrt(odd_intensity)/T
        mean=math.sqrt(2)*sum(abs(z)**2 for z in b.values())/T
        spectrum.append(dict(y=y,rms=rms,mean=mean))
    maximum=max(spectrum,key=lambda s:s["rms"])
    rows.append({k:r[k] for k in ["m","n","w","width","M"]} |
                {"maximum_sampled":maximum,"normal_trace":spectrum})
result={"input_sha256":hashlib.sha256(source.read_bytes()).hexdigest(),
        "python":platform.python_version(),"seconds":time.perf_counter()-start,"runs":rows}
(ROOT/"angle-scan-observable.json").write_text(json.dumps(result,indent=2)+"\n")
for r in rows:
    print(r["m"],r["n"],r["w"],r["maximum_sampled"])
