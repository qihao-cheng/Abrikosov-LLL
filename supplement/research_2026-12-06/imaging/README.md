# Circular observation windows on a fixed triangular state

**Question.** How does the measured Abrikosov ratio change as the analysis radius and window center move on one immobile vortex lattice? A successful numerical comparison must retain the signed error, use a direct space-domain check separate from its spectral evaluation, and distinguish the result from relaxing the field on the observation disk.

**Figure.** [Vector PDF](triangular-window.pdf) · [PNG preview](triangular-window.png). The crystal is fixed, with area one per flux quantum. The two centers are a vortex at the origin and the centroid \((a_1+a_2)/3\) of the primitive triangle with vertices \(0,a_1,a_2\). The third panel averages the ratio itself over translations in one primitive cell.

Let \(a_1=\ell(1,0)\), \(a_2=\ell(1/2,\sqrt3/2)\), \(\ell^2=2/\sqrt3\). With \(b_i\cdot a_j=\delta_{ij}\), \(k=p b_1+q b_2\), put
\[
 d_k=(-1)^{p+q+pq}e^{-\pi |k|^2/2},\qquad
 |k|^2=\ell^2(p^2-pq+q^2).
\]
These are the coefficients of the mean-one density \(\rho=|v|^2\) whose zero is at the origin. The quadratic sign gives the one-flux Weyl multiplication rule. At the origin the sum is \(2\Theta_A(2)-\Theta_A(1/2)=0\) by Poisson summation. The coefficients of \(\rho^2\) are \(d*d\). Multiplication of each Fourier mode by \(2J_1(2\pi R|k|)/(2\pi R|k|)\), using 1 at \(k=0\), gives its average on a radius-\(R\) disk. We divide the resulting fourth moment by the square of the second moment. Panel (b) rescales each fixed-center difference by \(R^{3/2}\). In panel (c) the first-order terms cancel in the center mean and the difference is rescaled by \(R^3\).

The independent polar quadrature evaluates the odd Jacobi theta series in the current manuscript directly on the disk, using Gauss–Legendre nodes in the radius and equally spaced angular nodes. In the [validation output](checks.json) each center and test radius has a comparison against the Fourier computation. The data are double-precision numerical illustrations; the asymptotic orders follow from the Bessel expansion and the proof in the accompanying mathematical supplement.

From this directory run

~~~text
python circular_window.py
~~~

The program regenerates both figure formats and the validation results. Package versions and hashes appear in [the computation record](computation-record.json).
