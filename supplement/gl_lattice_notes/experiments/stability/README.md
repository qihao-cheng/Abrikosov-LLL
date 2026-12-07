# Finite magnetic tori and phase variations

The cells here have period lattice $mA$ with $N=m^2$ flux quanta. These finite-dimensional tests explore linear programs, singular values and energy changes on explicit pure-state paths. With NumPy and SciPy installed, run

```sh
python torus_stability.py
python validate_and_extend.py
python exponential_paths.py
```

The three output files are [the initial comparison](results.json), [the extended checks](extended-results.json) and [the exponential-path checks](exponential-results.json). The calculations use floating-point arithmetic, with internal normalization and residual tests. The [phase-family argument](phase-counterexample.md) gives the separate analytic derivation. Distances between normalized fields use $L^2(Q)$ with cell area $N$.
