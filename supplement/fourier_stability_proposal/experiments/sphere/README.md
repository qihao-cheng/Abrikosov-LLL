# Voronoi defects in locally relaxed spherical log-energy configurations

The experiment minimizes the **unordered** chordal energy on the unit two-sphere,
$$F(X)=-\sum_{i<j}\log|x_i-x_j|,\qquad x_i\in S^2.$$
The theoretical spherical energy used in the project counts ordered pairs, so it equals $2F$. Each sample starts either with a deterministic Fibonacci spiral (seed 0) or with the same spiral perturbed in all three Cartesian coordinates by independent normals of standard deviation $0.8/\sqrt N$ and then projected back to the sphere (NumPy generator seed 47).

## What was measured

The statistic is the fraction of **sites** whose full spherical Voronoi cell has a number of edges different from six. A facet of the Euclidean convex hull of the sites corresponds to a triangle of the spherical Delaunay tessellation. With simplicial facets, the number of incident hull edges equals the cell's degree. The coordinates were generated locally from the stated inputs; all seeds and both results at each size were kept.

For a published comparison, Lai, Hao, Xiao and Fu give the best unordered energy they found at $N=500$, $-24933.3757645$. Subtracting this published upper bound gives the column `energy_above_Lai_500`. A positive difference is a **lower** bound (up to the authors' rounding) on our gap above the unknown exact optimum. It supplies no upper bound on that gap. The ordered linear coefficient in the CSV is $[2F-(\tfrac12-\log 2)N^2+\tfrac12N\log N]/N$ for each candidate, without interpreting it as a deficit. [Lai et al., Table 5](https://leria-info.univ-angers.fr/~jinkao.hao/papers/LaietalESWA2024.pdf) · [authors' solution archive](https://github.com/XiangjingLai/minimum-energy-configurations)

**Data provenance.** Hardin, Michaels and Saff report separately optimized Coulomb and logarithmic configurations supplied by R. Womersley and show their $N=1024$ diagrams. The easily accessible Womersley minimum-energy page optimizes $1/r$, and the Cambridge Riesz database page lists only $s=1$ entries. Beltrán's Diamond sets offer public coordinates for an explicit low-log-energy construction. We use reproducible local log relaxations rather than identify these other point sets as Fekete minimizers. [Hardin, Michaels and Saff, Fig. 17 and Table 9](https://arxiv.org/abs/1607.04590) · [Womersley’s objective](https://web.maths.unsw.edu.au/~rsw/Sphere/Energy/index.html) · [Cambridge database index](https://www-wales.ch.cam.ac.uk/~wales/CCD/Thomson/site/index.html) · [Diamond construction](https://personales.unican.es/beltranc/CollectionsofPoints.html)

## Reproduction and checks

Run `python run.py` with Python 3 and NumPy (this run: CPython 3.12.14 and NumPy 2.3.5). Tested sizes are 128, 500, 1024 and 1600. `points-N-SEED.txt` contains the final Cartesian coordinates for each run, and `results.csv` records all energies, degree counts, residuals and iterations. The optimizer uses a twelve-pair L-BFGS history with Armijo backtracking on the energies at normalized ambient coordinates. It stops when the RMS norm of the **physical tangent gradient** is at most $2\times10^{-4}$. These approximate stationary configurations have not been certified as local or global minimizers. Reproducing their last digits can depend on floating-point libraries.

- A tetrahedron gives $F=-3\log(8/3)$ and zero tangent gradient. The analytic directional derivative is checked against centered finite differences on a separate perturbed configuration.
- Final energies are independently evaluated from coordinate differences with a sum over $i<j$. The main optimizer uses the dot-product formula for squared chord lengths. Absolute discrepancies must be below $10^{-8}$.
- Candidate facets use pairs among 14 nearest sites at each root. Each retained triangle's plane supports the entire point set with strict clearance exceeding $10^{-11}$ for every fourth site. The algorithm rejects a missing candidate facet, degeneracy, or inconsistent incidence if its hull fails the checks $F_{\rm faces}=2N-4$, $E_{\rm edges}=3N-6$ and two faces incident to each edge. It also verifies the Euler charge $\sum_i(6-d_i)=12$. The observed minimum supporting-plane margin is saved to distinguish genuine triangular facets from numerical ties.
- The pair computation is $O(N^2)$ per gradient. Sizes up to 1600 require tens of MB of array storage. The code pins BLAS to one thread and uses no network data.

Neighborhood topology gives a sharper diagnostic than net charge alone: the latter is always 12 for a simplicial sphere, whereas neutral pairs of five- and seven-sided cells can raise the number of defects. Neither a scar-length distribution nor a power law is inferred here.

## Results

| Sites | Fibonacci start: nonhexagonal / total | Perturbed start: nonhexagonal / total |
|---:|---:|---:|
| 128 | 12/128 (9.375%) | 12/128 (9.375%) |
| 500 | 28/500 (5.6%) | 40/500 (8.0%) |
| 1024 | 36/1024 (3.516%) | 64/1024 (6.25%) |
| 1600 | 88/1600 (5.5%) | 104/1600 (6.5%) |

At 1024 sites the perturbed start finishes **lower** in energy by 0.3790 (unordered), although it has 28 more nonhexagonal cells. At 500 sites our two energies exceed the published candidate by 0.1123 and 0.1197. Among all eight configurations the largest single-site tangent-gradient norm is $6.14\times10^{-4}$ and the smallest supporting-plane margin over retained triangles is $1.08\times10^{-4}$. All nonhexagonal cells in these samples have five or seven sides. The fractions vary with the start and are not monotone in $N$. These converged states illustrate the scale and reproducibility of the diagnostic. They do not establish closeness to the unknown optimal energies with an $o(N)$ error.

[Paired defect-fraction chart](defects.svg) · [Energy, degree and residual table](results.csv). Run `python plot.py` after `python run.py` to regenerate the chart from the CSV.

## Independent heat-kernel normalization check

On a regular tetrahedron, all 12 ordered pairs have squared chord distance $8/3$ and $\ell_4=\sqrt{4/(4\pi)}=1/\sqrt\pi$. The ordered raw energies are $H_{4,\log}=-6\log(8/3)$ and $H_{4,1}=12/\sqrt{8/3}$. For independent uniform sphere points the squared chord distance is uniform on $[0,4]$. Hence $I_{\log}=1/2-\log 2$ and $I_1=1$. These give the direct values in the table. On the integral side the per-site off-diagonal Gaussian is $e_4(\alpha)=3\exp(-8\alpha/3)$, and the uniform background is $b_4(\alpha)=(1-e^{-4\alpha})/\alpha$.

| Normalized ordered quantity | Direct evaluation | Integral minus direct |
|---|---:|---:|
| $(H_{4,\log}-16I_{\log})/4+\log\ell_4$ | −1.2710201002025082046874618810 | $+2.38\times10^{-69}$ |
| $(H_{4,1}-16I_1)/(4\ell_4)$ | −3.8336097581098596420591041106 | $+7.2199931\times10^{-35}$ |

The log integral is $\frac12\int_0^\infty(e_4-b_4+e^{-\pi\alpha})\,d\alpha/\alpha$. For $s=1$ the Mellin prefactor is $\sqrt\pi/\Gamma(1/2)=1$, giving $\int_0^\infty(e_4-b_4)\,d\alpha/\sqrt\alpha$. Evaluation uses the trapezoidal rule in $u=\log\alpha$ on $[-160,160]$ with step $1/16$, a cancellation-safe Taylor sum at small $\alpha$, and 72 decimal digits. The step-$1/8$ and shorter-range comparisons are saved alongside the final values. The Riesz integral omits two negative tails, each asymptotic to $-2e^{-80}$ at this cutoff. Their sum accounts for its residual. These calculations test two identities for one finite configuration. They do not test the infinite-volume passage or certify a lattice optimizer.

Run `python tetrahedron.py` with the Python standard library. [Script](tetrahedron.py) · [Full integrals and signed residuals](tetrahedron.json).
