# Finite-disk polynomial trials

Compute the best quartic ratio seen by multistart L-BFGS for a polynomial of degree $D=\lceil T+m\sqrt T+m\rceil$, $T=\pi R^2$. The two deterministic starts are Taylor sections of distinct magnetic translates of a one-flux triangular state. The third starts from independent Gaussian complex coefficients damped by the disk norms. Each saved NumPy vector is the lowest-ratio polynomial found at its indicated radius and degree in disk-orthonormal coordinates, in order of increasing degree. Its complex phase and unit norm are immaterial.

The runs use local Windows CPython 3.12.7 (Anaconda), NumPy 1.26.4, SciPy 1.13.1, Numba 0.60.0, and one BLAS thread per process. The random seed is $20261118+100R+10m$, with integer parameters here. From this folder, using the Python installation with the listed packages, run

```powershell
python disk_opt.py --radii 2 3 4 5 6 8 10 12 16 --maxiter 640
python disk_opt.py --radii 20 24 --maxiter 450
python disk_opt.py --radii 32 40 --maxiter 320
python disk_opt.py --radii 48 --maxiter 240
python disk_opt.py --radii 64 --maxiter 160 --starts triangle translated
python disk_opt.py --radii 3 6 10 16 --margin 9 --maxiter 1100 --starts triangle translated
python check_large.py
python summarize.py
```

The default margin is $m=5$. A process writes one result JSON and one vector at each radius. The JSON contains per-start iteration counts, stopping criteria, normalized gradient norms, initial and final ratios, as well as second and fourth moments of the outer annulus of width one expressed as fractions of the disk integrals. The discrepancy decomposition always uses one amplitude for the full disk. The two annulus contributions are additive only under this convention. Wall times are recorded by radius, including the overlap between separate parallel commands. Finite differences, polar quadrature, constant-state identities, and sampling-mesh checks are recorded in `checks.json`. The fit tables are numerical evidence for these trial states.

**Figure.** The left panel shows the positive gain of the best observed polynomial at each radius and degree margin. The two power fits use the margin-five series over their indicated ranges. The right panel shows the outer unit-width annulus's share of the total discrepancy gain $1/\beta_{\rm trial}-1/\Theta_\triangle$, compared with the annulus's share of disk area. Symbols have the same meaning in both panels. The data cover finite-degree candidates and include iteration-limited runs. Run `python plot_disk.py` to redraw the vector figure, or `python summarize.py` to redraw and refresh the computation record. [Disk trials and boundary layer (PDF)](disk-rate.pdf)
