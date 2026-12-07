# Tangential Bloch stability at the optical wall

**Problem registered before computation.** Given the primitive-period optimized open-cylinder coefficients at both crystal orientations, test whether perturbations of longer tangential period lower the grand energy at fixed registry. Construct the finite-dimensional quadratic form for the coupled \(t,-t\) sidebands, check the self-conjugate endpoints \(0,1/2\), and compare against the original quartic energy on a commensurate supercell. Scan normal cutoffs and wave vectors for sharp and smooth walls. A negative eigenvalue is evidence for a descending trial direction in the stated class. A sampled nonnegative spectrum leaves the infinite-width and continuous-wave-vector questions open.

## Quadratic form for any subharmonic

**Status: proved for a specified background and finite normal perturbation cutoff.** Write \(P\) for the primitive period along the wall, \(y\) for normal position, and \(\zeta\) for the registry. The base orbitals have centers \((j+\zeta)/P\), \(j\in\mathbb Z\), and complex coefficients \(c_j\). With the choices \(B=2\pi,\ g=\bar n=1,\ \mu=\Theta_\triangle\), the orbitals are \(2^{1/4}P^{-1/2}e^{-2\pi i(j+\zeta)x/P}e^{-\pi(y-(j+\zeta)/P)^2}\). Put
\[
 h(d)=e^{-\pi d^2/(2P^2)},\quad Q_n=\sum_{j+k=n}h(j-k)c_jc_k,\quad
 W(Y)=\sqrt2\int_{\mathbb R}V(y)e^{-2\pi(y-Y)^2}\,dy .
\]
The quadratic potential and chemical-potential term per length is \(P^{-1}\sum_j(W((j+\zeta)/P)-\mu)|c_j|^2\), and the contact term is \((2P^2)^{-1}\sum_n|Q_n|^2\). Integrating the characters first imposes the sum-index conservation law. In the quartic integral, completing the square in \(y\) for each pair of orbitals with the same sum gives \(h(j-k)\) and the prefactor displayed. The bulk subtraction is independent of the coefficient variation. The infinite planar contact and quadratic sums are used only through their finite changes or derivatives around the asymptotic bulk.

Let \(0<t<1/2\). Use independent variations \(u_j\) at the centers \((j+t+\zeta)/P\) and \(v_l\) at \((l-t+\zeta)/P\), supported on finite lists \(I_+,I_-\). Rational \(t\) represents a supercell and the same convergent formula defines the Bloch family for real \(t\). For \(I=I_+\) at \(t\), or \(I=I_-\) at \(-t\), define
\[
 L(t)_{nj}=2h(2j+t-n)c_{n-j},\qquad
 A(t)_{ij}=\delta_{ij}\frac{W((j+t+\zeta)/P)-\mu}{P}
                    +\frac{[L(t)^*L(t)]_{ij}}{2P^2}.
\]
For a real perturbation amplitude \(s\), the energy change has vanishing coefficient of \(s\). Its coefficient of \(s^2\) is \(z^*H(t)z\) for \(z=(u,\bar v)\), where
\[
 H(t)=
 \begin{pmatrix} A(t)&D(t)\\D(t)^*&\overline{A(-t)}\end{pmatrix},\qquad
 D(t)_{jl}=P^{-2}\,Q_{j+l}\,h(j-l+2t).                                  \tag{1}
\]
Indeed the first variations of the pair sums have fractional parts \(t,-t\), distinct from the background's integer sum labels and from each other. Their squared norms give the two \(L^*L\) terms. The second variation in the integer channels adds \(2\sum_{j+l=n}h(j-l+2t)u_jv_l\) to the pair coefficient at order \(s^2\). Its interference with \(Q_n\) gives the off-diagonal block, including its conjugation and factor of two. Other quadratic pair channels cannot interfere with the background for \(0<t<1/2\). At \(t=1/4\) the two same-sign pair channels coincide with each other, but their interference first contributes to the energy at fourth order.

At \(t=0,1/2\) the two sidebands are identical after relabeling. Set \(v_l=u_l\) at 0 and \(v_l=u_{l-1}\) at \(1/2\), with corresponding index lists. The physical quadratic coefficient then equals \(z^*H(t)z/2\). After relabeling, \(H\) commutes with the antiunitary involution \((u,w)\mapsto(\bar w,\bar u)\); its fixed subspace has complexification the whole doubled space. Each real eigenvalue therefore occurs on the physical real subspace, as can be seen by taking the involution-real or involution-imaginary part of any eigenvector. The factor \(1/2\) also divides the doubled norm. At zero sideband the first variation vanishes only for a stationary base under the allowed variations. The cutoffs used below include some orbitals frozen by the base solver, so the \(t=0\) numbers there give curvatures without an assertion of stationarity in the enlarged space.

Numerically, \(J=\lceil P Y\rceil\), where \(Y\) is the reported normal cutoff, \(I_+=\{-J,\ldots,J-1\}\), \(I_-=\{-J+1,\ldots,J\}\) for \(0<t\le1/2\); both equal \(\{-J,\ldots,J\}\) at zero. This is the same physical cutoff \(|j\pm t|\le J\). We tabulate the least eigenvalues \(P\lambda_i(H)\), which are the quadratic energy coefficients divided by the perturbation's mass per tangential length. The second derivative has an additional factor of two. The fixed bulk tail, asymptotic holonomy, and registry are held fixed. Distinct harmonics need the full doubled block even for a primitive background with real and imaginary coefficients alternating by row.

## Control between sampled wave vectors

**Analytic interpolation bound, proved.** Put \(a=\pi/(2P^2)\), \(S=1+2P\), \(m_1=2\sqrt{a/e}\), \(m_2=(2+8/e)a\), \(C_c=\sup_j |c_j|\), \(L_0=2C_c S\), and \(Q_0=C_c^2S\). A bound for the operator norm of the second derivative of \(P H(t)\) on the open interval is
\[
 M_2=\frac{8\pi\mu}{P^2}
      +\frac{L_0^2(m_2+m_1^2)+4Q_0 S m_2}{P}.                           \tag{2}
\]
Indeed \(|h^{(i)}(x)|\le m_i e^{-a x^2/2}\) for \(i=0,1,2\), with \(m_0=1\), by differentiating the Gaussian and maximizing \(r e^{-a r^2/2}\) or \(r^2 e^{-a r^2/2}\). The sum of the majorant on any translate of the unit lattice is at most \(1+\int_{\mathbb R}e^{-a x^2/2}\,dx=S\). One proof of this last estimate integrates the number of lattice points in each superlevel interval, bounded by its length plus one. Schur's test bounds each derivative \(\|L^{(i)}\|\le L_0 m_i\), since both row and column sums run over lattice subsets, and \(|Q_n|\le Q_0\). The product derivative for \(L^*L\) and the two derivatives of \(h(j-l+2t)\) give the second term of (2). For \(\gamma(y)=\sqrt2 e^{-2\pi y^2}\), \(\|\gamma''\|_1\le8\pi\) by its Gaussian second moment. Thus \(|W''|\le8\pi\mu\) since \(|V-\mu|\le\mu\), which completes (2). The larger endpoint matrix at zero gives a lower bound on the smallest eigenvalue of its restriction to the lists at \(t=0^+\).

For an interval \([u,v]\) of length \(h_0\), applying the scalar interpolation error bound to each unit vector's quadratic form gives
\[
 \min_{u\le t\le v}\lambda_{\min}(P H(t))
 \ge \min\{\lambda_{\min}(P H(u)),\lambda_{\min}(P H(v))\}-M_2 h_0^2/8 .
                                                                            \tag{3}
\]
The adaptive calculation bisects unresolved intervals. It deducts \(10^{-10}\) from the right of (3) for floating-point endpoint computations. This deduction is a numerical safeguard. No verified backward-error bound for the eigensolver or outward rounding of its eigenvalues is used.

For the sharp wall the projected potential is \(W(Y)=\mu\,{\rm erfc}(\sqrt{2\pi}Y)\). For logistic walls of width \(w\ge0.2\), the Hessian uses an independent real-space trapezoid with step \(0.04\) and \(|y|\le3.52\). The analytic quadrature error, before roundoff, is bounded uniformly in \(Y\): on each line \(\operatorname{Im}y=\pm1/4\), \(\operatorname{Re}e^{(Y+y)/w}\ge0\), so \(|V(Y+y)|\le2\mu\). Shifting the Fourier transform of \(V(Y+\cdot)\gamma\) to these lines and using Poisson summation bounds the trapezoid alias by \(4\mu e^{2\pi/16}/(\exp(2\pi(1/4)/0.04)-1)<10^{-15}\). The omitted real Gaussian tails are smaller than \(10^{-32}\). The overlap sums in (1) are truncated after a Gaussian exponent of magnitude at least 78, with two additional index units. These cutoffs are separate from the finite support allowed to perturb.

## Optimized optical-wall backgrounds

**Status: numerical evidence.** Ten primitive backgrounds have normal optimization width 14, \(P=\ell\) at \(0^\circ\) and \(P=\sqrt3\,\ell\) at \(30^\circ\), where \(\ell=\sqrt{2/\sqrt3}\). The smooth potential is \(V(y)=2\mu/(1+e^{y/w})\) and \(w=0\) denotes the height-\(2\mu\) step. Each stored coefficient vector includes a fixed triangular tail at the interior and a vacuum tail outside. The finite optimizer's projected gradient infinity norms ranged from \(1.50\,10^{-8}\) to \(1.11\,10^{-7}\).

At matched normal width \(Y=14\), the full interval \(0\le t\le1/2\) passed the numerical test (3) for every stored background. There were 3,901 adaptive endpoint evaluations across the ten cases. At \(Y=7,14,22\), 69 Bloch fractions per case (65 uniform points and \(0.001,0.0025,0.005,0.01\)) gave 2,070 matrices. All their eigenvalue minima were positive. The table lists the smallest inferred interval lower bound for \(Y=14\) after the numerical safeguard, the minimum among strictly positive sampled \(t\) at \(Y=22\), and the period-doubling curvature \(P\lambda_{\min}(H(1/2))\) at \(Y=22\).

| Wall width | Angle | Interval lower, \(Y=14\) | Sample minimum, \(t>0,\ Y=22\) | Period doubling, \(Y=22\) |
|---:|---:|---:|---:|---:|
| 0 | 0° | \(3.81\,10^{-8}\) | \(3.60\,10^{-7}\) | 0.06697 |
| 0 | 30° | \(4.99\,10^{-9}\) | \(1.22\,10^{-7}\) | 0.01596 |
| 0.2 | 0° | \(2.45\,10^{-8}\) | \(2.41\,10^{-7}\) | 0.06585 |
| 0.2 | 30° | \(3.96\,10^{-8}\) | \(2.38\,10^{-7}\) | 0.01573 |
| 0.5 | 0° | \(7.33\,10^{-9}\) | \(1.68\,10^{-7}\) | 0.05389 |
| 0.5 | 30° | \(1.09\,10^{-8}\) | \(1.91\,10^{-7}\) | 0.01507 |
| 1 | 0° | \(1.57\,10^{-8}\) | \(1.63\,10^{-7}\) | 0.04921 |
| 1 | 30° | \(1.28\,10^{-8}\) | \(1.91\,10^{-7}\) | 0.01482 |
| 1.5 | 0° | \(1.35\,10^{-8}\) | \(2.93\,10^{-7}\) | 0.04158 |
| 1.5 | 30° | \(1.43\,10^{-8}\) | \(4.29\,10^{-7}\) | 0.01333 |

At \(Y=22\), the smallest eigenvalue over the full mesh was \(2.56\,10^{-8}\), at \(t=0\) for the sharp \(30^\circ\) wall. At this cutoff only 16–31% of the norm of the softest zero-sideband eigenvectors lies within two normal length units of the wall, depending on the background. The softest curvatures decrease with increasing normal width. In particular, the table gives no positive uniform gap as the allowed variation extends arbitrarily far into the interior. Positive curvature in these directions does not establish global optimality among reconstructed walls.

**Cross-check and reproduction.** For each input an independent random direction in each of the sectors \(t=0,1/4,1/2\) was embedded into a length-\(4P\) cylinder with coefficients multiplied by 2. A symmetric five-point second difference of the original quartic energy divided by 2 agreed with (1) to at most \(2.12\,10^{-12}\) over the 30 tests. The difference formula is exact for quartic polynomials in exact arithmetic. The \(w>0\) cases also compared two evaluations of the projected wall potential. The single-thread NERSC run took 10.51 seconds of computation; it used Python 3.12.9, NumPy 2.3.2 and SciPy 1.17.1. Coefficient hashes, eigenvalues, eigenvector diagnostics, interval counts and versions are in [wall-bloch.json](wall-bloch.json). The command is

~~~text
python wall-bloch.py --intervals 64 --base-width 14 --widths 7 14 22 --continuous-widths 14
~~~

Run [wall-bloch.py](wall-bloch.py) in the folder containing the inputs. Limit BLAS to one thread when using a shared login node.

## Negative long-wave directions at the artificial bulk join

**Status: numerical evidence.** Increasing the *perturbation* width to 35 and 50, while keeping the base coefficients frozen beyond 14, changes the answer for the sharp \(30^\circ\) termination. Among 21 sidebands per case, this background had negative curvature at both widths, including the strictly positive fractions \(0.001,0.0025,0.005,0.01\). For \(Y=50\), the \(1/32\) harmonic also had negative curvature \(-1.63\,10^{-7}\). The eigenvectors had mean normal positions roughly 15–18, close to the artificial join to the fixed bulk. For the \(1/32\) mode, only \(0.062\%\) of its norm lay in \(|y|<2\). The other nine backgrounds had positive sampled minima at both extended cutoffs. The [expanded-width data](wall-bloch-deep.json) include the individual eigenvectors' norm weights and centroids.

To distinguish finite residuals from truncation error, re-solve the sharp \(30^\circ\) primitive fields in the invariant reflection subspace \(c_j=b_j r_j\) with \(r_j\in\mathbb R\), \(b_j=1\) for even \(j\), \(b_j=i\) for odd \(j\). Invariance follows because the energy is unchanged by \(c_j\mapsto(-1)^j\bar c_j\), the fixed space of this involution is the stated subspace, and the bulk and vacuum coefficients belong to it. Newton's method solves the amplitude and registry stationarity equations, followed by a check of **all** real and imaginary coefficient derivatives as well as the registry derivative. No assertion of global optimality follows from that stationarity test. The depth-14 input produces a depth-14 root which continues to depths 22, 30 and 38. At each depth all free derivatives are below \(9\,10^{-16}\). For each recovered background, test \(t=0,.001,.0025,.005,.01,.02,.03125,.05,.5\).

| Background width | Grand energy per length | Minimum curvature at \(Y=35\) | At \(Y=50\) | At \(Y=72\) |
|---:|---:|---:|---:|---:|
| 14 | 0.082373028131183 | \(-8.96\,10^{-7}\) | \(-9.46\,10^{-7}\) | \(-9.48\,10^{-7}\) |
| 22 | 0.082373026155838 | \(1.97\,10^{-8}\) | \(1.70\,10^{-9}\) | \(-3.81\,10^{-9}\) |
| 30 | 0.082373026155459 | \(2.09\,10^{-8}\) | \(5.27\,10^{-9}\) | \(1.30\,10^{-9}\) |
| 38 | 0.082373026155460 | \(2.09\,10^{-8}\) | \(5.26\,10^{-9}\) | \(1.27\,10^{-9}\) |

All nonzero tested fractions at background width 22 were positive even at \(Y=72\); its remaining negative sample occurred at \(t=0\). The small depth-14 negative sidebands persist after reducing the primitive gradient to roundoff, then disappear on the tested grid when the base is allowed to relax farther into the bulk. The underlying line-energy shift from changing the primitive optimization width from 14 to 30 is \(1.98\,10^{-9}\). Thus testing a deeper *perturbation* and computing a deeper *background* give separate information. For a semi-infinite crystal the bulk acoustic branch itself has arbitrarily small curvature. The finite matrices above cannot exclude further long-wave or remote-interior effects, and the orientation comparison remains a comparison of trial branches.

For the longer-period descending directions at background depth 14 there is also a finite-amplitude test. For \(t=1/32\) or \(1/100\), momentum conservation eliminates the linear and cubic terms. The excess energy along a normalized eigenvector is exactly \(a s^2+b s^4\) in exact arithmetic, with \(a=z^*Hz\), while \(b>0\) is the sum of the squared second-order pair norms at total Bloch frequencies \(0,\pm2t\), divided by \(2P^2\). The frequency-zero pair of opposite sidebands has an additional factor of two before squaring. The optimizing squared amplitude is \(-a/(2b)\) and its descent is \(-a^2/(4b)\). This formula evaluates the tiny change without subtraction of two nearly identical line energies. The individual trials, four refined coefficient lists and measured full gradients are in [wall-bloch-refinement.json](wall-bloch-refinement.json).

At \(Y=72\) the resulting energy changes for the depth-14 stationary coefficients were \(-2.40\,10^{-13}\) at period \(32P\) and \(-4.97\,10^{-12}\) at period \(100P\). These shallow descents are much smaller than the finite-amplitude period-\(4P\) reconstruction reported in the wall study.

~~~text
python wall-bloch.py --output wall-bloch-deep.json --intervals 16 --base-width 14 --widths 35 50
python wall-bloch.py --output wall-bloch-refinement.json --refine-sharp-30
~~~
