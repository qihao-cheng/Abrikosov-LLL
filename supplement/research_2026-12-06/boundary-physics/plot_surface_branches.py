"""Compare two competing reconstructed terminations near the optical-width crossover."""
import json
from pathlib import Path
import runpy

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
read = lambda name: json.loads((ROOT / name).read_text())
Profile = runpy.run_path(str(ROOT / "optical-wall-check.py"))["Profile"]


def mode_power(profile, ys, m):
    coeff = profile.norm * profile.c * np.exp(-np.pi * (ys[:, None] - profile.k)**2)
    return abs(np.sum(coeff[:, m:] * coeff[:, :-m].conj(), axis=1))**2


def main():
    scan = read("wall-incommensurate-series.json")
    fig, axes = plt.subplots(1, 2, figsize=(9.8, 3.5), layout="constrained")
    for H, marker, color in [(14, "o-", "#005a61"), (22, "x", "#ab4d24")]:
        energies = {(r["w"], r["branch"]): r["energy"]
                    for r in scan["runs"] if r["width"] == H}
        widths = sorted({w for w, branch in energies
                         if branch == "eight_seeded" and (w, "seven_seeded") in energies})
        delta = [1e6 * (energies[w, "eight_seeded"] - energies[w, "seven_seeded"])
                 for w in widths]
        axes[0].plot(widths, delta, marker, color=color, ms=4, mfc="white", label=f"Depth {H}")
    axes[0].axhline(0, color=".5", lw=.8)
    axes[0].legend(frameon=False)
    axes[0].set(xlabel=r"Softness  $w/\sqrt{A_\Phi}$",
                ylabel=r"$10^6(\sigma_{5\,\rm rows}-\sigma_{4\,\rm rows})$",
                title="(a) Relative line energy")
    cases = read("wall-incommensurate.json")["runs"]
    dy = .01
    ys = np.arange(-1., 14.+dy/2, dy)
    window = np.ones(101)  # One unit of normal length, centered at the plotted point.
    for target, label, color in [(6, "4 aligned rows", "#005a61"),
                                (8, "5 aligned rows", "#ab4d24")]:
        case = next(r for r in cases if (r["M"],r["target"],r["w"]) == (4,target,.09))
        pf = Profile(case)
        p4, p7 = [np.convolve(mode_power(pf, ys, m), window, mode="same") for m in (4,7)]
        sel = (ys >= 0) & (ys <= 12)
        axes[1].plot(ys[sel], (p7/(p4+p7))[sel], color=color, lw=1.6, label=label)
    axes[1].axhline(.5, color=".5", lw=.8, ls=":")
    axes[1].set(xlabel=r"Into gas $y/\sqrt{A_\Phi}$", ylabel="Edge share of two-peak power",
                title=r"(b) Depth of reconstruction at $w=0.09$", ylim=(-.04,1.04))
    axes[1].legend(frameon=False)
    fig.savefig(ROOT/"surface-branches.pdf", metadata={"CreationDate":None,"ModDate":None})
    fig.savefig(ROOT/"surface-branches.png", dpi=150)


if __name__ == "__main__":
    main()
