# Circular-window projection coefficient

Compute rational enclosures for the triangular projected-gradient surface coefficient \(S\), its sixth Landau-level contribution, the cell norm of the cubic source, the finite-radius remainder, and the explicit lower bound for the optimal disk defect. The [mathematical note](../disk.md) specifies the normalizations, infinite sums and analytic tails.

Run from this directory with Python 3.8 or later.

~~~text
python verify.py --output result.json
~~~

The script uses the standard library, 1024-bit integer intervals, exact rational arithmetic and integer square roots. It is deterministic and uses no random seeds. It checks the source norm independently by a real-space Fourier convolution. The level weights already include the angular average for a disk. The output named \(\texttt{trial_lower_bound_for_beta_coefficient}\) encloses a lower bound derived from a trial family. It does not enclose the optimal coefficient.
