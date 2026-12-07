"""Plot comparable primitive and doubled-period trial energies at H=14."""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument("--endpoints",type=Path,default=HERE/"wall-data.json")
args=parser.parse_args()
raw=json.loads((HERE/"angle-scan-data.json").read_text())["runs"]
refined=json.loads((HERE/"angle-scan-continuation.json").read_text())["runs"]
endpoints=json.loads(args.endpoints.read_text())["runs"]
records=[(r["angle_deg"],r["w"],r["width"],r["M"],r["energy"]) for r in raw+refined]
records.extend((r["angle"],r["w"],r["width"],r["M"],r["energy"]) for r in endpoints)
fig,axes=plt.subplots(1,3,figsize=(8.25,3.1),layout="constrained")
for ax,w in zip(axes,[0.,.2,.5]):
    rows=[r for r in records if r[1]==w and r[2]==14]
    angles=sorted(set(r[0] for r in rows))
    energy=lambda a,m:min(r[4] for r in rows if r[0]==a and r[3]==m)
    baseline=energy(0,1)
    primitive=[1000*(energy(a,1)-baseline) for a in angles]
    doubled=[1000*(energy(a,2)-baseline) for a in angles]
    ax.plot(angles,primitive,":",color="#66767a",linewidth=1)
    ax.plot(angles,primitive,"o",mfc="white",mec="#16636b",ms=6,label="Primitive period")
    ax.plot(angles,doubled,"+",color="#9b3720",ms=8,mew=1.5,label="Doubled period")
    ax.set(xlabel="Orientation (degrees)",title=f"w = {w:g}",xticks=[0,10,20,30],xlim=(-2,32))
    ax.spines[["top","right"]].set_visible(False)
    ax.grid(axis="y",color="#d7dedf",linewidth=.6)
axes[0].set_ylabel(r"$10^3(\sigma_\theta-\sigma_0)$")
axes[0].legend(frameon=False,loc="lower right",fontsize=8)
for ext in ["pdf","png"]:
    fig.savefig(HERE/f"angle-scan-figure.{ext}",dpi=165)
