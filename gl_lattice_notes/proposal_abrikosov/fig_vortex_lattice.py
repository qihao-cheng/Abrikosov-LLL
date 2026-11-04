"""Figure 1 of proposal_abrikosov.tex: LLL densities |u|^2 for three vortex states.

Units: one flux quantum per unit area (vortex density one). Landau gauge,
u(x,y) = sum_j c_{j mod N} exp(2 pi i j y / Ly) exp(-pi (x - j/Ly)^2), Lx*Ly = N.
In the LLL the supercurrent is j ~ z_hat x grad|u|^2, so contours of |u|^2 are
current streamlines, and the local field is reduced where |u|^2 is large.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Polygon
from numpy.lib.stride_tricks import sliding_window_view

def minimum_filter(a, size):
    h = size // 2
    pad = np.pad(a, h, mode="edge")
    return sliding_window_view(pad, (size, size)).min(axis=(-1, -2))

plt.rcParams.update({"font.family": "serif", "font.serif": ["DejaVu Serif"],
                     "mathtext.fontset": "cm", "font.size": 9})

def density(c, ly, X, Y):
    n = len(c)
    jmax = int(np.ceil((X.max() + 8) * ly)) + n
    jmin = int(np.floor((X.min() - 8) * ly)) - n
    u = np.zeros(X.shape, complex)
    for j in range(jmin, jmax + 1):
        u += c[j % n] * np.exp(-np.pi * (X - j / ly) ** 2 + 2j * np.pi * j * Y / ly)
    return np.abs(u) ** 2

def beta(c, lx, ly, m=128):
    x = (np.arange(m) + .5) * lx / m; y = (np.arange(m) + .5) * ly / m
    X, Y = np.meshgrid(x, y, indexing="ij")
    r = density(c, ly, X, Y)
    return (r ** 2).mean() / r.mean() ** 2

s3 = np.sqrt(3)
rng = np.random.default_rng(7)
states = [
    ("Triangular (Abrikosov)", np.array([1, 1j]), np.sqrt(2 * s3), np.sqrt(2 / s3)),
    ("Square", np.array([1.0 + 0j]), 1.0, 1.0),
    ("Random LLL state", rng.normal(size=25) + 1j * rng.normal(size=25), 5.0, 5.0),
]

W, m = 4.0, 500
x = np.linspace(0, W, m); X, Y = np.meshgrid(x, x, indexing="ij")
cmap = LinearSegmentedColormap.from_list(
    "sc", ["#0e1a22", "#1d4e57", "#2f8a80", "#9fd1c4", "#f4faf7"])

fig, axes = plt.subplots(1, 3, figsize=(6.5, 2.45), constrained_layout=True)
for k, (ax, (name, c, lx, ly)) in enumerate(zip(axes, states)):
    r = density(c, ly, X, Y); r /= r.mean()
    b = beta(c, lx, ly)
    im = ax.imshow(r.T, origin="lower", extent=(0, W, 0, W), cmap=cmap,
                   vmin=0, vmax=1.8, interpolation="bilinear")
    ax.contour(X, Y, r, levels=[0.2, 0.5, 0.8, 1.1, 1.4], colors="white",
               linewidths=0.35, alpha=0.55)
    # vortex cores = zeros of u (local minima of |u|^2)
    mins = (r == minimum_filter(r, size=15)) & (r < 0.2)
    mins[:3, :] = mins[-3:, :] = mins[:, :3] = mins[:, -3:] = False
    px, py = X[mins], Y[mins]
    ax.plot(px, py, "o", ms=2.2, mfc="#e8574a", mec="none")
    if k < 2:   # outline one Wigner-Seitz cell around the core nearest the centre
        i = np.argmin((px - W / 2) ** 2 + (py - W / 2) ** 2)
        p0 = np.array([px[i], py[i]])
        nb = np.array([[a, b_] for a, b_ in zip(px, py)]) - p0
        d = np.hypot(*nb.T); nn = nb[(d > 0.1) & (d < d[d > 0.1].min() * 1.05)]
        ang = np.arctan2(nn[:, 1], nn[:, 0]); nn = nn[np.argsort(ang)]
        verts = []
        for a1, a2 in zip(nn, np.roll(nn, -1, axis=0)):   # circumcentre of (0,a1,a2)
            M = np.array([a1, a2]); rhs = 0.5 * (M ** 2).sum(1)
            verts.append(p0 + np.linalg.solve(M, rhs))
        ax.add_patch(Polygon(verts, closed=True, fill=False, ec="#f2c14e", lw=1.0))
    ax.set_title(name, fontsize=9.5, pad=3)
    ax.text(0.04, 0.04, rf"$\beta={b:.4f}$", transform=ax.transAxes, fontsize=9,
            color="#0e1a22", bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.5))
    ax.set_xticks([]); ax.set_yticks([]); ax.set_aspect("equal")
cb = fig.colorbar(im, ax=axes, shrink=0.9, pad=0.01, aspect=22, extend="max")
cb.set_label(r"$|u|^2/\langle|u|^2\rangle$", fontsize=9)
cb.ax.tick_params(labelsize=7.5)
fig.savefig("fig_vortex_lattice.pdf"); fig.savefig("fig_vortex_lattice.png", dpi=220)
for name, c, lx, ly in states: print(name, beta(c, lx, ly))
