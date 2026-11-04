---
title: "Universal optimality of the triangular lattice"
author: ["OpenAI"]
---

OpenAI

[原版 PDF](source.pdf) · [全部论文](../../../library.md)

> [!abstract] Abstract
> We prove universal energy minimality for the triangular lattice in the plane. Among locally finite configurations of centered density one, it minimizes the lower limit of centered-ball energy averages for every nonnegative completely monotone function of squared distance, including when the energy is infinite. We also prove triangular minimality for planar logarithmic and Riesz renormalized energies, with $0<s<2$ in the Riesz case, and the corresponding jellium minima. The proof uses sharp Gaussian Fourier bounds, positive mixtures, and heat-kernel comparison.

September 23, 2026

## 1 Introduction

Universal optimality asks whether one configuration minimizes an entire class of pair interactions. In the plane, the triangular lattice is the natural candidate. The problem goes beyond comparison with other lattices: a competing configuration may be nonperiodic, may contain arbitrarily close pairs, and may have very uneven local point counts. We prove the energy comparison for this full class under a single centered-density hypothesis.

Put $b=\sqrt{3} / 2$ and let

$$
A=b^{-1 / 2}\{j(1,0)+k(1 / 2, b): j, k \in \mathbb{Z}\}
$$

be the triangular lattice of covolume one. Let $B_{R}$ be the closed disk of radius $R$ centered at the origin. For a locally finite configuration $\mathcal{C} \subset \mathbb{R}^{2}$, write $\mathcal{C}_{R}=\mathcal{C} \cap B_{R}$ and $N_{R}=\# \mathcal{C}_{R}$. Its centered disk density is one if

$$
\frac{N_{R}}{\pi R^{2}} \longrightarrow 1 \quad(R \rightarrow \infty) .
$$

For a nonnegative interaction $g:(0, \infty) \rightarrow[0, \infty)$, define

$$
E_{g}(\mathcal{C})=\liminf _{R \rightarrow \infty} \frac{1}{N_{R}} \sum_{\substack{x, y \in \mathcal{C}_{R} \\ x \neq y}} g\left(|x-y|^{2}\right) .
$$

The sum counts ordered pairs. Density one makes $N_{R}$ positive for all sufficiently large $R$, so the lower limit is well defined in $[0, \infty]$.

**Theorem 1.1** (Universal energy minimality). Let $g:(0, \infty) \rightarrow[0, \infty)$ be smooth and completely monotone, meaning that $(-1)^{r} g^{(r)}(t) \geq 0$ for every integer $r \geq 0$ and every $t>0$. For every locally finite configuration $\mathcal{C} \subset \mathbb{R}^{2}$ of centered disk density one, the following equality and inequality hold in the extended nonnegative reals:

$$
E_{g}(\mathcal{C}) \geq \sum_{a \in A \backslash\{0\}} g\left(|a|^{2}\right)=E_{g}(A) .
$$

This includes every Gaussian $g(t)=e^{-\pi \alpha t}$ with $\alpha>0$ and every inverse power $g(t)=t^{-p}$ with $p>0$. The theorem permits singular potentials and divergent lattice sums, and it imposes no separation or local occupancy bound on $\mathcal{C}$. It identifies the minimum value, not all minimizers. The comparison uses the centered-density and lower-energy formulation of Cohn et al. \[8, Definitions 1.1-1.3\].

### 1.1 The planar problem and its predecessors

The lattice problem began with inverse-power interactions. For the convergent Epstein zeta sums, Rankin \[29\] proved the triangular minimum in a restricted exponent range, and Cassels \[3\] addressed the remaining range. Cassels subsequently acknowledged a gap in his proof \[4\]; Ennola \[12\] supplied a repair, and Diananda \[11\] simplified the needed lemmas. Together these works establish the triangular minimum among planar lattices of fixed covolume for $g(t)=t^{-p}$ with $p>1$. Montgomery’s theta theorem gives the Gaussian minimum for every positive parameter \[22, Theorem 1\]. These results identify the best lattice; they leave comparison with nonlattice configurations open.

Cohn and Kumar placed this question alongside their study of universal energy minimization on spheres \[7, Theorem 1.2\]. Their Euclidean conjecture singled out the triangular, $E_{8}$, and Leech lattices \[7, Conjecture 9.4\]. It asks for a sharp auxiliary function for each sufficiently decaying completely monotone squared-distance interaction: a Fourier lower bound that attains the lattice energy and therefore proves the comparison for periodic competitors. In dimensions 8 and 24, Cohn, Kumar, Miller, Radchenko, and Viazovska proved universal optimality and constructed sharp Gaussian bounds and Fourier interpolation formulas \[8, Theorems 1.4, 1.7, and 1.9\].

Several planar results address restricted competitor classes. Faulhuber et al. \[14, Theorem 1.1 and Corollary 1.3\] compare the triangular lattice with the honeycomb configuration, Cartesian products of one-dimensional periodic configurations, and unions of two translates of a rectangular or triangular lattice, with each class normalized to the same density. Hardin and Tenpas \[15, Theorem 1\] prove triangular optimality among four-point configurations modulo a fixed triangular lattice and six-point configurations modulo $\mathbb{Z} \times \sqrt{3} \mathbb{Z}$, with the appropriate scaling and rotation of the minimizing lattice. Their completely monotone interactions satisfy a rapid-decay assumption. Leblé \[19, Theorems 1-2\] proves that sufficiently small bounded displacements of the triangular lattice cannot lower the energy; the permitted displacement size depends on the interaction. These restrictions are different from the centered-density hypothesis of Theorem 1.1.

**Theorem 1.1** proves the positive planar universal-energy conclusion in the formulation stated above. The construction also supplies sharp auxiliary functions for every Gaussian. Integrating the resulting energy inequalities does not construct a sharp auxiliary for each mixed potential in the class required by Cohn and Kumar’s conjecture. That stronger per-potential quantifier is not claimed here.

### 1.2 The Gaussian route and the interpolation problem

The proof reduces the energy problem to a family of Fourier inequalities. We use the normalization

$$
\widehat{f}(\xi)=\int_{\mathbb{R}^{2}} f(x) e^{-2 \pi i x \cdot \xi} \mathrm{~d} x
$$

and write $A^{*}=\left\{w \in \mathbb{R}^{2}: w \cdot a \in \mathbb{Z}\right.$ for every $\left.a \in A\right\}$ for the dual lattice. Fix a Gaussian $G_{\alpha}(x)=e^{-\pi \alpha|x|^{2}}$, with $\alpha>0$. We seek a real radial Schwartz function $f_{\alpha}$ satisfying

$$
\begin{array}{llll}
f_{\alpha} \leq G_{\alpha}, & \widehat{f}_{\alpha} \geq 0, & f_{\alpha}(a)=G_{\alpha}(a) & \\
\widehat{f}_{\alpha}(w)=0 & & (w \in A \backslash\{0\}),
\end{array}
$$

The two inequalities give a lower bound for arbitrary competitors. The contacts at the direct and dual lattice points make the bound exact on $A$. For every competitor $\mathcal{C}$ of centered disk density one, Section 6 proves

$$
E_{e^{-\pi \alpha t}}(\mathcal{C}) \geq \widehat{f}_{\alpha}(0)-f_{\alpha}(0)=\sum_{a \in A \backslash\{0\}} e^{-\pi \alpha|a|^{2}} .
$$

The lower bound compares the point measure in a disk with area measure in a slightly larger disk. Its error is uniform even when points cluster. The equality follows from Poisson summation on $A$; the competitor itself need not be periodic.

Exact contacts and signs between contacts are different requirements. The first is an infinite interpolation problem. The second must hold at every radius and every Gaussian scale. Our construction separates them, then uses a quantitative correction estimate to bring them together. The normalized auxiliary theorem, Theorem 2.1, is stated after the shell and node definitions in Section 2. Its periodic set of rescaled squared radii contains all triangular-lattice shells, so the prescribed values and first derivatives (jets) supply the required contacts.

The construction has three stages. First, Section 2 encodes the periodic contact set by a sine product with double zeros. Multiplying that product by summable double-pole and simple-pole terms gives entire functions with independently specified values and slopes at the nodes. A compactly supported spectral measure represents each such cardinal function. Gaussian damping turns it into a radial Schwartz function, and transforming the Gaussian inside the integral gives its genuine Fourier transform. Combining two cardinal functions with their transformed profiles reduces the simultaneous contacts to coupled linear equations for two summable coefficient lists. The transformed jets become uniformly small at distant output nodes, regardless of the input coefficient locations.

Second, Section 3 constructs finite reference lists by positive quadrature, leaving the spectral atoms exact. It proves a uniform quadrature error and certifies explicit matrix and polynomial inequalities. These lists do not yet interpolate exactly. The available bound on the full coupled operator is also too large for a direct small-perturbation argument. Section 4 instead inverts the finite block and eliminates it; the small distant outputs make the remaining tail operator invertible. This solves all the exact interpolation equations and bounds the correction to the reference lists.

Third, Section 5 proves the signs corresponding to $G_{\alpha}-f_{\alpha} \geq 0$ and $\widehat{f}_{\alpha} \geq 0$. It works in the rescaled squared-radius coordinate, after removing positive Gaussian factors. The normalized difference and Fourier profile then vanish to second order at the positive nodes because of the exact value-and-slope contacts. To control them near a node, we subtract the value and linear term of each component, divide by the squared distance to the node, and then approximate the quotient by a polynomial. This keeps a small interpolation error from being divided by a vanishing square. Coefficients in the Bernstein basis bound the polynomial on whole intervals between nodes, and rectangular bounds on its parameter data cover whole parameter intervals. On the unbounded radial tail, the signed contribution from the low-node rational terms is positive. The sum of the remaining terms has double zeros and a small second derivative. A quadratic lower bound for the sine product puts the positive part and the remainder on the same scale. Appendix A supplies the scalar bounds used in this argument and describes the accompanying interval verifier for the exact quadrature arrays. Appendix C gives a separate rational verification procedure, whose implication is conditional on its tests passing.

Section 6 converts the normalized construction into the functions $f_{\alpha}$ above. It directly covers $\alpha \geq 1$; a Fourier-complement construction supplies $0<\alpha<1$. Finally, Section 7 represents each positive shift of a completely monotone potential as

$$
g(\varepsilon+t)=\int_{[0,1]} v^{t} \mathrm{~d} \rho_{\varepsilon}(v) \quad(t>0),
$$

where $\varepsilon>0$ and $\rho_{\varepsilon}$ is positive with total mass $g(\varepsilon)$. The shift makes this mass finite even when $g$ is singular at zero. For $0<v<1$, the kernel $v^{t}$ is a Gaussian with $\alpha=-\log (v) / \pi$; the endpoint $v=1$ gives the constant interaction. Fatou’s lemma and Tonelli’s theorem transfer the Gaussian comparisons to the mixture, and the shift is removed only in the lattice sum. This proves Theorem 1.1, including singular potentials and infinite energies.

### 1.3 Antecedents of the method

The interpolation mechanism has substantial antecedents in the Beurling-Selberg extremal method. Cardinal formulas with squared trigonometric factors, double-pole value terms, and simple-pole derivative terms occur in the one-dimensional construction of Cohn and Kumar \[7, Proposition 9.6\] and in the Gaussian extremal functions of Carneiro et al. \[2, Section 1, (1.2)-(1.3)\]. Radchenko and Viazovska \[28, Theorem 1\] reconstruct even Schwartz functions on the real line from simultaneous function and Fourier data at square-root nodes. Theorems 1.7 and 1.9 of Cohn et al. \[8\] give radial value-and-derivative reconstruction formulas in dimensions 8 and 24. In the plane, simultaneous values and first derivatives of a radial Schwartz function and its Fourier transform on the triangular shells do not determine the function: Talebizadeh Sardari \[30, Theorem 1.7\] proves that infinitely many linearly independent functions have all these data zero. His proof uses periodic congruence supersets of the triangular quadratic-form values \[30, Section 6.1, Lemma 6.1\]. Our construction prescribes data on a periodic superset and proves uniqueness within its specified summable coefficient system. The following sections establish exact interpolation in that system and the parameteruniform planar signs.

Related Fourier sign conditions enter the sphere-packing bound of Cohn and Elkies \[6\]. The companion manuscript \[23, Sections 2-4\] develops the cardinal, Gaussian-transform, and finite sign-certification framework for a sharp planar packing bound. We adapt that framework to a continuously varying Gaussian target and establish the required energy identities, correction estimates, and signs locally. The separate atomic companion independently proves the same energy conclusion \[24, Theorem 1.1\]; this is not a premise of the present proof. Its auxiliary construction is compared with ours after Theorem 2.1.

The density-only linear-programming argument follows Cohn and de Courcy-Ireland \[5, Proposition 2.2\], whose background-measure method follows Cohn and Zhao \[10, Theorem 3.3\]. The latter is a packing theorem; we use the method, not its exclusion-distance hypotheses. Section 6 proves the needed statement for real even Schwartz functions with nonnegative Fourier transform. The positive-mixture representation belongs to the classical Hausdorff-Bernstein-Widder theory \[1, 16, 33\]; our finite-difference and moment-measure proof is given in Section 7. The lower-limit, endpoint, and infinite-energy arguments are proved there as well.

### 1.4 Renormalized and jellium consequences

For $0<s<2$, the raw Riesz energy with $g(t)=t^{-s / 2}$ is infinite even on $A$, so the comparison of raw energies does not by itself distinguish configurations in this range. Neutralized energies account for a uniform oppositely charged background. In a finite jellium system, one combines point-point, point-background, and background-background interactions; the thermodynamic jellium minimum is the large-volume limit of the minimum energy per unit volume. Renormalized energies remove the divergent self-energy of each point. Their periodic version compares configurations in a fixed torus, and their infinite-system version measures field energy per unit area. Petrache and Serfaty \[27, Theorem 2\] proved that the Cohn-Kumar universal-optimality conjecture implies the corresponding Coulomb and Riesz crystallization results. Their heat-kernel representation \[27, Lemma 1\] supplies the connection to Gaussian comparisons used here. We carry out this passage for the field functional defined in Section 8, including its normalization and periodic approximation, after completing the main theorem in Section 7.

**Corollary 8.1** proves the triangular minimum for every $0 \leq s<2$, with interaction $-\log |x|$ at $s=0$ and $|x|^{-s}$ for $0<s<2$. On each torus $\mathbb{R}^{2} /(n A)$, the $n^{2}$ classes of $A /(n A)$ minimize the canonical periodic energy among all configurations of $n^{2}$ distinct points. The lattice also minimizes the infinite-system field energy $W_{s}$ among density-one configurations, and the ordered-pair thermodynamic jellium minimum is $W_{s}(A) / \kappa_{s}$, where $\kappa_{0}=2 \pi$ and $\kappa_{s}=4 \pi$ for $0<s<2$.

Section 8 defines these quantities with unit background and fixes the field normalization by the fundamental-solution equation. The field energy takes the centered-square upper limit at each fixed self-energy cutoff, then removes the cutoff; the infimum over compatible gradient fields is outside both limits. The proof compares heat-kernel energies for arbitrary period lattices. Appendix B constructs a sequence of square-periodic fields approaching the field infimum, so the comparison does not require a periodic approximation with prescribed triangular periods. The scalar periodic and jellium identities of Lewin et al. \[20, Section VI, Theorem 2\] and Lauritsen \[18, Theorem II.1\] then identify the thermodynamic value.

The fresh long-range conclusion here is $0<s<2$. At $s=0$, the corollary overlaps the independent direct logarithmic result of the Coulomb companion \[25, Theorems 1.1-1.2\], which uses its own field-energy normalization and proves a lower bound on square tori. The periodic assertion above concerns only the compatible triangular tori $\mathbb{R}^{2} /(n A)$. It asserts neither uniqueness nor exclusion of defects, and makes no claim at $s=2$ or for quantum crystallization.

## 2 Cardinal interpolation and Fourier transformation

The auxiliary pair will be assembled from two summable lists of interpolation data. We first realize each list by an entire function whose values and first derivatives are determined by its coordinates. Gaussian damping then turns this function into a radial Schwartz function, and Fourier transformation gives a second kernel with rapidly decreasing jets at distant nodes. The estimates in this section apply to arbitrary summable lists, before any finite approximation is introduced.

The spectral construction adapts the cardinal-measure and Gaussian-transform method of OpenAI \[23, Section 2\]. The formulas and estimates needed for the present target are proved below; no packing sign bound is used.

### 2.1 Shells and interpolation nodes

Set the construction parameters and radial coordinate as follows:

$$
b=\frac{\sqrt{3}}{2}, \quad h=\frac{2}{5}, \quad B=\frac{4}{3}=\frac{1}{b^{2}}, \quad s=b|x|^{2} .
$$

The same radial coordinate is used on the Fourier side. For the unit-covolume triangular lattice $A$, take the basis

$$
u=\sqrt{2 / \sqrt{3}}(1,0), \quad v=\sqrt{2 / \sqrt{3}}(1 / 2, \sqrt{3} / 2) .
$$

Then

$$
b|j u+\ell v|^{2}=j^{2}+j \ell+\ell^{2} \quad(j, \ell \in \mathbb{Z}) .
$$

Modulo 3 the right side equals $(j-\ell)^{2}$, and is therefore 0 or 1. Modulo 2 it is even only when both $j$ and $\ell$ are even, in which case it is divisible by 4. These two restrictions give the residue classes listed below. Thus every nonzero shell belongs to the positive part of the following periodic set:

$$
\begin{gathered}
L=\{0,1,3,4,7,9\}, \quad \mathcal{Z}=12 \mathbb{Z}+L, \\
\mathcal{N}=\mathcal{Z} \cap(0, \infty), \quad \mathcal{N}_{0}=\{0\} \cup \mathcal{N} .
\end{gathered}
$$

The inclusion is strict. For example, $24 \in \mathcal{N}$, but if $j^{2}+j \ell+\ell^{2}=24$, the parity implication makes $j, \ell$ even. Dividing by four gives the same quadratic form with value 6, so its two arguments are again even. The original value would then be divisible by 16, contrary to $16 \nmid 24$. Such additional nodes will also carry prescribed interpolation data.

Let $J$ denote rotation through a positive right angle. Since $\operatorname{det}(u, v)=1$, the vectors $-J v, J u$ are dual to $u, v$. They generate $J A$, because $-v, u$ form another basis of $A$. Hence $A^{*}=J A$, so the direct and dual lattices have the same radial shells.

### 2.2 The normalized Gaussian theorem

The Fourier transform uses the convention fixed in the introduction. The common direct and dual shell set allows us to impose contacts at every positive node of $\mathcal{N}$. The following theorem is the auxiliary result proved in Sections 2-5.

**Theorem 2.1** (Normalized Gaussian Fourier pair). For every finite real $k \geq 2.36$, put $T_{k}(s)=$ $k^{-1} e^{-k(s-1)}$. There are entire functions $H_{1}, H_{2}$, real on the real axis, and a real radial Schwartz function $f$ on $\mathbb{R}^{2}$ such that

$$
f(x)=e^{-\pi h b|x|^{2}} H_{1}\left(b|x|^{2}\right), \quad \widehat{f}(\xi)=e^{-\pi h b|\xi|^{2}} H_{2}\left(b|\xi|^{2}\right) .
$$

For every real $s \geq 0$,

$$
H_{1}(s) \leq T_{k}(s), \quad H_{2}(s) \geq 0 .
$$

At every $n \in \mathcal{N}$, the values and first derivatives satisfy

$$
\begin{gathered}
H_{1}(n)=T_{k}(n), \quad H_{1}^{\prime}(n)=T_{k}^{\prime}(n)=-e^{-k(n-1)}, \\
H_{2}(n)=H_{2}^{\prime}(n)=0 .
\end{gathered}
$$

The full parameter range $k \geq 2.36$ and every artificial node are part of the assertion, beyond the contacts needed for the energy inequalities. The theorem asserts existence; uniqueness will be proved only in the fixed coefficient system of Proposition 4.1.

For $\alpha \geq 1$, multiplying the pair by $k e^{-k}$ with $k=\pi(\alpha / b-h)$ gives a minorant of $e^{-\pi \alpha|x|^{2}}$. A Fourier-complement construction supplies $0<\alpha<1$. Section 6 proves this conversion and the sharp Gaussian energy comparison; Section 7 then proves Theorem 1.1.

The atomic companion \[24, Sections 3-4\] uses finite atomic columns, a prescribed node set omitting 24, and Gaussian damping $h=17 / 50$. Here $h=2 / 5$, and both jets are imposed at every positive node of the periodic superset. The common energy conclusion therefore does not identify the two auxiliary-function theorems.

### 2.3 The sine product and its node coordinates

We now begin the construction of the theorem’s pair. The first ingredient is a function with a double zero at every prescribed node. Define

$$
P(s)=\prod_{a \in L}\left(2 \sin \frac{\pi(s-a)}{12}\right)^{2}=\sum_{l=-6}^{6} P_{l} e^{i \pi t_{l} s}, \quad t_{l}=\frac{l}{6} .
$$

This is an entire trigonometric polynomial, nonnegative and 12-periodic on the real axis, with a double zero at each point of $\mathcal{Z}$ and no other real zeros. Its Fourier coefficients are

$$
\left(P_{0}, P_{1}, \ldots, P_{6}\right)=\left(5,-1+2 i b, 1+2 i b,-2,-\frac{1}{2}+i b,-1-2 i b, 1\right), \quad P_{-l}=\overline{P_{l}} .
$$

Indeed, setting $w=e^{i \pi s / 6}$ expresses the product as $w^{-6} \prod_{a \in L}\left(w-e^{i \pi a / 6}\right)^{2}$. The scalar factor is one because $\sum_{a \in L} a=24$; multiplying this degree-twelve polynomial gives (2.6).

At a node $n \in \mathcal{N}_{0}$, write

$$
P(n+u)=Q_{n} u^{2}\left(1+D_{n} u+O\left(u^{2}\right)\right) .
$$

The periodicity of $P$ makes $Q_{n}, D_{n}$ depend only on the residue $a$ of $n$ :

| $a$ | $Q_{n}$ | $D_{n}$ |
|:----------------------|:----------------------|:----------------------|
| 0                     | $\pi^{2} / 3$ | $-7 \pi \sqrt{3} / 18$ |
| 1                     | $\left(2 \pi^{2} / 3\right)(2-\sqrt{3})$ | $\pi(3+\sqrt{3}) / 18$ |
| 3                     | $\left(2 \pi^{2} / 3\right)(2-\sqrt{3})$ | $-\pi(3+\sqrt{3}) / 18$ |
| 4                     | $\pi^{2} / 3$ | $7 \pi \sqrt{3} / 18$ |
| 7                     | $\left(2 \pi^{2} / 3\right)(2+\sqrt{3})$ | $-\pi(3-\sqrt{3}) / 18$ |
| 9                     | $\left(2 \pi^{2} / 3\right)(2+\sqrt{3})$ | $\pi(3-\sqrt{3}) / 18$ |

To obtain the table, remove the vanishing sine factor and take the value and logarithmic derivative of the remaining product:

$$
Q_{a}=\left(\frac{\pi}{6}\right)^{2} \prod_{d \in L \backslash\{a\}}\left(2 \sin \frac{\pi(a-d)}{12}\right)^{2}, \quad D_{a}=\frac{\pi}{6} \sum_{d \in L \backslash\{a\}} \cot \frac{\pi(a-d)}{12} .
$$

The angle-addition formulas give the displayed entries. In particular,

$$
Q_{n}>\frac{7}{4}=1.75, \quad\left|D_{n}\right|<\frac{53}{25}=2.12 .
$$

For these strict comparisons, $157 / 50<\pi<22 / 7$ and $\sqrt{3}<1733 / 1000$ suffice. The smallest $Q_{n}$ is greater than $(2 / 3)(157 / 50)^{2}(267 / 1000)>7 / 4$, while the largest $\left|D_{n}\right|$ is $7 \pi \sqrt{3} / 18<$ $(22 / 18)(1733 / 1000)<53 / 25$. The upper bound for $\pi$ is proved in Section 3; the lower bound for $\pi$ and the upper bound for $\sqrt{3}$ are proved in Appendix A.

### 2.4 A spectral realization of summable cardinal data

Double-pole value terms and simple-pole derivative terms are familiar from the one-dimensional constructions of Cohn and Kumar \[7, Proposition 9.6\] and Carneiro et al. \[2, Section 1, (1.2)-(1.3)\]. Here we need their planar Fourier transform and bounds uniform in the node location. A compactly supported spectral measure provides both.

A coefficient list consists of a real constant $C$ and real pairs $\left(c_{n}, d_{n}\right)$ for $n \in \mathcal{N}_{0}$, with the unweighted norm

$$
\|a\|_{1}:=|C|+\sum_{n \in \mathcal{N}_{0}}\left(\left|c_{n}\right|+\left|d_{n}\right|\right)<\infty .
$$

The letter $a$ denotes the full list. Away from the nodes, put

$$
p_{a}(s)=P(s)\left(C+\sum_{n \in \mathcal{N}_{0}}\left(\frac{c_{n}}{(s-n)^{2}}+\frac{d_{n}}{s-n}\right)\right) .
$$

We suppress the subscript when the list is understood.

**Lemma 2.2** (Cardinal measure). The function in (2.10) extends to an entire function, real on the real axis, with jets

$$
p_{a}(n)=Q_{n} c_{n}, \quad p_{a}^{\prime}(n)=Q_{n}\left(d_{n}+D_{n} c_{n}\right) \quad\left(n \in \mathcal{N}_{0}\right) .
$$

There is a finite complex measure $\mu_{a}$ on $[-1,1]$ such that

$$
p_{a}(s)=\int_{-1}^{1} e^{i \pi t s} \mathrm{~d} \mu_{a}(t) \quad(s \in \mathbb{C}),
$$

$\mu_{a}(-E)=\overline{\mu_{a}(E)}$ for every Borel set $E$, and

$$
\left\|\mu_{a}\right\|_{\mathrm{TV}} \leq 25|C|+36 \sum_{n \in \mathcal{N}_{0}}\left(\left|c_{n}\right|+\left|d_{n}\right|\right) .
$$

For real $s$, the same value can be evaluated from a folded measure on $[0,1]$ :

$$
p_{a}(s)=\operatorname{Re} \int_{0}^{1} e^{i \pi t s} \mathrm{~d} \nu_{a}(t) .
$$

The atoms of $\nu_{a}$ are $C e_{j} P_{j}$ at $t_{j}$, where $e_{0}=1$ and $e_{j}=2$ for $1 \leq j \leq 6$. Its density on the open frequency intervals is

$$
d_{j}(t)=2 \pi \sum_{n \in \mathcal{N}_{0}} e^{-i \pi t n} \sum_{l=j}^{6}\left[-\pi c_{n}\left(t_{l}-t\right)+i d_{n}\right] P_{l} e^{i \pi t_{l} n} \quad\left(t_{j-1}<t<t_{j}\right) .
$$

The same variation bound holds for $\nu_{a}$.

> [!proof]- Proof
> First consider one node $n$. For $u=s-n$ and real $t_{l}$, direct integration gives the entire identities
>
> $$
> \begin{aligned}
> \frac{e^{i \pi t_{l} u}-1}{u} & =i \pi \int_{0}^{t_{l}} e^{i \pi t u} \mathrm{~d} t, \\
> \frac{e^{i \pi t_{l} u}-1-i \pi t_{l} u}{u^{2}} & =-\pi^{2} \int_{0}^{t_{l}}\left(t_{l}-t\right) e^{i \pi t u} \mathrm{~d} t .
> \end{aligned}
> $$
>
> The integrals include the removable values at $u=0$. Multiply these identities by $P_{l} e^{i \pi t_{l} n}$ and sum over $l$. The subtracted constant and linear terms cancel because $P(n)=P^{\prime}(n)=0$. We therefore obtain spectral measures for the two entire node fractions in (2.10). Their negative-frequency parts are conjugate reflections of their positive-frequency parts. Folding doubles the latter parts and gives exactly (2.15). These node measures are absolutely continuous; the atoms come only from $C P$, with the zero frequency counted once and every positive frequency counted twice.
>
> The coefficient row in (2.6) gives $\left(\left|P_{1}\right|, \ldots,\left|P_{6}\right|\right)=(2,2,2,1,2,1)$. The constant column consequently has variation $\left|P_{0}\right|+2 \sum_{l=1}^{6}\left|P_{l}\right|=25$. Taking absolute values in the two integrals above gives, per unit $c_{n}$ and $d_{n}$, respectively,
>
> $$
> \pi^{2} \sum_{l=1}^{6} t_{l}^{2}\left|P_{l}\right|=\frac{65 \pi^{2}}{18}<36, \quad 2 \pi \sum_{l=1}^{6} t_{l}\left|P_{l}\right|=\frac{32 \pi}{3}<36 .
> $$
>
> The phases involving $n$ have modulus one at real frequencies, so these bounds are independent of the node. They apply to the full measure and to its folded form.
>
> For an absolutely summable list, the node measures now converge in total variation, proving (2.13). On every compact subset of the complex $s$-plane, $e^{i \pi t s}$ and each of its $s$-derivatives are uniformly bounded for $|t| \leq 1$. Thus the measure integral and all its derivatives are locally uniform limits of those for finite lists. On a compact set avoiding the nodes, the reciprocal factors in the cardinal sum are uniformly bounded over all $n$, so absolute summability also gives uniform convergence of that sum there. The integral thus defines its entire extension, with the stated removals.
>
> For a finite list, (2.7) gives (2.11): the designated double and simple fractions give the two displayed terms, while every other term vanishes to order at least two at the node. Locally uniform convergence of the functions and their derivatives passes these identities to the full list. Finally, conjugate symmetry of the measure gives reality on the real axis and the folded formula. $\square$



The entire extension is always the full complex integral (2.12). The real part in (2.14) is an evaluation rule for real $s$, not a definition at complex arguments.

### 2.5 Gaussian damping and the transformed kernel

For $-1 \leq t \leq 1$, set

$$
z(t)=-\frac{B}{t+i h}-i h, \quad \lambda(t)=\frac{i}{b(t+i h)} .
$$

For a coefficient list $a$, define

$$
K_{p_{a}}(s)=\int_{-1}^{1} \lambda(t) e^{i \pi z(t) s} \mathrm{~d} \mu_{a}(t) .
$$

The image of \[-1, 1\] under $z$ is compact and $\lambda$ is bounded there, so the same compact-uniform argument makes $K_{p_{a}}$ entire. Also,

$$
\lambda(-t)=\overline{\lambda(t)}, \quad z(-t)=-\overline{z(t)} .
$$

It follows that $K_{p_{a}}$ is real on the real axis, where

$$
K_{p_{a}}(s)=\operatorname{Re} \int_{0}^{1} \lambda(t) e^{i \pi z(t) s} \mathrm{~d} \nu_{a}(t) .
$$

**Remark 2.3** (Pointwise frequency consistency). The rational formulas in (2.16) also make sense for complex $t \neq-i h$. Since $z(t)+i h=-B /(t+i h)$, the image avoids $-i h$, and substitution twice gives

$$
z(z(t))=t, \quad \lambda(t) \lambda(z(t))=\frac{i}{b(t+i h)} \frac{-i(t+i h)}{b B}=1 .
$$

These are pointwise frequency and amplitude identities for the Gaussian transform. They do not define a composition of the folded real-contour integral: $z$ does not preserve that contour, and a transformed profile has not thereby been given a cardinal measure on \[-1, 1\]. The involution for the radial functions follows from the genuine Fourier transform below.

**Lemma 2.4** (Fourier pairs). For every coefficient list a, the radial functions $e^{-\pi h s} p_{a}(s)$ and $e^{-\pi h s} K_{p_{a}}(s)$ are real Schwartz functions on $\mathbb{R}^{2}$ and are Fourier transforms of one another. Consequently, for any two lists, the entire functions

$$
H_{1}=p_{1}+K_{p_{2}}, \quad H_{2}=p_{2}+K_{p_{1}}
$$

give the real radial Schwartz Fourier pair

$$
f(x)=e^{-\pi h b|x|^{2}} H_{1}\left(b|x|^{2}\right), \quad \widehat{f}(\xi)=e^{-\pi h b|\xi|^{2}} H_{2}\left(b|\xi|^{2}\right) .
$$

> [!proof]- Proof
> For a complex parameter $\gamma$ with $\operatorname{Re} \gamma>0$, the Gaussian transform in dimension two, with kernel $e^{-2 \pi i x \cdot \xi}$, is
>
> $$
> \widehat{e^{-\pi \gamma|x|^{2}}}(\xi)=\gamma^{-1} e^{-\pi|\xi|^{2} / \gamma} .
> $$
>
> For real $\gamma>0$, squaring the Gaussian integral and using polar coordinates gives the one-dimensional value $\gamma^{-1 / 2}$ at frequency zero. Integration by parts shows that the one-dimensional transform obeys $F^{\prime}(\xi)=-(2 \pi \xi / \gamma) F(\xi)$. Solving this differential equation and taking the product in two coordinates proves (2.20) for positive real $\gamma$. Both sides are holomorphic on the right half-plane; differentiation under the integral is locally justified by a polynomial times a decaying Gaussian. The identity theorem gives the complex case.
>
> After multiplication by $e^{-\pi h s}$, the integrand in (2.12) is a Gaussian with parameter $\gamma=b(h-i t)=$ $-i b(t+i h)$, whose real part is the fixed positive number $b h$. Using $B=1 / b^{2}$, its transform is
>
> $$
> \frac{1}{b(h-i t)} \exp \left(-\frac{\pi|\xi|^{2}}{b(h-i t)}\right)=e^{-\pi h s} \lambda(t) e^{i \pi z(t) s}, \quad s=b|\xi|^{2} .
> $$
>
> Integrating this identity against $\mu_{a}$ proves the forward Fourier formula. The exchanges with Fourier integration, derivatives, and polynomial weights are justified uniformly: the measure is finite, the frequency interval is compact, and every differentiated real-space Gaussian is bounded by a fixed polynomial times a decaying Gaussian. On the transformed side, the real part of the Gaussian parameter is $h /\left[b\left(h^{2}+t^{2}\right)\right]$, with a positive lower bound on \[-1, 1\]. The same domination applies there. Both functions are therefore Schwartz.
>
> Fourier transformation twice reflects a Schwartz function. The functions here are radial, so reflection fixes them and proves the reverse transform. Linearity gives (2.19). $\square$



### 2.6 The jet operator and its distant outputs

For a function differentiable at the positive nodes, define the jet projection

$$
(\mathcal{J} u)_{c, n}=\frac{u(n)}{Q_{n}}, \quad(\mathcal{J} u)_{d, n}=\frac{u^{\prime}(n)-D_{n} u(n)}{Q_{n}} \quad(n \in \mathcal{N}) .
$$

By Lemma 2.2, $\mathcal{J} p_{a}$ is precisely the positive-node part of $a$. The three remaining coordinates, in the order $\left(c_{0}, d_{0}, C\right)$, are called the extra coordinates. They make no direct contribution to the jets at positive nodes; we will choose them in Section 3. Put

$$
S a=-\mathcal{J} K_{p_{a}} .
$$

For two full lists $a_{1}, a_{2}$, let $a_{i}^{+}$denote their positive-node parts. The coupled pair (2.19) then satisfies

$$
\mathcal{J} H_{1}=a_{1}^{+}-S a_{2}, \quad \mathcal{J} H_{2}=a_{2}^{+}-S a_{1} .
$$

Thus the interpolation problem asks for these two expressions to equal $\mathcal{J} T_{k}$ and zero, respectively. This explains the minus sign in the definition of $S$. The next estimates bound the transformed contribution, especially at distant output nodes, uniformly in the locations of the input coefficients.

The same letter $S$ denotes its restriction to positive-node inputs with zero extras. Subscripts specify input and output restrictions. All list norms are unweighted sums of absolute values, including the sum of the norms on a pair of lists; operator norms are induced by them. A finite matrix therefore has the maximum absolute column-sum norm.

**Lemma 2.5** (Kernel and tail bounds). For $0 \leq t \leq 1$,

$$
|\lambda(t)|<3, \quad|z(t)| \leq \frac{44}{15}<3, \quad \pi \operatorname{Im} z(t)>.187 .
$$

The last quantity exceeds . 70 when $0 \leq t \leq 5 / 6$. On $5 / 6 \leq t \leq 1$, the sharper bounds are

$$
|\lambda(t)|<1.25, \quad|z(t)|<1.32, \quad \pi \operatorname{Im} z(t)>.187+2.48(1-t) .
$$

The operator $S$, with extra input coordinates included if desired, maps coefficient lists boundedly to positive-node $\ell^{1}$ lists and has norm less than 4000. More precisely, if

$$
w \geq \sum_{n \in \mathcal{N}_{0}}\left(\left|c_{n}\right|+\left|d_{n}\right|\right), \quad c \geq|C|,
$$

then for every positive integer $r$,

$$
\sum_{\substack{n \in \mathcal{N} \\ n \geq r}}\left(\left|(S a)_{c, n}\right|+\left|(S a)_{d, n}\right|\right) \leq U_{r}(w, c):=800(w+c) \frac{e^{-.70 r}}{1-e^{-.70}}+5.3\left(\frac{2.54 w}{r}+2 c\right) \frac{e^{-.187 r}}{1-e^{-.187}} .
$$

For several lists, the same formula bounds the sum of their tail outputs when $w, c$ bound the corresponding sums of input coefficients.

> [!proof]- Proof
> Write $q(t)=\pi \operatorname{Im} z(t)$ within this proof. Direct calculation gives
>
> $$
> \begin{aligned}
> |\lambda(t)| & =\frac{1}{b \sqrt{t^{2}+h^{2}}}, \\
> |z(t)|^{2} & =h^{2}+\frac{B^{2}-2 B h^{2}}{t^{2}+h^{2}}, \\
> q(t) & =\pi h\left(\frac{B}{t^{2}+h^{2}}-1\right) .
> \end{aligned}
> $$
>
> Since $B>2 h^{2}$, all three expressions decrease for $t \geq 0$. At zero, $|\lambda|=5 / \sqrt{3}<3$ and $|z|=44 / 15$. At the other relevant endpoints,
>
> $$
> q(1)=\frac{26 \pi}{435}>.187, \quad q(5 / 6)=\frac{862 \pi}{3845}>.70,
> $$
>
> and
>
> $$
> |\lambda(5 / 6)|=\frac{60}{\sqrt{2307}}<\frac{5}{4}, \quad|z(5 / 6)|^{2}=\frac{33476}{19225}<\left(\frac{33}{25}\right)^{2} .
> $$
>
> Finally,
>
> $$
> -q^{\prime}(t)=\frac{2 \pi h B t}{\left(t^{2}+h^{2}\right)^{2}} .
> $$
>
> The function $t /\left(t^{2}+h^{2}\right)^{2}$ decreases for $t>h / \sqrt{3}$. Its value at the last endpoint therefore gives $-q^{\prime}(t) \geq 2000 \pi / 2523>2.48$ throughout \[5/6, 1\]. Integrating from $t$ to 1 proves the last inequality in (2.24). All strict numerical comparisons here follow from $157 / 50<\pi<22 / 7$ and squaring the positive rational bounds.
>
> One unit of spectral variation at frequency $t$ contributes at most
>
> $$
> \frac{|\lambda(t)|}{Q_{n}}\left(1+\left|D_{n}\right|+\pi|z(t)|\right) e^{-q(t) n}
> $$
>
> to the sum of the two absolute jet coordinates at $n$. By (2.9), its prefactor is less than 22 globally and less than 5.3 on the last interval, since
>
> $$
> \frac{3(1+2.12+3 \pi)}{1.75}<22, \quad \frac{1.25(1+2.12+1.32 \pi)}{1.75}<5.3 .
> $$
>
> The variation bound is at most $36\|a\|_{1}$. Summing (2.26) over all positive integers, a superset of the positive nodes, therefore gives
>
> $$
> \|S\| \leq \frac{22 \cdot 36}{e^{.187}-1}<4000 .
> $$
>
> For the final comparison, $e^{.187}-1>.187+(.187)^{2} / 2>.198$. For the sharper tail, split the folded measure into \[0, 5/6\] and (5/6, 1\], assigning the atom at 5/6 to the first part. The first part has variation at most $36 w+25 c$. Its contribution to the row pair at $n$ is therefore at most
>
> $$
> 22(36 w+25 c) e^{-.70 n} \leq 800(w+c) e^{-.70 n} .
> $$
>
> On the last open frequency interval, only $l=6$ remains in (2.15). Here $\left|P_{6}\right|=1$ and $\pi(1-t) \leq$ $\pi / 6<1$, so the density has absolute value at most $2 \pi w$. The only atom in (5/6, 1\] is the one at 1, of mass $2 C$. This part contributes at most
>
> $$
> 5.3 e^{-.187 n}\left(2 \pi w \int_{5 / 6}^{1} e^{-2.48 n(1-t)} \mathrm{d} t+2 c\right) \leq 5.3 e^{-.187 n}\left(\frac{2.54 w}{n}+2 c\right),
> $$
>
> because $2 \pi / 2.48<2.54$. Summing over the integers $n \geq r$ and using $1 / n \leq 1 / r$ proves (2.25). Only absolute-value sums were used, so the same argument applies to several lists with their summed inputs. $\square$



The same estimates control every derivative. If $V=25|C|+36 \sum_{n}\left(\left|c_{n}\right|+\left|d_{n}\right|\right)$, then for every integer $j \geq 0$ and real $s \geq 0$, differentiation of the spectral integrals gives

$$
\left|p_{a}^{(j)}(s)\right| \leq \pi^{j} V, \quad\left|K_{p_{a}}^{(j)}(s)\right| \leq 3(3 \pi)^{j} e^{-.187 s} V .
$$

Keeping the two frequency ranges separate as above gives, for $s>0$,

$$
\left|K_{p_{a}}^{(j)}(s)\right| \leq 3(3 \pi)^{j}(36 w+25 c) e^{-.70 s}+1.25(1.32 \pi)^{j}\left(\frac{2.54 w}{s}+2 c\right) e^{-.187 s} .
$$

In particular, the jet, tail, and derivative bounds are uniform in the input node locations and require no finite-support assumption.

## 3 Positive quadrature and finite data

The spectral formulas of Section 2 turn coefficient lists into genuine Fourier pairs. We now construct ten pairs of finite coefficient columns. Their linear combinations will approximate the two lists required by the coupled jet equations. The columns are fixed; only the coefficients of the combination vary with the Gaussian parameter. We control the construction in two ways: a uniform quadrature estimate bounds the error from replacing the six density integrals by finite sums, and finite interval comparisons establish the norm and sign bounds for the columns. Section 4 then corrects the lists to exact interpolation, and Section 5 uses these bounds to prove the signs.

All terminating decimals in this section denote exact rational numbers. For a real matrix, $\|A\|$ is its maximum absolute column sum. A column has its $\ell^{1}$ norm, denoted $\|v\|_{1}$. Matrix products below are ordinary products, without complex conjugation.

### 3.1 A positive rule for the six density integrals

Set

$$
M=168, \quad \mathcal{F}=\mathcal{N} \cap[1, M], \quad N=384 .
$$

There are 84 nodes in $\mathcal{F}$ : each of the fourteen successive blocks of twelve positive integers contains six permitted residues. A finite positive-node list has 168 coordinates, first all $c_{n}$ and then all $d_{n}$, with $n$ increasing in each group. We append the extra coordinates $e=\left(c_{0}, d_{0}, C\right)$ in that order. Thus the complete finite input space has 171 coordinates.

The folded spectral measure in Lemma 2.2 has a density on each interval $((j-1) / 6, j / 6)$ and seven atoms at $t_{j}=j / 6$. We leave the atoms unchanged. On each density interval define

$$
\begin{array}{ll}
\alpha_{v}=\frac{v+1 / 2}{N}, & \tau_{j v}=\frac{2 j-1+\cos \left(\pi \alpha_{v}\right)}{12}, \\
o_{v}=\frac{1}{N}\left(1-2 \sum_{a=1}^{N / 2-1} \frac{\cos \left(2 a \pi \alpha_{v}\right)}{4 a^{2}-1}\right), & 0 \leq v<N, \quad 1 \leq j \leq 6 .
\end{array}
$$

The replacement of the density integral is the sum of masses $o_{v} d_{j}\left(\tau_{j v}\right) / 6$. Since $0<\pi \alpha_{v}<\pi$, every quadrature point lies inside its frequency interval. This is the first Fejér rule described by Waldvogel \[32, Section 2\], divided by two so that its weights on \[-1, 1\] approximate the average rather than the integral of mass two. We prove the exactness and positivity needed for this normalization.

Put $\theta_{v}=\pi(v+1 / 2) / N$. For $1 \leq l \leq 2 N-1$, the finite identity

$$
\sum_{v=0}^{N-1} \cos ((v+1 / 2) t)=\frac{\sin (N t)}{2 \sin (t / 2)}
$$

at $t=l \pi / N$ gives $N^{-1} \sum_{v} \cos \left(l \theta_{v}\right)=0$. Applying the product-to-sum formula, for $1 \leq l \leq N-1$ and $1 \leq a \leq N / 2-1$ we obtain

$$
\frac{1}{N} \sum_{v=0}^{N-1} \cos \left(l \theta_{v}\right) \cos \left(2 a \theta_{v}\right)= \begin{cases}1 / 2, & l=2 a, \\ 0, & l \neq 2 a .\end{cases}
$$

Consequently

$$
\sum_{v=0}^{N-1} o_{v} \cos \left(l \theta_{v}\right)=\left\{\begin{array}{ll}
1, & l=0, \\
0, & l \text { odd }, \\
1 /\left(1-l^{2}\right), & l>0 \text { even },
\end{array} \quad 0 \leq l \leq N-1 .\right.
$$

Let $C_{l}$ be the Chebyshev polynomial defined by $C_{l}(\cos \theta)=\cos (l \theta)$. These values equal $\frac{1}{2} \int_{-1}^{1} C_{l}(x) \mathrm{d} x$, as follows by substituting $x=\cos \theta$. The polynomials $C_{0}, \ldots, C_{N-1}$ span all polynomials of degree at most $N-1$, so the rule is exact through degree 383. Moreover,

$$
\sum_{a=1}^{N / 2-1} \frac{2}{4 a^{2}-1}=1-\frac{1}{N-1}
$$

by telescoping. Since every cosine is at most one, this identity and the case $l=0$ above prove

$$
o_{v} \geq \frac{1}{N(N-1)}>0, \quad \sum_{v=0}^{N-1} o_{v}=1 .
$$

The substitution $t=(2 j-1+x) / 12$ changes the average rule on \[-1, 1\] into the weights $o_{v} / 6$ on the $j$ th frequency interval. Each interval therefore has total weight 1/6, and all six together have total weight one.

A tilde will denote this replacement of the density integrals. In particular, $\widetilde{p}$ and $\widetilde{K}_{p}$ are finite sums. The functions ultimately used in the Fourier pair remain $p$ and $K_{p}$ with their exact spectral integrals; the following lemma quantifies the difference.

**Lemma 3.1** (Quadrature error for scaled moments). Let $p$ and $K_{p}$ be the exact direct and transformed functions for one basis input among the 171 coordinates $(\mathcal{F}, e)$. For every integer $a \geq 0$, real $0 \leq m \leq 168$, and real $|y| \leq 3 / 2$, the replacement (3.1), with all atoms kept exactly, changes each of

$$
\frac{y^{a}}{a!} p^{(a)}(m), \quad \frac{y^{a}}{a!} K_{p}^{(a)}(m)
$$

by less than $10^{-31}$ in absolute value.

> [!proof]- Proof
> We first bound each analytic integrand on a disk twice as wide as its real integration interval. We then use polynomial exactness and positivity to turn one Taylor remainder bound into a quadrature error bound. The estimates are uniform in the derivative order.
>
> For the $j$ th density piece in (2.15), put $u=(2 j-1) / 12$ and consider $|t-u| \leq 1 / 6$. On this disk, $|t| \leq 13 / 12<1.1$. The pole $-i h$ of $z$ and $\lambda$ lies outside, and
>
> $$
> |\lambda(t)| \leq \frac{1}{b(h-1 / 6)}<5, \quad|z(t)| \leq \frac{B}{h-1 / 6}+h=\frac{214}{35}<6.2 .
> $$
>
> Inversion sends the disk centered at $u+i h$ with radius 1/6 to the disk centered at $(u-i h) /\left(u^{2}+\right.$ $\left.h^{2}-1 / 36\right)$ with radius $(1 / 6) /\left(u^{2}+h^{2}-1 / 36\right)$. Thus
>
> $$
> \operatorname{Im} z(t) \geq \frac{B(h-1 / 6)}{u^{2}+h^{2}-1 / 36}-h \geq-\frac{1402}{17505}>-.081 .
> $$
>
> The middle expression decreases as $u$ increases, so its minimum among the six disks occurs at $u=11 / 12$.
>
> For positive indices, the moduli of the coefficients in (2.6) are (2,2,2,1,2,1). Hence
>
> $$
> \sum_{l=1}^{6}\left|P_{l}\right|=10, \quad \sum_{l=1}^{6} t_{l}\left|P_{l}\right|=\frac{16}{3} .
> $$
>
> For a $c_{n}$ basis column, the density on the disk has modulus at most
>
> $$
> 2 \pi^{2} e^{\pi n / 6} \sum_{l=j}^{6}\left|P_{l}\right|\left(t_{l}-u+1 / 6\right) \leq \frac{37 \pi^{2}}{3} e^{\pi M / 6}<220 e^{\pi M / 6} .
> $$
>
> The last sum is bounded by $16 / 3+(1 / 12) 10=37 / 6$; the first disk gives the largest possible added term. For a $d_{n}$ column the smaller bound $20 \pi e^{\pi M / 6}$ suffices. These arguments include $n=0$. The constant column has only atoms, so it has no quadrature error.
>
> The direct scaled kernel factor satisfies
>
> $$
> \left|e^{i \pi t m}\right| \frac{|i \pi t y|^{a}}{a!} \leq e^{\pi M / 6} e^{1.65 \pi},
> $$
>
> and the transformed factor satisfies
>
> $$
> \left|\lambda(t) e^{i \pi z(t) m}\right| \frac{|i \pi z(t) y|^{a}}{a!} \leq 5 e^{.081 \pi M} e^{9.3 \pi} .
> $$
>
> Here $x^{a} / a!\leq e^{x}$ for $x \geq 0$ removes all dependence on $a$. The resulting direct and transformed integrand bounds are respectively
>
> $$
> 220 e^{\pi M / 3+1.65 \pi}, \quad 1100 e^{\pi M / 6+.081 \pi M+9.3 \pi} .
> $$
>
> For completeness, the elementary estimates used to bound these two numbers need no matrix or interval computation. Polynomial division gives
>
> $$
> 0<\int_{0}^{1} \frac{x^{4}(1-x)^{4}}{1+x^{2}} \mathrm{~d} x=\frac{22}{7}-\pi .
> $$
>
> The positive exponential series, whose tail after degree six is bounded by a geometric series of ratio 1/8, gives
>
> $$
> e<\sum_{j=0}^{6} \frac{1}{j!}+\frac{1}{7!(1-1 / 8)}=\frac{95901}{35280}<\frac{2719}{1000} .
> $$
>
> With $M=168$, the two exponents above are less than 182 and 160, respectively, after using $\pi<22 / 7$. The exact rational comparisons
>
> $$
> 220(2719 / 1000)^{182}<10^{83}, \quad 1100(2719 / 1000)^{160}<10^{83}
> $$
>
> therefore bound both analytic integrands by $10^{83}$. This is the degree-six elementary route for the present allowance; it is separate from the scalar method developed in Appendix A.
>
> The actual interval is $|t-u| \leq 1 / 12$, half the disk radius. Cauchy’s coefficient estimate bounds the Taylor tail after degree 383 there by
>
> $$
> 10^{83} \sum_{r=384}^{\infty} 2^{-r}=2 \cdot 10^{83} 2^{-384} .
> $$
>
> The degree-383 polynomial is integrated exactly. Both integration and quadrature are positive functionals of total mass one when the six intervals are combined, by (3.2). Applying each to the tail thus bounds their difference by
>
> $$
> 4 \cdot 10^{83} 2^{-384}<10^{-31} ;
> $$
>
> the final comparison is the integer inequality $4 \cdot 10^{114}<2^{384}$. Taking real parts cannot enlarge the error, and no atom was changed. $\square$



### 3.2 Masses and transformed jets

The quadrature is now both specified and controlled. We next express it as matrix multiplication, so that every entry of the finite construction is determined by the formulas already given. The mass matrix $W$ has $6 N=2304$ quadrature rows in lexicographic $(j, v)$ order, followed by the seven atom rows in increasing $j$ order; its 171 columns use the coordinate order specified above. For $t=\tau_{j v}$ and $n \in \mathcal{F} \cup\{0\}$, set

$$
\begin{array}{ll}
W_{(j, v), c_{n}}=-\frac{2 \pi^{2} o_{v}}{6} e^{-i \pi t n} \sum_{l=j}^{6}\left(t_{l}-t\right) P_{l} e^{i \pi t_{l} n}, & \\
W_{(j, v), d_{n}}=\frac{2 \pi i o_{v}}{6} e^{-i \pi t n} \sum_{l=j}^{6} P_{l} e^{i \pi t_{l} n}, & W_{(j, v), C}=0 .
\end{array}
$$

At atom $j$, only the constant column is nonzero: $W_{\text {atom }(j), C}=e_{j} P_{j}$, where $e_{0}=1$ and $e_{j}=2$ for $j>0$. These are exactly the folded masses of Lemma 2.2.

For the tuple $t$ of all 2311 mass points, define the row vectors

$$
\begin{aligned}
& F_{a}(m, y ; t)=e^{i \pi t m} \frac{(i \pi y t)^{a}}{a!}, \\
& G_{a}(m, y ; t)=\lambda(t) e^{i \pi z(t) m} \frac{(i \pi y z(t))^{a}}{a!} .
\end{aligned}
$$

For a real coefficient column $A$, the real parts of $F_{a} W A$ and $G_{a} W A$ are the order- $a$ derivatives at $m$ of its direct and transformed finite sums, multiplied by $y^{a} / a!$. This follows by differentiating each finite exponential sum. It fixes, in particular, the absence of conjugation in these products.

Apply the jet projection of (2.21) to the transformed sums and write

$$
\left(\widetilde{S}_{\mathcal{F} \mathcal{F}}, \widetilde{S}_{\mathcal{F} e}\right)=-\mathcal{J}_{\mathcal{F}} \widetilde{K}, \quad D=\widetilde{S}_{\mathcal{F} \mathcal{F}} .
$$

Thus $D$ is a 168 × 168 matrix; it is distinct from the scalar node constants $D_{n}$. Explicitly, if $a_{n}=\operatorname{Re}\left(G_{0}(n, 1) W\right)$ and $b_{n}=\operatorname{Re}\left(G_{1}(n, 1) W\right)$, the $c_{n}$ and $d_{n}$ rows of the full projected matrix are

$$
-a_{n} / Q_{n}, \quad\left(D_{n} a_{n}-b_{n}\right) / Q_{n},
$$

respectively. The bounds in (2.9) ensure that these denominators are positive.

### 3.3 Target data and finite reference columns

The ten data coordinates encode the target jets at the first five positive nodes. Define

$$
\left(n_{1}, \ldots, n_{5}\right)=(1,3,4,7,9), \quad v_{j}=e^{-k\left(n_{j}-1\right)}, \quad q(k)=\left(v_{1}, \ldots, v_{5}, v_{1} / k, \ldots, v_{5} / k\right)^{t} .
$$

The first five coordinates are $-T_{k}^{\prime}\left(n_{j}\right)$ and the last five are $T_{k}\left(n_{j}\right)$. We will convert these values and slopes to cardinal coordinates with the jet projection $\mathcal{J}$. In the cardinal formula, $c_{0}, d_{0}$ determine the value and slope of the direct profile $p$ at the origin, while $C$ multiplies $P$ and supplies the constant term in the later rational tail comparison. These three coordinates leave all direct positive-node jets unchanged, but alter the transformed contribution. We fix them first; Section 4 will correct the positive-node coefficients to impose all contacts of the coupled pair. We choose the following values, whose suitability will be established by the norm and sign estimates below. In the order of list 1 followed by list 2, they are

$$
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
$$

Let $E_{1}, E_{2}$ be $3 \times 10$ matrices. Their first columns are the first and last three entries, respectively, of the first vector in (3.5); their sixth columns use the corresponding entries of the second vector, and all other columns vanish. Since $v_{1}=1$, the stack of $E_{1} q(k)$ and $E_{2} q(k)$ is exactly $E(k)$.

Define a 168 × 10 matrix $Y$ by the following nonzero entries, for $1 \leq j \leq 5$ :

$$
Y_{d_{n_{j}}, j}=-\frac{1}{Q_{n_{j}}}, \quad Y_{c_{n_{j}}, j+5}=\frac{1}{Q_{n_{j}}}, \quad Y_{d_{n_{j}}, j+5}=-\frac{D_{n_{j}}}{Q_{n_{j}}} .
$$

Then $Y q(k)$ is the jet projection of $T_{k}$ at these five nodes and is zero at the other nodes of $\mathcal{F}$. The remaining target jets are small; Section 4 will include them in the correction.

To see which equations the finite columns must approximate, write $A_{1}, A_{2}$ for their unknown positive-node parts, each a $168 \times 10$ matrix. The coupled jet identities from Section 2, with integrals replaced by quadrature and target data replaced by $Y$, give

$$
A_{1}-D A_{2}=Y+\widetilde{S}_{\mathcal{F} e} E_{2}, \quad A_{2}-D A_{1}=\widetilde{S}_{\mathcal{F} e} E_{1} .
$$

Each right side contains the other list’s extras because the transformed function in $H_{i}$ comes from that other list. Denote these right sides by $g_{1}, g_{2}$. Adding and subtracting the equations gives

$$
(I-D)\left(A_{1}+A_{2}\right)=g_{1}+g_{2}, \quad(I+D)\left(A_{1}-A_{2}\right)=g_{1}-g_{2} .
$$

We use finite geometric sums in place of the two inverses and define

$$
\begin{aligned}
g_{1} & =Y+\widetilde{S}_{\mathcal{F} e} E_{2}, & g_{2} & =\widetilde{S}_{\mathcal{F} e} E_{1}, \\
V_{+} & =\sum_{j=0}^{511} D^{j}, & V_{-} & =\sum_{j=0}^{511}(-D)^{j}, \\
X_{1 \mathcal{F}} & =\frac{1}{2}\left(V_{+}\left(g_{1}+g_{2}\right)+V_{-}\left(g_{1}-g_{2}\right)\right), & & \\
X_{2 \mathcal{F}} & =\frac{1}{2}\left(V_{+}\left(g_{1}+g_{2}\right)-V_{-}\left(g_{1}-g_{2}\right)\right), & X_{i} & =\binom{X_{i \mathcal{F}}}{E_{i}}
\end{aligned} \quad(i=1,2) .
$$

The identities $(I-D) V_{+}=(I+D) V_{-}=I-D^{512}$ show that the error in these equations is controlled by $D^{512}$. Its bound, and the passage back to the exact integrals, are proved in Section 4. Each $X_{i}$ has 171 rows and ten columns; the reference list for a given $k$ will be $X_{i} q(k)$. A column is extended by zero beyond $M$ when regarded as a full list. For any such matrix $X$, the row functions $p_{X}$ and $K_{X}$ have $j$ th components $p_{(X)_{j}}$ and $K_{p_{(X)} j}$; the same convention applies to finite sums and derivatives. Although the reference lists have finite support, their profiles $p_{X_{i} q(k)}$ and $K_{p_{X_{i} q(k)}}$ use the exact spectral integrals. The tilde profiles replace those integrals by the quadrature rule when constructing finite moment rows.

The remaining finite bounds have three roles. Bounds on powers of $D$ and the sums $V_{+}, V_{-}$ will control the finite inverse in Section 4, while column norms will control the size of the reference lists and their interpolation residual. Half-gap and tail inequalities formed from the reference columns will supply quantitative margins in the proof of $T_{k}-H_{1} \geq 0$ and $H_{2} \geq 0$. Section 5 will compare these inequalities with the exact pair, accounting for the interpolation correction and the approximation errors. We next construct the rows for those sign inequalities.

### 3.4 Containing parameter boxes

The data vector $q(k)$ lies on a one-dimensional curve. To obtain lower bounds uniform in $k$, we place each part of that curve in a rectangular box. The endpoints are

$$
\text { 2.36, } \quad 2.65, \quad 3.2, \quad 4, \quad 6, \quad \infty \text {. }
$$

For a real row $l=\left(a_{1}, \ldots, a_{5}, b_{1}, \ldots, b_{5}\right)$ and consecutive endpoints $K, J$, define

$$
[l]_{K, J}=\min _{x \in\{1 / K, 1 / J\}}\left(a_{1}+x b_{1}+\sum_{j=2}^{5} \min _{H \in\{K, J\}}\left\{\left(a_{j}+x b_{j}\right) e^{-H\left(n_{j}-1\right)}\right\}\right) .
$$

At $J=\infty$, the conventions are $1 / J=0$ and $e^{-J\left(n_{j}-1\right)}=0$ for $j>1$.

**Lemma 3.2** (Containing parameter boxes). Let $K, J$ be consecutive endpoints in the displayed list. For every real row $l$ as above and every finite $k$ with $K \leq k \leq J$, where the upper inequality is omitted if $J=\infty$, one has $l q(k) \geq[l]_{K, J}$.

> [!proof]- Proof
> Write $x=1 / k$ and $w_{j}=e^{-k\left(n_{j}-1\right)}$ for $j=2, \ldots, 5$. The physical vector lies in the box
>
> $$
> x \in[1 / J, 1 / K], \quad w_{j} \in\left[e^{-J\left(n_{j}-1\right)}, e^{-K\left(n_{j}-1\right)}\right] .
> $$
>
> On this larger box the expression $a_{1}+x b_{1}+\sum_{j=2}^{5}\left(a_{j}+x b_{j}\right) w_{j}$ is affine in each variable while the others are fixed. Its minimum therefore occurs at a vertex. First minimizing each $w_{j}$ and then the single shared $x$ gives exactly (3.7). This is a containing-box bound, not sampling of the curve $q(k)$. $\square$



### 3.5 Polynomial rows on the half-gaps

We now construct the rows to which the containing-box bound will be applied. They are Bernstein coefficients of polynomials that will control the signs between nodes. The required inequalities are $T_{k}-H_{1} \geq 0$ and $H_{2} \geq 0$, so set $\sigma_{1}=-1$ and $\sigma_{2}=1$. At each center $m \in \mathcal{N}_{0} \cap[0,88]$, take the half-gap toward its successor and, when $m>0$, the half-gap toward its predecessor in $\mathcal{N}_{0}$. If $m^{\prime}$ is that neighbor, put $y=\left(m^{\prime}-m\right) / 2$. The half-gap consists of $s=m+y x, 0 \leq x \leq 1$, with signed $y$.

At a positive center the desired value and derivative contacts would make $T_{k}-H_{1}$ and $H_{2}$ vanish to second order. Before making an approximation, we therefore subtract these two Taylor terms from each component. For an entire function $u$, define

$$
\mathcal{D}_{m, 2} u(s)=\frac{u(s)-u(m)-(s-m) u^{\prime}(m)}{(s-m)^{2}}, \quad \mathcal{D}_{m, 2} u(m)=\frac{u^{\prime \prime}(m)}{2} .
$$

If $u(m)=u^{\prime}(m)=0$, then

$$
u(s)=(s-m)^{2} \mathcal{D}_{m, 2} u(s) .
$$

Once exact interpolation is imposed, this identity applies to both $u=T_{k}-H_{1}$ and $u=H_{2}$ at every positive center. It reduces their sign inequalities to lower bounds for quotients that remain regular at the nodes. At the origin we use $\mathcal{D}_{0,0} u=u$. Put $\nu=0$ there and $\nu=2$ at every positive center. Taylor expansion gives

$$
\mathcal{D}_{m, \nu} u(m+y x)=\sum_{r=0}^{\infty} \frac{y^{r}}{(r+\nu)!} u^{(r+\nu)}(m) x^{r} .
$$

This subtraction is defined even for reference functions that do not interpolate exactly. For the reference pair formed from the columns $X_{i}$, we keep the first 41 coefficients and replace each spectral moment by its quadrature sum. The resulting ten-component rows are

$$
\begin{array}{rlrl}
l_{i, r} & =\sigma_{i} \frac{y^{r}}{(r+\nu)!}\left(\widetilde{p}_{X_{i}}^{(r+\nu)}(m)+\widetilde{K}_{X_{3-i}}^{(r+\nu)}(m)\right), & & 0 \leq r \leq 40, \\
L_{i, d} & =\sum_{r=0}^{d} \omega_{d r} l_{i, r}, & \omega_{d r} & =\frac{\binom{d}{r}}{\binom{40}{r}}, \\
& & 0 \leq d \leq 40 .
\end{array}
$$

Equivalently, the first row is

$$
l_{i, r}=\sigma_{i} y^{-\nu} \operatorname{Re}\left(F_{r+\nu}(m, y) W X_{i}+G_{r+\nu}(m, y) W X_{3-i}\right) .
$$

There is no singular case here: every selected half-gap has $y \neq 0$. The rows $L_{i, d}$ are exactly the degree-40 Bernstein coefficients of $\sum_{r=0}^{40} l_{i, r} x^{r}$. Indeed, the binomial theorem gives

$$
x^{r}=\sum_{d=r}^{40} \frac{\binom{d}{r}}{\binom{40}{r}}\binom{40}{d} x^{d}(1-x)^{40-d} .
$$

On \[0, 1\] the complete family $\binom{40}{d} x^{d}(1-x)^{40-d}, 0 \leq d \leq 40$, is nonnegative and sums to one. Thus a polynomial value lies between its smallest and largest Bernstein coefficients, the standard coefficient-range enclosure discussed by Titi and Garloff \[31, Section 3\]. The identity just proved specifies our rows; the local remainder and parameter estimates are separate.

The first inequality also contains the target quotient $\mathcal{D}_{m, \nu} T_{k}$. To bound it below on the same half-gap and parameter box, define

$$
\left(a_{r}^{*}\right)_{r=0}^{40}= \begin{cases}\left(\left(e^{K} / K\right)(-K y)^{r} / r!\right)_{r=0}^{40}, & m=0, \\ \left(K(-K y)^{r} /(r+2)!\right)_{r=0}^{40}, & m=1, \\ \left((J / 2) e^{-13 J / 6}, 0, \ldots, 0\right), & m=3, J<\infty, \\ (0, \ldots, 0), & \text { otherwise. }\end{cases}
$$

**Lemma 5.1** proves the precise lower bound

$$
\mathcal{D}_{m, \nu} T_{k}(m+y x) \geq \sum_{r=0}^{40} a_{r}^{*} x^{r}-.000001 \quad(0 \leq x \leq 1)
$$

Thus the target polynomial supports the same quotient as the reference polynomial; its truncation error is retained separately.

### 3.6 The complete finite certificate

For large $s$, we will use the low-node terms of the cardinal formula rather than its Taylor expansion. Put

$$
s_{0}=89.5, \quad \mathcal{N}_{\leq 88}=\mathcal{N}_{0} \cap[0,88] .
$$

Write $u_{i, n}$ and $d_{i, n}^{*}$ for the $c_{n}$ and $d_{n}$ rows of $\sigma_{i} X_{i}$, and $C_{i}^{*}$ for its constant row. For the reference list $X_{i} q(k)$, the signed rational part from these rows is

$$
\sigma_{i} R_{i, 0}^{\mathrm{ref}}(s)=C_{i}^{*} q(k)+\sum_{n \in \mathcal{N}_{\leq 88}}\left(\frac{u_{i, n} q(k)}{(s-n)^{2}}+\frac{d_{i, n}^{*} q(k)}{s-n}\right) .
$$

The identity

$$
\frac{1}{s-n}=\frac{1}{s}+\frac{n}{s(s-n)}
$$

groups the simple-pole rows into a coefficient of $1 / s$ and a remaining sum. For a fixed parameter box, put $\eta_{K, J}(l)=\min \left(0,[l]_{K, J}\right)$. This gives a nonpositive lower bound for the numerator $l q(k)$. On $s \geq s_{0}$, the reciprocal factors are positive and decrease with $s$, so their products with this lower bound are smallest at $s_{0}$. Keeping the full lower bound for the constant row gives the tail expression in the proposition below. In Section 5, its positive margin will absorb the correction to the exact lists and the omitted high-node and transformed terms.

**Proposition 3.3** (Finite certificate). The exact arrays defined in this section satisfy

$$
\begin{gathered}
\left\|D^{64}\right\|<.004, \quad\left\|V_{+}\right\|+\left\|V_{-}\right\|<36, \\
\sum_{i=1}^{2}\left\|\left(X_{i}\right)_{j}\right\|_{1}< \begin{cases}2.3, & 1 \leq j \leq 5, \\
5.6, & 6 \leq j \leq 10 .\end{cases}
\end{gathered}
$$

For every specified half-gap, $i=1,2$, consecutive parameter endpoints $K, J$, and $0 \leq d \leq 40$,

$$
\left[L_{i, d}\right]_{K, J}+\mathbf{1}_{i=1} \sum_{r=0}^{d} \omega_{d r} a_{r}^{*}>.001 .
$$

For every box and $i=1,2$,

$$
\begin{aligned}
{\left[C_{i}^{*}\right]_{K, J} } & +\frac{\eta_{K, J}\left(\sum_{n \in \mathcal{N}_{\leq 88}} d_{i, n}^{*}\right)}{s_{0}} \\
& +\sum_{n \in \mathcal{N}_{\leq 88}}\left(\frac{\eta_{K, J}\left(u_{i, n}\right)}{\left(s_{0}-n\right)^{2}}+\frac{n \eta_{K, J}\left(d_{i, n}^{*}\right)}{s_{0}\left(s_{0}-n\right)}\right)>.0021 .
\end{aligned}
$$

Finite verification. We specify the complete stronger exact-array comparisons in Tables 1-3 and the route by which each is checked. Their looser consequences are the proposition’s outputs, whose analytic use is separate. No precomputed coefficient list or approximate auxiliary function is an input: all arrays are reconstructed from (3.1)- (3.6).

The power sums use nine doubling steps. Start with $U=D$ and $V_{+}=V_{-}=I$. At step $r=0, \ldots, 8$, replace $V_{+}$by $V_{+}(I+U)$ and $V_{-}$by $V_{-}\left(I+\epsilon_{r} U\right)$, where $\epsilon_{0}=-1$ and $\epsilon_{r}=1$ for $r>0$; square $U$ before the next step. Before step $r, U=D^{2^{r}}$, and

$$
\prod_{r=0}^{8}\left(I+D^{2^{r}}\right)=\sum_{j=0}^{511} D^{j}, \quad(I-D) \prod_{r=1}^{8}\left(I+D^{2^{r}}\right)=\sum_{j=0}^{511}(-D)^{j} .
$$

Thus the final sums are exactly those in (3.6). Table 1 gives strict upper bounds for $U$ before each update and for both sums after it. Row 6 therefore bounds $D^{64}$.

| Step $r$ | $\|U\|$ | $\left\|V_{+}\right\|$ | $\left\|V_{-}\right\|$ |
|:---|:---|:---|:---|
| 0 | 1.74 | 2.74 | 2.1 |
| 1 | 2.09 | 6.94 | 2.2 |
| 2 | 2.27 | 15.32 | 2.13 |
| 3 | 1.75 | 25.3 | 1.97 |
| 4 | . 75 | 31.1 | 1.88 |
| 5 | . 12 | 32.09 | 1.85 |
| 6 | . 0031 | 32.12 | 1.85 |
| 7 | . 000002 | 32.12 | 1.85 |
| 8 | .000000000001 | 32.12 | 1.85 |

Table 1: Strict upper bounds in the nine-step power computation.

| Quantity              | Columns 1-5 | Columns 6-10 |
|:----------------------|:------------|:-------------|
| $\max _{j}\left\|\left(X_{1}\right)_{j}\right\|_{1}$ | 1.29        | 2.65         |
| $\max _{j}\left\|\left(X_{2}\right)_{j}\right\|_{1}$ | 1.01        | 3.03         |
| $\max _{j} \sum_{i}\left\|\left(X_{i}\right)_{j}\right\|_{1}$ | 2.20        | 5.40         |

Table 2: Strict upper bounds for column norms. In the last row the two norms are added for the same column before taking the maximum.

There are 46 centers: the seven complete residue blocks in \[0,83\] contribute 42, and 84,85,87,88 contribute four more. Every center has a right half-gap and every center except zero has a left one, giving 91. Consequently the sign table consists of $91 \cdot 2 \cdot 5 \cdot 41=37310$ separate real lower comparisons, and the tail column consists of ten. The power and column tests likewise compare every indicated norm, including each same-column paired norm.

The selected finite route encloses the exact mathematical quadrature arrays directly by Arb ball arithmetic, whose inclusion principle is described by Johansson \[17\]. The local source verification/numeric_balls.py implements these formulas at 256-bit precision. For an upper comparison the required test is that the whole ball lies below its table cutoff; for a lower comparison it is that the whole ball lies above it. It performs these tests for all indices just counted. All comparisons in Tables 1-3 pass these strict inclusion tests. The containing-box lemma, Bernstein range property, and analytic remainders provide continuum coverage in $s$ and $k$.

| $K$ | Half-gap certificate |  |  |  | Tail |
|:---|:---|:---|:---|:---|:---|
|  | $m=0$ | $m=1$ | $m=3,4$ | $7 \leq m \leq 88$ |  |
| 2.36 | . 33 | . 019 | . 0033 | . 00116 | . 0022 |
| 2.65 | . 34 | . 017 | . 0037 | . 0018 | . 0029 |
| 3.2 | . 35 | . 033 | . 0061 | . 0026 | . 0036 |
| 4 | . 36 | . 036 | . 0085 | . 0031 | . 0043 |
| 6 | . 38 | . 011 | . 0105 | . 0037 | . 0052 |

Table 3: Strict lower bounds for the left sides of (3.11) and (3.12). Each half-gap entry covers both functions, every indicated center and signed half-gap, and all Bernstein indices. The right endpoint $J$ follows $K$ in the endpoint list.

Finally, the stronger cutoffs imply the displayed proposition bounds: . 0031 \< .004, 32.12 + 1.85 \< $36,2.20<2.3,5.40<5.6, .00116>.001$, and $.0022>.0021$. Appendix C gives a second, fully specified floor-rounded rational procedure and proves that a successful comparison with these same stronger cutoffs implies the looser proposition bounds after its roundoff allowances. $\square$

## 4 Exact interpolation in the summable coefficient space

The finite columns of Section 3 approximate the interpolation equations, but the auxiliary functions must use the genuine spectral integrals. We correct the finite lists in an unweighted $\ell^{1}$ space, holding their extra coordinates fixed. The useful small quantity is not the norm of the full transformed-jet operator: it is the norm of its outputs at distant nodes. This allows a finite-block inverse followed by a small tail correction.

The elimination method adapts the finite-block and tail argument of OpenAI \[23, Section 3\]. The operator, target data, and quantitative estimates below are those of the present Gaussian problem.

Let

$$
\mathcal{E}=\ell^{1}\left(\mathcal{N} ; \mathbb{R}^{2}\right), \quad \mathcal{T}=\mathcal{N} \backslash \mathcal{F},
$$

where $\mathcal{F}=\mathcal{N} \cap[1,168]$ is the finite node set from Section 3. The two coordinates at each node are its $c$ - and $d$-coefficients. On a pair of lists we use the sum of their norms. A subscript $\mathcal{F}$ or $\mathcal{T}$ restricts the corresponding input or output; the paired finite block has 336 coordinates. Every operator norm is induced by these unweighted norms.

**Proposition 4.1** (Exact interpolation). For every real $k \geq 2.36$, there is a unique pair of positive-node lists in $\mathcal{E}$, with extra coordinates $e_{i}=E_{i} q(k)$, whose full lists $\ell_{i}$ give

$$
\begin{array}{ll}
H_{1}(n)=T_{k}(n), & H_{1}^{\prime}(n)=T_{k}^{\prime}(n), \\
H_{2}(n)=0, & H_{2}^{\prime}(n)=0
\end{array} \quad(n \in \mathcal{N}),
$$

where $H_{1}=p_{\ell_{1}}+K_{p_{\ell_{2}}}$ and $H_{2}=p_{\ell_{2}}+K_{p_{\ell_{1}}}$. Let $\ell_{i}^{\text {ref }}=X_{i} q(k)$, extended by zero on $\mathcal{T}$. Then

$$
\sum_{i=1}^{2}\left\|\ell_{i}^{\text {ref }}\right\|_{1}<4.8, \quad \sum_{i=1}^{2}\left\|\ell_{i}-\ell_{i}^{\text {ref }}\right\|_{1}<2 \cdot 10^{-8}, \quad \sum_{i=1}^{2}\left\|\ell_{i}\right\|_{1}<5 .
$$

The functions $H_{1}, H_{2}$ are entire and real on the real axis. In particular, $H_{1}-T_{k}$ and $H_{2}$ have zeros of order at least two at every positive node, including the nodes that are not lattice radii. Their Gaussian-damped functions form the real radial Schwartz Fourier pair of Lemma 2.4.

The bounded inverse below gives uniqueness for summable coefficient lists with fixed extras and jets prescribed on the larger periodic node set $\mathcal{N}$. This differs from reconstruction using only the actual triangular shells: Talebizadeh Sardari \[30, Theorem 1.7\] constructs infinitely many linearly independent radial Schwartz functions whose values and radial derivatives, and those of their Fourier transforms, vanish on all those shells.

> [!proof]- Proof
> We first solve the exact operator equation on the full space. We then bound the size and residual of the finite reference lists and use the same block equations to estimate their correction.
>
> The coupled jet equation. Write $a_{i} \in \mathcal{E}$ for the positive-node part of $\ell_{i}$. By (2.11) and (2.22), the desired equations are
>
> $$
> \mathcal{L}\binom{a_{1}}{a_{2}}:=\left(\begin{array}{cc}
> I & -S \\
> -S & I
> \end{array}\right)\binom{a_{1}}{a_{2}}=\binom{\mathcal{J} T_{k}+S_{e} e_{2}}{S_{e} e_{1}} .
> $$
>
> Here $S$ acts on positive-node inputs, while $S_{e}$ acts on the three extra coordinates. Both are bounded by Lemma 2.5. The target belongs to $\mathcal{E}$ as well. Indeed, $T_{k}^{\prime}(n)=-e^{-k(n-1)}$, and (2.9) gives
>
> $$
> \left|\frac{T_{k}(n)}{Q_{n}}\right|+\left|\frac{T_{k}^{\prime}(n)-D_{n} T_{k}(n)}{Q_{n}}\right| \leq \frac{1+(1+2.12) / k}{1.75} e^{-k(n-1)} .
> $$
>
> The right side is summable, uniformly after replacing $k$ by 2.36 . We will use the exact constant
>
> $$
> c_{*}:=\frac{1+(1+2.12) / 2.36}{1.75}=\frac{548}{413}<\frac{4}{3} .
> $$
>
> The finite block. Let $D=\widetilde{S}_{\mathcal{F} \mathcal{F}}$ and form the paired quadrature block
>
> $$
> \mathcal{L}_{D}=\left(\begin{array}{cc}
> I & -D \\
> -D & I
> \end{array}\right) .
> $$
>
> With $\eta=.004^{8}$, submultiplicativity and Proposition 3.3 give $\left\|D^{512}\right\|=\left\|\left(D^{64}\right)^{8}\right\|<\eta$. The finite geometric identities for the matrices $V_{+}, V_{-}$in (3.6) yield
>
> $$
> R_{+}=(I-D)^{-1}=V_{+}\left(I-D^{512}\right)^{-1}, \quad R_{-}=(I+D)^{-1}=V_{-}\left(I-D^{512}\right)^{-1} .
> $$
>
> The remaining inverse is its norm-convergent Neumann series. Diagonalizing the two-list block into its sum and difference gives
>
> $$
> \mathcal{L}_{D}^{-1}=\frac{1}{2}\left(\begin{array}{ll}
> R_{+}+R_{-} & R_{+}-R_{-} \\
> R_{+}-R_{-} & R_{+}+R_{-}
> \end{array}\right) .
> $$
>
> Bounding the two output blocks in each column, and using the finite sum-norm bound, gives
>
> $$
> \left\|\mathcal{L}_{D}^{-1}\right\| \leq\left\|R_{+}\right\|+\left\|R_{-}\right\| \leq \frac{\left\|V_{+}\right\|+\left\|V_{-}\right\|}{1-\eta}<\frac{36}{1-\eta}<37 .
> $$
>
> We now replace this quadrature block by the exact one. Apply Lemma 3.1 to orders zero and one with $y=1$. For each basis input, the errors in the two transformed moments are less than $10^{-31}$. In the jet projection their multipliers are bounded by $1 / Q_{n}$ and $\left(1+\left|D_{n}\right|\right) / Q_{n}$, both less than 2. In particular, every entry of $S_{\mathcal{F} \mathcal{F}}-D$, and every entry of $S_{\mathcal{F} e}-\widetilde{S}_{\mathcal{F} e}$, has absolute value less than $10^{-29}$. There are 168 output coordinates. The paired block is off-diagonal, so its column norm has no extra factor of two. Hence
>
> $$
> \left\|\mathcal{L}_{\mathcal{F} \mathcal{F}}-\mathcal{L}_{D}\right\|<2 \cdot 10^{-27} .
> $$
>
> Factoring $\mathcal{L}_{\mathcal{F} \mathcal{F}}$ through $\mathcal{L}_{D}$ and using another Neumann series gives
>
> $$
> \left\|\mathcal{L}_{\mathcal{F} \mathcal{F}}^{-1}\right\|<\frac{37}{1-37 \cdot 2 \cdot 10^{-27}}<40 .
> $$
>
> This bound is for the exact finite block, not for the full inverse.
>
> Solving after elimination of the finite block. The scalar bound (A.4) gives
>
> $$
> U_{168}(1,0)<1.1 \cdot 10^{-14}=: \delta .
> $$
>
> Because (2.25) is uniform in the input node locations, it bounds outputs on $\mathcal{T}$ from either finite or infinite positive-node inputs. Again the two off-diagonal blocks introduce no extra factor in the combined $\ell^{1}$ norm. We obtain
>
> $$
> \left\|\mathcal{L}_{\mathcal{T} \mathcal{F}}\right\|<\delta, \quad\left\|\mathcal{L}_{\mathcal{T} \mathcal{T}}-I\right\|<\delta, \quad\left\|\mathcal{L}_{\mathcal{F} \mathcal{T}}\right\|<4000 .
> $$
>
> The last bound need not be small. We first solve the finite equation for its finite unknowns in terms of the tail unknowns. Substituting that solution into the tail equation leaves the Schur complement
>
> $$
> \mathcal{Q}=\mathcal{L}_{\mathcal{T} \mathcal{T}}-\mathcal{L}_{\mathcal{T} \mathcal{F}} \mathcal{L}_{\mathcal{F} \mathcal{F}}^{-1} \mathcal{L}_{\mathcal{F} \mathcal{T}} .
> $$
>
> It satisfies
>
> $$
> \|\mathcal{Q}-I\|<\delta(1+40 \cdot 4000)=1.760011 \cdot 10^{-9}<1,
> $$
>
> so its Neumann series converges. More explicitly, for any right side $\psi=\left(\psi_{\mathcal{F}}, \psi_{\mathcal{T}}\right)$, the solution is reconstructed by
>
> $$
> \begin{aligned}
> & a_{\mathcal{T}}=\mathcal{Q}^{-1}\left(\psi_{\mathcal{T}}-\mathcal{L}_{\mathcal{T} \mathcal{F}} \mathcal{L}_{\mathcal{F} \mathcal{F}}^{-1} \psi_{\mathcal{F}}\right), \\
> & a_{\mathcal{F}}=\mathcal{L}_{\mathcal{F} \mathcal{F}}^{-1}\left(\psi_{\mathcal{F}}-\mathcal{L}_{\mathcal{F} \mathcal{T}} a_{\mathcal{T}}\right) .
> \end{aligned}
> $$
>
> Every operator in these formulas is bounded. Thus $\mathcal{L}$ is a boundedly invertible operator on the full pair space $\mathcal{E}^{2}$, not merely on a truncation. Applied to (4.3), this proves existence and uniqueness for the specified extras. We henceforth write $a=\left(a_{1}, a_{2}\right)$ for this solution.
>
> Size of the reference lists. The same-column bounds in Proposition 3.3, applied to the nonnegative entries of $q(k)$, give
>
> $$
> \begin{aligned}
> \sum_{i}\left\|r_{i}^{\text {ref }}\right\|_{1} & \leq\left(2.3+\frac{5.6}{k}\right)\left(1+e^{-2 k}+e^{-3 k}+e^{-6 k}+e^{-8 k}\right) \\
> & \leq\left(2.3+\frac{5.6}{2.36}\right)\left(1+e^{-4.72}+e^{-7.08}+e^{-14.16}+e^{-18.88}\right)<4.8 .
> \end{aligned}
> $$
>
> The last comparison is the corresponding scalar bound in (A.4). The norm includes all extras, so $\left\|e_{1}\right\|_{1}+\left\|e_{2}\right\|_{1}<4.8$. The constant coordinates in (3.5) satisfy the sharper bound
>
> $$
> \left|C_{1}\right|+\left|C_{2}\right|=\left|-.0074+\frac{.0115}{k}\right|+\left|.0096-\frac{.017}{k}\right|<.02 .
> $$
>
> Indeed, for $k \geq 2.36$, the first expression inside absolute values is negative and the second is positive; their absolute values are less than . 0074 and .0096, respectively. The exact lists have the same constants because their extras are fixed.
>
> The three finite residual terms. Let $a^{\text {ref }}$ be the paired positive-node part of the reference lists, and let $r$ be the right side of (4.3) minus $\mathcal{L} a^{\text {ref }}$. Put $\gamma_{i}=g_{i} q(k)$, with $g_{i}$ as in (3.6), and define
>
> $$
> \Delta S_{\mathcal{F}}=\left(S_{\mathcal{F} \mathcal{F}}-D, S_{\mathcal{F} e}-\widetilde{S}_{\mathcal{F} e}\right) .
> $$
>
> This map acts on the finite positive-node coordinates followed by the three extras; the reference lists are supported on these coordinates. The finite geometric identities $(I-D) V_{+}=(I+D) V_{-}=I-D^{512}$ give the exact decomposition
>
> $$
> r_{\mathcal{F}}=\binom{\mathcal{J}_{\mathcal{F}} T_{k}-Y q(k)}{0}+\binom{\Delta S_{\mathcal{F}} \mathrm{L}_{2}^{\text {ref }}}{\Delta S_{\mathcal{F}} \ell_{1}^{\text {ref }}}+\binom{D^{512} \gamma_{1}}{D^{512} \gamma_{2}} .
> $$
>
> The three terms are the omitted target data, the quadrature error on the full reference lists, and the finite geometric-sum residual.
>
> The vector $Y q(k)$ reproduces the target jets at 1, 3, 4, 7, 9 and vanishes at the other finite nodes. Summing (4.4) over all integers from 12, a superset of the omitted nodes, and applying the scalar bound in (A.4), gives
>
> $$
> \frac{1+(1+2.12) / 2.36}{1.75} \sum_{n=12}^{\infty} e^{-2.36(n-1)}<8 \cdot 10^{-12} .
> $$
>
> For the quadrature replacement, each basis column has finite output error less than $168 \cdot 10^{-29}$. Multiplication by the combined reference norm in (4.9) therefore costs less than $10^{-24}$, including the extra inputs.
>
> For the third term, we can bound $\gamma_{i}$ without a further matrix estimate. The elementary bound $e^{-2.36}<2 / 21$, proved in the local calculation preceding (A.5), and (4.4) give the first five target jets total norm at most
>
> $$
> c_{*}\left(1+(2 / 21)^{2}+(2 / 21)^{3}+(2 / 21)^{6}+(2 / 21)^{8}\right)<1.35 .
> $$
>
> The exact operator on the extra inputs has norm less than 4000, and its finite quadrature replacement differs by less than $2 \cdot 10^{-27}$. Since the extras have combined norm less than 4.8,
>
> $$
> \left\|\gamma_{1}\right\|_{1}+\left\|\gamma_{2}\right\|_{1}<1.35+\left(4000+2 \cdot 10^{-27}\right) 4.8<20000 .
> $$
>
> The geometric-sum residual is consequently less than $20000 \eta=1.31072 \cdot 10^{-15}<1.4 \cdot 10^{-15}$. Adding the three finite errors yields
>
> $$
> \left\|r_{\mathcal{F}}\right\|_{1}<10^{-11} .
> $$
>
> The tail residual. The positive-node reference lists vanish on $\mathcal{T}$. Their transformed outputs there, including the extras, are bounded by $U_{168}(5, .02)$, using (4.9) and (4.10). For the target part, $\mathcal{T}$ is contained in the integers above 168, so (4.4) gives
>
> $$
> \sum_{n \in \mathcal{T}}\left(\left|\frac{T_{k}(n)}{Q_{n}}\right|+\left|\frac{T_{k}^{\prime}(n)-D_{n} T_{k}(n)}{Q_{n}}\right|\right) \leq c_{*} \frac{e^{-2.36 \cdot 168}}{1-e^{-2.36}}<10^{-170} .
> $$
>
> The last inequality is the local target-tail calculation (A.5). The scalar bound (A.4) retains the separate strict margin $U_{168}(5, .02)<8.3 \cdot 10^{-14}-10^{-170}$. Therefore
>
> $$
> \left\|r_{\mathcal{T}}\right\|_{1} \leq U_{168}(5, .02)+10^{-170}<8.3 \cdot 10^{-14} .
> $$
>
> Correction size and exact jets. Put $u_{\mathcal{F}}=\left\|\left(a-a^{\text {ref }}\right)_{\mathcal{F}}\right\|_{1}$ and $u_{\mathcal{T}}=\left\|\left(a-a^{\text {ref }}\right)_{\mathcal{T}}\right\|_{1}$. Take the finite and tail blocks of $\mathcal{L}\left(a-a^{\text {ref }}\right)=r$. Using (4.7), (4.8), (4.13), and (4.14) gives
>
> $$
> \begin{aligned}
> & u_{\mathcal{F}} \leq 40\left(10^{-11}+4000 u_{\mathcal{T}}\right), \\
> & u_{\mathcal{T}} \leq 8.3 \cdot 10^{-14}+1.1 \cdot 10^{-14}\left(u_{\mathcal{F}}+u_{\mathcal{T}}\right) .
> \end{aligned}
> $$
>
> Substituting the first inequality into the second gives
>
> $$
> u_{\mathcal{T}} \leq \frac{8.3 \cdot 10^{-14}+4.4 \cdot 10^{-24}}{1-1.760011 \cdot 10^{-9}}<8.31 \cdot 10^{-14}, \quad u_{\mathcal{F}}<1.37 \cdot 10^{-8} .
> $$
>
> Their sum is less than $2 \cdot 10^{-8}$. The extras did not change, so this is the full-list correction in (4.2). Adding (4.9) gives the combined exact norm less than 5.
>
> Finally, (4.3) is exactly $\mathcal{J} H_{1}=\mathcal{J} T_{k}$ and $\mathcal{J} H_{2}=0$. The definition of $\mathcal{J}$ recovers both values and first derivatives at every node of $\mathcal{N}$, proving (4.1). The functions $p_{\ell_{i}}$ and $K_{p_{\ell_{i}}}$ are entire and real on the real axis by Section 2; $T_{k}$ is entire as well. The jet identities are therefore genuine double zeros. Lemma 2.4 supplies the Schwartz Fourier pair. $\square$



## 5 Signs on every radius and parameter

Fix a real $k \geq 2.36$, and take the exact lists $\ell_{1}, \ell_{2}$ from Proposition 4.1. Write $p_{i}=p_{\ell_{i}}$, and combine the two desired inequalities into the slacks

$$
F_{i}(s)=\sigma_{i} H_{i}(s)+\delta_{i} T_{k}(s), \quad\left(\sigma_{1}, \sigma_{2}\right)=(-1,1), \quad \delta_{i}=\mathbf{1}_{\{i=1\}} .
$$

Thus we must prove $F_{1}, F_{2} \geq 0$ on $[0, \infty)$. Exact interpolation already gives

$$
F_{i}(m)=F_{i}^{\prime}(m)=0 \quad(m \in \mathcal{N}) .
$$

The reference lists are $X_{i} q(k)$, extended by zero beyond $M=168$. Throughout this section, $H_{i}^{\text {ref }}$ denotes the function formed from those lists with the exact direct and transformed spectral integrals. Only the finite coefficient rows of Section 3 use quadrature.

The gaps in the full zero set have repeating lengths $1,2,1,3,2,3$. The signed half-gaps centered at the nodes through 88 therefore cover exactly

$$
\left[0, s_{0}\right], \quad s_{0}=89.5 .
$$

The last is the right half-gap from 88 to the midpoint 89.5 of the gap to 91. Every signed half-length satisfies $1 / 2 \leq|y| \leq 3 / 2$. At the origin there is only the half-gap \[0, 1/2\], with $\nu=0$; at every positive center, $\nu=2$. Figure 1 records the junction with the tail.

### 5.1 Quotients after subtracting values and slopes

Recall the quotient $\mathcal{D}_{m, 2}$ introduced before the finite polynomial rows in Section 3. For a twice continuously differentiable function $u$, Taylor’s formula gives

$$
\mathcal{D}_{m, 2} u(s)=\frac{u(s)-u(m)-(s-m) u^{\prime}(m)}{(s-m)^{2}}=\int_{0}^{1}(1-v) u^{\prime \prime}(m+v(s-m)) \mathrm{d} v .
$$

The integral also gives the removable value at $s=m$. As before, $\mathcal{D}_{0,0} u=u$ at the origin. On a prescribed half-gap $s=m+y x, 0 \leq x \leq 1$, the relevant quotient is

$$
\mathcal{D}_{m, \nu} F_{i}(s)=\sigma_{i} \mathcal{D}_{m, \nu} H_{i}(s)+\delta_{i} \mathcal{D}_{m, \nu} T_{k}(s) .
$$

![Figure 1](<https://cdn.mathpix.com/cropped/6e39b838-2765-4323-b197-c739a39086c3-27.jpg?height=319&width=1046&top_left_y=253&top_left_x=533>)

Figure 1: The finite inequalities cover the half-gaps through $s_{0}$. In the tail, 91 is a nearest node on \[89.5, 92\], then 93 on \[92, 94.5\], and so on. A double zero at the chosen node turns the uniform second-derivative estimate into a quadratic remainder bound.

For $m>0$, (5.1) makes this equal to $F_{i}(s) /(s-m)^{2}$ away from the center. The deletion is performed on each function before any approximation is made, so a nonzero constant or linear approximation error is never divided by $(s-m)^{2}$.

Moving from the exact lists to the reference lists. Their combined $\ell^{1}$ distance is less than $2 \cdot 10^{-8}$. A unit list has spectral variation at most 36, direct frequency modulus at most one, and transformed bounds $|\lambda|<3,|z|<3$. The transformed damping has positive exponent $\pi \operatorname{Im} z$, so there is no exponential growth at nonnegative radii. Taylor’s integral formula and the derivative estimates of Section 2 therefore give the following bound. Each $H_{i}-H_{i}^{\text {ref }}$ contains a direct error from one list and a transformed error from the other. The $\ell^{1}$ norms of the two list differences add to less than $2 \cdot 10^{-8}$, so the larger of the two kernel bounds controls the sum:

$$
\begin{aligned}
\sup _{s \text { in the half-gap }}\left|\mathcal{D}_{m, \nu}\left(H_{i}-H_{i}^{\text {ref }}\right)(s)\right| & \leq \frac{36}{\nu!}\left(2 \cdot 10^{-8}\right) \max \left\{\pi^{\nu}, 3(3 \pi)^{\nu}\right\} \\
& <.00011 \text {. }
\end{aligned}
$$

For $\nu=0$, this is the zeroth-derivative estimate. For $\nu=2$, the factor $1 / 2$ is $\int_{0}^{1}(1-v) \mathrm{d} v$, and the last comparison is the scalar bound in (A.4). No zero jet is required of the reference function; only the exact slack uses (5.1).

Replacing the reference quotient by its finite polynomial. The entire Taylor series gives, in both cases $\nu=0,2$,

$$
\sigma_{i} \mathcal{D}_{m, \nu} H_{i}^{\mathrm{ref}}(m+y x)=\sum_{r=0}^{\infty} \sigma_{i} \frac{y^{r}}{(r+\nu)!}\left(H_{i}^{\mathrm{ref}}\right)^{(r+\nu)}(m) x^{r} .
$$

The rows $l_{i, r}$ in (3.8) replace the included derivatives by quadrature. We claim

$$
\sup _{0 \leq x \leq 1}\left|\sigma_{i} \mathcal{D}_{m, \nu} H_{i}^{\mathrm{ref}}(m+y x)-\sum_{r=0}^{40} l_{i, r} q(k) x^{r}\right|<.000001 .
$$

For the included coefficients, Lemma 3.1 controls the scaled moment of order $r+\nu$. The row above has the additional multiplier $y^{-\nu}$, whose absolute value is at most 4. By (4.9), the combined reference-list norm is less than $4.8<5$. Summing the 41 coefficient errors therefore gives at most $41 \cdot 4 \cdot 5 \cdot 10^{-31}$.

For the omitted powers, put $Y=|y|$ and $l=41+\nu$. Their total is at most

$$
\frac{Y^{-\nu} 36 \cdot 5}{l!(1-3 \pi Y /(l+1))}\left((\pi Y)^{l}+3 \max _{1 \leq j \leq 6} e^{-\pi \operatorname{Im} z\left(t_{j}\right) m}\left(\pi\left|z\left(t_{j-1}\right)\right| Y\right)^{l}\right) .
$$

Indeed, each direct derivative contributes a factor $i \pi t$, and each transformed derivative a factor $i \pi z(t)$. On $\left[t_{j-1}, t_{j}\right]$, both $\operatorname{Im} z(t)$ and $|z(t)|$ decrease. Thus the right endpoint maximizes $e^{-\pi \operatorname{Im} z(t) m}$, while the left endpoint bounds the largest frequency modulus, including the endpoint atoms. For each fixed frequency, the ratio of successive terms in the absolute exponential series is at most $3 \pi Y /(l+1)<1$. Summing this geometric majorant and then integrating against total variation gives the displayed denominator. The factor $36 \cdot 5$ bounds the combined spectral variation of the reference inputs.

The scalar calculation in Appendix A replaces the maximum in (5.5) by the larger sum over all six intervals. For

$$
(m, Y, \nu)=(0,1 / 2,0), \quad(1,1,2), \quad(3,1,2), \quad(4,3 / 2,2),
$$

it gives, respectively, upper bounds $1.8 \cdot 10^{-19}, 10^{-11}, 3 \cdot 10^{-16}$, and $2 \cdot 10^{-11}$, all below $10^{-8}$. These four cases cover every half-gap. The origin is the first case; the largest half-lengths at 1 and 3 are one; and every later center is at least 4 with half-length at most $3 / 2$. For fixed $\nu$, the expression decreases as $m$ increases or $Y$ decreases: its powers contain $Y^{l-\nu}=Y^{41}$, and the positive geometric denominator also improves when $Y$ decreases. Adding the included quadrature error proves (5.4).

### 5.2 Lower supports for every target regime

**Lemma 5.1** (Exponential supports). Let $K, J$ be consecutive endpoints of the parameter partition in Section 3, and let $K \leq k \leq J$, with no upper restriction when $J=\infty$. On every prescribed half-gap, the coefficients $a_{r}^{*}$ from (3.9) satisfy

$$
\mathcal{D}_{m, \nu} T_{k}(m+y x) \geq \sum_{r=0}^{40} a_{r}^{*} x^{r}-.000001 \quad(0 \leq x \leq 1)
$$

> [!proof]- Proof
> At the origin, $0 \leq s \leq 1 / 2$, and
>
> $$
> \frac{\partial T_{k}(s)}{\partial k}=T_{k}(s)\left(1-s-\frac{1}{k}\right)>0
> $$
>
> because $k \geq 2.36>2$. Replacing $k$ by $K$ therefore lowers the target. The Taylor polynomial of $T_{K}(y x)$ through degree 40 has coefficients $\left(e^{K} / K\right)(-K y)^{r} / r!$, exactly the first case in (3.9).
>
> At the first positive node, write $u=s-1$. The deleted quotient is
>
> $$
> \mathcal{D}_{1,2} T_{k}(1+u)=\frac{e^{-k u}-1+k u}{k u^{2}},
> $$
>
> with value $k / 2$ at $u=0$. For $u \neq 0$, its derivative with respect to $k$ is
>
> $$
> \frac{1-(1+k u) e^{-k u}}{k^{2} u^{2}} \geq 0,
> $$
>
> by $e^{k u} \geq 1+k u$. The same monotonicity holds at the removable value. This works for both signed half-gaps, including negative $u$. Replacing $k$ by $K$ again lowers the quotient, and its Taylor coefficients are $K(-K y)^{r} /(r+2)!$, the second case in (3.9).
>
> In both cases the left endpoint satisfies $K \leq 6$, even for the last, unbounded parameter interval. At the origin $K|y| \leq 3$, and at node $1 K|y| \leq 6$. Also $e^{K} / K$ increases for $K>1$, so its value is at most $e^{6} / 6$. The absolute tails after degree 40 are bounded by
>
> $$
> \frac{e^{6}}{6} \frac{3^{41}}{41!(1-3 / 42)}<8 \cdot 10^{-29}<10^{-6}, \quad \frac{6 \cdot 6^{41}}{43!(1-6 / 44)}<10^{-20}<10^{-6}
> $$
>
> using the scalar comparisons in Appendix A. Thus no Taylor estimate with unbounded $k$ is needed. At every positive node, Taylor’s integral formula also gives the general nonnegative support
>
> $$
> \mathcal{D}_{m, 2} T_{k}(m+u)=k \int_{0}^{1}(1-v) e^{-k(m-1+v u)} \mathrm{d} v \geq 0
> $$
>
> This handles all cases in which (3.9) prescribes zero. It remains to justify the stronger constant at $m=3$ for finite $J$. Here $-1 \leq u \leq 1 / 2$, so $a=2+v u \geq 1$. The function $k e^{-a k}$ decreases for $k \geq 2.36$, and (5.6) is at least
>
> $$
> J \int_{0}^{1}(1-v) e^{-J(2+v u)} \mathrm{d} v .
> $$
>
> The probability density $2(1-v)$ on \[0, 1\] has mean 1/3. Jensen’s inequality for the exponential therefore bounds this expression below by
>
> $$
> \frac{J}{2} e^{-J(2+u / 3)} \geq \frac{J}{2} e^{-13 J / 6},
> $$
>
> which is the third case of (3.9). When $J=\infty$, the prescribed support is zero and (5.6) applies. $\square$



### 5.3 The bounded radial range

**Lemma 5.2** (Signs on the finite half-gaps). For every real $k \geq 2.36$, the exact slacks satisfy $F_{i}(s) \geq 0$ for $0 \leq s \leq s_{0}, i=1,2$.

> [!proof]- Proof
> Choose a half-gap and a parameter interval containing $k$. Combine the finite rows and the target support into
>
> $$
> \Phi_{i}(x ; k)=\sum_{r=0}^{40}\left(l_{i, r} q(k)+\delta_{i} a_{r}^{*}\right) x^{r} .
> $$
>
> By the Bernstein conversion defining (3.8), the coefficient of the $d$-th degree-40 Bernstein basis function is
>
> $$
> L_{i, d} q(k)+\delta_{i} \sum_{r=0}^{d} \omega_{d r} a_{r}^{*} .
> $$
>
> The containing-box lower evaluation (3.7) applies to the physical vector $q(k)$. Together with Proposition 3.3, it makes every coefficient above strictly greater than .001. The Bernstein basis functions are nonnegative and sum to one on \[0, 1\], so $\Phi_{i}(x ; k)>.001$ on that entire interval.
>
> Apply (5.3), (5.4), and Lemma 5.1 to (5.2). The result is the strict quotient margin
>
> $$
> \mathcal{D}_{m, \nu} F_{i}(m+y x)>.001-.00011-.000001-.000001=.000888>0 .
> $$
>
> At the origin this is the desired inequality. At a positive center, multiplication by $(s-m)^{2}$ proves the inequality away from the center, and (5.1) supplies equality at the center. The half-gaps cover $\left[0, s_{0}\right]$, while the five parameter intervals cover every finite $k \geq 2.36$. $\square$



### 5.4 The tail and its quadratic scale

Beyond $s_{0}$, the low-node rational part of each direct cardinal function has a positive signed value. We will group the high-node terms, the transformed function, and the target into a single remainder. That sum has a small second derivative and exact double zeros; its individual terms need not have zero jets. The following geometric bound lets us compare the positive part and the remainder on the same squared-distance scale.

**Lemma 5.3** (Quadratic barrier for the sine product). For every real $s$, let $m \in \mathcal{Z}$ be any nearest point of the full periodic zero set, so $|s-m|=\min _{n \in \mathcal{Z}}|s-n|$. Then

$$
P(s) \geq .68(s-m)^{2} .
$$

> [!proof]- Proof
> The set $\mathcal{Z}$ is discrete and periodic, so a nearest point exists. Between a zero $m$ and either adjacent midpoint, the quotient $P(s) /(s-m)^{2}$ is positive after its removable value is filled in. Its logarithm is concave. For the factor vanishing at $m$, with $u=s-m$,
>
> $$
> \frac{\mathrm{d}^{2}}{\mathrm{~d} u^{2}} \log \left(\frac{\sin ^{2}(\pi u / 12)}{u^{2}}\right)=\frac{2}{u^{2}}-2\left(\frac{\pi}{12}\right)^{2} \csc ^{2}\left(\frac{\pi u}{12}\right) \leq 0
> $$
>
> for $u \neq 0$, by $|\sin x| \leq|x|$, and the inequality extends through the removable value. Every other sine factor has nonpositive logarithmic second derivative on this half-gap. A concave function is bounded below by the smaller of its endpoint values, so the quotient is bounded below by its smaller value at the center and the midpoint.
>
> At the center, the periodicity of $P$ reduces the removable value to the corresponding node value $Q_{n}>1.75$ in (2.9). At the midpoints, the exact values are
>
> | gap modulo 12 | $P(s) /(s-m)^{2}$ at its midpoint |
> |:--------------|:--------------------------------------|
> | , \[3, 4\]    | $12-8 \sqrt{2}$                 |
> |               | 1                                     |
> | , \[9, 12\]   | $\frac{8}{9}(3+\sqrt{2}+\sqrt{3}+\sqrt{6})$                 |
> |               | 9                                     |
>
> Here the denominator is the square of the half-gap length, independent of which endpoint is chosen at a tie. For clarity, the smallest entry can be derived directly. At $s=1 / 2$, put $\theta=\pi / 24$ and pair the unsquared factors for residues (1, 7), (3, 9), and (0, 4). Product-to-sum gives
>
> $$
> \begin{aligned}
> (2 \sin (-\theta))(2 \sin (-13 \theta)) & =2 \sin (\pi / 12), \\
> (2 \sin (-5 \theta))(2 \sin (-17 \theta)) & =2 \sin (5 \pi / 12), \\
> (2 \sin \theta)(2 \sin (-7 \theta)) & =1-\sqrt{2} .
> \end{aligned}
> $$
>
> The product of the first two right sides is one. Thus $P(1 / 2) /(1 / 2)^{2}=4(1-\sqrt{2})^{2}=12-8 \sqrt{2}$. The same product-to-sum calculation at the other midpoints gives the remaining entries. The identity $P(4-s)=P(s)$, which follows from invariance of $L$ under $a \mapsto 4-a$ modulo 12, accounts for the paired gap types in the table. The smallest entry satisfies $12-8 \sqrt{2}>.6862>.68$, as recorded in Appendix A; every other entry is larger than . 68 as well. The half-gaps cover the real line, proving the claim, including the zero values themselves. $\square$



**Lemma 5.4** (Signs in the tail). For every real $k \geq 2.36$, the exact slacks satisfy $F_{i}(s) \geq 0$ for $s \geq s_{0}, i=1,2$.

> [!proof]- Proof
> We first bound the low-node rational contribution, then compare the remaining term on the same quadratic scale.
>
> The low-node rational part. Separate each direct cardinal function as
>
> $$
> \begin{aligned}
> R_{i, 0}(s) & =C_{i}+\sum_{\substack{n \in \mathcal{N}_{0} \\
> n \leq 88}}\left(\frac{c_{i n}}{(s-n)^{2}}+\frac{d_{i n}}{s-n}\right), \\
> p_{i}(s) & =P(s) R_{i, 0}(s)+p_{i, \text { high }}(s) .
> \end{aligned}
> $$
>
> The high function contains precisely the node columns beginning at 91 and no constant column. Every denominator in $R_{i, 0}$ is positive for $s \geq s_{0}$. We claim
>
> $$
> \sigma_{i} R_{i, 0}(s)>.002 \quad\left(s \geq s_{0}\right) .
> $$
>
> For the reference lists, use the decomposition preceding (3.12), which groups the simple-pole rows into their common $1 / s$ numerator before taking negative parts. In the parameter box containing $k$, each numerator row $l$ has the nonpositive lower bound $\eta_{K, J}(l)=\min \left(0,[l]_{K, J}\right)$. The reciprocal factors are nonnegative and nonincreasing for $s \geq s_{0}$, so their products with these lower bounds give a value at least as large as at $s_{0}$; the constant row retains its full lower bound $\left[C_{i}^{*}\right]_{K, J}$. Thus (3.12) gives $\sigma_{i} R_{i, 0}^{\text {ref }}(s)>.0021$.
>
> The passage to the exact list changes this rational function by less than $2 \cdot 10^{-8}$. Indeed, $s-n \geq 1.5$ for every low node, so both reciprocal coefficient factors have modulus at most one, as does the constant factor; apply the full-list correction in (4.2). Since $.0021-2 \cdot 10^{-8}>.002$, this proves (5.8).
>
> The high-node list and the remainder. For the exact pair define the coupled input sizes
>
> $$
> w=\sum_{i=1}^{2} \sum_{n \in \mathcal{N}_{0}}\left(\left|c_{i n}\right|+\left|d_{i n}\right|\right), \quad c=\sum_{i=1}^{2}\left|C_{i}\right| .
> $$
>
> The full-list norm and the fixed extras give $w+c<5$ and $c<.02$, by (4.2) and (4.10). At every node $n \geq 91$, the exact equations (4.3) read
>
> $$
> \left(c_{1 n}, d_{1 n}\right)=\left(S \ell_{2}\right)_{n}+\left(\mathcal{J} T_{k}\right)_{n}, \quad\left(c_{2 n}, d_{2 n}\right)=\left(S \ell_{1}\right)_{n} .
> $$
>
> Here $S \ell_{i}=-\mathcal{J} K_{p_{i}}$ includes all input coordinates, including the extras. Applying Lemma 2.5 to both lists with their summed input bounds $w, c$, the combined high-node norm is at most $U_{91}(w, c)$ plus the target geometric majorant
>
> $$
> \frac{1+(1+2.12) / 2.36}{1.75} \frac{e^{-2.36 \cdot 90}}{1-e^{-2.36}}<10^{-89} .
> $$
>
> This follows from (4.4) by overcounting with all integers from 91; the last comparison is the local calculation (A.6). The finer scalar bound in (A.4) is $U_{91}(5, .02)<2.2711 \cdot 10^{-7}$. Since $U_{91}$ is increasing in both input bounds, we obtain
>
> $$
> \sum_{i=1}^{2} \sum_{\substack{n \in \mathcal{N} \\ n \geq 91}}\left(\left|c_{i n}\right|+\left|d_{i n}\right|\right)<2.2711 \cdot 10^{-7}+10^{-89}<2.4 \cdot 10^{-7} .
> $$
>
> The difference between $2.2711 \cdot 10^{-7}$ and $2.4 \cdot 10^{-7}$ leaves room for this target contribution. Define
>
> $$
> Z_{i}(s)=\sigma_{i}\left(p_{i, \operatorname{high}}(s)+K_{p_{3-i}}(s)\right)+\delta_{i} T_{k}(s) .
> $$
>
> Then
>
> $$
> F_{i}(s)=\sigma_{i} P(s) R_{i, 0}(s)+Z_{i}(s) .
> $$
>
> We have the uniform bound
>
> $$
> \sup _{s \geq s_{0}}\left|Z_{i}^{\prime \prime}(s)\right|<.0002 .
> $$
>
> To verify it, the direct high columns contribute at most $36 \pi^{2}\left(2.4 \cdot 10^{-7}\right)$. For the low-frequency transformed term, the actual coupled full-list norm gives the important estimate
>
> $$
> 25 c+36 w \leq 36(c+w)<180 .
> $$
>
> Thus the \[0, 5/6\] variation in (2.28), which includes the atom at $5 / 6$, is bounded by $36 \cdot 5$. On (5/6, 1\], we may separately use $w<5$ and $c<.02$; the only atom there is at 1 and contributes $2 c<.04$. Finally, $T_{k}^{\prime \prime}(s)=k e^{-k(s-1)}$. Its supremum over $s \geq s_{0}, k \geq 2.36$, occurs at $s=s_{0}, k=2.36$, since $s_{0}-1>1 / 2.36$. The resulting four-term bound is
>
> $$
> \begin{aligned}
> & 36 \pi^{2}\left(2.4 \cdot 10^{-7}\right)+3(3 \pi)^{2} 36 \cdot 5 e^{-.70 s_{0}} \\
> & \quad+1.25(1.32 \pi)^{2}\left(\frac{2.54 \cdot 5}{s_{0}}+.04\right) e^{-.187 s_{0}}+2.36 e^{-2.36\left(s_{0}-1\right)}<8.5485 \cdot 10^{-5}<.0002
> \end{aligned}
> $$
>
> by the scalar comparison in Appendix A. This proves (5.10). At every node $m \in \mathcal{N}$ with $m \geq 91, R_{i, 0}$ is regular and $P$ has a double zero. Subtracting its product from the exact slack jets in (5.9) therefore gives
>
> $$
> Z_{i}(m)=Z_{i}^{\prime}(m)=0 \quad(m \in \mathcal{N}, m \geq 91) .
> $$
>
> These zeros use the exact interpolation equations, not merely the small norm of the high list. Comparison at a nearest zero. For $s \geq s_{0}$, choose a nearest point $m \in \mathcal{Z}$ with $m \geq 91$. Such a choice is possible throughout the tail; at $s=s_{0}$, choose 91 from the tied points 88 and 91. The segment joining $s$ and $m$ stays in $\left[s_{0}, \infty\right)$. Taylor’s integral formula, using (5.10) and (5.11), gives
>
> $$
> \left|Z_{i}(s)\right| \leq .0001(s-m)^{2} .
> $$
>
> On the other hand, (5.8) and Lemma 5.3 imply
>
> $$
> \sigma_{i} P(s) R_{i, 0}(s) \geq .68 \cdot .002(s-m)^{2} .
> $$
>
> Since $.68 \cdot .002>.0001$, (5.9) gives $F_{i}(s) \geq 0$. At a node the exact zero value gives the same conclusion, without division by a vanishing factor. $\square$



> [!proof]- Proof of Theorem 2
> 1. For every real $k \geq 2.36$, Proposition 4.1 supplies real summable lists with the prescribed extras. Section 2 makes $H_{1}, H_{2}$ entire and real on the real axis, and Lemma 2.4 gives the real radial Schwartz Fourier pair
>
> $$
> f(x)=e^{-\pi h b|x|^{2}} H_{1}\left(b|x|^{2}\right), \quad \widehat{f}(\xi)=e^{-\pi h b|\xi|^{2}} H_{2}\left(b|\xi|^{2}\right) .
> $$
>
> Lemmas 5.2 and 5.4 cover all $s \geq 0$, so $H_{1}(s) \leq T_{k}(s)$ and $H_{2}(s) \geq 0$. The exact jets are
>
> $$
> H_{1}(n)=T_{k}(n), \quad H_{1}^{\prime}(n)=T_{k}^{\prime}(n), \quad H_{2}(n)=H_{2}^{\prime}(n)=0 \quad(n \in \mathcal{N}) .
> $$
>
> This proves the theorem. $\square$



## 6 From Gaussian pairs to energy comparisons

The preceding sections construct the Fourier pair in Theorem 2.1. We now turn that pair into a sharp energy bound for every Gaussian. Two steps are needed. First, Fourier nonnegativity gives a lower bound for any locally finite configuration with the stated centered density. Second, scaling and Fourier complementation turn the normalized pair into a minorant for every positive Gaussian parameter. Section 7 then completes the universal-energy theorem by positive mixtures. The renormalized and jellium consequences are treated separately in Section 8.

### 6.1 An area comparison under centered density

Recall that $B_{R}$ is the centered closed disk, $\mathcal{C}_{R}=\mathcal{C} \cap B_{R}$, and $N_{R}=\# \mathcal{C}_{R}$. The only geometric limit used below is $N_{R} /\left(\pi R^{2}\right) \rightarrow 1$. The density-only linear-programming argument is due to Cohn and de Courcy-Ireland \[5, Proposition 2.2\], whose background-measure comparison follows Cohn and Zhao \[10, Theorem 3.3\]. The latter is a packing theorem; its exclusion-distance hypothesis is not an assumption here. We give the argument for the exact auxiliary class used in this paper.

**Proposition 6.1** (Linear programming with centered disk density). Let $f$ be a real even Schwartz function on $\mathbb{R}^{2}$ whose Fourier transform is nonnegative. Every locally finite configuration $\mathcal{C} \subset \mathbb{R}^{2}$ with centered disk density one satisfies

$$
\liminf _{R \rightarrow \infty} \frac{1}{N_{R}} \sum_{\substack{x, y \in \mathcal{C}_{R} \\ x \neq y}} f(x-y) \geq \hat{f}(0)-f(0) .
$$

The same lower bound holds if $f(x-y)$ is replaced by $\Phi(x-y)$, where $\Phi: \mathbb{R}^{2} \backslash\{0\} \rightarrow[0, \infty)$ satisfies $\Phi(z) \geq f(z)$.

> [!proof]- Proof
> For finite real signed measures $\mu, \nu$ on $\mathbb{R}^{2}$, define
>
> $$
> Q(\mu, \nu)=\iint f(x-y) \mathrm{d} \mu(x) \mathrm{d} \nu(y), \quad \widehat{\mu}(\xi)=\int e^{-2 \pi i x \cdot \xi} \mathrm{~d} \mu(x) .
> $$
>
> Fourier inversion and Fubini’s theorem give
>
> $$
> Q(\mu, \nu)=\int_{\mathbb{R}^{2}} \widehat{f}(\xi) \overline{\widehat{\mu}(\xi)} \widehat{\nu}(\xi) \mathrm{d} \xi .
> $$
>
> Indeed, $\widehat{f}$ is integrable and the transforms of finite measures are bounded. Since $\widehat{f} \geq 0$, this is a positive-semidefinite form and therefore satisfies Cauchy-Schwarz.
>
> Put $a=\widehat{f}(0)=\int f \geq 0$ and $\mu_{R}=\sum_{x \in \mathcal{C}_{R}} \delta_{x}$. If $a=0$, positivity gives $Q\left(\mu_{R}, \mu_{R}\right) / N_{R} \geq a$ whenever $N_{R}>0$. Suppose now that $a>0$. Fix $\varepsilon>0$ and let
>
> $$
> \nu_{R}=1_{B_{(1+\varepsilon) R}} \mathrm{~d} x, \quad V_{R}=\pi(1+\varepsilon)^{2} R^{2} .
> $$
>
> For every $x \in B_{R}$, the disk $B_{(1+\varepsilon) R}-x$ contains $B_{\varepsilon R}$. Thus
>
> $$
> \left|Q\left(\mu_{R}, \nu_{R}\right)-N_{R} a\right| \leq N_{R} \int_{|z| \geq \varepsilon R}|f(z)| \mathrm{d} z=o\left(N_{R}\right) .
> $$
>
> The estimate is uniform in the locations of all points of $\mathcal{C}_{R}$; it does not use a bound on their number in any smaller disk.
>
> ![Figure 1](<https://cdn.mathpix.com/cropped/6e39b838-2765-4323-b197-c739a39086c3-34.jpg?height=550&width=856&top_left_y=255&top_left_x=626>)
>
> Figure 2: The comparison disk contains a disk of radius $\varepsilon R$ around every $x \in \mathcal{C}_{R}$. This containment gives the uniform tail error in (6.2), including for clustered points.
>
> The area self-term has the limit
>
> $$
> \frac{Q\left(\nu_{R}, \nu_{R}\right)}{V_{R}}=\int_{\mathbb{R}^{2}} f(z) \frac{\left|B_{(1+\varepsilon) R} \cap\left(B_{(1+\varepsilon) R}-z\right)\right|}{V_{R}} \mathrm{~d} z \longrightarrow a .
> $$
>
> For each fixed $z$, the overlap fraction tends to one and is between zero and one. Dominated convergence therefore applies with dominator $|f|$. In particular, $Q\left(\nu_{R}, \nu_{R}\right)>0$ for all sufficiently large $R$. Cauchy-Schwarz and (6.2) now yield
>
> $$
> \frac{Q\left(\mu_{R}, \mu_{R}\right)}{N_{R}} \geq \frac{\left|Q\left(\mu_{R}, \nu_{R}\right)\right|^{2}}{N_{R} Q\left(\nu_{R}, \nu_{R}\right)}=\frac{N_{R}}{V_{R}} \frac{(a+o(1))^{2}}{a+o(1)} .
> $$
>
> Since $N_{R} / V_{R} \rightarrow(1+\varepsilon)^{-2}$, taking the lower limit in $R$ and then letting $\varepsilon \downarrow 0$ proves
>
> $$
> \liminf _{R \rightarrow \infty} \frac{Q\left(\mu_{R}, \mu_{R}\right)}{N_{R}} \geq a .
> $$
>
> There are exactly $N_{R}$ diagonal terms, each equal to $f(0)$, so removing them proves (6.1). The assertion for $\Phi$ follows by termwise comparison of each finite off-diagonal sum. $\square$



### 6.2 Sharp pairs for every Gaussian parameter

The normalized theorem directly covers $\alpha \geq 1$. Fourier complementation supplies $0<\alpha<1$. This is the Gaussian form of the duality in Cohn and Miller \[9, Section 6\]; we give the calculation to fix the dimension-two factor and the two contact sets.

**Lemma 6.2** (Gaussian duality). For every $\alpha>0$, let $G_{\alpha}(x)=e^{-\pi \alpha|x|^{2}}$. There is a real radial Schwartz function $f_{\alpha}$ such that, pointwise,

$$
\begin{aligned}
f_{\alpha} \leq G_{\alpha}, & \widehat{f}_{\alpha} \geq 0, \\
f_{\alpha}(a)=G_{\alpha}(a) \quad(a \in A \backslash\{0\}), & \widehat{f}_{\alpha}(w)=0 \quad\left(w \in A^{*} \backslash\{0\}\right) .
\end{aligned}
$$

> [!proof]- Proof
> For $\alpha \geq 1$, take
>
> $$
> k=\pi(\alpha / b-h) \geq \pi(2 / \sqrt{3}-2 / 5)>2.36 .
> $$
>
> The elementary comparison is proved in Appendix A. Let $f$ be the function supplied by Theorem 2.1 for this $k$, and define $f_{\alpha}=k e^{-k} f$. The multiplier is positive, so $\widehat{f}_{\alpha} \geq 0$. With $s=b|x|^{2}$, the upper bound for $f_{\alpha}$ becomes
>
> $$
> k e^{-k} e^{-\pi h s} T_{k}(s)=e^{-(\pi h+k) s}=e^{-\pi \alpha|x|^{2}} .
> $$
>
> The shell containment and $A^{*}=J A$ from Section 2 place every nonzero direct and dual shell in $\mathcal{N}$. The value contacts in (2.4) therefore give (6.3).
>
> For $0<\alpha<1$, put $\beta=1 / \alpha$ and use the function already constructed for $\beta>1$. Define its nonnegative radial Schwartz slacks
>
> $$
> q_{\beta}=G_{\beta}-f_{\beta}, \quad r_{\beta}=\widehat{f}_{\beta} .
> $$
>
> The Fourier transform applied twice is reflection, which is immaterial for these radial functions. Thus $G_{\beta}=q_{\beta}+\widehat{r}_{\beta}$. The dimension-two Gaussian transform from (2.20) gives
>
> $$
> \beta^{-1} G_{\alpha}=\widehat{G}_{\beta}=\widehat{q}_{\beta}+r_{\beta} .
> $$
>
> Set
>
> $$
> f_{\alpha}=\beta \widehat{q}_{\beta} .
> $$
>
> Then $G_{\alpha}-f_{\alpha}=\beta r_{\beta} \geq 0$ and $\widehat{f}_{\alpha}=\beta q_{\beta} \geq 0$. The known contacts say that $q_{\beta}$ vanishes on $A \backslash\{0\}$ and $r_{\beta}$ vanishes on $A^{*} \backslash\{0\}$. Since $A^{*}$ is a rotation of $A$ and both functions are radial, $q_{\beta}$ also vanishes on the nonzero dual shells and $r_{\beta}$ on the nonzero direct shells. The two displayed slack identities give the required contacts for $f_{\alpha}$. $\square$



It remains to identify the lower bound with the Gaussian lattice sum. Periodize the fixed Schwartz function $f_{\alpha}$ over $A$. Schwartz decay makes the periodization smooth, and termwise integration over a unit-area fundamental cell gives Fourier coefficients $\widehat{f}_{\alpha}(w)$ for $w \in A^{*}$. These coefficients are absolutely summable. Evaluating the Fourier series at zero gives $\sum_{a \in A} f_{\alpha}(a)=\sum_{w \in A^{*}} \widehat{f}_{\alpha}(w)$. Using (6.3) and removing the origin yields

$$
\sum_{a \in A \backslash\{0\}} G_{\alpha}(a)=\widehat{f}_{\alpha}(0)-f_{\alpha}(0) .
$$

Only the lattice has been periodized; no periodicity is assumed of the competitor. Proposition 6.1 with $\Phi=G_{\alpha}$ therefore proves, for every locally finite $\mathcal{C}$ of centered disk density one and every $\alpha>0$,

$$
\liminf _{R \rightarrow \infty} \frac{1}{N_{R}} \sum_{\substack{x, y \in \mathcal{C}_{R} \\ x \neq y}} e^{-\pi \alpha|x-y|^{2}} \geq \sum_{a \in A \backslash\{0\}} e^{-\pi \alpha|a|^{2}} .
$$

This scalar inequality is the input for the positive-mixture argument in the next section. No measurable choice of the functions $f_{\alpha}$ will be needed there.

## 7 Shifted moments and positive mixtures

Equation (6.6) compares the configuration with the triangular lattice for every kernel $e^{-\pi \alpha t}$. To pass to a completely monotone interaction, we represent it by positive mixtures of these kernels. A potential may be singular at zero, so a finite representing measure need not be available for the unshifted function. We instead construct one for each positive shift and remove the shift only after taking the lattice sum.

### 7.1 A finite moment representation

The representation belongs to the classical Hausdorff-Bernstein-Widder theory \[1, 16, 33\]. We prove precisely the finite-measure form needed here. The construction first solves a discrete moment problem using finite differences, then passes to all positive real exponents. It also identifies the endpoint masses that enter the energy argument.

**Lemma 7.1** (Positive mixtures). Let $F:[0, \infty) \rightarrow[0, \infty)$ be smooth, with one-sided derivatives at zero, and suppose $(-1)^{j} F^{(j)}(t) \geq 0$ for every integer $j \geq 0$ and every $t \geq 0$. There is a finite positive Borel measure $\rho$ on \[0, 1\] of total mass $F(0)$ such that

$$
F(t)=\int_{[0,1]} v^{t} \mathrm{~d} \rho(v) \quad(t>0)
$$

Moreover, $\rho(\{0\})=0$. An atom at 1 is allowed and contributes a constant function.

> [!proof]- Proof
> Compactness of the measures. We first record an elementary compactness argument that preserves the limiting total mass without discarding possible endpoint atoms. Let $\left(\mu_{n}\right)$ be any sequence of positive measures on \[0, 1\] with uniformly bounded masses. By a diagonal subsequence, arrange that the masses converge to $m$ and that $\mu_{n}([0, q])$ converges to $a(q)$ for every rational $q \in(0,1)$. For $0 \leq x<1$, set
>
> $$
> H(x)=\inf _{\substack{x<q<1 \\ q \text { rational }}} a(q), \quad H(1)=m .
> $$
>
> The function $H$ is nondecreasing and right-continuous. Its associated positive Borel measure $\mu$ has distribution $\mu([0, x])=H(x)$, including mass $H(0)$ at zero and mass $m-H(1-)$ at one. At every continuity point $x \in(0,1)$ of $H$, rational points on either side of $x$ bracket $\mu_{n}([0, x])$ and give convergence to $H(x)$. Step-function approximations on partitions with such internal endpoints, together with convergence of the total masses and uniform continuity, then give
>
> $$
> \int \varphi \mathrm{d} \mu_{n} \longrightarrow \int \varphi \mathrm{~d} \mu \quad \text { for every continuous } \varphi:[0,1] \rightarrow \mathbb{R} .
> $$
>
> Thus the subsequence converges weakly. The endpoint atoms have not been discarded in this construction.
>
> Discrete moments. Fix $d>0$ and put $m_{j}=F(j d)$ for integers $j \geq 0$. Writing $\Delta m_{j}=m_{j+1}-m_{j}$, repeated integration gives, for $r \geq 1$,
>
> $$
> (-1)^{r} \Delta^{r} m_{j}=\int_{[0, d]^{r}}(-1)^{r} F^{(r)}\left(j d+u_{1}+\cdots+u_{r}\right) \mathrm{d} u_{1} \cdots \mathrm{~d} u_{r} \geq 0
> $$
>
> Define a linear functional on polynomials by $\Lambda\left(x^{j}\right)=m_{j}$. For every integer $M \geq 1$, place at $p / M$, $0 \leq p \leq M$, the mass
>
> $$
> w_{M, p}=\Lambda\left(\binom{M}{p} x^{p}(1-x)^{M-p}\right)=\binom{M}{p}(-1)^{M-p} \Delta^{M-p} m_{p} \geq 0 .
> $$
>
> Let $\mu_{M, d}=\sum_{p=0}^{M} w_{M, p} \delta_{p / M}$. Its total mass is $m_{0}$, because the Bernstein basis sums to one. For fixed $0 \leq j \leq M$, the identity $\binom{M}{p}\binom{p}{j}=\binom{M}{j}\binom{M-j}{p-j}$ gives
>
> $$
> \sum_{p=0}^{M} \frac{\binom{p}{j}}{\binom{M}{j}}\binom{M}{p} x^{p}(1-x)^{M-p}=x^{j} .
> $$
>
> Applying $\Lambda$ shows that $\sum_{p} w_{M, p}\binom{p}{j} /\binom{M}{j}=m_{j}$. For fixed $j$ and $M \geq \max \{1, j\}$, put
>
> $$
> P_{M, j}(x)=\prod_{r=0}^{j-1} \frac{M x-r}{M-r} .
> $$
>
> These polynomials converge uniformly to $x^{j}$ on \[0, 1\] as $M \rightarrow \infty$ : each of their finitely many factors converges uniformly to $x$. At $x=p / M$ their values are exactly $\binom{p}{j} /\binom{M}{j}$, so the identity above says $\int P_{M, j} \mathrm{~d} \mu_{M, d}=m_{j}$. Since $\mu_{M, d}$ is positive with mass $m_{0}$,
>
> $$
> \left|\int x^{j} \mathrm{~d} \mu_{M, d}-m_{j}\right| \leq m_{0}\left\|x^{j}-P_{M, j}\right\|_{\infty} \longrightarrow 0 .
> $$
>
> The compactness argument supplies one weakly convergent subsequence of $\left(\mu_{M, d}\right)_{M \geq 1}$. Since the moment convergence holds for every fixed $j$ along the full sequence, its limit $\eta_{d}$ satisfies all the moment identities
>
> $$
> F(j d)=\int_{[0,1]} x^{j} \mathrm{~d} \eta_{d}(x) \quad(j=0,1,2, \ldots)
> $$
>
> In particular, $\eta_{d}$ has mass $F(0)$. Positive real exponents. For each positive integer $l$, push $\eta_{1 / l}$ forward by $x \mapsto x^{l}$ and call the resulting measure $\rho_{l}$. It has mass $F(0)$ and
>
> $$
> \int_{[0,1]} v^{j / l} \mathrm{~d} \rho_{l}(v)=F(j / l) \quad(j=1,2, \ldots) .
> $$
>
> Choose one weakly convergent subsequence $\rho_{l_{n}} \rightarrow \rho$; necessarily $l_{n} \rightarrow \infty$, and the limit still has mass $F(0)$. Now fix any $t>0$ and set $t_{n}=\left\lceil l_{n} t\right\rceil / l_{n}$. Since $0 \leq t_{n}-t<1 / l_{n}$ and $\sup _{0<v \leq 1} v^{t}|\log v|=1 /(e t)$, the mean value theorem in the exponent gives the following bound; at $v=0$ both powers are zero because their exponents are positive:
>
> $$
> \sup _{0 \leq v \leq 1}\left|v^{t_{n}}-v^{t}\right| \leq \frac{t_{n}-t}{e t} \longrightarrow 0 .
> $$
>
> Continuity of $F$ and weak convergence against the continuous function $v^{t}$ now imply
>
> $$
> F(t)=\lim _{n} F\left(t_{n}\right)=\lim _{n} \int v^{t_{n}} \mathrm{~d} \rho_{l_{n}}=\int v^{t} \mathrm{~d} \rho .
> $$
>
> The subsequence was chosen before $t$, so the same $\rho$ works for every $t>0$. Finally, as $t \downarrow 0$, the functions $v^{t}$ increase to $1_{(0,1]}(v)$. Monotone convergence and continuity of $F$ at zero give $\rho((0,1])=F(0)=\rho([0,1])$, proving $\rho(\{0\})=0$. $\square$



### 7.2 Lower limits and singular interactions

The next proposition isolates the positive-mixture step. Its Gaussian hypothesis has already been proved for every configuration considered here in (6.6).

**Proposition 7.2** (Positive-mixture transfer). Let $\mathcal{C} \subset \mathbb{R}^{2}$ be locally finite with centered disk density one. Suppose that, for every $\alpha>0$,

$$
\liminf _{R \rightarrow \infty} \frac{1}{N_{R}} \sum_{\substack{x, y \in \mathcal{C}_{R} \\ x \neq y}} e^{-\pi \alpha|x-y|^{2}} \geq \sum_{a \in A \backslash\{0\}} e^{-\pi \alpha|a|^{2}} .
$$

Then every smooth completely monotone $g:(0, \infty) \rightarrow[0, \infty)$ satisfies

$$
E_{g}(\mathcal{C}) \geq \sum_{a \in A \backslash\{0\}} g\left(|a|^{2}\right)
$$

in the extended nonnegative reals, with the ordered-pair energy defined in (1.1).

> [!proof]- Proof
> Fix $\varepsilon>0$ and set $F_{\varepsilon}(t)=g(\varepsilon+t)$ for $t \geq 0$. It satisfies Lemma 7.1, with a finite representing measure $\rho_{\varepsilon}$ of mass $g(\varepsilon)$. Choose any real sequence $R_{n} \rightarrow \infty$, discarding finitely many terms so that $N_{R_{n}}>0$, and define
>
> $$
> A_{n}(v)=\frac{1}{N_{R_{n}}} \sum_{\substack{x, y \in \mathcal{C}_{R_{n}} \\ x \neq y}} v^{|x-y|^{2}} \quad(0 \leq v \leq 1) .
> $$
>
> Every exponent is positive, so $A_{n}$ is continuous and nonnegative on \[0, 1\], with $0^{t}=0$ for $t>0$. Define the nonnegative extended-valued function
>
> $$
> L(v)=\sum_{a \in A \backslash\{0\}} v^{|a|^{2}} \quad(0 \leq v \leq 1) .
> $$
>
> For $0<v<1$, the Gaussian hypothesis with $\alpha=-\log (v) / \pi$ gives
>
> $$
> \liminf _{n} A_{n}(v) \geq L(v) .
> $$
>
> A full-radius lower-limit inequality holds along every sequence tending to infinity. The same comparison holds at the endpoints: $A_{n}(0)=L(0)=0$, while $A_{n}(1)=N_{R_{n}}-1 \rightarrow \infty=L(1)$.
>
> The finite-sum representation, Fatou’s lemma, and Tonelli’s theorem now give
>
> $$
> \begin{aligned}
> & \liminf _{n} \frac{1}{N_{R_{n}}} \sum_{\substack{x, y \in \mathcal{C}_{R_{n}} \\
> x \neq y}} F_{\varepsilon}\left(|x-y|^{2}\right) \\
> & \quad=\liminf _{n} \int A_{n}(v) \mathrm{d} \rho_{\varepsilon}(v) \\
> & \quad \geq \int \liminf _{n} A_{n}(v) \mathrm{d} \rho_{\varepsilon}(v) \geq \int L(v) \mathrm{d} \rho_{\varepsilon}(v) \\
> & \quad=\sum_{a \in A \backslash\{0\}} F_{\varepsilon}\left(|a|^{2}\right)
> \end{aligned}
> $$
>
> Every integrand and summand is nonnegative, so these steps remain valid when the last sum is infinite. Since the sequence $R_{n}$ was arbitrary, this is the full-radius lower bound for $F_{\varepsilon}$.
>
> Complete monotonicity gives $g^{\prime} \leq 0$, hence $g(t) \geq F_{\varepsilon}(t)$ for $t>0$. Termwise comparison therefore yields
>
> $$
> E_{g}(\mathcal{C}) \geq \sum_{a \in A \backslash\{0\}} g\left(\varepsilon+|a|^{2}\right) \quad(\varepsilon>0) .
> $$
>
> As $\varepsilon \downarrow 0$, the summands increase to $g\left(|a|^{2}\right)$. Monotone convergence in the lattice sum proves (7.2). No limit in $\varepsilon$ has been interchanged with the configuration lower limit, and no unshifted representing measure has been used. $\square$



Completion of the proof of Theorem 1.1. Equation (6.6) verifies the proposition’s hypothesis for every locally finite configuration of centered disk density one. This proves the inequality in Theorem 1.1. We finish by checking attainment, including the case of an infinite lattice sum.

Choose a bounded half-open fundamental cell of $A$ with vertex zero and area one, and let $d$ bound the distance of its points from its lattice vertex. Up to boundary sets of area zero, for $R>d$ the union of cells whose vertices lie in $A \cap B_{R}$ contains $B_{R-d}$ and is contained in $B_{R+d}$. Its area is $\#\left(A \cap B_{R}\right)$, so $A$ has centered disk density one. For each $x \in A \cap B_{R}$, the differences $y-x$ with $y \in A \cap B_{R} \backslash\{x\}$ form a subset of $A \backslash\{0\}$. Nonnegativity gives

$$
\sum_{\substack{y \in A \cap B_{R} \\ y \neq x}} g\left(|x-y|^{2}\right) \leq \sum_{a \in A \backslash\{0\}} g\left(|a|^{2}\right) .
$$

If the lattice sum is finite, averaging gives the upper bound for $E_{g}(A)$, and (7.2) applied to $A$ gives the reverse bound. If the lattice sum is infinite, the same lower bound gives $E_{g}(A)=\infty$. Thus the equality in Theorem 1.1 holds in every case. $\square$

## 8 Renormalized and jellium energies

The universal-energy theorem is now proved. For the nonsummable Riesz kernels with $0<s<2$ and for the logarithm, the meaningful finite comparison comes from neutralizing the points against a uniform background and removing their self-energy. Petrache and Serfaty established the implication from universal optimality to these crystallization conclusions \[27, Theorem 2\]. We give the transfer for the field normalization and order of limits specified below.

The decisive intermediate comparison allows arbitrary period lattices. Consequently the squareperiodic approximation of the field infimum in Appendix B suffices, although the minimizing lattice is triangular.

### 8.1 Field and scalar energy conventions

Following the field-first construction of Petrache and Serfaty \[26, Definitions 1.2-1.3\], we define the energy with its full-space normalization fixed by the fundamental-solution equation below. The truncation limit and cubic approximation for this convention are established in Proposition B.1. For $0 \leq s<2$, put

$$
g_{s}(X)=\left\{\begin{array}{ll}
-\log |X|, & s=0, \\
|X|^{-s}, & 0<s<2,
\end{array} \quad(k, \gamma)= \begin{cases}(0,0), & s=0, \\
(1, s-1), & 0<s<2 .\end{cases}\right.
$$

Write $X=(x, y) \in \mathbb{R}^{2} \times \mathbb{R}^{k}$, with the extra coordinate omitted when $k=0$, and let $w_{s}=|y|^{\gamma}$ for $k=1$ and $w_{0}=1$. The full-space identity

$$
-\operatorname{div}\left(w_{s} \nabla g_{s}\right)=\kappa_{s} \delta_{0}
$$

gives $\kappa_{0}=2 \pi$ and, for $0<s<2$,

$$
\kappa_{s}=s \int_{S^{2}}\left|\omega_{y}\right|^{s-1} d \sigma(\omega)=4 \pi
$$

Here $\omega_{y}$ is the vertical coordinate on the unit sphere, and $\delta_{\mathbb{R}^{2}}$ denotes area measure on $\mathbb{R}^{2} \times\{0\}$. Fix once and for all $p$ with $1<p<2$ if $s=0$, and

$$
1<p<\min \left(2, \frac{2}{s}, \frac{3}{s+1}\right) \quad \text { if } 0<s<2 .
$$

For a locally finite configuration $\mathcal{C}$, admissible fields are gradients $E=\nabla h$ in $L_{\text {loc }}^{p}\left(\mathbb{R}^{2+k} ; \mathbb{R}^{2+k}\right)$ with $w_{s} E \in L_{\text {loc }}^{1}$, satisfying

$$
-\operatorname{div}\left(w_{s} E\right)=\kappa_{s}\left(\sum_{p \in \mathcal{C}} \delta_{(p, 0)}-\delta_{\mathbb{R}^{2}}\right) .
$$

This is the local integrability range following Petrache and Serfaty \[26, Definition 1.2\]. Set

$$
f_{s, \eta}=\left(g_{s}-g_{s}(\eta)\right)_{+}, \quad E_{\eta}=E-\sum_{p \in \mathcal{C}} \nabla f_{s, \eta}(X-(p, 0)) .
$$

Thus the scalar potential subtracts $f_{s, \eta}$ and its gradient subtracts $\nabla f_{s, \eta}$. For $K_{R}=[-R / 2, R / 2]^{2}$, define

$$
\begin{aligned}
\mathcal{W}_{s, \eta}(E) & =\limsup _{R \rightarrow \infty}\left[\frac{1}{R^{2}} \int_{K_{R} \times \mathbb{R}^{k}} w_{s}\left|E_{\eta}\right|^{2}-\kappa_{s} g_{s}(\eta)\right], \\
\mathcal{W}_{s}(E) & =\lim _{\eta \downarrow 0} \mathcal{W}_{s, \eta}(E), \quad W_{s}(\mathcal{C})=\inf _{E} \mathcal{W}_{s}(E) .
\end{aligned}
$$

The truncation limit exists in $\mathbb{R} \cup\{+\infty\}$ by Proposition B.1; the infimum is over compatible admissible fields and is $+\infty$ if there are none. In particular, the configuration infimum is outside both limits.

The periodic energy has the same field normalization. For a torus $T=\mathbb{R}^{2} / L$ of area $N \in \mathbb{N}$ and distinct points $a_{1}, \ldots, a_{N}$, let $H$ be the canonical potential with mean-zero trace satisfying

$$
-\operatorname{div}\left(w_{s} \nabla H\right)=\kappa_{s}\left(\sum_{i=1}^{N} \delta_{\left(a_{i}, 0\right)}-\delta_{T}\right),
$$

with finite truncated energy on $T \times \mathbb{R}^{k}$. Truncations include the periodic images of the charges. Set

$$
W_{s, L}\left(a_{1}, \ldots, a_{N}\right)=\lim _{\eta \downarrow 0}\left[\frac{1}{N} \int_{T \times \mathbb{R}^{k}} w_{s}\left|\nabla H_{\eta}\right|^{2}-\kappa_{s} g_{s}(\eta)\right] .
$$

If $\mathcal{G}_{L}$ is the mean-zero unit-source extension Green function,

$$
-\operatorname{div}\left(w_{s} \nabla \mathcal{G}_{L}\right)=\delta_{(0,0)}-N^{-1} \delta_{T},
$$

integration by parts gives

$$
W_{s, L}=\kappa_{s}^{2}\left[\frac{1}{N} \sum_{i \neq j} \mathcal{G}_{L}\left(a_{i}-a_{j}, 0\right)+\lim _{x \rightarrow 0}\left(\mathcal{G}_{L}(x, 0)-\frac{g_{s}(x)}{\kappa_{s}}\right)\right] .
$$

This follows the integration-by-parts argument of Petrache and Serfaty \[26, Proposition 1.5\], using the Green function and coefficient determined by the displayed extension equation.

For $N \in \mathbb{N}$, set $R=\sqrt{N}$ and $K_{R}=[-R / 2, R / 2]^{2}$. The finite ordered-pair jellium energy is

$$
\begin{aligned}
J_{s, R}\left(a_{1}, \ldots, a_{N}\right)= & \sum_{i \neq j} g_{s}\left(a_{i}-a_{j}\right)-2 \sum_{i=1}^{N} \int_{K_{R}} g_{s}\left(a_{i}-x\right) \mathrm{d} x \\
& +\int_{K_{R}} \int_{K_{R}} g_{s}\left(x-x^{\prime}\right) \mathrm{d} x \mathrm{~d} x^{\prime} .
\end{aligned}
$$

Here the particles are distinct; collisions have energy $+\infty$. We use the density-one thermodynamic minimum

$$
e_{\mathrm{Jel}}^{(s)}=\lim _{N \rightarrow \infty} \frac{1}{N} \min _{a_{1}, \ldots, a_{N} \in K \sqrt{N}} J_{s, \sqrt{N}}\left(a_{1}, \ldots, a_{N}\right) .
$$

Since $\left|K_{\sqrt{N}}\right|=N$, normalization per particle and per unit area coincide. The scalar thermodynamic results and finite confinement argument below establish the existence of this limit.

### 8.2 The triangular minimum

**Corollary 8.1** (Planar renormalized and jellium energies). Let $0 \leq s<2$. For every positive integer $n$, put $N=n^{2}$ and enumerate $A /(n A)$ by $a_{1}^{\triangle}, \ldots, a_{N}^{\triangle}$. Every configuration of $N$ distinct points in $\mathbb{R}^{2} /(n A)$ satisfies

$$
W_{s, n A}\left(a_{1}, \ldots, a_{N}\right) \geq W_{s, n A}\left(a_{1}^{\triangle}, \ldots, a_{N}^{\triangle}\right) .
$$

Moreover, A minimizes $W_{s}$ among density-one planar configurations, and $e_{\mathrm{Jel}}^{(s)}=\kappa_{s}^{-1} W_{s}(A)$. For a density-one periodic configuration $\mathcal{C}=\bigcup_{i=1}^{N}\left(a_{i}+L\right)$, write $V_{s}(\mathcal{C})=W_{s, L}\left(a_{1}, \ldots, a_{N}\right)$ for its canonical periodic value. The following identity compares these values without requiring the configurations to share a period lattice.

**Lemma 8.2** (Heat comparison across period lattices). Let $0 \leq s<2$, and let $\mathcal{C}$ and $\mathcal{D}$ be simple periodic configurations of density one. Put

$$
q_{0}=2 \pi, \quad q_{s}=\frac{2^{2-s} \pi \Gamma(1-s / 2)}{\Gamma(s / 2)} \quad(0<s<2), \quad \Psi_{t}(x)=(4 \pi t)^{-1} e^{-|x|^{2} /(4 t)} .
$$

If $\mathcal{C}=\bigcup_{i=1}^{N}\left(a_{i}+L\right)$, where $\left|\mathbb{R}^{2} / L\right|=N$, define

$$
P_{t, L}(x)=\sum_{v \in L} \Psi_{t}(x-v), \quad H_{\mathcal{C}}(t)=\frac{1}{N} \sum_{i, j=1}^{N} P_{t, L}\left(a_{i}-a_{j}\right)-\Psi_{t}(0),
$$

and define $H_{\mathcal{D}}$ using its own period lattice and point count. Then the following integral is absolutely convergent and satisfies

$$
V_{s}(\mathcal{C})-V_{s}(\mathcal{D})=\frac{\kappa_{s} q_{s}}{\Gamma(1-s / 2)} \int_{0}^{\infty}\left(H_{\mathcal{C}}(t)-H_{\mathcal{D}}(t)\right) t^{-s / 2} \mathrm{~d} t .
$$

> [!proof]- Proof
> Put $\alpha=1-s / 2$. We first identify the scalar Green function whose heat representation has the field normalization used here. On the base plane, $(-\Delta)^{\alpha} g_{s}(\cdot, 0)=q_{s} \delta_{0}$, with the extra coordinate omitted when $s=0$. On $T=\mathbb{R}^{2} / L$, the spectral operator $(-\Delta)^{\alpha}$ multiplies the Fourier mode $e^{2 \pi i \xi \cdot x}, \xi \in L^{*}$, by $\lambda_{\xi}^{\alpha}$, where $\lambda_{\xi}=(2 \pi|\xi|)^{2}$. Its mean-zero unit-source Green function $G_{L}$ therefore has coefficient $N^{-1} \lambda_{\xi}^{-\alpha}$ for each $\xi \neq 0$. To compare it with the full-space extension, suppose first that $0<s<2$. For $\lambda>0$, the even profile
>
> $$
> u_{\lambda}(y)=\frac{1}{\Gamma(\alpha)} \int_{0}^{\infty} t^{\alpha-1} e^{-\lambda t-y^{2} /(4 t)} \mathrm{d} t
> $$
>
> decays at infinity and satisfies
>
> $$
> u_{\lambda}(0)=\lambda^{-\alpha}, \quad u_{\lambda}^{\prime \prime}+\frac{1-2 \alpha}{y} u_{\lambda}^{\prime}-\lambda u_{\lambda}=0 \quad(y>0) .
> $$
>
> Differentiation and the substitution $v=y^{2} /(4 t)$ give its full, two-sided weighted flux:
>
> $$
> -2 \lim _{y \downarrow 0} y^{1-2 \alpha} u_{\lambda}^{\prime}(y)=2^{2-2 \alpha} \frac{\Gamma(1-\alpha)}{\Gamma(\alpha)}=\frac{\kappa_{s}}{q_{s}} .
> $$
>
> Thus the unit-source extension mode is $\left(q_{s} /\left(N \kappa_{s}\right)\right) u_{\lambda_{\xi}}$, whose trace is $\left(q_{s} / \kappa_{s}\right) N^{-1} \lambda_{\xi}^{-\alpha}$. The zero mode has no source: finite tail energy forces it to be constant, and the mean-zero trace sets that constant to zero. For $s=0$ there is no extension coordinate; both Green functions solve $-\Delta G=\delta_{0}-N^{-1}$ on $T$ with zero mean, and $q_{0} / \kappa_{0}=1$. Hence, throughout $0 \leq s<2, \mathcal{G}_{L}(x, 0)=$ $\left(q_{s} / \kappa_{s}\right) G_{L}(x)$, with the trace notation omitted at $s=0$. The periodic formula above consequently becomes
>
> $$
> W_{s, L}=\kappa_{s} q_{s}\left[\frac{1}{N} \sum_{i \neq j} G_{L}\left(a_{i}-a_{j}\right)+\lim _{x \rightarrow 0}\left(G_{L}(x)-\frac{g_{s}(x)}{q_{s}}\right)\right] .
> $$
>
> Set
>
> $$
> B_{\mathcal{C}}(t, x)=\frac{1}{N} \sum_{i, j} P_{t, L}\left(a_{i}-a_{j}+x\right),
> $$
>
> so $B_{\mathcal{C}}(t, 0)=H_{\mathcal{C}}(t)+\Psi_{t}(0)$. The heat representation \[27, Lemma 1\] is
>
> $$
> G_{L}(x)=\frac{1}{\Gamma(\alpha)} \int_{0}^{\infty}\left(P_{t, L}(x)-\frac{1}{N}\right) t^{\alpha-1} \mathrm{~d} t .
> $$
>
> Its spectral proof applies to any flat torus. To compare two periodic configurations $\mathcal{C}$ and $\mathcal{D}$, set $S_{\mathcal{C}}(x)=N^{-1} \sum_{i, j} G_{L}\left(a_{i}-a_{j}+x\right)$, and define $S_{\mathcal{D}}$ using its own period lattice and point count. Each $S$ has singular part $g_{s}(x) / q_{s}$. In their heat-integrand difference the background terms are both 1 and the diagonal terms are both $\Psi_{t}(x)$, so these terms cancel. Uniformly for $x$ near zero, the remaining difference is bounded by $C t^{-1} e^{-c / t}$ as $t \downarrow 0$, because the other image distances are positive, and by $C e^{-\lambda t}$ as $t \rightarrow \infty$, by the two torus spectral gaps. Dominated convergence as $x \rightarrow 0$ consequently gives
>
> $$
> V_{s}(\mathcal{C})-V_{s}(\mathcal{D})=\frac{\kappa_{s} q_{s}}{\Gamma(1-s / 2)} \int_{0}^{\infty}\left(H_{\mathcal{C}}(t)-H_{\mathcal{D}}(t)\right) t^{-s / 2} \mathrm{~d} t .
> $$
>
> This calculation also covers $s=0$ : the logarithmic singularity cancels before either endpoint is integrated. $\square$



> [!proof]- Proof of Corollary 8
> 1. Periodic configurations. The subtraction in $H_{\mathcal{C}}$ removes only the coincident point; all other images, including images of the same point, remain. Periodic counting gives
>
> $$
> H_{\mathcal{C}}(t)=\frac{1}{4 \pi t} E_{g_{t}}(\mathcal{C}), \quad g_{t}(u)=e^{-u /(4 t)} .
> $$
>
> Indeed, every fixed image displacement has its periodic frequency in large disks, and the Gaussian tail is summable uniformly over the finitely many point types. The Gaussian estimate (6.6), with Gaussian parameter $1 /(4 \pi t)$, multiplied by the positive factor $(4 \pi t)^{-1}$, therefore gives $H_{\mathcal{C}}(t) \geq H_{A}(t)$ for every $t>0$.
>
> Applying Lemma 8.2 with $\mathcal{D}=A$ therefore proves $V_{s}(\mathcal{C}) \geq V_{s}(A)$ for every periodic $\mathcal{C}$. Repetition on $n A$ preserves $H_{A}$ and hence $V_{s}(A)$, which proves the stated torus inequality.
>
> The infinite-system field infimum. Put $m_{s}=\inf _{E} \mathcal{W}_{s}(E)$, where the infimum runs over all compatible gradients in the fixed- $p$ class with simple locally finite configurations and unit background. No centered-density assumption is added to this infimum. Proposition B. 1 supplies canonical periodic gradients whose values tend to $m_{s}$. Each value is at least $V_{s}(A)$ by the preceding inequality, so $m_{s} \geq V_{s}(A)$. Conversely the canonical field of $A$ is admissible, so $m_{s} \leq V_{s}(A)$. For the configuration infimum we now have
>
> $$
> m_{s} \leq W_{s}(A) \leq V_{s}(A)=m_{s},
> $$
>
> and every configuration has $W_{s}(\mathcal{C}) \geq m_{s}$. This lower bound uses inclusion in the field class, not a conversion between disk and square density. The cubic sequence suffices because the heat comparison applies to every period lattice.
>
> The scalar jellium value. Let $G_{L}$ again denote the mean-zero unit-source Green function of $(-\Delta)^{1-s / 2}$ on $\mathbb{R}^{2} / L$, as in the heat-comparison lemma. To identify the jellium value, use the physical periodic kernel $v_{L}=q_{s} G_{L}$ and its regular part $r_{L}=\lim _{x \rightarrow 0}\left(v_{L}(x)-g_{s}(x)\right)$. The unordered scalar periodic energy, including its self term, is
>
> $$
> \mathcal{E}_{\mathrm{per}, L}=\sum_{i<j} v_{L}\left(a_{i}-a_{j}\right)+\frac{N}{2} r_{L}, \quad \frac{2 \mathcal{E}_{\mathrm{per}, L}}{N}=\frac{W_{s, L}}{\kappa_{s}} .
> $$
>
> The scalar thermodynamic input, in this notation, is
>
> $$
> \lim _{N \rightarrow \infty} \frac{1}{2 N} \min _{\mathbf{a} \in\left(\mathbb{R}^{2}\right)^{N}} J_{s, \sqrt{N}}(\mathbf{a})=\liminf _{N \rightarrow \infty} \frac{1}{N} \min _{\mathbf{a} \in\left(\mathbb{R}^{2} /\left(\sqrt{N} \mathbb{Z}^{2}\right)\right)^{N}} \mathcal{E}_{\mathrm{per}, \sqrt{N} \mathbb{Z}^{2}}(\mathbf{a})=: e_{\mathrm{per}}^{(s)} .
> $$
>
> For $0<s<2$, this is Lewin et al. \[20, Section II, (3)-(4), and Section VI, (25), (27)-(31), Theorem 2\]; for $s=0$, it is Lauritsen \[18, Section II and Theorem II.1\], who also proves existence of the full periodic limit. Both inputs use $N$ particles against a background of density one and area $N$, with unrestricted particle positions on the left. Their scalar energies count each pair once. Their periodic kernels have zero mean, and their self contribution is $N r_{L} / 2$, exactly as in $\mathcal{E}_{\text {per }, L}$ above.
>
> The approximating periods in Proposition B. 1 are cubic. Every canonical periodic value is at least $m_{s}$, and the values along that sequence tend to $m_{s}$. The finite identity $2 \mathcal{E}_{\text {per }, L} / N=W_{s, L} / \kappa_{s}$ therefore identifies the lower limit in (8.2) as $e_{\text {per }}^{(s)}=m_{s} /\left(2 \kappa_{s}\right)$.
>
> Confinement to the background square. Finite minimization is unchanged by restricting the particles to $K_{R}$. Fix the other $N-1$ particles. For $0<s<2$, their one-particle potential extends to $X=(x, z) \in \mathbb{R}^{3}$ as
>
> $$
> U(X)=\sum_{j \neq i}\left|X-\left(a_{j}, 0\right)\right|^{-s}-\int_{K_{R}}|X-(y, 0)|^{-s} \mathrm{~d} y .
> $$
>
> The background potential is continuous because $s<2$, the point poles tend to $+\infty$, and $U(X)=$ $-|X|^{-s}+O\left(|X|^{-s-1}\right)$ at infinity. Hence $U$ attains a negative global minimum away from its point poles.
>
> We use the weighted strong minimum principle: a continuous weak solution $u \in H_{\text {loc }}^{1}\left(D,|z|^{\gamma} \mathrm{d} X\right)$ of $\operatorname{div}\left(|z|^{\gamma} \nabla u\right)=0$ on a connected open set $D$, with $-1<\gamma<1$, cannot attain an interior minimum unless it is constant \[13, Corollary 2.3.10, p. 98\]. This follows from their Harnack inequality for $A_{2}$ weights, Theorem 2.3.8; here $|z|^{\gamma} \in A_{2}$.
>
> Apply this principle on
>
> $$
> D=\mathbb{R}^{3} \backslash\left(\left(K_{R} \times\{0\}\right) \cup\left\{\left(a_{j}, 0\right): j \neq i\right\}\right), \quad \gamma=s-1 .
> $$
>
> The function $U$ is smooth away from these sources and belongs to $H_{\text {loc }}^{1}\left(D,|z|^{s-1} \mathrm{~d} X\right)$. It is weighted harmonic also across the source-free part of $z=0$ : there $\partial_{z} U=O(|z|)$, so $|z|^{s-1} \partial_{z} U=O\left(|z|^{s}\right) \rightarrow 0$ from both sides. The set $D$ is connected. Constancy there is incompatible with the negative minimum and $U \rightarrow 0$ at infinity, so a minimum lies on $K_{R} \times\{0\}$. For $s=0$, ordinary harmonicity outside the square and the point poles, together with $U(x)=\log |x|+o(1)$ at infinity, gives the same conclusion by the ordinary strong minimum principle. Moving each exterior particle to such a minimum does not increase the energy or create a collision. On $K_{R}^{N}$, the extended energy is lower semicontinuous, finite at a distinct tuple, and diverges at collisions, so its infimum is attained. The confined and unrestricted minima therefore agree, and
>
> $$
> e_{\mathrm{Jel}}^{(s)}=2 e_{\mathrm{per}}^{(s)}=\frac{m_{s}}{\kappa_{s}} .
> $$
>
> $\square$



## A Scalar bounds for the Gaussian construction

The elementary inequalities and scalar error budgets below are the numerical inputs to the interpolation and sign arguments in Sections 4 and 5. We give rational proofs of these bounds. The supplied program verification/arithmetic_bounds.py checks these scalar budgets and the numerical error-propagation majorants in Appendix C, using 512-bit Arb balls, exact rational arithmetic, and exact integer samples of the rounded exponential routine. It does not implement the degree-2000 rational exponential enclosures described below.

The finite matrix certificate has a separate verification. The program verification/numeric_balls.py encloses the exact quadrature arrays at 256-bit precision and tests every strict comparison in Tables 1-3. This is the finite route used in Proposition 3.3; its relation to the exact spectral integrals is supplied by Lemma 3.1.

Appendix C gives a separate conditional floor-rounded rational procedure, with all its error estimates and finite loops. That full matrix construction is not executed by the supplied programs. Commands and dependencies for the two programs are listed in verification/README.md.

## A. 1 Rational enclosures of elementary constants

Every terminating decimal specifying a parameter or comparison threshold is an exact rational number. Set $\epsilon=10^{-80}$ and define

$$
\begin{aligned}
& p_{*}=3.14159265358979323846264338327950288419716939937510582097494459230781640628620899, \\
& b_{*}=0.86602540378443864676372317075293618347140262690519031402790348972596650845440001 .
\end{aligned}
$$

Lemma A. 1 (Decimal enclosures). For $b=\sqrt{3} / 2$, these rationals satisfy

$$
p_{*}<\pi<p_{*}+\epsilon, \quad b_{*}<b<b_{*}+\epsilon .
$$

> [!proof]- Proof
> Put
>
> $$
> A(x)=\sum_{j=0}^{65} \frac{(-1)^{j} x^{2 j+1}}{2 j+1} .
> $$
>
> For $0<x<1$, integrate the finite geometric expansion of $1 /\left(1+x^{2}\right)$. Its remainder has the sign and magnitude giving $A(x)<\arctan x<A(x)+x^{133} / 133$. The tangent addition formula gives $\tan (4 \arctan (1 / 5))=120 / 119$; subtracting an angle with tangent 1/239 gives tangent one, and the resulting angle is in $(0, \pi / 2)$. Therefore $\pi / 4=4 \arctan (1 / 5)-\arctan (1 / 239)$. The two required rational comparisons are
>
> $$
> \begin{aligned}
> p_{*} & <16 A(1 / 5)-4\left(A(1 / 239)+239^{-133} / 133\right), \\
> 16\left(A(1 / 5)+5^{-133} / 133\right)-4 A(1 / 239) & <p_{*}+\epsilon .
> \end{aligned}
> $$
>
> They follow by clearing positive denominators. Likewise, the second bracket is exactly the pair of integer-square comparisons $b_{*}^{2}<3 / 4<\left(b_{*}+\epsilon\right)^{2}$. $\square$



The threshold in Lemma 6.2 needs only a shorter rational comparison. Squaring gives $\sqrt{3}<$ 1733/1000. Using the Machin identity proved above, the alternating arctangent series gives

$$
\pi>16\left(\frac{1}{5}-\frac{1}{3 \cdot 5^{3}}\right)-\frac{4}{239}=\frac{281476}{89625}>\frac{157}{50} .
$$

Consequently

$$
\pi(2 / \sqrt{3}-2 / 5)>\frac{157}{50}\left(\frac{2000}{1733}-\frac{2}{5}\right)=\frac{1025838}{433250}>\frac{59}{25}=2.36 .
$$

We will also use a rational enclosure of a real exponential. For rational $a \geq 0$ and an integer $q \geq 0$, put $P_{q}(a)=\sum_{j=0}^{q} a^{j} / j!$. If $a>0$ and $q+2>a$, comparison of successive terms in the positive tail gives

$$
\begin{gathered}
P_{q}(a)<e^{a}<P_{q}(a)+\frac{a^{q+1}}{(q+1)!} \frac{1}{1-a /(q+2)}, \\
\frac{1}{P_{q}(a)+\frac{a^{q+1}}{(q+1)!} \frac{1}{1-a /(q+2)}}<e^{-a}<\frac{1}{P_{q}(a)} .
\end{gathered}
$$

Indeed, the first omitted term is $a^{q+1} /(q+1)!$, and every subsequent ratio is at most $a /(q+2)<1$. The lower bound is the positive partial sum, and reciprocation reverses the two positive bounds. At $a=0$ both exponentials equal one. Lemma 3.1 uses only the $a=1, q=6$ instance to prove $e<2719 / 1000$; its three final numerical allowances have already been established there.

## A. 2 Scalar bounds for interpolation and signs

We now evaluate the scalar majorants derived in Sections 4 and 5. The first is the tail bound from Lemma 2.5, for a positive integer $r$ :

$$
U_{r}(w, c)=\frac{800(w+c) e^{-.70 r}}{1-e^{-.70}}+\frac{5.3(2.54 w / r+2 c) e^{-.187 r}}{1-e^{-.187}} .
$$

In each application, $w$ bounds the sum of the absolute node coefficients and $c$ bounds the absolute constant coordinate, summed over the input lists when there are two. Lemma 2.5 then bounds the sum of the absolute transformed jet coordinates over all output nodes $n \geq r$ by $U_{r}(w, c)$.

The following strict outward bounds collect the numerical inputs for interpolation and the first sign estimates:

| quantity              | outward upper bound   | allowance used        |
|:----------------------|:----------------------|:----------------------|
| $U_{168}(1,0)$ | $1.0670 \cdot 10^{-14}$ | $1.1 \cdot 10^{-14}$ |
| $U_{168}(5, .02)$ | $8.1575 \cdot 10^{-14}$ | $8.3 \cdot 10^{-14}-10^{-170}$ |
| $U_{91}(5, .02)$ | $2.2711 \cdot 10^{-7}$ | $2.4 \cdot 10^{-7}$ |
| $\frac{1+(1+2.12) / 2.36}{1.75} \frac{e^{-2.36 \cdot 11}}{1-e^{-2.36}}$ | $7.7915 \cdot 10^{-12}$ | $8 \cdot 10^{-12}$ |
| $(2.3+5.6 / 2.36) \sum_{n \in\{1,3,4,7,9\}} e^{-2.36(n-1)}$ | 4.7185                | 4.8                   |
| $\frac{36}{2}\left(2 \cdot 10^{-8}\right) 3(3 \pi)^{2}$ | $9.5933 \cdot 10^{-5}$ | . 00011               |

The first tail residual has a deliberately finer margin: $\left.8.3 \cdot 10^{-14}-8.1575 \cdot 10^{-14}=1.425 \cdot 10^{-15}\right\rangle$ $10^{-170}$. For the high-node list, the finer $2.2711 \cdot 10^{-7}$ bound is retained before the target jets are added.

Local target tails and interpolation arithmetic. Write

$$
c_{\text {jet }}=\frac{1+(1+2.12) / 2.36}{1.75}=\frac{548}{413}, \quad \rho=e^{-2.36} .
$$

The target-jet estimate (4.4), monotonicity in $k \geq 2.36$, and overcounting by all integers show that the target cost from nodes $n \geq r+1$ is at most $c_{\text {jet }} \rho^{r} /(1-\rho)$. A small rational check suffices even for the very distant tail:

$$
P_{7}(59 / 25)>1+2.36+2.78+2.19+1.29+.61+.239+.08=10.549>21 / 2 .
$$

Each termwise lower comparison is rational. Thus $\rho<2 / 21$. Also

$$
\frac{548}{413} \frac{21}{19}<\frac{3}{2}, \quad(21 / 20)^{168}>(21 / 20)^{160}>(3 / 2)^{16}>150 .
$$

The middle inequality follows from $(1+1 / 20)^{10}>1+10 / 20=3 / 2$, and the last follows by comparing $3^{16}$ with $150 \cdot 2^{16}$. Therefore the target tail above 168 satisfies the explicit local bound

$$
c_{\text {jet }} \frac{\rho^{168}}{1-\rho}<\frac{548}{413} \frac{21}{19}(2 / 21)^{168}<\frac{3}{2} \frac{10^{-168}}{150}=10^{-170} .
$$

Combining this with the finer $U_{168}(5, .02)$ row of (A.4) proves the tail allowance $U_{168}(5, .02)+$ $10^{-170}<8.3 \cdot 10^{-14}$. This direct rational bound handles the exponent $2.36 \cdot 168=396.48$, outside the range of exponents used in the degree-2000 comparisons below.

The same local estimate for the first high node 91 gives

$$
c_{\text {jet }} \frac{e^{-2.36 \cdot 90}}{1-e^{-2.36}}<\frac{3}{2} 10^{-90}<10^{-89} .
$$

Thus the transformed and target contributions to the high-list norm obey $U_{91}(5, .02)+10^{-89}<$ $2.4 \cdot 10^{-7}$. The finer $U_{91}$ bound leaves the margin needed to include the target jets.

The same $\rho<2 / 21$ gives a direct bound for the first five target jets:

$$
\frac{548}{413}\left(1+(2 / 21)^{2}+(2 / 21)^{3}+(2 / 21)^{6}+(2 / 21)^{8}\right)<1.35 .
$$

The reference-list bound in (A.4) includes the extras, so their combined norm is below 4.8. Their constant coordinates also retain a stronger bound. For $k \geq 2.36$, the first expression below is negative and the second positive, whence

$$
|-.0074+.0115 / k|+|.0096-.017 / k|=.017-.0285 / k<.02 .
$$

The first-five jet bound and the quadrature-operator bound imply $1.35+\left(4000+2 \cdot 10^{-27}\right) 4.8<20000$ for the combined data norm used in the geometric residual.

For clarity, the remaining local inverse and residual arithmetic is

$$
\begin{gathered}
\frac{36}{1-.004^{8}}<37, \quad \frac{37}{1-37\left(2 \cdot 10^{-27}\right)}<40, \\
\left(1.1 \cdot 10^{-14}\right)(1+40 \cdot 4000)=1.760011 \cdot 10^{-9}<1, \\
20000(.004)^{8}=1.31072 \cdot 10^{-15}<1.4 \cdot 10^{-15} .
\end{gathered}
$$

The finite residual is consequently bounded by $8 \cdot 10^{-12}+10^{-24}+1.4 \cdot 10^{-15}<10^{-11}$ after its three terms have been derived in Section 4. For the correction inequalities (4.15), put $\beta=1.1 \cdot 10^{-14}$. Their rational solution is bounded by

$$
u_{\mathcal{T}} \leq \frac{8.3 \cdot 10^{-14}+40 \beta \cdot 10^{-11}}{1-\beta(1+40 \cdot 4000)}, \quad u_{\mathcal{F}} \leq 40\left(10^{-11}+4000 u_{\mathcal{T}}\right) .
$$

The denominator is positive by the preceding Schur bound, and the two right sides give $u_{\mathcal{F}}+u_{\mathcal{T}}<$ $1.3681 \cdot 10^{-8}<2 \cdot 10^{-8}$. Together with the operator-derived inequalities (4.15), this proves the correction bound. The reference norm then gives a combined exact-list norm below $4.8+2 \cdot 10^{-8}<5$, with the fixed constant coordinates still bounded by .02.

Half-gap and tail sign arithmetic. For the Taylor remainder in (5.5), put

$$
\mathcal{R}(m, Y, \nu)=\frac{Y^{-\nu} 36 \cdot 5}{(41+\nu)!(1-3 \pi Y /(42+\nu))}\left((\pi Y)^{41+\nu}+3 \sum_{j=1}^{6} e^{-\pi \operatorname{Im} z\left(t_{j}\right) m}\left(\pi\left|z\left(t_{j-1}\right)\right| Y\right)^{41+\nu}\right) .
$$

The denominators are positive for the four tuples below; for example, $3 \pi Y /(42+\nu) \leq(9 \pi / 2) / 42<1$. The sum of six nonnegative candidates dominates the maximum in the analytic remainder. The strict outward bounds are

| $(m, Y, \nu)$ | $\mathcal{R}(m, Y, \nu)$ is below |
|:----------------------|:-------------------------------|
| (0, 1/2, 0)           | $1.8 \cdot 10^{-19}$          |
| (1,1,2)               | $1.0 \cdot 10^{-11}$          |
| (3, 1, 2)             | $3.0 \cdot 10^{-16}$          |
| (4,3/2,2)             | $2.0 \cdot 10^{-11}$.         |

The included-moment quadrature cost is separately at most $41 \cdot 4 \cdot 5 \cdot 10^{-31}=8.2 \cdot 10^{-29}$. Adding it to each displayed remainder still gives less than $10^{-8}$. As proved after (5.5), the bound decreases when $m$ increases or $Y$ decreases, so these four tuples cover every half-gap.

The two target-support Taylor tails satisfy

$$
\frac{e^{6}}{6} \frac{3^{41}}{41!} \frac{1}{1-3 / 42}<8 \cdot 10^{-29}<10^{-6}, \quad 6 \frac{6^{41}}{43!} \frac{1}{1-6 / 44}<10^{-20}<10^{-6} .
$$

These estimates are applied after the parameter monotonicity and signed half-gap cases in Lemma 5.1; in particular, $K \leq 6$ also in the final unbounded parameter box.

At $s_{0}=89.5$, the four terms in the tail second-derivative majorant obey

$$
\begin{aligned}
& 36 \pi^{2}\left(2.4 \cdot 10^{-7}\right)+3(3 \pi)^{2} 36 \cdot 5 e^{-.70 s_{0}} \\
& \quad+1.25(1.32 \pi)^{2}\left(2.54 \cdot 5 / s_{0}+.04\right) e^{-.187 s_{0}}+2.36 e^{-2.36\left(s_{0}-1\right)}<8.5485 \cdot 10^{-5}<.0002 .
\end{aligned}
$$

The last term is the supremum of $k e^{-k\left(s_{0}-1\right)}$ for $k \geq 2.36$ : its logarithmic derivative is $1 / k-\left(s_{0}-1\right)<$ 0 there. The smallest endpoint ratio for the divided periodic product satisfies $12-8 \sqrt{2}>.6862>.68$. The midpoint identities and logarithmic concavity in Lemma 5.3 extend this endpoint bound to every nearest-node half-gap.

The final numerical implications are elementary once their separate error terms and barriers have been proved:

$$
.001-.00011-.000001-.000001=.000888>0, \quad .0021-2 \cdot 10^{-8}>.002, \quad .68 \cdot .002>.0001 .
$$

These give, respectively, the bounded-range quotient margin, the exact low-node rational margin, and the comparison with the tail remainder.

A nonmatrix rational route for these scalars. For the three $U_{r}$ evaluations and the referencelist, omitted-jet, deleted-quotient, four half-gap-remainder, two target-support-tail, second-derivative, and product endpoint comparisons above, use (A.3) with $q=2000$. Square roots, when present, are enclosed between positive rationals of width $10^{-80}$ whose squares straddle the radicand. Explicitly, write a radicand as $A_{\text {num }} / A_{\text {den }}$ with positive integers $A_{\text {num }}, A_{\text {den }}$. Integer search over $0 \leq m<3 \cdot 10^{80}$ finds $m$ with $m^{2} A_{\text {den }} \leq 10^{160} A_{\text {num }}<(m+1)^{2} A_{\text {den }}$. Then $m / 10^{80} \leq \sqrt{A_{\text {num }} / A_{\text {den }}}<(m+1) / 10^{80}$; equality at the lower endpoint is kept exact. The radicands used here exceed one, so both bracket endpoints are positive. The tail and interpolation comparisons need only rational arithmetic and exponential enclosures, with positive geometric denominators. The deleted-quotient, half-gap-remainder, and second-derivative comparisons also use the $\pi$ output of Lemma A.1; they do not need its $b$ output. For the half-gap remainders,

$$
\operatorname{Im} z(t)=\frac{B h}{t^{2}+h^{2}}-h, \quad|z(t)|^{2}=h^{2}+\frac{B\left(B-2 h^{2}\right)}{t^{2}+h^{2}}
$$

at rational $t=t_{j}$, so only the latter positive rational radicand needs a square-root bracket. For $0 \leq t \leq 1,1<4 / 25+304 / 261 \leq|z(t)|^{2}<9$, by this formula and $|z|<3$. The endpoint ratio uses a bracket for $\sqrt{2}$, whose radicand also lies between one and nine. Thus each of these scalar comparisons requires no matrix construction.

All exponential magnitudes in this list are below 250: the largest explicit target phase is $2.36\left(s_{0}-1\right)=208.86$, the largest tail phase is $.70 \cdot 168=117.6$, and the four half-gap phases are below $\pi \cdot 3 \cdot 4<38$ by $|z|<3$. Finite rational evaluation with $q=2000$ and the indicated root brackets gives the printed outward margins. The two more distant target-jet tails instead use the local $P_{7}(59 / 25)$ calculation above; the quadrature proof uses $q=6$.

## B Periodic approximation for the field energy

Fix $s$ and the exponent $p$ as in Section 8. Throughout this appendix we suppress the subscript $s$ in $g_{s}, w_{s}, \kappa_{s}, f_{s, \eta}, \mathcal{W}_{s, \eta}, \mathcal{W}_{s}$, and $V_{s}$, retaining the same order of limits. Thus $L=-\operatorname{div}(w \nabla \cdot)$, $L g=\kappa \delta_{0}$, and $\kappa=2 \pi$ for the planar logarithm, whereas $\kappa=4 \pi$ for $g(X)=|X|^{-s}, 0<s<2$, with $k=1, \gamma=s-1$, and $w=|y|^{\gamma}$ on the full extension space; for the logarithm set $k=0, \gamma=0$, and $w=1$. A compatible field also satisfies $w E \in L_{\text {loc }}^{1}$; its equation is understood through the finite weak integrals $\int \omega E \cdot \nabla \varphi$. This requirement is automatic whenever a truncation has finite local weighted energy. Write $K_{R}=[-R / 2, R / 2]^{2}$ and

$$
Q_{\eta}(E, R)=\int_{K_{R} \times \mathbb{R}^{k}} w\left|E_{\eta}\right|^{2}, \quad F_{\eta}=\int_{\mathbb{R}^{2}} f_{\eta}(x, 0) d x= \begin{cases}\pi \eta^{2} / 2, & s=0, \\ \pi s \eta^{2-s} /(2-s), & s>0 .\end{cases}
$$

Proposition B. 1 (Normalized cubic approximation). Let $0 \leq s<2$, and fix $1<p<2$ for $s=0$, or $1<p<\min (2,2 / s, 3 /(s+1))$ for $s>0$. Let $\mathcal{A}_{1}$ be the compatible gradient fields in this fixed $L_{\mathrm{loc}}^{p}$ class, with simple locally finite configurations and unit background. Then the limit

$$
\mathcal{W}(E)=\lim _{\eta \downarrow 0}\left[\limsup _{R \rightarrow \infty} R^{-2} Q_{\eta}(E, R)-\kappa g(\eta)\right]
$$

exists in $\mathbb{R} \cup\{+\infty\}$ and is bounded below uniformly over $\mathcal{A}_{1}$. Its infimum $m$ is finite. There are integers $R_{j} \rightarrow \infty$ and simple configurations $\mathcal{C}_{j}$, periodic under $2 R_{j} \mathbb{Z}^{2}$, with $4 R_{j}^{2}$ points per period cell, whose canonical periodic values satisfy

$$
V\left(\mathcal{C}_{j}\right) \longrightarrow m .
$$

The approximating fields may therefore be chosen to be canonical periodic gradients in the same fixed-p class.

The proof has three inputs: cutoff control, a stationary minimizing law, and a screening construction. The following lemmas establish them before we reflect and project the screened fields to prove the proposition.

A cutoff-energy estimate alone does not control the renormalized energy: removing the cutoff can expose arbitrarily close pairs. We first obtain a stationary law supported on minimizing fields whose expected close-pair defect tends to zero with the cutoff. We then screen one realization without creating new close pairs, and reflect it to obtain a periodic configuration. The periodic defect identity below converts its cutoff bound into a bound for the renormalized energy.

The screening fields need not be gradients. At that stage we preserve the divergence equation, obtain zero exterior normal flux, and bound the cutoff energy. After reflection, projection onto the canonical periodic gradient preserves the charges and decreases that energy. For cutoff estimates and compactness we temporarily allow integer multiplicities; the stationary-law lemma will rule out collisions before using the infimum over simple configurations. Let $B_{\eta}$ be the ball of radius $\eta$ centered at zero in $\mathbb{R}^{2+k}$. The positive unit sphere measure is

$$
d \delta_{0}^{(\eta)}=\kappa^{-1}\left[-g^{\prime}(\eta)\right] w d \sigma_{\partial B_{\eta}}, \quad L f_{\eta}=\kappa\left(\delta_{0}-\delta_{0}^{(\eta)}\right)
$$

The measure $\delta_{p}^{(\eta)}$ is its translate to $(p, 0)$. The sign is fixed by the decreasing kernel. Write $\nu=\sum_{p} N_{p} \delta_{p}, \nu_{\eta}=\sum_{p} N_{p} \delta_{p}^{(\eta)}$, and $N_{B}=\nu(B)$. Fix the geometric constants

$$
a_{0}=\frac{1}{4} \sqrt{\frac{2}{3}}, \quad a_{1}=4 \sqrt{2}, \quad \eta_{0}=\min \left\{\frac{1}{8}, \frac{a_{0}}{16}\right\} .
$$

These constants are independent of the cutoffs, the realization, $\varepsilon$, and $R$. Indeed, the planar subdivision in Petrache and Serfaty \[26, Lemma 6.3\] gives sidelengths in $\left[\frac{1}{4} \widetilde{m}^{-1 / 2}, 4 \widetilde{m}^{-1 / 2}\right]$; for $\widetilde{m} \in[1 / 2,3 / 2]$ this interval is contained in $\left[a_{0}, a_{1}\right]$. Fix once and for all a dyadic auxiliary cutoff $\eta^{\prime} \in\left(0, \eta_{0}\right)$ for the local count estimates, and include it among the cutoffs controlled by the stationary law. The cutoffs used for stationary approximation will run through dyadic values $0<\eta<\eta^{\prime}$.

## B. 1 Cutoff control and spatial density

Lemma B. 2 (Cutoff control). For compatible gradients in the prescribed fixed- $p$ class, allowing integer multiplicities, the cutoff limit $\mathcal{W}(E)$ exists in $\mathbb{R} \cup\{+\infty\}$. There is a constant $C_{s}$ independent of the field such that

$$
-C_{s} \leq \mathcal{W}_{\eta}(E) \leq \mathcal{W}(E)+2 \kappa F_{\eta} \quad\left(0<\eta<\eta_{0}\right) .
$$

If $Q_{\eta}(E, R)=O\left(R^{2}\right)$ at one fixed cutoff, $Q_{\rho}(E, R)=O\left(R^{2}\right)$ holds at every fixed cutoff $\rho$ and $\nu\left(K_{R}\right) / R^{2} \rightarrow 1$. In particular, the infimum $m$ in Proposition $B .1$ is a finite real number.

> [!proof]- Proof
> Testing the smeared field equation against a nonnegative smooth function equal to one near all spheres centered in a fixed unit cell gives
>
> $$
> N_{B}^{2} \leq C_{B, \eta}\left(1+\int_{B^{\prime} \times[-h, h]^{k}} w\left|E_{\eta}\right|^{2}\right) .
> $$
>
> Here $B^{\prime}$ and $h$ are fixed enlargements. These enlargements have bounded overlap over a unit-cell tiling. Also
>
> $$
> \int w\left|\nabla\left(f_{\alpha}-f_{\eta}\right)\right|^{2}=\kappa[g(\alpha)-g(\eta)], \quad 0<\alpha<\eta .
> $$
>
> Consequently, if $Q_{\alpha}(E, R)=O\left(R^{2}\right)$ at one fixed cutoff, then $Q_{\eta}(E, R)=O\left(R^{2}\right)$ at every fixed cutoff: apply (B.1) to the finite-range difference $\sum_{p} N_{p} \nabla\left(f_{\alpha}-f_{\eta}\right)(\cdot-p)$.
>
> The smeared Gauss equation also gives $\nu\left(K_{R}\right) / R^{2} \rightarrow 1$ whenever one cutoff has volume-order energy. For completeness, choose a lateral boundary at distance at most one from $\partial K_{R}$ with squared flux energy $O\left(R^{2}\right)$. For $k=1$, choose height $L \in[1, \sqrt{R}]$ with top and bottom squared energy $O\left(R^{3 / 2}\right)$. Weighted Cauchy-Schwarz bounds the total flux by
>
> $$
> C L^{(\gamma+1) / 2} R^{3 / 2}+C L^{\gamma / 2} R^{7 / 4}=o\left(R^{2}\right),
> $$
>
> since $-1<\gamma<1$ (for negative $\gamma$, use $L^{\gamma / 2} \leq 1$ ). The smeared count lies between the counts in squares whose sidelengths differ from $R$ by a fixed constant. Applying these inequalities at the correspondingly shifted radii proves full-radius density convergence. In the logarithmic case only the lateral term is needed. This is the argument of Petrache and Serfaty \[26, Lemma 2.1\], with the actual flux in the weak equation.
>
> Put $S=\sum_{p} N_{p}\left(f_{\alpha}-f_{\eta}\right)(\cdot-p) \leq 0$. For a horizontal cutoff $\chi$, integration by parts gives
>
> $$
> \begin{aligned}
> \int \chi w\left(\left|E_{\eta}\right|^{2}-\left|E_{\alpha}\right|^{2}\right)= & \kappa \int \chi S\left(\nu_{\eta}+\nu_{\alpha}-2 \delta_{\mathbb{R}^{2}}\right) \\
> & -\int S w\left(E_{\alpha}+E_{\eta}\right) \cdot \nabla \chi .
> \end{aligned}
> $$
>
> Distinct-charge terms are nonpositive. An interior self term is $-\kappa[g(\alpha)-g(\eta)] N_{p}^{2}$, bounded above by the same expression with $N_{p}$ in place of $N_{p}^{2}$. The background contributes at most $2 \kappa F_{\eta}$ per particle. The commutator and transition terms are bounded by the sum of the two energies and the counts in a fixed-width shell, using (B.1).
>
> To remove that shell, choose $r_{j}$ realizing the $\eta$-limsup. Averaging both fixed-cutoff shell energies over $t \in\left[r_{j}+b_{0}, r_{j}+\sqrt{r_{j}}\right]$, where $b_{0}$ exceeds twice the shell width, gives a radius $t_{j}$ at which their sum is $O\left(r_{j}^{3 / 2}\right)=o\left(r_{j}^{2}\right)$. Since $t_{j} / r_{j} \rightarrow 1$ and $Q_{\eta}$ is nonnegative and increasing,
>
> $$
> \frac{Q_{\eta}\left(E, t_{j}\right)}{t_{j}^{2}} \geq \frac{r_{j}^{2}}{t_{j}^{2}} \frac{Q_{\eta}\left(E, r_{j}\right)}{r_{j}^{2}} .
> $$
>
> Thus these radii still realize the $\eta$-limsup. Only an upper limsup bound is needed for $Q_{\alpha}\left(E, t_{j}\right) / t_{j}^{2}$. The count shell is $o\left(t_{j}^{2}\right)$ by the density conclusion. Hence
>
> $$
> \mathcal{W}_{\eta}(E) \leq \mathcal{W}_{\alpha}(E)+2 \kappa F_{\eta}, \quad 0<\alpha<\eta<\eta_{0} .
> $$
>
> These selected radii suffice for the upper-limit comparison. Comparing with one fixed cutoff proves a uniform lower bound; then (B.2) proves existence of the full cutoff limit and
>
> $$
> -C_{s} \leq \mathcal{W}_{\eta}(E) \leq \mathcal{W}(E)+2 \kappa F_{\eta} .
> $$
>
> If every cutoff has infinite energy, the conclusion is immediate. These arguments also hold with integer multiplicities. A canonical unit-lattice field has finite renormalized value, so $-\infty<m<\infty$. $\square$



## B. 2 A minimizing stationary law and its close-pair defect

The cutoff estimate does not exclude rare clusters. We now use translation averages to obtain a stationary law for which their contribution can be measured exactly. Fix the unit square $Q=[-1 / 2,1 / 2)^{2}$ and a decreasing dyadic sequence $\eta_{\ell} \downarrow 0$ beginning with $\eta_{1}=\eta^{\prime}$. For distinct locations define the nonnegative kernel

$$
q_{\eta}(p-q)=f_{\eta}(p-q, 0)+\int f_{\eta}(X-(p, 0)) d \delta_{q}^{(\eta)}(X) .
$$

It vanishes when $|p-q| \geq 2 \eta$. Anchor each ordered pair at its first point and define the measure

$$
\mu_{\eta}=\kappa \sum_{p \in \mathcal{C}}\left(\sum_{q \in \mathcal{C} \backslash\{p\}} q_{\eta}(p-q)\right) \delta_{p} .
$$

Lemma B. 3 (Stationary minimizers with vanishing defect). There is a horizontally stationary probability law $P$ on compatible simple gradient fields in the fixed- $p$ class, supported on $\mathcal{W}(E)=m$. For the selected dyadic cutoffs, put

$$
a_{\eta}=\mathbb{E}_{P} \mathcal{W}_{\eta}(E), \quad D_{\eta}=\mathbb{E}_{P} \mu_{\eta}(Q) .
$$

Then $a_{\eta} \rightarrow m$ and $0 \leq D_{\eta} \leq m-a_{\eta}+2 \kappa F_{\eta} \rightarrow 0$. For each selected $\eta$, one can choose a realization for which the spatial averages of every selected cutoff energy have finite limits, the density $d_{\eta}=\lim _{R \rightarrow \infty} R^{-2} \mu_{\eta}\left(K_{R}\right)$ satisfies $d_{\eta} \leq 2 D_{\eta}$, and, when $k=1$, for every fixed $\varepsilon>0$,

$$
\frac{1}{\varepsilon^{4} R^{2}} \int_{K_{R} \times\left\{|y|>\varepsilon^{2} R / 4\right\}} w|E|^{2} \longrightarrow 0 .
$$

> [!proof]- Proof
> Choose simple fields $E^{j}$ with $\mathcal{W}\left(E^{j}\right) \leq m+1 / j$. For each $j$ choose one radius $S_{j}$, with $S_{j} / j \rightarrow \infty$, large enough that the upper limsup estimates for $E^{j}$ hold simultaneously at $\eta_{1}, \ldots, \eta_{j}$ on $K_{S_{j}+2 j}$. This enlargement handles all observation windows contained in the centered exhaustion square $K_{2 j}$. This is possible because there are only finitely many estimates at each stage. Let $P_{j}$ be the law of $\left(E^{j}(\cdot+(x, 0)), \nu_{j}(\cdot+x)\right)$ when $x$ is uniform in $K_{S_{j}}$. For the unit square $Q$ fixed above, Tonelli’s theorem and the enlargement by $2 j$ give the limiting bounds
>
> $$
> \limsup _{j} \int \Gamma_{\eta_{\ell}} d P_{j} \leq m+2 \kappa F_{\eta_{\ell}}+\kappa g\left(\eta_{\ell}\right), \quad \Gamma_{\eta}(E)=\int_{Q \times \mathbb{R}^{k}} w\left|E_{\eta}\right|^{2} .
> $$
>
> The analogous bounds hold on every fixed base square. Here are the compactness details. Use $H_{\text {loc }}^{-r}$ for $E$, with $r>(2+k) / 2+1$, together with the vague topology for the positive charge measure. Bounded local $L^{p}$ sets are relatively compact in the first space. Equation (B.1) bounds second moments of local counts. Weighted Hölder bounds $E_{\eta}$ in local unweighted $L^{p}$ when $p<\min (2,2 / s)$; the singular correction belongs to local $L^{p}$ when $p<3 /(s+1)$. For the logarithm both requirements reduce to $p<2$. Thus Markov’s inequality and a countable exhaustion give tightness. Allow multiplicities in the resulting integer point measure.
>
> On sets with bounded local counts, vague convergence identifies every fixed singular correction distributionally (indeed in the permitted local $L^{p}$ topology). On bounded-energy subsequences, the truncated fields have weak $L^{2}(w)$ limits, identified by that correction. It is this weighted convergence that passes the smeared divergence equation, since test gradients belong to $L^{2}(w)$. Adding back the singular correction recovers the unsmeared equation; weighted Cauchy-Schwarz and the locally integrable singular flux give $w E \in L_{\text {loc }}^{1}$. Distributional curl remains zero and the local $L^{p}$ bounds persist, so the limit is a gradient in the prescribed class. These statements hold on compact sets of arbitrarily large probability, by a summable allocation of the Markov bounds. They therefore apply to the limiting law, not merely to a deterministic subsequence of configurations.
>
> Weighted quadratic energy is lower semicontinuous in this topology. On a bounded cylinder this follows also from
>
> $$
> \int w|F|^{2}=\sup _{\psi \in C_{c}^{\infty}}\left(2\langle F, \psi\rangle-\int w^{-1}|\psi|^{2}\right) .
> $$
>
> Take the increasing supremum over cylinder heights for the full extension integral. Consequently a subsequential law $P$ satisfies (B.4) with $P$ in place of $P_{j}$. At this point the limit law is supported on compatible gradients and has the required energy bounds; it may still have multiple charges. It is horizontally stationary: for a fixed translation $z$, the total variation discrepancy of an orbit law and its translate is at most $\left|K_{S_{j}} \triangle\left(K_{S_{j}}+z\right)\right| / S_{j}^{2} \rightarrow 0$.
>
> The $L^{1}$ pointwise and mean ergodic theorems along tempered Følner sequences \[21, Section 1\], applied to the centered square sequence in $\mathbb{Z}^{2}$, apply to each integrable observable $\Gamma_{\eta_{\ell}}$. The tiled sums of this observable are exactly the raw energies on integer squares; positivity and nested squares extend the limits to every real radius. Each limit is the conditional expectation of its observable on the $\mathbb{Z}^{2}$-invariant sigma-algebra. It may depend on the realization; no ergodicity of $P$ is assumed. Its expectation equals the mean of the observable. Thus, on one event of full probability for all selected cutoffs,
>
> $$
> a_{\eta_{\ell}}:=\mathbb{E}_{P} \mathcal{W}_{\eta_{\ell}}=\mathbb{E}_{P} \Gamma_{\eta_{\ell}}-\kappa g\left(\eta_{\ell}\right) \leq m+2 \kappa F_{\eta_{\ell}} .
> $$
>
> Fatou and the uniform lower bound give $\mathbb{E}_{P} \mathcal{W} \leq m$. This does not yet use minimality, because the limit could have multiplicities. It shows that $\mathcal{W}$ is finite and integrable. Equation (B.3) then gives dominated convergence $a_{\eta_{\ell}} \rightarrow \mathbb{E}_{P} \mathcal{W}$.
>
> Unit intensity and simplicity. The local count bound gives finite point intensity $\rho$. In the logarithmic case the expected smeared PDE immediately gives $\rho=1$ by horizontal stationarity. In the extension case, let $b_{\eta}(y)=\mathbb{E}_{P}\left(E_{\eta}\right)_{y}$ and let $\mu_{\eta, y}$ be the vertical probability marginal of one smeared charge. Jensen gives $\int|y|^{\gamma}\left|b_{\eta}\right|^{2}<\infty$, and the mean PDE is
>
> $$
> -\partial_{y}\left(|y|^{\gamma} b_{\eta}\right)=\kappa\left(\rho \mu_{\eta, y}-\delta_{0}\right) .
> $$
>
> Outside $[-\eta, \eta]$ the weighted flux is constant on each tail. They must vanish, since $\int_{1}^{\infty} y^{-\gamma} d y=\infty$. Integrating the equation proves $\rho=1$.
>
> For cutoffs $0<\alpha<\eta$ from the selected dyadic sequence, put $d=\sum_{p}\left(f_{\eta}-f_{\alpha}\right)(\cdot-p)$, counting labeled particles. Then
>
> $$
> w\left(\left|E_{\alpha}\right|^{2}-\left|E_{\eta}\right|^{2}\right)=\operatorname{div}\left[w d\left(E_{\alpha}+E_{\eta}\right)\right]+\kappa d\left(\nu_{\alpha}+\nu_{\eta}-2 \delta_{\mathbb{R}^{2}}\right) .
> $$
>
> At positive cutoffs the kernels in $d$ are bounded and have finite range. The second count moment and Cauchy-Schwarz justify all local expected products. Test with a smooth horizontal function of integral one and, if needed, a vertical cutoff equal to one on $|y| \leq \eta$. Stationarity annihilates the expected horizontal divergence; the vertical cutoff varies outside the support of $d$. Separating self, distinct-labeled-pair, and background terms gives exactly
>
> $$
> D_{\alpha, \eta}=a_{\alpha}-a_{\eta}+2 \kappa\left(F_{\eta}-F_{\alpha}\right), \quad D_{\alpha, \eta} \geq 0 .
> $$
>
> Here $D_{\alpha, \eta}$ is the ordered-pair intensity of the kernel
>
> $$
> \kappa \int\left(f_{\eta}-f_{\alpha}\right)(X-(p, 0))\left(d \delta_{q}^{(\alpha)}+d \delta_{q}^{(\eta)}\right)(X), \quad p \neq q \text { as labeled particles. }
> $$
>
> A coincident pair contributes $\kappa[g(\alpha)-g(\eta)]$. If $c_{\text {coll }}=\mathbb{E}_{P} \sum_{p \in Q} N_{p}\left(N_{p}-1\right)$, then
>
> $$
> 0 \leq \kappa[g(\alpha)-g(\eta)] c_{\text {coll }} \leq D_{\alpha, \eta} .
> $$
>
> The right side stays bounded as $\alpha \downarrow 0$, whereas $g(\alpha) \rightarrow \infty$. Hence $c_{\text {coll }}=0$; stationarity and a countable tiling show simplicity almost surely. Only now do we use $\mathcal{W} \geq m$, proving $\mathcal{W}=m$ almost surely and $a_{\eta_{\ell}} \rightarrow m$.
>
> We have obtained simple minimizing fields. The remaining task is to select one whose close pairs and vertical tail remain controlled during screening.
>
> Vanishing defect and selection of a realization. Fatou in (B.6), with only $\alpha \downarrow 0$, gives
>
> $$
> 0 \leq D_{\eta}:=\kappa \mathbb{E}_{P} \sum_{p \in Q} \sum_{q \neq p} q_{\eta}(p-q) \leq m-a_{\eta}+2 \kappa F_{\eta} \longrightarrow 0 .
> $$
>
> The measure $\mu_{\eta}$ thus has finite mean intensity $D_{\eta}$. The ergodic theorem therefore gives its spatial density
>
> $$
> d_{\eta}(E)=\lim _{R \rightarrow \infty} \frac{\mu_{\eta}\left(K_{R}\right)}{R^{2}}, \quad \mathbb{E}_{P} d_{\eta}=D_{\eta}
> $$
>
> almost surely. For $k=1$, apply the same ergodic theorem to the raw energy over each fixed integer height $|y|>z>1$. These integrable observables decrease to zero, so their spatial densities decrease to zero almost surely. Intersect all the energy, tail, and selected defect events, a countable family of full-measure events. For each selected $\eta$, choose a realization $(E, \mathcal{C})$ in this intersection with $d_{\eta} \leq 2 D_{\eta}$; if $D_{\eta}=0$, choose $d_{\eta}=0$. This realization may depend on $\eta$. For every fixed $\varepsilon>0$, define
>
> $$
> e_{\varepsilon, R}:=\frac{1}{\varepsilon^{4} R^{2}} \int_{K_{R} \times\left\{|y|>\frac{1}{4} \varepsilon^{2} R\right\}} w|E|^{2} \longrightarrow 0 .
> $$
>
> The coefficient $\frac{1}{4}$ in this threshold is fixed independently of the cutoffs and the realization. Indeed, compare the moving height with each fixed integer height and then let that fixed height tend to infinity. No uniform rate in $\varepsilon$ is needed. $\square$



## B. 3 Screening at a fixed cutoff

We use the rectangular shell construction of Petrache and Serfaty \[26, Section 6.2\]. The next lemma records the precise input and output needed here; the proof supplies the local field equations and their constants in the present normalization.

Lemma B. 4 (Screening without new close pairs). Fix the auxiliary cutoff $\eta^{\prime}$ chosen above and $0<\eta<\eta^{\prime}$. Let $E$ be a compatible simple gradient field for which

$$
M_{R, \rho}:=R^{-2} Q_{\rho}(E, R)
$$

has a finite limit for $\rho=\eta, \eta^{\prime}$. If $k=1$, suppose also that $e_{\varepsilon, R}$ defined in (B.8) tends to zero for every fixed $\varepsilon>0$; set $e_{\varepsilon, R}=0$ if $k=0$. For every $0<\varepsilon<1 / 8$ and every sufficiently large integer $R$, there are exactly $R^{2}$ distinct points $\widehat{\Lambda} \subset K_{R}$ and a field $\widehat{E}$ with zero exterior normal flux satisfying

$$
-\operatorname{div}(w \widehat{E})=\kappa\left(\sum_{p \in \widehat{\Lambda}} \delta_{(p, 0)}-\mathbf{1}_{K_{R}} \delta_{\mathbb{R}^{2}}\right) .
$$

Its truncation has finite weighted energy and obeys

$$
\begin{aligned}
R^{-2} \int_{K_{R} \times \mathbb{R}^{k}} w\left|\widehat{E}_{\eta}\right|^{2} \leq & M_{R, \eta}+C_{s, \eta^{\prime}} \varepsilon(1+g(\eta))\left(1+M_{R, \eta}+M_{R, \eta^{\prime}}\right)+o_{R}(1) \\
& +C_{s} e_{\varepsilon, R} \varepsilon^{1+\min (2 \gamma, 0)}
\end{aligned}
$$

Every pair in $\widehat{\Lambda}$ at distance below $2 \eta$ is a retained pair of the original configuration in $K_{R}$, and every point has distance at least $a_{0} / 2$ from $\partial K_{R}$. The field $\widehat{E}$ need not be a gradient. All constants are independent of $R$ and the realization; $R$ is chosen after $\eta^{\prime}, \eta$, the field, and $\varepsilon$.

> [!proof]- Proof
> Keep the field and both cutoffs fixed. We first choose the inner cylinder where its truncated field is retained, then construct the shell and caps. Coarea supplies an inner rectangle $K_{R}^{\prime}$ whose corresponding faces are at distances between $\varepsilon R$ and $2 \varepsilon R$ from the outer boundary, with
>
> $$
> \int_{\partial K_{R}^{\prime} \times \mathbb{R}^{k}} w\left|E_{\eta}\right|^{2} \leq C M_{R, \eta} \varepsilon^{-1} R, \quad \int_{\left(\partial K_{R}^{\prime}\right)_{b} \times \mathbb{R}^{k}} w\left|E_{\eta^{\prime}}\right|^{2} \leq C M_{R, \eta^{\prime}} \varepsilon^{-1} R,
> $$
>
> where $b$ is a fixed sufficiently large shell width and $M_{R, \rho}=R^{-2} Q_{\rho}(E, R)$. For $k=1$, choose $\ell \in\left[\frac{1}{2} \varepsilon^{2} R, \varepsilon^{2} R\right]$. Such a height with the required trace bound exists because
>
> $$
> \begin{aligned}
> \int_{\frac{1}{2} \varepsilon^{2} R}^{\varepsilon^{2} R}\left(\int_{K_{R}^{\prime} \times\{ \pm t\}} w|E|^{2}\right) d t & \leq \int_{K_{R} \times\left\{|y|>\frac{1}{4} \varepsilon^{2} R\right\}} w|E|^{2} \\
> & =\varepsilon^{4} R^{2} e_{\varepsilon, R}
> \end{aligned}
> $$
>
> Dividing by the interval length $\frac{1}{2} \varepsilon^{2} R$ gives
>
> $$
> \int_{K_{R}^{\prime} \times\{ \pm \ell\}} w|E|^{2} \leq 2 \varepsilon^{2} R e_{\varepsilon, R} .
> $$
>
> For $k=0$, retain the choice $\ell=\varepsilon^{2} R$. In both cases $R$ is then taken large enough that $\ell>2 \sqrt{2}$. The fixed-cutoff energy limits bound both $M$ ’s as $R \rightarrow \infty$.
>
> Let $D_{0}=K_{R}^{\prime} \times[-\ell, \ell]^{k}, A_{\mathrm{sh}}=\left|K_{R}\right|-\left|K_{R}^{\prime}\right|$, and, when $k=1$, let $T_{ \pm}$be the outward weighted flux of the old field through the top and bottom of $D_{0}$. The cap constants must be
>
> $$
> C^{ \pm}=-\frac{T_{ \pm}}{A_{\mathrm{sh}} \ell^{\gamma}} .
> $$
>
> They impose separate compatibility in the disconnected upper and lower caps $K_{R} \times(\ell, R)$ and $K_{R} \times(-R,-\ell)$. For $k=0$ all $T_{ \pm}, C^{ \pm}$and cap terms are omitted. Let $\Lambda_{0}=\left\{p \in \mathcal{C}: \operatorname{dist}\left(p, \partial K_{R}^{\prime}\right) \leq \eta\right\}$ be the retained crossing centers and $\rho_{0}=\sum_{p \in \Lambda_{0}} N_{p} \delta_{p}^{(\eta)}$ their full smeared measure. The retained old centers are $\Lambda_{\text {old }}=\left(\mathcal{C} \cap K_{R}^{\prime}\right) \cup \Lambda_{0} ; N_{\text {old }}$ counts all of them, including multiplicity if present. All pieces assembled below are finite-energy components of the truncated field. In particular the new-charge component uses smeared sources; the point singularities are restored only after the pieces have been assembled. On a shell cell $H_{i}$, denote the old side flux by $B_{i}=\int_{\left(\partial K_{R}^{\prime} \cap \partial H_{i}\right) \times[-\ell, \ell]^{k}} w E_{\eta} \cdot \nu_{0}$, where $\nu_{0}$ points outward from $D_{0}$. The truncated shell field is the sum of five components, constructed below:
>
> | Field | Role in the shell |
> |:---|:---|
> | $E_{\text {cross }}$ | Complete the retained smeared charges across the inner boundary. |
> | $E_{\text {vert }}$ | Match the upper and lower cap data. |
> | $E_{\text {side }}$ | Match the old lateral flux and the ideal background density. |
> | $E_{\text {round }}$ | Correct the density when cell masses are rounded to integers. |
> | $E_{\text {new }}$ | Place new smeared charges against the rounded background. |
>
> For $k=0, E_{\text {vert }}=0$ and there are no caps. We use two independent fixed partitions of the shell, so that corner completion and integer charge counts do not require moving its faces.
>
> For the large cells, include the coordinates of every inner and outer face as breakpoints in each coordinate axis. Subdivide each resulting interval into lengths in $[\ell, 2 \ell]$, and remove the product cells inside $K_{R}^{\prime}$. The remaining rectangles $H_{i}$ form a connected annular grid. Adjacent rectangles share full edges of length at least $\ell$, and there are $O_{\varepsilon}(1)$ rectangles at fixed $\varepsilon$. All the one-dimensional intervals exceed $\ell$ for sufficiently large $R$ and the chosen small $\varepsilon$.
>
> We spell out the field estimates needed in this construction. First consider a fixed cell $\Omega=$ $S \times[-1,1]^{k}$, where $S$ is a rectangle with sidelengths in $[1,2]$; when $k=0$, take $\Omega=S$. Suppose the cell carries a restriction $\nu$ of smeared charges, of total mass $Q$. A constant outward normal component $b_{F}$ on a chosen lateral face $F$ is compatible with $L h=\kappa \nu$ precisely when
>
> $$
> b_{F} \int_{F} w=-\kappa Q .
> $$
>
> Use the representative $u$ of weighted cell mean zero; compatibility allows this choice because the Neumann functional annihilates constants. The weighted Poincaré and trace estimates on these cells can be seen directly. Apply ordinary Poincaré and trace in the horizontal variables, then integrate against $|y|^{\gamma}$. In the vertical variable use
>
> $$
> |v(y)-v(z)|^{2} \leq\left(\int_{-1}^{1}|t|^{\gamma}\left|v^{\prime}(t)\right|^{2} d t\right)\left(\int_{-1}^{1}|t|^{-\gamma} d t\right) .
> $$
>
> Both $w$ and $w^{-1}$ are integrable on this interval because $-1<\gamma<1$. Averaging this inequality proves weighted Poincaré and the trace bound at $y=0$; horizontal trace gives the lateral-face bound. The constants are uniform over the stated sidelengths.
>
> For the extension, reflect across the coordinate faces of the base rectangle $S$, which preserves $w$. If $k=1$, extend in $y$ only to $[-3 / 2,3 / 2]$, reflecting each added collar into $1 / 2<|y|<1$, where the original and reflected weights are comparable. Multiply by a smooth cutoff equal to one on $\Omega$ and supported in this fixed enlargement. Poincaré controls the term $u \nabla \chi$ from that multiplication, giving an extension $T u$ with
>
> $$
> \|\nabla T u\|_{L^{2}(w)} \leq C_{\gamma}\|\nabla u\|_{L^{2}(w ; \Omega)} .
> $$
>
> When $k=0$, the same construction uses only the horizontal reflections. Put $g_{\eta}=g-f_{\eta}$, the fundamental solution capped at $g(\eta)$. The retained centers contributing to this cell lie in a fixed enlargement of it. On the support of $T u$, radial integration of the fundamental solution’s flux gives
>
> $$
> \int_{\operatorname{supp}(T u)} w\left|\nabla g_{\eta}(X-(p, 0))\right|^{2} d X \leq C_{s}(1+g(\eta)) .
> $$
>
> For $s>0$ the full-space integral is $\kappa g(\eta)$; for the logarithm the integral over a ball of fixed radius is $\kappa \log (1 / \eta)+O(1)$. Only this local integral is used. Positivity of the smearing measure then gives
>
> $$
> \left|\int_{\Omega} u d \delta_{p}^{(\eta)}\right| \leq \int|T u| d \delta_{p}^{(\eta)}=\kappa^{-1}\left|\int w \nabla g_{\eta}(\cdot-p) \cdot \nabla\right| T u| | \leq C \sqrt{1+g(\eta)}\|\nabla u\|_{L^{2}(w)} .
> $$
>
> The Neumann functional annihilates constants. Lax-Milgram therefore gives energy at most $C N^{2}(1+g(\eta))$ when at most $N$ labeled charges contribute and the sum of the absolute prescribed face fluxes is at most $C \kappa N$. The same proof allows several constant face data whose total is $-\kappa Q$ : apply the trace bound to each face. This proves the local estimate needed from Petrache and Serfaty \[26, Lemma 6.6\], with the outward flux fixed by $L h=\kappa \nu$.
>
> For crossing-charge completion, form a separate tensor grid with sidelengths in \[1,2\], again containing all inner and outer face coordinates. Restrict $\rho_{0}$ to its exterior cells times $[-1,1]^{k}$. Its exterior support lies within distance $2 \eta$ of $\partial K_{R}^{\prime}$. With $2 \eta<1 / 2$, every such cell either lies in the first layer outside exactly one inner coordinate face, and shares a full face with $K_{R}^{\prime}$, or is one of the four diagonal corner cells. Route each corner cell to an adjacent first-layer cell through their full shared face. These are trees of uniformly bounded size; cells not receiving a corner contribution are single-cell trees.
>
> All face data in the following construction are constant normal derivatives: a prescribed integrated weighted flux $F_{0}$ means the value $F_{0} / \int_{F} w$ on that face. On a leaf, prescribe outward weighted flux $-\kappa$ times its restricted source mass through the face leading to the root. At a root, prescribe the opposite incoming flux through each child face, and export $-\kappa$ times the total tree mass through its full inner face. All other face data are zero. More generally the outgoing flux of a tree vertex is $-\kappa$ times the mass in its subtree. The sum of its outward fluxes is exactly $-\kappa$ times its own source mass, so the cell problems are compatible. Internal normal fluxes cancel. This gives one global completion field $E_{\text {cross }}$ with source $\kappa \rho_{0}$ on the exterior part, and a nonnegative outlet density
>
> $$
> j=-E_{\text {cross }} \cdot \nu_{\text {shell }}=\sum_{F \text { outlet }} \mathbf{1}_{F} \frac{\kappa Q_{F}}{\int_{F} w} \quad \text { on the inner shell boundary. }
> $$
>
> Here $Q_{F}$ is the total tree mass and $\nu_{\text {shell }}=-\nu_{0}$. Figure 3 shows the local corner relay. The completion field is not cut at the boundaries of the large cells $H_{i}$; thus no trace on an arbitrary such cut is required. The local count estimate and bounded overlap of the unit trees give
>
> $$
> \int w\left|E_{\text {cross }}\right|^{2} \leq C(1+g(\eta)) \sum_{\text {trees }} N_{\text {tree }}^{2}, \quad \int_{\partial K_{R}^{\prime} \times \mathbb{R}^{k}} w j^{2} \leq C \sum_{\text {trees }} N_{\text {tree }}^{2} \leq C\left(1+M_{R, \eta^{\prime}}\right) \varepsilon^{-1} R .
> $$
>
> The additive 1 in the count-square bound is required. The crossing field now completes every retained smeared charge and provides its actual outlet flux on the inner boundary. We next balance that flux against the background, then choose an integer number of new particles.
>
> For each large cell set $Q_{i}=\int_{\left(\partial K_{R}^{\prime} \cap \partial H_{i}\right) \times[-\ell, \ell]^{k}} w j$, its actual inner-face outlet flux. This need not equal the restricted source mass $\kappa \rho_{0}\left(H_{i} \times[-\ell, \ell]^{k}\right)$, because the completion field may transport that source across a large-cell boundary. Define the ideal density by
>
> $$
> \kappa\left(m_{i}-1\right)\left|H_{i}\right|=B_{i}-\ell^{\gamma}\left(C^{+}+C^{-}\right)\left|H_{i}\right|-Q_{i} .
> $$
>
> Since $\sum_{i} Q_{i}=\kappa \rho_{0}\left(D_{0}^{c}\right)$, Gauss’ equation and (B.9) give $\sum_{i} m_{i}\left|H_{i}\right|=R^{2}-N_{\text {old }}=: N_{\text {new }} \in \mathbb{N}$. At fixed parameters the lateral-flux, cap-flux and outlet bounds make $\max _{i}\left|m_{i}-1\right| \rightarrow 0$ as $R \rightarrow \infty$; choose this maximum below 1/4. For example the outlet term divided by $\left|H_{i}\right|$ is bounded by $C\left(1+M_{R, \eta^{\prime}}\right) \varepsilon^{-5} R^{-1}$.
>
> Set $r_{i}=m_{i}\left|H_{i}\right|$. Round the $r_{i}$ down, and increase the required number of entries by one, obtaining integers $n_{i}$ with $\sum_{i} n_{i}=N_{\text {new }}$ and $\left|n_{i}-r_{i}\right| \leq 1$. Put $\widetilde{m}_{i}=n_{i} /\left|H_{i}\right|$. For large $R$ these densities lie in \[1/2, 3/2\]. To compensate this rounding, write $\delta_{i}=n_{i}-r_{i}$, whose sum is zero, and choose a rooted spanning tree of the large-cell adjacency graph. On the face from a child cell $i$ to its parent prescribe outward weighted flux $-\kappa \sum_{a}$ in the subtree of $i \delta_{a}$, with opposite flux on the adjacent cell. The total outward flux of cell $i$ is $-\kappa \delta_{i}$. There is therefore a compatible Neumann field $E_{\text {round }, i}$ with source $\kappa \delta_{i}\left|H_{i}\right|^{-1} \delta_{\mathbb{R}^{2}}$, these face fluxes, and zero flux on all other faces, including the caps. The paired fluxes make the union $E_{\text {round }}$ a global field. It has no flux through the inner or outer shell boundary. After dilation by $\ell$, weighted trace and Poincaré on rectangles of bounded aspect ratio give
>
> $$
> \int w\left|E_{\text {round }}\right|^{2} \leq \begin{cases}C_{s, \varepsilon} \ell^{-s}, & s>0 \\ C_{\varepsilon}, & s=0 .\end{cases}
> $$
>
> Indeed there are $O_{\varepsilon}(1)$ cells and each tree flux is $O_{\varepsilon}(1)$; the unit-scale variational problem has bounded energy, and dilation scales it by $\ell^{-s}$ for Riesz kernels and by one for the logarithm. This is $o\left(R^{2}\right)$ at fixed parameters. For sufficiently large $R$, every sidelength of $H_{i}$ is at least
>
> ![Figure 1](<https://cdn.mathpix.com/cropped/6e39b838-2765-4323-b197-c739a39086c3-57.jpg?height=541&width=542&top_left_y=246&top_left_x=790>)
>
> Figure 3: Auxiliary-cell routing near an inner corner (base-plane view). The corner cell has no full face on $K_{R}^{\prime}$, so its restricted smeared mass $Q_{\mathrm{d}}$ is routed to the side root, whose own restricted mass is $Q_{\mathrm{r}}$. The arrows indicate mass routing. On each outgoing face, the assigned integrated outward flux is $-\kappa$ times the indicated mass; the internal face fluxes cancel. One retained center and the section of its $\eta$-ball are illustrated. These auxiliary cells are independent of the large cells $H_{i}$ and of the rectangles used for new particles. The completion field $E_{\text {cross }}$ is added to the other shell fields.
>
> $\ell>2 \sqrt{2} \geq 2 \widetilde{m}_{i}^{-1 / 2}$, and $\widetilde{m}_{i}\left|H_{i}\right|=n_{i} \in \mathbb{N}$. Thus Petrache and Serfaty \[26, Lemma 6.3\] partitions $H_{i}$ into $n_{i}$ rectangles of area $1 / \widetilde{m}_{i}$, with every sidelength in
>
> $$
> \left[\frac{1}{4} \widetilde{m}_{i}^{-1 / 2}, 4 \widetilde{m}_{i}^{-1 / 2}\right] \subset\left[a_{0}, a_{1}\right] .
> $$
>
> In particular, the lower bound $a_{0}$ fixed at the start applies to every new-charge rectangle, independently of all later choices.
>
> The vertical correction on each shell cell is the gradient of
>
> $$
> h_{2}(y)=\frac{\ell^{\gamma}}{1-\gamma} \begin{cases}C^{+} y^{1-\gamma}, & y \geq 0, \\ C^{-}|y|^{1-\gamma}, & y \leq 0 .\end{cases}
> $$
>
> It has source $-\ell^{\gamma}\left(C^{+}+C^{-}\right) \delta_{\mathbb{R}^{2}}$. The side-flux correction has the opposite cap source plus $\kappa\left(m_{i}-1\right) \delta_{\mathbb{R}^{2}}$ and datum $-E_{\eta} \cdot \nu_{0}+j$ on the inner side, with zero data elsewhere. Equation (B.10) is exactly its compatibility.
>
> The large-cell estimate used for this correction is as follows. Let $H$ have sidelengths in $[\ell, 2 \ell]$, set $\Omega=H \times[-\ell, \ell]$ and $\Sigma=\partial H \times[-\ell, \ell]$, and let $-1<\gamma<1$. For a constant $a$ and $b \in L^{2}\left(\Sigma,|y|^{\gamma}\right)$ satisfying
>
> $$
> a|H|=-\int_{\Sigma}|y|^{\gamma} b,
> $$
>
> the weak Neumann problem
>
> $$
> -\operatorname{div}\left(|y|^{\gamma} \nabla h\right)=a \delta_{\mathbb{R}^{2}} \quad \text { in } \Omega, \quad \partial_{\nu} h=b \quad \text { on } \Sigma, \quad \partial_{\nu} h=0 \quad \text { on } H \times\{ \pm \ell\}
> $$
>
> has a solution modulo constants and obeys
>
> $$
> \int_{\Omega}|y|^{\gamma}|\nabla h|^{2} \leq C_{\gamma}\left(a^{2} \ell^{3-\gamma}+\ell \int_{\Sigma}|y|^{\gamma}|b|^{2}\right) \leq C_{\gamma} \ell \int_{\Sigma}|y|^{\gamma}|b|^{2} .
> $$
>
> The constants depend only on $\gamma$ and the stated aspect-ratio bounds. To see the scaling, choose the weighted-mean-zero representative. Weighted Poincaré and the one-dimensional trace inequalities, after dilation by $\ell$, give
>
> $$
> \int_{H}|h(x, 0)|^{2} \leq C_{\gamma} \ell^{1-\gamma} \int_{\Omega}|y|^{\gamma}|\nabla h|^{2}, \quad \int_{\Sigma}|y|^{\gamma}|h|^{2} \leq C_{\gamma} \ell \int_{\Omega}|y|^{\gamma}|\nabla h|^{2} .
> $$
>
> Testing the weak equation gives the first inequality in (B.11). Compatibility, $|H| \asymp \ell^{2}$, and $\int_{\Sigma}|y|^{\gamma} \asymp \ell^{\gamma+2}$ give $a^{2} \ell^{3-\gamma} \leq C_{\gamma} \ell \int_{\Sigma}|y|^{\gamma}|b|^{2}$, which proves the second. This is the constant-source case of Petrache and Serfaty \[26, Lemma 6.4\], with the source coefficient written explicitly. For the logarithm use $\Omega=H,-\Delta h=a$, and $\partial_{\nu} h=b$ on $\partial H$; ordinary Poincaré, trace, and compatibility give the same final bound $C \ell \int_{\partial H}|b|^{2}$.
>
> For the side field on $H_{i}$, take
>
> $$
> a_{i}=\kappa\left(m_{i}-1\right)+\ell^{\gamma}\left(C^{+}+C^{-}\right), \quad b_{i}=-E_{\eta} \cdot \nu_{0}+j \quad \text { on its inner face },
> $$
>
> with $b_{i}=0$ on its other lateral faces. The cap term is omitted when $k=0$. The density equation gives $a_{i}\left|H_{i}\right|=B_{i}-Q_{i}=-\int_{\Sigma_{i}} w b_{i}$ exactly, so the cap contribution to the constant source is included in the compatibility estimate. The inner faces partition the old lateral boundary. Consequently the old-field coarea bound and the outlet bound yield
>
> $$
> \begin{aligned}
> \int w\left|E_{\text {side }}\right|^{2} & \leq C_{s} \ell \sum_{i} \int_{\Sigma_{i}} w\left|b_{i}\right|^{2} \\
> & \leq C_{s} \ell\left(\int_{\partial K_{R}^{\prime} \times[-\ell, \ell]} w\left|E_{\eta}\right|^{2}+\int_{\partial K_{R}^{\prime} \times \mathbb{R}^{k}} w j^{2}\right) \\
> & \leq C_{s, \eta^{\prime}}\left(\varepsilon^{2} R\right)\left(\varepsilon^{-1} R\right)\left(M_{R, \eta}+1+M_{R, \eta^{\prime}}\right) \\
> & =C_{s, \eta^{\prime}} \varepsilon R^{2}\left(M_{R, \eta}+1+M_{R, \eta^{\prime}}\right) .
> \end{aligned}
> $$
>
> Here $\Sigma_{i}=\partial H_{i} \times[-\ell, \ell]^{k}$. This calculation supplies the length factor in the side-field row of the shell-energy estimate. Its constant may depend on the single fixed auxiliary cutoff $\eta^{\prime}$, but not on $\eta$, $\varepsilon, R$, or the realization.
>
> Finally, let $S \subset H_{i}$ be one of the area- $1 / \widetilde{m}_{i}$ rectangles, with barycenter $p$, and work on the fixed cylinder $\Omega_{S}=S \times(-1,1)^{k}$ (or $\Omega_{S}=S$ when $k=0$ ). Take the $\eta$-truncation of the neutral Neumann field with source $\kappa\left(\delta_{(p, 0)}-\widetilde{m}_{i} \mathbf{1}_{S} \delta_{\mathbb{R}^{2}}\right)$ and zero normal component on its entire boundary. The truncated source is $\kappa\left(\delta_{p}^{(\eta)}-\widetilde{m}_{i} \mathbf{1}_{S} \delta_{\mathbb{R}^{2}}\right)$. Extend this truncated field by zero into $H_{i} \times[-\ell, \ell]^{k}$ and the shell. The sidelength bounds $\left[a_{0}, a_{1}\right]$, fixed height, and $\eta<a_{0} / 16$ keep the charge uniformly away from the cell boundary. To verify its energy, write the point-source potential as $g(\cdot-(p, 0))+v$. The correction solves
>
> $$
> L v=-\kappa \widetilde{m}_{i} \mathbf{1}_{S} \delta_{\mathbb{R}^{2}}, \quad \partial_{\nu} v=-\partial_{\nu} g(\cdot-(p, 0)) \quad \text { on } \partial \Omega_{S} .
> $$
>
> The weighted trace and Poincaré estimates give a uniform bound on $\int_{\Omega_{S}} w|\nabla v|^{2}$; no smoothness across $y=0$ is needed. Test this compatible weak equation against $g_{\eta}(\cdot-(p, 0))$. The resulting plane integral is uniformly bounded because $s<2$, and the boundary terms are uniformly bounded by the clearance from the pole. Hence $\int_{\Omega_{S}} w \nabla v \cdot \nabla g_{\eta}=O_{s}(1)$. The capped fundamental solution itself has energy $\kappa g(\eta)+O_{s}(1)$ in $\Omega_{S}$, so the truncated cell field has the same energy, uniformly over the allowed rectangles. In addition to the preceding $o\left(R^{2}\right)$ bound for $E_{\text {round }}$, the shell fields satisfy
>
> $$
> \begin{aligned}
> \int w\left|E_{\mathrm{cross}}\right|^{2} & \leq C(1+g(\eta))\left(1+M_{R, \eta^{\prime}}\right) \varepsilon^{-1} R, \\
> \int w\left|E_{\mathrm{vert}}\right|^{2} & \leq C e_{\varepsilon, R} \varepsilon^{3} R^{2}, \\
> \int w\left|E_{\mathrm{side}}\right|^{2} & \leq C_{s, \eta^{\prime}} \varepsilon\left(M_{R, \eta}+1+M_{R, \eta^{\prime}}\right) R^{2}, \\
> \int w\left|E_{\mathrm{new}}\right|^{2} & \leq C(1+g(\eta)) N_{\mathrm{new}},
> \end{aligned}
> $$
>
> where $N_{\text {new }}=O\left(\varepsilon R^{2}\right)+o\left(R^{2}\right)$ at fixed parameters. The first bound uses the sum of squared tree counts; the third uses the weighted rectangle trace estimate with height $\ell$. Write $\nu_{\text {new }, \eta}=\sum_{p \text { new }} \delta_{p}^{(\eta)}$. The five shell fields have combined source
>
> $$
> \kappa \rho_{0}-\ell^{\gamma}\left(C^{+}+C^{-}\right) \delta_{\mathbb{R}^{2}}+\left[\kappa\left(m_{i}-1\right)+\ell^{\gamma}\left(C^{+}+C^{-}\right)\right] \delta_{\mathbb{R}^{2}}+\kappa\left(\widetilde{m}_{i}-m_{i}\right) \delta_{\mathbb{R}^{2}}+\kappa\left(\nu_{\text {new, } \eta}-\widetilde{m}_{i} \delta_{\mathbb{R}^{2}}\right),
> $$
>
> which is $\kappa\left(\rho_{0}+\nu_{\text {new }, \eta}-\delta_{\mathbb{R}^{2}}\right)$. On the inner shell boundary the crossing and side data sum to $-j+\left(-E_{\eta} \cdot \nu_{0}+j\right)=-E_{\eta} \cdot \nu_{0}$. The rounding field has zero inner data and paired internal data; the completion field remains global across the large-cell boundaries. Thus all interface fluxes cancel. We sum squared energies only in the shell, where a fixed factor of five is harmless. The old field inside $D_{0}$ is retained exactly, with coefficient one in the energy bound; no global factor multiplying its energy is introduced.
>
> The shell now has the required source and lateral flux. It remains to close the two vertical ends without changing these sources.
>
> The upper and lower weighted harmonic caps are solved separately. On the inner horizontal face of the upper or lower cap, prescribe the outward normal derivative $-E_{\eta}(x, \pm \ell) \cdot\left( \pm e_{y}\right)$ for $x \in K_{R}^{\prime}$, and $-C^{ \pm}$for $x \in K_{R} \backslash K_{R}^{\prime}$; here $e_{y}$ is the positive vertical unit vector. Prescribe zero normal derivative on every other face. By (B.9), the weighted integral of these data is $-T_{ \pm}-A_{\mathrm{sh}} \ell^{\gamma} C^{ \pm}=0$, so each cap problem is compatible. If $u$ is adjusted by its ordinary mean on one cap, ordinary trace and Poincaré, followed by weight comparison, give
>
> $$
> \int_{K_{R} \times\{\ell\}} w|u|^{2} \leq C R \max \left\{1,(\ell / R)^{\gamma}\right\} \int_{\text {cap }} w|\nabla u|^{2} .
> $$
>
> Testing the compatible cap problem yields total cap energy at most
>
> $$
> C e_{\varepsilon, R} \varepsilon^{1+\min (2 \gamma, 0)} R^{2} .
> $$
>
> The extra factor for $\gamma<0$ is retained. It vanishes at fixed $\varepsilon$ by (B.8). There are no cap terms for $k=0$.
>
> Retain $E_{\eta}$ in $D_{0}$, use the sum of the five finite-energy components in the shell, and use the two harmonic cap fields above and below. Extend this assembled field $\widehat{F}_{\eta}$ by zero past the outer square and the cap heights. It has zero exterior normal flux and source $\kappa\left(\sum_{p \in \widehat{\Lambda}} \delta_{p}^{(\eta)}-\mathbf{1}_{K_{R}} \delta_{\mathbb{R}^{2}}\right)$, where $\widehat{\Lambda}$ consists of the retained old and new barycenter charges, exactly $R^{2}$ points. Now define
>
> $$
> \widehat{E}=\widehat{F}_{\eta}+\sum_{p \in \widehat{\Lambda}} \nabla f_{\eta}(\cdot-(p, 0)) .
> $$
>
> The singular corrections lie inside the outer square by its clearance. Thus $\widehat{E}_{\eta}=\widehat{F}_{\eta}$ exactly, and the fundamental-solution identity proves the required unsmeared divergence equation, with zero exterior normal flux. At fixed cutoffs the preceding bounds give
>
> $$
> \begin{aligned}
> R^{-2} \int_{K_{R} \times \mathbb{R}^{k}} w\left|\widehat{E}_{\eta}\right|^{2} \leq & M_{R, \eta}+C_{s, \eta^{\prime}} \varepsilon(1+g(\eta))\left(1+M_{R, \eta}+M_{R, \eta^{\prime}}\right)+o_{R}(1) \\
> & +C_{s} e_{\varepsilon, R} \varepsilon^{1+\min (2 \gamma, 0)}
> \end{aligned}
> $$
>
> Here $R$ is chosen after $\eta, \eta^{\prime}, \varepsilon$. For example, the count estimate is controlled once $R \gg\left(1+M_{R, \eta^{\prime}}\right) \varepsilon^{-5}$. Every new barycenter is at least $a_{0} / 2$ from each face of its rectangle. Retained old points lie inside $K_{R}^{\prime}$ or within $\eta$ of its boundary. Since $\eta<\eta_{0} \leq a_{0} / 16$ was fixed before the realization was selected, every new-old distance is at least $a_{0} / 2-\eta>2 \eta$. Choose the integer radius large enough that $\varepsilon R-\eta \geq a_{0} / 2$; this gives the same clearance at the outer boundary and hence at every reflected seam. New-new distances and all reflection-seam distances exceed $2 \eta$. Thus every close pair after screening was already an old close pair. $\square$



## B. 4 Reflection, projection, and removal of the cutoff

> [!proof]- Proof of Proposition B
> 1. Lemma B. 2 proves existence and the uniform lower bound of the cutoff limit, as well as finiteness of $m$. To approximate $m$, choose a selected dyadic cutoff $\eta$ and a realization supplied by Lemma B.3. Apply Lemma B. 4 after choosing $\varepsilon$, and then choose its integer radius $R$. We now convert that screened field into a canonical periodic gradient and estimate its energy after removing the cutoff.
>
> Reflect the screened square in both coordinate directions and repeat with period $2 R \mathbb{Z}^{2}$. The reflected vector components have matching zero normal flux, so there are no interface charges. The period cell has $4 R^{2}$ points and area $4 R^{2}$. Reflection multiplies both energy and defect by four. The nonnegative defect of the resulting configuration is at most the old anchored defect in $K_{R}$, divided by $R^{2}$, and hence tends to at most $d_{\eta}(E) \leq 2 D_{\eta}$.
>
> Write $E^{\text {per }}$ for the reflected field, which need not be curl free, and let $E^{\text {can }}$ be the canonical periodic gradient with exactly its charges and background. At fixed cutoff, $D=E^{\text {per }}-E^{\text {can }}=E_{\eta}^{\text {per }}-E_{\eta}^{\text {can }}$ belongs to $L^{2}(w)$ on the full period cylinder and has zero weighted divergence. Test against the canonical truncated potential, with vertical cutoffs tending to infinity; its nonconstant Fourier modes decay vertically and its zero mode has compactly supported derivative. The cross term vanishes, so
>
> $$
> \int_{T \times \mathbb{R}^{k}} w\left|E_{\eta}^{\text {per }}\right|^{2}=\int_{T \times \mathbb{R}^{k}} w\left|E_{\eta}^{\text {can }}\right|^{2}+\int_{T \times \mathbb{R}^{k}} w|D|^{2} .
> $$
>
> Canonical projection therefore decreases the cutoff energy and leaves the configuration defect unchanged. It also returns to the prescribed admissible class. For $s>0$, finite truncated $L^{2}(w)$ energy gives local unweighted $L^{p}$ by weighted Hölder when $p<\min (2,2 / s)$, and each of the finitely many local singular corrections belongs to $L^{p}$ when $p<3 /(s+1)$. For the logarithm both bounds reduce to $p<2$. Weighted Cauchy-Schwarz and the locally integrable singular flux give $w E^{\text {can }} \in L_{\text {loc }}^{1}$. Thus the canonical gradient is a member of $\mathcal{A}_{1}$ with the exponent fixed at the beginning, even though the intermediate screened field was not required to be a gradient.
>
> For a finite simple periodic configuration, integrate (B.5) over its period cell and let the auxiliary cutoff tend to zero. This gives
>
> $$
> V(\mathcal{C})-\mathcal{W}_{\eta}\left(E_{\mathcal{C}}^{\text {can }}\right)=\frac{\kappa}{|T|} \sum_{p \in T} \sum_{q \neq p} q_{\eta}(p-q)-2 \kappa F_{\eta} .
> $$
>
> The second sum includes periodic images; the self image at zero is the only omitted particle.
>
> Keep the auxiliary cutoff $\eta^{\prime}$ fixed at its initial value as $\eta$ tends to zero. For each selected $\eta$, take the realization chosen above, and choose $\varepsilon$ so the middle term of (B.12) is as small as desired; then choose an arbitrarily large integer $R$ so that all energy and defect limits, the moving-tail estimate, the size conditions, and the seam clearance hold simultaneously. Subtract $\kappa g(\eta)$, project canonically, and apply (B.13). Equations (B.3) and (B.7) give
>
> $$
> V\left(\mathcal{C}_{\eta, R}\right) \leq m+2 \kappa F_{\eta}+o(1)+2 D_{\eta}-2 \kappa F_{\eta}=m+2 D_{\eta}+o(1) .
> $$
>
> Let the chosen cutoffs tend to zero, taking the screening thickness and integer radius in that order for each cutoff. The canonical periodic gradients belong to $\mathcal{A}_{1}$, so their values are also at least $m$. This proves the asserted cubic minimizing sequence. Every use of the box limit preceded removal of the cutoff; no interchange of the two limits has been made. $\square$



## C An alternative rational verification procedure

This appendix proves a conditional alternative to the exact-array interval verification used in Proposition 3.3. If the rational procedure below passes the stronger tables of Section 3, its roundoff allowances leave the exact quadrature arrays within the proposition’s looser bounds. The complete floor-rounded matrix procedure is not executed by the supplied programs; the selected finite certificate uses direct Arb enclosures of the exact arrays.

We use $\epsilon=10^{-80}$ and the decimal brackets $p_{*}, b_{*}$ from (A.1) in Appendix A. We first define the rounding and prove its error bounds. The complete listings then specify each finite loop, keeping all arithmetic not explicitly rounded exact.

## C. 1 Componentwise rounding and its error

For real $x$, let $R(x)=\epsilon\lfloor x / \epsilon\rfloor$. Apply $R$ separately to the real and imaginary components of a complex number and entrywise to a matrix. For complex rational $w$, define

$$
\begin{array}{cccc}
u=R(w / 4096), & d_{0}=1, & d_{j}=R\left(d_{j-1} u / j\right) & (1 \leq j \leq 60), \\
x_{0}=\sum_{j=0}^{60} d_{j}, & x_{j+1}=R\left(x_{j}^{2}\right) & (0 \leq j<12), & e_{*}(w)=x_{12} .
\end{array}
$$

This uses a degree-60 polynomial with 61 terms followed by twelve squarings. Every quantity is rational. In the floor prescription, $\pi, b, \sqrt{3}$ are replaced by $p_{*}, b_{*}, 2 b_{*}$, cosine is evaluated as $\operatorname{Re} e_{*}(i w)$ at the corresponding rational phase $w$, and $B, h$ remain exact.

In addition to the floors internal to $e_{*}$, the prescription rounds the quadrature points and weights, mass entries, and values of $z$ and $\lambda$. It rounds the transformed zeroth moment factor and every higher moment factor after its divided-power update. It also rounds the projected jet entries, the entries of $Y$, every product in the power and partial-sum updates, and both final positive-node coefficient matrices. The extra coordinates and all other operations are exact rational arithmetic; in particular, the products used to form the Bernstein and tail rows incur no further floors. The listings below fix the order of these operations.

A superscript \# denotes the output of this floor prescription. Its error is measured against the corresponding exact quadrature array of Section 3: for example, $S_{\mathcal{F} \mathcal{F}}^{\#}$ is compared with $\widetilde{S}_{\mathcal{F} \mathcal{F}}, S_{\mathcal{F} e}^{\#}$ with $\widetilde{S}_{\mathcal{F} e}$, and $Y^{\#}, X_{i}^{\#}$ with $Y, X_{i}$. The error from quadrature to the exact spectral integrals is a different quantity, already bounded in Lemma 3.1.

Lemma C. 1 (Roundoff bounds for rational verification). The floor prescription below has the following properties.

- 1.  If $|w|<1700$ and $\operatorname{Re} w<7$, then $\left|e_{*}(w)-e^{w}\right|<10^{-68}$. Every exponential argument in the prescription lies in this domain.

- 2.  A computed single-column quadrature moment of order at most 42 , scaled by $y^{a} / a!$ with $|y| \leq 3 / 2$, differs from the exact quadrature moment by less than $10^{-48}$. The initial operatornorm errors in $S_{\mathcal{F} \mathcal{F}}^{\#}, S_{\mathcal{F} e}^{\#}$, and $Y^{\#}$ are less than $10^{-44}$.

- 3.  Suppose that either the exact or the rounded computation satisfies the following envelopes: every pre-update power in the nine steps has norm below 3, each intermediate partial-sum matrix has norm below 34, and every combined pair of corresponding $X_{1}, X_{2}$ columns has norm below 5.6. Then the combined error in a pair of corresponding columns of $X_{1}^{\#}, X_{2}^{\#}$ is less than $10^{-29}$. Every entry of the Bernstein rows $L_{i, d}^{\#}$ differs from the corresponding entry of $L_{i, d}$ in (3.8) by less than $10^{-16}$. Every lower evaluation in (3.11) and every tail expression in (3.12) has error less than $10^{-6}$.

The stagewise envelopes in the last item follow from the stronger power and column tables, whether those tests are established on the exact arrays by intervals or on the rounded arrays by the prescription below.

> [!proof]- Proof
> We control elementary functions first, then a single moment, then the matrix products, and finally the scalar lower evaluations. This order keeps the error due to the coefficient lists separate from the error in the primitive moments.
>
> Exponential approximation. A componentwise floor changes a complex number by less than $2 \epsilon$. For $r=w / 4096$, both $|r|$ and $|u|$ are below .416. If $\delta_{j}$ bounds $\left|d_{j}-r^{j} / j!\right|$, then
>
> $$
> \delta_{0}=0, \quad \delta_{j} \leq \frac{.416}{j} \delta_{j-1}+\frac{2 \epsilon .416^{j-1}}{j!}+2 \epsilon .
> $$
>
> The first term propagates the previous error, the second changes $r$ to $u$, and the last is the new floor. Summing through $j=60$ and adding the exponential tail gives
>
> $$
> \left|x_{0}-e^{w / 4096}\right| \leq \sum_{j=0}^{60} \delta_{j}+\frac{e^{.416} \cdot 416^{61}}{61!}<1.263 \cdot 10^{-78}<4 \cdot 10^{-78} .
> $$
>
> The factorial tail alone is less than $4 \cdot 10^{-107}$. These are finite rational comparisons after using $e^{.416}<e<2719 / 1000$.
>
> At squaring step $j$, the exact value has modulus at most $e^{7 / 2^{12-j}}$. While the accumulated error is below one, its amplification factor is at most $2 e^{7 / 2^{12-j}}+1$. Since $2 e^{a}+1 \leq 3 e^{a}$ for $a \geq 0$, the product of all twelve factors is at most $3^{12} e^{7}$. Including all twelve new floors gives
>
> $$
> \left(4 \cdot 10^{-78}+24 \epsilon\right) 3^{12} e^{7}<2.472 \cdot 10^{-69}<10^{-68} .
> $$
>
> The same bound is below one at every earlier stage, closing the hypothesis used in the amplification estimate.
>
> The arguments used by the prescription have ample room in the stated domain. Density phases have modulus at most $\pi \cdot 168$ before the rational perturbations. The weight cosines have phase modulus less than $2 \pi \cdot 191$. Transformed phases have modulus at most $\pi(44 / 15) 168<1549$ and nonpositive real part by Lemma 2.5. They remain in the left half-plane after substitution: on the real integration interval, $\operatorname{Im} z>.187 / \pi$, whereas the perturbation of $z$ below is less than $10^{-65}$. The only positive real scalar phases are $K \leq 6$ in the support at $m=0$. Every other finite scalar phase is nonpositive with modulus at most 48. Infinite endpoints are evaluated by their limits, not passed to $e_{*}$. Thus every call satisfies $|w|<1700$ and $\operatorname{Re} w<7$.
>
> Primitive masses and moments. The intermediate absolute error allowances are
>
> | quantity                               | absolute error bound   |
> |:---------------------------------------|:-----------------------|
> | $\tau_{j v}$                  | $10^{-67}$  |
> | $o_{v}$                  | $10^{-65} / 384$  |
> | $z(t), \lambda(t)$                  | $10^{-65}$  |
> | one density value                      | $10^{-60}$  |
> | one mass column, summed absolute error | $10^{-59}$  |
> | $F_{0}(t), G_{0}(t)$                  | $10^{-60}$  |
> | $F_{a}(t), G_{a}(t), \quad 0 \leq a \leq 42$                  | $10^{-52}$  |
> | $Q_{n}, D_{n}$                  | $10^{-75}$. |
>
> The comparison values here use the exact quadrature points and the exact constants $\pi, b$. We justify each stage rather than infer it from decimal agreement.
>
> For a weight phase, replacing $\pi$ changes the phase by less than $382 \epsilon$. Add the $10^{-68}$ exponential error, and use $2 \sum_{a=1}^{191}\left(4 a^{2}-1\right)^{-1}<1$. Including the final floor gives the stated bounds for $\tau$ and $o$. On the real line, $|t+i h| \geq h$; the derivative bounds
>
> $$
> \left|z^{\prime}(t)\right| \leq B / h^{2}<9, \quad\left|\partial_{t} \lambda(t)\right|<8, \quad\left|\partial_{b} \lambda(t)\right|<4
> $$
>
> then give the errors for $z$ and $\lambda$. The density phase errors are below $10^{-63}$ because $n \leq 168$. Inserting them in the six-term density formulas, using $\sum_{l>0}\left|P_{l}\right|=10$, gives the density allowance $10^{-60}$. The weighted density errors sum to at most $10^{-60}$ because the six positive quadrature rules have total weight one. Weight errors, density errors, the 2311 componentwise mass floors, and atom coefficient errors together contribute less than $10^{-59}$ to the sum of absolute errors in one mass column.
>
> Each exact mass column has sum of absolute values less than 230. Indeed, the pointwise real-interval density bounds are $2 \pi^{2} \sum_{l>0} t_{l}\left|P_{l}\right|<106$ for a $c_{n}$ column and $20 \pi<63$ for a $d_{n}$ column; the constant column has atomic variation 25. Positivity and total density weight one from (3.2) make 230 a common bound.
>
> The direct zeroth kernel phase error is below $10^{-63}$. The transformed zeroth phase error is below $6 \cdot 10^{-63}$, and multiplication by $|\lambda|<3$ still leaves error below $10^{-60}$. The divided-power arguments $i \pi y t$ and $i \pi y z$ have modulus below 15 and error below $10^{-63}$. To see explicitly how these errors enter a higher moment, write either exact factor as $H_{a}=H_{0} v^{a} / a!$ and its rounded update as $H_{a}^{\#}=R\left(H_{a-1}^{\#} v^{\#} / a\right)$. Here
>
> $$
> \left|H_{0}\right|<3, \quad\left|H_{0}^{\#}-H_{0}\right|<10^{-60}, \quad|v|,\left|v^{\#}\right|<15, \quad\left|v^{\#}-v\right|<10^{-63} .
> $$
>
> Changing the initial value costs at most $e^{15} 10^{-60}$, and changing $v$ costs at most $3 e^{15} 10^{-63}$, by the derivative of $v^{a} / a!$. A floor introduced at step $j$ is multiplied by $\left(v^{\#}\right)^{a-j} j!/ a!$. Since $j!/ a!\leq 1 /(a-j)!$, all the floors together cost at most
>
> $$
> 2 \epsilon \sum_{j=1}^{a} 15^{a-j} \frac{j!}{a!} \leq 2 \epsilon e^{15} .
> $$
>
> Thus for $0 \leq a \leq 42$ the total factor error is bounded by
>
> $$
> \left|H_{a}^{\#}-H_{a}\right|<e^{15}\left(10^{-60}+3 \cdot 10^{-63}+2 \epsilon\right)<10^{-52} .
> $$
>
> The last comparison follows already from $e<3$. Expanding the moment difference against the rounded mass column, whose norm is below $230+10^{-59}$, also retains the product of the two primitive errors. The total is at most
>
> $$
> \left(230+10^{-59}\right) 10^{-52}+3 e^{15} \cdot 10^{-59}<10^{-48} .
> $$
>
> Finally, (2.8) and (A.2) give errors below $10^{-75}$ in $Q_{n}, D_{n}$. Jet projection uses $Q_{n}>1.75,\left|D_{n}\right|<2.12$, and 168 output coordinates. Including its floors, the resulting initial operator errors are less than $10^{-44}$; the same estimate applies to $Y^{\#}$.
>
> Powers and coefficient columns. A floor on a real matrix with 168 rows contributes at most $168 \epsilon<10^{-77}$ in operator norm. Let $e_{r}$ bound the error in $U$ before step $r$, and let $v_{r}$ bound the error in either partial-sum matrix after $r$ steps, with $v_{0}=0$. The assumed stagewise envelopes give $\|U\|<3$ and partial-sum norms below 34. Comparing products and then adding the floor gives
>
> $$
> e_{0}<10^{-44}, \quad e_{r+1} \leq 7 e_{r}+10^{-77}, \quad v_{r+1} \leq 5 v_{r}+34 e_{r}+10^{-77} .
> $$
>
> More precisely, the square error is at most $\left(6+e_{r}\right) e_{r}+10^{-77}$, and the partial-sum coefficient of $v_{r}$ is at most $4+e_{r}$. Induction gives $e_{r}<1$ and validates the displayed recurrence. Its finite rational solution yields
>
> $$
> \max _{0 \leq r \leq 8} e_{r}<5.765 \cdot 10^{-38}<10^{-36}, \quad v_{9}<6.529 \cdot 10^{-36}<10^{-34} .
> $$
>
> If the coarse norms are known for the rounded rather than exact factors, exchange their roles in the product difference. The same two inequalities follow. This is why the argument is not circular and does not require a rounded matrix inverse.
>
> The largest combined column norm of $E_{1}, E_{2}$ is 3.3505. The formulas for $Y$ give $\|Y\|<2$, and the transform bound gives the sharper data estimate $2+\left(4000+2 \cdot 10^{-27}\right) 3.3505<13405$. Its rational perturbation is less than $10^{-43}$. Thus, for every column $j,\left\|\left(g_{1}\right)_{j}\right\|_{1}+\left\|\left(g_{2}\right)_{j}\right\|_{1}<20000$ for both the exact and rounded data. Applying the two sum/difference formulas in (3.6), including the 168 real floors in each of the two final columns, gives the complete bound
>
> $$
> 40000 v_{9}+72 \cdot 10^{-43}+336 \epsilon<2.612 \cdot 10^{-31}<10^{-29} .
> $$
>
> The appended extras are exact. In particular, the term $336 \epsilon$ is part of the column error even though it is negligible numerically.
>
> Bernstein and lower-evaluation errors. A scaled moment against a unit list column has absolute value at most $230 \cdot 3 e^{15}$. Also $|y|^{-\nu} \leq 4$ and $0 \leq \omega_{d r} \leq 1$. The contribution from the coefficient-list error to one Bernstein row entry is therefore at most
>
> $$
> 41 \cdot 4 \cdot 230 \cdot 3 e^{15} \cdot 10^{-29}<3.700 \cdot 10^{-18} .
> $$
>
> For this decomposition the list difference is evaluated with exact moments; the primitive difference is evaluated against the rounded columns. The primitive moments therefore contribute separately.
>
> The relevant combined column norm is below 6, either directly from the rounded cutoffs or from the exact cutoff 5.6 and the column error. Thus their contribution is at most
>
> $$
> 41 \cdot 4 \cdot 6 \cdot 10^{-48}<10^{-44} .
> $$
>
> The sum of these two contributions is below $10^{-16}$, as claimed. This explicitly includes the primitive-moment addition.
>
> For completeness, the subsequent minimizations do not amplify that bound to anything close to $10^{-6}$. The same moment bound with combined column norm 6 shows that each exact Bernstein row entry is below $10^{14}$ in modulus. If its entry error is $\delta=10^{-16}$, then for $x \in\{1 / K, 1 / J\} \subset[0,1]$ the error in $a_{j}+x b_{j}$ is below $2 \delta$. A finite endpoint exponential has error below $10^{-68}$ and modulus at most one; the infinite-endpoint values are exact. Each product in (3.7) consequently has error below $2 \delta+\left(2 \cdot 10^{14}+2 \delta\right) 10^{-68}$. There are four such products and one unmultiplied term. A minimum is nonexpansive in the maximum norm, so the total row lower-evaluation error is less than $2 \cdot 10^{-15}$.
>
> Only the target supports at $m=0$ and $m=3$ use a rounded exponential. At $m=0,|K y| \leq 3$, $1 / K<1$, and $\sum_{r=0}^{40} 3^{r} / r!<e^{3}<27$, so their total weighted error is below $27 \cdot 10^{-68}$. At $m=3$, $J / 2 \leq 3$ gives error below $3 \cdot 10^{-68}$. The $m=1$ support is rational and exact. These additions still leave a bound far below $10^{-6}$.
>
> For a tail row from $X_{i}$, the entry error is below $10^{-29}$ and its entry modulus is below 6. The same is true for the row obtained by summing the low $d_{n}$ rows, because the combined column norm controls that sum. The preceding five-term argument gives lower-evaluation error below $2 \cdot 10^{-28}$ for each such row. Taking $\min (0, \cdot)$ does not increase it. In (3.12) there are one constant row, one summed row, and two rows for each of 46 low nodes, hence 94 terms. Their nonnegative reciprocal factors are at most one since $s_{0}-n \geq 1.5$. The tail error is therefore below $94\left(2 \cdot 10^{-28}\right)<2 \cdot 10^{-26}$, in particular below $10^{-6}$. $\square$



## C. 2 The complete floor-rounded finite prescription

We now specify the alternative rational computation. Every loop has a finite inclusive range. The five shell and two list indices are one-based; quadrature and derivative indices start at zero as indicated. Products are ordinary matrix or row products, without conjugation. An operation not marked $R$ is exact rational arithmetic. The imaginary unit is i; a list subscript never denotes that unit. The symbols $P_{l}, Q_{n}, D_{n}$ mean the formulas in (2.6) and (2.8) after the rational substitutions above.

The input order is all $c_{n}$ for increasing $n \in \mathcal{F}$, then all $d_{n}$, then $c_{0}, d_{0}, C$. The 2311 mass rows are the $6 \cdot 384$ quadrature points in lexicographic order followed by the seven atoms.

Listing 1: Floor-rounded verification: masses and moment factors ```
eps = 1/10^80
R(x) = eps * floor(x/eps) # separately on complex components
# pstar,bStar are the two printed 80-digit decimal rationals.
# e_star uses the degree-60 Taylor polynomial and 12 squarings above.
F_nodes = [n for n=1..168 if n mod 12 in {0,1,3,4,7,9}]
t_l = l/6 for l=0..6
for v=0..383:
    a0 = (v+1/2)/384
    o[v] = R((1-2*sum(Re(e_star(2*d*i*pstar*a0))/(4*d*d-1)
            for d=1..191))/384)
    for j=1..6:
        tau[j,v] = R((2*j-1+Re(e_star(i*pstar*a0)))/12)
```

```
W = zero complex matrix with 2311 rows and 171 columns
for j=1..6:
    for v=0..383:
        t = tau[j,v]
        for n in F_nodes followed by [0]:
            for l=j..6:
                A[l] = (o[v]/6)*2*pstar*e_star(-i*pstar*t*n)
                        *P[l]*e_star(i*pstar*t_l*n)
            W[(j,v),c(n)] = R(-pstar*sum((t_l-t)*A[l] for l=j..6))
            W[(j,v),d(n)] = R(i*sum(A[l] for l=j..6))
for j=0..6:
        W[atom(j),C] = R((1 if j==0 else 2)*P[j])
function factors(m,y,end_degree):
        points = all tau[j,v], followed by t_0,...,t_6
        for each point t:
                z[t] = R(-B/(t+i*h)-i*h)
                lam[t] = R(i/(bStar*(t+i*h)))
                F[0,t] = e_star(i*pstar*t*m)
                G[0,t] = R(lam[t]*e_star(i*pstar*z[t]*m))
                for a=1..end_degree:
                    F[a,t] = R(F[a-1,t]*i*pstar*t*y/a)
                    G[a,t] = R(G[a-1,t]*i*pstar*z[t]*y/a)
        return F,G
```

These moments are scaled by $y^{a} / a!$, which explains the division by $y^{\nu}$ in the later half-gap rows. The floor convention can itself be implemented with integers. Put $S=10^{80}$. For $w=w_{r}+i w_{i}$, initialize $u_{r}=\left\lfloor S w_{r} / 4096\right\rfloor$ and $u_{i}=\left\lfloor S w_{i} / 4096\right\rfloor$. Represent a rounded complex number by the two integers obtained after multiplication by $S$. The Taylor update is

$$
\left(d_{r}, d_{i}\right) \longmapsto\left(\left\lfloor\frac{d_{r} u_{r}-d_{i} u_{i}}{S j}\right\rfloor,\left\lfloor\frac{d_{r} u_{i}+d_{i} u_{r}}{S j}\right\rfloor\right),
$$

with both right sides evaluated before replacement. The squaring update is

$$
\left(x_{r}, x_{i}\right) \longmapsto\left(\left\lfloor\frac{x_{r}^{2}-x_{i}^{2}}{S}\right\rfloor,\left\lfloor\frac{2 x_{r} x_{i}}{S}\right\rfloor\right) .
$$

Every floor is toward negative infinity, including for negative numerators. These formulas are exactly (C.1).

Listing 2: Floor-rounded verification: projected matrices and columns ```
Ssharp = zero matrix with 168 rows and 171 columns
Ysharp = zero matrix with 168 rows and 10 columns
for m in F_nodes:
    F,G = factors(m,1,1)
    a = Re(G[0,:] * W)
    d = Re(G[1,:] * W)
    Ssharp[c(m),:] = R(-a/Q_m)
    Ssharp[d(m),:] = R((D_m*a-d)/Q_m)
for j=1..5:
    n = [1,3,4,7,9][j]
    Ysharp[d(n),j] = R(-1/Q_n)
    Ysharp[c(n),j+5] = R(1/Q_n)
    Ysharp[d(n),j+5] = R(-D_n/Q_n)
```

```
E = zero matrix with 6 rows and 10 columns
E[:,1] = [.567,.250,-.0074,0,-.209,.0096]
E[:,6] = [-.976,.408,.0115,1,.938,-.017]
E1 = first three rows of E
E2 = last three rows of E
U = positive-coordinate columns of Ssharp
vp = identity matrix of size 168
vm = identity matrix of size 168
for r=0..8:
    vp = vp + R(vp*U)
    vm = vm + R((-1 if r==0 else 1)*vm*U)
    record the maximum absolute column sums of U,vp,vm
    if r<8: U = R(U*U)
# Compare every recorded value with the power table, row r.
Se = last three columns of Ssharp
g1 = Ysharp + Se*E2
g2 = Se*E1
X[1] = stack(R((vp*(g1+g2)+vm*(g1-g2))/2), E1)
X[2] = stack(R((vp*(g1+g2)-vm*(g1-g2))/2), E2)
# Test every individual and same-column combined absolute column sum
# against the corresponding bound in the column table.
```

The product identities in the proof of Proposition 3.3 give the prescribed 512-term series. At each stage, the entries of vp and vm are integer multiples of $\epsilon$. Hence $V+R(V U)=R(V(I+U))$, with the analogous identity for the initial minus sign. The listing and the rounded product update used in (C.4) are therefore the same operation.

Listing 3: Floor-rounded verification: every half-gap and tail inequality ```
nodes5 = [1,3,4,7,9]
endpoints = [2.36,2.65,3.2,4,6,infinity]
sigma = [-1,1]
function low(row,K,J):
    exK = [e_star(-K*(n-1)) for n in nodes5]
    exJ = ([e_star(-J*(n-1)) for n in nodes5]
            if J<infinity else [1,0,0,0,0])
    answers = []
    for x in [1/K, (1/J if J<infinity else 0)]:
        v = row[1..5] + x*row[6..10]
        answers.append(v[1] + sum(min(v[a]*exK[a],v[a]*exJ[a])
                for a=2..5))
    return min(answers)
low_nodes = [0] followed by all n in F_nodes with n<=88
for m in low_nodes:
    # Successor and predecessor are in {0} union the positive nodes.
    ys = [(successor(m)-m)/2]
    if m>0: append (predecessor(m)-m)/2 to ys
    for y in ys:
        nu = (0 if m==0 else 2)
        F,G = factors(m,y,40+nu)
        for fn=1..2:
            for a=0..40:
                l[a] = sigma[fn]/y^nu * Re(
                    F[a+nu,:]*(W*X[fn])
                    +G[a+nu,:]*(W*X[3-fn]))
            for consecutive K,J in endpoints:
```

```
            tc = zero row of length 41
            if m==0:
                tc[r] = e_star(K)/K * (-K*y)^r/r! for r=0..40
            if m==1:
                tc[r] = K*(-K*y)^r/(r+2)! for r=0..40
            if m==3 and J<infinity:
                tc[0] = (J/2)*e_star(-13*J/6)
            for d=0..40:
                lsum = zero row of length 10
                tsum = 0
                w = 1
                for r=0..d:
                    lsum = lsum + w*l[r]
                    if fn==1: tsum = tsum + w*tc[r]
                    if r<d: w = w*(d-r)/(40-r)
                value = low(lsum,K,J) + tsum
                # Strictly compare with the m-group and K row
                # of the half-gap table, for every value.
s0 = 89.5
for consecutive K,J in endpoints:
    for fn=1..2:
        signedX = sigma[fn]*X[fn]
        neg(row) = min(0,low(row,K,J))
        value = low(signedX[C,:],K,J)
        value += neg(sum(signedX[d(n),:] for n in low_nodes))/s0
        for n in low_nodes:
            value += neg(signedX[c(n),:])/(s0-n)^2
            value += n*neg(signedX[d(n),:])/(s0*(s0-n))
        # Strictly compare with the tail column for this K row.
```

The three references to tables in these listings mean, respectively, Tables 1, 2, and 3. Every comparison is strict and rational. There are 37310 half-gap comparisons and ten tail comparisons; a reported extremum is not a substitute for testing each index.

If the floor computation passes all these tests, the roundoff lemma transfers them to the looser exact-array bounds in Proposition 3.3. For example, .00116-10 ${ }^{-6}>.001$ and . $0022-10^{-6}>.0021$. The column cutoffs 2.20, 5.40 remain below 2.3,5.6 after the column error, and the power errors are much smaller than the gaps from . 0031 to . 004 and from 32.12 + 1.85 to 36.

## References

- [1] Serge Bernstein. Sur les fonctions absolument monotones. Acta Mathematica, 52:1-66, 1929.

- [2] Emanuel Carneiro, Friedrich Littmann, and Jeffrey D. Vaaler. Gaussian subordination for the Beurling-Selberg extremal problem. Transactions of the American Mathematical Society, 365(7):3493-3534, 2013.

- [3] J. W. S. Cassels. On a problem of Rankin about the Epstein zeta-function. Proceedings of the Glasgow Mathematical Association, 4(2):73-80, 1959. The 1963 corrigendum acknowledges a gap; see the 1964 repairs by Ennola and Diananda.

- [4] J. W. S. Cassels. Corrigendum. Proceedings of the Glasgow Mathematical Association, 6(2):116, 1963. Corrigendum to "On a problem of Rankin about the Epstein zeta-function".

- [5] Henry Cohn and Matthew de Courcy-Ireland. The Gaussian core model in high dimensions. Duke Mathematical Journal, 167(13):2417-2455, 2018.

<!-- -->

- [6] Henry Cohn and Noam Elkies. New upper bounds on sphere packings I. Annals of Mathematics, 157(2):689-714, 2003.

- [7] Henry Cohn and Abhinav Kumar. Universally optimal distribution of points on spheres. Journal of the American Mathematical Society, 20(1):99-148, 2007.

- [8] Henry Cohn, Abhinav Kumar, Stephen D. Miller, Danylo Radchenko, and Maryna Viazovska. Universal optimality of the $E_{8}$ and Leech lattices and interpolation formulas. Annals of Mathematics, 196(3):983-1082, 2022.

- [9] Henry Cohn and Stephen D. Miller. Some properties of optimal functions for sphere packing in dimensions 8 and 24, 2016. arXiv:1603.04759v1, Section 6.

- [10] Henry Cohn and Yufei Zhao. Sphere packing bounds via spherical codes. Duke Mathematical Journal, 163(10):1965-2002, 2014.

- [11] P. H. Diananda. Notes on two lemmas concerning the Epstein zeta-function. Proceedings of the Glasgow Mathematical Association, 6(4):202-204, 1964.

- [12] Veikko Ennola. A lemma about the Epstein zeta-function. Proceedings of the Glasgow Mathematical Association, 6(4):198-201, 1964.

- [13] Eugene B. Fabes, Carlos E. Kenig, and Raul P. Serapioni. The local regularity of solutions of degenerate elliptic equations. Communications in Partial Differential Equations, 7(1):77-116, 1982.

- [14] Markus Faulhuber, Irina Shafkulovska, and Ilia Zlotnikov. A note on energy minimization in dimension 2. Proceedings of the American Mathematical Society, Series B, 11:664-679, 2024.

- [15] Douglas P. Hardin and Nathaniel J. Tenpas. Universally optimal periodic configurations in the plane. Discrete Analysis, 2025. Paper No. 26, 63 pp.

- [16] Felix Hausdorff. Summationsmethoden und Momentfolgen. I. Mathematische Zeitschrift, 9:74-109, 1921.

- [17] Fredrik Johansson. Arb: Efficient Arbitrary-Precision Midpoint-Radius Interval Arithmetic. IEEE Transactions on Computers, 66(8):1281-1292, 2017.

- [18] Asbjørn Bækgaard Lauritsen. Floating Wigner crystal and periodic jellium configurations. Journal of Mathematical Physics, 62(8):083305, 2021. Section II and Theorem II. 1 in the published version, pages 083305-2-083305-3.

- [19] Thomas Leblé. The hexagonal lattice is universally locally optimal, 2025. Version 1, submitted November 5, 2025.

- [20] Mathieu Lewin, Elliott H. Lieb, and Robert Seiringer. Floating Wigner crystal with no boundary charge fluctuations. Physical Review B, 100:035127, 2019. Numbered references use arXiv:1905.09138v3 (23 July 2019).

- [21] Elon Lindenstrauss. Pointwise theorems for amenable groups. Electronic Research Announcements of the American Mathematical Society, 5(12):82-90, 1999. Section 1.

- [22] Hugh L. Montgomery. Minimal theta functions. Glasgow Mathematical Journal, 30(1):75-85, 1988.

- [23] OpenAI. A sharp Fourier certificate for planar circle packing. OpenAI Math Release preprint OAI:A-sharp-Fourier-certificate-for-planar-circle-packing-September-23-2026, 2026.

- [24] OpenAI. An atomic certificate for triangular-lattice universal optimality. OpenAI Math Release preprint OAI:An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026, 2026.

<!-- -->

- [25] OpenAI. Triangular minimality for planar Coulomb renormalized energy. OpenAI Math Release preprint OAI:Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026, 2026.

- [26] Mircea Petrache and Sylvia Serfaty. Next order asymptotics and renormalized energy for Riesz interactions. Journal of the Institute of Mathematics of Jussieu, 16(3):501-569, 2017. Numbered references use arXiv:1409.7534v1 (26 September 2014).

- [27] Mircea Petrache and Sylvia Serfaty. Crystallization for Coulomb and Riesz interactions as a consequence of the Cohn-Kumar conjecture. Proceedings of the American Mathematical Society, 148:3047-3057, 2020. Numbered references in this paper use arXiv:1908.09714v3.

- [28] Danylo Radchenko and Maryna Viazovska. Fourier interpolation on the real line. Publications Mathématiques de l’IHÉS, 129:51-81, 2019.

- [29] R. A. Rankin. A minimum problem for the Epstein zeta-function. Proceedings of the Glasgow Mathematical Association, 1(4):149-158, 1953.

- [30] Naser Talebizadeh Sardari. Higher Fourier interpolation on the plane, 2021. Version 2, May 4, 2021.

- [31] Jihad Titi and Jürgen Garloff. Matrix methods for the tensorial Bernstein form. Applied Mathematics and Computation, 346:254-271, 2019.

- [32] Jörg Waldvogel. Fast Construction of the Fejér and Clenshaw-Curtis Quadrature Rules. BIT Numerical Mathematics, 46(1):195-202, 2006.

- [33] D. V. Widder. Necessary and sufficient conditions for the representation of a function as a Laplace integral. Transactions of the American Mathematical Society, 33(4):851-892, 1931.
