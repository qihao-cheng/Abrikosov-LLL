"""Render the saved two-start Voronoi counts and sensitivity of the fitted power."""
import csv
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
    data = json.loads((HERE / "results.json").read_text())
    base = HERE.parents[2] / Path(data['reference_source'].replace('\\', '/')).with_name('results.csv')
    with base.open(encoding='utf-8') as file:
        rows = [dict(n=int(a['n']), seed=int(a['seed']), nonhex=int(a['nonhexagonal']),
                     ordered_energy=2*float(a['energy_unordered'])) for a in csv.DictReader(file)]
    rows.extend(data['data'])
    sizes = np.array(sorted({a['n'] for a in rows}))
    groups = {'0': [], '47': [], 'best': []}
    for n in sizes:
        pair = sorted((a for a in rows if a['n'] == n), key=lambda a: a['seed'])
        assert [a['seed'] for a in pair] == [0, 47]
        groups['0'].append(pair[0]['nonhex'])
        groups['47'].append(pair[1]['nonhex'])
        groups['best'].append(min(pair, key=lambda a: a['ordered_energy'])['nonhex'])
    plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                         "pdf.fonttype": 42, "legend.frameon": False})
    fig, (counts, slopes) = plt.subplots(1, 2, figsize=(9.2, 3.6), layout='constrained')
    styles = [('0', 'Fibonacci', '#176584', 'o'), ('47', 'Perturbed, seed 47', '#b94d0d', '^'),
              ('best', 'Lower energy', '#292d38', 'o')]
    for idx, (key, label, color, marker) in enumerate(styles):
        y = np.array(groups[key])
        counts.scatter(sizes, y, label=label, marker=marker, s=62 if key == 'best' else 23,
                       facecolors='none' if key == 'best' else color,
                       edgecolors=color, linewidths=1, zorder=4+idx)
        lower = [128, 500, 1024]
        slopes_from_rows = []
        for low in lower:
            pick = sizes >= low
            slope, intercept = np.polyfit(np.log(sizes[pick]), np.log(y[pick]), 1)
            assert abs(slope-data['fit_slopes'][key][str(low)]) < 1e-10
            slopes_from_rows.append(slope)
            if low == 128 and key == 'best':
                span = np.geomspace(sizes.min(), sizes.max(), 40)
                counts.plot(span, np.exp(intercept) * span**slope, '--', color='#595f69', lw=1.1,
                            label=f'All-size fit, $p={slope:.3f}$')
        slopes.plot(np.arange(3), slopes_from_rows, marker=marker, lw=1.3, ms=6, color=color,
                    mfc='white' if key == 'best' else color, label=label)
    counts.set(xscale='log', yscale='log', xlabel='Number of points $N$', ylabel='Nonhexagonal cells $D_N$')
    counts.set_xticks([128, 500, 1024, 2500, 4096], labels=['128', '500', '1024', '2500', '4096'])
    counts.set_yticks([10, 20, 50, 100, 200], labels=['10', '20', '50', '100', '200'])
    counts.set_title('a   Two stationary candidates per size', loc='left', fontweight='semibold')
    counts.legend(loc='upper left', fontsize=8)
    slopes.set(xlabel='Smallest $N$ in the fit', ylabel='Log–log slope $p$', ylim=(.69, 1.18), xlim=(-.2, 2.2))
    slopes.set_xticks(range(3), labels=['128', '500', '1024'])
    slopes.set_title('b   Dependence on fit range', loc='left', fontweight='semibold')
    slopes.legend(loc='upper left', fontsize=8)
    for ax in (counts, slopes):
        ax.grid(axis='y', which='major', color='#d6dbe0', lw=.6)
        ax.set_axisbelow(True)
    fig.savefig(HERE/'sphere-defects.pdf', metadata={'CreationDate': None, 'ModDate': None})
    plt.close(fig)
    return dict(command='python plot_defects.py', seconds=time.perf_counter()-start,
                matplotlib=matplotlib.__version__, seed=None,
                legacy_counts=str(base.relative_to(HERE.parents[2]).as_posix()),
                legacy_counts_sha256=hashlib.sha256(base.read_bytes()).hexdigest())


if __name__ == '__main__':
    print(render())
