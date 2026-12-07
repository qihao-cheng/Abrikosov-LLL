"""Render the optimized disk trials and boundary decomposition from saved tables."""
import csv
import json
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np

HERE = Path(__file__).resolve().parent


def render():
    start = time.perf_counter()
    with (HERE / "summary.csv").open(encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    fits = json.loads((HERE / "fits.json").read_text())
    plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                         "pdf.fonttype": 42, "legend.frameon": False})
    fig, (gain, layer) = plt.subplots(1, 2, figsize=(9.2, 3.6), layout="constrained")
    for margin, color, marker in [(5, "#176584", "o"), (9, "#b94d0d", "^")]:
        subset = [r for r in rows if float(r['margin']) == margin]
        radius = [float(r['R']) for r in subset]
        style = dict(s=26, marker=marker, edgecolors=color,
                     facecolors=color if margin == 5 else "white", linewidths=1.15, zorder=4)
        gain.scatter(radius, [-float(r['signed_gap']) for r in subset],
                     label=f"Best trial, margin {margin}", **style)
        layer.scatter(radius, [float(r['edge_share']) for r in subset], **style)
    for low, high, color, ls in [(2, 64, "#253143", "--"), (12, 48, "#b94d0d", "-")]:
        fit = next(f for f in fits if (f['margin'], f['Rmin'], f['Rmax']) == (5, low, high))
        x = np.geomspace(low, high, 60)
        gain.plot(x, fit['prefactor'] * x ** -fit['p'], ls, color=color, lw=1.4,
                  label=f"Fit {low}–{high}, $p={fit['p']:.3f}$")
    gain.set(yscale="log", ylabel=r"Positive gain $\Theta_\triangle-\beta_{\rm trial}$")
    gain.set_title("a   Best polynomial trials", loc="left", fontweight="semibold")
    gain.legend(loc="lower left", fontsize=8)
    x = np.geomspace(2, 64, 120)
    layer.plot(x, 1 - (1 - 1/x)**2, color="#686e76", ls=":", lw=1.6, label="Annulus area / disk area")
    layer.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    layer.set(ylim=(0, 1), ylabel="Share of total discrepancy gain")
    layer.set_title("b   Outer annulus of width one", loc="left", fontweight="semibold")
    layer.legend(loc="upper right", fontsize=8)
    for ax in (gain, layer):
        ax.set(xscale="log", xlabel=r"Disk radius $R$", xlim=(1.8, 72))
        ax.set_xticks([2, 4, 8, 16, 32, 64], labels=[2, 4, 8, 16, 32, 64])
        ax.grid(axis="y", which="major", color="#d6dbe0", lw=.6)
        ax.set_axisbelow(True)
    fig.savefig(HERE / "disk-rate.pdf", metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    return {"command": "python plot_disk.py", "seconds": time.perf_counter() - start,
            "matplotlib": matplotlib.__version__, "seed": None}


if __name__ == "__main__":
    print(render())
