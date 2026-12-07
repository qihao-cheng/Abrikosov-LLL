# Rotating BEC: a microscopic LLL strip at an optical wall

**Question and acceptance criterion.** At fixed bulk density and contact coupling, compare optimized excess grand energies per unit edge length of triangular states at zero and thirty degrees to a repulsive optical wall. Check normal width, smoothness, registry and possible tangential reconstruction; distinguish finite-period admissible upper bounds from the unrestricted surface tension. Report complex coefficients, outer vortex positions and the convention subtracting the bulk contribution. The model keeps the LLL projection and permits a crystalline interior.

## The half-cylinder and the energy

One unit of area contains one circulation quantum. Write \(\ell=(2/\sqrt3)^{1/2}\) and let \(\Theta=1.15959526696\ldots\) denote the triangular Abrikosov ratio. Take length in units of the square root of the vortex area, bulk areal particle density and contact coupling equal to one, and \(\mu=\Theta\). The wall lies along \(x\), with guiding centres \(y_j=(j+M\zeta)/T\), \(j\in\mathbb Z\). The primitive tangential period \(P\) is \(\ell\) or \(\sqrt3\,\ell\). In both cases \((P,0),(P/2,1/P)\) span the unit-area triangular lattice. For \(P=\ell\) the wall is parallel to a nearest-neighbour line; for \(P=\sqrt3\,\ell\) it makes \(30^\circ\) with the nearest such line. Set \(T=MP\), with a positive integer \(M\); \(\zeta\in[0,1]\) shifts the crystal normally by \(\zeta/P\). Use
\[
 u(x,y)=\frac{2^{1/4}}{\sqrt T}\sum_{j\in\mathbb Z}c_j
       e^{-2\pi i y_j x}e^{-\pi(y-y_j)^2},\quad
 V_w(y)=\frac{2\mu}{1+e^{y/w}},\quad
 F_w=\tfrac12|u|^4+(V_w-\mu)|u|^2 .
\]
At \(w=0\) use the finite step \(2\mu\,\mathbf1_{y<0}\). This repulsive optical step permits an evanescent exterior. With \(b_r=\exp(i\pi r^2/2)\), the bulk coefficients are \(d_{Mr}=\sqrt M\,b_r\) and \(d_j=0\) otherwise. For \(J=M\lceil HP\rceil\) fix \(c_j=0\) for \(j<-J\) and \(c_j=d_j\) for \(j>J\). The \(2J+1\) interior complex coefficients vary freely. Here \(H\) is the half-width of the relaxation region in guiding-centre coordinates. Fields have Gaussian tails on both sides of that region.

The Gibbs dividing line is \(y=0\). Let \(\langle f\rangle_x=T^{-1}\int_0^T f(x,y)dx\) and \(e_b=-\Theta/2\). The surface excess is the limit of
\[
 P\int_Y^{Y+1/P}\left\{\int_{-\infty}^{s}
     \langle F_w\rangle_x\,dy-e_b s\right\}ds\qquad (Y\longrightarrow\infty).
\]
The fixed deep crystal has periodic line-averaged bulk grand density, of mean \(e_b\) and period \(1/P\). Hence this prescription equals the Abel limit with weight \(e^{-\eta y_+}\), \(\eta\downarrow0\), applied to \(\langle F_w\rangle_x-e_b\mathbf1_{y>0}\). Indeed, the difference from a periodic zero-mean function on the positive tail is integrable. A bounded primitive of the periodic part contributes its mean in both prescriptions.

For implementation put \(\widehat V_j=\sqrt2\int e^{-2\pi(y-y_j)^2}V_w(y)dy\),
\[
 Q_n(c)=\sum_j c_jc_{n-j}e^{-\pi(2j-n)^2/(2T^2)},\qquad
 q_r=Q_r(b)\ \text{computed at }T=P,\quad r=0,1 .
\]
Orthogonality in \(x\) diagonalizes the quadratic term. In \(u^2\) it groups pairs at total index \(n\); the squared Gaussian centred at \((n+2M\zeta)/(2T)\) integrates to \(1/2\). Thus the integrated coefficients per unit length are \(1/T\) and \(1/(2T^2)\), respectively, for the mass and quartic energy. The bulk has \((|q_0|^2+|q_1|^2)/P=\Theta\) by integration over a primitive cell. The numerical functional is the following convergent difference:
\[
\begin{split}
\sigma(c,\zeta)={}&T^{-1}\sum_j
 \{\widehat V_j|c_j|^2-\mu(|c_j|^2-\mathbf1_{j\ge0}|d_j|^2)\}\\
&+(2T^2)^{-1}\sum_n\{|Q_n(c)|^2-\mathbf1_{n\ge0}|Q_n(d)|^2\}
 -\frac{\mu}{P}(\tfrac12-\zeta)
 +\frac1{2P^2}\sum_{r=0}^1|q_r|^2(\tfrac12-\zeta-r/2).
\end{split}
\]
For the last two terms, the Abel sum over centres \((k+\zeta+r/2)/P\), \(k\ge0\), minus \(P/\eta\) tends to \(1/2-\zeta-r/2\). Gaussian smearing changes the full-line exponential transform by \(1+O(\eta^2)\); using \(e^{-\eta y_+}\) in the Gaussian tails crossing zero changes the sum by \(O(\eta)\), by summability of their negative first moments. This gives the displayed subtraction including its registry dependence. A cutoff that ignores the pair-centre offset can produce a spurious orientation energy.

## Wall anisotropy and vortex positions — numerical evidence

The table gives the lowest attained energy in the primitive cell at \(H=14\). The last column is the normal position of the first root on each branch whose line-averaged particle density exceeds \(0.1\), in order \(0^\circ,30^\circ\). Its density criterion is an explicit reporting convention. All roots detected from \(y=-1.5\) to \(4.5\), including weak-density roots, are in the data file.

| \(w\) | \(\sigma_{0}\) | \(\sigma_{30}\) | \(\sigma_{30}-\sigma_0\) | first resolved \(y\) |
|---:|---:|---:|---:|---:|
| 0 | 0.051959794 | 0.082373028 | 0.030413234 | 0.989, 0.907 |
| 0.2 | 0.219538146 | 0.242064382 | 0.022526237 | 1.126, 0.985 |
| 0.5 | 0.577887528 | 0.584946941 | 0.007059413 | 1.231, 0.188 |
| 1 | 1.159434665 | 1.161230784 | 0.001796119 | 1.230, 0.287 |
| 1.5 | 1.739353662 | 1.740149117 | 0.000795455 | 1.225, 1.057 |

At \(30^\circ,w=1.5\), a vortex at \(y=0.334\) has row-averaged density \(0.090\); its disappearance from the thresholded column is due to loss of contrast. At \(30^\circ,w=0.5\) the first two resolved rows lie at \(0.188,1.025\); at \(0^\circ\) they lie at \(1.231,2.188\). For the sharp step, both line-averaged wall densities equal \(0.25\) to numerical accuracy. Translation of the optimized registry gives the mechanical identity \(-\int V_w'\langle |u|^2\rangle_x=\Theta/2\), whence the contact value for a step of height \(2\mu\). At \(w>0\) the same force samples a weighted average in the edge layer.

The largest shift in primitive energy from \(H=10\) to 14 among these ten cases is \(7.23\,10^{-7}\). At \(H=6,w=1.5,30^\circ\), the best branch sits at registry endpoint 1; at the larger widths it moves to the interior. At all five \(w\) and all three widths the \(2P\) search reproduced the primitive energy within \(2\,10^{-14}\). The \(3P,4P\) searches at \(H=10,w=0,0.5,1.5\) gave the same precision. Exact embedding of primitive trials into each larger cell is built into \(J\). The coefficients and zeros are trial configurations: larger periods, competing finite-amplitude minima and terminations away from these two angles can affect the unrestricted answer. The energy ranking is the ranking of the attained branches and does not bound the difference of the two unknown global infima.

Restoring bulk areal density \(\bar n\), coupling \(g\), and physical vortex area \(A_v\), the table's unit of line energy is \(g\bar n^2\sqrt{A_v}\); \(w,H,y\) are in units \(\sqrt{A_v}\). The physical wall height in the table is \(2g\bar n\Theta\). For a finite angle-controlled BEC sample the sign and scale refer to this wall shape and ensemble. Values at other barrier heights require a new minimization.

## Reconstruction of the outer row — numerical evidence

**A finite-amplitude test changes the sharp-wall answer.** The \(30^\circ\) period \(4P_{30}\) accommodates seven periods of a near-\(0^\circ\) termination, with relative tangential strain \(4\sqrt3/7-1=-0.01026\ldots\). We initialized near-wall coefficients on every seventh guiding-centre row, with the optimally terminated \(0^\circ\) profile, and interpolated back to the exact \(30^\circ\) crystal at depths from \(1.1\) to \(7\). Three further seeds supplied complex noise of amplitude \(0.65,1.35,2.15\) near the wall. The reverse test used \(7P_0\) in a \(0^\circ\) crystal with four near-\(30^\circ\) periods in the trial layer.

At the sharp wall \(H=14\), several interfaces and a strong random seed converged to an energy near \(0.0803613\) on the \(30^\circ\) branch, **lower than the primitive value \(0.0823730\)**. The best recovered profile has \(72.15\%\) of coefficient mass on previously absent indices \(j\not\equiv0\bmod4\), restricting the count to guiding centres \(-1\le y_j\le4\). In a single period \(4P_{30}\) its first visible row contains seven vortices at \(y=0.980\) to \(1.026\), with line-averaged densities \(0.674\) to \(0.680\). The primitive branch has four roots at \(0.907\) and four at \(1.210\) in that interval of tangential length. The independent physical comparison is the row of seven vortices: exact percentages of coefficient mass depend on the orbital basis and row labelling. The reconstructed sharp-wall contact density is \(0.250000014\). At \(w=0.2,0.5\), and for \(0^\circ\) at all three tested widths \(w=0,0.2,0.5\), these seeds yielded the previous lowest attained energy.

Consequently the **best tested sharp-wall \(30^\circ-0^\circ\) excess is \(0.02840150\)** at \(H=14\). Independent depth continuation to \(H=22\) gives \(0.0803611963\) for the reconstructed \(30^\circ\) energy. Its gain over the primitive \(30^\circ\) branch is \(0.00201183\). The short-period multistart scan alone missed the lower branch.

Following both \(30^\circ\) branches continuously on softening the wall yields

| \(H\) | \(\sigma_{\rm rec}-\sigma_{\rm prim}\) at \(w=.09\) | at \(w=.10\) | branch crossing \(w\) |
|---:|---:|---:|---:|
| 14 | \(-0.0002617372\) | \(+0.0001512607\) | 0.0964514 |
| 22 | \(-0.0002619160\) | \(+0.0001510822\) | 0.0964557 |

Both continuations stayed distinct at the crossing (the normalized off-primitive coefficient weight on the reconstructed branch is about \(0.725\)). A wall softened beyond this point favors the primitive profile among these two states. These data locate a branch exchange; a third state could be lower than both. Allowing free registry was important. Translating \(\zeta\) through an integer \(s\) is accompanied by changing coefficients to \(e^{i\pi(sj/M-s^2/2)}c_{j-sM}\); this restores the original deep crystal up to an overall phase and tangential translation. We reoptimized the canonical representative after this operation and required the absolute registry derivative to be below \(10^{-5}\). Holding a branch against a registry endpoint produced a spurious crossing near \(0.084\) with a nonzero normal reaction force.

Direct spatial integration at \(w=0,0.09,0.10\) and the crossing, for both states at both depths, agreed with the orbital energies within \(3.4\,10^{-12}\) and with the normal pressure within \(9.0\,10^{-8}\). The independent wall-work integrals at the crossing give \(d(\sigma_{\rm rec}-\sigma_{\rm prim})/dw=0.0419034\) at \(H=14\) and \(0.0419051\) at \(H=22\). Thus the two branches have measurably different slopes even where their line energies agree. The corresponding difference of normal-force centroids is about \(0.00697\) in the chosen length units, by the work relation in [wall-work.md](wall-work.md). [Full real-space checks](wall-crossing-check.json).

The [finite-amplitude challenge](wall-challenge.json), [width-14 continuation](wall-crossing.json) and [width-22 continuation](wall-crossing-depth22.json) retain the complex orbitals. For the independent sideband curvature calculation, see [wall-bloch.md](wall-bloch.md). Access to deeper modes can reveal a cutoff-induced small negative curvature of a shallow approximate background; the finite-band linear tests do not exclude finite-amplitude reconstruction.

## Reproduction

The two commands below give the 72 configurations saved as [wall-data.json](wall-data.json); use a fresh output path for a fresh calculation. Set OPENBLAS_NUM_THREADS, OMP_NUM_THREADS and MKL_NUM_THREADS to 1. The original run used a NERSC login node and no batch allocation. The JSON records versions, elapsed time, command arguments, all seeds through the script, per-start energies and convergence codes. Sixty of the 496 starts reached the iteration limit or another solver stopping failure; the largest infinity norm of the projected gradient of a selected solution is \(1.11\,10^{-7}\). Numerical optimization supplies upper trial values subject to floating-point quadrature and truncation, without a rigorous error certificate.

~~~sh
python -u wall-solver.py --output wall-data.json
python -u wall-solver.py --walls 0 .5 1.5 --widths 10 --periods 3 4 --output wall-data.json
python -u wall-challenge.py --baseline wall-data.json --output wall-challenge.json
python -u wall-crossing.py
python -u wall-crossing.py --width 22 --output wall-crossing-depth22.json
python wall-crossing-check.py
~~~

The script sums pair weights through \(e^{-62}\), uses the exact error-function expectation at \(w=0\), and evaluates the coefficient and registry gradients analytically. For \(w\ge0.16\) it computes wall expectations using 112-point Gauss–Hermite quadrature. For \(0<w<0.16\), let \(t\) have unit logistic density \(e^{-t}/(1+e^{-t})^2\); integrate \(\mu\,\operatorname{erfc}(\sqrt{2\pi}(y-wt))\) against this density by 192-point Gauss–Legendre quadrature on \([-42,42]\). This version resolves the narrow optical-wall transition even as \(w\downarrow0\). Both use cubic interpolation on a mesh of spacing 0.005. An independent directional finite difference at \(P=\sqrt3\ell,M=2,H=3,w=0.2\) gave \(-0.93703060744\) against \(-0.93703060771\). The root finder expands the LLL section about a local normal coordinate, computes roots of the resulting Laurent polynomial, merges periodic copies, then checks the amplitude residual. Its visibility label uses line-averaged density at the root. Tangential coordinates may all be translated by a common amount.

The slow-wall coefficient and proof for a growing relaxation band are in [wall-slow-limit.md](wall-slow-limit.md). The independent real-space reconstruction, registry-force check and density work formula are in [wall-work.md](wall-work.md).
