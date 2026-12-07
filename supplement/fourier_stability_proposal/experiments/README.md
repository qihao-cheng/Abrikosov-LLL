# Lattice strain and a two-point basis

Measure how the ordered-pair Gaussian energy excess and the radial diffraction of two explicit density-one configurations change near the triangular lattice. Check energies by direct and reciprocal summation. Enumerate the interpolation nodes and actual lattice shells through 165. The two models separate the displacement of a strong line from the appearance of weak lines at fixed frequencies.

From this directory run `python run.py` with Python 3.9 or later. The program uses only the standard library and writes `strain.csv`, `satellites.csv`, `false-shell.csv` and `summary.json` next to itself. It reads the first two tables to draw `scaling.svg` at α = 1. All inputs are fixed in the script. The accompanying `analysis.md` provides the derivations, normalization, truncation estimate and interpretation. The sector construction and its energy data are explained in `false-shell-example.md`.
