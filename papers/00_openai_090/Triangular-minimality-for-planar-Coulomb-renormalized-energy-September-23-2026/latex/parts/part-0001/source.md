\title{
Triangular minimality for planar Coulomb renormalized energy
}

\author{
OpenAI
}

September 23, 2026

\begin{abstract}
We prove the Sandier-Serfaty conjecture: the triangular lattice of covolume one minimizes planar Coulomb renormalized energy over all admissible curl-free fields with a unit uniform background. Combined with Bétermin and Sandier's asymptotic formula, this also proves the Brauchart-Hardin-Saff conjecture for the linear term of optimal ordered-pair logarithmic energy on the unit two-sphere. The proof uses a direct Voronoicell comparison with rigorous interval arithmetic.
\end{abstract}

\section*{Contents}
1 Introduction ..... 3
1.1 The energy and the main results ..... 3
1.2 Context and prior work ..... 4
1.3 How the comparison works ..... 5
2 From square tori to the full plane ..... 6
2.1 Local regularity and the puncture limit ..... 7
2.2 Approximation and local energy estimates ..... 7
2.3 Scaling and comparison of fixed-width cutoffs ..... 9
2.4 Periodic averaging and the harmonic component ..... 10
3 Finite tori and separated minimizing configurations ..... 12
3.1 Green representation and existence ..... 12
3.2 Separation of minimizers ..... 13
4 Voronoi sectors and a glued dual potential ..... 14
4.1 Counting sectors on the torus ..... 14
4.2 Compatible flat-torus data and trace matching ..... 15
4.3 The exact dual identity ..... 17
4.4 From scalar estimates to configuration bounds ..... 18
5 Calibration on the triangular cell ..... 20
5.1 The local triangular Green function ..... 21
5.2 Matching the regular hexagon ..... 21
5.3 Continuation to arbitrary sectors ..... 22
5.4 The sector integral ..... 23
5.5 Subtracting area and angle ..... 24
5.6 The two scalar estimates needed by the geometry ..... 26
6 Infinite-mode truncation and error propagation ..... 26
6.1 Coefficient estimates ..... 27
6.2 Uniform derivative bounds for omitted modes ..... 27
6.3 Norms and bounds for retained modes ..... 29
6.4 Summing the omitted modes ..... 29
6.5 Propagation to the sector functions ..... 30
6.6 The constant region ..... 32
7 The finite scalar verification ..... 32
7.1 Outward arithmetic and derivative intervals ..... 32
7.2 Coefficients and the radial table ..... 33
7.3 Queries for the infinite-mode functions ..... 36
7.4 Enclosing the calibrated constants ..... 37
7.5 The compact rectangle and its derivative bounds ..... 38
7.6 The primitive away from its stationary point ..... 39
7.7 The negative part on the whole rectangle ..... 39
7.8 Convexity in the stationary rectangle ..... 40
7.9 Finite assertions and the scalar conclusion ..... 40
8 The finite-torus and whole-plane bounds ..... 42
8.1 The spherical logarithmic-energy constant ..... 43
A Supplementary coefficient and tail estimates ..... 43
A. 1 An independent recurrence for the lattice coefficients ..... 43
A. 2 Alternative exact bounds for the omitted modes ..... 45

\section*{1 Introduction}

The Coulomb interaction in two dimensions is logarithmic. An infinite configuration of equal point charges against a uniform neutralizing background has an infinite electrostatic energy, even in a bounded region containing a charge. Subtracting the logarithmic self-energy at each charge and then taking energy per unit area gives the renormalized energy studied here. Its proposed minimizer is the triangular lattice.
1.1 The energy and the main results

For \(R>1\), let \(K_{R}=[-R, R]^{2}\). Fix smooth cutoffs \(\chi_{R} \in C_{c}^{\infty}\left(\mathbb{R}^{2}\right)\) satisfying
\[
0 \leq \chi_{R} \leq 1, \quad \operatorname{supp} \chi_{R} \subset K_{R}, \quad \chi_{R}=1 \text { on } K_{R-1}, \quad \sup _{R>1}\left\|\nabla \chi_{R}\right\|_{\infty}<\infty .
\]
Let \(\Lambda \subset \mathbb{R}^{2}\) be locally finite and simple, so every point has multiplicity one, and put \(\nu_{\Lambda}=\sum_{p \in \Lambda} \delta_{p}\). The admissible class \(\mathcal{A}_{1}\) consists of locally integrable vector fields \(E\) such that
\[
\operatorname{div} E=2 \pi\left(\nu_{\Lambda}-1\right), \quad \operatorname{curl} E=0, \quad \sup _{R>1} \frac{\nu_{\Lambda}\left(B_{R}\right)}{\left|B_{R}\right|}<\infty,
\]
where the equations hold in distributions and \(B_{R}\) is the disk of radius \(R\) centered at the origin. These conditions imply \(E \in L_{\text {loc }}^{q}\left(\mathbb{R}^{2} ; \mathbb{R}^{2}\right)\) for every \(1 \leq q<2\) : locally subtract the finitely many Coulomb singularities and a smooth field with the prescribed constant divergence; the remaining field has harmonic components. Section 2 supplies the details. Consequently the same class results if local \(L^{q}\) integrability is required for any one, or for all, of these exponents.

For \(E \in \mathcal{A}_{1}\) define
\[
\begin{aligned}
W\left(E, \chi_{R}\right) & =\lim _{\eta \downarrow 0}\left[\frac{1}{2} \int_{\mathbb{R}^{2} \backslash \bigcup_{p \in \Lambda} B(p, \eta)} \chi_{R}|E|^{2} \mathrm{~d} x+\pi \log \eta \sum_{p \in \Lambda} \chi_{R}(p)\right], \\
W(E) & =\limsup _{R \rightarrow \infty} \frac{W\left(E, \chi_{R}\right)}{\left|K_{R}\right|} .
\end{aligned}
\]
The local puncture limit exists and is finite. The outer limsup is initially allowed to take either infinite value. The puncture limit is taken first, and the cutoff layer has the fixed width in (1.1) throughout.

Identify \(\mathbb{R}^{2}\) with \(\mathbb{C}\) when convenient. The triangular lattice of covolume one is
\[
\Lambda_{\triangle}=\sqrt{\frac{2}{\sqrt{3}}}\left(\mathbb{Z}(1,0)+\mathbb{Z}\left(\frac{1}{2}, \frac{\sqrt{3}}{2}\right)\right) .
\]
Let \(h_{\triangle}\) be the mean-zero periodic distributional solution of \(-\Delta h_{\triangle}=2 \pi\left(\delta_{0}-1\right)\) on \(\mathbb{R}^{2} / \Lambda_{\triangle}\), and set \(E_{\triangle}=-\nabla h_{\triangle}\).

Theorem 1.1. For every cutoff family satisfying (1.1) and every field \(E \in \mathcal{A}_{1}\),
\[
W(E) \geq W\left(E_{\triangle}\right) .
\]
The triangular value is finite, and \(\inf _{E \in \mathcal{A}_{1}} W(E)=W\left(E_{\triangle}\right)\).
In particular \(W(E)=-\infty\) is impossible in this class. The inequality includes fields of energy \(+\infty\). No separation, periodicity, or Voronoi-cell bound is imposed on an arbitrary competitor.

The finite-volume statement used to prove Theorem 1.1 has its own exact normalization. For an integer \(n \geq 2\), write \(T_{n}=\mathbb{R}^{2} /\left(\sqrt{n} \mathbb{Z}^{2}\right)\). Given distinct points \(a_{1}, \ldots, a_{n} \in T_{n}\), let \(h\) have mean zero and satisfy \(-\Delta h=2 \pi\left(\sum_{i=1}^{n} \delta_{a_{i}}-1\right)\) on \(T_{n}\). Define
\[
\mathcal{W}_{n}(h)=\lim _{\eta \downarrow 0}\left[\frac{1}{2} \int_{T_{n} \backslash \bigcup_{i=1}^{n} B\left(a_{i}, \eta\right)}|\nabla h|^{2} \mathrm{~d} x+\pi n \log \eta\right] .
\]

Theorem 1.2. For every integer \(n \geq 2\) and every configuration of \(n\) distinct points on \(T_{n}\), the potential in (1.6) satisfies
\[
\mathcal{W}_{n}(h) \geq n W\left(E_{\triangle}\right) .
\]

This is a lower bound on square tori. It does not assert equality on any particular square torus. Constant harmonic fields increase the energy by \(n|c|^{2} / 2\); the required orthogonality follows by integrating the periodic gradient, as proved in (2.12).

The planar minimum also determines the linear term in optimal logarithmic energy for finitely many points on the sphere.

Corollary 1.3 (Spherical logarithmic energy). Let \(S^{2}=\left\{y \in \mathbb{R}^{3}:\|y\|=1\right\}\) be the unit sphere. For each integer \(n \geq 2\), define
\[
\min _{\log }(n)=\min _{\left(y_{1}, \ldots, y_{n}\right) \in\left(S^{2}\right)^{n}}\left(-\sum_{\substack{1 \leq i, j \leq n \\ i \neq j}} \log \left\|y_{i}-y_{j}\right\|\right),
\]
where the sum is over ordered pairs, \(\|\cdot\|\) is the Euclidean norm in \(\mathbb{R}^{3}, \log\) is the natural logarithm, and a collision has energy \(+\infty\). Then, as \(n \rightarrow \infty\) through the integers,
\[
E_{\log }(n)=\left(\frac{1}{2}-\log 2\right) n^{2}-\frac{n}{2} \log n+C_{\mathrm{BHS}} n+o(n),
\]
where
\[
C_{\mathrm{BHS}}=2 \log 2+\frac{1}{2} \log \left(\frac{2}{3}\right)+3 \log \left(\frac{\sqrt{\pi}}{\Gamma(1 / 3)}\right),
\]
and \(\Gamma\) is Euler's gamma function.
This proves the \(d=2\) case of the logarithmic-energy conjecture of Brauchart, Hardin, and Saff [4, Conjecture 4]. Bétermin and Sandier had already proved the existence of the linear coefficient and shown that it equals (1.8) precisely when the density-one triangular lattice minimizes their planar renormalized energy [1, Theorem 1.5]. Section 8 checks the normalization and applies that equivalence to Theorem 1.1. The conclusion is an asymptotic value, not a construction of near-optimal point sets or an algorithm for Smale's seventh problem.

\subsection*{1.2 Context and prior work}

The finite-vortex renormalized energy of Bethuel, Brezis, and Hélein [2] is an antecedent of the infinite-system energy considered here. Sandier and Serfaty introduced the planar functional in their analysis of microscopic vortex patterns in the Ginzburg-Landau model. They proved existence of a minimum, approximation of its value by square-periodic fields, and triangular optimality among Bravais lattices [17, Theorems 1 and 2]. Their Conjecture 1 asks whether the triangular value is also the minimum over the full admissible class. Theorem 1.1 resolves this conjecture positively. The current normalization in that paper has one point per area \(2 \pi / m\); our density-one convention corresponds to its background \(m=2 \pi\).

The lattice comparison belongs to a longer history. The minimization of convergent Epstein zeta sums at fixed covolume was developed by Rankin [14] and Cassels [5], with an error noted in [6] and a repair supplied by Ennola [8] and simplified by Diananda [7]. Montgomery proved triangular minimality of the lattice theta function for every positive Gaussian parameter [11, Theorem 1]. These are comparisons within the lattice class; the issue here is the lower bound for arbitrary admissible configurations.

For the confining-potential class in their Theorem 2, Sandier and Serfaty show that microscopic limits of finite Coulomb minimizers concentrate on minimizers of the planar renormalized energy [18, Theorem 2]. Its minimum also determines a next-order coefficient for optimal logarithmic energy on the sphere [1, Theorem 1.5]. Petrache and Serfaty prove a conditional implication from universal optimality to minimality for Coulomb and Riesz renormalized energies in their configuration-energy normalization [13, Theorem 2 and Corollary 4]. Their periodic comparison uses tori compatible with the reference lattice, not arbitrary square tori, and their planar conclusion is conditional on the Cohn-Kumar conjecture. The companion universal-optimality theorem supplies the Gaussian comparison used in that implication [12, Theorem 1.1 and Corollary 1.3]. The present proof treats the logarithmic functional directly and uses no universal-optimality result as an input.

Two geometric precedents help explain the finite-torus argument. Screening a point charge by a uniform disk yields a separation argument for planar confined logarithmic minimizers; see Lieb, Rougerie, and Yngvason [10, Lemma 3 and Appendix A]. Voronoi moment inequalities combine sharp cell comparisons with Euler's bound on the average number of sides, as in Gruber's proof of a theorem of Fejes Tóth [9]. Affine bounds on cell energies, sharp at the regular hexagon, also appear in the Wasserstein model of Bourne, Peletier, and Theil for cells with at least three sides and mass \(v \geq 1.5 \cdot 10^{-4}[3\), Lemma 12]. Here the cell comparison must arise from a trial potential that is continuous off the sites and has the prescribed logarithmic singularities. Its nonradial correction and the two scalar estimates of Section 5 address that requirement, including sectors whose perpendicular foot lies outside the corresponding edge.

The whole-plane reduction below uses Sandier and Serfaty's local energy estimates and periodic approximation. The finite-torus argument provides the comparison with the triangular value. Throughout, the conclusion concerns energy per unit area: compact changes to a configuration can preserve this value, so the minimum statement alone does not classify all minimizing configurations.

\subsection*{1.3 How the comparison works}

The proof separates a finite-torus comparison from the passage to arbitrary fields. The finite comparison identifies the triangular value. Sandier and Serfaty's approximation theorem supplies periodic fields approaching the unknown full-plane minimum; it does not identify that minimum.

Section 2 checks the conversion from that approximation theorem to our normalization and fixed-width square cutoffs. The main point is to control the boundary error for an arbitrary field whose energy limsup is bounded above, without assuming separation or density one in advance. Local energy estimates give the needed charge density and boundary-strip bound. Proposition 2.4 then transfers any common lower bound on square tori to every field in \(\mathcal{A}_{1}\), including the possible infinite-energy cases.

We next prove the finite comparison. On each square torus the point energy attains a minimum. A screened logarithmic potential and the minimum principle separate the minimizing points, as shown in Section 3. Separation is used only for that minimum; once it is bounded below, every other configuration is bounded below by minimality. This is why the main theorems impose no separation condition on their competitors.

The lifted minimizer has convex Voronoi cells, the regions closer to one site than to any other. Each edge and its incident cell determine a sector joining that edge to the site. Counting incidences on the torus gives at most six sectors per point on average. The comparison is not an estimate of the electrostatic energy of an isolated cell. Instead, we construct a single trial potential \(H\) on the torus. Its sector formulas have matching traces and satisfy \(H=-\log r+O\left(r^{2}\right)\) near each site. Thus \(H\) and the Green potential \(h\) have matching logarithmic singularities, while the constant term is normalized to zero in \(H\). Proposition 4.3 gives the exact identity
\[
\mathcal{W}_{n}(h)=\sum_{S} J(S)+\frac{1}{2} \int_{T_{n}}|\nabla(h-H)|^{2} .
\]
Here \(J(S)\) is the trial potential's sector contribution: its linear background-interaction term minus one half of its renormalized Dirichlet integral, as defined in (4.10). The identity cancels the matching logarithmic singularities and retains the nonnegative square exactly.

The construction of \(H\) uses radial functions common to every sector. At a shared Voronoi edge its trace depends only on the equal distances to the two neighboring sites; along a ray to a vertex it depends only on the vertex radius. These observations glue the local formulas continuously off the sites and give an \(H^{1}\) function on every punctured torus. The identity is proved for any compatible flat torus whose area equals its number of sites, not just for square tori. A separate one-site triangular torus supplies six regular sectors; there the chosen potential has exactly the triangular Green gradient, so the square term vanishes.

Section 5 constructs the radial functions from the triangular Green expansion and subtracts fixed multiples of sector area and angle. The desired bound has the form
\[
J(S) \geq K+\lambda A(S)+\mu \theta(S), \quad K<0 .
\]
Areas and angles sum exactly to \(n\) and \(2 \pi n\) on a square torus. The incidence count then gives \(n(6 K+\lambda+2 \pi \mu)\), and exact calibration on the triangular torus identifies this with \(n W\left(E_{\triangle}\right)\).

The perpendicular from a site to a Voronoi edge need not lie on the edge, so one endpoint angle of a sector can be negative. A lower bound for a scalar primitive alone does not control the resulting difference of two primitive values. A second estimate bounds the total negative part of its derivative. Together these estimates handle both ordinary and signed sectors without imposing a regular-polygon hypothesis.

Section 6 proves summable analytic bounds for all omitted lattice modes. Section 7 first verifies the retained finite core and then uses the analytic error bounds to enclose the full functions and their derivatives. Midpoint and interpolation errors cover a compact rectangle between mesh points. At the exact triangular point, analytic stationarity and a positive Hessian bound establish the non-strict minimum; an exact formula handles the unbounded exterior. Section 8 combines these results with the geometry and the whole-plane reduction, then derives Corollary 1.3. Appendix A records two complementary methods: an independent coefficient recurrence and sharper exact tail bounds. They preserve additional quantitative information without adding premises to the main comparison.

\section*{2 From square tori to the full plane}

This section proves the reduction needed for the full admissible class. A uniform lower bound on finite square tori gives the same lower bound for every field in \(\mathcal{A}_{1}\). The argument uses the periodic approximation theorem of Sandier and Serfaty, after checking the normalization and the fixed-width cutoffs in the definition of \(W\).

\subsection*{2.1 Local regularity and the puncture limit}

The local integrability convention causes no restriction on the competitors: under the distributional equations, membership in \(L_{\text {loc }}^{1}\) already implies membership in every \(L_{\text {loc }}^{q}\), \(1 \leq q<2\).

Lemma 2.1. Let \(\Lambda \subset \mathbb{R}^{2}\) be simple and locally finite, and let \(E \in \mathcal{D}^{\prime}\left(\mathbb{R}^{2} ; \mathbb{R}^{2}\right)\) be a distributional vector field satisfying
\[
\operatorname{div} E=2 \pi\left(\sum_{p \in \Lambda} \delta_{p}-1\right), \quad \operatorname{curl} E=0 .
\]
The field is smooth off \(\Lambda\). Near each \(p \in \Lambda\) it has the form
\[
E(x)=\frac{x-p}{|x-p|^{2}}+F_{p}(x), \quad F_{p} \text { smooth. }
\]
Consequently \(E\) has a representative in \(L_{\text {loc }}^{q}\) for every \(1 \leq q<2\), and \(W(E, \xi)\) exists as a finite real number for every smooth compactly supported \(\xi\).

Proof. Choose a disk about \(p\) containing no other charge and subtract
\[
E_{p}^{0}(x)=\nabla \log |x-p|-\pi(x-p) .
\]
Since \(\Delta \log |x-p|=2 \pi \delta_{p}\), the difference \(E-E_{p}^{0}\) has zero divergence and curl as a distribution on the disk. The identities
\[
\Delta V_{1}=\partial_{1} \operatorname{div} V-\partial_{2} \operatorname{curl} V, \quad \Delta V_{2}=\partial_{2} \operatorname{div} V+\partial_{1} \operatorname{curl} V
\]
and Weyl's lemma make both components of this difference smooth. On a disk without charges, use \(E^{0}(x)=-\pi x\) instead. This proves (2.1) and smoothness off the charges. The singular function \(|x-p|^{-1}\) is locally in \(L^{q}\) exactly when \(q<2\).

Only finitely many charges meet a fixed compact neighborhood of \(\operatorname{supp} \xi\). Choose disjoint small disks about them. In each disk,
\[
\frac{1}{2}|E(x)|^{2}-\frac{1}{2|x-p|^{2}} \in L^{1} .
\]
Moreover \(\xi(x)-\xi(p)=O(|x-p|)\), so \((\xi(x)-\xi(p)) /|x-p|^{2}\) is integrable. The remaining singular integral is \(\pi \xi(p) \log (\rho / \eta)\), whose divergence cancels the prescribed \(\pi \xi(p) \log \eta\). The integral outside these disks is finite. Thus the puncture limit exists and is finite. \(\square\)

In particular the only possible infinite values of \(W(E)\) arise in the large-square limsup. No puncture limit is interchanged with that limsup below.

\subsection*{2.2 Approximation and local energy estimates}

We distinguish the current normalization from the electric-field normalization of \(\mathcal{A}_{1}\). For \(b>0\), write \(\mathcal{C}_{b}\) for currents \(j \in L_{\text {loc }}^{1}\left(\mathbb{R}^{2} ; \mathbb{R}^{2}\right)\) with
\[
\operatorname{div} j=0, \quad \operatorname{curl} j=\rho-b, \quad \rho=2 \pi \sum_{v \in \Lambda} \delta_{v}, \quad \rho\left(B_{s}\right)=O\left(s^{2}\right),
\]
where \(\Lambda\) is simple and locally finite. Denote their local puncture functional by \(\mathrm{W}(j, \xi)\); its formula is the same as that of \(W(E, \xi)\). Put \(Q_{s}=(-s, s)^{2}\).

For such a current, the inverse component rotation \(F=\left(j_{2},-j_{1}\right)\) satisfies \(\operatorname{div} F=\rho-b\) and \(\operatorname{curl} F=0\). In the proof of Lemma 2.1, use the local model \(\nabla \log |x-p|-(b / 2)(x-p)\) near a charge and \(-(b / 2) x\) off the charges. This gives the radial singular expansion for \(F\) and its rotated expansion for \(j\). Orthogonality preserves the squared norm, so the same finite local puncture conclusion holds for \(j\) and every smooth compactly supported cutoff. This local argument uses simplicity and local finiteness, but not the charge-growth bound.

For balls and for \(Q_{s}\), choose cutoffs \(0 \leq \zeta_{U_{s}} \leq 1\), compactly supported in \(U_{s}\), equal to one at distance at least one from its boundary, and with uniformly bounded gradients. Write
\[
\mathrm{W}_{U}(j)=\limsup _{s \rightarrow \infty} \frac{\mathrm{~W}\left(j, \zeta_{U_{s}}\right)}{\left|U_{s}\right|} .
\]
Theorem 1(1),(3),(4) of [17] makes the cutoff choice immaterial within each fixed shape family, gives a common finite minimum
\[
M=\min _{\mathcal{C}_{1}} \mathrm{~W}_{\text {ball }}=\min _{\mathcal{C}_{1}} \mathrm{~W}_{Q} \in \mathbb{R},
\]
and provides square-periodic \(j_{k} \in \mathcal{C}_{1}\) with \(\mathrm{W}_{\text {ball }}\left(j_{k}\right) \rightarrow M\). Their square periods have side lengths \(\sqrt{2 \pi n_{k}}\) for positive integers \(n_{k}\). The common minimum does not assert equality of the ball and square values of an arbitrary fixed field. Their conditions (1.4)-(1.5) require increasing bounded open sets with \(\bigcap_{s>0} \bar{U}_{s}=\{0\}\), left-continuous volumes, \(\left|U_{s}-U_{s}\right| \leq C\left|U_{s}\right|\), and, for every fixed \(a \in \mathbb{R}^{2}\),
\[
\frac{\left|\left(a+U_{s}\right) \Delta U_{s}\right|}{\left|U_{s}\right|} \longrightarrow 0 .
\]
They further require constants \(C\) and \(\theta<2\) such that
\[
U_{s}+B_{1} \subset U_{s+C}, \quad U_{s+1} \subset U_{s}+B_{C}, \quad\left|U_{s+1} \backslash U_{s}\right|=O\left(s^{\theta}\right) .
\]
Balls and squares satisfy these conditions with \(\theta=1\) and \(\left|U_{s}-U_{s}\right|=4\left|U_{s}\right|\).
We also use the following nonsharp consequences of Lemma 4.7 and Proposition 4.9 of [17]. The latter is an application of the mass-displacement method developed for Ginzburg-Landau energies in [16]. In the proof of their Lemma 4.7, Sandier and Serfaty credit the dyadic-shell argument for the local \(L^{r}\) estimate to Struwe [19]; the precise weighted estimate used here is theirs. Let \(U\) be bounded and open, \(\widehat{U}=U+B_{1}\), and suppose \(\operatorname{div} j=0\) and \(\operatorname{curl} j=\rho-1\) in \(\widehat{U}\). The number \(n\) of simple charges there is finite, and \(j\) is locally square-integrable off those charges. For \(1<r<2,0 \leq \xi \leq 1\) compactly supported in \(U\), and \(\|\nabla \xi\|_{\infty} \leq C_{0}\), Lemma 4.7 implies
\[
\int_{U} \xi^{r / 2}|j|^{r} \leq C_{r, C_{0}}(|U|+1)^{1-r / 2}\left(\mathrm{~W}(j, \xi)_{+}+n \log (2+n)+1\right)^{r / 2},
\]
where \(a_{+}=\max \{a, 0\}\). For \(n \geq 1\), this follows by replacing the energy by its positive part, enlarging the logarithmic count, and absorbing the fixed cutoff bounds into the constant. The statement of Lemma 4.7 and the final display of its proof differ by a factor two on the energy term; this weakening covers either form. If \(n=0\), there is no puncture term and Hölder's inequality gives directly
\[
\int_{U} \xi^{r / 2}|j|^{r} \leq|U|^{1-r / 2}\left(\int_{U} \xi|j|^{2}\right)^{r / 2}=|U|^{1-r / 2}(2 \mathrm{~W}(j, \xi))^{r / 2},
\]
which also implies (2.3). Proposition 4.9 provides one measure \(g_{U}\), supported in \(\widehat{U}\) and satisfying \(g_{U} \geq-C \mathrm{~d} x\), such that for every smooth compactly supported \(\xi\) in \(U\),
\[
\left|\mathrm{W}(j, \xi)-\int \xi \mathrm{d} g_{U}\right| \leq C n_{\xi}\left(\log \left(2+n_{\xi}\right)+1\right)\|\nabla \xi\|_{\infty},
\]
where
\[
n_{\xi}=\#\{v \in \Lambda: B(v, C) \cap \operatorname{supp} \nabla \xi \neq \varnothing\} .
\]
The constants in (2.4) are universal. In particular the same \(g_{U}\) works for two different cutoffs. The local smoothness needed in these results follows as in Lemma 2.1, after rotating the components.

\subsection*{2.3 Scaling and comparison of fixed-width cutoffs}

Lemma 2.2. Every \(E \in \mathcal{A}_{1}\) satisfies
\[
W(E) \geq 2 \pi\left(M-\frac{1}{4} \log (2 \pi)\right) .
\]
In particular \(W(E) \neq-\infty\).
Proof. The case \(W(E)=+\infty\) is immediate. Assume that its limsup is bounded above, allowing provisionally \(W(E)=-\infty\). Set \(m=2 \pi\) and rotate the vector components by
\[
j=\left(-E_{2}, E_{1}\right), \quad j^{\prime}(y)=m^{-1 / 2} j(y / \sqrt{m}), \quad \xi_{t}(y)=\chi_{t / \sqrt{m}}(y / \sqrt{m}) .
\]
Thus \(j \in \mathcal{C}_{m}\) and \(j^{\prime} \in \mathcal{C}_{1}\); the charges of \(j^{\prime}\) are at \(\sqrt{m} \Lambda\). The cutoff \(\xi_{t}\) is supported in \(\bar{Q}_{t}\), equals one on \(\bar{Q}_{t-\sqrt{m}}\), and has a uniformly bounded gradient. Changing variables in the punctured integral changes its puncture radius from \(\eta\) to \(\sqrt{m} \eta\). Consequently, at each fixed \(t=\sqrt{m} R\),
\[
W\left(E, \chi_{R}\right)=\mathrm{W}\left(j^{\prime}, \xi_{t}\right)-\frac{\pi}{2} \log m \sum_{v \in \sqrt{m} \Lambda} \xi_{t}(v) .
\]
There is no area factor in this local identity.
The charge-growth hypothesis and the upper bound on the limsup give \(\mathrm{W}\left(j^{\prime}, \xi_{t}\right) \leq C t^{2}\) for all sufficiently large \(t\). For any fixed \(A>0\), apply (2.3) to \(\xi_{t+D}\) with a fixed \(D>A+\sqrt{m}+2\), in \(U=Q_{t+D+1}\). There are \(O\left(t^{2}\right)\) charges in \(\widehat{U}\), and this cutoff is one on \(Q_{t+A}\), so
\[
\int_{Q_{t+A}}\left|j^{\prime}\right|^{r} \leq C_{r, A} t^{2}(\log t)^{r / 2}, \quad 1<r<2 .
\]

Here are the charge estimates that make the boundary error negligible. Fix \(A>0\). Coarea for \(y \mapsto\|y\|_{\infty}\) and (2.7) with \(A+2\) in place of \(A\) give radii
\[
s_{+} \in(t+A, t+A+1), \quad s_{-} \in(t-A-1, t-A)
\]
such that both boundary integrals of \(\left|j^{\prime}\right|^{r}\) are at most \(C t^{2}(\log t)^{r / 2}\). They may be chosen with no charge on either boundary. Stokes' theorem, first on the punctured square and then letting the punctures shrink, yields
\[
\rho^{\prime}\left(Q_{s_{ \pm}}\right)-\left|Q_{s_{ \pm}}\right|=\int_{\partial Q_{s_{ \pm}}} j^{\prime} \cdot \tau \mathrm{d} \mathcal{H}^{1}, \quad \rho^{\prime}=2 \pi \sum_{v \in \sqrt{m} \Lambda} \delta_{v} .
\]
Hölder's inequality bounds the absolute value by \(C t^{1+1 / r}(\log t)^{1 / 2}\). Monotonicity of \(\rho^{\prime}\) therefore gives
\[
\begin{aligned}
\rho^{\prime}\left(Q_{t}\right) & =\left|Q_{t}\right|+o\left(t^{2}\right), \\
\rho^{\prime}\left(Q_{t+A} \backslash Q_{t-A}\right) & \leq C_{A}\left(t+t^{1+1 / r}(\log t)^{1 / 2}\right)=o\left(t^{2} / \log t\right) .
\end{aligned}
\]

The last equality uses \(r>1\). In particular
\[
\sum_{v} \xi_{t}(v)=\frac{\left|Q_{t}\right|}{2 \pi}+o\left(t^{2}\right) .
\]

Choose a fixed \(L>\sqrt{m}+2\) and a standard unit-width cutoff \(\zeta_{Q_{t-L}}\). Both this cutoff and \(\xi_{t}\) are compactly supported in \(U=Q_{t+1}\). Their gradient supports, together with any fixed-radius neighborhoods, lie in a strip of the form appearing in (2.9). Hence each error in (2.4) is \(o\left(t^{2}\right)\). Since \(0 \leq \zeta_{Q_{t-L}} \leq \xi_{t} \leq 1\), and their difference is supported in \(\bar{Q}_{t} \backslash Q_{t-L-1}\),
\[
\int\left(\xi_{t}-\zeta_{Q_{t-L}}\right) \mathrm{d} g_{U} \geq-C \int\left(\xi_{t}-\zeta_{Q_{t-L}}\right) \mathrm{d} x \geq-O(t) .
\]
Using this one measure for both cutoffs proves
\[
\mathrm{W}\left(j^{\prime}, \xi_{t}\right) \geq \mathrm{W}\left(j^{\prime}, \zeta_{Q_{t-L}}\right)-o\left(t^{2}\right) .
\]
Every boundary width used here is fixed as \(t \rightarrow \infty\).
Divide (2.11) by \(\left|Q_{t}\right|\) and take limsups. The ratio \(\left|Q_{t-L}\right| /\left|Q_{t}\right|\) tends to one, so
\[
\limsup _{t \rightarrow \infty} \frac{\mathrm{~W}\left(j^{\prime}, \xi_{t}\right)}{\left|Q_{t}\right|} \geq \mathrm{W}_{Q}\left(j^{\prime}\right) \geq M .
\]
These inequalities hold in the extended real sense. From (2.6), (2.10), and \(\left|Q_{t}\right|=m\left|K_{R}\right|\), we obtain
\[
W(E)=m\left(\limsup _{t \rightarrow \infty} \frac{\mathrm{~W}\left(j^{\prime}, \xi_{t}\right)}{\left|Q_{t}\right|}-\frac{1}{4} \log m\right) .
\]
This proves (2.5) and rules out the provisional case \(W(E)=-\infty\). \(\square\)

\subsection*{2.4 Periodic averaging and the harmonic component}

For a periodic field \(F\) with one unit logarithmic singularity at each of \(N\) charges in a period cell \(P\), define its cell energy by
\[
\mathcal{E}_{P}(F)=\lim _{\eta \downarrow 0}\left[\frac{1}{2} \int_{P \backslash \bigcup_{v} B(v, \eta)}|F|^{2} \mathrm{~d} x+\pi N \log \eta\right] .
\]
The integral is interpreted on the flat torus, so disks meeting a chosen cell boundary are identified periodically.

Lemma 2.3. Let \(F\) be a periodic admissible electric field or current, with simple charges and period cell \(P\) of area \(A\). For either square or ball cutoffs with fixed boundary width and uniformly bounded gradients, its energy per unit area has a limit, equal to \(\mathcal{E}_{P}(F) / A\).

Proof. There are finitely many charges on the fixed torus. Choose \(\rho>0\) smaller than its injectivity radius, with the disks about distinct torus charges disjoint, and write on its periodic lift
\[
F_{\rho}(x)=\frac{1}{2}|F(x)|^{2}-\sum_{v} \frac{\mathbf{1}_{B(v, \rho)}(x)}{2|x-v|^{2}} .
\]
By the local expansion in Lemma 2.1, with rotated components for currents, \(F_{\rho}\) is periodic and belongs to \(L^{1}(P)\). For a cutoff \(\xi\) the puncture calculation gives
\[
\begin{aligned}
\mathrm{W}(F, \xi) & =\int \xi F_{\rho} \mathrm{d} x+\pi \log \rho \sum_{v} \xi(v)+\mathcal{R}_{\xi} \\
\mathcal{R}_{\xi} & =\sum_{v} \int_{B(v, \rho)} \frac{\xi(x)-\xi(v)}{2|x-v|^{2}} \mathrm{~d} x
\end{aligned}
\]

Here W denotes the same local formula for either type of field. A summand in \(\mathcal{R}_{\xi}\) vanishes unless \(B(v, \rho)\) meets supp \(\nabla \xi\), and each has absolute value at most \(\pi \rho\|\nabla \xi\|_{\infty}\). For a ball or square of size \(R\) there are \(O(R)\) such charges, with constants allowed to depend on the fixed periodic field. Thus \(\mathcal{R}_{\xi}=O(R)\).

The number of period cells meeting any fixed-width boundary strip is also \(O(R)\). Integrating the periodic \(L^{1}\) function \(F_{\rho}\) over the remaining complete cells, and bounding the boundary cells by \(\left\|F_{\rho}\right\|_{L^{1}(P)}\), shows that
\[
\frac{1}{\left|U_{R}\right|} \int \xi F_{\rho} \mathrm{d} x \longrightarrow \frac{1}{A} \int_{P} F_{\rho} \mathrm{d} x, \quad \frac{1}{\left|U_{R}\right|} \sum_{v} \xi(v) \longrightarrow \frac{N}{A} .
\]
The resulting limit is \(\left(\int_{P} F_{\rho}+\pi N \log \rho\right) / A=\mathcal{E}_{P}(F) / A\). \(\square\)

On \(T_{n}=\mathbb{R}^{2} /\left(\sqrt{n} \mathbb{Z}^{2}\right)\), let \(h\) be the mean-zero solution of \(-\Delta h=2 \pi\left(\sum_{i=1}^{n} \delta_{v_{i}}-1\right)\) for distinct points \(v_{1}, \ldots, v_{n}\), with energy defined by (1.6). The compatibility condition holds because \(\left|T_{n}\right|=n\); the mean-zero solution exists and is unique by the Fourier series for the Laplacian on the torus. Any periodic locally integrable curl-free field \(E\) with divergence \(-\Delta h\) differs from \(-\nabla h\) by a smooth field of zero divergence and curl. Each component is harmonic on the torus, hence constant. Therefore \(E=-\nabla h+c\), with \(c \in \mathbb{R}^{2}\). As a distributional derivative of a periodic function, \(\nabla h\) has integral zero; it is in \(L^{1}\left(T_{n}\right)\) by Lemma 2.1. The cross integral on the punctured torus thus tends to zero, giving the exact identity
\[
\mathcal{E}_{T_{n}}(E)=\mathcal{W}_{n}(h)+\frac{n}{2}|c|^{2} .
\]
Applying the same fixed orthogonal rotation to the fields preserves this energy identity.
Proposition 2.4 (Reduction to square tori). Let \(C \in \mathbb{R}\). Suppose that for every integer \(n \geq 2\) and every configuration of \(n\) distinct points of \(T_{n}\), the mean-zero potential in (1.6) satisfies \(\mathcal{W}_{n}(h) \geq n C\). Then \(W(E) \geq C\) for every \(E \in \mathcal{A}_{1}\). In particular, if these finite-torus bounds hold with \(C=W\left(E_{\triangle}\right)\), then
\[
\inf _{E \in \mathcal{A}_{1}} W(E)=W\left(E_{\triangle}\right) .
\]
Proof. Take the square-periodic minimizing sequence \(j_{k} \in \mathcal{C}_{1}\) in (2.2). Integrating its curl on a square period torus shows that the area of that torus is \(2 \pi N_{k}\), where \(N_{k}\) is its positive integer number of charges. If \(N_{k}=1\), use twice the square period, which has four charges. Lemma 2.3 shows that this change of period preserves the energy per unit area. We may therefore assume \(N_{k} \geq 2\). We may also align each period square with the coordinate axes: simultaneous rotation of the positions and vector components preserves its cell energy, and the same lemma identifies its energy per unit area.

With \(m=2 \pi\), rescale and undo the component rotation:
\[
E_{k}(x)=\sqrt{m}\left(\left(j_{k}\right)_{2}(\sqrt{m} x),-\left(j_{k}\right)_{1}(\sqrt{m} x)\right) .
\]
This is an admissible field on \(T_{N_{k}}\). Changing the puncture radius in its cell gives
\[
\mathcal{E}_{T_{N_{k}}}\left(E_{k}\right)=\mathcal{E}_{P_{k}}\left(j_{k}\right)-\frac{\pi}{2} N_{k} \log m, \quad\left|P_{k}\right|=m N_{k} .
\]
Combining periodic averaging, (2.12), and the assumed torus inequality yields
\[
m\left(\mathrm{~W}_{\text {ball }}\left(j_{k}\right)-\frac{1}{4} \log m\right)=\frac{\mathcal{E}_{T_{N_{k}}}\left(E_{k}\right)}{N_{k}} \geq C .
\]
Letting \(k \rightarrow \infty\) gives \(m\left(M-\frac{1}{4} \log m\right) \geq C\). Lemma 2.2 now proves the conclusion for every full-plane competitor, including all possible infinite-energy cases.

For the last assertion, the covolume-one triangular lattice is simple, locally finite, and has quadratic charge growth. Its periodic potential gives an element \(E_{\triangle} \in \mathcal{A}_{1}\), whose finite energy follows from Lemmas 2.1 and 2.3. It supplies the opposite inequality for the infimum. \(\square\)

\section*{3 Finite tori and separated minimizing configurations}

We first isolate the finite-dimensional problem used in the periodic reduction. Separation will be proved only for its minimizing configurations. This suffices for a lower bound on every configuration.

For an integer \(n \geq 2\), put
\[
L=\sqrt{n}, \quad T_{n}=\mathbb{R}^{2} /\left(L \mathbb{Z}^{2}\right) .
\]
The torus has area \(n\). Given distinct points \(v_{1}, \ldots, v_{n} \in T_{n}\), let \(h\) be the mean-zero distributional solution of
\[
-\Delta h=2 \pi\left(\sum_{i=1}^{n} \delta_{v_{i}}-1\right) .
\]
We use the energy (1.6). For this square-torus energy, \(\eta\) is smaller than the injectivity radius and half the minimum distance between the finitely many points.

\subsection*{3.1 Green representation and existence}

Lemma 3.1 (Green representation and existence). Let \(G_{n}\) be the mean-zero Green function on \(T_{n}\), normalized by
\[
-\Delta G_{n}=2 \pi\left(\delta_{0}-1 / n\right), \quad R_{n}=\lim _{x \rightarrow 0}\left(G_{n}(x)+\log |x|\right) .
\]
For every configuration of \(n\) distinct points,
\[
h(x)=\sum_{i=1}^{n} G_{n}\left(x-v_{i}\right), \quad \mathcal{W}_{n}(h)=\pi n R_{n}+\pi \sum_{i \neq j} G_{n}\left(v_{i}-v_{j}\right) .
\]
The minimum of \(\mathcal{W}_{n}\) over such configurations is attained at a configuration of distinct points.
Proof. The first identity follows from the equation and the zero-mean normalization. Subtracting the logarithmic singularity and applying local elliptic regularity gives, near \(v_{i}\),
\[
h(x)=-\log \left|x-v_{i}\right|+a_{i}+O\left(\left|x-v_{i}\right|\right), \quad a_{i}=R_{n}+\sum_{j \neq i} G_{n}\left(v_{i}-v_{j}\right) .
\]
Let \(\Omega_{\eta}=T_{n} \backslash \bigcup_{i} B\left(v_{i}, \eta\right)\). On its hole boundaries the outward normal points towards \(v_{i}\); therefore
\[
\partial_{n} h=\frac{1}{\eta}+O(1) .
\]
Since \(\Delta h=2 \pi\) on \(\Omega_{\eta}\), integration by parts gives
\[
\frac{1}{2} \int_{\Omega_{\eta}}|\nabla h|^{2}=-\pi \int_{\Omega_{\eta}} h+\frac{1}{2} \sum_{i} \int_{\partial B\left(v_{i}, \eta\right)} h \partial_{\boldsymbol{n}} h .
\]
The bulk integral tends to zero because \(h\) has mean zero. The \(i\)-th boundary integral is \(2 \pi\left(-\log \eta+a_{i}\right)+o(1)\). Taking the puncture limit proves (3.1).

The function \(G_{n}\) is bounded below on its punctured torus and tends to \(+\infty\) at the origin. Extend the right-hand side of (3.1) to \(+\infty\) on configurations with a collision. This gives a lower semicontinuous function on the compact space \(T_{n}^{n}\), finite at every configuration of distinct points. A collision cannot be canceled by other pair terms, since all those terms have a common finite lower bound. A minimum therefore exists and has distinct points. \(\square\)

By (2.12), every admissible periodic field with these charges differs from \(-\nabla h\) by a constant vector \(c\), which adds \(n|c|^{2} / 2\) to the energy. It therefore suffices to minimize over the mean-zero potentials considered here.

\subsection*{3.2 Separation of minimizers}

The argument uses a screened logarithmic potential and the minimum principle. A closely related exclusion argument for minimizing configurations of a planar confined system, with the same single-charge screening radius, appears in Lieb, Rougerie, and Yngvason [10, Lemma 3 and Appendix A]. The following proof treats the torus Green function and its background directly.

Lemma 3.2 (Separation). For every \(n \geq 2\), a minimizing configuration in Lemma 3.1 has torus distance at least
\[
r_{*}=\frac{1}{\sqrt{\pi}}
\]
between distinct points. Its full lift to \(\mathbb{R}^{2}\) has the same minimum-separation bound, including between different period translates of one torus point.

Proof. Fix one point \(q\) of a minimizing configuration. The symmetry of \(G_{n}\), together with (3.1), shows that
\[
\Phi(x)=\sum_{p \neq q} G_{n}(x-p)
\]
has a global minimum at \(q\). At a fixed point \(p \neq q\), interpret \(\Phi(p)=+\infty\).
The injectivity radius of \(T_{n}\) is \(\sqrt{n} / 2>r_{*}\) for \(n \geq 2\). We may therefore define a function on the embedded radius- \(r_{*}\) disk by
\[
\phi(x)= \begin{cases}-\log \left(|x| / r_{*}\right)+\frac{\pi}{2}\left(|x|^{2}-r_{*}^{2}\right), & 0<|x|<r_{*}, \\ 0, & |x| \geq r_{*} .\end{cases}
\]
Its value and radial derivative vanish at \(r_{*}\), and it is positive inside the disk. Consequently
\[
-\Delta \phi=2 \pi\left(\delta_{0}-\mathbf{1}_{B\left(0, r_{*}\right)}\right)
\]
without a boundary measure on the circle. Each such disk has area one.
Set
\[
\Omega=\bigcup_{p \neq q} B\left(p, r_{*}\right), \quad \Psi=\Phi-\sum_{p \neq q} \phi(\cdot-p) .
\]
All poles cancel. In particular \(\Psi \in W^{2, s}\left(T_{n}\right)\) for every finite \(s\), and \(\Psi\) is continuous. On \(\Omega\),
\[
-\Delta \Psi=2 \pi \sum_{p \neq q} \mathbf{1}_{B\left(p, r_{*}\right)}-2 \pi \frac{n-1}{n} \geq \frac{2 \pi}{n}>0 .
\]
Since \(|\Omega| \leq n-1<n\), every component of \(\Omega\) has nonempty boundary. Every obstacle vanishes on this boundary, so \(\Psi=\Phi\) there.

If \(q \in \Omega\), let \(D\) be its component. The strict minimum principle, valid for this continuous \(W^{2, s}\) supersolution, gives
\[
\Phi(q)>\Psi(q)>\min _{\partial D} \Psi=\min _{\partial D} \Phi \geq \Phi(q),
\]
a contradiction. No regularity of the union's boundary is required: the minimum is attained on \(\bar{D}\), and strict superharmonicity excludes an interior minimum. Hence \(q \notin \Omega\). As \(q\) was arbitrary, distinct torus points are separated by \(r_{*}\).

Distances between lifts of distinct torus points are at least their torus distance. Two different lifts of one point differ by a nonzero vector in \(L \mathbb{Z}^{2}\), whose length is at least \(L=\sqrt{n}>r_{*}\). \(\square\)

\section*{4 Voronoi sectors and a glued dual potential}

We first record the sector geometry of separated square-torus minimizers. We then prove gluing and duality for compatible periodic Voronoi sectors on any flat torus. This separates the general identity from its square-torus and triangular applications. The construction uses general radial functions; their particular choice and triangular calibration will be given later. Its purpose is to turn a sector lower bound, established by two scalar estimates, into an energy bound for a whole configuration.

The use of polygon inequalities together with an average of at most six sides is familiar from moment methods; see Gruber's proof of Fejes Tóth's theorem [9]. A related affine cell bound for a Wasserstein interaction is sharp at the regular hexagon of unit mass; the result of Bourne, Peletier, and Theil [3, arXiv v3, Lemma 12] assumes integer side counts at least three and cell mass \(v \geq 1.5 \cdot 10^{-4}\). Here we must construct a globally admissible singular potential before estimating its sector contributions. The arguments below supply that construction and the incidence count on a torus.

\subsection*{4.1 Counting sectors on the torus}

For \(d>0\) and real \(\alpha, \beta\) with \(|\alpha|,|\beta|<\pi / 2\) and \(\alpha+\beta>0\), define the sector
\[
S(d, \alpha, \beta)=\{(r, \varphi):-\alpha<\varphi<\beta, 0<r<d \sec \varphi\} .
\]
Its polar axis is the normal from its site toward the supporting edge.
Lemma 4.1 (Periodic Voronoi geometry). Let \(P \subset \mathbb{R}^{2}\) be the full \(L \mathbb{Z}^{2}\)-periodic lift of \(n\) distinct points on \(T_{n}\), and suppose \(P\) has separation at least \(r_{*}\). Its Voronoi polygons, modulo \(L \mathbb{Z}^{2}\), have at most \(6 n\) face-edge incidences.

Each such incidence determines a sector (4.1) in polar coordinates about its site, with \(d \geq r_{*} / 2\). The sectors in one torus have total area \(n\) and total angle \(2 \pi n\). Either endpoint parameter \(\alpha\) or \(\beta\) is allowed to be negative.

Proof. For \(p \in P\), the Voronoi cell
\[
C_{p}=\{x:|x-p| \leq|x-q| \text { for all } q \in P\}
\]
contains the disk of radius \(r_{*} / 2\) about \(p\). Comparison with the four sites \(p \pm(L, 0)\) and \(p \pm(0, L)\) gives
\[
C_{p} \subset p+[-L / 2, L / 2]^{2} .
\]
Local finiteness now implies that \(C_{p}\) is a bounded convex polygon with finitely many sides. There are finitely many polygon, edge, and vertex orbits under the period lattice.

Use maximal positive-length Voronoi edges. Each edge has two face incidences, and each vertex has degree at least three. Indeed a Voronoi vertex has at least three nearest sites; a degenerate vertex with more nearest sites only increases the degree. The quotient is a finite cell decomposition of the torus with \(F=n\) open faces. Each open face is a disk: distinct translates of the interior of a lift cell are disjoint. A projected closed face need not be embedded, since its boundary may identify to itself. These identifications are permitted in the cell decomposition.

Let \(V\) and \(E\) denote its numbers of vertices and edges. Euler's identity and the degree count give
\[
V-E+n=0, \quad 3 V \leq 2 E .
\]
Thus \(E \leq 3 n\), and the number of face-edge incidences is \(M_{0}=2 E \leq 6 n\). These counts include every occurrence in a face boundary: an edge may be a loop, a face may lie on both

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/f61270f3-34ca-4554-8267-b304a8826ea2-15.jpg?height=477&width=1032&top_left_y=276&top_left_x=515}
\captionsetup{labelformat=empty}
\caption{Figure 1: Two possible Voronoi sectors, with the edge normal as angular axis. In the right-hand sector both endpoints are above that axis, so the lower endpoint parameter \(\alpha\) is negative even though the sector angle \(\alpha+\beta\) is positive.}
\end{figure}
sides of an edge, a neighbor may recur, and a vertex may occur several times in one boundary. No generic-position assumption is used.

For an edge of \(C_{p}\) shared with \(C_{q}\), choose as polar axis the unit vector from \(p\) towards \(q\). Its supporting line has distance \(d=|p-q| / 2 \geq r_{*} / 2\) from \(p\). The angular coordinates of its two endpoints satisfy \(-\pi / 2<\varphi_{-}<\varphi_{+}<\pi / 2\). Write \(\varphi_{-}=-\alpha\) and \(\varphi_{+}=\beta\). The triangle from \(p\) to the edge is exactly (4.1). If the perpendicular foot is outside the edge, one of \(\alpha, \beta\) is negative.

The sectors partition each polygon up to their boundary rays. A polygon has angle \(2 \pi\) about its interior site. Summing areas and angles over the \(n\) quotient faces proves the last assertions. \(\square\)

For reference, the area and angle of (4.1) are
\[
A(S)=\frac{1}{2} \int_{-\alpha}^{\beta} d^{2} \sec ^{2} \varphi \mathrm{~d} \varphi, \quad \theta(S)=\alpha+\beta
\]
In particular the sector has positive angle even when one endpoint parameter is negative.

\subsection*{4.2 Compatible flat-torus data and trace matching}

Let \(\Gamma \subset \mathbb{R}^{2}\) be a rank-two lattice and put \(\mathbb{T}=\mathbb{R}^{2} / \Gamma\). Let \(N \geq 1\) be an integer, let \(v_{1}, \ldots, v_{N}\) be distinct points of \(\mathbb{T}\), and let \(P\) be their full \(\Gamma\)-periodic lift. Suppose that the Voronoi cells of \(P\) are bounded convex polygons with finitely many face-edge incidences modulo \(\Gamma\). Assume that each incidence has the sector form (4.1) and that, for one named constant \(d_{0}>0\), every sector has \(d \geq d_{0}\). We call these compatible periodic Voronoi data with lower edge distance \(d_{0}\). This is conditional geometric data, not a separation assertion about an arbitrary competitor.

The sectors partition the \(N\) cells modulo \(\Gamma\), up to their boundary rays. Their total area is \(|\mathbb{T}|\), and their total angle is \(2 \pi N\) : each convex cell has its site in its interior because \(d_{0}>0\), so its sectors have total angle \(2 \pi\). These facts do not require an incidence bound.

Call a radius \(\eta>0\) admissible if it is smaller than the injectivity radius of \(\mathbb{T}\) and, when \(N \geq 2\), smaller than half the minimum torus distance between distinct sites. Thus the torus disks \(B\left(v_{i}, \eta\right)\) are embedded and pairwise disjoint; for \(N=1\) there is no pairwise-distance condition. Write
\[
\Omega_{\eta}=\mathbb{T} \backslash \bigcup_{i=1}^{N} B\left(v_{i}, \eta\right) .
\]

In puncture limits we may further take \(\eta<d_{0}\), so every deleted disk lies in its Voronoi cell. This restriction does not change a limit as \(\eta \downarrow 0\).

Fix compatible periodic Voronoi data with lower edge distance \(d_{0}\). Let \(I\) be a finite or countable index set, and choose integers \(k_{i} \geq 6, i \in I\); different indices may have the same integer. Suppose that
\[
B \in C^{1}((0, \infty)), \quad D_{i} \in C^{1}((0, \infty))
\]
satisfy the following assumptions:
\[
B(r)=-\log r+O\left(r^{2}\right), \quad B^{\prime}(r)=-1 / r+O(r) \quad(r \downarrow 0),
\]
and, for every \(T_{0}>d_{0}\),
\[
\sum_{i \in I} \sup _{d_{0} \leq t \leq T_{0}}\left(\left(1+k_{i}\right)\left|D_{i}(t)\right|+t\left|D_{i}^{\prime}(t)\right|\right)<\infty .
\]
These are the exact inputs needed in the gluing and duality argument. The later radial construction will verify them directly.

For a sector (4.1), define \(t(\varphi)=d \sec \varphi\) and
\[
H(r, \varphi)=B(r)+\sum_{i \in I}\left(\frac{r}{t(\varphi)}\right)^{k_{i}} D_{i}(t(\varphi)) .
\]
The same radial functions are used in every sector.
Lemma 4.2 (Gluing and singular normalization). For compatible periodic Voronoi data on \(\mathbb{T}\) with \(N \geq 1\) distinct sites and lower edge distance \(d_{0}\), let \(I\) be finite or countable, let \(k_{i} \geq 6\) be integers with repetitions permitted, and let \(B, D_{i} \in C^{1}((0, \infty))\) satisfy (4.3)-(4.4). The sector functions (4.5) define a \(\Gamma\)-periodic function \(H\) that is continuous off the sites and belongs to \(H^{1}\left(\Omega_{\eta}\right)\) for every admissible \(\eta<d_{0}\). At every site, uniformly in the angular variable,
\[
H=-\log r+O\left(r^{2}\right), \quad \nabla H=-\frac{e_{r}}{r}+O(r) .
\]
The gradient statement is sectorwise, and hence holds for the weak gradient almost everywhere; no agreement of derivatives across sectors is asserted. In particular the constant term in \(H+\log r\) is zero.

Proof. Fix the finite collection of lifted polygons needed for one torus. Their vertex radii are bounded by some \(T_{0}>d_{0}\). On each closed sector, \(d_{0} \leq t \leq T_{0}, r / t \leq 1\), and \(\tan \varphi\) is bounded. The derivatives of a summand are
\[
\partial_{r}\left[(r / t)^{k_{i}} D_{i}(t)\right]=\frac{k_{i}}{r}(r / t)^{k_{i}} D_{i}(t),
\]
and
\[
\partial_{\varphi}\left[(r / t)^{k_{i}} D_{i}(t)\right]=\tan \varphi(r / t)^{k_{i}}\left(t D_{i}^{\prime}(t)-k_{i} D_{i}(t)\right) .
\]
Assumption (4.4) therefore gives uniform convergence of the series and its first derivatives on each closed sector away from its site. Derivatives here are sectorwise; derivatives across different sectors need not agree.

On a polygon edge, \(r=t\), so the trace is
\[
B(r)+\sum_{i} D_{i}(r) .
\]

The two adjacent sites have the same distance to that edge point, and hence give the same trace. On a ray from a site to a vertex at distance \(r_{v}\), either neighboring sector has \(t=r_{v}\) at its endpoint angle. Both traces along the entire ray are
\[
B(r)+\sum_{i}\left(r / r_{v}\right)^{k_{i}} D_{i}\left(r_{v}\right) .
\]
At a multiple vertex all incident sites have the same vertex distance, so the edge traces also coincide there. The recipe is unchanged by period translations.

Thus all traces match. Applying the Sobolev gluing property to the finitely many sectors gives the asserted \(H^{1}\) regularity off the holes. No matching of normal derivatives is required.

For \(r \leq d_{0} / 2\), the fact that every \(k_{i} \geq 6\), together with (4.4), bounds the correction series by \(O\left(r^{6}\right)\) and its gradient by \(O\left(r^{5}\right)\). Combining these bounds with (4.3) proves (4.6). \(\square\)

The common notation \(D_{i}=b_{i}-u_{i}, B=\sum_{i} u_{i}\) is one way to supply these data. In that notation the common edge trace is simply \(\sum_{i} b_{i}(r)\). The gluing argument itself only uses \(B\) and \(D_{i}\).

\subsection*{4.3 The exact dual identity}

Assume now that \(|\mathbb{T}|=N\). Let \(h\) be the mean-zero distributional solution on \(\mathbb{T}\) of
\[
-\Delta h=2 \pi\left(\sum_{i=1}^{N} \delta_{v_{i}}-1\right) .
\]
The area condition is exactly the compatibility condition for this equation. With the convention
\[
\Gamma^{*}=\left\{k \in \mathbb{R}^{2}: k \cdot \gamma \in \mathbb{Z} \text { for every } \gamma \in \Gamma\right\},
\]
the Fourier mode \(e^{2 \pi i k \cdot x}\) has eigenvalue \(4 \pi^{2}|k|^{2}\) under \(-\Delta\). The constant Fourier coefficient of the right-hand side vanishes. Dividing its coefficient at each nonzero \(k \in \Gamma^{*}\) by \(4 \pi^{2}|k|^{2}\), and setting the coefficient at zero to zero, gives a distributional solution. It is unique because the kernel of the Laplacian on the torus consists of constants. Define
\[
\mathcal{W}_{\mathbb{T}}(h)=\lim _{\eta \downarrow 0}\left[\frac{1}{2} \int_{\Omega_{\eta}}|\nabla h|^{2} \mathrm{~d} x+\pi N \log \eta\right],
\]
where the limit is taken through admissible radii. The local calculation in Lemma 2.1, applied in a torus chart, gives the finite puncture limit. When \(\mathbb{T}=T_{n}\) and \(N=n\), this is exactly \(\mathcal{W}_{n}(h)\) in (1.6).

For a sector \(S=S(d, \alpha, \beta)\), define
\[
\int_{S}^{\mathrm{ren}}|\nabla H|^{2}=\lim _{\eta \downarrow 0}\left[\int_{S \cap\{r>\eta\}}|\nabla H|^{2} \mathrm{~d} x+\theta(S) \log \eta\right] .
\]
Lemma 4.2 shows that this limit is finite. Its counterterm uses the positive angle \(\theta(S)\), also for a sector with a negative endpoint parameter. Define
\[
J(S)=-2 \pi \int_{S} H \mathrm{~d} x-\frac{1}{2} \int_{S}^{\mathrm{ren}}|\nabla H|^{2} .
\]
The sectorwise estimates in the proof of Lemma 4.2 also show that these expressions are well defined on any individual sector with \(d \geq d_{0}\) and the endpoint conditions in (4.1), without first choosing a periodic tiling.

Proposition 4.3 (Dual identity). For compatible periodic Voronoi data on \(\mathbb{T}=\mathbb{R}^{2} / \Gamma\) with \(N \geq 1\) distinct sites, lower edge distance \(d_{0}>0\), and \(|\mathbb{T}|=N\), let \(h\) be the mean-zero potential (4.7). Let \(I\) be finite or countable, let \(k_{i} \geq 6\) be integers with repetitions permitted, and let \(B, D_{i} \in C^{1}((0, \infty))\) satisfy (4.3)-(4.4). Let \(H\) be the function supplied by Lemma 4.2. Then
\[
\mathcal{W}_{\mathbb{T}}(h)=\sum_{S} J(S)+\frac{1}{2} \int_{\mathbb{T}}|\nabla(h-H)|^{2} \mathrm{~d} x \geq \sum_{S} J(S) .
\]
The sum runs over all face-edge incidences in one torus. No incidence bound or square-torus separation hypothesis is imposed.

Proof. Apply Lemma 2.1 in a local chart to \(-\nabla h\). Near each site, \(h=-\log r+a_{i}+O(r)\) and \(\nabla h=-e_{r} / r+O(1)\). Thus both \(h\) and \(H\) have singular gradient \(-e_{r} / r\). Their difference has square-integrable gradient. Also (4.6) implies that
\[
I_{\mathrm{ren}}(H)=\lim _{\eta \downarrow 0}\left[\int_{\Omega_{\eta}}|\nabla H|^{2}+2 \pi N \log \eta\right]
\]
exists. For admissible \(\eta<d_{0}\), the punctured sectors partition \(\Omega_{\eta}\) up to their boundaries. The sector angles sum to \(2 \pi N\), so \(I_{\text {ren }}(H)\) equals the sum of (4.9).

Green's identity, with \(h\) smooth on the punctured torus and \(H \in H^{1}\left(\Omega_{\eta}\right)\), gives
\[
\int_{\Omega_{\eta}} \nabla h \cdot \nabla H=-2 \pi \int_{\Omega_{\eta}} H+\sum_{i} \int_{\partial B\left(v_{i}, \eta\right)} H \partial_{\boldsymbol{n}} h .
\]
The outward hole normal gives \(\partial_{\boldsymbol{n}} h=1 / \eta+O(1)\). The zero constant term in (4.6) therefore gives
\[
\int_{\Omega_{\eta}} \nabla h \cdot \nabla H=-2 \pi \int_{\mathbb{T}} H-2 \pi N \log \eta+o(1) .
\]
Expanding \(|\nabla(h-H)|^{2}\), inserting this identity, and taking the puncture limit proves
\[
\mathcal{W}_{\mathbb{T}}(h)=-2 \pi \int_{\mathbb{T}} H-\frac{1}{2} I_{\mathrm{ren}}(H)+\frac{1}{2} \int_{\mathbb{T}}|\nabla(h-H)|^{2} .
\]
Partitioning the first two terms into sectors proves (4.11). \(\square\)

If the gradient hypotheses were unchanged but the value expansion were instead \(H=\) \(-\log r+c_{i}+o(1)\) at \(v_{i}\), the right-hand side of the last identity would contain the additional term \(2 \pi \sum_{i} c_{i}\). This explains why the zero constant term in the radial construction is part of the normalization.

For a square-torus minimizer, Lemma 4.1 supplies the compatible data with \(\Gamma=\sqrt{n} \mathbb{Z}^{2}\), \(N=n\), and \(d_{0}=d_{*}=r_{*} / 2=1 /(2 \sqrt{\pi})\). Its torus has area \(n\), so Proposition 4.3 applies with \(\mathcal{W}_{\mathbb{T}}=\mathcal{W}_{n}\). The triangular application in the next section supplies its own period and sectors and does not use a square-torus minimizer.

\subsection*{4.4 From scalar estimates to configuration bounds}

The two scalar bounds below control ordinary and signed sectors by different arguments. Once they yield an affine lower bound for each sector, the dual identity and the incidence count give the energy bound. We formulate this implication for compatible flat tori first; separation of a square-torus minimizer then removes the geometric hypotheses from the finite-volume comparison.

Lemma 4.4 (Signed endpoint parameters). Let \(K<0\) and \(d_{0}>0\). For each \(d \geq d_{0}\), let \(G(d, \cdot)\) be an even locally integrable real function on \(\mathbb{R}\), and put
\[
g_{d}(x)=\int_{0}^{x} G(d, s) \mathrm{d} s .
\]
Suppose that, for every \(d \geq d_{0}\),
\[
2 g_{d}(x) \geq K \quad(x \geq 0), \quad \int_{0}^{\infty} \max \{0,-G(d, s)\} \mathrm{d} s \leq-K .
\]
Then, for every \(d \geq d_{0}\) and every pair \(\alpha, \beta\) with \(|\alpha|,|\beta|<\pi / 2\) and \(\alpha+\beta>0\),
\[
g_{d}(d \tan \alpha)+g_{d}(d \tan \beta) \geq K .
\]
Proof. Evenness of \(G(d, \cdot)\) makes \(g_{d}\) odd. If \(\alpha, \beta \geq 0\), the first inequality in (4.12) bounds each term in (4.13) below by \(K / 2\).

If \(\alpha<0\), set
\[
u=-d \tan \alpha, \quad v=d \tan \beta .
\]
The inequality \(\alpha+\beta>0\) gives \(\beta>-\alpha>0\). Since the tangent is increasing on \((-\pi / 2, \pi / 2)\), we have \(0<u<v\). Oddness and the second inequality in (4.12) give
\[
\begin{aligned}
g_{d}(d \tan \alpha)+g_{d}(d \tan \beta) & =g_{d}(v)-g_{d}(u)=\int_{u}^{v} G(d, s) \mathrm{d} s \\
& \geq-\int_{0}^{\infty} \max \{0,-G(d, s)\} \mathrm{d} s \geq K .
\end{aligned}
\]
The case \(\beta<0\) is symmetric. Both endpoints cannot be negative because their sum is positive, so these cases are exhaustive. \(\square\)

Proposition 4.5 (From sector bounds to energy bounds). Let \(d_{0}>0\), let \(I\) be finite or countable, let \(k_{i} \geq 6\) be integers with repetitions permitted, and let \(B, D_{i} \in C^{1}((0, \infty))\) satisfy (4.3) and (4.4) with this lower distance \(d_{0}\). For every sector (4.1) with \(d \geq d_{0}\), use these same radial data in (4.5) and let \(J(S)\) be the functional (4.10). Suppose that \(K \leq 0\) and \(\lambda, \mu \in \mathbb{R}\) satisfy
\[
\begin{aligned}
J(S(d, \alpha, \beta)) \geq K & +\lambda A(S(d, \alpha, \beta)) \\
& +\mu \theta(S(d, \alpha, \beta)),
\end{aligned}
\]
for every \(d \geq d_{0},|\alpha|,|\beta|<\pi / 2\), and \(\alpha+\beta>0\).
Compatible tori. Let \(\mathbb{T}=\mathbb{R}^{2} / \Gamma\) have area \(N\), where \(N \geq 1\) is an integer. Suppose \(N\) distinct sites supply compatible periodic Voronoi data with lower edge distance \(d_{0}\) and at most \(6 N\) face-edge sectors. Their mean-zero potential (4.7) satisfies
\[
\mathcal{W}_{\mathbb{T}}(h) \geq N(6 K+\lambda+2 \pi \mu) .
\]

All square-torus configurations. Assume in addition \(d_{0} \leq d_{*}=1 /(2 \sqrt{\pi})\). For every integer \(n \geq 2\) and every configuration of \(n\) distinct points \(v_{1}, \ldots, v_{n}\) on \(T_{n}=\mathbb{R}^{2} /\left(\sqrt{n} \mathbb{Z}^{2}\right)\), let \(h\) be the mean-zero solution of
\[
-\Delta h=2 \pi\left(\sum_{i=1}^{n} \delta_{v_{i}}-1\right) .
\]
Then its puncture-first energy (1.6), with embedded and pairwise disjoint punctures, satisfies
\[
\mathcal{W}_{n}(h) \geq n(6 K+\lambda+2 \pi \mu) .
\]

More generally, if a periodic locally integrable field \(E\) on \(T_{n}\) satisfies, distributionally,
\[
\operatorname{div} E=2 \pi\left(\sum_{i=1}^{n} \delta_{v_{i}}-1\right), \quad \operatorname{curl} E=0,
\]
then \(E=-\nabla h+c\) for a constant \(c \in \mathbb{R}^{2}\), and its energy with the same punctures and counterterm obeys
\[
\mathcal{E}_{T_{n}}(E)=\mathcal{W}_{n}(h)+\frac{n}{2}|c|^{2} \geq n(6 K+\lambda+2 \pi \mu) .
\]
The energy identity remains valid after applying the same fixed orthogonal rotation to both fields.

Proof. For compatible data, the sectors have total area \(N\) and total angle \(2 \pi N\). Write \(M_{0} \leq 6 N\) for their number. Proposition 4.3 and (4.14) give
\[
\begin{aligned}
\mathcal{W}_{\mathbb{T}}(h) & \geq \sum_{S} J(S) \\
& \geq M_{0} K+\lambda N+2 \pi \mu N \\
& \geq N(6 K+\lambda+2 \pi \mu) .
\end{aligned}
\]
The last inequality uses \(M_{0} \leq 6 N\) and \(K \leq 0\); it includes \(K=0\), when both terms involving \(K\) vanish.

Now assume \(d_{0} \leq d_{*}\) and fix \(n \geq 2\). Lemma 3.1 supplies a minimizing configuration of distinct points, with potential \(h_{\text {min }}\). Lemma 3.2 separates its full periodic lift by \(r_{*}=1 / \sqrt{\pi}\). Lemma 4.1 then gives at most \(6 n\) sectors, each with edge distance at least \(d_{*} \geq d_{0}\). These are compatible data on \(T_{n}\), so (4.15) applies to \(h_{\text {min }}\). Every other distinct configuration has energy at least \(\mathcal{W}_{n}\left(h_{\min }\right)\), proving (4.16) without a separation assumption on that configuration.

Equation (2.12) applies to the displayed divergence and curl conditions and gives the constant harmonic component and its exact energy penalty. A fixed orthogonal rotation preserves the squared norm and the puncture counterterm, giving the last assertion. \(\square\)

The next section chooses particular radial data and exact constants \(K<0, \lambda, \mu\). For these data, the primitive identity (5.15) and the two scalar bounds yield
\[
J(S) \geq K+\lambda A(S)+\mu \theta(S)
\]
for every relevant sector. Proposition 5.4 applies the compatible-torus conclusion to this construction and identifies \(6 K+\lambda+2 \pi \mu\) with the triangular energy. Section 8 uses the square-torus conclusion, whose minimizer argument has already removed the separation hypothesis.

\section*{5 Calibration on the triangular cell}

We construct the radial functions used by the Voronoi test potential. The potential has the same gradient as the triangular Green function on a regular hexagon, while its energy on every other sector reduces to two scalar estimates. The continuation outside that hexagon is auxiliary; its explicit form makes those estimates accessible to interval arithmetic.

\subsection*{5.1 The local triangular Green function}

Set
\[
a=\sqrt{\frac{2}{\sqrt{3}}}, \quad p=\frac{a}{2}, \quad R_{0}=\frac{2 p}{\sqrt{3}}, \quad x_{0}=\frac{R_{0}}{2} .
\]
Thus \(p\) and \(R_{0}\) are the inradius and circumradius of the covolume-one triangular Voronoi hexagon, and \(x_{0}=p \tan (\pi / 6)\). Identify the plane with \(\mathbb{C}\), and write \(\partial_{z}=\left(\partial_{x}-i \partial_{y}\right) / 2\), with a nearest lattice point on the positive real axis. For \(m \geq 1\) put
\[
k_{m}=6 m, \quad c_{m}=\frac{1}{k_{m}} \sum_{z \in \Lambda_{\triangle} \backslash\{0\}} z^{-k_{m}} .
\]
These sums converge absolutely and are real by reflection symmetry. We also introduce an auxiliary index 0 , with \(k_{0}=6\). It is distinct from index 1 : both exponents equal 6 , but they will carry different radial functions.

Lemma 5.1. The mean-zero triangular Green function has the expansion
\[
h_{\triangle}(z)=-\log |z|+C_{\triangle}+\frac{\pi|z|^{2}}{2}+\sum_{m \geq 1} c_{m} \operatorname{Re}\left(z^{6 m}\right), \quad 0<|z|<a,
\]
where \(C_{\triangle}\) is its regular part at the origin. The series and all of its derivatives converge locally away from \(|z|=a\).

Proof. Away from the lattice, \(\Delta h_{\triangle}=2 \pi\), so \(2 \partial_{z}^{2} h_{\triangle}\) is a meromorphic elliptic function. Its double pole at each lattice point has principal part \((z-\lambda)^{-2}\). Subtract the absolutely locally convergent Weierstrass series
\[
\wp(z)=\frac{1}{z^{2}}+\sum_{\lambda \neq 0}\left((z-\lambda)^{-2}-\lambda^{-2}\right) .
\]
The difference is holomorphic and periodic, hence constant. If \(\omega=e^{\pi i / 3}\), invariance of \(h_{\triangle}\) under \(z \mapsto \omega z\) implies that its second complex derivative transforms by \(\omega^{-2}\); the same is true of \(\wp\). Their constant difference must therefore vanish. Expanding each summand for \(|z|<a\) gives
\[
\wp(z)=z^{-2}+\sum_{j \geq 1}(j+1) z^{j} \sum_{\lambda \neq 0} \lambda^{-j-2} .
\]
Rotation makes the inner sum zero unless \(j+2\) is a multiple of 6 . Twice complex differentiation of the right side of (5.3) gives this series, because \(k_{m}\left(k_{m}-1\right) c_{m}=\left(k_{m}-1\right) \sum \lambda^{-k_{m}}\). The difference is a real harmonic affine function after subtracting \(\pi|z|^{2} / 2\); rotation removes its linear part and leaves \(C_{\triangle}\). Normal convergence follows either from this power series or from the absolutely convergent lattice sums on every smaller disk. \(\square\)

\subsection*{5.2 Matching the regular hexagon}

Write \(\gamma(r)=-\log r+\pi r^{2} / 2\) for \(r>0\). We first choose the radial data on the regular hexagon, where the test potential must equal \(h_{\triangle}-C_{\triangle}\). In a sector whose outward normal is the positive real axis, the edge has distance \(p\) and the endpoint angles are \(\pm \pi / 6\). At an edge point of radius \(t=p \sec \varphi\),
\[
p+i \sqrt{t^{2}-p^{2}}=t e^{i|\varphi|} .
\]

The boundary value of the \(m\) th Green-function mode is therefore \(c_{m} t^{k_{m}} \cos \left(k_{m} \varphi\right)\). Expressing it as a function of the radius gives the polynomial
\[
V_{m}(r)=c_{m} \sum_{j=0}^{k_{m} / 2}(-1)^{j}\binom{k_{m}}{2 j} p^{k_{m}-2 j}\left(r^{2}-p^{2}\right)^{j}, \quad p \leq r \leq R_{0} .
\]
On either vertex ray, the same mode equals \((-1)^{m} c_{m} r^{k_{m}}\), since \(k_{m} \pi / 6=m \pi\). This is the radial baseline we use for that mode inside the hexagon. The correction in (4.5) then recovers the angular dependence exactly:
\[
(-1)^{m} c_{m} r^{k_{m}}+(r / t)^{k_{m}}\left(V_{m}(t)-(-1)^{m} c_{m} t^{k_{m}}\right)=c_{m} r^{k_{m}} \cos \left(k_{m} \varphi\right) .
\]
Thus the edge data \(b_{m}=V_{m}\) and the vertex-ray baseline determine the desired potential on each regular sector. Its remaining part \(\gamma\) is already radial and needs no correction there.

\subsection*{5.3 Continuation to arbitrary sectors}

Other Voronoi sectors can have edge radii below \(p\) or above \(R_{0}\). We now extend the radial data to those radii, keeping two derivatives and making the correction vanish beyond a fixed radius. The assembled potential is required to agree with \(h_{\triangle}-C_{\triangle}\) only inside the regular hexagon; the continuation is chosen for the scalar estimates, not as an extension of that Green function.

Define the clipped polynomial
\[
S(y)= \begin{cases}0, & y \leq 0 \\ 10 y^{3}-15 y^{4}+6 y^{5}, & 0<y<1, \\ 1, & y \geq 1 .\end{cases}
\]
Let \(h_{s}=3 / 40\) and \(c=3 / 50\). For \(0 \leq z \leq h_{s}\) put
\[
P(z)=z-\frac{6 z^{3}}{h_{s}^{2}}+\frac{8 z^{4}}{h_{s}^{3}}-\frac{3 z^{5}}{h_{s}^{4}}, \quad Q(z)=\frac{z^{2}}{2}-\frac{3 z^{3}}{2 h_{s}}+\frac{3 z^{4}}{2 h_{s}^{2}}-\frac{z^{5}}{2 h_{s}^{3}} .
\]
For a function \(V\) with two left derivatives at \(R_{0}\), its continuation is defined for \(r \geq R_{0}\) by
\[
(\mathcal{H} V)(r)= \begin{cases}V\left(R_{0}\right)+P\left(r-R_{0}\right) V^{\prime}\left(R_{0}\right)+Q\left(r-R_{0}\right) V^{\prime \prime}\left(R_{0}\right), & r \leq R_{0}+h_{s}, \\ V\left(R_{0}\right), & r>R_{0}+h_{s} .\end{cases}
\]
Indeed \(\left(P, P^{\prime}, P^{\prime \prime}\right)(0)=(0,1,0)\) and \(\left(Q, Q^{\prime}, Q^{\prime \prime}\right)(0)=(0,0,1)\); all six values at \(h_{s}\) vanish. Thus this operation preserves two derivatives at \(R_{0}\) and joins a constant with two derivatives at \(R_{0}+h_{s}\).

Define \(b_{0}=\gamma\) up to \(R_{0}\), continued by (5.5). For \(m \geq 1\), set \(b_{m}=V_{m}\) on \(\left[p, R_{0}\right]\) and use \(\mathcal{H} V_{m}\) above \(R_{0}\). Below \(p\) put
\[
b_{m}(r)= \begin{cases}0, & 0<r \leq p-c, \\ S((r-p+c) / c)\left(T_{0 m}+T_{1 m}(r-p)+T_{2 m}(r-p)^{2}\right), & p-c<r<p,\end{cases}
\]
where
\[
\begin{aligned}
T_{0 m} & =c_{m} p^{k_{m}}, \\
T_{1 m} & =-\frac{k_{m}\left(k_{m}-1\right)}{p} T_{0 m}, \\
T_{2 m} & =\frac{k_{m}\left(k_{m}-1\right)}{p^{2}}\left(\frac{\left(k_{m}-2\right)\left(k_{m}-3\right)}{6}-\frac{1}{2}\right) T_{0 m} .
\end{aligned}
\]

Direct differentiation of (5.4) gives \(T_{0 m}=V_{m}(p), T_{1 m}=V_{m}^{\prime}(p)\), and \(2 T_{2 m}=V_{m}^{\prime \prime}(p)\). Consequently every \(b_{i}\) is \(C^{2}\) away from the origin.

Now define
\[
U_{m}(r)=(-1)^{m} c_{m} r^{k_{m}}\left(1-S\left(\left(r-R_{0}\right) /(1 / 10)\right)\right), \quad \tau(r)=S\left(\frac{r-R_{0}-1 / 1000}{3 / 40}\right),
\]
and set
\[
\begin{aligned}
& u_{0}=(1-\tau) \gamma+\tau b_{0}, \quad u_{m}=(1-\tau) U_{m}+\tau b_{m} \quad(m \geq 1), \\
& B=\sum_{i \geq 0} u_{i}, \quad D_{i}=b_{i}-u_{i}, \quad l=R_{0}+\frac{19}{250} .
\end{aligned}
\]
Here the auxiliary mode 0 lets the radial part \(\gamma\) join its constant continuation by the same correction mechanism as the other modes. Its exponent \(k_{0}=6\) makes this correction vanish at the pole without changing the singular normalization. The coefficient estimates proved below justify the sums and their first three derivatives on every open spline interval. In particular, \(B, D_{i}\) are \(C^{2}\) and piecewise \(C^{3}\) away from zero. Near zero, \(B=\gamma+\sum_{m \geq 1}(-1)^{m} c_{m} r^{k_{m}}\); normal convergence of (5.3) therefore gives
\[
\begin{gathered}
B(r)=-\log r+O\left(r^{2}\right), \quad B^{\prime}(r)=-1 / r+O(r) \quad(r \downarrow 0), \\
D_{i}(r)=0, \quad B(r)=B(l) \quad(r \geq l) .
\end{gathered}
\]
The fixed radial data also satisfy (4.4) for every \(d_{0}>0\). Indeed, there are only finitely many retained modes, while for the omitted modes (6.4) and the vanishing of \(D_{i}\) beyond \(l\) bound the summand on \(\left[d_{0}, T_{0}\right]\) by \(\left(1+k_{i}+T_{0}\right) w_{k_{i}}\). The explicit geometric terms in (6.3) make this series summable. This conclusion uses the analytic mode bounds, not the later finite-core estimates.

For a sector with edge distance \(d\) and endpoint angles \(-\alpha<\beta\), write \(t(\varphi)=d \sec \varphi\) and use the test potential
\[
H(r, \varphi)=B(r)+\sum_{i \geq 0}\left(\frac{r}{t(\varphi)}\right)^{k_{i}} D_{i}(t(\varphi)), \quad 0<r<t(\varphi), \quad-\alpha<\varphi<\beta .
\]
At the edge its trace is \(\sum_{i} b_{i}(t)\); at a ray ending at a vertex of radius \(r_{v}\) its trace is \(B(r)+\sum_{i}\left(r / r_{v}\right)^{k_{i}} D_{i}\left(r_{v}\right)\). These expressions explain both trace matching conditions in the glued Voronoi construction.

\subsection*{5.4 The sector integral}

The following formulas separate radial integration from sector geometry. For \(t>0\) define
\[
\begin{aligned}
& B_{1}(t)=B^{\prime}(t)+1 / t, \quad S_{1}(t)=\int_{0}^{t} B(r) r d r \\
& S_{2}(t)=\int_{0}^{t}\left(-2 B_{1}(r)+r B_{1}(r)^{2}\right) d r \\
& H_{k}(t)=t^{-k} \int_{0}^{t} B_{1}(r) r^{k} d r, \quad Q_{i}(t)=t D_{i}^{\prime}(t)-k_{i} D_{i}(t) .
\end{aligned}
\]

Here \(H_{k}\) is indexed by the exponent, so the two modes with exponent six use the same \(H_{6}\). They remain separate in every sum involving \(D_{i}\). Put
\[
\begin{aligned}
f_{0}(t)= & -2 \pi\left(S_{1}(t)+t^{2} \sum_{i} \frac{D_{i}(t)}{k_{i}+2}\right) \\
& -\frac{1}{2}\left(\log t+S_{2}(t)+\sum_{i}\left(-2 D_{i}(t)+2 k_{i} D_{i}(t) H_{k_{i}}(t)\right)\right. \\
& \left.\quad+\sum_{i, j} \frac{k_{i} k_{j}}{k_{i}+k_{j}} D_{i}(t) D_{j}(t)\right), \\
e(t)= & \frac{1}{2} \sum_{i, j} \frac{Q_{i}(t) Q_{j}(t)}{k_{i}+k_{j}} .
\end{aligned}
\]
All sums here and below include index 0. The angular coefficient is nonnegative, since
\[
e(t)=\frac{1}{2} \int_{0}^{1}\left(\sum_{i} Q_{i}(t) v^{k_{i}}\right)^{2} \frac{d v}{v} \geq 0
\]

Let \(J\) denote the sector contribution to the dual energy,
\[
J=-2 \pi \int_{\text {sector }} H-\frac{1}{2} \int_{\text {sector }}^{\text {ren }}|\nabla H|^{2},
\]
where the renormalized integral adds \((\alpha+\beta) \log \eta\) before letting the radial exclusion \(\eta\) tend to zero. Then
\[
J=\int_{-\alpha}^{\beta}\left(f_{0}(d \sec \varphi)-\tan ^{2} \varphi e(d \sec \varphi)\right) d \varphi .
\]
To verify this identity, differentiate (5.9):
\[
H_{r}=-\frac{1}{r}+B_{1}(r)+\sum_{i} \frac{k_{i}}{r}(r / t)^{k_{i}} D_{i}(t), \quad H_{\varphi}=\tan \varphi \sum_{i}(r / t)^{k_{i}} Q_{i}(t) .
\]
The source integral gives \(S_{1}+t^{2} \sum_{i} D_{i} /\left(k_{i}+2\right)\). The radial square contributes \(\log t+S_{2}\), its cross terms contribute \(-2 D_{i}+2 k_{i} D_{i} H_{k_{i}}\), and its quadratic terms have coefficient \(k_{i} k_{j} /\left(k_{i}+k_{j}\right)\). Integrating the angular square gives \(\tan ^{2} \varphi \sum Q_{i} Q_{j} /\left(k_{i}+k_{j}\right)\). These are precisely (5.11). The estimates below permit termwise integration.

\subsection*{5.5 Subtracting area and angle}

Given real constants \(\lambda, \mu\), define
\[
\begin{aligned}
f(t) & =f_{0}(t)-\lambda t^{2} / 2-\mu, \quad t=\sqrt{d^{2}+s^{2}}, \\
G(d, s) & =\frac{d}{t^{2}} f(t)-\frac{s^{2}}{d t^{2}} e(t), \quad g_{d}(x)=\int_{0}^{x} G(d, s) d s \quad(d>0, x \in \mathbb{R}) .
\end{aligned}
\]
The evenness of \(G\) in \(s\) makes \(g_{d}\) odd. If \(A\) is the sector area and \(\theta=\alpha+\beta\), substitution \(s=d \tan \varphi\) in (5.13) gives
\[
J-\lambda A-\mu \theta=g_{d}(d \tan \alpha)+g_{d}(d \tan \beta) .
\]
This identity holds for signed endpoint angles; only \(|\alpha|,|\beta|<\pi / 2\) and \(\alpha+\beta>0\) are required.

