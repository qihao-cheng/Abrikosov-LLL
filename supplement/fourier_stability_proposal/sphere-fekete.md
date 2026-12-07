# From logarithmic and Riesz energies to typical spherical Voronoi cells

**Status of the logarithmic theorem, 3 November 2026.** The qualitative count on the sphere is a conditional corollary of Kitamura’s Proposition 5.1 and logarithmic endpoint together with Gruber’s Theorem 13. We located no theorem expressly stating the count with all the quantifiers below. The nonclassical input is a sharp Gaussian minorant for the unit-covolume triangular lattice, as stated in the unreviewed manuscript ②, Lemma 6.2. The deduction in §0 needs neither quantitative sign margins nor uniqueness of planar renormalized-energy minimizers. The stronger field estimates and the Riesz arguments elsewhere in this note retain their respective assumptions. This is an AI-assisted working proof pending independent mathematical review. [Theorem-by-theorem comparison](prior-art-fekete.md) · [Kitamura, §§4–6, 18](https://github.com/KitaKen1/riesz-energy-spheres/blob/c04a9e6a03da7be8247d9585237a14d918f3775d/PDF/riesz-energy-spheres.pdf) · [Gruber, §4.3](https://www.dmg.tuwien.ac.at/gruber/gruber_arbeiten/hexagon.pdf#page=12)

## Statement

On the unit sphere let \(X_N=\{y_1,\ldots,y_N\}\) consist of distinct points, \(H_N=-\sum_{i\ne j}\log|y_i-y_j|\) in chordal Euclidean distance, and \(H_N^*=\min H_N\). Suppose \(H_N(X_N)-H_N^*=o(N)\). Form ordinary spherical Voronoi cells and count their positive-length edges; this convention excludes artifacts from an arbitrary triangulation of a degenerate Delaunay face. Then the conditional conclusion is
\[
 \frac{1}{N}\#\{i:\text{the cell of }y_i\text{ has other than six edges}\}\longrightarrow0 .
\]
The microscopic length unit is \(\sqrt{4\pi/N}\). Exact elliptic Fekete configurations satisfy the assumption. No pairwise separation hypothesis is imposed on the near minimizers and no generic-position hypothesis is needed. The proportion refers to a uniformly sampled *site*. A uniform area point samples a different distribution.

**Reading routes.** Section 0 is the shortest literature deduction for the uniform log sphere. Sections 1–4 give a separate field proof useful for weighted planar energies. The subsequent tangent-process and Riesz sections keep the earlier arguments and their stronger assumptions. The final section uses exact logarithmic Fekete sets as a recovery sequence for each fixed \(0<s<2\).

The resulting Riesz statement is also for the uniform sphere: for each fixed \(0<s<2\), an \(o(N^{1+s/2})\) excess over that exponent's discrete minimum implies \(o(N)\) non-six-sided cells. Exact log minimizers give a trial sequence with the triangular Riesz next-order coefficient. This comparison uses their known separation and does not require the Riesz minimizers under study to be separated.

## 0. The finite-sphere corollary

**What we import.** Write \(\ell_N=\sqrt{N/(4\pi)}\), let \(A\) denote the unit-covolume triangular lattice, \(a=\min_{v\in A\setminus0}|v|=(2/\sqrt3)^{1/2}\), and use a profile that **includes** the diagonal,
\[
 G_N(t)=N^{-1}\sum_{i,j}e^{-\pi t\ell_N^2|y_i-y_j|^2},\qquad
 \Theta_A(t)=\sum_{v\in A}e^{-\pi t|v|^2}.
\]
Kitamura’s Prop. 5.1 assumes \(G^*(A)\) (Def. 4.1). For each \(\beta>0,\ \beta\ne1\), this requires a real Schwartz minorant \(f_\beta\le e^{-\pi\beta|\cdot|^2}\) away from zero, \(\widehat f_\beta\ge0\), and \(\widehat f_\beta(0)-f_\beta(0)=\Theta_A(\beta)-1\). Lattice contacts in ②, Lemma 6.2 give the last identity by Poisson summation. Under this hypothesis, \(\liminf_NG_N(t)\ge\Theta_A(t)\) for every **fixed** \(t>0\) along every injective sequence. No separation or uniform-in-\(t\) estimate is imposed on the sphere sites. The cap in (5.3) is fixed before \(N\to\infty\) and then shrunk, so its auxiliary scale can avoid \(\beta=1\). [Kitamura, pp. 5, 7](https://github.com/KitaKen1/riesz-energy-spheres/blob/c04a9e6a03da7be8247d9585237a14d918f3775d/PDF/riesz-energy-spheres.pdf) · [②, Lemma 6.2](https://github.com/openai/math/tree/main/preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026)

**What equality in the log integral buys.** Put \(B_N(t)=(1-e^{-Nt})/t\), the uniform spherical Gaussian background multiplied by \(N\). In Kitamura’s notation, specialized to \(d=2\),
\[
 j_N(t)=\frac{G_N(t)-B_N(t)-1+\mathbf1_{(0,1)}(t)}{t},\qquad
 j_A(t)=\frac{\Theta_A(t)-1/t-1+\mathbf1_{(0,1)}(t)}{t}.
\]
Equation (18.3) gives the exact difference \( [H_N(X)-H_N(Y)]/N=\tfrac12\int(j_N^X-j_N^Y)\,dt\) for configurations at the same \(N\). By Thm. 1.3, Lemma 3.2 and (18.3), the integral for exact minimizers tends to \(\int j_A\); hence so does the integral for every sequence with \(o(N)\) excess. Equivalently one needs only a triangular limsup for the minimum, which is also available in BS Thm. 1.5 with the normalization checked in (4) below. Lemma 6.1 gives \(j_N\ge0\) for \(t<1\) and \(j_N\ge-t^{-2}\) for \(t\ge1\). The lower bound of Prop. 5.1 and \(B_N(t)\to1/t\) imply \(\liminf j_N(t)\ge j_A(t)\) at every fixed \(t\). These endpoint and diagonal conventions allow Fatou on the whole half-line even for configurations with clusters. [Kitamura, pp. 8, 28](https://github.com/KitaKen1/riesz-energy-spheres/blob/c04a9e6a03da7be8247d9585237a14d918f3775d/PDF/riesz-energy-spheres.pdf) · [Bétermin–Sandier, Thm. 1.5](https://arxiv.org/pdf/1404.4485)

**Short-pair conclusion.** Fix \(0<b<a\). Suppose along a subsequence at least \(\rho N\) ordered non-self pairs have scaled chord length \(\ell_N|y_i-y_j|\le b\), for some \(\rho>0\). Then \(G_N(t)-1\ge\rho e^{-\pi t b^2}\). For \(t\ge1\), \(\Theta_A(t)-1\le C e^{-\pi t a^2}\), with \(C=e^{\pi a^2}(\Theta_A(1)-1)<\infty\). Choose a finite \(T\ge1\) so the former bound exceeds the latter throughout \([T,T+1]\). On this interval the limiting lower bound for \(j_N\) exceeds \(j_A\) by at least \((\rho e^{-\pi t b^2}-C e^{-\pi t a^2})/t\), whose integral is strictly positive. On the complement the original liminf comparison applies. Fatou now contradicts convergence of the log integrals. Thus each fixed subcontact threshold has \(o(N)\) ordered pairs. This is the energy-to-geometry step that the original theorem needs. It uses only non-strict planar minorization and does not assume pointwise convergence of finite spherical profiles.

**Apply the right packing theorem.** Choose \(b_N\uparrow a\) by a diagonal argument: for the \(k\)-th threshold \(b_k\uparrow a\), wait until the ordered count is at most \(N/k\) for every later \(N\). Delete all incident sites; their number is at most the ordered count. The remaining \(M=N-o(N)\) sites have geodesic separation at least \(b_N/\ell_N\), since chord distance is no greater than geodesic distance. The \(M\) open geodesic disks of radius \(r_N=b_N/(2\ell_N)\) are disjoint. Their total area fraction is \(M(1-\cos r_N)/2\to \pi a^2/4=\pi/(2\sqrt3)\). Gruber’s Thm. 13 now applies on the whole unit sphere. Its good centers, all but \(o(M)\), have a six-point ring of radius \((1+o(1))\sigma_M\) and consecutive distances \((1+o(1))\sigma_M\), with \(\sigma_M=\sqrt{8\pi/(\sqrt3 M)}\). The minimum retained separation divided by \(\sigma_M\) is at least \(1-o(1)\). Equivalently one can apply the theorem on any violating subsequence with strictly increasing \(M\); unused cardinalities can be filled by asymptotically optimal packings (Gruber, Thm. 12). Gruber states packing and covering in Thm. 13, and indicates the packing proof by analogy with the covering proof. [Gruber, Thms. 12–13 and definition, pp. 10–12](https://www.dmg.tuwien.ac.at/gruber/gruber_arbeiten/hexagon.pdf#page=11)

**Recover the original positive-length edges.** In units of \(\sigma_M\) at a good center, the six directions converge, up to rotation, to a regular ring. Their half-planes give six active edges and circumradius \(1/\sqrt3+o(1)\). Section 3 justifies this on the sphere using gnomonic coordinates. Gruber’s definition alone excludes a seventh site only out to \(1.1\); clipping could in principle occur as far out as \(2/\sqrt3+o(1)\). For a seventh retained site at radius \(u\le1.2\), separation gives \(u\ge1-o(1)\), and some ring direction is within \(\pi/6+o(1)\). Its squared distance to that ring site is at most \(u^2+1-\sqrt3\,u+o(1)<1-c\) for a fixed \(c>0\), uniformly in this range. This contradicts retained separation. More distant sites cannot clip the cell by the triangle inequality. When all deleted sites are restored, any changed good center is within \(1.2\sigma_M\) of a restored site. There are only \(O(1)\) retained centers in each such cap by disjointness of disks of radius comparable to \(\sigma_M\). Therefore restoration spoils at most \(o(N)\) good centers, regardless of clustering among the deleted sites. Adding the deleted sites themselves and Gruber’s exceptional centers still costs only \(o(N)\). The count includes only edges of positive length and directly samples sites.

## 1. An exact transfer that works for near minimizers

For each \(N\), rotate one of the sites to the north pole. Set \(n=N-1\). Translate and shrink the unit sphere by the factor \(1/2\) to the sphere of radius \(1/2\) used by Bétermin–Sandier (BS). Project the other \(n\) sites by the inverse of their stereographic map \(T\) to \(x_1,\ldots,x_n\in\mathbb R^2\). With \(V(x)=\log(1+|x|^2)\), the planar Hamiltonian is
\[
 w_n=-\sum_{i\ne j}\log|x_i-x_j|+n\sum_i V(x_i).
\]
BS Lemma 7.2 identifies \(w_n\) *exactly* with the radius-\(1/2\) spherical energy **including the deleted pole**. That energy equals the original \(H_N+N(N-1)\log 2\). The added constant applies to both minima: every spherical configuration can be rotated so that one site occupies the pole; conversely every finite planar tuple plus that pole is a spherical tuple. Therefore
\[
w_n-\min w_n=H_N-H_N^*=o(n).
\]
This circumvents any need to control the logarithmic moment at infinity of a specific near-minimizing chart. Projecting all \(N\) sites with no pole would instead give the coefficient \(N-1\) in the one-body term. [BS, §§6–7, in particular Lemma 7.2](https://arxiv.org/abs/1404.4485)

Write \(m(x)=[\pi(1+|x|^2)^2]^{-1}\). For the unit-sphere chart \(2T\) the conformal length factor is \(2/(1+|x|^2)\). Thus after the physical dilation \(\sqrt{N/(4\pi)}\) the chart dilation equals \(\sqrt{N m(x)}\), as against \(\sqrt n\) in BS's coordinates. Their ratio after matching the density is \(\sqrt{N/n}\to1\). On a compact chart a microscopic ball of fixed radius \(L\) has a rescaled Taylor error \(O_{K,L}(n^{-1/2})\); the implicit constant may grow with \(L\). The limit takes \(N\to\infty\) at fixed \(L\).

## 2. Tagged fields and equality in the lower bound

Use the potentials/fields generated by \(x_i\) in BS Theorem 6.1, and the tag distribution \(m(x)dx\). Their energy splitting has vanishing obstacle term for this full-support \(V\). For a subsequential tagged field limit \(P(dx,dE)=m(x)\,dx\,P_x(dE)\), \(P_x\) is translation invariant for almost every \(x\), and its fields belong to \(\mathcal A_{m(x)}\). Put \(M_m=\min_{\mathcal A_m}W\) in BS's puncture-first, half-Dirichlet convention (Defs. 2.1–2.4). The scaling is \(M_m=m(M_1-\frac{\pi}{2}\log m)\). Their Thm. 6.1A, the scalar expansion in 6.1C and the transfer above give, on every such subsequence,
\[
0=\lim_{n\to\infty}\frac{w_n-\min w_n}{n}
\ \ge\ \frac1\pi\int \frac{W(E)-M_{m(x)}}{m(x)}\,P(dx,dE)\ \ge\ 0 .
\]
Specifically this is the limiting integrated field excess, not a finite partition into blocks with a known error term. The integrand is nonnegative, so \(W(E)=M_{m(x)}\) almost surely under \(P\). BS defines \(W\) with centered **balls**, while the law-preserving recovery uses squares. For this equality argument, SS Proposition 4.1 states that the minimizers and minimum are independent of the admissible ball/square family. It does not identify the two energies of every individual nonminimal field. [BS, Thm. 6.1 and Remark 2.5](https://arxiv.org/abs/1404.4485) · [Sandier–Serfaty, Prop. 4.1 and Cor. 4.5, pp. 34–35](https://arxiv.org/pdf/1011.4617#page=34)

Scale each fiber to intensity one and apply the stationary zero-excess result in the shared interface, or its qualitative version in the literature audit. Its point law is supported on translates and rotations of \(A\); within each orientation the phase is uniform modulo the lattice. Back in the \(\sqrt n\)-chart, its intensity is \(m(x)\) and its lattice spacing is \(a/\sqrt{m(x)}\), \(a=(\sqrt3/2)^{-1/2}\). Different tags can have different orientation mixtures. Field convergence implies vague convergence of the positive point measures through the distributional divergence equation (the smooth rescaled background tends locally to \(m(x)\)). Positive measures converging distributionally converge vaguely. We only use this at simple limiting configurations. [Shared interface](W-stability.md) [Qualitative field argument](prior-art-fekete.md#the-extra-step-in-the-field-proof)

## 3. Why six spherical sides is a stable local property here

For a triangular lattice of spacing \(\ell\), the central cell comes from its six nearest neighbors at distance \(\ell\). Its circumradius is \(\ell/\sqrt3\). The other lattice sites have distance at least \(\sqrt3\,\ell\), so their bisectors are at least \(\sqrt3\,\ell/2>\ell/\sqrt3\) from the site. Each of the six active sides has positive length, and at every vertex precisely two independent neighbor bisectors are active. These positive margins allow small independent perturbations of a fixed sufficiently large neighborhood (for example radius \(4\ell\)) while preserving the six edges. Vague convergence of integer point measures to a simple lattice ensures one point approaches each nearby lattice point and no extra point remains in a slightly smaller patch. Hausdorff convergence without control of multiplicities would be insufficient.

For clarity, the same test applies to actual spherical edges. Chordal and geodesic Voronoi partitions coincide because one distance is strictly increasing in the other. The bisector inequality between sites \(p,q\) on the unit sphere is \((p-q)\cdot y\ge0\). For six neighbors in well-spread near-lattice directions, their hemispheres cut out a neighborhood of \(p\) of diameter \(O(\ell/\sqrt n)\) on a compact chart. To see localization, write \(y=z p+v\), \(v\perp p\). If \(z\le0\), at least one neighbor's tangent displacement has positive dot product with nonzero \(v\), violating its inequality (the antipode violates every one). If \(z>0\), use gnomonic coordinates \(v/z\). Each inequality becomes an affine half-plane, and the six outward unit normals cover all directions with a fixed positive cosine. Their offsets are \(O(\ell/\sqrt n)\), so the intersection is bounded on this scale. Rescaled coefficients converge to the planar bisectors at any tag in a compact chart. The strict side and vertex margins therefore persist. A site farther than twice the cell radius in intrinsic distance cannot clip it, by the triangle inequality. This includes the deleted north pole at compact tags as \(n\to\infty\). The argument leaves arbitrary degeneracies in the exceptional cells.

## 4. Turning area sampling into a particle count

This step matters for near minimizers, which can have a few tight clusters. Use a nonnegative smooth compactly supported tag cutoff \(\chi\), and a fixed square \(Q\) of positive area in the \(\sqrt n\)-plane. Let \(K_n(x)\) count points in \(x+Q/\sqrt n\). Against Lebesgue area,
\[
\int \chi(x)K_n(x)\,dx
=\frac{|Q|}{n}\sum_{i=1}^n\chi(x_i)+o(1)
\longrightarrow |Q|\int\chi(x)m(x)\,dx .
\tag{1}
\]
The error follows from uniform continuity of \(\chi\); weak macroscopic equidistribution follows from bounded next-order energies (BS §6.2). Equivalently sample tags with probability \(\chi dx/\int\chi\): this is a bounded continuous reweighting \(\chi/m\) of the tagged law on its compact support. For its limiting randomly shifted lattice, \(Q\)'s boundary contains no point almost surely. Thus \(K_n\) converges in law to the limiting count in \(Q\). Its expectation is the right side of (1) divided by \(\int\chi\), by stationarity and intensity \(m(x)\). The finite and limiting first moments agree. For nonnegative counts this gives uniform integrability, by convergence of all bounded truncations. No global separation estimate survives or is needed here.

Let \(D_n(x)\le K_n(x)\) count sites in that window whose *full spherical cell* fails the six-edge test. Along any convergent sequence of tags and fields with a lattice limit and no site on \(\partial Q\), the argument in §3 gives \(D_n=0\) eventually at those tags. Indeed the finitely many limiting sites in \(Q\) have protected finite patches, the chart derivatives converge at the tags, and there are no other sites in the counting window for large \(n\). One may couple a weakly converging subsequence of the tagged laws, or apply the extended continuous mapping theorem; the conclusion is \(D_n\to0\) in probability. Uniform integrability from (1) gives \(\int\chi D_n\,dx\to0\). The same averaging identity restricted to the bad sites now yields
\[
\frac1n\sum_{\text{bad }i}\chi(x_i)\longrightarrow0.
\]
Choose cutoffs equal to one on increasingly large compact sets. The remaining site fraction is bounded by the equilibrium mass of the chart tail, which tends to zero. The extra north-pole site contributes at most \(1/N\). Compactness applies on every subsequence, proving the assertion for the entire sequence. This explicit count transfer is the reason a statement about sites follows from an area-tagged field theorem.

## Rate, topology, and extensions

The result is qualitative. The finite-\(N\) liminf and recovery used above give no quantitative modulus for approximating near-minimizers by limiting laws, and the hypothesis allows the excess divided by \(N\) to tend to zero arbitrarily slowly. The planar powers of the deficit cannot by themselves be written as powers of \(N\). A rate would require a finite-size localized lower bound with an error uniform over the relevant configurations, quantitative control of root sampling, and prescribed decay of the actual excess. The Euler relation \(\sum_i(6-\deg_i)=12\) for a triangulated sphere is a signed identity and permits a large cancelling population of five- and seven-coordinated sites. Our conclusion bounds only their total fraction. It proves neither scar length nor a power law for their count.

* **Weighted planar log Fekete points.** The same proof works under the hypotheses of a published planar tagged-field lower bound and matching minimal expansion, such as the regular bulk regime of Sandier–Serfaty Thm. 2. In compact regions inside the support where \(m\) is continuous and bounded above and below by positive constants, a tagged limiting lattice is rescaled by \(\sqrt{n m(x)}\). Formula (1) transfers tagged convergence to sites. If the support boundary has equilibrium measure zero, compact exhaustion of the positive-density interior gives the same vanishing fraction globally, including for next-order near-minimizers. This assertion claims neither uniformity in arbitrary external fields nor control at a vanishing-density edge. [Sandier–Serfaty](https://arxiv.org/abs/1201.3503)
* **Spherical Riesz, \(0<s<2\).** The stereographic proof above does not transfer: the Riesz kernel acquires multiplicative factors depending on both sites. There is, however, a direct Gaussian argument in the next section. Its intermediate input is an upper bound for the **scalar** optimal energy with the precise triangular coefficient. The final section constructs this upper bound from separated log minimizers. The planar tagged-field theorem of Petrache–Serfaty alone does not supply the spherical upper bound. [Petrache–Serfaty](https://arxiv.org/abs/1409.7534)

## A direct Gaussian test for the spherical Riesz extension

Here is a separate conditional project deduction. Assume ①/②/④ as above. Only ①'s explicit Gaussian sharpness and real-space off-node positivity enter the following argument. First suppose the scalar comparison (U) below. Its coefficient agrees with the BHS lattice prediction and the dimension-two formula claimed by Kitamura's October 2026 repository. The log literature audit checked Kitamura’s Gaussian comparison and logarithmic endpoint in the manuscript. Its Riesz recovery and formalization were outside that audit. We prove the structural implication from (U), then independently construct (U) in the final section. [BHS, Conjecture 3](https://arxiv.org/abs/1202.4037) · [Kitamura, statement and verification scope](https://github.com/KitaKen1/riesz-energy-spheres)

Let \(0<s<2,\ t=s/2,\ \ell_N=\sqrt{N/(4\pi)}\), \(H_{N,s}=\sum_{i\ne j}|y_i-y_j|^{-s}\) in the ordered convention, and let \(I_s\) be the double integral of the kernel against uniform spherical probability. Set \(A_t=\pi^t/\Gamma(t)\) and \(e_A(\alpha)=\sum_{a\in A\setminus\{0\}}e^{-\pi\alpha|a|^2}\). The intermediate scalar bound, proved below, is
\[
\limsup_N\frac{\min H_{N,s}-N^2 I_s}{N\ell_N^s}
\ \le\ L_s:=A_t\int_0^\infty [e_A(\alpha)-\alpha^{-1}]\,\alpha^{t-1}d\alpha .
\tag{U}
\]
For this unit-covolume convention \(L_s\) is the analytic continuation of the Epstein sum in the distance exponent \(s\). Indeed split the Gaussian Mellin transform at 1, subtract the small-parameter term \(\alpha^{-1}\), and continue its integral \(1/(t-1)\) from \(t>1\); for \(t<1\) that same term equals \(-\int_1^\infty\alpha^{t-2}d\alpha\). Poisson summation gives \(e_A(\alpha)-\alpha^{-1}\to-1\) at zero.

**Conditional Riesz statement.** Subject to (U), every sequence with \(H_{N,s}-\min H_{N,s}=o(N\ell_N^s)\) has \(o(N)\) non-six-sided spherical Voronoi cells, with the same definition of sides as above.

**Mellin normalization.** Write \(e_N(\alpha)=N^{-1}\sum_{i\ne j}e^{-\pi\alpha\ell_N^2|y_i-y_j|^2}\). For a fixed point and a uniform random site, squared chord distance is uniform on \([0,4]\). Hence \(N\) times the mean Gaussian is \(b_N(\alpha)=(1-e^{-\alpha N})/\alpha\). The normalized excess over the continuum energy in (U), for the configuration itself, is exactly
\[
A_t\int_0^\infty [e_N(\alpha)-b_N(\alpha)]\,\alpha^{t-1}d\alpha .
\]
The restricted ambient Euclidean Gaussian is positive definite. Testing the centered signed measure (empirical probability minus uniform probability), and using rotational invariance of the uniform Gaussian integral, gives \(e_N+1-b_N\ge0\). Also \(e_N\ge0\) and \(b_N\le1/\alpha\). The integrand before the weight is thus bounded below by \(-\min(1,1/\alpha)\), integrable with the weight at both endpoints. This bounds the negative part; no uniform integrability of the entire positive tail or interchange of two untruncated limits is used. Since the full integrals are bounded above, monotonicity of \(e_N\) on \([\alpha_0/2,\alpha_0]\) gives \(\sup_N e_N(\alpha_0)<\infty\) for every fixed \(\alpha_0>0\).

**Tangent process and retained pairs.** Choose a uniform oriented frame on the sphere (Haar measure on \(\mathrm{SO}(3)\)) and use exponential coordinates about its base point, multiplied by \(\ell_N\). Restrict first to fixed compact windows, on which coordinates are single-valued for large \(N\). The expected count in a fixed ball tends to its planar area by the Jacobian \(\sin(|v|/\ell_N)/(|v|/\ell_N)\). These counts have uniformly bounded second moments. Indeed a ball containing both sites of a pair requires their scaled chord distance to be bounded by twice its fixed radius. The probability for any given site to be in this observation ball is \(O(1/N)\); the number of ordered pairs at bounded scaled distance divided by \(N\) is bounded by \(C e_N(\alpha_0)\). This proves local tightness and uniform integrability of counts, so any subsequential tangent point-process limit \(P\) has intensity one, counting possible multiplicities. The law is stationary: shift the frame center by a fixed tangent displacement \(u/\ell_N\) and parallel transport the axes along that geodesic. This is right multiplication of the uniform frame by a fixed rotation. On each compact viewing window the coordinate change tends uniformly to translation by \(-u\); the expected local counts are bounded. Thus the limit has the same law after every planar translation.

Let \(\gamma_P\) be the stationary intensity-normalized autocorrelation including the self pair; write \(e_P(\alpha)=\int k_\alpha\,d(\gamma_P-\delta_0)\). For each fixed \(\alpha\),
\[
\liminf e_N(\alpha)\ \ge\ e_P(\alpha)
\tag{2}
\]
along the chosen subsequence. To verify it, average finite ordered pairs with the first tangent site weighted by a nonnegative compactly supported smooth \(\chi\) of integral one and the displacement weighted by \(k_\alpha\) and a continuous cutoff \(0\le g_B\le1\) supported in \(B_{2B}\), equal to one on \(B_B\). In a fixed chart window the difference between tangent distance and scaled chord distance is \(o(1)\) uniformly, and the expected local pair count is bounded by the second-moment estimate above. Averaging \(\chi\) at an individual site over uniform frames gives \((1+o(1))/N\). Positivity therefore bounds this expected pair statistic above by \(e_N(\alpha)+o(1)\). For vague convergence of counting measures the cutoff pair statistic is continuous on such compact windows (subtract the self contribution, retaining off-diagonal multiplicities at a collision). Its nonnegativity and truncation give the lower limit inequality. Then \(B\to\infty\) gives (2) by monotone convergence with increasing cutoffs. All tangent tests use the same subsequential law.

**The real slack survives.** The local second-moment bounds make \(\gamma_P\) translation bounded: translate a pair-counting box and use Cauchy–Schwarz on its two endpoint counts and stationarity. The covariance of the centered random measure \(\sum\delta_p-dx\) is \(\gamma_P-dx\). It is positive definite because its convolution pairing with \(g*\tilde g\) is a variance. Its Fourier transform is a positive tempered measure. Consequently \(\int f_\alpha\,d(\gamma_P-dx)\ge0\) since \(\widehat f_\alpha\ge0\) is Schwartz. The period-one sharp baseline \(\widehat f_\alpha(0)-f_\alpha(0)=e_A(\alpha)\) now gives
\[
e_P(\alpha)-e_A(\alpha)
\ge \int (k_\alpha-f_\alpha)\,d(\gamma_P-\delta_0)\ge0.
\tag{3}
\]
Here \(\gamma_P-\delta_0\) is the positive ordered-pair measure for different labels including possible collisions. Fatou with the endpoint majorant and (2) bounds the liminf of the normalized Riesz energy below by \(L_s+A_t\int(e_P-e_A)\alpha^{t-1}d\alpha\). Input (U) and near-minimality bound the limsup by \(L_s\). Thus the last nonnegative integral is zero. At almost every positive \(\alpha\), (3) and strict positivity of \(k_\alpha-f_\alpha\) at \(b|v|^2<1\) exclude all pairs of distance less than \(a=b^{-1/2}\), including coincident labels. Stationary averaging then excludes them throughout a realization almost surely.

A separated stationary process of this intensity has the triangular configuration almost surely up to rigid motion. For a short proof, truncate each Voronoi cell at radius \(a/\sqrt3\); the cap calculation in [local-order.md](local-order.md), scaled to nearest spacing \(a\), gives area at least one. The Palm expected area of these disjoint truncated cells, multiplied by intensity one, is their covered area fraction, at most one. Equality forces the six contact directions of the hexagonal cell at almost every site (and hence all sites almost surely by stationarity). Following shared bonds generates a full triangular translate, and its covering radius excludes extra sites. Intensity one also makes the covered area fraction one, ruling out a positive-probability empty realization. This uses no hypothesis of deterministic intensity in each ergodic component.

Finally the local root-degree predicate of §3 is stable at these tangent lattices. The uniform second-moment bound transfers it to the fraction of sites using Haar averaging of a compact test of integral one about the origin. The contribution of each individual site's weight is \((1+o(1))/N\), independent of that site's position. Uniform integrability of the weighted count permits the bad-site expectation to pass to zero. This proves the conditional Riesz assertion, with no power rate in \(N\). It is independent of a conjectural classification for arbitrary Riesz extended fields. The only premise left at this step is the scalar upper bound (U); it will follow from the exact logarithmic recovery sequence below.

## Alternative log proof by a compensated Frullani integral

There is a second route to the *same logarithmic cell theorem*. Under the project's ①/②/④ assumption, it uses the Gaussian certificate from ① and the known scalar upper bound on the sphere. It does not consume the law-preserving recovery or the \(W\)-stability interface. This makes it a useful check of the first proof, and changes which steps are indispensable to the sphere application. The reduction of the scalar logarithmic problem to local Gaussians has a close precedent in Steinerberger's work. [Steinerberger](https://arxiv.org/abs/2011.04630)

In the notation of the Riesz section, set \(I_{\log}=1/2-\log 2\). Frullani's formula \(-\log u=\frac12\int_0^\infty(e^{-\pi\alpha u^2}-e^{-\pi\alpha})\,d\alpha/\alpha\) and the counts \(N-1\) versus \(N\) per site give the exact identity
\[
D_{N,0}:=\frac{H_N-N^2I_{\log}}{N}+\log\ell_N
=\frac12\int_0^\infty
  [\,e_N(\alpha)-b_N(\alpha)+e^{-\pi\alpha}\,]\,\frac{d\alpha}{\alpha}.
\tag{4}
\]
For fixed \(N\) and simple sites, the identity follows by cutoff and passage to the limit; the continuum radial integral of \(|\log r|\) is finite. The term \(+\log\ell_N\) occurs because dilating every pair by \(\ell_N\) contributes \(N(N-1)\log\ell_N\) in \(H_N\), compared with \(N^2\log\ell_N\) in the continuum reference. Positive definiteness gives the lower bound \(-1+e^{-\pi\alpha}\) near zero, and positivity of \(e_N\) gives \(-1/\alpha\) near infinity. Both are integrable against \(d\alpha/\alpha\) at their respective endpoints. The self-pair compensation at small \(\alpha\) is essential.

The corresponding lattice value is
\[
L_0=\frac12\int_0^\infty[e_A(\alpha)-\alpha^{-1}+e^{-\pi\alpha}]
                   \frac{d\alpha}{\alpha}=Z'_A(0).
\]
Indeed the continued Mellin identity above gives \(Z_A(s)+1=A_t\int_0^\infty[e_A(\alpha)-\alpha^{-1}+e^{-\pi\alpha}]\alpha^{t-1}d\alpha\). Since \(A_t/t\to1\) and the bracket is \(O(\alpha)\) at zero and \(O(1/\alpha)\) at infinity, differentiation at \(s=0\) yields the stated factor \(1/2\).

For an explicit normalization check, \(Z_A(s)=6b^{s/2}\zeta(s/2)L(s/2,\chi_{-3})\), by counting representations by the Eisenstein norm (six units). Here \(L(t,\chi_{-3})=3^{-t}[\zeta(t,1/3)-\zeta(t,2/3)]\). The classical Hurwitz values \(\zeta(0,z)=1/2-z\), \(\zeta'(0,z)=\log\Gamma(z)-\tfrac12\log(2\pi)\), and gamma reflection give
\[
Z'_A(0)=\tfrac32\log2+\log\pi-\tfrac12\log3-3\log\Gamma(1/3)
        =C_{\rm BHS}-\tfrac12\log(4\pi).
\]
Thus ④ Cor. 1.3 gives \(D_{N,0}^*\to L_0\). In fact only the limsup inequality is needed, already supplied by the **published** BS Thm. 1.5 bound \(C\le C_{\rm BHS}\). Consequently the sphere-only argument can even use ① plus this older recovery upper bound, without requiring ④'s matching lower bound. [BS, Theorem 1.5](https://arxiv.org/abs/1404.4485) · [④, Corollary 1.3](https://github.com/openai/math/tree/main/preprints/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026) · [Hurwitz special values, NIST DLMF §25.11](https://dlmf.nist.gov/25.11)

For \(H_N-H_N^*=o(N)\), (4) thus supplies bounded normalized energy and \(\limsup D_{N,0}\le L_0\). The compact tangent count bound follows just as in the Riesz proof by integrating over a fixed interval \([\alpha_0/2,\alpha_0]\). Apply (2), covariance positivity (3), and Fatou with the compensated endpoint bounds. The liminf is at least \(L_0+\tfrac12\int_0^\infty[e_P(\alpha)-e_A(\alpha)]\,d\alpha/\alpha\), whose extra term is nonnegative. It must vanish. The Palm hard-packing equality and the finite root-degree continuity argument now give \(o(N)\) exceptional spherical cells. This proof also recovers the scalar equality already claimed in ④; our target here is the typical-cell conclusion. Like the field proof, the fixed-window reasoning supplies no rate for the fraction as a function of \(N\).

## Cross-kernel recovery: exact log minimizers supply (U)

Fix \(s\in(0,2)\). For each \(N\ge3\) choose an *exact logarithmic minimizer* \(X_N^{\log}\). The known uniform separation theorem for these points gives \(\min_{i\ne j}|y_i-y_j|\ge 2/\sqrt{N-1}\) on the **unit** sphere. In particular there is a constant \(c>0\) independent of \(N\) in the microscopic scaled chord metric. This is used only for the chosen trial sequence, not for arbitrary near-minimizers whose degrees we eventually count. [Brauchart–Dragnev–Saff, *Riesz External Field Problems on the Hypersphere and Optimal Point Separation*, Prop. 15, Eq. (29), pp. 655–656, with \(\kappa_2=2\)](https://www.math.vanderbilt.edu/saffeb/texts/247.pdf#page=9)

For these configurations write
\[
g_N(\alpha)=\frac{e_N(\alpha)-b_N(\alpha)+e^{-\pi\alpha}}{\alpha},\qquad
g_A(\alpha)=\frac{e_A(\alpha)-\alpha^{-1}+e^{-\pi\alpha}}{\alpha}.
\]
We claim \(\|g_N-g_A\|_{L^1(0,\infty)}\to0\). Equation (4), the log scalar upper bound of BS and the tangent lower bound give \(\int g_N\to 2Z'_A(0)=\int g_A\). From any subsequence extract a further subsequence with one tangent law. Equations (2)–(3) on this same subsequence imply \(\liminf g_N(\alpha)\ge g_A(\alpha)\) for every fixed \(\alpha>0\). There is a common integrable lower bound \(h\) for \(g_N\), by the endpoint estimates after (4). The negative deviations \((g_A-g_N)_+\) tend pointwise to zero and are bounded by \((g_A-h)_+\in L^1\). Their integrals tend to zero. Convergence of the signed integrals makes the integrals of the positive deviations tend to zero as well. Every subsequence admits this conclusion after extraction, proving the full \(L^1\) claim. We did not differentiate a finite-\(N\) minimizing Riesz energy in its exponent or identify a log minimizer with an exact Riesz minimizer.

For each fixed \(B>1\),
\[
\left|\int_0^B [(e_N-b_N)-(e_A-\alpha^{-1})]\alpha^{t-1}d\alpha\right|
\le B^t\|g_N-g_A\|_1\longrightarrow0 .
\]
In particular the small-\(\alpha\) region causes no new infrared loss. To take \(B\to\infty\) one needs more than unweighted \(L^1\) convergence. By separation in the scaled chord metric, the number of neighbors in a ball of radius \(r\) is at most \(C(1+r)^2\), uniformly in the site and \(N\). Indeed disjoint small chordal caps about those neighbors fit in a slightly larger cap, and a unit sphere cap of chord radius \(v\le2\) has area \(\pi v^2\). The same upper bound continues to hold when the larger cap covers the whole sphere. Grouping into shells of width \(c\) and using the strict minimum distance \(c\), we obtain \(e_N(\alpha)\le C'e^{-c'\alpha}\) for \(\alpha\ge1\), independently of \(N\); \(e_A\) obeys the same type of bound. Finally \(0\le b_N\le1/\alpha\), and \(\int_B^\infty\alpha^{t-2}d\alpha=B^{t-1}/(1-t)\to0\). Thus
\[
\frac{H_{N,s}(X_N^{\log})-N^2 I_s}{N\ell_N^s}\longrightarrow L_s .
\]
Taking the infimum over configurations proves (U). Combining with the tangent lower bound proves the lattice scalar coefficient for \(0<s<2\) under the stated Gaussian input, in agreement with the previously claimed Kitamura coefficient. It also gives the stated \(o(N)\) cell count for **every** next-order Riesz near-minimizer, even when those configurations do not themselves have a uniform separation bound.

**Dependency check.** The recovery uses the known upper estimate for the *logarithmic* coefficient, the geometric separation of exact log minimizers, and the retained real slack of ①. The logarithmic equality and its \(L^1\) consequence are proved before making any Riesz recovery claim. No Riesz spherical coefficient or manifold Riesz field theorem is used to prove (U). The \(W\) route remains a separate argument for log interactions and for the GL interface. These cross-kernel deductions are project calculations, still awaiting an external mathematical review.
