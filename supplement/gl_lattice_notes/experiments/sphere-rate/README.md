# Spherical logarithmic energy and Voronoi defects

The sphere has radius one. The energy in this directory counts ordered pairs, so it is twice the energy in the [earlier relaxation](../../../fourier_stability_proposal/experiments/sphere/). The initial configurations are Fibonacci sites and their fixed random perturbations, with seeds 0 and 47. The saved larger trials have 2500 or 4096 points. Each NPZ file contains the final Cartesian coordinates as the array `xyz`.

```sh
python relax_sphere.py
python measure_moments.py
python check_latitude_rings.py
python plot_defects.py
```

Run from this directory with Python, NumPy, SciPy, Numba and Matplotlib. The first command is a local energy optimization. The other commands use the saved coordinates or explicit trial rings. [Trial energies and coordination](results.json), [short-pair moments](moments.json), and [latitude-ring checks](latitude-ring-checks.json) are available separately. The number of nonhexagonal Voronoi cells and a regression on finite samples describe these computed configurations. The true global minimizers and the gaps of the samples above their energies are unknown.
