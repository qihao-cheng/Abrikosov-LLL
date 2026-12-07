# Local crystallization from two density recurrences

**Problem registration.** For arbitrary pure torus states in the lowest Landau level, does a vanishing Abrikosov deficit force almost every fixed disk to admit a buffered matching to a triangular zero lattice whose position and orientation may depend on the disk? Determine what follows from an intensity image or from its diffraction, without selecting a coefficient row. The proposed output is a real-space sufficient criterion, the unconditional consequences of the manuscript's radial bounds, and the remaining implication needed to dispense with extra image data.

**Success and failure criteria.** A sufficient criterion must use observations independent of the zero matching, apply uniformly in flux, cell shape and holonomy, and handle dark regions. A solution of the unrestricted question must obtain this criterion or the matching from the deficit alone. An angular and a radial spectral restriction have different content. Evidence for only the latter leaves the unrestricted problem open.

## A perimeter bound for vortex counts on arbitrary cells

**Status: conditional proof, assuming the quantitative Gaussian certificate (G) of the manuscript.** Let \(Q\) be a magnetic period cell of integer area \(N\) for any nonzero pure lowest-Landau-level (LLL) section. Write its lift as \(U(z)=e^{-\pi|z|^2/2}F(z)\), where \(F\) is entire, and normalize \(\rho=|U|^2\) by \(\langle\rho\rangle_Q=1\), with \(\langle V\rangle_Q=N^{-1}\int_Q V\). Put \(\beta=\langle\rho^2\rangle_Q\), \(\delta=\beta-\Theta_\triangle\), and count zeros with multiplicity in the plane. Set \(\ell=(2/\sqrt3)^{1/2}\), \(a_1=\ell(1,0)\), \(a_2=\ell(1/2,\sqrt3/2)\), \(A=\mathbb Za_1+\mathbb Za_2\) and \(\Theta_\triangle=\sum_{a\in A}e^{-\pi|a|^2}\). Write \(\mathbb P_Q\) for uniform area probability of the center \(x\) modulo the periods.

**Theorem 1.** There are constants \(K,C<\infty\) independent of \(R,N,Q\), holonomy and state such that, for every \(R\ge1\),
\[
 \mathbb P_Q\!\left\{\left|\#(Z(U)\cap B_R(x))-\pi R^2\right|>K(R+1)\right\}
 \le \min\{1,C(R+1)\delta\}.                                             \tag{1}
\]
In particular, for a fixed sufficiently large absolute radius \(R_*\), the area fraction of empty disks of radius \(R_*\) is \(O(\delta)\), as is that for every larger radius by inclusion. The constants in (1) are existence constants. The exponent of \(\delta\) in this upper bound has not been optimized.

**Step 1. A measured intensity with an explicit variance bound.** Fix \(0<b<\ell\), write \(\sigma=b^2/\ell^2\), and use Fourier characters \(e^{2\pi i k\cdot x}\). For any Schwartz kernel \(\eta\) with \(\widehat\eta(0)=1\), \(|\widehat\eta|\le1\) and \({\rm supp}\widehat\eta\subset\overline B_b\), put \(\eta_t(x)=t^{-2}\eta(x/t)\). For all \(t\ge1\),
\[
 \left\langle|\eta_t*\rho-1|^2\right\rangle_Q
 \le \frac{e^{\pi h\sigma}}{a_0(1-\sigma)^2}\,\delta=:C_b\delta.          \tag{2}
\]
Here \(h=17/50\) and \(a_0\) is the lower-margin constant in (G). To see this, let \(q(k)=|\langle v,T_{Jk}v\rangle_Q|^2\) for \(v=U/\sqrt N\), the quarter-turn \(J\) and the magnetic translation \(T\) of the manuscript. Its form factor gives \(|\rho_k|^2=e^{-\pi|k|^2}q(k)\), where \(\rho_k=\langle\rho(x)e^{-2\pi i k\cdot x}\rangle_Q\) for \(k\) in the reciprocal lattice. In the nonnegative two-slack identity for \(\delta\), the direct slack for \(0<|k|\le b\) is at least \(a_0e^{-\pi h\sigma}(1-\sigma)^2q(k)\), since the first positive interpolation node is 1 and \(s(k)=|k|^2/\ell^2\le\sigma\). Parseval, \(\rho_0=1\), and \(|\widehat\eta(tk)|\le1\) prove (2). This uses only the direct margin and positivity of the dual slack. Hence radial interpolation (I) is unnecessary for (1).

**Step 2. Local control of the logarithm.** From now on take \(b=\ell/2\). Choose a real, nonnegative, nonzero smooth bump \(\phi\) supported in \(B_{b/2}\), and fix \(\eta=|\check\phi|^2/\|\check\phi\|_2^2\). It is Schwartz, nonnegative, positive on a neighborhood of zero, integrates to 1 and satisfies the hypotheses of (2). Let \(w(y)=(1+|y|)^{-3}\). For a lifted density define
\[
 S=\eta*\rho,\qquad D(x)=\int_{\mathbb R^2} w(y)\,|S(x+y)-1|^2\,dy .
\]
Translation invariance of area and Tonelli give \(\langle D\rangle_Q\le\|w\|_1C_b\delta\).

There are absolute \(d_0>0\) and \(K_0<\infty\), for the kernel fixed above, such that
\[
                 D(x)\le d_0\quad\Longrightarrow\quad
                 \int_{B_1(x)}|\log\rho|\le K_0 .                         \tag{3}
\]
Here is a compactness proof that also justifies the use of a kernel with spatial tails. If (3) failed for every choice, translate magnetically to \(x=0\) and take fields indexed by \(n\) with \(D_n(0)\le1/n\) and logarithm norm greater than \(n\). For every \(y\), positivity of \(\eta\) gives
\[
 c_\eta\int_{B_1(y)}\rho_n\le\int_{B_2(y)}S_n,\qquad
 c_\eta=\int_{B_1}\eta>0.
\]
Indeed the disk \(B_2(y)\) contains \(B_1(t)\) for each \(t\in B_1(y)\). Weighted Cauchy–Schwarz bounds the right-hand side by \(C[1+(1+|y|)^{3/2}]\). The estimate is global with a uniform constant. On every compact disk it yields uniform sup bounds for \(F_n\) on a slightly smaller disk by the holomorphic mean-value inequality after multiplication by the bounded Gaussian weight there. Montel's theorem and a diagonal subsequence give locally uniform \(F_n\to F\), hence \(\rho_n\to\rho\) locally uniformly. Covering unit squares by a bounded number of unit disks and summing the Schwartz tails of \(\eta\) against the polynomial mass bound above shows that \(\eta*\rho_n\to\eta*\rho\) locally uniformly. Since \(D_n(0)\to0\), the limit satisfies \(\eta*\rho=1\) everywhere. Thus \(F\) is not identically zero.

For completeness, locally uniform convergence of entire functions to such an \(F\) implies \(\log|F_n|\to\log|F|\) in \(L^1(B_1)\). Choose a circle strictly outside the unit disk free of zeros of \(F\); small disjoint disks around the finitely many enclosed zeros match all the nearby zeros with multiplicities by Rouché's theorem. After factoring these zeros as monic polynomials, the remaining factors converge locally uniformly there to a nonvanishing function (apply the maximum principle to the difference of the quotients on the outer circle). Their logarithmic moduli converge uniformly on \(\overline B_1\). Each removed logarithm converges in \(L^1(B_1)\) by translation continuity of the locally integrable function \(\log|z|\) on a fixed larger disk. Adding the Gaussian logarithm proves the assertion for \(\log\rho_n\) and contradicts the diverging norms. This proves (3).

**Step 3. Count the vortices.** In distributions on the plane,
\[
                  \Delta\log\rho=4\pi\left(\sum_{z\in Z(U)}\delta_z-d^2x\right).
\]
For \(R\ge2\), choose radial smooth cutoffs \(0\le\chi_-\le{\bf1}_{B_R}\le\chi_+\le1\), with \(\chi_-=1\) on \(B_{R-1}\), \(\chi_+=0\) outside \(B_{R+1}\). Translating a fixed smooth step along the radial variable gives \(\|\Delta\chi_\pm\|_\infty\le C\), support of their Laplacians in \(R-1\le|y|\le R+1\), and \(|\int\chi_\pm-\pi R^2|\le C(R+1)\). Cover that annulus by \(M\le C(R+1)\) unit disks centered at \(y_j\), for example from a fixed square mesh of spacing \(1/2\). When \(D(x+y_j)\le d_0\) at every center, (3) bounds \(\int_{x+{\rm supp}(\Delta\chi_\pm)}|\log\rho|\le M K_0\). Testing the distributional identity and sandwiching the integer count between the two smooth counts gives the discrepancy bound in (1). Each exceptional covering center has probability at most \(\|w\|_1 C_b\delta/d_0\) by Markov's inequality. Their union proves (1). For \(1\le R<2\) the same upper cutoff has a uniformly bounded Laplacian; zero is a sufficient lower counting bound after increasing \(K\). The disk and its cover are in the plane, even when they wrap around the torus. For the hole consequence choose \(R_*\) with \(\pi R_*^2>K(R_*+1)\).

## Two repeats of the measured density

**Status: proved under the stated observable-data assumption.** Theorem 2 uses neither upstream manuscript nor (G) or (I). The condition \(\beta\to\Theta_\triangle\) can be checked as two moments of the same image. All conditional conclusions about the sharp value as an infimum retain the manuscript's separate dependencies.

For a fixed observation radius \(r>0\), define
\[
 P_r(\rho;x)=\min_{O\in SO(2)}
 \sum_{j=1}^2\frac1{\pi r^2}\int_{B_r}
              |\rho(x+y+Oa_j)-\rho(x+y)|\,dy,\qquad
 H_r(\rho)=\langle\min(1,P_r(\rho;x))\rangle_Q .                         \tag{4}
\]
Only intensities in \(B_{r+\ell}(x)\) are used. The two shifts have a common orientation in each test. The minimum exists by compactness and is continuous in the input intensity in the topology of local uniform convergence. The statistic allows different orientations at neighboring centers. For given \(L>0\) and \(0<\varepsilon<\ell/10\), a window \(B_L(x)\) is good if, for some \(t+OA\), the zeros and lattice sites in the disk admit a matching of displacement at most \(\varepsilon\), covering both sets inside \(B_L(x)\) and with all partners in \(B_{L+\varepsilon}(x)\). Zeros are counted with multiplicities.

**Theorem 2.** For any sequence of pure torus states with \(\beta_n\to\Theta_\triangle\) and \(H_r(\rho_n)\to0\), the fraction of bad windows tends to zero for every fixed \(L,\varepsilon\). In fact every distributional local limit about a uniformly sampled center has, almost surely, the density of a mean-square-one one-flux triangular section. Equivalently there exists a nondecreasing modulus \(\omega_{r,L,\varepsilon}(t)\to0\) as \(t\downarrow0\) such that
\[
  \mathbb P_Q\{\text{bad}\}
  \le\omega_{r,L,\varepsilon}(|\beta-\Theta_\triangle|+H_r(\rho)).
                                                                            \tag{5}
\]
Its domain includes all periods, fluxes and holonomies. This argument supplies no power law in (5).

**Proof.** Take a uniform center \(X_n\) modulo the periods. Lift the section to the plane, magnetically translate it to place \(X_n\) at the origin and multiply by an independent uniform complex phase. Write the result \(V_n=e^{-\pi|z|^2/2}G_n(z)\). Then \(|V_n(z)|^2=\rho_n(X_n+z)\). The image law is stationary: translating the center preserves area, and period phases do not affect the modulus. For each \(R\), \(\mathbb E\int_{B_{R+1}}|V_n|^2=\pi(R+1)^2\). The holomorphic mean-value bound implies \(\sup_{B_R}|G_n|^2\le C_R\int_{B_{R+1}}|V_n|^2\). Markov's inequality with summable exceptional probabilities at integer \(R\), followed by Montel compactness, proves tightness of the laws of the entire factors in the separable complete compact-open topology. Any subsequence has a further weak limit \(G\). The limiting density \(\rho=e^{-\pi|z|^2}|G|^2\) has stationary law by continuity of evaluation on compact sets and deterministic translations.

The bounded continuous statistic in (4) has expectation tending to zero. Thus \(P_r(\rho;0)=0\) almost surely. For each such realization choose an attaining \(O\). The two continuous differences vanish on \(B_r\), and each is real analytic on \(\mathbb R^2\). Their identical vanishing continues to the whole plane. If \(G\not\equiv0\), \(T_{Oa_j}V\) and \(V=e^{-\pi|z|^2/2}G\) have equal modulus. Their entire-factor quotient is a unit-modulus holomorphic function off its zeros and is a constant there; zeros have the same multiplicities. The field therefore has unitary magnetic multipliers for both periods and defines a one-flux section on \(OA\).

We recall why such densities form one family up to rotation, translation and scalar multiplication. Rotation preserves the LLL; magnetic translation by \(h\) changes the pair of period phases by the two independent characters \(e^{\pm2\pi i(Oa_j\wedge h)}\). Their values range over the entire phase torus because the two period vectors are independent. With phases fixed, the one-flux space is one dimensional by the degree-one torus dimension formula (equivalently, after making one period horizontal, the Fourier series of the entire factor reduced by a quadratic exponential has a single free coefficient, the second period relating consecutive coefficients). There is one simple zero per primitive cell by the argument principle, or by integrating the logarithmic Laplacian identity. The fourth moment of the reference state divided by its squared second moment is \(\Theta_\triangle\): at flux one, every allowed magnetic translation acts by a scalar of modulus one, and Parseval and the form factor give \(\sum_{k\in (OA)^*}e^{-\pi|k|^2}=\Theta_\triangle\). Consequently the spatial means of \(\rho,\rho^2\) in a realization are \(m,\Theta_\triangle m^2\), respectively, with \(m=0\) for an identically zero realization.

It remains to exclude dark realizations and random amplitudes. The point values \(\rho_n(X_n)\) have mean 1 and bounded second moments \(\beta_n\); they are uniformly integrable. Convergence in distribution and Fatou's inequality give \(\mathbb E\rho(0)=1\) and \(\mathbb E\rho(0)^2\le\Theta_\triangle\). Tile a large disk by rotated primitive cells, comparing the wholly included and all intersected cells. The total area of boundary cells is \(O(R+1)\), uniformly in orientation and shift, as every cell has area one and bounded diameter. By positivity and equal cell integrals this gives, for \(j=1,2\),
\[
 (1-C/R)m_j\le(\pi R^2)^{-1}\int_{B_R}\rho^j\le(1+C/R)m_j
 \quad(R\text{ large}),\qquad (m_1,m_2)=(m,\Theta_\triangle m^2).
\]
In particular \(m\) is measurable as a limit of disk averages. By stationarity the expected disk averages equal the point moments. Taking expectations in these deterministic inequalities proves \(\mathbb Em=1\) and \(\mathbb E m^2\le1\); hence \(m=1\) almost surely.

Each such limiting section belongs to the interior of the event of a good window in the space of entire factors. Choose a radius \(L<R'<L+\varepsilon\) with no reference zero on its circle. Enclose the finitely many sites in the closed disk in disjoint small circles inside \(B_{R'}\), of radii below \(\varepsilon\). Local uniform convergence and Rouché's theorem on these circles and the outer circle give exactly one zero in each small disk and no other zero inside \(B_{R'}\). These pairs cover both sets in \(B_L\), with all partners in the required buffer. This also handles a reference zero exactly on \(\partial B_L\). Portmanteau applied to the open good neighborhoods shows that the bad probabilities on every subsequence tend to zero. Finally take the supremum of bad probabilities over all states with \(|\beta-\Theta_\triangle|+H_r\le t\) (zero for an empty class); the sequential assertion proves (5).

**A diffraction sufficient condition with a common orientation.** For a fixed orientation \(O\), stationarity, Cauchy–Schwarz and Parseval bound \(H_r\) by
\[
 \sum_{j=1}^2\left(4\sum_{k\in\Lambda^*}\sin^2(\pi k\cdot Oa_j)
                      |\rho_k|^2\right)^{1/2}.                            \tag{6}
\]
Orientations may vary between states. An intensity image provides (4) even when distinct orientations coexist within the same sample. Formula (6) uses a common orientation for the complete sample and is only a sufficient test.

## What the radial data force in each limiting image

**Status: conditional proof, assuming (G) and the radial interpolation input (I).** In any stationary subsequential local limit of arbitrary states with \(\delta_n\to0\), almost every sample has as a tempered-distribution Fourier support
\[
 {\rm supp}\,\widehat\rho\ \subset\ \{0\}\ \cup\
 \{\,k: |k|^2/\ell^2\in\{m^2+mn+n^2:(m,n)\in\mathbb Z^2\setminus\{0\}\}\,\}.
                                                                            \tag{7}
\]
The low-frequency component is exactly the constant 1: for the single kernel fixed in Step 2 one has \(\eta*\rho=1\) everywhere, already assuming only (G). This describes individual random realizations as distributions, including possible nonperiodic ones.

Indeed tightness and stationarity follow as in Theorem 2, and stationarity with \(\mathbb E\rho(0)=1\) ensures temperedness almost surely by integrating \((1+|x|)^{-3}\rho\). For any Schwartz \(\psi\) with smooth compactly supported Fourier transform supported off the displayed closed set, choose a nonnegative smooth compactly supported radial function of \(s\) identically one on the radial projection of the support and zero at all shell values and the origin. The manuscript's linear radial test estimate for the overlap measure and the form factor bound \(\langle|\psi*\rho_n|^2\rangle_Q\le C_\psi\delta_n\) by Parseval. To pass this to a local limit, truncate the physical convolution to a compact disk. The expected omitted absolute value is bounded by \(\int_{|y|>T}|\psi(y)|dy\), uniformly before and after the limit because the mean density is one. The compactly supported integrals converge in distribution. The full convolution therefore vanishes at the origin in the limit almost surely. Stationarity at rational translations and continuity give \(\psi*\rho=0\) everywhere. Use a countable cover by balls with closures disjoint from the displayed set and select one smooth Fourier bump equal to one on each ball (supported in the complement). This proves (7). The identical argument with (2) and subtraction of 1 proves the low-frequency assertion.

**AI adversarial review.** The origin atom in (2) was removed before applying the strict margin; putting it into the slack would give a false inequality at equality. The diagnostic in (3) uses a spatially decaying weight over the full plane, and its proof bounds the nonlocal tails uniformly. It is used solely as a proof device for (1). The observable in (4) has a finite spatial footprint. Rouché is applied only after excluding an identically vanishing limiting field, and uses a free outer circle to handle sites on window boundaries. Lower semicontinuity alone would allow loss of fourth moment; the amplitude argument uses its correct upper bound on the limiting moment and uniform integrability only of the first moment. Area sampling is essential. Counts in (1) permit rearrangements with the same local number, including many nontriangular patterns.

**Remaining problem.** One sufficient missing statement is a uniform implication \(\delta_n\to0\Rightarrow H_r(\rho_n)\to0\) for at least one fixed \(r>0\). Another sufficient route is to show every stationary pure-LLL local limit obeying the full extremal constraints admits a pair of triangular density periods. Formula (7) permits angular Fourier distributions on entire circles; it supplies no pair of directions for an individual sample. A mixture of rotated lattices already shows why a single globally chosen angular direction is unnecessarily restrictive. Neither a proof of the missing implication nor a counterexample satisfying all pure-state constraints is established here. The local analytic and probabilistic arguments above have not been formalized in Lean.
