"""Render saved soft Bloch modes and refresh their entry in the local record."""
import hashlib
import json
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent


def render():
    start = time.perf_counter()
    data = json.loads((HERE / "spectra.json").read_text())
    cert = json.loads((HERE / "symbol-certificate.json").read_text())
    bounds = json.loads(cert['analytic']['kappa'])
    kappa = np.mean(bounds)
    positive = [r for r in data['rows'] if r['N'] > 1]
    groups = {"homothetic": [r for r in positive if r['m'] == r['n']],
              "strip": [r for r in positive if r['n'] == 1],
              "sheared": [r for r in positive if r['s'] > 0]}
    plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                         "pdf.fonttype": 42, "legend.frameon": False})
    fig, (soft, norm) = plt.subplots(1, 2, figsize=(9.2, 3.6), layout="constrained")
    for group, label, color, marker in [("homothetic", "Homothetic", "#176584", "o"),
                                       ("strip", "Single row", "#b94d0d", "s"),
                                       ("sheared", "Sheared", "#30795d", "^")]:
        rows = sorted(groups[group], key=lambda r:r['N'])
        flux = np.array([r['N'] for r in rows])
        values = np.array([r['soft'] for r in rows])
        ratio = np.array([r['soft_over_rho4'] for r in rows])
        fit = data['fits'][group]
        use = np.isin(flux, fit['fluxes'])
        slope, intercept = np.polyfit(np.log(flux[use]), np.log(values[use]), 1)
        assert abs(slope - fit['slope']) < 1e-10
        x = np.geomspace(min(fit['fluxes']), max(fit['fluxes']), 40)
        soft.plot(x, np.exp(intercept) * x**slope, color=color, lw=1, ls="--")
        style = dict(marker=marker, markersize=4.2, mfc="white", mec=color,
                     mew=.85, linestyle="none")
        soft.plot(flux, values, label=f"{label}  ({slope:.3f})", **style)
        norm.plot(flux, ratio, **style)
    soft.set(yscale="log", ylabel=r"Soft quadratic coefficient $h_v$")
    soft.set_title("a   Flux dependence", loc="left", fontweight="semibold")
    soft.legend(loc="lower left", fontsize=8, title="Shape  (four-point slope)", title_fontsize=8)
    norm.axhline(kappa, ls="--", lw=1.25, color="#292d38", label=rf"$\kappa\simeq {kappa:.6f}$", zorder=0)
    norm.set(ylabel=r"Rescaled coefficient $h_v/\rho^4$", ylim=(0, 11.3))
    norm.set_title("b   Quartic dispersion", loc="left", fontweight="semibold")
    norm.legend(loc="lower right", fontsize=9)
    for ax in (soft, norm):
        ax.set(xscale="log", xlabel=r"Magnetic flux $N$")
        ax.grid(axis="y", which="major", color="#d6dbe0", lw=.6)
        ax.set_axisbelow(True)
    fig.savefig(HERE / "fixed-cell.pdf", metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    return time.perf_counter() - start


if __name__ == "__main__":
    elapsed = render()
    path = HERE / "computation-record.json"
    record = json.loads(path.read_text())
    files = {a['path']: a for a in record['artifacts']}
    for name, role in [("plot_spectra.py", "code"), ("fixed-cell.pdf", "result"), ("README.md", "documentation")]:
        files[name] = dict(path=name, role=role, sha256=hashlib.sha256((HERE / name).read_bytes()).hexdigest())
    record['task']['sha256'] = files['README.md']['sha256']
    title = 'Numerical Bloch spectrum figure (fixed-cell.pdf)'
    if title not in record['task']['deliverables']:
        record['task']['deliverables'].append(title)
    record['artifacts'] = list(files.values())
    record['execution']['elapsed_seconds']['plot_spectra.py'] = elapsed
    record['execution']['plot_matplotlib'] = matplotlib.__version__
    if 'plot_spectra.py' not in record['execution']['command_or_input']:
        record['execution']['command_or_input'] += '\npython plot_spectra.py'
    path.write_text(json.dumps(record, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
