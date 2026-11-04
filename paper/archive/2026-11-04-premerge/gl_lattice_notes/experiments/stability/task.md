Explore Target 3 torus rigidity and stability by bounded finite computation.

Use the normalization of paper/abrikosov_gaussian_certificate.tex and the
existing experiments/lll_lp.py. Enumerate the exact shell-compatible support
for D=m A, N=m^2, strengthen the overlap LP by symplectic Fourier self-duality,
compare zero-support feasible points to triangular stabilizer indicators,
and test pure-state Hessian soft modes. Deliver runnable code and results.
All floating-point results are numerical evidence, not a certificate.

Feasibility: exact support enumeration is O(m^4), support-restricted LP at
m=7 has 133 variables and 2402 equality rows; its dense matrix is under 3 MB.
Full LP is restricted to N<=25 (625 variables, about 3 MB matrix).
Large-flux directional Hessians use FFT ambiguity arrays and only selected
Bloch directions, avoiding a full N^4-sized matrix. Expected wall time is
seconds to a few minutes; memory stays below approximately 250 MB.

Route: Python-native reproducible exploration, extending existing numpy/scipy
code. Current-session tool discovery exposes no Wolfram evaluator. Inventory
finds no local Mathematica/Sage route; the default Python lacks scientific
libraries. The existing Anaconda Python is live-verified: Python 3.12.7,
numpy 1.26.4, scipy 1.13.1; a two-variable HiGHS LP smoke test succeeded.
Fallback for exact support is Python integers; LP/Hessian numerical evidence
requires the verified Anaconda interpreter, with no installation or service.

Extension: after finding C_m approximately proportional to N^(-2), test fixed
epsilon affine and exponential phase paths and fixed-band radial observables.
For sparse-comb phase paths, an exact alias reduction makes N=m^2 computations
use m by m FFTs; m up to 128 (N=16384) is inexpensive. The resulting global
Hilbert-distance obstruction is distinct from local geometric stability.
