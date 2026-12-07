# Orientation response of a weak Gaussian optical fence

**Question registered before calculation.** At the same optical waist and mean density, which triangular orientation minimizes the leading cost of a straight weak repulsive line? Optimize the relative registry. Determine whether relaxing all LLL coefficients on a fixed cell can change the answer at first order. Success requires a general width formula, the finite-cell conventions and an explicit limit in which relaxation is controlled.

## The measured quantity

Use unit primitive area, \(a_1=\ell(1,0)\), \(a_2=\ell(1/2,\sqrt3/2)\), \(\ell^2=2/\sqrt3\), and \(A=\mathbb Za_1+\mathbb Za_2\). Along the fence write \(x\) for tangential and \(y\) for normal distance. At orientation \(0^\circ\) a shortest lattice vector lies along \(x\); at \(30^\circ\) the shortest vector makes a \(30^\circ\) angle with \(x\). The primitive tangential periods \(P\) are \(\ell\) and \(\sqrt3\ell\), respectively. In either case the crystal admits a basis \((P,0),(P/2,1/P)\). Its tangent-averaged density has normal period \(1/P\). The two tangential periods have irrational ratio, so one must compare energies **per physical line length** on separately commensurate cells.

Choose \(M\ge1\) and the rectangular magnetic torus with periods \((P,0),(0,Y)\), \(Y=2M/P\), which each such crystal admits. The magnetic flux is \(2M\). The fence is a periodized positive Gaussian
\[
 V(y)=\lambda U_{w,Y}(y),\quad
 U_{w,Y}(y)=\sum_{n\in\mathbb Z}\exp[-(y-nY)^2/(2w^2)],\quad w,\lambda>0.
\]
Fix density \(\bar n=\langle|\Psi|^2\rangle\), contact coupling \(g>0\) and \(A_0=g\bar n^2/2\). For the unit vector \(v=\Psi/\|\Psi\|_{L^2}\), minimize the energy **per tangential length relative to the bulk value**
\[
 \mathcal E_P(\lambda)
  =\inf_{v,\tau}\left\{Y A_0[\beta(v)-\Theta_\triangle]
                +\lambda\,\bar nY\int_Q U_{w,Y}(y)|v(x,y)|^2\,dx\,dy\right\}.
 \tag{1}
\]
Here all normalized LLL coefficients are varied and the magnetic holonomy \(\tau\) is free, so the optical line is fixed in space while the crystal registry is optimized. With fixed tangential holonomy and the primitive period \(P\), the relative registry is fixed. In that case the corresponding formula below is evaluated at its allowed registry. The localized optical potential leaves the same bulk phase on both sides; the integral of the excess relative to the homogeneous contact bulk has no one-sided termination term. This differs from the grand-potential subtraction in a confining wall with a vacuum side.

## The derivative, its sign, and the registry

Define \(q_P=\exp[-(\pi/2+2\pi^2w^2)P^2]\) and \(\vartheta_4(q)=1+2\sum_{j\ge1}(-1)^jq^{j^2}\). Then
\[
 \mathcal E_P'(0+)=\bar n\sqrt{2\pi}\,w\,\vartheta_4(q_P).
 \tag{2}
\]
**Proved** directly for rigid primitive crystals. **Conditional proof** for (1) with all coefficients relaxed, assuming the manuscript's (G), sharp equality classification and its fixed-cell square-root stability theorem.

For the rigid calculation let \(s=\zeta/P\) translate the guiding-center rows in \(y\), with \(\zeta\bmod1\). For a primitive field of the chosen orientation the tangent average is exactly
\[
 \frac1{P\bar n}\int_0^P|\Psi(x,y)|^2\,dx
 =\frac{\sqrt2}{P}\sum_{j\in\mathbb Z}e^{-2\pi(y-(j+\zeta)/P)^2}
 =\sum_{k\in\mathbb Z}e^{-\pi k^2P^2/2}e^{2\pi i k(Py-\zeta)} .
\]
The first equality follows by integrating the standard Landau-gauge primitive field along \(x\): its Fourier modes are indexed by \(j\), have Gaussian envelope \(e^{-\pi(y-(j+\zeta)/P)^2}\), and their amplitudes have common modulus \(2^{1/4}\sqrt{\bar n/P}\). Equivalently, the LLL form factor at each normal harmonic \(kP\) contributes \(e^{-\pi k^2P^2/2}\), with overlaps given by powers of a single primitive translation eigenvalue. The second equality is one-dimensional Poisson summation. Integrating the Gaussian array against this periodic trace is equivalent to integrating one Gaussian over the line. The fence cost divided by \(\lambda\bar n\sqrt{2\pi}\,w\) is therefore \(\sum_{k\in\mathbb Z}q_P^{k^2}e^{-2\pi i k\zeta}\). The Jacobi triple product writes this as
\[
 \prod_{j\ge1}(1-q_P^{2j})\,[1+2q_P^{2j-1}\cos(2\pi\zeta)+q_P^{4j-2}].
\]
Every bracket is positive and strictly increases with \(\cos(2\pi\zeta)\). The minimum is attained at \(\zeta=1/2\bmod1\), halfway between guiding-center rows. This specifies a density registry independently of conventions for indexing individual vortex zeros.

For the unrestricted proof, a compatible triangular orientation must contain \((P,0)\). At normalized squared length 1, the integer form \(u^2+uv+v^2\) has exactly six unit solutions; at 3 it has exactly the six associates of \((1,1)\). For example \((2u+v)^2+3v^2=12\) in the latter case gives \(v=\pm1,\pm2\), with six vectors. Thus the chosen primitive tangential cell allows exactly its indicated triangular orientation as a lattice. Under (G) the zero-deficit set consists of its one-flux rays. Every transverse translation is attained when holonomies vary. The fixed-cell theorem gives \(\beta(v)-\Theta_\triangle\ge c_\Lambda d(v)^2\), where \(d\) is the distance in unit-cell-norm coordinates to the nearest projective minimizing ray in that holonomy, using the ordinary \(L^2(Q)\) norm for cell-unit vectors. The same positive \(c_\Lambda\) works over all holonomies by magnetic translation. The fence functional at \(v\) differs from its value at that ray by at most \(2\bar nY\|U_{w,Y}\|_\infty d(v)\), by Cauchy–Schwarz on the two unit vectors. Completing the square gives the explicit fixed-cell control
\[
 \lambda C_P-\frac{\lambda^2\,\bar n^2Y\|U_{w,Y}\|_\infty^2}{A_0c_\Lambda}
 \le \mathcal E_P(\lambda)\le\lambda C_P,
 \qquad C_P=\bar n\sqrt{2\pi}\,w\,\vartheta_4(q_P).
\]
The upper bound uses the optimally registered rigid crystal. This proves (2). At fixed registry, replace \(C_P\) by the rigid cost at the compatible \(\zeta\). The value of the derivative is independent of \(M\); the remainder is a fixed-cell estimate. In particular sending \(M\to\infty\) **after** taking the derivative gives the same coefficient. A fixed-\(\lambda\) limit with an arbitrarily large relaxation region requires additional estimates.

The product \(\vartheta_4(q)=\prod_{j\ge1}(1-q^{2j})(1-q^{2j-1})^2\) is strictly decreasing for \(0<q<1\). Since \(q_{\sqrt3\ell}=q_\ell^3\), orientation \(0^\circ\) has strictly lower optimized cost at first order for every \(w>0\). At fixed cells it keeps this ordering for all sufficiently small positive \(\lambda\). A wide fence suppresses the difference exponentially:
\[
 \frac{C_{30}-C_0}{\bar n\sqrt{2\pi}\,w}
      =\vartheta_4(q_\ell^3)-\vartheta_4(q_\ell)
      =2q_\ell-2q_\ell^3+O(q_\ell^4).
\]
The following dimensionless values use the exact alternating series. Retaining terms through \(j=3\) incurs error at most \(2q_\ell^{16}<6\cdot10^{-13}\). The first row is the zero-width limit of the **normalized** slope; the dimensional slope at fixed peak amplitude vanishes linearly in \(w\).

| \(w/\ell\) | \(C_0/(\bar n\sqrt{2\pi}w)\) | \(C_{30}/(\bar n\sqrt{2\pi}w)\) | difference |
|---:|---:|---:|---:|
| \(0^+\) | 0.675346 | 0.991333 | 0.315987 |
| \(1/4\) | 0.937063 | 0.999938 | 0.062875 |
| \(1/2\) | 0.999547 | 1.000000 | 0.000453 |

**Proved for every rigid orientation on the plane.** If the fence direction is parallel to a lattice period, let \(P\) denote its shortest positive tangential period. The normal reciprocal vectors are exactly the multiples of the normal vector of length \(P\), because the primitive-cell area is one. The calculation above gives the same formula (2). If there is no tangential lattice period, each nonconstant reciprocal Fourier mode has nonzero tangential frequency, so its infinite tangent average vanishes. Absolute Gaussian summability permits taking this limit term by term; the normalized cost is then exactly one for every registry. All primitive \(P\) are at least \(\ell\), so the absolute minimum among rigid orientations is attained only with a shortest lattice vector along the fence. The perfect directional selectivity assumes a line of infinite length. More concretely, averaging a mode \(e^{2\pi i k\cdot z}\) on a centered tangential segment of length \(T\) multiplies it by \(\operatorname{sinc}(\pi T k\cdot t)\), where \(t\) is the unit tangent and \(\operatorname{sinc}(x)=\sin(x)/x\) with value one at zero. The Gaussian normal profile additionally multiplies it by \(e^{-2\pi^2w^2(k\cdot n)^2}\), where \(n\) is the unit normal. These two elementary factors give the finite optical resolution directly for a rigid density image; the first zero for a nearly normal reciprocal vector of length \(|k|\) is at angular mismatch \(|\sin\Delta\alpha|=(T|k|)^{-1}\) when \(T|k|\ge1\).

**Scope of the control.** In a uniform LLL condensate with small optical amplitude, integrating the density image against the fence profile measures this first derivative of the energy. A wall high enough to evacuate the exterior can readjust the edge density by order one. There the above sign, optimal registry and derivative need their own variational test. The phrase “weak fence” in (2) refers to \(\lambda\downarrow0\) at fixed geometry and mean density.
