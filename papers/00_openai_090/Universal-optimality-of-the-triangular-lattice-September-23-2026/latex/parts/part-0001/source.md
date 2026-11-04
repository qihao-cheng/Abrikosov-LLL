\title{
Universal optimality of the triangular lattice
}

\author{
OpenAI
}

September 23, 2026

\begin{abstract}
We prove universal energy minimality for the triangular lattice in the plane. Among locally finite configurations of centered density one, it minimizes the lower limit of centered-ball energy averages for every nonnegative completely monotone function of squared distance, including when the energy is infinite. We also prove triangular minimality for planar logarithmic and Riesz renormalized energies, with \(0<s<2\) in the Riesz case, and the corresponding jellium minima. The proof uses sharp Gaussian Fourier bounds, positive mixtures, and heat-kernel comparison.
\end{abstract}

\section*{1 Introduction}

Universal optimality asks whether one configuration minimizes an entire class of pair interactions. In the plane, the triangular lattice is the natural candidate. The problem goes beyond comparison with other lattices: a competing configuration may be nonperiodic, may contain arbitrarily close pairs, and may have very uneven local point counts. We prove the energy comparison for this full class under a single centered-density hypothesis.

Put \(b=\sqrt{3} / 2\) and let
\[
A=b^{-1 / 2}\{j(1,0)+k(1 / 2, b): j, k \in \mathbb{Z}\}
\]
be the triangular lattice of covolume one. Let \(B_{R}\) be the closed disk of radius \(R\) centered at the origin. For a locally finite configuration \(\mathcal{C} \subset \mathbb{R}^{2}\), write \(\mathcal{C}_{R}=\mathcal{C} \cap B_{R}\) and \(N_{R}=\# \mathcal{C}_{R}\). Its centered disk density is one if
\[
\frac{N_{R}}{\pi R^{2}} \longrightarrow 1 \quad(R \rightarrow \infty) .
\]
For a nonnegative interaction \(g:(0, \infty) \rightarrow[0, \infty)\), define
\[
E_{g}(\mathcal{C})=\liminf _{R \rightarrow \infty} \frac{1}{N_{R}} \sum_{\substack{x, y \in \mathcal{C}_{R} \\ x \neq y}} g\left(|x-y|^{2}\right) .
\]
The sum counts ordered pairs. Density one makes \(N_{R}\) positive for all sufficiently large \(R\), so the lower limit is well defined in \([0, \infty]\).

Theorem 1.1 (Universal energy minimality). Let \(g:(0, \infty) \rightarrow[0, \infty)\) be smooth and completely monotone, meaning that \((-1)^{r} g^{(r)}(t) \geq 0\) for every integer \(r \geq 0\) and every \(t>0\). For every locally finite configuration \(\mathcal{C} \subset \mathbb{R}^{2}\) of centered disk density one, the following equality and inequality hold in the extended nonnegative reals:
\[
E_{g}(\mathcal{C}) \geq \sum_{a \in A \backslash\{0\}} g\left(|a|^{2}\right)=E_{g}(A) .
\]

This includes every Gaussian \(g(t)=e^{-\pi \alpha t}\) with \(\alpha>0\) and every inverse power \(g(t)=t^{-p}\) with \(p>0\). The theorem permits singular potentials and divergent lattice sums, and it imposes no separation or local occupancy bound on \(\mathcal{C}\). It identifies the minimum value, not all minimizers. The comparison uses the centered-density and lower-energy formulation of Cohn et al. [8, Definitions 1.1-1.3].

\subsection*{1.1 The planar problem and its predecessors}

The lattice problem began with inverse-power interactions. For the convergent Epstein zeta sums, Rankin [29] proved the triangular minimum in a restricted exponent range, and Cassels [3] addressed the remaining range. Cassels subsequently acknowledged a gap in his proof [4]; Ennola [12] supplied a repair, and Diananda [11] simplified the needed lemmas. Together these works establish the triangular minimum among planar lattices of fixed covolume for \(g(t)=t^{-p}\) with \(p>1\). Montgomery's theta theorem gives the Gaussian minimum for every positive parameter [22, Theorem 1]. These results identify the best lattice; they leave comparison with nonlattice configurations open.

Cohn and Kumar placed this question alongside their study of universal energy minimization on spheres [7, Theorem 1.2]. Their Euclidean conjecture singled out the triangular, \(E_{8}\), and Leech lattices [7, Conjecture 9.4]. It asks for a sharp auxiliary function for each sufficiently decaying completely monotone squared-distance interaction: a Fourier lower bound that attains the lattice energy and therefore proves the comparison for periodic competitors. In dimensions 8 and 24, Cohn, Kumar, Miller, Radchenko, and Viazovska proved universal optimality and constructed sharp Gaussian bounds and Fourier interpolation formulas [8, Theorems 1.4, 1.7, and 1.9].

Several planar results address restricted competitor classes. Faulhuber et al. [14, Theorem 1.1 and Corollary 1.3] compare the triangular lattice with the honeycomb configuration, Cartesian products of one-dimensional periodic configurations, and unions of two translates of a rectangular or triangular lattice, with each class normalized to the same density. Hardin and Tenpas [15, Theorem 1] prove triangular optimality among four-point configurations modulo a fixed triangular lattice and six-point configurations modulo \(\mathbb{Z} \times \sqrt{3} \mathbb{Z}\), with the appropriate scaling and rotation of the minimizing lattice. Their completely monotone interactions satisfy a rapid-decay assumption. Leblé [19, Theorems 1-2] proves that sufficiently small bounded displacements of the triangular lattice cannot lower the energy; the permitted displacement size depends on the interaction. These restrictions are different from the centered-density hypothesis of Theorem 1.1.

Theorem 1.1 proves the positive planar universal-energy conclusion in the formulation stated above. The construction also supplies sharp auxiliary functions for every Gaussian. Integrating the resulting energy inequalities does not construct a sharp auxiliary for each mixed potential in the class required by Cohn and Kumar's conjecture. That stronger per-potential quantifier is not claimed here.

\subsection*{1.2 The Gaussian route and the interpolation problem}

The proof reduces the energy problem to a family of Fourier inequalities. We use the normalization
\[
\widehat{f}(\xi)=\int_{\mathbb{R}^{2}} f(x) e^{-2 \pi i x \cdot \xi} \mathrm{~d} x
\]
and write \(A^{*}=\left\{w \in \mathbb{R}^{2}: w \cdot a \in \mathbb{Z}\right.\) for every \(\left.a \in A\right\}\) for the dual lattice. Fix a Gaussian \(G_{\alpha}(x)=e^{-\pi \alpha|x|^{2}}\), with \(\alpha>0\). We seek a real radial Schwartz function \(f_{\alpha}\) satisfying
\[
\begin{array}{llll}
f_{\alpha} \leq G_{\alpha}, & \widehat{f}_{\alpha} \geq 0, & f_{\alpha}(a)=G_{\alpha}(a) & \\
\widehat{f}_{\alpha}(w)=0 & & (w \in A \backslash\{0\}),
\end{array}
\]
The two inequalities give a lower bound for arbitrary competitors. The contacts at the direct and dual lattice points make the bound exact on \(A\). For every competitor \(\mathcal{C}\) of centered disk density one, Section 6 proves
\[
E_{e^{-\pi \alpha t}}(\mathcal{C}) \geq \widehat{f}_{\alpha}(0)-f_{\alpha}(0)=\sum_{a \in A \backslash\{0\}} e^{-\pi \alpha|a|^{2}} .
\]
The lower bound compares the point measure in a disk with area measure in a slightly larger disk. Its error is uniform even when points cluster. The equality follows from Poisson summation on \(A\); the competitor itself need not be periodic.

Exact contacts and signs between contacts are different requirements. The first is an infinite interpolation problem. The second must hold at every radius and every Gaussian scale. Our construction separates them, then uses a quantitative correction estimate to bring them together. The normalized auxiliary theorem, Theorem 2.1, is stated after the shell and node definitions in Section 2. Its periodic set of rescaled squared radii contains all triangular-lattice shells, so the prescribed values and first derivatives (jets) supply the required contacts.

The construction has three stages. First, Section 2 encodes the periodic contact set by a sine product with double zeros. Multiplying that product by summable double-pole and simple-pole terms gives entire functions with independently specified values and slopes at the nodes. A compactly supported spectral measure represents each such cardinal function. Gaussian damping turns it into a radial Schwartz function, and transforming the Gaussian inside the integral gives its genuine Fourier transform. Combining two cardinal functions with their transformed profiles reduces the simultaneous contacts to coupled linear equations for two summable coefficient lists. The transformed jets become uniformly small at distant output nodes, regardless of the input coefficient locations.

Second, Section 3 constructs finite reference lists by positive quadrature, leaving the spectral atoms exact. It proves a uniform quadrature error and certifies explicit matrix and polynomial inequalities. These lists do not yet interpolate exactly. The available bound on the full coupled operator is also too large for a direct small-perturbation argument. Section 4 instead inverts the finite block and eliminates it; the small distant outputs make the remaining tail operator invertible. This solves all the exact interpolation equations and bounds the correction to the reference lists.

Third, Section 5 proves the signs corresponding to \(G_{\alpha}-f_{\alpha} \geq 0\) and \(\widehat{f}_{\alpha} \geq 0\). It works in the rescaled squared-radius coordinate, after removing positive Gaussian factors. The normalized difference and Fourier profile then vanish to second order at the positive nodes because of the exact value-and-slope contacts. To control them near a node, we subtract the value and linear term of each component, divide by the squared distance to the node, and then approximate the quotient by a polynomial. This keeps a small interpolation error from being divided by a vanishing square. Coefficients in the Bernstein basis bound the polynomial on whole intervals between nodes, and rectangular bounds on its parameter data cover whole parameter intervals. On the unbounded
radial tail, the signed contribution from the low-node rational terms is positive. The sum of the remaining terms has double zeros and a small second derivative. A quadratic lower bound for the sine product puts the positive part and the remainder on the same scale. Appendix A supplies the scalar bounds used in this argument and describes the accompanying interval verifier for the exact quadrature arrays. Appendix C gives a separate rational verification procedure, whose implication is conditional on its tests passing.

Section 6 converts the normalized construction into the functions \(f_{\alpha}\) above. It directly covers \(\alpha \geq 1\); a Fourier-complement construction supplies \(0<\alpha<1\). Finally, Section 7 represents each positive shift of a completely monotone potential as
\[
g(\varepsilon+t)=\int_{[0,1]} v^{t} \mathrm{~d} \rho_{\varepsilon}(v) \quad(t>0),
\]
where \(\varepsilon>0\) and \(\rho_{\varepsilon}\) is positive with total mass \(g(\varepsilon)\). The shift makes this mass finite even when \(g\) is singular at zero. For \(0<v<1\), the kernel \(v^{t}\) is a Gaussian with \(\alpha=-\log (v) / \pi\); the endpoint \(v=1\) gives the constant interaction. Fatou's lemma and Tonelli's theorem transfer the Gaussian comparisons to the mixture, and the shift is removed only in the lattice sum. This proves Theorem 1.1, including singular potentials and infinite energies.

\subsection*{1.3 Antecedents of the method}

The interpolation mechanism has substantial antecedents in the Beurling-Selberg extremal method. Cardinal formulas with squared trigonometric factors, double-pole value terms, and simple-pole derivative terms occur in the one-dimensional construction of Cohn and Kumar [7, Proposition 9.6] and in the Gaussian extremal functions of Carneiro et al. [2, Section 1, (1.2)-(1.3)]. Radchenko and Viazovska [28, Theorem 1] reconstruct even Schwartz functions on the real line from simultaneous function and Fourier data at square-root nodes. Theorems 1.7 and 1.9 of Cohn et al. [8] give radial value-and-derivative reconstruction formulas in dimensions 8 and 24. In the plane, simultaneous values and first derivatives of a radial Schwartz function and its Fourier transform on the triangular shells do not determine the function: Talebizadeh Sardari [30, Theorem 1.7] proves that infinitely many linearly independent functions have all these data zero. His proof uses periodic congruence supersets of the triangular quadratic-form values [30, Section 6.1, Lemma 6.1]. Our construction prescribes data on a periodic superset and proves uniqueness within its specified summable coefficient system. The following sections establish exact interpolation in that system and the parameteruniform planar signs.

Related Fourier sign conditions enter the sphere-packing bound of Cohn and Elkies [6]. The companion manuscript [23, Sections 2-4] develops the cardinal, Gaussian-transform, and finite sign-certification framework for a sharp planar packing bound. We adapt that framework to a continuously varying Gaussian target and establish the required energy identities, correction estimates, and signs locally. The separate atomic companion independently proves the same energy conclusion [24, Theorem 1.1]; this is not a premise of the present proof. Its auxiliary construction is compared with ours after Theorem 2.1.

The density-only linear-programming argument follows Cohn and de Courcy-Ireland [5, Proposition 2.2], whose background-measure method follows Cohn and Zhao [10, Theorem 3.3]. The latter is a packing theorem; we use the method, not its exclusion-distance hypotheses. Section 6 proves the needed statement for real even Schwartz functions with nonnegative Fourier transform. The positive-mixture representation belongs to the classical Hausdorff-Bernstein-Widder theory [1, 16, 33]; our finite-difference and moment-measure proof is given in Section 7. The lower-limit, endpoint, and infinite-energy arguments are proved there as well.

\subsection*{1.4 Renormalized and jellium consequences}

For \(0<s<2\), the raw Riesz energy with \(g(t)=t^{-s / 2}\) is infinite even on \(A\), so the comparison of raw energies does not by itself distinguish configurations in this range. Neutralized energies account for a uniform oppositely charged background. In a finite jellium system, one combines point-point, point-background, and background-background interactions; the thermodynamic jellium minimum is the large-volume limit of the minimum energy per unit volume. Renormalized energies remove the divergent self-energy of each point. Their periodic version compares configurations in a fixed torus, and their infinite-system version measures field energy per unit area. Petrache and Serfaty [27, Theorem 2] proved that the Cohn-Kumar universal-optimality conjecture implies the corresponding Coulomb and Riesz crystallization results. Their heat-kernel representation [27, Lemma 1] supplies the connection to Gaussian comparisons used here. We carry out this passage for the field functional defined in Section 8, including its normalization and periodic approximation, after completing the main theorem in Section 7.

Corollary 8.1 proves the triangular minimum for every \(0 \leq s<2\), with interaction \(-\log |x|\) at \(s=0\) and \(|x|^{-s}\) for \(0<s<2\). On each torus \(\mathbb{R}^{2} /(n A)\), the \(n^{2}\) classes of \(A /(n A)\) minimize the canonical periodic energy among all configurations of \(n^{2}\) distinct points. The lattice also minimizes the infinite-system field energy \(W_{s}\) among density-one configurations, and the ordered-pair thermodynamic jellium minimum is \(W_{s}(A) / \kappa_{s}\), where \(\kappa_{0}=2 \pi\) and \(\kappa_{s}=4 \pi\) for \(0<s<2\).

Section 8 defines these quantities with unit background and fixes the field normalization by the fundamental-solution equation. The field energy takes the centered-square upper limit at each fixed self-energy cutoff, then removes the cutoff; the infimum over compatible gradient fields is outside both limits. The proof compares heat-kernel energies for arbitrary period lattices. Appendix B constructs a sequence of square-periodic fields approaching the field infimum, so the comparison does not require a periodic approximation with prescribed triangular periods. The scalar periodic and jellium identities of Lewin et al. [20, Section VI, Theorem 2] and Lauritsen [18, Theorem II.1] then identify the thermodynamic value.

The fresh long-range conclusion here is \(0<s<2\). At \(s=0\), the corollary overlaps the independent direct logarithmic result of the Coulomb companion [25, Theorems 1.1-1.2], which uses its own field-energy normalization and proves a lower bound on square tori. The periodic assertion above concerns only the compatible triangular tori \(\mathbb{R}^{2} /(n A)\). It asserts neither uniqueness nor exclusion of defects, and makes no claim at \(s=2\) or for quantum crystallization.

\section*{2 Cardinal interpolation and Fourier transformation}

The auxiliary pair will be assembled from two summable lists of interpolation data. We first realize each list by an entire function whose values and first derivatives are determined by its coordinates. Gaussian damping then turns this function into a radial Schwartz function, and Fourier transformation gives a second kernel with rapidly decreasing jets at distant nodes. The estimates in this section apply to arbitrary summable lists, before any finite approximation is introduced.

The spectral construction adapts the cardinal-measure and Gaussian-transform method of OpenAI [23, Section 2]. The formulas and estimates needed for the present target are proved below; no packing sign bound is used.

\subsection*{2.1 Shells and interpolation nodes}

Set the construction parameters and radial coordinate as follows:
\[
b=\frac{\sqrt{3}}{2}, \quad h=\frac{2}{5}, \quad B=\frac{4}{3}=\frac{1}{b^{2}}, \quad s=b|x|^{2} .
\]
The same radial coordinate is used on the Fourier side. For the unit-covolume triangular lattice \(A\), take the basis
\[
u=\sqrt{2 / \sqrt{3}}(1,0), \quad v=\sqrt{2 / \sqrt{3}}(1 / 2, \sqrt{3} / 2) .
\]
Then
\[
b|j u+\ell v|^{2}=j^{2}+j \ell+\ell^{2} \quad(j, \ell \in \mathbb{Z}) .
\]
Modulo 3 the right side equals \((j-\ell)^{2}\), and is therefore 0 or 1. Modulo 2 it is even only when both \(j\) and \(\ell\) are even, in which case it is divisible by 4. These two restrictions give the residue classes listed below. Thus every nonzero shell belongs to the positive part of the following periodic set:
\[
\begin{gathered}
L=\{0,1,3,4,7,9\}, \quad \mathcal{Z}=12 \mathbb{Z}+L, \\
\mathcal{N}=\mathcal{Z} \cap(0, \infty), \quad \mathcal{N}_{0}=\{0\} \cup \mathcal{N} .
\end{gathered}
\]
The inclusion is strict. For example, \(24 \in \mathcal{N}\), but if \(j^{2}+j \ell+\ell^{2}=24\), the parity implication makes \(j, \ell\) even. Dividing by four gives the same quadratic form with value 6, so its two arguments are again even. The original value would then be divisible by 16, contrary to \(16 \nmid 24\). Such additional nodes will also carry prescribed interpolation data.

Let \(J\) denote rotation through a positive right angle. Since \(\operatorname{det}(u, v)=1\), the vectors \(-J v, J u\) are dual to \(u, v\). They generate \(J A\), because \(-v, u\) form another basis of \(A\). Hence \(A^{*}=J A\), so the direct and dual lattices have the same radial shells.

\subsection*{2.2 The normalized Gaussian theorem}

The Fourier transform uses the convention fixed in the introduction. The common direct and dual shell set allows us to impose contacts at every positive node of \(\mathcal{N}\). The following theorem is the auxiliary result proved in Sections 2-5.

Theorem 2.1 (Normalized Gaussian Fourier pair). For every finite real \(k \geq 2.36\), put \(T_{k}(s)=\) \(k^{-1} e^{-k(s-1)}\). There are entire functions \(H_{1}, H_{2}\), real on the real axis, and a real radial Schwartz function \(f\) on \(\mathbb{R}^{2}\) such that
\[
f(x)=e^{-\pi h b|x|^{2}} H_{1}\left(b|x|^{2}\right), \quad \widehat{f}(\xi)=e^{-\pi h b|\xi|^{2}} H_{2}\left(b|\xi|^{2}\right) .
\]
For every real \(s \geq 0\),
\[
H_{1}(s) \leq T_{k}(s), \quad H_{2}(s) \geq 0 .
\]
At every \(n \in \mathcal{N}\), the values and first derivatives satisfy
\[
\begin{gathered}
H_{1}(n)=T_{k}(n), \quad H_{1}^{\prime}(n)=T_{k}^{\prime}(n)=-e^{-k(n-1)}, \\
H_{2}(n)=H_{2}^{\prime}(n)=0 .
\end{gathered}
\]

The full parameter range \(k \geq 2.36\) and every artificial node are part of the assertion, beyond the contacts needed for the energy inequalities. The theorem asserts existence; uniqueness will be proved only in the fixed coefficient system of Proposition 4.1.

For \(\alpha \geq 1\), multiplying the pair by \(k e^{-k}\) with \(k=\pi(\alpha / b-h)\) gives a minorant of \(e^{-\pi \alpha|x|^{2}}\). A Fourier-complement construction supplies \(0<\alpha<1\). Section 6 proves this conversion and the sharp Gaussian energy comparison; Section 7 then proves Theorem 1.1.

The atomic companion [24, Sections 3-4] uses finite atomic columns, a prescribed node set omitting 24, and Gaussian damping \(h=17 / 50\). Here \(h=2 / 5\), and both jets are imposed at every positive node of the periodic superset. The common energy conclusion therefore does not identify the two auxiliary-function theorems.

\subsection*{2.3 The sine product and its node coordinates}

We now begin the construction of the theorem's pair. The first ingredient is a function with a double zero at every prescribed node. Define
\[
P(s)=\prod_{a \in L}\left(2 \sin \frac{\pi(s-a)}{12}\right)^{2}=\sum_{l=-6}^{6} P_{l} e^{i \pi t_{l} s}, \quad t_{l}=\frac{l}{6} .
\]
This is an entire trigonometric polynomial, nonnegative and 12-periodic on the real axis, with a double zero at each point of \(\mathcal{Z}\) and no other real zeros. Its Fourier coefficients are
\[
\left(P_{0}, P_{1}, \ldots, P_{6}\right)=\left(5,-1+2 i b, 1+2 i b,-2,-\frac{1}{2}+i b,-1-2 i b, 1\right), \quad P_{-l}=\overline{P_{l}} .
\]
Indeed, setting \(w=e^{i \pi s / 6}\) expresses the product as \(w^{-6} \prod_{a \in L}\left(w-e^{i \pi a / 6}\right)^{2}\). The scalar factor is one because \(\sum_{a \in L} a=24\); multiplying this degree-twelve polynomial gives (2.6).

At a node \(n \in \mathcal{N}_{0}\), write
\[
P(n+u)=Q_{n} u^{2}\left(1+D_{n} u+O\left(u^{2}\right)\right) .
\]
The periodicity of \(P\) makes \(Q_{n}, D_{n}\) depend only on the residue \(a\) of \(n\) :

\begin{tabular}[t]{|l|l|l|}
\hline \(a\) & \(Q_{n}\) & \(D_{n}\) \\
\hline 0 & \(\pi^{2} / 3\) & \(-7 \pi \sqrt{3} / 18\) \\
\hline 1 & \(\left(2 \pi^{2} / 3\right)(2-\sqrt{3})\) & \(\pi(3+\sqrt{3}) / 18\) \\
\hline 3 & \(\left(2 \pi^{2} / 3\right)(2-\sqrt{3})\) & \(-\pi(3+\sqrt{3}) / 18\) \\
\hline 4 & \(\pi^{2} / 3\) & \(7 \pi \sqrt{3} / 18\) \\
\hline 7 & \(\left(2 \pi^{2} / 3\right)(2+\sqrt{3})\) & \(-\pi(3-\sqrt{3}) / 18\) \\
\hline 9 & \(\left(2 \pi^{2} / 3\right)(2+\sqrt{3})\) & \(\pi(3-\sqrt{3}) / 18\) \\
\hline
\end{tabular}
To obtain the table, remove the vanishing sine factor and take the value and logarithmic derivative of the remaining product:
\[
Q_{a}=\left(\frac{\pi}{6}\right)^{2} \prod_{d \in L \backslash\{a\}}\left(2 \sin \frac{\pi(a-d)}{12}\right)^{2}, \quad D_{a}=\frac{\pi}{6} \sum_{d \in L \backslash\{a\}} \cot \frac{\pi(a-d)}{12} .
\]
The angle-addition formulas give the displayed entries. In particular,
\[
Q_{n}>\frac{7}{4}=1.75, \quad\left|D_{n}\right|<\frac{53}{25}=2.12 .
\]
For these strict comparisons, \(157 / 50<\pi<22 / 7\) and \(\sqrt{3}<1733 / 1000\) suffice. The smallest \(Q_{n}\) is greater than \((2 / 3)(157 / 50)^{2}(267 / 1000)>7 / 4\), while the largest \(\left|D_{n}\right|\) is \(7 \pi \sqrt{3} / 18<\) \((22 / 18)(1733 / 1000)<53 / 25\). The upper bound for \(\pi\) is proved in Section 3; the lower bound for \(\pi\) and the upper bound for \(\sqrt{3}\) are proved in Appendix A.

\subsection*{2.4 A spectral realization of summable cardinal data}

Double-pole value terms and simple-pole derivative terms are familiar from the one-dimensional constructions of Cohn and Kumar [7, Proposition 9.6] and Carneiro et al. [2, Section 1, (1.2)-(1.3)]. Here we need their planar Fourier transform and bounds uniform in the node location. A compactly supported spectral measure provides both.

A coefficient list consists of a real constant \(C\) and real pairs \(\left(c_{n}, d_{n}\right)\) for \(n \in \mathcal{N}_{0}\), with the unweighted norm
\[
\|a\|_{1}:=|C|+\sum_{n \in \mathcal{N}_{0}}\left(\left|c_{n}\right|+\left|d_{n}\right|\right)<\infty .
\]
The letter \(a\) denotes the full list. Away from the nodes, put
\[
p_{a}(s)=P(s)\left(C+\sum_{n \in \mathcal{N}_{0}}\left(\frac{c_{n}}{(s-n)^{2}}+\frac{d_{n}}{s-n}\right)\right) .
\]
We suppress the subscript when the list is understood.
Lemma 2.2 (Cardinal measure). The function in (2.10) extends to an entire function, real on the real axis, with jets
\[
p_{a}(n)=Q_{n} c_{n}, \quad p_{a}^{\prime}(n)=Q_{n}\left(d_{n}+D_{n} c_{n}\right) \quad\left(n \in \mathcal{N}_{0}\right) .
\]
There is a finite complex measure \(\mu_{a}\) on \([-1,1]\) such that
\[
p_{a}(s)=\int_{-1}^{1} e^{i \pi t s} \mathrm{~d} \mu_{a}(t) \quad(s \in \mathbb{C}),
\]
\(\mu_{a}(-E)=\overline{\mu_{a}(E)}\) for every Borel set \(E\), and
\[
\left\|\mu_{a}\right\|_{\mathrm{TV}} \leq 25|C|+36 \sum_{n \in \mathcal{N}_{0}}\left(\left|c_{n}\right|+\left|d_{n}\right|\right) .
\]
For real \(s\), the same value can be evaluated from a folded measure on \([0,1]\) :
\[
p_{a}(s)=\operatorname{Re} \int_{0}^{1} e^{i \pi t s} \mathrm{~d} \nu_{a}(t) .
\]
The atoms of \(\nu_{a}\) are \(C e_{j} P_{j}\) at \(t_{j}\), where \(e_{0}=1\) and \(e_{j}=2\) for \(1 \leq j \leq 6\). Its density on the open frequency intervals is
\[
d_{j}(t)=2 \pi \sum_{n \in \mathcal{N}_{0}} e^{-i \pi t n} \sum_{l=j}^{6}\left[-\pi c_{n}\left(t_{l}-t\right)+i d_{n}\right] P_{l} e^{i \pi t_{l} n} \quad\left(t_{j-1}<t<t_{j}\right) .
\]
The same variation bound holds for \(\nu_{a}\).
Proof. First consider one node \(n\). For \(u=s-n\) and real \(t_{l}\), direct integration gives the entire identities
\[
\begin{aligned}
\frac{e^{i \pi t_{l} u}-1}{u} & =i \pi \int_{0}^{t_{l}} e^{i \pi t u} \mathrm{~d} t, \\
\frac{e^{i \pi t_{l} u}-1-i \pi t_{l} u}{u^{2}} & =-\pi^{2} \int_{0}^{t_{l}}\left(t_{l}-t\right) e^{i \pi t u} \mathrm{~d} t .
\end{aligned}
\]

The integrals include the removable values at \(u=0\). Multiply these identities by \(P_{l} e^{i \pi t_{l} n}\) and sum over \(l\). The subtracted constant and linear terms cancel because \(P(n)=P^{\prime}(n)=0\). We therefore obtain spectral measures for the two entire node fractions in (2.10). Their negative-frequency parts are conjugate reflections of their positive-frequency parts. Folding doubles the latter parts and gives exactly (2.15). These node measures are absolutely continuous; the atoms come only from \(C P\), with the zero frequency counted once and every positive frequency counted twice.

The coefficient row in (2.6) gives \(\left(\left|P_{1}\right|, \ldots,\left|P_{6}\right|\right)=(2,2,2,1,2,1)\). The constant column consequently has variation \(\left|P_{0}\right|+2 \sum_{l=1}^{6}\left|P_{l}\right|=25\). Taking absolute values in the two integrals above gives, per unit \(c_{n}\) and \(d_{n}\), respectively,
\[
\pi^{2} \sum_{l=1}^{6} t_{l}^{2}\left|P_{l}\right|=\frac{65 \pi^{2}}{18}<36, \quad 2 \pi \sum_{l=1}^{6} t_{l}\left|P_{l}\right|=\frac{32 \pi}{3}<36 .
\]
The phases involving \(n\) have modulus one at real frequencies, so these bounds are independent of the node. They apply to the full measure and to its folded form.

For an absolutely summable list, the node measures now converge in total variation, proving (2.13). On every compact subset of the complex \(s\)-plane, \(e^{i \pi t s}\) and each of its \(s\)-derivatives are uniformly bounded for \(|t| \leq 1\). Thus the measure integral and all its derivatives are locally uniform limits of those for finite lists. On a compact set avoiding the nodes, the reciprocal factors in the cardinal sum are uniformly bounded over all \(n\), so absolute summability also gives uniform convergence of that sum there. The integral thus defines its entire extension, with the stated removals.

For a finite list, (2.7) gives (2.11): the designated double and simple fractions give the two displayed terms, while every other term vanishes to order at least two at the node. Locally uniform convergence of the functions and their derivatives passes these identities to the full list. Finally, conjugate symmetry of the measure gives reality on the real axis and the folded formula. \(\square\)

The entire extension is always the full complex integral (2.12). The real part in (2.14) is an evaluation rule for real \(s\), not a definition at complex arguments.

\subsection*{2.5 Gaussian damping and the transformed kernel}

For \(-1 \leq t \leq 1\), set
\[
z(t)=-\frac{B}{t+i h}-i h, \quad \lambda(t)=\frac{i}{b(t+i h)} .
\]
For a coefficient list \(a\), define
\[
K_{p_{a}}(s)=\int_{-1}^{1} \lambda(t) e^{i \pi z(t) s} \mathrm{~d} \mu_{a}(t) .
\]
The image of [-1, 1] under \(z\) is compact and \(\lambda\) is bounded there, so the same compact-uniform argument makes \(K_{p_{a}}\) entire. Also,
\[
\lambda(-t)=\overline{\lambda(t)}, \quad z(-t)=-\overline{z(t)} .
\]
It follows that \(K_{p_{a}}\) is real on the real axis, where
\[
K_{p_{a}}(s)=\operatorname{Re} \int_{0}^{1} \lambda(t) e^{i \pi z(t) s} \mathrm{~d} \nu_{a}(t) .
\]

Remark 2.3 (Pointwise frequency consistency). The rational formulas in (2.16) also make sense for complex \(t \neq-i h\). Since \(z(t)+i h=-B /(t+i h)\), the image avoids \(-i h\), and substitution twice gives
\[
z(z(t))=t, \quad \lambda(t) \lambda(z(t))=\frac{i}{b(t+i h)} \frac{-i(t+i h)}{b B}=1 .
\]
These are pointwise frequency and amplitude identities for the Gaussian transform. They do not define a composition of the folded real-contour integral: \(z\) does not preserve that contour, and a transformed profile has not thereby been given a cardinal measure on [-1, 1]. The involution for the radial functions follows from the genuine Fourier transform below.

Lemma 2.4 (Fourier pairs). For every coefficient list a, the radial functions \(e^{-\pi h s} p_{a}(s)\) and \(e^{-\pi h s} K_{p_{a}}(s)\) are real Schwartz functions on \(\mathbb{R}^{2}\) and are Fourier transforms of one another. Consequently, for any two lists, the entire functions
\[
H_{1}=p_{1}+K_{p_{2}}, \quad H_{2}=p_{2}+K_{p_{1}}
\]
give the real radial Schwartz Fourier pair
\[
f(x)=e^{-\pi h b|x|^{2}} H_{1}\left(b|x|^{2}\right), \quad \widehat{f}(\xi)=e^{-\pi h b|\xi|^{2}} H_{2}\left(b|\xi|^{2}\right) .
\]
Proof. For a complex parameter \(\gamma\) with \(\operatorname{Re} \gamma>0\), the Gaussian transform in dimension two, with kernel \(e^{-2 \pi i x \cdot \xi}\), is
\[
\widehat{e^{-\pi \gamma|x|^{2}}}(\xi)=\gamma^{-1} e^{-\pi|\xi|^{2} / \gamma} .
\]
For real \(\gamma>0\), squaring the Gaussian integral and using polar coordinates gives the one-dimensional value \(\gamma^{-1 / 2}\) at frequency zero. Integration by parts shows that the one-dimensional transform obeys \(F^{\prime}(\xi)=-(2 \pi \xi / \gamma) F(\xi)\). Solving this differential equation and taking the product in two coordinates proves (2.20) for positive real \(\gamma\). Both sides are holomorphic on the right half-plane; differentiation under the integral is locally justified by a polynomial times a decaying Gaussian. The identity theorem gives the complex case.

After multiplication by \(e^{-\pi h s}\), the integrand in (2.12) is a Gaussian with parameter \(\gamma=b(h-i t)=\) \(-i b(t+i h)\), whose real part is the fixed positive number \(b h\). Using \(B=1 / b^{2}\), its transform is
\[
\frac{1}{b(h-i t)} \exp \left(-\frac{\pi|\xi|^{2}}{b(h-i t)}\right)=e^{-\pi h s} \lambda(t) e^{i \pi z(t) s}, \quad s=b|\xi|^{2} .
\]
Integrating this identity against \(\mu_{a}\) proves the forward Fourier formula. The exchanges with Fourier integration, derivatives, and polynomial weights are justified uniformly: the measure is finite, the frequency interval is compact, and every differentiated real-space Gaussian is bounded by a fixed polynomial times a decaying Gaussian. On the transformed side, the real part of the Gaussian parameter is \(h /\left[b\left(h^{2}+t^{2}\right)\right]\), with a positive lower bound on [-1, 1]. The same domination applies there. Both functions are therefore Schwartz.

Fourier transformation twice reflects a Schwartz function. The functions here are radial, so reflection fixes them and proves the reverse transform. Linearity gives (2.19). \(\square\)

\subsection*{2.6 The jet operator and its distant outputs}

For a function differentiable at the positive nodes, define the jet projection
\[
(\mathcal{J} u)_{c, n}=\frac{u(n)}{Q_{n}}, \quad(\mathcal{J} u)_{d, n}=\frac{u^{\prime}(n)-D_{n} u(n)}{Q_{n}} \quad(n \in \mathcal{N}) .
\]

By Lemma 2.2, \(\mathcal{J} p_{a}\) is precisely the positive-node part of \(a\). The three remaining coordinates, in the order \(\left(c_{0}, d_{0}, C\right)\), are called the extra coordinates. They make no direct contribution to the jets at positive nodes; we will choose them in Section 3. Put
\[
S a=-\mathcal{J} K_{p_{a}} .
\]
For two full lists \(a_{1}, a_{2}\), let \(a_{i}^{+}\)denote their positive-node parts. The coupled pair (2.19) then satisfies
\[
\mathcal{J} H_{1}=a_{1}^{+}-S a_{2}, \quad \mathcal{J} H_{2}=a_{2}^{+}-S a_{1} .
\]
Thus the interpolation problem asks for these two expressions to equal \(\mathcal{J} T_{k}\) and zero, respectively. This explains the minus sign in the definition of \(S\). The next estimates bound the transformed contribution, especially at distant output nodes, uniformly in the locations of the input coefficients.

The same letter \(S\) denotes its restriction to positive-node inputs with zero extras. Subscripts specify input and output restrictions. All list norms are unweighted sums of absolute values, including the sum of the norms on a pair of lists; operator norms are induced by them. A finite matrix therefore has the maximum absolute column-sum norm.

Lemma 2.5 (Kernel and tail bounds). For \(0 \leq t \leq 1\),
\[
|\lambda(t)|<3, \quad|z(t)| \leq \frac{44}{15}<3, \quad \pi \operatorname{Im} z(t)>.187 .
\]
The last quantity exceeds . 70 when \(0 \leq t \leq 5 / 6\). On \(5 / 6 \leq t \leq 1\), the sharper bounds are
\[
|\lambda(t)|<1.25, \quad|z(t)|<1.32, \quad \pi \operatorname{Im} z(t)>.187+2.48(1-t) .
\]
The operator \(S\), with extra input coordinates included if desired, maps coefficient lists boundedly to positive-node \(\ell^{1}\) lists and has norm less than 4000. More precisely, if
\[
w \geq \sum_{n \in \mathcal{N}_{0}}\left(\left|c_{n}\right|+\left|d_{n}\right|\right), \quad c \geq|C|,
\]
then for every positive integer \(r\),
\[
\sum_{\substack{n \in \mathcal{N} \\ n \geq r}}\left(\left|(S a)_{c, n}\right|+\left|(S a)_{d, n}\right|\right) \leq U_{r}(w, c):=800(w+c) \frac{e^{-.70 r}}{1-e^{-.70}}+5.3\left(\frac{2.54 w}{r}+2 c\right) \frac{e^{-.187 r}}{1-e^{-.187}} .
\]
For several lists, the same formula bounds the sum of their tail outputs when \(w, c\) bound the corresponding sums of input coefficients.

Proof. Write \(q(t)=\pi \operatorname{Im} z(t)\) within this proof. Direct calculation gives
\[
\begin{aligned}
|\lambda(t)| & =\frac{1}{b \sqrt{t^{2}+h^{2}}}, \\
|z(t)|^{2} & =h^{2}+\frac{B^{2}-2 B h^{2}}{t^{2}+h^{2}}, \\
q(t) & =\pi h\left(\frac{B}{t^{2}+h^{2}}-1\right) .
\end{aligned}
\]
Since \(B>2 h^{2}\), all three expressions decrease for \(t \geq 0\). At zero, \(|\lambda|=5 / \sqrt{3}<3\) and \(|z|=44 / 15\). At the other relevant endpoints,
\[
q(1)=\frac{26 \pi}{435}>.187, \quad q(5 / 6)=\frac{862 \pi}{3845}>.70,
\]
and
\[
|\lambda(5 / 6)|=\frac{60}{\sqrt{2307}}<\frac{5}{4}, \quad|z(5 / 6)|^{2}=\frac{33476}{19225}<\left(\frac{33}{25}\right)^{2} .
\]
Finally,
\[
-q^{\prime}(t)=\frac{2 \pi h B t}{\left(t^{2}+h^{2}\right)^{2}} .
\]
The function \(t /\left(t^{2}+h^{2}\right)^{2}\) decreases for \(t>h / \sqrt{3}\). Its value at the last endpoint therefore gives \(-q^{\prime}(t) \geq 2000 \pi / 2523>2.48\) throughout [5/6, 1]. Integrating from \(t\) to 1 proves the last inequality in (2.24). All strict numerical comparisons here follow from \(157 / 50<\pi<22 / 7\) and squaring the positive rational bounds.

One unit of spectral variation at frequency \(t\) contributes at most
\[
\frac{|\lambda(t)|}{Q_{n}}\left(1+\left|D_{n}\right|+\pi|z(t)|\right) e^{-q(t) n}
\]
to the sum of the two absolute jet coordinates at \(n\). By (2.9), its prefactor is less than 22 globally and less than 5.3 on the last interval, since
\[
\frac{3(1+2.12+3 \pi)}{1.75}<22, \quad \frac{1.25(1+2.12+1.32 \pi)}{1.75}<5.3 .
\]
The variation bound is at most \(36\|a\|_{1}\). Summing (2.26) over all positive integers, a superset of the positive nodes, therefore gives
\[
\|S\| \leq \frac{22 \cdot 36}{e^{.187}-1}<4000 .
\]
For the final comparison, \(e^{.187}-1>.187+(.187)^{2} / 2>.198\).
For the sharper tail, split the folded measure into [0, 5/6] and (5/6, 1], assigning the atom at 5/6 to the first part. The first part has variation at most \(36 w+25 c\). Its contribution to the row pair at \(n\) is therefore at most
\[
22(36 w+25 c) e^{-.70 n} \leq 800(w+c) e^{-.70 n} .
\]
On the last open frequency interval, only \(l=6\) remains in (2.15). Here \(\left|P_{6}\right|=1\) and \(\pi(1-t) \leq\) \(\pi / 6<1\), so the density has absolute value at most \(2 \pi w\). The only atom in (5/6, 1] is the one at 1, of mass \(2 C\). This part contributes at most
\[
5.3 e^{-.187 n}\left(2 \pi w \int_{5 / 6}^{1} e^{-2.48 n(1-t)} \mathrm{d} t+2 c\right) \leq 5.3 e^{-.187 n}\left(\frac{2.54 w}{n}+2 c\right),
\]
because \(2 \pi / 2.48<2.54\). Summing over the integers \(n \geq r\) and using \(1 / n \leq 1 / r\) proves (2.25). Only absolute-value sums were used, so the same argument applies to several lists with their summed inputs. \(\square\)

The same estimates control every derivative. If \(V=25|C|+36 \sum_{n}\left(\left|c_{n}\right|+\left|d_{n}\right|\right)\), then for every integer \(j \geq 0\) and real \(s \geq 0\), differentiation of the spectral integrals gives
\[
\left|p_{a}^{(j)}(s)\right| \leq \pi^{j} V, \quad\left|K_{p_{a}}^{(j)}(s)\right| \leq 3(3 \pi)^{j} e^{-.187 s} V .
\]
Keeping the two frequency ranges separate as above gives, for \(s>0\),
\[
\left|K_{p_{a}}^{(j)}(s)\right| \leq 3(3 \pi)^{j}(36 w+25 c) e^{-.70 s}+1.25(1.32 \pi)^{j}\left(\frac{2.54 w}{s}+2 c\right) e^{-.187 s} .
\]
In particular, the jet, tail, and derivative bounds are uniform in the input node locations and require no finite-support assumption.

\section*{3 Positive quadrature and finite data}

The spectral formulas of Section 2 turn coefficient lists into genuine Fourier pairs. We now construct ten pairs of finite coefficient columns. Their linear combinations will approximate the two lists required by the coupled jet equations. The columns are fixed; only the coefficients of the combination vary with the Gaussian parameter. We control the construction in two ways: a uniform quadrature estimate bounds the error from replacing the six density integrals by finite sums, and finite interval comparisons establish the norm and sign bounds for the columns. Section 4 then corrects the lists to exact interpolation, and Section 5 uses these bounds to prove the signs.

All terminating decimals in this section denote exact rational numbers. For a real matrix, \(\|A\|\) is its maximum absolute column sum. A column has its \(\ell^{1}\) norm, denoted \(\|v\|_{1}\). Matrix products below are ordinary products, without complex conjugation.

\subsection*{3.1 A positive rule for the six density integrals}

Set
\[
M=168, \quad \mathcal{F}=\mathcal{N} \cap[1, M], \quad N=384 .
\]
There are 84 nodes in \(\mathcal{F}\) : each of the fourteen successive blocks of twelve positive integers contains six permitted residues. A finite positive-node list has 168 coordinates, first all \(c_{n}\) and then all \(d_{n}\), with \(n\) increasing in each group. We append the extra coordinates \(e=\left(c_{0}, d_{0}, C\right)\) in that order. Thus the complete finite input space has 171 coordinates.

The folded spectral measure in Lemma 2.2 has a density on each interval \(((j-1) / 6, j / 6)\) and seven atoms at \(t_{j}=j / 6\). We leave the atoms unchanged. On each density interval define
\[
\begin{array}{ll}
\alpha_{v}=\frac{v+1 / 2}{N}, & \tau_{j v}=\frac{2 j-1+\cos \left(\pi \alpha_{v}\right)}{12}, \\
o_{v}=\frac{1}{N}\left(1-2 \sum_{a=1}^{N / 2-1} \frac{\cos \left(2 a \pi \alpha_{v}\right)}{4 a^{2}-1}\right), & 0 \leq v<N, \quad 1 \leq j \leq 6 .
\end{array}
\]
The replacement of the density integral is the sum of masses \(o_{v} d_{j}\left(\tau_{j v}\right) / 6\). Since \(0<\pi \alpha_{v}<\pi\), every quadrature point lies inside its frequency interval. This is the first Fejér rule described by Waldvogel [32, Section 2], divided by two so that its weights on [-1, 1] approximate the average rather than the integral of mass two. We prove the exactness and positivity needed for this normalization.

Put \(\theta_{v}=\pi(v+1 / 2) / N\). For \(1 \leq l \leq 2 N-1\), the finite identity
\[
\sum_{v=0}^{N-1} \cos ((v+1 / 2) t)=\frac{\sin (N t)}{2 \sin (t / 2)}
\]
at \(t=l \pi / N\) gives \(N^{-1} \sum_{v} \cos \left(l \theta_{v}\right)=0\). Applying the product-to-sum formula, for \(1 \leq l \leq N-1\) and \(1 \leq a \leq N / 2-1\) we obtain
\[
\frac{1}{N} \sum_{v=0}^{N-1} \cos \left(l \theta_{v}\right) \cos \left(2 a \theta_{v}\right)= \begin{cases}1 / 2, & l=2 a, \\ 0, & l \neq 2 a .\end{cases}
\]
Consequently
\[
\sum_{v=0}^{N-1} o_{v} \cos \left(l \theta_{v}\right)=\left\{\begin{array}{ll}
1, & l=0, \\
0, & l \text { odd }, \\
1 /\left(1-l^{2}\right), & l>0 \text { even },
\end{array} \quad 0 \leq l \leq N-1 .\right.
\]

Let \(C_{l}\) be the Chebyshev polynomial defined by \(C_{l}(\cos \theta)=\cos (l \theta)\). These values equal \(\frac{1}{2} \int_{-1}^{1} C_{l}(x) \mathrm{d} x\), as follows by substituting \(x=\cos \theta\). The polynomials \(C_{0}, \ldots, C_{N-1}\) span all polynomials of degree at most \(N-1\), so the rule is exact through degree 383. Moreover,
\[
\sum_{a=1}^{N / 2-1} \frac{2}{4 a^{2}-1}=1-\frac{1}{N-1}
\]
by telescoping. Since every cosine is at most one, this identity and the case \(l=0\) above prove
\[
o_{v} \geq \frac{1}{N(N-1)}>0, \quad \sum_{v=0}^{N-1} o_{v}=1 .
\]
The substitution \(t=(2 j-1+x) / 12\) changes the average rule on [-1, 1] into the weights \(o_{v} / 6\) on the \(j\) th frequency interval. Each interval therefore has total weight 1/6, and all six together have total weight one.

A tilde will denote this replacement of the density integrals. In particular, \(\widetilde{p}\) and \(\widetilde{K}_{p}\) are finite sums. The functions ultimately used in the Fourier pair remain \(p\) and \(K_{p}\) with their exact spectral integrals; the following lemma quantifies the difference.

Lemma 3.1 (Quadrature error for scaled moments). Let \(p\) and \(K_{p}\) be the exact direct and transformed functions for one basis input among the 171 coordinates \((\mathcal{F}, e)\). For every integer \(a \geq 0\), real \(0 \leq m \leq 168\), and real \(|y| \leq 3 / 2\), the replacement (3.1), with all atoms kept exactly, changes each of
\[
\frac{y^{a}}{a!} p^{(a)}(m), \quad \frac{y^{a}}{a!} K_{p}^{(a)}(m)
\]
by less than \(10^{-31}\) in absolute value.
Proof. We first bound each analytic integrand on a disk twice as wide as its real integration interval. We then use polynomial exactness and positivity to turn one Taylor remainder bound into a quadrature error bound. The estimates are uniform in the derivative order.

For the \(j\) th density piece in (2.15), put \(u=(2 j-1) / 12\) and consider \(|t-u| \leq 1 / 6\). On this disk, \(|t| \leq 13 / 12<1.1\). The pole \(-i h\) of \(z\) and \(\lambda\) lies outside, and
\[
|\lambda(t)| \leq \frac{1}{b(h-1 / 6)}<5, \quad|z(t)| \leq \frac{B}{h-1 / 6}+h=\frac{214}{35}<6.2 .
\]
Inversion sends the disk centered at \(u+i h\) with radius 1/6 to the disk centered at \((u-i h) /\left(u^{2}+\right.\) \(\left.h^{2}-1 / 36\right)\) with radius \((1 / 6) /\left(u^{2}+h^{2}-1 / 36\right)\). Thus
\[
\operatorname{Im} z(t) \geq \frac{B(h-1 / 6)}{u^{2}+h^{2}-1 / 36}-h \geq-\frac{1402}{17505}>-.081 .
\]
The middle expression decreases as \(u\) increases, so its minimum among the six disks occurs at \(u=11 / 12\).

For positive indices, the moduli of the coefficients in (2.6) are (2,2,2,1,2,1). Hence
\[
\sum_{l=1}^{6}\left|P_{l}\right|=10, \quad \sum_{l=1}^{6} t_{l}\left|P_{l}\right|=\frac{16}{3} .
\]

For a \(c_{n}\) basis column, the density on the disk has modulus at most
\[
2 \pi^{2} e^{\pi n / 6} \sum_{l=j}^{6}\left|P_{l}\right|\left(t_{l}-u+1 / 6\right) \leq \frac{37 \pi^{2}}{3} e^{\pi M / 6}<220 e^{\pi M / 6} .
\]
The last sum is bounded by \(16 / 3+(1 / 12) 10=37 / 6\); the first disk gives the largest possible added term. For a \(d_{n}\) column the smaller bound \(20 \pi e^{\pi M / 6}\) suffices. These arguments include \(n=0\). The constant column has only atoms, so it has no quadrature error.

The direct scaled kernel factor satisfies
\[
\left|e^{i \pi t m}\right| \frac{|i \pi t y|^{a}}{a!} \leq e^{\pi M / 6} e^{1.65 \pi},
\]
and the transformed factor satisfies
\[
\left|\lambda(t) e^{i \pi z(t) m}\right| \frac{|i \pi z(t) y|^{a}}{a!} \leq 5 e^{.081 \pi M} e^{9.3 \pi} .
\]
Here \(x^{a} / a!\leq e^{x}\) for \(x \geq 0\) removes all dependence on \(a\). The resulting direct and transformed integrand bounds are respectively
\[
220 e^{\pi M / 3+1.65 \pi}, \quad 1100 e^{\pi M / 6+.081 \pi M+9.3 \pi} .
\]
For completeness, the elementary estimates used to bound these two numbers need no matrix or interval computation. Polynomial division gives
\[
0<\int_{0}^{1} \frac{x^{4}(1-x)^{4}}{1+x^{2}} \mathrm{~d} x=\frac{22}{7}-\pi .
\]
The positive exponential series, whose tail after degree six is bounded by a geometric series of ratio 1/8, gives
\[
e<\sum_{j=0}^{6} \frac{1}{j!}+\frac{1}{7!(1-1 / 8)}=\frac{95901}{35280}<\frac{2719}{1000} .
\]
With \(M=168\), the two exponents above are less than 182 and 160, respectively, after using \(\pi<22 / 7\). The exact rational comparisons
\[
220(2719 / 1000)^{182}<10^{83}, \quad 1100(2719 / 1000)^{160}<10^{83}
\]
therefore bound both analytic integrands by \(10^{83}\). This is the degree-six elementary route for the present allowance; it is separate from the scalar method developed in Appendix A.

The actual interval is \(|t-u| \leq 1 / 12\), half the disk radius. Cauchy's coefficient estimate bounds the Taylor tail after degree 383 there by
\[
10^{83} \sum_{r=384}^{\infty} 2^{-r}=2 \cdot 10^{83} 2^{-384} .
\]
The degree-383 polynomial is integrated exactly. Both integration and quadrature are positive functionals of total mass one when the six intervals are combined, by (3.2). Applying each to the tail thus bounds their difference by
\[
4 \cdot 10^{83} 2^{-384}<10^{-31} ;
\]
the final comparison is the integer inequality \(4 \cdot 10^{114}<2^{384}\). Taking real parts cannot enlarge the error, and no atom was changed. \(\square\)

\subsection*{3.2 Masses and transformed jets}

The quadrature is now both specified and controlled. We next express it as matrix multiplication, so that every entry of the finite construction is determined by the formulas already given. The mass matrix \(W\) has \(6 N=2304\) quadrature rows in lexicographic \((j, v)\) order, followed by the seven atom rows in increasing \(j\) order; its 171 columns use the coordinate order specified above. For \(t=\tau_{j v}\) and \(n \in \mathcal{F} \cup\{0\}\), set
\[
\begin{array}{ll}
W_{(j, v), c_{n}}=-\frac{2 \pi^{2} o_{v}}{6} e^{-i \pi t n} \sum_{l=j}^{6}\left(t_{l}-t\right) P_{l} e^{i \pi t_{l} n}, & \\
W_{(j, v), d_{n}}=\frac{2 \pi i o_{v}}{6} e^{-i \pi t n} \sum_{l=j}^{6} P_{l} e^{i \pi t_{l} n}, & W_{(j, v), C}=0 .
\end{array}
\]
At atom \(j\), only the constant column is nonzero: \(W_{\text {atom }(j), C}=e_{j} P_{j}\), where \(e_{0}=1\) and \(e_{j}=2\) for \(j>0\). These are exactly the folded masses of Lemma 2.2.

For the tuple \(t\) of all 2311 mass points, define the row vectors
\[
\begin{aligned}
& F_{a}(m, y ; t)=e^{i \pi t m} \frac{(i \pi y t)^{a}}{a!}, \\
& G_{a}(m, y ; t)=\lambda(t) e^{i \pi z(t) m} \frac{(i \pi y z(t))^{a}}{a!} .
\end{aligned}
\]
For a real coefficient column \(A\), the real parts of \(F_{a} W A\) and \(G_{a} W A\) are the order- \(a\) derivatives at \(m\) of its direct and transformed finite sums, multiplied by \(y^{a} / a!\). This follows by differentiating each finite exponential sum. It fixes, in particular, the absence of conjugation in these products.

Apply the jet projection of (2.21) to the transformed sums and write
\[
\left(\widetilde{S}_{\mathcal{F} \mathcal{F}}, \widetilde{S}_{\mathcal{F} e}\right)=-\mathcal{J}_{\mathcal{F}} \widetilde{K}, \quad D=\widetilde{S}_{\mathcal{F} \mathcal{F}} .
\]
Thus \(D\) is a 168 × 168 matrix; it is distinct from the scalar node constants \(D_{n}\). Explicitly, if \(a_{n}=\operatorname{Re}\left(G_{0}(n, 1) W\right)\) and \(b_{n}=\operatorname{Re}\left(G_{1}(n, 1) W\right)\), the \(c_{n}\) and \(d_{n}\) rows of the full projected matrix are
\[
-a_{n} / Q_{n}, \quad\left(D_{n} a_{n}-b_{n}\right) / Q_{n},
\]
respectively. The bounds in (2.9) ensure that these denominators are positive.

\subsection*{3.3 Target data and finite reference columns}

The ten data coordinates encode the target jets at the first five positive nodes. Define
\[
\left(n_{1}, \ldots, n_{5}\right)=(1,3,4,7,9), \quad v_{j}=e^{-k\left(n_{j}-1\right)}, \quad q(k)=\left(v_{1}, \ldots, v_{5}, v_{1} / k, \ldots, v_{5} / k\right)^{t} .
\]
The first five coordinates are \(-T_{k}^{\prime}\left(n_{j}\right)\) and the last five are \(T_{k}\left(n_{j}\right)\). We will convert these values and slopes to cardinal coordinates with the jet projection \(\mathcal{J}\). In the cardinal formula, \(c_{0}, d_{0}\) determine the value and slope of the direct profile \(p\) at the origin, while \(C\) multiplies \(P\) and supplies the constant term in the later rational tail comparison. These three coordinates leave all direct positive-node jets unchanged, but alter the transformed contribution. We fix them first; Section 4 will correct the positive-node coefficients to impose all contacts of the coupled pair. We choose the following values,
whose suitability will be established by the norm and sign estimates below. In the order of list 1 followed by list 2, they are
\[
E(k)=\left(\begin{array}{c}
.567 \\
.250 \\
-.0074 \\
0 \\
-.209 \\
.0096
\end{array}\right)+\frac{1}{k}\left(\begin{array}{c}
-.976 \\
.408 \\
.0115 \\
1 \\
.938 \\
-.017
\end{array}\right) .
\]
Let \(E_{1}, E_{2}\) be \(3 \times 10\) matrices. Their first columns are the first and last three entries, respectively, of the first vector in (3.5); their sixth columns use the corresponding entries of the second vector, and all other columns vanish. Since \(v_{1}=1\), the stack of \(E_{1} q(k)\) and \(E_{2} q(k)\) is exactly \(E(k)\).

Define a 168 × 10 matrix \(Y\) by the following nonzero entries, for \(1 \leq j \leq 5\) :
\[
Y_{d_{n_{j}}, j}=-\frac{1}{Q_{n_{j}}}, \quad Y_{c_{n_{j}}, j+5}=\frac{1}{Q_{n_{j}}}, \quad Y_{d_{n_{j}}, j+5}=-\frac{D_{n_{j}}}{Q_{n_{j}}} .
\]
Then \(Y q(k)\) is the jet projection of \(T_{k}\) at these five nodes and is zero at the other nodes of \(\mathcal{F}\). The remaining target jets are small; Section 4 will include them in the correction.

To see which equations the finite columns must approximate, write \(A_{1}, A_{2}\) for their unknown positive-node parts, each a \(168 \times 10\) matrix. The coupled jet identities from Section 2, with integrals replaced by quadrature and target data replaced by \(Y\), give
\[
A_{1}-D A_{2}=Y+\widetilde{S}_{\mathcal{F} e} E_{2}, \quad A_{2}-D A_{1}=\widetilde{S}_{\mathcal{F} e} E_{1} .
\]
Each right side contains the other list's extras because the transformed function in \(H_{i}\) comes from that other list. Denote these right sides by \(g_{1}, g_{2}\). Adding and subtracting the equations gives
\[
(I-D)\left(A_{1}+A_{2}\right)=g_{1}+g_{2}, \quad(I+D)\left(A_{1}-A_{2}\right)=g_{1}-g_{2} .
\]
We use finite geometric sums in place of the two inverses and define
\[
\begin{aligned}
g_{1} & =Y+\widetilde{S}_{\mathcal{F} e} E_{2}, & g_{2} & =\widetilde{S}_{\mathcal{F} e} E_{1}, \\
V_{+} & =\sum_{j=0}^{511} D^{j}, & V_{-} & =\sum_{j=0}^{511}(-D)^{j}, \\
X_{1 \mathcal{F}} & =\frac{1}{2}\left(V_{+}\left(g_{1}+g_{2}\right)+V_{-}\left(g_{1}-g_{2}\right)\right), & & \\
X_{2 \mathcal{F}} & =\frac{1}{2}\left(V_{+}\left(g_{1}+g_{2}\right)-V_{-}\left(g_{1}-g_{2}\right)\right), & X_{i} & =\binom{X_{i \mathcal{F}}}{E_{i}}
\end{aligned} \quad(i=1,2) .
\]
The identities \((I-D) V_{+}=(I+D) V_{-}=I-D^{512}\) show that the error in these equations is controlled by \(D^{512}\). Its bound, and the passage back to the exact integrals, are proved in Section 4. Each \(X_{i}\) has 171 rows and ten columns; the reference list for a given \(k\) will be \(X_{i} q(k)\). A column is extended by zero beyond \(M\) when regarded as a full list. For any such matrix \(X\), the row functions \(p_{X}\) and \(K_{X}\) have \(j\) th components \(p_{(X)_{j}}\) and \(K_{p_{(X)} j}\); the same convention applies to finite sums and derivatives. Although the reference lists have finite support, their profiles \(p_{X_{i} q(k)}\) and \(K_{p_{X_{i} q(k)}}\) use the exact spectral integrals. The tilde profiles replace those integrals by the quadrature rule when constructing finite moment rows.

The remaining finite bounds have three roles. Bounds on powers of \(D\) and the sums \(V_{+}, V_{-}\) will control the finite inverse in Section 4, while column norms will control the size of the reference
lists and their interpolation residual. Half-gap and tail inequalities formed from the reference columns will supply quantitative margins in the proof of \(T_{k}-H_{1} \geq 0\) and \(H_{2} \geq 0\). Section 5 will compare these inequalities with the exact pair, accounting for the interpolation correction and the approximation errors. We next construct the rows for those sign inequalities.

\subsection*{3.4 Containing parameter boxes}

The data vector \(q(k)\) lies on a one-dimensional curve. To obtain lower bounds uniform in \(k\), we place each part of that curve in a rectangular box. The endpoints are
\[
\text { 2.36, } \quad 2.65, \quad 3.2, \quad 4, \quad 6, \quad \infty \text {. }
\]
For a real row \(l=\left(a_{1}, \ldots, a_{5}, b_{1}, \ldots, b_{5}\right)\) and consecutive endpoints \(K, J\), define
\[
[l]_{K, J}=\min _{x \in\{1 / K, 1 / J\}}\left(a_{1}+x b_{1}+\sum_{j=2}^{5} \min _{H \in\{K, J\}}\left\{\left(a_{j}+x b_{j}\right) e^{-H\left(n_{j}-1\right)}\right\}\right) .
\]
At \(J=\infty\), the conventions are \(1 / J=0\) and \(e^{-J\left(n_{j}-1\right)}=0\) for \(j>1\).
Lemma 3.2 (Containing parameter boxes). Let \(K, J\) be consecutive endpoints in the displayed list. For every real row \(l\) as above and every finite \(k\) with \(K \leq k \leq J\), where the upper inequality is omitted if \(J=\infty\), one has \(l q(k) \geq[l]_{K, J}\).

Proof. Write \(x=1 / k\) and \(w_{j}=e^{-k\left(n_{j}-1\right)}\) for \(j=2, \ldots, 5\). The physical vector lies in the box
\[
x \in[1 / J, 1 / K], \quad w_{j} \in\left[e^{-J\left(n_{j}-1\right)}, e^{-K\left(n_{j}-1\right)}\right] .
\]
On this larger box the expression \(a_{1}+x b_{1}+\sum_{j=2}^{5}\left(a_{j}+x b_{j}\right) w_{j}\) is affine in each variable while the others are fixed. Its minimum therefore occurs at a vertex. First minimizing each \(w_{j}\) and then the single shared \(x\) gives exactly (3.7). This is a containing-box bound, not sampling of the curve \(q(k)\). \(\square\)

\subsection*{3.5 Polynomial rows on the half-gaps}

We now construct the rows to which the containing-box bound will be applied. They are Bernstein coefficients of polynomials that will control the signs between nodes. The required inequalities are \(T_{k}-H_{1} \geq 0\) and \(H_{2} \geq 0\), so set \(\sigma_{1}=-1\) and \(\sigma_{2}=1\). At each center \(m \in \mathcal{N}_{0} \cap[0,88]\), take the half-gap toward its successor and, when \(m>0\), the half-gap toward its predecessor in \(\mathcal{N}_{0}\). If \(m^{\prime}\) is that neighbor, put \(y=\left(m^{\prime}-m\right) / 2\). The half-gap consists of \(s=m+y x, 0 \leq x \leq 1\), with signed \(y\).

At a positive center the desired value and derivative contacts would make \(T_{k}-H_{1}\) and \(H_{2}\) vanish to second order. Before making an approximation, we therefore subtract these two Taylor terms from each component. For an entire function \(u\), define
\[
\mathcal{D}_{m, 2} u(s)=\frac{u(s)-u(m)-(s-m) u^{\prime}(m)}{(s-m)^{2}}, \quad \mathcal{D}_{m, 2} u(m)=\frac{u^{\prime \prime}(m)}{2} .
\]
If \(u(m)=u^{\prime}(m)=0\), then
\[
u(s)=(s-m)^{2} \mathcal{D}_{m, 2} u(s) .
\]
Once exact interpolation is imposed, this identity applies to both \(u=T_{k}-H_{1}\) and \(u=H_{2}\) at every positive center. It reduces their sign inequalities to lower bounds for quotients that remain regular
at the nodes. At the origin we use \(\mathcal{D}_{0,0} u=u\). Put \(\nu=0\) there and \(\nu=2\) at every positive center. Taylor expansion gives
\[
\mathcal{D}_{m, \nu} u(m+y x)=\sum_{r=0}^{\infty} \frac{y^{r}}{(r+\nu)!} u^{(r+\nu)}(m) x^{r} .
\]
This subtraction is defined even for reference functions that do not interpolate exactly. For the reference pair formed from the columns \(X_{i}\), we keep the first 41 coefficients and replace each spectral moment by its quadrature sum. The resulting ten-component rows are
\[
\begin{array}{rlrl}
l_{i, r} & =\sigma_{i} \frac{y^{r}}{(r+\nu)!}\left(\widetilde{p}_{X_{i}}^{(r+\nu)}(m)+\widetilde{K}_{X_{3-i}}^{(r+\nu)}(m)\right), & & 0 \leq r \leq 40, \\
L_{i, d} & =\sum_{r=0}^{d} \omega_{d r} l_{i, r}, & \omega_{d r} & =\frac{\binom{d}{r}}{\binom{40}{r}}, \\
& & 0 \leq d \leq 40 .
\end{array}
\]
Equivalently, the first row is
\[
l_{i, r}=\sigma_{i} y^{-\nu} \operatorname{Re}\left(F_{r+\nu}(m, y) W X_{i}+G_{r+\nu}(m, y) W X_{3-i}\right) .
\]
There is no singular case here: every selected half-gap has \(y \neq 0\).
The rows \(L_{i, d}\) are exactly the degree-40 Bernstein coefficients of \(\sum_{r=0}^{40} l_{i, r} x^{r}\). Indeed, the binomial theorem gives
\[
x^{r}=\sum_{d=r}^{40} \frac{\binom{d}{r}}{\binom{40}{r}}\binom{40}{d} x^{d}(1-x)^{40-d} .
\]
On [0, 1] the complete family \(\binom{40}{d} x^{d}(1-x)^{40-d}, 0 \leq d \leq 40\), is nonnegative and sums to one. Thus a polynomial value lies between its smallest and largest Bernstein coefficients, the standard coefficient-range enclosure discussed by Titi and Garloff [31, Section 3]. The identity just proved specifies our rows; the local remainder and parameter estimates are separate.

The first inequality also contains the target quotient \(\mathcal{D}_{m, \nu} T_{k}\). To bound it below on the same half-gap and parameter box, define
\[
\left(a_{r}^{*}\right)_{r=0}^{40}= \begin{cases}\left(\left(e^{K} / K\right)(-K y)^{r} / r!\right)_{r=0}^{40}, & m=0, \\ \left(K(-K y)^{r} /(r+2)!\right)_{r=0}^{40}, & m=1, \\ \left((J / 2) e^{-13 J / 6}, 0, \ldots, 0\right), & m=3, J<\infty, \\ (0, \ldots, 0), & \text { otherwise. }\end{cases}
\]
Lemma 5.1 proves the precise lower bound
\[
\mathcal{D}_{m, \nu} T_{k}(m+y x) \geq \sum_{r=0}^{40} a_{r}^{*} x^{r}-.000001 \quad(0 \leq x \leq 1)
\]
Thus the target polynomial supports the same quotient as the reference polynomial; its truncation error is retained separately.

\subsection*{3.6 The complete finite certificate}

For large \(s\), we will use the low-node terms of the cardinal formula rather than its Taylor expansion. Put
\[
s_{0}=89.5, \quad \mathcal{N}_{\leq 88}=\mathcal{N}_{0} \cap[0,88] .
\]

Write \(u_{i, n}\) and \(d_{i, n}^{*}\) for the \(c_{n}\) and \(d_{n}\) rows of \(\sigma_{i} X_{i}\), and \(C_{i}^{*}\) for its constant row. For the reference list \(X_{i} q(k)\), the signed rational part from these rows is
\[
\sigma_{i} R_{i, 0}^{\mathrm{ref}}(s)=C_{i}^{*} q(k)+\sum_{n \in \mathcal{N}_{\leq 88}}\left(\frac{u_{i, n} q(k)}{(s-n)^{2}}+\frac{d_{i, n}^{*} q(k)}{s-n}\right) .
\]
The identity
\[
\frac{1}{s-n}=\frac{1}{s}+\frac{n}{s(s-n)}
\]
groups the simple-pole rows into a coefficient of \(1 / s\) and a remaining sum. For a fixed parameter box, put \(\eta_{K, J}(l)=\min \left(0,[l]_{K, J}\right)\). This gives a nonpositive lower bound for the numerator \(l q(k)\). On \(s \geq s_{0}\), the reciprocal factors are positive and decrease with \(s\), so their products with this lower bound are smallest at \(s_{0}\). Keeping the full lower bound for the constant row gives the tail expression in the proposition below. In Section 5, its positive margin will absorb the correction to the exact lists and the omitted high-node and transformed terms.

Proposition 3.3 (Finite certificate). The exact arrays defined in this section satisfy
\[
\begin{gathered}
\left\|D^{64}\right\|<.004, \quad\left\|V_{+}\right\|+\left\|V_{-}\right\|<36, \\
\sum_{i=1}^{2}\left\|\left(X_{i}\right)_{j}\right\|_{1}< \begin{cases}2.3, & 1 \leq j \leq 5, \\
5.6, & 6 \leq j \leq 10 .\end{cases}
\end{gathered}
\]
For every specified half-gap, \(i=1,2\), consecutive parameter endpoints \(K, J\), and \(0 \leq d \leq 40\),
\[
\left[L_{i, d}\right]_{K, J}+\mathbf{1}_{i=1} \sum_{r=0}^{d} \omega_{d r} a_{r}^{*}>.001 .
\]
For every box and \(i=1,2\),
\[
\begin{aligned}
{\left[C_{i}^{*}\right]_{K, J} } & +\frac{\eta_{K, J}\left(\sum_{n \in \mathcal{N}_{\leq 88}} d_{i, n}^{*}\right)}{s_{0}} \\
& +\sum_{n \in \mathcal{N}_{\leq 88}}\left(\frac{\eta_{K, J}\left(u_{i, n}\right)}{\left(s_{0}-n\right)^{2}}+\frac{n \eta_{K, J}\left(d_{i, n}^{*}\right)}{s_{0}\left(s_{0}-n\right)}\right)>.0021 .
\end{aligned}
\]
Finite verification. We specify the complete stronger exact-array comparisons in Tables 1-3 and the route by which each is checked. Their looser consequences are the proposition's outputs, whose analytic use is separate. No precomputed coefficient list or approximate auxiliary function is an input: all arrays are reconstructed from (3.1)- (3.6).

The power sums use nine doubling steps. Start with \(U=D\) and \(V_{+}=V_{-}=I\). At step \(r=0, \ldots, 8\), replace \(V_{+}\)by \(V_{+}(I+U)\) and \(V_{-}\)by \(V_{-}\left(I+\epsilon_{r} U\right)\), where \(\epsilon_{0}=-1\) and \(\epsilon_{r}=1\) for \(r>0\); square \(U\) before the next step. Before step \(r, U=D^{2^{r}}\), and
\[
\prod_{r=0}^{8}\left(I+D^{2^{r}}\right)=\sum_{j=0}^{511} D^{j}, \quad(I-D) \prod_{r=1}^{8}\left(I+D^{2^{r}}\right)=\sum_{j=0}^{511}(-D)^{j} .
\]
Thus the final sums are exactly those in (3.6). Table 1 gives strict upper bounds for \(U\) before each update and for both sums after it. Row 6 therefore bounds \(D^{64}\).

\begin{table}
\captionsetup{labelformat=empty}
\caption{Table 1: Strict upper bounds in the nine-step power computation.}
\begin{tabular}[t]{|l|l|l|l|}
\hline Step \(r\) & \(\|U\|\) & \(\left\|V_{+}\right\|\) & \(\left\|V_{-}\right\|\) \\
\hline 0 & 1.74 & 2.74 & 2.1 \\
\hline 1 & 2.09 & 6.94 & 2.2 \\
\hline 2 & 2.27 & 15.32 & 2.13 \\
\hline 3 & 1.75 & 25.3 & 1.97 \\
\hline 4 & . 75 & 31.1 & 1.88 \\
\hline 5 & . 12 & 32.09 & 1.85 \\
\hline 6 & . 0031 & 32.12 & 1.85 \\
\hline 7 & . 000002 & 32.12 & 1.85 \\
\hline 8 & .000000000001 & 32.12 & 1.85 \\
\hline
\end{tabular}
\end{table}

\begin{table}
\captionsetup{labelformat=empty}
\caption{Table 2: Strict upper bounds for column norms. In the last row the two norms are added for the same column before taking the maximum.}
\begin{tabular}[t]{|l|l|l|}
\hline Quantity & Columns 1-5 & Columns 6-10 \\
\hline \(\max _{j}\left\|\left(X_{1}\right)_{j}\right\|_{1}\) & 1.29 & 2.65 \\
\hline \(\max _{j}\left\|\left(X_{2}\right)_{j}\right\|_{1}\) & 1.01 & 3.03 \\
\hline \(\max _{j} \sum_{i}\left\|\left(X_{i}\right)_{j}\right\|_{1}\) & 2.20 & 5.40 \\
\hline
\end{tabular}
\end{table}

There are 46 centers: the seven complete residue blocks in [0,83] contribute 42, and 84,85,87,88 contribute four more. Every center has a right half-gap and every center except zero has a left one, giving 91. Consequently the sign table consists of \(91 \cdot 2 \cdot 5 \cdot 41=37310\) separate real lower comparisons, and the tail column consists of ten. The power and column tests likewise compare every indicated norm, including each same-column paired norm.

The selected finite route encloses the exact mathematical quadrature arrays directly by Arb ball arithmetic, whose inclusion principle is described by Johansson [17]. The local source verification/numeric_balls.py implements these formulas at 256-bit precision. For an upper comparison the required test is that the whole ball lies below its table cutoff; for a lower comparison it is that the whole ball lies above it. It performs these tests for all indices just counted. All comparisons in Tables 1-3 pass these strict inclusion tests. The containing-box lemma, Bernstein range property, and analytic remainders provide continuum coverage in \(s\) and \(k\).

\begin{table}
\captionsetup{labelformat=empty}
\caption{Table 3: Strict lower bounds for the left sides of (3.11) and (3.12). Each half-gap entry covers both functions, every indicated center and signed half-gap, and all Bernstein indices. The right endpoint \(J\) follows \(K\) in the endpoint list.}
\begin{tabular}[t]{|l|l|l|l|l|l|}
\hline \multirow[b]{2}{*}{\(K\)} & \multicolumn{4}{|c|}{Half-gap certificate} & \multirow[b]{2}{*}{Tail} \\
\hline & \(m=0\) & \(m=1\) & \(m=3,4\) & \(7 \leq m \leq 88\) & \\
\hline 2.36 & . 33 & . 019 & . 0033 & . 00116 & . 0022 \\
\hline 2.65 & . 34 & . 017 & . 0037 & . 0018 & . 0029 \\
\hline 3.2 & . 35 & . 033 & . 0061 & . 0026 & . 0036 \\
\hline 4 & . 36 & . 036 & . 0085 & . 0031 & . 0043 \\
\hline 6 & . 38 & . 011 & . 0105 & . 0037 & . 0052 \\
\hline
\end{tabular}
\end{table}

Finally, the stronger cutoffs imply the displayed proposition bounds: . 0031 < .004, 32.12 + 1.85 < \(36,2.20<2.3,5.40<5.6, .00116>.001\), and \(.0022>.0021\). Appendix C gives a second, fully specified floor-rounded rational procedure and proves that a successful comparison with these same stronger cutoffs implies the looser proposition bounds after its roundoff allowances. \(\square\)

\section*{4 Exact interpolation in the summable coefficient space}

The finite columns of Section 3 approximate the interpolation equations, but the auxiliary functions must use the genuine spectral integrals. We correct the finite lists in an unweighted \(\ell^{1}\) space, holding their extra coordinates fixed. The useful small quantity is not the norm of the full transformed-jet operator: it is the norm of its outputs at distant nodes. This allows a finite-block inverse followed by a small tail correction.

The elimination method adapts the finite-block and tail argument of OpenAI [23, Section 3]. The operator, target data, and quantitative estimates below are those of the present Gaussian problem.

Let
\[
\mathcal{E}=\ell^{1}\left(\mathcal{N} ; \mathbb{R}^{2}\right), \quad \mathcal{T}=\mathcal{N} \backslash \mathcal{F},
\]
where \(\mathcal{F}=\mathcal{N} \cap[1,168]\) is the finite node set from Section 3. The two coordinates at each node are its \(c\) - and \(d\)-coefficients. On a pair of lists we use the sum of their norms. A subscript \(\mathcal{F}\) or \(\mathcal{T}\) restricts the corresponding input or output; the paired finite block has 336 coordinates. Every operator norm is induced by these unweighted norms.

Proposition 4.1 (Exact interpolation). For every real \(k \geq 2.36\), there is a unique pair of positive-node lists in \(\mathcal{E}\), with extra coordinates \(e_{i}=E_{i} q(k)\), whose full lists \(\ell_{i}\) give
\[
\begin{array}{ll}
H_{1}(n)=T_{k}(n), & H_{1}^{\prime}(n)=T_{k}^{\prime}(n), \\
H_{2}(n)=0, & H_{2}^{\prime}(n)=0
\end{array} \quad(n \in \mathcal{N}),
\]
where \(H_{1}=p_{\ell_{1}}+K_{p_{\ell_{2}}}\) and \(H_{2}=p_{\ell_{2}}+K_{p_{\ell_{1}}}\). Let \(\ell_{i}^{\text {ref }}=X_{i} q(k)\), extended by zero on \(\mathcal{T}\). Then
\[
\sum_{i=1}^{2}\left\|\ell_{i}^{\text {ref }}\right\|_{1}<4.8, \quad \sum_{i=1}^{2}\left\|\ell_{i}-\ell_{i}^{\text {ref }}\right\|_{1}<2 \cdot 10^{-8}, \quad \sum_{i=1}^{2}\left\|\ell_{i}\right\|_{1}<5 .
\]
The functions \(H_{1}, H_{2}\) are entire and real on the real axis. In particular, \(H_{1}-T_{k}\) and \(H_{2}\) have zeros of order at least two at every positive node, including the nodes that are not lattice radii. Their Gaussian-damped functions form the real radial Schwartz Fourier pair of Lemma 2.4.

The bounded inverse below gives uniqueness for summable coefficient lists with fixed extras and jets prescribed on the larger periodic node set \(\mathcal{N}\). This differs from reconstruction using only the actual triangular shells: Talebizadeh Sardari [30, Theorem 1.7] constructs infinitely many linearly independent radial Schwartz functions whose values and radial derivatives, and those of their Fourier transforms, vanish on all those shells.

Proof. We first solve the exact operator equation on the full space. We then bound the size and residual of the finite reference lists and use the same block equations to estimate their correction.

The coupled jet equation. Write \(a_{i} \in \mathcal{E}\) for the positive-node part of \(\ell_{i}\). By (2.11) and (2.22), the desired equations are
\[
\mathcal{L}\binom{a_{1}}{a_{2}}:=\left(\begin{array}{cc}
I & -S \\
-S & I
\end{array}\right)\binom{a_{1}}{a_{2}}=\binom{\mathcal{J} T_{k}+S_{e} e_{2}}{S_{e} e_{1}} .
\]
Here \(S\) acts on positive-node inputs, while \(S_{e}\) acts on the three extra coordinates. Both are bounded by Lemma 2.5. The target belongs to \(\mathcal{E}\) as well. Indeed, \(T_{k}^{\prime}(n)=-e^{-k(n-1)}\), and (2.9) gives
\[
\left|\frac{T_{k}(n)}{Q_{n}}\right|+\left|\frac{T_{k}^{\prime}(n)-D_{n} T_{k}(n)}{Q_{n}}\right| \leq \frac{1+(1+2.12) / k}{1.75} e^{-k(n-1)} .
\]
The right side is summable, uniformly after replacing \(k\) by 2.36 . We will use the exact constant
\[
c_{*}:=\frac{1+(1+2.12) / 2.36}{1.75}=\frac{548}{413}<\frac{4}{3} .
\]
The finite block. Let \(D=\widetilde{S}_{\mathcal{F} \mathcal{F}}\) and form the paired quadrature block
\[
\mathcal{L}_{D}=\left(\begin{array}{cc}
I & -D \\
-D & I
\end{array}\right) .
\]
With \(\eta=.004^{8}\), submultiplicativity and Proposition 3.3 give \(\left\|D^{512}\right\|=\left\|\left(D^{64}\right)^{8}\right\|<\eta\). The finite geometric identities for the matrices \(V_{+}, V_{-}\)in (3.6) yield
\[
R_{+}=(I-D)^{-1}=V_{+}\left(I-D^{512}\right)^{-1}, \quad R_{-}=(I+D)^{-1}=V_{-}\left(I-D^{512}\right)^{-1} .
\]
The remaining inverse is its norm-convergent Neumann series. Diagonalizing the two-list block into its sum and difference gives
\[
\mathcal{L}_{D}^{-1}=\frac{1}{2}\left(\begin{array}{ll}
R_{+}+R_{-} & R_{+}-R_{-} \\
R_{+}-R_{-} & R_{+}+R_{-}
\end{array}\right) .
\]
Bounding the two output blocks in each column, and using the finite sum-norm bound, gives
\[
\left\|\mathcal{L}_{D}^{-1}\right\| \leq\left\|R_{+}\right\|+\left\|R_{-}\right\| \leq \frac{\left\|V_{+}\right\|+\left\|V_{-}\right\|}{1-\eta}<\frac{36}{1-\eta}<37 .
\]

We now replace this quadrature block by the exact one. Apply Lemma 3.1 to orders zero and one with \(y=1\). For each basis input, the errors in the two transformed moments are less than \(10^{-31}\). In the jet projection their multipliers are bounded by \(1 / Q_{n}\) and \(\left(1+\left|D_{n}\right|\right) / Q_{n}\), both less than 2. In particular, every entry of \(S_{\mathcal{F} \mathcal{F}}-D\), and every entry of \(S_{\mathcal{F} e}-\widetilde{S}_{\mathcal{F} e}\), has absolute value less than \(10^{-29}\). There are 168 output coordinates. The paired block is off-diagonal, so its column norm has no extra factor of two. Hence
\[
\left\|\mathcal{L}_{\mathcal{F} \mathcal{F}}-\mathcal{L}_{D}\right\|<2 \cdot 10^{-27} .
\]
Factoring \(\mathcal{L}_{\mathcal{F} \mathcal{F}}\) through \(\mathcal{L}_{D}\) and using another Neumann series gives
\[
\left\|\mathcal{L}_{\mathcal{F} \mathcal{F}}^{-1}\right\|<\frac{37}{1-37 \cdot 2 \cdot 10^{-27}}<40 .
\]
This bound is for the exact finite block, not for the full inverse.

Solving after elimination of the finite block. The scalar bound (A.4) gives
\[
U_{168}(1,0)<1.1 \cdot 10^{-14}=: \delta .
\]
Because (2.25) is uniform in the input node locations, it bounds outputs on \(\mathcal{T}\) from either finite or infinite positive-node inputs. Again the two off-diagonal blocks introduce no extra factor in the combined \(\ell^{1}\) norm. We obtain
\[
\left\|\mathcal{L}_{\mathcal{T} \mathcal{F}}\right\|<\delta, \quad\left\|\mathcal{L}_{\mathcal{T} \mathcal{T}}-I\right\|<\delta, \quad\left\|\mathcal{L}_{\mathcal{F} \mathcal{T}}\right\|<4000 .
\]
The last bound need not be small. We first solve the finite equation for its finite unknowns in terms of the tail unknowns. Substituting that solution into the tail equation leaves the Schur complement
\[
\mathcal{Q}=\mathcal{L}_{\mathcal{T} \mathcal{T}}-\mathcal{L}_{\mathcal{T} \mathcal{F}} \mathcal{L}_{\mathcal{F} \mathcal{F}}^{-1} \mathcal{L}_{\mathcal{F} \mathcal{T}} .
\]
It satisfies
\[
\|\mathcal{Q}-I\|<\delta(1+40 \cdot 4000)=1.760011 \cdot 10^{-9}<1,
\]
so its Neumann series converges. More explicitly, for any right side \(\psi=\left(\psi_{\mathcal{F}}, \psi_{\mathcal{T}}\right)\), the solution is reconstructed by
\[
\begin{aligned}
& a_{\mathcal{T}}=\mathcal{Q}^{-1}\left(\psi_{\mathcal{T}}-\mathcal{L}_{\mathcal{T} \mathcal{F}} \mathcal{L}_{\mathcal{F} \mathcal{F}}^{-1} \psi_{\mathcal{F}}\right), \\
& a_{\mathcal{F}}=\mathcal{L}_{\mathcal{F} \mathcal{F}}^{-1}\left(\psi_{\mathcal{F}}-\mathcal{L}_{\mathcal{F} \mathcal{T}} a_{\mathcal{T}}\right) .
\end{aligned}
\]
Every operator in these formulas is bounded. Thus \(\mathcal{L}\) is a boundedly invertible operator on the full pair space \(\mathcal{E}^{2}\), not merely on a truncation. Applied to (4.3), this proves existence and uniqueness for the specified extras. We henceforth write \(a=\left(a_{1}, a_{2}\right)\) for this solution.

Size of the reference lists. The same-column bounds in Proposition 3.3, applied to the nonnegative entries of \(q(k)\), give
\[
\begin{aligned}
\sum_{i}\left\|r_{i}^{\text {ref }}\right\|_{1} & \leq\left(2.3+\frac{5.6}{k}\right)\left(1+e^{-2 k}+e^{-3 k}+e^{-6 k}+e^{-8 k}\right) \\
& \leq\left(2.3+\frac{5.6}{2.36}\right)\left(1+e^{-4.72}+e^{-7.08}+e^{-14.16}+e^{-18.88}\right)<4.8 .
\end{aligned}
\]
The last comparison is the corresponding scalar bound in (A.4). The norm includes all extras, so \(\left\|e_{1}\right\|_{1}+\left\|e_{2}\right\|_{1}<4.8\). The constant coordinates in (3.5) satisfy the sharper bound
\[
\left|C_{1}\right|+\left|C_{2}\right|=\left|-.0074+\frac{.0115}{k}\right|+\left|.0096-\frac{.017}{k}\right|<.02 .
\]
Indeed, for \(k \geq 2.36\), the first expression inside absolute values is negative and the second is positive; their absolute values are less than . 0074 and .0096, respectively. The exact lists have the same constants because their extras are fixed.

The three finite residual terms. Let \(a^{\text {ref }}\) be the paired positive-node part of the reference lists, and let \(r\) be the right side of (4.3) minus \(\mathcal{L} a^{\text {ref }}\). Put \(\gamma_{i}=g_{i} q(k)\), with \(g_{i}\) as in (3.6), and define
\[
\Delta S_{\mathcal{F}}=\left(S_{\mathcal{F} \mathcal{F}}-D, S_{\mathcal{F} e}-\widetilde{S}_{\mathcal{F} e}\right) .
\]

