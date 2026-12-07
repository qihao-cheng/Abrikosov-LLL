"""Plot the recorded cell minima and the exact-symbol branches on a symmetry path."""
import json
from fractions import Fraction
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from scan import branches

HERE = Path(__file__).resolve().parent
rows = json.loads((HERE/"spectra.json").read_text())["rows"]
fig = plt.figure(figsize=(10.2, 4.4), layout="constrained")
grid = fig.add_gridspec(2, 2, width_ratios=[1.22, 1])
scale = fig.add_subplot(grid[:, 0])
for label, filt, color, marker in (
    ("Homothetic", lambda r: r["m"] == r["n"], "#2369a5", "o"),
    ("Single row", lambda r: r["n"] == 1, "#b85522", "v"),
    ("Sheared, bounded shape", lambda r: r["s"] > 0, "#36806a", "s"),
):
    subset = sorted((r for r in rows if r["N"] > 1 and filt(r)), key=lambda r: r["N"])
    scale.loglog([r["N"] for r in subset], [r["soft"] for r in subset],
                 lw=1.3, marker=marker, ms=3.6, color=color, label=label)
scale.set(title="Lowest quadratic coefficient", xlabel=r"Cell area $N$", ylabel=r"$h_v$")
scale.legend(frameon=False, fontsize=8, loc="lower left")
scale.grid(alpha=.15)

# In triangular-lattice coordinates, M is an edge midpoint and K a vertex.
corners = [(0, 0), (Fraction(1, 2), 0), (Fraction(1, 3), Fraction(1, 3)), (0, 0)]
wave, low, high = [], [], []
for start, end in zip(corners, corners[1:]):
    for j in range(81):
        f = Fraction(j, 80)
        x, y = [(1-f)*v+f*w for v, w in zip(start, end)]
        if wave and j == 0:
            continue
        den = x.denominator*y.denominator
        lo, hi = branches(int(x*den), int(y*den), den)
        wave.append(np.array([float(x+y/2), np.sqrt(3)*float(y)/2]))
        low.append(max(0., lo))
        high.append(hi)
dist = np.r_[0., np.cumsum(np.linalg.norm(np.diff(wave, axis=0), axis=1))]
ticks = dist[[0, 80, 160, 240]]
hard = fig.add_subplot(grid[0, 1])
soft = fig.add_subplot(grid[1, 1], sharex=hard)
for ax, data, color in ((hard, high, "#55537e"), (soft, low, "#2369a5")):
    ax.plot(dist, data, color=color, lw=1.8)
    ax.set_xlim(ticks[0], ticks[-1])
    ax.set_xticks(ticks, [r"$\Gamma$", "M", "K", r"$\Gamma$"])
    ax.grid(axis="x", alpha=.2)
hard.set(title="Bloch dispersion", ylabel=r"$L_+(t)$")
hard.tick_params(labelbottom=False)
soft.set(xlabel="Brillouin-zone path", ylabel=r"$L_-(t)$")
soft.set_ylim(bottom=0)
fig.savefig(HERE/"spectra.png", dpi=180)
