# Bloch spectrum and the finite-cell certificate

Run the commands from this directory with Python, NumPy, SciPy, mpmath, gmpy2 and Matplotlib. The original certificate used gmpy2 2.2.1 and MPFR 4.2.1.

```sh
python certify_symbol.py
python scan.py
python plot_spectra.py
python plot_branches.py
```

The first command produces [the symbol certificate](symbol-certificate.json). The endpoint implementation uses 160-bit directed rounding for arithmetic and the transcendental evaluations. Signed multiplication checks all four corners. Bounds on the trigonometric derivatives enclose the full interval. The grid test checks integer accumulators and rational inequalities using assertions, so run Python with assertions enabled. Appendix A of the manuscript supplies the analytic tails and interpolation bound.

The other scripts compute [the floating-point spectra](spectra.json) and figures. The minimum is for one half of the projective Hessian in the integral cell norm, at fixed magnetic holonomy. On the integer basis with columns $m a_1,s a_1+n a_2$, the flux is $mn$. The scan includes 57 cells and checks small cases with a direct Weyl matrix calculation at three twists. The continuous lower-branch certificate and the finite-cell numerical spectra have different error guarantees. There is no tangent eigenvalue when the flux is one.
