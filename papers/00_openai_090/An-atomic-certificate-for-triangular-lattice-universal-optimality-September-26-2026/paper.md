---
title: "An atomic certificate for triangular-lattice universal optimality"
author: OpenAI
date: September 26, 2026
---

*OpenAI · September 26, 2026*

> [!abstract] Abstract
> We prove that the density-one triangular lattice minimizes the lower energy per particle for every nonnegative completely monotone function of squared distance, among all locally finite planar configurations of centered disk density one. The comparison includes infinite energies. The proof constructs sharp Gaussian Fourier minorants using an atomic interpolation certificate.

## 中文导读

**这篇手稿要比较什么？** 固定平面点密度为一。给定作用势 $g(|x-y|^2)$，作者比较大圆盘内每个粒子的平均相互作用能，再取下极限。定理 1.1 断言，对每个非负完全单调的 $g$，三角格子都达到这个下界。竞争点集可以没有周期。

**第一次读，先抓住三个位置。**

1. **§1，定理 1.2**。先把势固定为高斯 $k_\alpha(x)=e^{-\pi\alpha |x|^2}$。在实空间找一个下界 $f_\alpha\leq k_\alpha$，在频率空间要求 $\widehat f_\alpha\geq0$。留意后面两条等号条件分别落在哪个格子上。
2. **§2.1–2.2，引理 2.2 与命题 2.3**。对一般点集，命题 2.3 从零频附近保留下来的 Fourier 质量推出下界 $\widehat f_\alpha(0)-f_\alpha(0)$。对三角格子，实空间在每个非零格点上有 $f_\alpha=k_\alpha$，频率空间在每个非零对偶格点上有 $\widehat f_\alpha=0$。把两条条件代入 Poisson 求和，就能看出同一个下界为何恰好取到。
3. **§2.3–2.4**。跟着正测度的高斯混合，从单个高斯势回到一般完全单调势。注意取下极限的步骤，以及作者怎样处理 $g$ 在零点附近无界的情形。

读完前两节，再看证书怎样构造：§3 设置插值问题，§4 给出有限原子证书，§5 加入无限校正，§6 控制插值节点之间的符号。附录 A 给出有限证书的精确计算方法。

[对照原版 PDF](source.pdf)

## 1 Introduction · 引言与主定理

Universal optimality asks for one configuration that minimizes energy for an entire family of repulsive interactions. For the triangular lattice, the difficulty is not only to compare different lattices. A competing planar set may have no periods, arbitrarily close pairs, and arbitrarily large counts in small translated disks. We begin by isolating a Fourier comparison that uses only the asymptotic number of points in centered disks, and then construct functions that make this comparison sharp.

Put $b=\sqrt{3} / 2$ and let

$$
A=b^{-1 / 2}\{m(1,0)+n(1 / 2, b): m, n \in \mathbb{Z}\}
$$

be the triangular lattice of covolume one. Write $B_{R}$ for the closed disk of radius $R$ centered at the origin. A locally finite set $\mathcal{C} \subset \mathbb{R}^{2}$ has centered disk density one if $N_{R} /\left(\pi R^{2}\right) \rightarrow 1$, where $N_{R}=\#\left(\mathcal{C} \cap B_{R}\right)$. A smooth function $g:(0, \infty) \rightarrow[0, \infty)$ is completely monotone if

$$
(-1)^{j} g^{(j)}(t) \geq 0 \quad(j=0,1,2, \ldots, t>0) .
$$

For such a function, define its lower energy per particle by

$$
E_{g}(\mathcal{C})=\liminf _{R \rightarrow \infty} \frac{1}{N_{R}} \sum_{\substack{x, y \in \mathcal{C} \cap B_{R} \\ x \neq y}} g\left(|x-y|^{2}\right) .
$$

The sum counts ordered pairs. Density one makes $N_{R}>0$ for all sufficiently large $R$. Each finite-disk sum is finite, although the lower energy and the lattice series below may be infinite.

**Theorem 1.1** (Universal energy minimum). For every smooth nonnegative completely monotone function $g$ on $(0, \infty)$ and every locally finite planar set $\mathcal{C}$ of centered disk density one,

$$
E_{g}(\mathcal{C}) \geq \sum_{a \in A \backslash\{0\}} g\left(|a|^{2}\right)=E_{g}(A) .
$$

The comparison and the equality are in the extended nonnegative reals.

For example, the theorem applies to $g(t)=t^{-p}$ for every $p>0$, including the parameters for which the lattice series diverges. A singularity of $g$ at zero causes no ambiguity in a finite sum, because only distinct points occur. The conclusion identifies the minimum; it does not classify the minimizing configurations.

Our Fourier convention is

$$
\widehat{f}(\xi)=\int_{\mathbb{R}^{2}} f(x) e^{-2 \pi i x \cdot \xi} d x,
$$

and the dual lattice is $A^{*}=\left\{\xi \in \mathbb{R}^{2}: \xi \cdot a \in \mathbb{Z}\right.$ for every $\left.a \in A\right\}$. Write $k_{\alpha}(x)=e^{-\pi \alpha|x|^{2}}$ for $\alpha>0$. The analytic statement that supplies the energy comparison concerns each Gaussian separately.

**Theorem 1.2** (Sharp Gaussian minorants). For every $\alpha>0$ there is a real radial Schwartz function $f_{\alpha}: \mathbb{R}^{2} \rightarrow \mathbb{R}$ such that

$$
f_{\alpha}(x) \leq k_{\alpha}(x), \quad \widehat{f}_{\alpha}(\xi) \geq 0 \quad\left(x, \xi \in \mathbb{R}^{2}\right),
$$

and

$$
f_{\alpha}(a)=k_{\alpha}(a) \quad(a \in A \backslash\{0\}), \quad \widehat{f}_{\alpha}(w)=0 \quad\left(w \in A^{*} \backslash\{0\}\right) .
$$

For $\alpha \geq 1$, the construction uses two finite 20-by-20 interpolation blocks and an absolutely summable infinite correction.

The two theorems have different content. The functions $f_{\alpha}$ give sharp analytic certificates for individual Gaussians. Positive mixtures of the resulting energy inequalities, rather than mixtures of the auxiliary functions, give Theorem 1.1. Taking the $\alpha \geq 1$ construction as input, Section 2 proves the reciprocal-parameter extension and the complete energy deduction. The later construction and sign sections establish that input within this paper, thereby completing both theorems.

### 1.1 Historical context

Classical work on the lattice-restricted problem proceeds through the binary Epstein zeta function. Rankin and Cassels studied its minimization, with corrections and refinements by Ennola and Diananda [20, 3, 4, 12, 10]. This line of work establishes the triangular minimum for convergent inverse-power lattice sums. Montgomery's theta theorem gives the Gaussian minimum among planar lattices of fixed covolume for every positive parameter [16, Theorem 1]. These lattice results do not by themselves compare the triangular lattice with a nonperiodic set.

The Fourier bounds of Cohn and Elkies for sphere packing [6] provided a framework in which pointwise inequalities for a function and its transform control a geometric optimization problem. Cohn and Kumar developed the corresponding energy bounds and formulated the Euclidean universal-optimality program [7, Proposition 9.3 and Conjecture 9.4]. In dimensions eight and twenty-four, Cohn, Kumar, Miller, Radchenko, and Viazovska proved the $E_{8}$ and Leech lattice cases using sharp Gaussian auxiliaries and simultaneous Fourier interpolation formulas [8, Theorems 1.4, 1.7, and 1.9].

Other planar comparisons retain restrictions on the competitors or the allowed perturbations. Faulhuber, Shafkulovska, and Zlotnikov compare the triangular lattice with the honeycomb and further periodic classes [13, Theorems 1.1-1.2 and Corollary 1.3]. Hardin and Tenpas treat four-point and six-point configurations on a fixed triangular torus and a fixed rectangular torus, respectively, with the extension from periodized Gaussians to completely monotone interactions subject to their rapid-decay hypothesis [14, Theorem 1]. For interactions of finite triangular-lattice energy, Leblé proves local optimality under sufficiently small bounded displacements, including nonperiodic displacements, with the allowed size depending on the interaction [15, Theorems 1-2 and Remark 1.1]. Theorem 1.1 imposes no assumption that the competitor is a bounded perturbation of a lattice.

A separate companion develops a modulo-12 interpolation construction for the same energy endpoint [18]. Its finite part uses 168 positive-node coordinates in each block, frequency quadrature, and Gaussian-parameter intervals [18, Section 3, especially Proposition 3.3]. The construction here uses modulo-36 nodes and twenty positive-node coordinates in each block. The undamped finite columns are trigonometric polynomials in squared radius, so their spectral measures are finite sums of atoms, and one containing polytope controls the Gaussian data. The auxiliary statements of the two methods are not identical, even though their energy consequences agree. The smaller finite system does not enlarge the competitor class, and it does not eliminate the infinite correction or the estimates between nodes.

The interpolation mechanism has several precedents. Cardinal formulas built from squared sine or cosine factors and value-and-derivative data occur in Cohn and Kumar's one-dimensional energy bound [7, Proposition 9.6] and in the Gaussian extremal approximations of Carneiro, Littmann, and Vaaler [2, formulas (1.2)-(1.3)]. Radchenko and Viazovska developed simultaneous interpolation of an even real Schwartz function and its Fourier transform on the line [19, Theorem 1]. Sardari's planar construction uses periodic supersets of triangular quadratic-form values and shows that the values and first radial derivatives of a function and its Fourier transform at the triangular shells do not determine the function uniquely in the full radial Schwartz class [21, Section 6.1 and Theorem 1.7]. The uniqueness established below is only for the specified summable coefficient problem. The sharp packing companion develops Gaussian cardinal functions, Fourier kernels, finite-block and infinite-tail inversion, and Bernstein sign certification that we adapt here [17, Sections 2-4]. All parameter-dependent identities and estimates required for the present Gaussian functions are proved in this paper.

For the transfer to general configurations, Cohn and de Courcy-Ireland broaden the competitor class beyond periodic configurations to the present density-based class, using a real continuous, positive-definite, integrable auxiliary satisfying their minorant condition [5, Proposition 2.2]; see also [8, Proposition 1.6]. We prove the Schwartz case needed here locally, using a Fourier cutoff near zero. The reciprocal-parameter construction is the Gaussian instance of the unnumbered duality calculation immediately following Conjecture 6.1 in [9, Section 6]. We also prove locally the Bernstein-Widder positive Laplace representation used to mix the Gaussian kernels [1, 23]. Cohn-Kumar Conjecture 9.4 asks in addition for an auxiliary satisfying their Proposition 9.3 and proving sharpness for each sufficiently decaying completely monotone potential; it does not require that auxiliary to be Schwartz. Mixing the Gaussian energy inequalities does not by itself construct such an auxiliary for a general potential; the results here are the universal energy comparison and the sharp Gaussian functions.

### 1.2 Proof overview

Section 2 first explains why the Gaussian functions have exactly the properties needed for energy. For $\mathcal{C}_{R}=\mathcal{C} \cap B_{R}$, define $M_{R}(\xi)=\sum_{x \in \mathcal{C}_{R}} e^{2 \pi i x \cdot \xi}$. Fourier inversion gives the finite identity

$$
\sum_{x, y \in \mathcal{C}_{R}} f_{\alpha}(x-y)=\int_{\mathbb{R}^{2}} \widehat{f}_{\alpha}(\xi)\left|M_{R}(\xi)\right|^{2} d \xi
$$

A smooth cutoff of the disk and the density assumption show that, for every fixed $\varepsilon>0$,

$$
\liminf _{R \rightarrow \infty} \frac{1}{N_{R}} \int_{|\xi| \leq \varepsilon}\left|M_{R}(\xi)\right|^{2} d \xi \geq 1
$$

Nonnegativity and continuity of $\widehat{f}_{\alpha}$ therefore give the off-diagonal lower bound $\widehat{f}_{\alpha}(0)-f_{\alpha}(0)$, after removing the $N_{R}$ diagonal terms. This step uses no count in a translated smaller disk.

The contact conditions identify that lower bound. The dual lattice is a quarter turn of $A$, and Poisson summation with unit covolume gives

$$
\widehat{f}_{\alpha}(0)-f_{\alpha}(0)=\sum_{a \in A \backslash\{0\}} k_{\alpha}(a) .
$$

The same duality turns a minorant for $k_{1 / \alpha}$ into one for $k_{\alpha}$ when $0<\alpha<1$, so only the construction for $\alpha \geq 1$ remains. Finally a positive Laplace representation expresses $g$ as a mixture of Gaussian kernels. Fatou's lemma is applied to their nonnegative energy sums along an arbitrary sequence of radii; this permits both an atom at the constant kernel and infinite total representing mass. These arguments prove the energy theorem from the later local construction, without requiring a sharp auxiliary for the mixed potential.

For $\alpha \geq 1$, Section 3 works in the scalar coordinate $s=b|x|^{2}$. The interpolation nodes are the positive integers whose residues modulo 36 are represented by $m^{2}+m n+n^{2}$ for integers $m, n$; they contain every coordinate $b|a|^{2}$ for $a \in A \backslash\{0\}$ and may include additional nodes. A product of squared sine factors, one for each residue, has a double zero at every node. Multiplying it by suitable double- and simple-pole factors produces columns that prescribe a value and a derivative. Periodic pole columns handle ten positive nodes, together with fixed data at zero; rational columns with one pole location handle the remaining positive nodes.

The periodic columns use stronger Gaussian damping. Before damping they are trigonometric polynomials, so their spectral measures consist of finitely many atoms. They also contribute value-and-derivative data at later nodes in their residue classes modulo 36; the stronger damping makes these repeated contributions summably small. The rational columns have absolutely continuous spectral measures with total variation bounded uniformly in their node. These representations prove that arbitrary absolutely summable tail coefficients give radial Schwartz functions, with all needed differentiations justified. Two real input functions $U_{1}, U_{2}$ are formed from the damped columns, together with opposite fixed multiples of the damped sine product. Define

$$
F_{1}=U_{1}+\widehat{U}_{2}, \quad F_{2}=U_{2}+\widehat{U}_{1} .
$$

Fourier inversion and radiality give $\widehat{F}_{1}=F_{2}$.
Section 4 constructs a finite approximation to the simultaneous value-and-slope equations. There are twenty unknown coordinates on each side; taking sums and differences separates the forty coupled coordinates into two blocks of order twenty. A single containing polytope encloses the Gaussian data. Outward-rational interval arithmetic certifies the fixed inverse bounds and coefficient bounds on that polytope. For the polynomial inequalities, every Bernstein coefficient is bounded on the whole polytope, with no mesh of parameter or spatial values. Appendix A gives the exact evaluation recipes and proves that their interval arithmetic encloses the required quantities.

Section 5 then proves uniform bounds for the maps between the finite lists and the full unweighted $\ell^{1}$ tail space. These analytic bounds include the repeated jets of the periodic columns. Together with the finite inverse bounds, they permit a Schur elimination and a Neumann series on the full tail space. The resulting functions satisfy the interpolation equations exactly at every node, including those beyond the finite block. The same argument bounds their difference from the finite approximation. Thus finite arithmetic supplies quantitative inputs, while the full-space argument supplies the exact infinite interpolation.

Section 6 proves the remaining pointwise inequalities on the entire half-line. Near a node, subtract the exact value and linear term before dividing by the squared displacement. The finite polynomial tests, correction bounds, and Gaussian comparison then control the exact functions on whole half-cells; a separate cubic argument handles the first right half-cell. Farther out, signed
sine-product terms dominate the remaining curvature on every gap. Positive normalization gives the $\alpha \geq 1$ minorant and closes the input to the energy reduction.

## 2 Energy from Gaussian minorants · 从高斯下界到能量比较

We first isolate what the Gaussian construction must accomplish. Assuming the half-range statement (1) below, this section extends it to every positive Gaussian parameter and derives Theorem 1.1. Sections 3-6 will then establish the assumed statement. This order separates the configuration-level argument from the interpolation certificate.

The competitor needs only a centered disk density; no estimate on the number of points in a smaller translated disk will be used. The corresponding density-only linear programming statement is [5, Definition 1.1 and Proposition 2.2]. We give the needed Schwartz-function case by concentrating a Fourier test near zero.

For every $\alpha \geq 1$, the construction will supply a real radial Schwartz function $f_{\alpha}$ such that

$$
\begin{gathered}
f_{\alpha} \leq k_{\alpha}, \quad \widehat{f}_{\alpha} \geq 0, \\
f_{\alpha}(a)=k_{\alpha}(a) \quad(a \in A \backslash\{0\}), \quad \widehat{f}_{\alpha}(w)=0 \quad\left(w \in A^{*} \backslash\{0\}\right) .
\end{gathered}
$$

We first extend this statement to all positive Gaussian parameters and identify the exact lower bound it supplies.

### 2.1 Duality and the lattice normalization

The following lattice calculation is independent of the input (1). Let $M$ have columns $b^{-1 / 2}(1,0)$ and $b^{-1 / 2}(1 / 2, b)$, so that $A=M \mathbb{Z}^{2}$ and $\operatorname{det} M=1$. If $J=\left(\begin{array}{cc}0 & -1 \\ 1 & 0\end{array}\right)$, the two-dimensional identity $M^{-\top}=J M J^{-1}$ gives

$$
A^{*}=M^{-\top} \mathbb{Z}^{2}=J A,
$$

because $J^{-1} \mathbb{Z}^{2}=\mathbb{Z}^{2}$. Thus $A$ and $A^{*}$ have identical sets of radii, and the covolume in Poisson summation is exactly one.

**Lemma 2.1** (Reciprocal Gaussian parameters). If (1) holds for every $\alpha \geq 1$, it holds for every $\alpha>0$. For each of these functions,

$$
\widehat{f}_{\alpha}(0)-f_{\alpha}(0)=\sum_{a \in A \backslash\{0\}} e^{-\pi \alpha|a|^{2}} .
$$

*Proof.* The Fourier complement follows the unnumbered duality calculation after Conjecture 6.1 in [9, Section 6, p. 19]. For $0<\alpha<1$, set $\beta=1 / \alpha$ and define

$$
f_{\alpha}=k_{\alpha}-\alpha^{-1} \widehat{f}_{\beta} .
$$

The planar Gaussian transform is $\widehat{k}_{\alpha}=\alpha^{-1} k_{1 / \alpha}$; the real case of the Gaussian integral proved in (17) gives this formula in our Fourier convention. Fourier inversion reflects the argument, and $f_{\beta}$ is even; hence

$$
k_{\alpha}-f_{\alpha}=\alpha^{-1} \widehat{f}_{\beta} \geq 0, \quad \widehat{f}_{\alpha}=\alpha^{-1}\left(k_{\beta}-f_{\beta}\right) \geq 0 .
$$

Both functions remain real radial Schwartz functions. Radiality and $A^{*}=J A$ imply $\widehat{f}_{\beta}(a)=0$ for $a \in A \backslash\{0\}$ and $f_{\beta}(w)=k_{\beta}(w)$ for $w \in A^{*} \backslash\{0\}$. These are exactly the two equalities required for $f_{\alpha}$.

For completeness, periodize $f_{\alpha}$ over $A$. Schwartz decay makes $\sum_{a \in A} f_{\alpha}(x+a)$ converge uniformly on compact sets with every derivative. Its Fourier coefficient at $w \in A^{*}$, obtained by integration over a unit-area fundamental cell, is $\widehat{f}_{\alpha}(w)$. These coefficients are absolutely summable, again by Schwartz decay. Evaluation of the Fourier series at zero gives

$$
\sum_{a \in A} f_{\alpha}(a)=\sum_{w \in A^{*}} \widehat{f}_{\alpha}(w) .
$$

Substitute the two interpolation conditions in (1) and isolate the terms at zero to obtain (2). $\square$

> [!note]- Remark (self-contained proof of Lemma 2.1)
> The citation of [9] above is attribution only. The proof below uses neither [9] nor the later formula (17).
>
> The only standard facts used are these:
>
> - (S1) The Fourier transform maps Schwartz functions to Schwartz functions, and $\widehat{\widehat f}(x)=f(-x)$.
> - (S2) A continuous function on $\mathbb{T}^2=\mathbb{R}^2/\mathbb{Z}^2$ whose Fourier coefficients all vanish is identically zero. (Trigonometric polynomials are dense in $C(\mathbb{T}^2)$ by Stone–Weierstrass, so $\int|h|^2=0$.)
>
> **Step 1 ($A^*=JA$).** We have $\xi\cdot Mn\in\mathbb{Z}$ for all $n\in\mathbb{Z}^2$ if and only if $M^{\top}\xi\in\mathbb{Z}^2$, so $A^*=M^{-\top}\mathbb{Z}^2$. Write $M=\left(\begin{array}{cc}p&q\\r&s\end{array}\right)$ with $ps-qr=1$. Then $M^{-\top}=\left(\begin{array}{cc}s&-r\\-q&p\end{array}\right)$. Direct multiplication gives
>
> $$
> JMJ^{-1}=\left(\begin{array}{cc}-r&-s\\p&q\end{array}\right)\left(\begin{array}{cc}0&1\\-1&0\end{array}\right)=\left(\begin{array}{cc}s&-r\\-q&p\end{array}\right)=M^{-\top}.
> $$
>
> Since $J^{-1}\mathbb{Z}^2=\mathbb{Z}^2$, it follows that $A^*=JM\mathbb{Z}^2=JA$. The map $J$ is a rotation by $90^\circ$, so $a\mapsto Ja$ is a length-preserving bijection from $A\setminus\{0\}$ onto $A^*\setminus\{0\}$. Consequently, a radial function vanishes on $A\setminus\{0\}$ if and only if it vanishes on $A^*\setminus\{0\}$.
>
> **Step 2 ($\widehat{k}_\alpha=\alpha^{-1}k_{1/\alpha}$).** The integrand factors, so it suffices to compute $F(\eta)=\int_{\mathbb{R}}e^{-\pi\alpha t^2}e^{-2\pi it\eta}\,dt$.
>
> - Value at zero: in polar coordinates, $F(0)^2=\int_{\mathbb{R}^2}e^{-\pi\alpha|x|^2}dx=2\pi\int_0^\infty e^{-\pi\alpha r^2}r\,dr=\alpha^{-1}$. Since $F(0)>0$, we get $F(0)=\alpha^{-1/2}$.
> - Differential equation: differentiate under the integral sign (justified because $|t|e^{-\pi\alpha t^2}$ is integrable) and use $(-2\pi it)e^{-\pi\alpha t^2}=\frac{i}{\alpha}\frac{d}{dt}e^{-\pi\alpha t^2}$. Integrating by parts gives $F'(\eta)=-\frac{2\pi\eta}{\alpha}F(\eta)$.
>
> Hence $F(\eta)=\alpha^{-1/2}e^{-\pi\eta^2/\alpha}$. Taking the product over the two coordinates gives $\widehat{k}_\alpha=\alpha^{-1}k_{1/\alpha}$.
>
> **Step 3 (radial and real are preserved).** Let $f$ be a real radial Schwartz function.
>
> - $\widehat f$ is radial: for a rotation $R$, the substitution $x=Ry$ gives $\widehat f(R\xi)=\widehat f(\xi)$.
> - $\widehat f$ is real: since $f$ is real, $\overline{\widehat f(\xi)}=\widehat f(-\xi)$. Radial functions are even, so $\widehat f(-\xi)=\widehat f(\xi)$.
>
> **Step 4 (the case $0<\alpha<1$).** Put $\beta=1/\alpha>1$ and $f_\alpha=k_\alpha-\alpha^{-1}\widehat{f}_\beta$. By (S1) and Step 3, $f_\alpha$ is a real radial Schwartz function. We check the four conditions in (1).
>
> - $f_\alpha\le k_\alpha$: we have $k_\alpha-f_\alpha=\alpha^{-1}\widehat f_\beta\ge0$.
> - $\widehat f_\alpha\ge0$: by Step 2, (S1), and evenness of $f_\beta$, $\widehat f_\alpha=\alpha^{-1}k_\beta-\alpha^{-1}f_\beta=\alpha^{-1}(k_\beta-f_\beta)\ge0$.
> - $f_\alpha=k_\alpha$ on $A\setminus\{0\}$: the radial function $\widehat f_\beta$ vanishes on $A^*\setminus\{0\}$, hence on $A\setminus\{0\}$ by Step 1.
> - $\widehat f_\alpha=0$ on $A^*\setminus\{0\}$: the radial function $k_\beta-f_\beta$ vanishes on $A\setminus\{0\}$, hence on $A^*\setminus\{0\}$ by Step 1.
>
> **Step 5 (Poisson summation).** Let $f$ be a Schwartz function and put $F(x)=\sum_{a\in A}f(x+a)$. The bounds $|\partial^\gamma f(y)|\le C_{N,\gamma}(1+|y|)^{-N}$ make the series and all of its termwise derivatives converge uniformly on compact sets. So $F$ is smooth and $A$-periodic, and $G(y)=F(My)$ is smooth and $\mathbb{Z}^2$-periodic.
>
> Fix $n\in\mathbb{Z}^2$ and put $w=M^{-\top}n\in A^*$ and $P=M[0,1)^2$. Substitute $x=My$ (recall $\det M=1$) and note that $n\cdot M^{-1}x=w\cdot x$. Integrating term by term over the compact closure of $P$ gives
>
> $$
> \widehat G(n)=\int_P F(x)e^{-2\pi iw\cdot x}dx=\sum_{a\in A}\int_{P+a}f(x)e^{-2\pi iw\cdot x}dx=\widehat f(w).
> $$
>
> This uses $e^{2\pi iw\cdot a}=1$ and the fact that the translates $P+a$ tile $\mathbb{R}^2$.
>
> The map $n\mapsto M^{-\top}n$ is a bijection from $\mathbb{Z}^2$ onto $A^*$, and $\widehat f$ is Schwartz, so $\sum_n|\widehat G(n)|<\infty$. The Fourier series of $G$ therefore converges uniformly to a continuous function with the same Fourier coefficients as $G$. By (S2), that function equals $G$. Evaluating at $0$ gives $\sum_{a\in A}f(a)=\sum_{w\in A^*}\widehat f(w)$.
>
> **Step 6 (identity (2)).** Apply Step 5 to $f_\alpha$ for any $\alpha>0$.
>
> - The lattice side equals $f_\alpha(0)+\sum_{a\ne0}e^{-\pi\alpha|a|^2}$, because $f_\alpha=k_\alpha$ on $A\setminus\{0\}$.
> - The dual side equals $\widehat f_\alpha(0)$, because $\widehat f_\alpha=0$ on $A^*\setminus\{0\}$.
>
> Equating the two sides and rearranging gives (2). $\square$
>
> *Idea.* The map $f_\beta\mapsto k_\alpha-\alpha^{-1}\widehat f_\beta$ swaps the two pairs of conditions in (1): "$f\le k$" with "$\widehat f\ge0$", and interpolation on $A$ with vanishing on $A^*$. This works because of two symmetries: the Gaussian family is closed under the Fourier transform ($\alpha\leftrightarrow1/\alpha$), and the triangular lattice is self-dual ($A^*=JA$).

### 2.2 A Fourier comparison using only centered density

Let $\mathcal{C} \subset \mathbb{R}^{2}$ be locally finite, put $\mathcal{C}_{R}=\mathcal{C} \cap B_{R}$ and $N_{R}=\# \mathcal{C}_{R}$, and assume $N_{R} /\left(\pi R^{2}\right) \rightarrow 1$. In particular, $N_{R}>0$ for all sufficiently large $R$.

**Lemma 2.2** (Fourier mass near zero). For every fixed $\varepsilon>0$, the exponential sum $M_{R}(\xi)=$ $\sum_{x \in \mathcal{C}_{R}} e^{2 \pi i x \cdot \xi}$ satisfies

$$
\liminf _{R \rightarrow \infty} \frac{1}{N_{R}} \int_{|\xi| \leq \varepsilon}\left|M_{R}(\xi)\right|^{2} d \xi \geq 1
$$

*Proof.* Fix $d>0$ and choose a smooth compactly supported function $\phi$ with $0 \leq \phi \leq 1$, equal to one on $B_{1}$, and supported in $B_{1+d}$. Fourier inversion gives

$$
\int_{\mathbb{R}^{2}} M_{R}(\xi) R^{2} \widehat{\phi}(R \xi) d \xi=\sum_{x \in \mathcal{C}_{R}} \phi(x / R)=N_{R} .
$$

The integral is absolutely convergent, since the sum is finite and $\widehat{\phi}$ is Schwartz. The elementary bound $\left|M_{R}\right| \leq N_{R}$ shows that the integral omitted on restricting to $|\xi| \leq \varepsilon$ has modulus at most

$$
N_{R} \int_{|u|>\varepsilon R}|\widehat{\phi}(u)| d u=N_{R} \delta_{R}, \quad \delta_{R} \longrightarrow 0 .
$$

Cauchy-Schwarz and Plancherel therefore give, for all sufficiently large $R$,

$$
\begin{aligned}
N_{R}^{2}\left(1-\delta_{R}\right)^{2} & \leq\left(\int_{|\xi| \leq \varepsilon}\left|M_{R}(\xi)\right|^{2} d \xi\right)\left(\int_{\mathbb{R}^{2}}\left|R^{2} \widehat{\phi}(R \xi)\right|^{2} d \xi\right) \\
& =R^{2}\|\phi\|_{2}^{2} \int_{|\xi| \leq \varepsilon}\left|M_{R}(\xi)\right|^{2} d \xi
\end{aligned}
$$

Since $\|\phi\|_{2}^{2} \leq \pi(1+d)^{2}$, division by $N_{R}$ and passage to the lower limit yield the lower bound $(1+d)^{-2}$. Let $d \downarrow 0$. This argument uses only the number $N_{R}$ and the fact that every point being summed lies in $B_{R}$. $\square$

**Proposition 2.3** (Density-only linear programming). Let $f$ be a real even Schwartz function on $\mathbb{R}^{2}$ with $\widehat{f} \geq 0$, and let $\mathcal{C}$ be locally finite with $N_{R} /\left(\pi R^{2}\right) \rightarrow 1$. Then

$$
\liminf _{R \rightarrow \infty} \frac{1}{N_{R}} \sum_{\substack{x, y \in \mathcal{C}_{R} \\ x \neq y}} f(x-y) \geq \hat{f}(0)-f(0) .
$$

The same lower bound holds if the summands are replaced by $\Phi(x-y)$, where $\Phi(z) \geq f(z)$ for every $z \neq 0$.

*Proof.* Fourier inversion and the finiteness of $\mathcal{C}_{R}$ give the exact identity

$$
\sum_{x, y \in \mathcal{C}_{R}} f(x-y)=\int_{\mathbb{R}^{2}} \widehat{f}(\xi)\left|M_{R}(\xi)\right|^{2} d \xi
$$

Write $a=\widehat{f}(0) \geq 0$. If $a=0$, the right side is already nonnegative. If $a>0$, fix $0<\delta<a$ and choose $\varepsilon>0$ so that $\widehat{f}(\xi) \geq a-\delta$ whenever $|\xi| \leq \varepsilon$. Nonnegativity on the complement and Lemma 2.2 imply that the lower limit of the displayed expression divided by $N_{R}$ is at least $a-\delta$. Letting $\delta \downarrow 0$ proves the diagonal-included bound $a$. There are exactly $N_{R}$ diagonal terms, each equal to $f(0)$. Their removal proves (4); the assertion for $\Phi$ follows by termwise comparison of finite sums. $\square$

Under the input (1), Lemma 2.1 and Proposition 2.3 give

$$
\liminf _{R \rightarrow \infty} \frac{1}{N_{R}} \sum_{\substack{x, y \in \mathcal{C}_{R} \\ x \neq y}} e^{-\pi \alpha|x-y|^{2}} \geq \sum_{a \in A \backslash\{0\}} e^{-\pi \alpha|a|^{2}} \quad(\alpha>0) .
$$

Only nonnegative kernels will be mixed in the remaining argument; there is no need to integrate the auxiliary functions themselves.

### 2.3 Positive mixtures without a boundedness assumption at zero

The next lemma is the classical Bernstein representation of completely monotone functions; see [23, Theorem 8]. For a related construction using Taylor coefficients and step functions, see [11, Sections I-II]. We give the details here on the open half-line for a locally finite measure that may have infinite total mass and an atom at zero.

**Lemma 2.4** (Positive Laplace representation). Suppose $g:(0, \infty) \rightarrow[0, \infty)$ is smooth and $(-1)^{j} g^{(j)}(s) \geq 0$ for every integer $j \geq 0$ and every $s>0$. There is a positive locally finite Borel measure $\nu$ on $[0, \infty)$ such that

$$
g(s)=\int_{[0, \infty)} e^{-s t} d \nu(t) \quad(s>0)
$$

The integral is finite for every $s>0$; the mass $\nu([0, \infty))$ need not be finite.
*Proof.* Fix $l>0$ and put $q(x)=g(l-x)$ for $0 \leq x<l$. Every derivative of $q$ is nonnegative. Taylor's theorem gives

$$
q(x)=\sum_{j=0}^{m} b_{j}(l) x^{j}+R_{m}(x), \quad b_{j}(l)=\frac{(-1)^{j} g^{(j)}(l)}{j!} \geq 0,
$$

where

$$
R_{m}(x)=\frac{1}{m!} \int_{0}^{x} q^{(m+1)}(u)(x-u)^{m} d u \geq 0 .
$$

For $0<x<y<l$ and $0 \leq u \leq x,(x-u) /(y-u) \leq x / y$. Comparing the nonnegative remainder integrals therefore yields

$$
0 \leq R_{m}(x) \leq(x / y)^{m} R_{m}(y) \leq(x / y)^{m} g(l-y) .
$$

The right side tends to zero. Thus $g(l-x)=\sum_{j \geq 0} b_{j}(l) x^{j}$ for every $0 \leq x<l$.

For positive integers $l$, define the locally finite positive measure

$$
\nu_{l}=\sum_{j \geq 0} b_{j}(l) l^{j} \delta_{j / l} .
$$

The identity just proved, evaluated at $x=l e^{-s / l}<l$, gives

$$
L_{l}(s):=\int e^{-s t} d \nu_{l}(t)=g\left(l\left(1-e^{-s / l}\right)\right) \longrightarrow g(s) \quad(s>0)
$$

For each $T>0, \nu_{l}([0, T]) \leq e^{T} L_{l}(1)$ is uniformly bounded in $l$. We record explicitly the elementary measure compactness being used. Extend the cumulative functions $H_{l}(t)=\nu_{l}([0, t])$ by zero to $t<0$. A diagonal subsequence makes $H_{l}(q)$ converge to $a(q)$ for every rational $q$; the values at each fixed rational are bounded. The right-continuous nondecreasing function

$$
H(t)=\inf _{\substack{q>t \\ q \in \mathbb{Q}}} a(q)
$$

is zero for $t<0$ and defines a locally finite Stieltjes measure $\nu$ supported on $[0, \infty)$. Rational bracketing gives $H_{l}(t) \rightarrow H(t)$ at every continuity point of $H$. Step approximation on compact intervals, choosing their endpoints at continuity points, then gives

$$
\int \psi d \nu_{l} \longrightarrow \int \psi d \nu \quad\left(\psi \in C_{c}([0, \infty))\right)
$$

along this one subsequence. For intervals meeting zero the same argument starts at a negative endpoint; it therefore retains any atom at zero.

It remains to pass from compactly supported tests to Laplace transforms. Fix $s>0$ and put $C_{s}=\sup _{l} L_{l}(s / 2)<\infty$. Compactly supported nonnegative cutoffs and the preceding convergence imply $\int e^{-s t / 2} d \nu(t) \leq C_{s}$. For either $\mu=\nu_{l}$ or $\mu=\nu$ we consequently have

$$
\int_{t>T} e^{-s t} d \mu(t) \leq C_{s} e^{-s T / 2} .
$$

Apply compact-test convergence to a continuous cutoff of $e^{-s t}$ that equals it on $[0, T]$, then let $T \rightarrow \infty$. It follows that $L_{l}(s) \rightarrow \int e^{-s t} d \nu(t)$ along the chosen subsequence. Combining this with (7) proves (6) for every $s>0$. The subsequence was chosen independently of $s$. $\square$

### 2.4 Lower limits, singular interactions, and attainment

We now prove the energy theorem under the single input (1). Once Sections 3-6 establish that input, Lemma 2.1 also completes the all-parameter Gaussian theorem.

*Proof of Theorem 1.1 from (1).* Let $\nu$ be supplied by Lemma 2.4. Choose any sequence $R_{n} \rightarrow \infty$, discarding finitely many terms so that $N_{R_{n}}>0$, and put

$$
A_{n}(t)=\frac{1}{N_{R_{n}}} \sum_{\substack{x, y \in \mathcal{C}_{R_{n}} \\ x \neq y}} e^{-t|x-y|^{2}}, \quad L(t)=\sum_{a \in A \backslash\{0\}} e^{-t|a|^{2}} .
$$

These are nonnegative Borel functions of $t \geq 0$. For every $t>0$, (5) with $\alpha=t / \pi$ gives $\liminf _{n} A_{n}(t) \geq L(t)$. This also holds at $t=0$, because $A_{n}(0)=N_{R_{n}}-1 \rightarrow \infty=L(0)$. The identity
for $g$, followed by Fatou's lemma and Tonelli's theorem, now gives

$$
\begin{aligned}
& \liminf _{n} \frac{1}{N_{R_{n}}} \sum_{\substack{x, y \in \mathcal{C}_{R_{n}} \\
x \neq y}} g\left(|x-y|^{2}\right) \\
& \quad=\liminf _{n} \int A_{n}(t) d \nu(t) \geq \int \liminf _{n} A_{n}(t) d \nu(t) \geq \int L(t) d \nu(t)=\sum_{a \in A \backslash\{0\}} g\left(|a|^{2}\right)
\end{aligned}
$$

Every step is valid in the extended nonnegative reals. Local finiteness makes each disk sum finite, and its distinct-point distances are positive, so the possible singularity of $g$ at zero does not enter a finite sum. No common minimizing sequence in the Gaussian parameter was selected: its lower bound holds along every sequence of radii. Since the sequence $R_{n}$ was arbitrary, the full radius lower-limit inequality follows.

Finally, choose a bounded fundamental cell of $A$ with zero in its closure; its area is one. Comparing its translates with disks whose radii differ by its diameter proves $\#\left(A \cap B_{R}\right) /\left(\pi R^{2}\right) \rightarrow 1$. For any fixed $v \in A \backslash\{0\}$, the number $N_{R}(v)$ of $x \in A \cap B_{R}$ for which $x+v \in B_{R}$ satisfies

$$
\#\left(A \cap B_{R-|v|}\right) \leq N_{R}(v) \leq \#\left(A \cap B_{R}\right),
$$

for $R>|v|$. Hence $N_{R}(v) / \#\left(A \cap B_{R}\right) \rightarrow 1$. For any finite set $D \subset A \backslash\{0\}$, retaining the ordered displacements in $D$ gives a lower limit at least $\sum_{v \in D} g\left(|v|^{2}\right)$. Taking the supremum over $D$ gives the full lattice sum, even when it diverges. Conversely, for each $x \in A \cap B_{R}$, its finite neighbor sum is at most the full nonnegative lattice sum. When that sum is finite, averaging gives the matching upper bound. These observations prove the assertion about the lattice limit. $\square$

## 3 The Gaussian interpolation construction · 高斯插值构造

It remains to establish (1) for $\alpha \geq 1$. We construct a Fourier pair by prescribing values and derivatives at a periodic set of squared radii. The finite part uses trigonometric columns; stronger Gaussian damping makes their value-and-derivative contributions at later nodes in their residue classes modulo 36 summably small. The infinite part uses columns with one removable pole each. Their spectral formulas will supply bounds uniform in the column index, which is the input needed to solve all interpolation equations at once.

Keep the Fourier convention, $b=\sqrt{3} / 2$, and the lattice $A$ from the introduction. Set

$$
B=b^{-2}=\frac{4}{3}, \quad h=\frac{17}{50}, \quad H=\frac{27}{50}, \quad \eta=H-h=\frac{1}{5}, \quad s=b|x|^{2} .
$$

The same coordinate $s=b|\xi|^{2}$ is used for frequency-space radial functions. A prime denotes differentiation in this scalar coordinate. The covolume-one and quarter-turn duality calculation in Section 2 shows that $A$ and $A^{*}$ have the same radii. For the displayed basis of $A$, the squared-radius coordinates are precisely the nonnegative values of $m^{2}+m n+n^{2}$.

Define

$$
\begin{aligned}
I & =\{0,1,3,4,7,9,12,13,16,19,21,25,27,28,31\}, \\
\mathcal{N} & =(36 \mathbb{Z}+I) \cap(0, \infty), \\
f & =\{1,3,4,7,9,12,13,16,19,21\}, \quad T=\mathcal{N} \backslash f, \quad L=\{0\} \cup f .
\end{aligned}
$$

Every nonzero lattice squared-radius coordinate belongs to $\mathcal{N}$. Indeed, modulo 3 the quadratic form equals $(m-n)^{2}$. If $m-n$ is not divisible by 3, its residue modulo 9 is one of 1, 4, 7; if $m=n+3 j$,
the form is $3 n^{2}$ modulo 9, hence is 0 or 3. Modulo 4 its possible values, checked by the parities and residues of $m, n$, are 0, 1, 3. Combining these two lists by the Chinese remainder theorem gives exactly the displayed residue set $I$. We impose interpolation at this superset, without needing it to consist entirely of actual lattice shells.

Set

$$
\kappa=\pi / 36, \quad t_{j}=j / 18, \quad P(s)=\prod_{a \in I}(2 \sin \kappa(s-a))^{2}=\sum_{j=-15}^{15} P_{j} e^{i \pi t_{j} s} .
$$

The zeros are precisely $36 \mathbb{Z}+I$, each of order two. For a zero $n$ define $Q_{n}>0$ and $D_{n} \in \mathbb{R}$ by

$$
P(n+u)=Q_{n} u^{2}\left(1+D_{n} u+O\left(u^{2}\right)\right) .
$$

Both $Q_{n}$ and $D_{n}$ are periodic with period 36. The rational tail columns and their Gaussian spectral treatment below adapt [17, Lemma 2.1 and Proposition 2.2] and [18, Lemmas 2.2 and 2.4]. The paired double and simple poles also occur in the one-dimensional constructions of [7, Proposition 9.6] and [2, formulas (1.2)-(1.3)]. For each side $i=1,2$ introduce an input radial function $U_{i}$ by

$$
\begin{aligned}
U_{i}(s)= & e^{-\pi H s} P(s) \sum_{n \in L}\left(c_{i, n} \kappa^{2} \csc ^{2} \kappa(s-n)+d_{i, n} \kappa \cot \kappa(s-n)\right)+C_{i} e^{-\pi h s} P(s) \\
& +e^{-\pi h s} P(s) \sum_{n \in T}\left(\frac{c_{i, n}}{(s-n)^{2}}+\frac{d_{i, n}}{s-n}\right) .
\end{aligned}
$$

Every apparent pole is removed by continuity. The tail coefficient lists will lie in $\ell^{1}\left(T ; \mathbb{R}^{2}\right)$ with norm $\sum_{n \in T}\left(\left|c_{i, n}\right|+\left|d_{i, n}\right|\right)$. Fix

$$
c_{1,0}=c_{2,0}=\frac{11}{25}, \quad d_{1,0}=d_{2,0}=0, \quad C_{1}=-\frac{3}{500}, \quad C_{2}=\frac{3}{500} .
$$

The notation $U_{i}(s)$ denotes the same function as $x \mapsto U_{i}\left(b|x|^{2}\right)$; Fourier transforms always refer to the latter function on $\mathbb{R}^{2}$. Define

$$
F_{1}=U_{1}+\widehat{U}_{2}, \quad F_{2}=U_{2}+\widehat{U}_{1}, \quad J_{i}(s)=e^{\pi h s} F_{i}(s) .
$$

The spectral argument proves that $U_{i}$ and $F_{i}$ are real radial Schwartz functions and that $F_{2}=\widehat{F}_{1}$ for every summable coefficient list. The divided functions $J_{i}$ need not be Schwartz.

For $\alpha \geq 1$, put

$$
z=\frac{1}{\pi(\alpha / b-h)}>0, \quad G_{z}(s)=Q_{1} z e^{(1-s) / z} .
$$

Our interpolation equations are

$$
\begin{array}{llrl}
J_{1}(n) & =G_{z}(n), & & J_{1}^{\prime}(n)=G_{z}^{\prime}(n), \\
J_{2}(n) & =0, & & J_{2}^{\prime}(n)=0
\end{array} \quad(n \in \mathcal{N}) .
$$

The sign argument will additionally establish $J_{1}(s) \leq G_{z}(s)$ and $J_{2}(s) \geq 0$ for $s \geq 0$. Then $F_{1} /\left(Q_{1} z e^{1 / z}\right)$ is the required Gaussian minorant, because

$$
e^{-\pi h s} G_{z}(s) /\left(Q_{1} z e^{1 / z}\right)=e^{-(\pi h+1 / z) s}=e^{-\pi \alpha|x|^{2}} .
$$

The infinite system below establishes all the jets exactly, before any estimates between nodes are invoked.

### 3.1 Spectral measures for the interpolation columns

We establish exact spectral formulas for the columns and prove that summable coefficient lists define Schwartz functions. These facts justify the infinite interpolation system and termwise differentiation.

A finite complex measure $\mu$ on [-5/6, 5/6] will be called conjugate symmetric if reflection takes it to its complex conjugate. Then $\int e^{i \pi t s} d \mu(t)$ is real for real $s$. Its folded measure is

$$
\mu_{+}=\mu(\{0\}) \delta_{0}+\left.2 \mu\right|_{(0,5 / 6]}, \quad \int e^{i \pi t s} d \mu(t)=\operatorname{Re} \int_{[0,5 / 6]} e^{i \pi t s} d \mu_{+}(t) .
$$

The atom at zero is not doubled. The total variations of these two measures agree, because the atom at zero is real and the positive and negative parts have equal total variation.

For $n \in L$ consider the entire, real-valued columns obtained by removing their apparent poles:

$$
A_{n}(s)=\kappa^{2} P(s) \csc ^{2} \kappa(s-n), \quad B_{n}(s)=\kappa P(s) \cot \kappa(s-n) .
$$

Set $b_{j}=2-\mathbf{1}_{j=0}$. Their folded spectral measures are atomic at $t_{j}, 0 \leq j \leq 15$, with respective masses

$$
\begin{aligned}
& M_{j ; c, n}=-4 \kappa^{2} b_{j} \sum_{l=j+1}^{15}(l-j) P_{l} e^{i \pi\left(t_{l}-t_{j}\right) n}, \\
& M_{j ; d, n}=i \kappa b_{j}\left(P_{j}+2 \sum_{l=j+1}^{15} P_{l} e^{i \pi\left(t_{l}-t_{j}\right) n}\right) .
\end{aligned}
$$

The folded masses for the column $P(s)$ itself are $V_{j}=b_{j} P_{j}$.
To prove these identities, put $u=s-n, Y=e^{2 i \kappa u}$, and $a_{l}=P_{l} e^{i \pi t_{l} n}$. The Laurent polynomial $P(n+u)=\sum_{l} a_{l} Y^{l}$ has a factor $(Y-1)^{2}$. Moreover,

$$
\csc ^{2} \kappa u=-\frac{4 Y}{(Y-1)^{2}}, \quad \cot \kappa u=i\left(1+\frac{2}{Y-1}\right) .
$$

The products are therefore Laurent polynomials. Expanding at infinity,

$$
\frac{Y}{(Y-1)^{2}}=\sum_{r \geq 1} r Y^{-r}, \quad \frac{1}{Y-1}=\sum_{r \geq 1} Y^{-r},
$$

shows that the coefficients of $Y^{j}, j \geq 0$, in these products are $-4 \kappa^{2} \sum_{l>j}(l-j) a_{l}$ and $i \kappa\left(a_{j}+2 \sum_{l>j} a_{l}\right)$. Changing back from $Y^{j}$ to $e^{i \pi t_{j} s}$ gives (11)-(12) after folding. The negative coefficients are conjugates of the positive coefficients. For completeness, $P(n)=P^{\prime}(n)=0$ give

$$
P_{0}+2 \operatorname{Re} \sum_{l>0} a_{l}=0, \quad \operatorname{Im} \sum_{l>0} l a_{l}=0 .
$$

Thus both displayed zero-frequency masses are real, as folding requires.
For $n \in T$ the other two undamped columns are

$$
C_{n}(s)=\frac{P(s)}{(s-n)^{2}}, \quad D_{n}^{\mathrm{col}}(s)=\frac{P(s)}{s-n},
$$

again with removable values. Their folded spectral measures are absolutely continuous. On $t \in\left(t_{j-1}, t_{j}\right), 1 \leq j \leq 15$, their densities are

$$
\begin{aligned}
& \rho_{c, n}(t)=-2 \pi^{2} \sum_{l=j}^{15}\left(t_{l}-t\right) P_{l} e^{i \pi\left(t_{l}-t\right) n}, \\
& \rho_{d, n}(t)=2 i \pi \sum_{l=j}^{15} P_{l} e^{i \pi\left(t_{l}-t\right) n} .
\end{aligned}
$$

Indeed, for real $a$ the oriented integral identities

$$
\begin{aligned}
\frac{e^{i \pi a u}-1}{u} & =i \pi \int_{0}^{a} e^{i \pi t u} d t, \\
\frac{e^{i \pi a u}-1-i \pi a u}{u^{2}} & =-\pi^{2} \int_{0}^{a}(a-t) e^{i \pi t u} d t
\end{aligned}
$$

hold first for $u \neq 0$ and then by continuity for $u=0$. They are valid also when $a<0$, with the usual orientation of the integral. Since $\sum_{l} a_{l}=\sum_{l} t_{l} a_{l}=0$, summing these identities with $a=t_{l}$ and coefficient $a_{l}$ gives the asserted columns. Replacing $u$ by $s-n$ yields the phase in (13)-(14). The negative-frequency densities are the conjugates of their reflected positive-frequency densities. The measures are absolutely continuous even at zero; endpoint values of their densities are immaterial. In particular, no zero-frequency atom is to be inserted when folding.

The phases depending on $n$ have modulus one. Consequently the variation of either folded measure on $\left[t_{j-1}, t_{j}\right]$ is bounded by the corresponding entry of

$$
\begin{gathered}
W_{j, *}=\left(2(\pi / 18)^{2} \sum_{l=j}^{15}\left(l-j+\frac{1}{2}\right)\left|P_{l}\right|,(2 \pi / 18) \sum_{l=j}^{15}\left|P_{l}\right|\right), \\
W_{0, *}=(0,0) .
\end{gathered}
$$

For the first entry, integrate $t_{l}-t$ on this interval to obtain $(l-j+1 / 2) / 18^{2}$; for the second, the interval length is $1 / 18$. These bounds hold uniformly for every positive tail node $n$, however large it is.

### 3.2 Schwartz convergence and the Fourier waves

For $k>0$ and $|t| \leq 5 / 6$ put

$$
\Phi_{k, t}(x)=e^{-\pi b(k-i t)|x|^{2}}, \quad x \in \mathbb{R}^{2} .
$$

For each pair of multi-indices $\beta, \gamma$ there is a finite constant $C_{\beta, \gamma, k}$, independent of $t$, such that

$$
\sup _{x \in \mathbb{R}^{2}}\left|x^{\beta} \partial_{x}^{\gamma} \Phi_{k, t}(x)\right| \leq C_{\beta, \gamma, k} .
$$

To see this directly, differentiating the Gaussian gives a polynomial in $x$ with coefficients polynomial in $b(k-i t)$, times the same Gaussian. Those coefficients are uniformly bounded on the compact frequency interval, and the absolute value of the Gaussian is $e^{-\pi b k|x|^{2}}$. Every polynomial times this fixed decaying Gaussian is bounded.

Thus integration of $\Phi_{k, t}$ against a finite measure defines a Schwartz function, and its $(\beta, \gamma)$ seminorm is at most $C_{\beta, \gamma, k}$ times the measure's total variation. Differentiation under the integral follows from the same bounds. In particular, define

$$
w_{c}=\sum_{j=1}^{15} W_{j, c}, \quad w_{d}=\sum_{j=1}^{15} W_{j, d}
$$

For any real lists satisfying $\sum_{n \in T}\left(\left|c_{n}\right|+\left|d_{n}\right|\right)<\infty$, the series of tail measures converges in total variation and has total variation at most

$$
w_{c} \sum_{n \in T}\left|c_{n}\right|+w_{d} \sum_{n \in T}\left|d_{n}\right| .
$$

The corresponding series of functions therefore converges in every Schwartz seminorm. This proves the claimed convergence for arbitrary summable coefficients; no moment condition such as $\sum n^{r}\left|c_{n}\right|<\infty$ is needed. It also justifies taking removable values and derivatives at every node. Equivalently, before damping, the $r$ th $s$-derivative of each integral is bounded on the real axis by $(5 \pi / 6)^{r}$ times its total variation, uniformly in $n$. The finitely many atomic columns cause no further convergence issue.

With Fourier kernel $e^{-2 \pi i x \cdot \xi}$ the Gaussian integral in dimension two is

$$
\widehat{\Phi}_{k, t}(\xi)=\frac{1}{b(k-i t)} \exp \left(-\frac{\pi|\xi|^{2}}{b(k-i t)}\right) .
$$

For a positive real parameter $a$, the one-dimensional identity $\widehat{e^{-\pi a x^{2}}}(\xi)=a^{-1 / 2} e^{-\pi \xi^{2} / a}$ follows by differentiating the Fourier integral in $\xi$, integrating by parts, and using $\int e^{-\pi a x^{2}} d x=a^{-1 / 2}$ at $\xi=0$. Taking the product of two such integrals gives the two-dimensional formula. Both sides of that formula are holomorphic in $a$ on $\operatorname{Re} a>0$ : compact subsets have a common integrable Gaussian bound for every parameter derivative. The identity theorem extends the formula to that half-plane and gives (17) with $a=b(k-i t)$. This argument fixes both the Fourier normalization and the complex prefactor without any square-root branch ambiguity in dimension two.

Write $s=b|\xi|^{2}, B=b^{-2}$, and set

$$
X_{k}(t)=\frac{B}{k^{2}+t^{2}}, \quad \lambda_{k}(t)=\frac{k+i t}{b\left(k^{2}+t^{2}\right)}, \quad \zeta_{k, v}(t)=-t X_{k}(t)+i\left(k X_{k}(t)-v\right) .
$$

After division by $e^{-\pi v s}$, the right side of (17) is exactly $\lambda_{k}(t) e^{i \pi \zeta_{k, v}(t) s}$. The Fourier transform commutes with the above measure integrals by Fubini, since $\int\left|\Phi_{k, t}(x)\right| d x=1 /(b k)$ uniformly in $t$. It also commutes with summation of the tail columns, either by the same domination or by convergence in the Schwartz space. At opposite frequencies the transformed waves are conjugates, so the same folded measures may be used, followed by taking the real part.

For $k, v \in\{h, H\}$ the additional decay exponent is positive. Indeed $k X_{k}(t)$ decreases as $t^{2}$ increases; its smallest difference from $v$ is attained at $|t|=5 / 6$. With $h=17 / 50$ and $H=27 / 50$, the four endpoint differences, for $(k, v)=(h, h),(h, H),(H, h),(H, H)$, are respectively

$$
\frac{100079}{455650}, \quad \frac{8949}{455650}, \quad \frac{216419}{554650}, \quad \frac{105489}{554650} .
$$

In particular each is positive. The undivided transformed waves also have uniform Schwartz bounds: their Gaussian parameters $1 /(b(k-i t))$ form a compact subset of the open right half-plane. All
input functions and their transforms are consequently real radial Schwartz functions. If $U_{1}, U_{2}$ denote the two complete input sums, then

$$
F_{1}=U_{1}+\widehat{U}_{2}, \quad F_{2}=U_{2}+\widehat{U}_{1} \quad \Longrightarrow \quad \widehat{F}_{1}=F_{2},
$$

because Fourier inversion gives $\widehat{\widehat{U}_{2}}(x)=U_{2}(-x)$ and $U_{2}$ is radial.

### 3.3 Jets and repeated nodes

At a positive node $n$ let $v=H$ on $f$ and $v=h$ on $T$. After division of the input centered at $n$ by $e^{-\pi v s}$, its value and first derivative at $n$ are

$$
Q_{n}\left(c_{n}, d_{n}+D_{n} c_{n}\right) .
$$

For the rational columns this follows immediately from (8). For the trigonometric columns use

$$
\kappa^{2} \csc ^{2} \kappa u=u^{-2}+O(1), \quad \kappa \cot \kappa u=u^{-1}+O(u) .
$$

Every other direct column has zero value and first derivative at $n$, except for a trigonometric column with the same residue modulo 36. The direct constant column $P$ always has a double zero there.

For any additional divided contribution $Z(s)$, cancelling its jets requires the coefficient correction

$$
Q_{n}^{-1}\left(-Z(n), D_{n} Z(n)-Z^{\prime}(n)\right) .
$$

Applying this to one Fourier wave from (18) yields exactly

$$
Q_{n}^{-1} \lambda_{k}(t) e^{i \pi \zeta_{k, v}(t) n}\left(-1, D_{n}-i \pi \zeta_{k, v}(t)\right) .
$$

Integration against the folded measures, followed by taking real parts, gives the full transformed contribution to the coefficient equations.

There is one additional direct contribution on the tail. For $n \in L$ its positive repeated poles are precisely $m=n+36 l, l \geq 1$. All belong to $T$ because $0 \leq n \leq 21$. At such $m$, divide by $e^{-\pi h s}$. The original damping $H$ leaves $e^{-\pi \eta s}$, so the jets of this repeated column are

$$
Q_{m} e^{-\pi \eta m}\left(c_{n}, d_{n}+\left(D_{m}-\pi \eta\right) c_{n}\right) .
$$

In the tail coefficient coordinates of (19), this is $e^{-\pi \eta m}\left(c_{n}, d_{n}-\pi \eta c_{n}\right)$. It must therefore be subtracted from the desired coefficients at $m$. This includes the column centered at 0; no division by an uncontrolled quotient $Q_{m} / Q_{n}$ appears. There are no other direct cross-terms: distinct residues have no pole at $m$, and a rational column has only its own possible pole. The induced map from the finite lists to the summable tail lists has norm at most

$$
(1+\pi \eta) \sum_{l \geq 1} e^{-36 \pi \eta l}=\frac{1+\pi \eta}{e^{36 \pi \eta}-1},
$$

since $e^{-\pi \eta n} \leq 1$ for $n \in L$.
Finally let $G(s)=Q_{1} z e^{(1-s) / z}$, with $z>0$ as defined for the Gaussian parameter, so the desired divided target at a node using damping $v$ is $e^{\pi(v-h) s} G(s)$ on side 1 and zero on side 2. Applying the inverse of (19) to that target gives

$$
\frac{Q_{1}}{Q_{n}} e^{\pi(v-h) n+(1-n) / z}\left(z,-1+\left(\pi(v-h)-D_{n}\right) z\right) .
$$

Equations (20) and (22), together with subtraction of the repeated column contribution, therefore impose exactly the desired value and first derivative at every positive node. All operations used to derive these equations are justified for arbitrary summable tail coefficients by the spectral variation and Schwartz bounds above.

## 4 A finite atomic certificate · 有限原子证书

The infinite interpolation problem will be solved by perturbing a finite system. Its unknowns are the value and derivative coefficients at

$$
f=\{1,3,4,7,9,12,13,16,19,21\} .
$$

Thus each side has twenty unknown coordinates. This section constructs the finite solution, certifies bounds needed to control the infinite correction, and verifies the polynomial inequalities used between the first few nodes. The analytic passage from these finite bounds to the whole half-line is made separately.

All vector norms in this section are sums of absolute values. Matrix norms are the induced norms, namely maximum absolute column sums. An absolute value around a matrix or vector, without a norm sign, is entrywise. The notation $[g, S]=\max (g|S|)$ denotes the largest entry of the row obtained by multiplying the nonnegative row $g$ by $|S|$.

### 4.1 Atoms, jets, and the finite system

Use the folded matrices $M, V$ of (11)-(12), with columns $c_{n}, d_{n}$ for $n \in L$ and the separate constant column $V$. The Fourier waves $X_{k}, \lambda_{k}, \zeta_{k, v}$ are those in (18). For a folded atom column $S$, its opposite-side contribution to the change of the two coefficients at $n$ is

$$
\mathcal{R}_{k, v}(n) S=\frac{1}{Q_{n}} \operatorname{Re} \sum_{j=0}^{15} \lambda_{k}\left(t_{j}\right) e^{i \pi \zeta_{k, v}\left(t_{j}\right) n}\binom{-1}{D_{n}-i \pi \zeta_{k, v}\left(t_{j}\right)} S_{j} .
$$

Indeed the direct coefficients supply jets $Q_{n}\left(c_{n}, d_{n}+D_{n} c_{n}\right)$ after removing their own damping. Subtracting an opposite-side value $u$ and derivative $u^{\prime}$ changes the coefficients by $Q_{n}^{-1}\left(-u, D_{n} u-u^{\prime}\right)$, which is exactly (23).

For the finite equations use $v=H, k=H$ on $M$, and $k=h$ on $V$. After putting the fixed columns $c_{0}, d_{0}, C$ first, denote the resulting twenty-row matrix by ( $R_{0} R$ ), where $R$ is 20 by 20. The fixed coefficients are $c_{1,0}=c_{2,0}=0.44, d_{1,0}=d_{2,0}=0$, and $C_{1}=-0.006, C_{2}=0.006$.

The finite columns use damping $H$, whereas the prescribed functions $J_{i}$ use damping $h$. To obtain a finite coefficient pair, we therefore first multiply the target $G_{z}(s)$ by $e^{\pi \eta s}$ and then invert the direct jet map (19). Formula (22) gives the result. Its dependence on the Gaussian parameter enters through the two quantities $z e^{(1-n) / z}$ and $e^{(1-n) / z}$ at each node $n$.

For the finite approximation we retain the targets at $n=1,3,4,7$. Their exponential factors are $1, w, u, p$, respectively, where

$$
w=e^{-2 / z}, \quad u=e^{-3 / z}, \quad p=e^{-6 / z} .
$$

Thus the retained target pairs depend linearly on the eight coordinates

$$
e=(z, 1, z w, w, z u, u, z p, p)^{\top} .
$$

At the six remaining finite nodes 9, 12, 13, 16, 19, 21, this approximation replaces the target pairs by zero. The exact interpolation conditions are not changed: the omitted target pairs are a small residual, bounded in Lemma 4.1 and restored by the infinite correction in Section 5.

We enclose these Gaussian data in a single polytope. Put

$$
Z=0.391, \quad W_{*}=0.0061, \quad \Delta_{*}=0.00018, \quad U_{*}=0.00048, \quad P_{*}=0.0000003,
$$

and define

$$
\begin{aligned}
\mathcal{E}=\{ & (z, 1, Z w-\Delta, w, a, u, r, p)^{\top}: \quad 0 \leq z \leq Z, \quad 0 \leq w \leq W_{*}, \quad 0 \leq \Delta \leq \Delta_{*}, \\
& \left.0 \leq u \leq U_{*}, \quad 0 \leq a \leq Z u, \quad 0 \leq r, p \leq P_{*}\right\} .
\end{aligned}
$$

For $\alpha \geq 1$ and $z=1 /(\pi(\alpha / b-h))$, the actual vector $e$ belongs to $\mathcal{E}$. The finite checks below give $1 /(\pi(1 / b-h))<Z$ and $\left(e^{-2 / Z}, e^{-3 / Z}, e^{-6 / Z}\right)<\left(W_{*}, U_{*}, P_{*}\right)$ coordinatewise. The remaining coordinate is $\Delta=(Z-z) e^{-2 / z}$; its maximum occurs at $z=\sqrt{1+2 Z}-1$ and is less than $0.00015<\Delta_{*}$. Also $z p \leq p \leq P_{*}$ because $Z<1$.

Let $\gamma_{i} e=\left(0.44,0, C_{i}\right)^{\top} e_{2}$. Define the 20-by-8 target matrix $Y_{f}$ by zero row pairs except at the first four nodes $n \in f$. At the node in position $j \in\{1,2,3,4\}$ its row pair is

$$
\left(Y_{f} e\right)_{n}=\frac{Q_{1} e^{\pi \eta n}}{Q_{n}}\binom{e_{2 j-1}}{-e_{2 j}+\left(\pi \eta-D_{n}\right) e_{2 j-1}} .
$$

Let $A_{i}$ have twenty-three rows, ordered as $c_{n}, d_{n}$ on $L$, followed by $C$. Fix its three prescribed rows by $\gamma_{i}$ and solve

$$
\left(A_{1}\right)_{f}=R\left(A_{2}\right)_{f}+R_{0} \gamma_{2}+Y_{f}, \quad\left(A_{2}\right)_{f}=R\left(A_{1}\right)_{f}+R_{0} \gamma_{1} .
$$

The inverse bounds below prove unique solvability. Explicitly, put

$$
U_{ \pm}=(I \mp R)^{-1}\left(Y_{f}+R_{0}\left(\gamma_{2} \pm \gamma_{1}\right)\right) .
$$

Then $\left(A_{1}\right)_{f}=\left(U_{+}+U_{-}\right) / 2$ and $\left(A_{2}\right)_{f}=\left(U_{+}-U_{-}\right) / 2$. Recall that $J_{i}=e^{\pi h s} F_{i}$. The finite function $\widetilde{J}_{i}$ is formed by the same rule, using coefficients $A_{i} e$ and no tail columns.

### 4.2 The finite inequalities

The coefficient bounds will control the infinite correction. For the sign bounds, it is important to compare curvature after removing the prescribed value and derivative at each node. For a twice continuously differentiable function $\varphi$ on an interval containing $m$ and $m+v$, define the second-order divided remainder

$$
U_{m}[\varphi](v)=\left\{\begin{array}{ll}
\frac{\varphi(m+v)-\varphi(m)-v \varphi^{\prime}(m)}{v^{2}}, & v \neq 0, \\
\varphi^{\prime \prime}(m) / 2, & v=0 .
\end{array} \quad U_{m}[\varphi](v)=\int_{0}^{1}(1-t) \varphi^{\prime \prime}(m+t v) d t .\right.
$$

The integral identity follows by integrating twice and holds for either sign of $v$. It shows that a bound for $\left|\varphi^{\prime \prime}\right| / 2$ on the joining segment also bounds $\left|U_{m}[\varphi](v)\right|$. If two functions have matching value and derivative at $m$, their difference at $m+v$ is $v^{2}$ times the difference of their divided remainders. We will use this identity for the exact interpolants; here we prepare polynomial estimates for the divided remainders of the finite approximations.

For $m \in\{1,3,4,7,9,12,13\}$, let $y$ be each displacement from $m$ to the endpoints of its nearest-positive-node interval on $[0, \infty)$. At $m=1$ the two values are -1 and 1; elsewhere they are half the signed gaps to the neighboring positive nodes. The degree-twenty Taylor polynomial of $U_{m}\left[\widetilde{J}_{i}\right](y \tau)$ is

$$
T_{i}(\tau ; e)=\sum_{\ell=0}^{20} \frac{\widetilde{J}_{i}^{(\ell+2)}(m) y^{\ell}}{(\ell+2)!} \tau^{\ell} .
$$

Its coefficients are linear in $e$. In the exceptional case $m=y=1$, write $A(\tau)$ and $D(\tau)$ for $-T_{1}$ at $z=0$ and $z=Z$, fixing $w, \Delta, r, p$ and a chosen allowed pair ( $a, u$ ) in (24). Only $z$ varies along this segment. These scalar polynomial names are distinct from the coefficient matrices $A_{i}$.

The matrix $W$ in (15) has columns ordered $(c, d)$. Its row $j$ bounds the integrated folded variation on $\left[t_{j-1}, t_{j}\right]$ of one tail column, uniformly in its node. Set $T_{0}=\{n \in T: 25 \leq n<61\}$.

We use three kinds of envelopes. Jet envelopes bound the coefficient maps of the interpolation system. Curvature envelopes, after weighting by the relevant coefficient bounds, bound half the absolute second derivative of the pole-column and transformed-constant contributions to $J_{i}$. Taylor envelopes bound the degree-twenty truncation error in the divided Taylor expansion of the finite approximation $\widetilde{J}_{i}$. For input damping $k \in\{h, H\}$, divide the direct wave by $e^{-\pi h s}$ and its Fourier transform by $e^{-\pi v s}$, where $v \in\{h, H\}$. At frequency $t_{j}$, let $\ell=\left|\lambda_{k}\left(t_{j}\right)\right|$ be the transformed-wave amplitude. Let $d_{a}, d_{b}$ be the absolute derivative multipliers of the divided direct and transformed waves, and $E_{a}, E_{b}$ their decay rates. Explicitly, put

$$
\begin{gathered}
\ell=\sqrt{X_{k}}, \quad d_{a}=\pi \sqrt{t_{j}^{2}+(k-h)^{2}}, \quad E_{a}=\pi(k-h), \\
d_{b}=\pi \sqrt{v^{2}+(B-2 k v) X_{k}}, \quad E_{b}=\pi\left(k X_{k}-v\right) .
\end{gathered}
$$

The row for the jet envelope at $n$ is

$$
\psi_{j}(n)=\frac{\left(1+\left|D_{n}\right|+d_{b}\right) \ell e^{-E_{b} n}}{Q_{n}}, \quad \Psi_{f, k, H}(S)=\left[\sum_{n \in f} \psi(n), S\right] .
$$

For $\Psi_{T, k, h}(S)$, sum over $T_{0}$ and divide its $j$ th entry by $1-e^{-36 E_{b}\left(t_{j}\right)}$. Periodicity makes this the exact geometric sum of the node envelope over $T$. The missing-target envelopes are

$$
Q_{1} \sum_{n \in f \cap[9,21]} \frac{1+Z+Z\left|\pi \eta-D_{n}\right|}{Q_{n}} e^{\pi \eta n+(1-n) / Z}
$$

and the sum over $T_{0}$ of $Q_{1}\left(1+Z+Z\left|D_{n}\right|\right) e^{(1-n) / Z} / Q_{n}$, divided by $1-e^{-36 / Z}$.
The raw $L$ curvature expression is

$$
\frac{1}{2}\left[d_{a}^{2} e^{-s E_{a}}, M\right]+\frac{1}{2}\left[d_{b}^{2} \ell e^{-s E_{b}}, M\right] \quad(k=H, v=h) .
$$

For the transformed constant it is $\frac{1}{2}\left[d_{b}^{2} \ell e^{-s E_{b}}, V\right]$, with $k=v=h$. For $T$, use

$$
60\left(d_{a}(5 / 6)^{2}+d_{b}\left(t_{*}\right)^{2} \ell\left(t_{*}\right) e^{-s E_{b}\left(t_{*}\right)}\right), \quad k=v=h,
$$

where $t_{*}=0$ at $s=0$ and $t_{*}=5 / 6$ at the other listed values. The factor 60 bounds one half of $\|W\|$. The frequency-extremum justification and the passage to uniform curvature bounds are given in Lemma 6.1.

For the Taylor remainder, define

$$
g_{m, y}(d, E)=\frac{d^{2}(|y| d)^{21}}{23!} \frac{e^{-m E}}{1-|y| d / 24}, \quad \mathcal{E}_{m, y}(k, S)=\left[g_{m, y}\left(d_{a}, E_{a}\right), S\right]+\left[\ell g_{m, y}\left(d_{b}, E_{b}\right), S\right],
$$

using $v=h$. Every denominator is positive. The tested envelope is $3 \mathcal{E}_{m, y}(H, M)+0.006 \mathcal{E}_{m, y}(h, V)$. The geometric majorant of the exponential Taylor series explains precisely this remainder: after the degree-twenty divided polynomial, the first term has derivative order 23, and subsequent absolute-term ratios are at most $|y| d / 24<1$.

**Lemma 4.1** (Finite certificate). The following strict inequalities hold for the constants and matrices defined above.

**(1)** The pivots of diagonal-order Gauss-Jordan elimination on $I-R$ and $I+R$ have absolute values between 0.12 and 1.74. Moreover,

$$
\begin{aligned}
\left\|(I-R)^{-1}\right\|<16.16<17, \quad & \left\|(I+R)^{-1}\right\|<3.89<5, \\
\sup _{e \in \mathcal{E}}\left\|A_{1} e\right\|<2.58, \quad & \sup _{e \in \mathcal{E}}\left\|A_{2} e\right\|<2.80 .
\end{aligned}
$$

**(2)** The node quantities satisfy $0.157<Q_{n}<40$ and $\left|D_{n}\right|<2.83$ for every residue node, and $\min _{n=16,19,21} Q_{n}>16$. For successive gaps of one period, starting with ( 0,1 ), the midpoint values of $P(s) /(s-m)^{2}$, with $m$ either endpoint, exceed respectively

$$
\begin{gathered}
0.165,0.120,0.054,0.482,0.656,1.11,0.337, \\
3.13,9.26,8.19,19.08,2.34,0.706,6.80,14.1 .
\end{gathered}
$$

**(3)** For the jet envelope sums $\Psi_{N, k, v}(S)$ just defined, including geometric summation over all tail periods, the bounds are

| $N$ | $S$ | $k$ | $v$ | upper bound |
|---|---|---|---|---|
| $f$ | $W$ | $h$ | $H$ | 335 |
| $T$ | $M$ | $H$ | $h$ | $7 \cdot 10^{-15}$ |
| $T$ | W | $h$ | $h$ | $2.3 \cdot 10^{-8}$ |
| $T$ | $V$ | $h$ | $h$ | $1.27 \cdot 10^{-7}$ |

Here $\|W\|<119$, and the repetition bound is

$$
\frac{1+\pi \eta}{e^{36 \pi \eta}-1}<2.5 \cdot 10^{-10} .
$$

The omitted target envelope sums over $f \cap[9,21]$ and $T$ are less than $8.1 \cdot 10^{-8}$ and $9.2 \cdot 10^{-29}$ respectively.

**(4)** The raw curvature envelope sums defined above have upper bounds

| $s$ | 0 | 1 | 2 | 14.5 | 23 |
|---|---|---|---|---|---|
| $L$ | 1498 | 45.1 | 13.8 | 0.00458 | 0.000022 |
| transformed constant | 13530 | 151 | 31 | 0.00122 | 0.000004 |
| $T$ | 26500 | 1160 | 800 | 800 | 800 |

The divided Taylor remainder envelope is less than 0.00161 when $m=1$ and less than 0.0000075 at every other listed $m$, for both listed displacements $y$.

**(5)** For every $e \in \mathcal{E}$ and $0 \leq \tau \leq 1$, the following polynomials have the stated strict lower bounds:

| $m, y$ | polynomial | lower bound |
|---|---|---|
| 1, -1 | $T_{2}$ | 0.174 |
| 1, -1 | $Q_{1} /(2 Z)-T_{1}$ | 0.057 |
| 1,1 | $T_{2}$ | 0.011 |
| 3, either | $0.8 Q_{1} w-T_{1}$ | 0.00055 |
| 3, either | $T_{2}$ | 0.00097 |
| 4, either | $-T_{1}$ | 0.00047 |
| 4, either | $T_{2}$ | 0.00097 |
| 7, either | $-T_{1}, T_{2}$ | 0.0028 |
| 9, either | $-T_{1}, T_{2}$ | 0.0039 |
| 12,13, either | $-T_{1}, T_{2}$ | 0.0020 |

For $m=y=1$, put $v=\tau$ and $B_{0}=v^{2}, B_{1}=v^{2}+2 Z v, B_{2}=v^{2}+4 Z v+6 Z^{2}$. Then

| polynomial | lower bound |
|---|---|
| $Q_{1}+v A$ | 0.046 |
| $Q_{1}(v+Z)+\left(2 B_{1} A+B_{0} D\right) / 3$ | 0.056 |
| $Q_{1}(v+2 Z)+\left(B_{2} A+2 B_{1} D\right) / 3$ | 0.024 |
| $Q_{1}(v+3 Z)+B_{2} D$ | 0.027 |

This last table holds uniformly for all allowed $w, \Delta, r, p$ and all pairs $(a, u)$ with $0 \leq u \leq U_{*}$ and $0 \leq a \leq Z u$.

*Proof.* All quantities in the lemma are finite expressions in the constants, matrices, and polynomials defined above. Appendix A proves the stated inequalities by giving their exact evaluation recipes and a rigorous outward-rounded enclosure calculation. In particular, its Bernstein row bounds hold throughout the parameter polytope, not only at sampled points. $\square$

The lemma is the finite computational input, not the conclusion of the construction. The next section proves the uniform frequency and all-node operator bounds and solves the infinite system. Section 6 then transfers the finite polynomial inequalities to the exact functions and proves their signs at every real radius.

## 5 The full infinite correction · 无限校正

The finite interpolant does not yet satisfy the equations at all positive nodes. We now control its interactions with the tail and correct its residual on the full summable coefficient space. The result needed for the sign argument is the following exact interpolation and approximation statement.

**Proposition 5.1** (Exact interpolation and approximation). For every $\alpha \geq 1$, let $z$ and $e$ be its Gaussian parameter and data vector defined in Sections 3 and 4. Retain the fixed coefficients $c_{i, 0}, d_{i, 0}, C_{i}$ in (9). There are unique real coefficient lists

$$
u_{i} \in \mathbb{R}^{20}, \quad w_{i} \in \ell^{1}\left(T ; \mathbb{R}^{2}\right) \quad(i=1,2),
$$

indexed respectively by the pairs $\left(c_{i, n}, d_{i, n}\right)$ on $f$ and $T$, for which the functions $J_{i}=e^{\pi h s} F_{i}$ from that construction satisfy

$$
J_{1}(n)=G_{z}(n), \quad J_{1}^{\prime}(n)=G_{z}^{\prime}(n), \quad J_{2}(n)=J_{2}^{\prime}(n)=0 \quad(n \in \mathcal{N}) .
$$

Relative to the finite coefficient lists $A_{i} e$, they obey

$$
\left\|w_{i}\right\|_{1}<3 \cdot 10^{-9}, \quad\left\|u_{i}-\left(A_{i} e\right)_{f}\right\|_{1}<10^{-5} \quad(i=1,2) .
$$

The resulting $F_{i}$ are real radial Schwartz functions with $\widehat{F}_{1}=F_{2}$. Uniqueness concerns these coefficient lists with the prescribed fixed columns, not all radial Schwartz functions with the same interpolation data.

We first bound the maps coupling the finite and tail lists, including the direct repetitions of the periodic columns. We then solve the full system by eliminating the finite variables and applying a Neumann series on the tail. Applying the same inverse to the finite interpolant's residual will give the quantitative bounds (30).

### 5.1 Bounds for the infinite coefficient maps

We use the sum of absolute values on every coefficient list. For a matrix between such lists, the operator norm is the supremum of its absolute column sums. The same characterization holds for infinite matrices acting on $\ell^{1}$ : a uniform finite bound on all column sums gives absolute convergence of all matrix sums by Tonelli's theorem, and a bounded operator follows first on finite lists and then by density.

We explain why the finite wave estimates control every tail node. For $k, v \in\{h, H\}$ and $0 \leq t \leq 5 / 6$, let

$$
X=X_{k}(t), \quad \ell=\sqrt{X}, \quad d_{b}=\pi \sqrt{v^{2}+(B-2 k v) X}, \quad E_{b}=\pi(k X-v) .
$$

Equation (18) gives $\left|\lambda_{k}\right|=\ell$ and $\left|i \pi \zeta_{k, v}\right|=d_{b}$. The sum of the absolute values of the two entries in the jet correction (20) is therefore at most

$$
\psi_{k, v, n}(t)=\frac{\left(1+\left|D_{n}\right|+d_{b}\right) \ell}{Q_{n}} e^{-E_{b} n} .
$$

Its use with atomic columns requires only summation over their atoms. For a tail column its value at the right endpoint $t_{j}$ bounds the whole frequency interval $\left[t_{j-1}, t_{j}\right]$. Here is the monotonicity needed for that assertion. Since $B-2 k v>0$, the logarithmic derivative in $X$ of the increasing factor $\left(1+\left|D_{n}\right|+d_{b}\right) \sqrt{X}$ is at most $1 / X$. The logarithmic derivative of the exponential contributes $-\pi k n$. For $n \geq 1$,

$$
\frac{1}{X} \leq \frac{k^{2}+25 / 36}{B}<3 k<\pi k n \quad(k=h, H) .
$$

The middle inequalities are direct rational inequalities at $k=17 / 50,27 / 50$. Thus (31) decreases in $X$ and increases in $t$ on the nonnegative frequency interval. Multiplication by the interval variation bounds $W_{j, *}$ of the finite certificate therefore gives a valid bound without quadrature or sampling.

The real numbers $Q_{n}, D_{n}$ are periodic with period 36. If $T_{0}=\mathcal{N} \cap[25,61)$, then every element of $T$ is uniquely $n+36 l$ with $n \in T_{0}$ and $l \geq 0$. Consequently for each frequency entry the full tail sum is exactly bounded by the finite-period sum using

$$
\sum_{m \in T} \psi_{k, h, m}(t)=\frac{\sum_{n \in T_{0}} \psi_{k, h, n}(t)}{1-e^{-36 E_{b}}} .
$$

The denominator is positive by the decay established above. Together with the repeated-node norm (21), these formulas are the analytic justification of the finite-to-tail, tail-to-finite and tail-to-tail bounds in Lemma 4.1.

To express these estimates as operator bounds, measure coefficient corrections after removing the local damping and inverting the direct jet map (19). Finite lists lie in $\mathbb{R}^{20}$, indexed by the coefficient pairs on $f$, and tail lists lie in $\ell^{1}\left(T ; \mathbb{R}^{2}\right)$. The map $\mathcal{B}$ takes opposite-side tail lists to finite corrections; $\mathcal{C}$ takes opposite-side finite trigonometric lists to tail corrections; and $\mathcal{D}$ takes opposite-side tail lists to tail corrections. The map $\mathcal{A}$ takes own-side finite trigonometric lists to direct repeated-node contributions on the tail. The equations below subtract these direct contributions. Finally, $\mathcal{K}_{T, V}$ takes a scalar constant-column coefficient to its transformed tail correction.

Integrating the row of (31) against the entrywise absolute atomic matrix $|M|$, the constant column $|V|$, or the tail variation matrix $W$, and adding the direct repetition bound, gives

$$
\begin{aligned}
\|\mathcal{B}\| &<340, & \|\mathcal{D}\| &<3\cdot10^{-8},\\
\|\mathcal{C}\|+\|\mathcal{A}\| &<\beta:=3\cdot10^{-10}, & \|\mathcal{K}_{T,V}\| &<1.3\cdot10^{-7}.
\end{aligned}
$$

The stated bound for $\mathcal{C}$ and $\mathcal{A}$ remains valid when the fixed trigonometric columns at zero are included. It follows from the stricter bounds $7 \cdot 10^{-15}$ for the transformed columns and $2.5 \cdot 10^{-10}$ for the repetitions. There is no direct repetition map on the tail: each rational column has only one possible pole.

### 5.2 Solving every interpolation equation

We adapt the finite-block and summable-tail elimination in [17, Lemma 3.3 and Proposition 3.4] and [18, Proposition 4.1, proof], now including the own-side repetition map of the periodic finite columns.

With the coefficient lists $u_{i}, w_{i}$ of Proposition 5.1 and the finite opposite-side coefficient-correction matrix $R$, the finite equations are

$$
u_{1}=R u_{2}+\mathcal{B} w_{2}+r_{1}, \quad u_{2}=R u_{1}+\mathcal{B} w_{1}+r_{2} .
$$

Here $r_{i}$ collect the target data in finite coefficient coordinates and the coefficient corrections from the opposite-side transformed fixed columns. The tail equations have the form

$$
w_{1}=\mathcal{C} u_{2}+\mathcal{D} w_{2}-\mathcal{A} u_{1}+s_{1}, \quad w_{2}=\mathcal{C} u_{1}+\mathcal{D} w_{1}-\mathcal{A} u_{2}+s_{2} .
$$

Each $s_{i}$ is the sum of the target data in tail coefficient coordinates and the corrections from transformed fixed columns, minus the repeated-node contribution from the fixed trigonometric columns at zero. It is summable: the fixed-column contributions are summable by (33), and the targets decay geometrically by (22) with $v=h$ on $T$ and $z>0$.

For $\varepsilon \in\{1,-1\}$ define $u_{\varepsilon}=u_{1}+\varepsilon u_{2}$ and $w_{\varepsilon}=w_{1}+\varepsilon w_{2}$, and define $r_{\varepsilon}, s_{\varepsilon}$ in the same manner. The two sides then separate exactly as

$$
\begin{aligned}
(I-\varepsilon R) u_{\varepsilon}-\varepsilon \mathcal{B} w_{\varepsilon} & =r_{\varepsilon}, \\
(I-\varepsilon \mathcal{D}) w_{\varepsilon}-(\varepsilon \mathcal{C}-\mathcal{A}) u_{\varepsilon} & =s_{\varepsilon} .
\end{aligned}
$$

The own-side repeated-node map has the same minus sign for both $\varepsilon$; it does not exchange sides when the lists are subtracted.

Lemma 4.1 establishes

$$
\left\|(I-R)^{-1}\right\|<N_{+}:=17, \quad\left\|(I+R)^{-1}\right\|<N_{-}:=5 .
$$

Write $L_{\varepsilon}=(I-\varepsilon R)^{-1}$. Eliminating the finite variables from (34) yields the tail equation

$$
\begin{aligned}
{[I-} & \left.\varepsilon \mathcal{D}-(\varepsilon \mathcal{C}-\mathcal{A}) L_{\varepsilon} \varepsilon \mathcal{B}\right] w_{\varepsilon} \\
& =s_{\varepsilon}+(\varepsilon \mathcal{C}-\mathcal{A}) L_{\varepsilon} r_{\varepsilon} .
\end{aligned}
$$

The operator subtracted from the identity has norm less than

$$
\delta+340 \beta N_{\varepsilon}, \quad \delta=3 \cdot 10^{-8},
$$

which is less than one for both values of $\varepsilon$. The Neumann series therefore inverts this operator on the full Banach space $\ell^{1}\left(T ; \mathbb{R}^{2}\right)$ with norm at most

$$
\left(1-\delta-340 \beta N_{\varepsilon}\right)^{-1} .
$$

Recover $u_{\varepsilon}=L_{\varepsilon}\left(r_{\varepsilon}+\varepsilon \mathcal{B} w_{\varepsilon}\right)$ and then take half-sums and half-differences. These reversible steps give the unique finite and summable tail lists. The spectral convergence in Section 3 makes their inputs and Fourier pair Schwartz functions, and (20)-(22) identify the solved equations with all positive-node jets. It remains to bound the correction to the finite interpolant.

### 5.3 Error relative to the finite interpolant

Let $A_{i} e$ be the finite coefficient lists from the arithmetic construction, with no tail columns. They contain the same fixed coefficients as the exact lists, satisfy the finite equations with the truncated target $Y_{f} e$, and obey $\left\|A_{i} e\right\|_{1}<3$ for actual parameter data. Their omitted target residual has norm less than

$$
d=8.2 \cdot 10^{-8} \quad \text { on } f, \quad 10^{-26} \quad \text { on } T .
$$

Because the target appears only on side one, the same bound $d$ applies to each of the sum and difference residuals. The sum of the norms of the two finite trigonometric lists is less than six, so their total tail effect is less than $6 \beta$. The constant columns cancel in the sum because $C_{1}+C_{2}=0$; in the difference their absolute coefficient is $\left|C_{1}-C_{2}\right|=0.012$. Thus valid tail residual bounds are

$$
d_{+}^{\prime}=10^{-26}+6 \beta, \quad d_{-}^{\prime}=10^{-26}+6 \beta+0.012\left(1.3 \cdot 10^{-7}\right) .
$$

Apply the same Schur elimination to the difference between the exact solution and this finite interpolant. From (35)-(36), its sum and difference errors are bounded on the tail by

$$
e_{\varepsilon}^{\prime}=\frac{d_{\varepsilon}^{\prime}+\beta N_{\varepsilon} d}{1-\delta-340 \beta N_{\varepsilon}},
$$

and on the finite unknowns by

$$
e_{\varepsilon}=N_{\varepsilon}\left(d+340 e_{\varepsilon}^{\prime}\right) .
$$

All constants here are rational. Direct rational evaluation gives

|  | $e_{\varepsilon}^{\prime}$ | $e_{\varepsilon}$ |
|---|---|---|
| $\varepsilon=1$ | $<1.800004 \cdot 10^{-9}$ | $<1.179803 \cdot 10^{-5}$ |
| $\varepsilon=-1$ | $<3.360002 \cdot 10^{-9}$ | $<6.122004 \cdot 10^{-6}$. |

Taking half the sum of the two bounds gives the individual estimates (30), completing the proof of Proposition 5.1. It is not necessary that either sum/difference finite bound be below $10^{-5}$ separately; the individual side is controlled by their average. The same observation applies to the difference tail bound. These are the uniform error bounds used by the global sign argument.

## 6 Signs between the interpolation nodes · 节点之间的符号控制

We now pass from exact interpolation to the required signs on the entire half-line. The common mechanism is to remove the value and derivative at a positive interpolation node, so that each desired inequality becomes a comparison of second-order remainders. On the first seven positive-node cells, finite polynomial tests and a Gaussian comparison control these remainders. Farther out, the fixed terms $C_{1} P=-.006 P$ and $C_{2} P=.006 P$ dominate the curvature of all remaining terms, including the infinite correction. Figure 1 shows these two ranges and the stronger intermediate sine-product bound needed to join them.

The comparison by deleted interpolation jets and Bernstein polynomial tests follows the signcertification method of [17, Section 4, especially Section 4.2] and [18, Sections 3.4-3.6 and 5.1-5.3], with the parameter and error bounds established here.

We use the functions $J_{i}=e^{\pi h s} F_{i}$ constructed above and their finite approximations $\widetilde{J}_{i}$. Proposition 5.1 gives

$$
\begin{aligned}
J_{1}(m)=G(m), \quad J_{1}^{\prime}(m)=G^{\prime}(m), \quad & J_{2}(m)=J_{2}^{\prime}(m)=0 \quad(m \in \mathcal{N}), \\
G(s)=Q_{1} z e^{(1-s) / z}, & 0<z \leq Z=.391 .
\end{aligned}
$$

Recall the deleted-jet remainder $U_{m}$ from (26). The exact jets give

$$
\begin{aligned}
G(m+v)-J_{1}(m+v) & =v^{2}\left(U_{m}[G](v)-U_{m}\left[J_{1}\right](v)\right), \\
J_{2}(m+v) & =v^{2} U_{m}\left[J_{2}\right](v) .
\end{aligned}
$$

Thus, away from the node, it is enough to prove $U_{m}\left[J_{1}\right] \leq U_{m}[G]$ and $U_{m}\left[J_{2}\right] \geq 0$. The integral formula in (26) also shows that a bound for $\left|\varphi^{\prime \prime}\right| / 2$ along the segment from $m$ to $m+v$ bounds $\left|U_{m}[\varphi](v)\right|$ by the same number. This is why curvature bounds control the errors without losing the exact contact at a node.

On each side, the coefficient correction has $\ell^{1}$ norm less than $10^{-5}$ on $f$ and $3 \cdot 10^{-9}$ on $T$; the fixed coefficients at zero and the constant coefficient do not change. Each input list in the finite approximation has norm less than 3. The finite norm bounds the Taylor truncation error, and the correction norms control the difference between the exact and finite deleted jets. Adding the finite and correction bounds will also control the remaining curvature in the unbounded range.

![Figure 1](https://cdn.mathpix.com/cropped/0187a861-9838-4dc9-8b17-dca09b5cb501-23.jpg?height=209&width=1146&top_left_y=915&top_left_x=483)

*Figure 1: On the first seven positive-node cells, the finite tests combine with analytic error and Gaussian estimates to prove the signs on [0, 14.5]. Beyond them, the direct sine-product term dominates the curvature of the remaining terms. The larger quadratic lower bound for $P$ on [14.5, 23] joins a uniform bound obtained by periodicity of $P$; the full interpolation functions need not be periodic.*

### 6.1 Curvature and Taylor remainders

For a direct wave after division by $e^{-\pi h s}$, write its exponent as $w_{a}=i \pi t-\pi(k-h)$. For a transformed wave write $w_{b}=i \pi \zeta_{k, h}$, with amplitude $\lambda_{k}$. Set

$$
\begin{gathered}
d_{a}=\left|w_{a}\right|, \quad E_{a}=-\operatorname{Re} w_{a}=\pi(k-h), \\
d_{b}=\left|w_{b}\right|, \quad E_{b}=-\operatorname{Re} w_{b}=\pi\left(k X_{k}-h\right), \\
\ell=\left|\lambda_{k}\right|=\sqrt{X_{k}}, \quad X_{k}=\frac{B}{k^{2}+t^{2}} .
\end{gathered}
$$

Thus $d_{a}=\pi \sqrt{t^{2}+(k-h)^{2}}$ and $d_{b}=\pi \sqrt{h^{2}+(B-2 k h) X_{k}}$. The decay rates $E_{b}$ are strictly positive, and $E_{a} \geq 0$. For a nonnegative row $g$ and a matrix $S$ of folded spectral coefficients, abbreviate $[g, S]=\max _{c} \sum_{j} g_{j}\left|S_{j c}\right|$.
**Lemma 6.1** (Curvature envelopes). Suppose that on each side the finite pole coefficients, indexed by $L$, have norm at most $a_{L}$, and the tail coefficients have norm at most $a_{T}$. The contribution of these coefficients to either $J_{i}$ has half its absolute second derivative bounded by $a_{L} \mathcal{L}\left(s_{0}\right)+a_{T} \mathcal{T}\left(s_{0}\right)$ for every $s \geq s_{0}$, where

| $s_{0}$ | 0 | 1 | 2 | 14.5 | 23 |
|---|---|---|---|---|---|
| $\mathcal{L}\left(s_{0}\right)$ | 1510 | 46 | 14 | .00465 | .000023 |
| $\mathcal{T}\left(s_{0}\right)$ | 26500 | 1160 | 800 | 800 | 800 |

The transformed constant column has half its absolute second derivative at most . 002 per unit coefficient on $s \geq 14.5$.

*Proof.* Twice differentiating a wave gives modulus at most $d_{a}^{2} e^{-s E_{a}}$ on the direct side and $d_{b}^{2} \ell e^{-s E_{b}}$ on the transformed side. The finite pole columns therefore contribute at most

$$
\frac{a_{L}}{2}\left(\left[d_{a}^{2} e^{-s_{0} E_{a}}, M\right]+\left[d_{b}^{2} \ell e^{-s_{0} E_{b}}, M\right]\right), \quad k=H .
$$

The two terms account for the two input lists, each of norm at most $a_{L}$; there is no additional factor of two. The corresponding bound for the transformed constant column is $\left[d_{b}^{2} \ell e^{-s_{0} E_{b}}, V\right] / 2$, with $k=h$. Lemma 4.1 bounds these finite sums. Increasing $s$ can only decrease their nonnegative exponential factors.

For a tail column, the folded total variation is less than 119, uniformly in its node. Since $k=h$, the direct derivative factor $\pi^{2} t^{2}$ is largest at $t=5 / 6$. The transformed factor, apart from a positive constant, is

$$
\left(h^{2}+\left(B-2 h^{2}\right) X\right) \sqrt{X} e^{-\pi(h X-h) s} .
$$

At $s=0$ it is increasing in $X$, so its maximum occurs at $t=0$. For $s \geq 1$, its logarithmic derivative is at most

$$
\frac{3}{2 X}-\pi h s<0 .
$$

Indeed $X \geq B /\left(h^{2}+25 / 36\right)$ and $3\left(h^{2}+25 / 36\right) /(2 B)<\pi h$. Consequently its maximum for $s \geq 1$ occurs at $t=5 / 6$. Half the sum of the direct and transformed bounds is less than 60 times the sum of these two maxima. The finite endpoint evaluations in Lemma 4.1 give the second row of (41). Uniform variation bounds justify differentiation and summation of the tail, so this estimate applies to its whole $\ell^{1}$ coefficient list. $\square$

We first apply these curvature bounds to the difference between the exact and finite deleted jets. The cells of the first seven positive interpolation nodes, and their signed half-gap lengths, are

| $m$ | cell | two values of $y$ |
|---|---|---|
| 1 | [0, 2] | -1, 1 |
| 3 | [2, 3.5] | -1, .5 |
| 4 | [3.5, 5.5] | -.5, 1.5 |
| 7 | [5.5, 8] | -1.5, 1 |
| 9 | [8, 10.5] | -1, 1.5 |
| 12 | [10.5, 12.5] | -1.5, .5 |
| 13 | [12.5, 14.5] | -.5, 1.5 |

Each half-cell is $s=m+y \tau, 0 \leq \tau \leq 1$. The first cell includes $s=0$ : its definition uses positive interpolation nodes, although $P$ itself also vanishes at zero.

**Lemma 6.2** (Accuracy after deleting the jets). Let $T_{i}(\tau)$ be the degree-20 Taylor polynomial (27) for $U_{m}\left[\widetilde{J}_{i}\right](y \tau)$. Uniformly for the cells in (42) and $0 \leq \tau \leq 1$,

$$
\left|U_{m}\left[J_{i}\right](y \tau)-T_{i}(\tau)\right|< \begin{cases}.018, & m=1, y=-1, \\ .003, & m=1, y=1, \\ .00016, & m \geq 3 .\end{cases}
$$

*Proof.* For a wave $e^{w s}, \operatorname{Re} w=-E$ and $|w|=d$, the deleted-jet expansion is

$$
U_{m}\left[e^{w \cdot}\right](v)=e^{w m} w^{2} \sum_{j \geq 0} \frac{(w v)^{j}}{(j+2)!} .
$$

The first term omitted at degree 20 has denominator 23!. For $|v| \leq|y|$, the remaining successive ratios are at most $|y| d / 24$. Hence the remainder is bounded by

$$
g(d, E)=\frac{d^{2}(|y| d)^{21}}{23!} \frac{e^{-m E}}{1-|y| d / 24} .
$$

Here $d_{a}<3$ and $d_{b} \leq \pi(B / h-h)<12$ : for $d_{b}$, use $B-2 k h>0$ and maximize $X_{k}$ at $t=0$. Since $|y| \leq 1.5$, the denominator is positive. Summing the wave bounds gives

$$
3\left(\left[g\left(d_{a}, E_{a}\right), M\right]+\left[\ell g\left(d_{b}, E_{b}\right), M\right]\right)+.006\left(\left[g\left(d_{a}, E_{a}\right), V\right]+\left[\ell g\left(d_{b}, E_{b}\right), V\right]\right),
$$

where $k=H$ for $M$ and $k=h$ for $V$. By Lemma 4.1, this is less than .002 at $m=1$ and . 00001 at the other nodes.

The fixed coefficients cancel in $J_{i}-\widetilde{J}_{i}$. Lemma 6.1, the two correction norms, and (26) bound its deleted-jet contribution. The whole left half-cell at 1 lies in $s \geq 0$, the right half-cell lies in $s \geq 1$, and every later cell lies in $s \geq 2$. Adding the Taylor remainder gives, respectively,

$$
\begin{aligned}
1510 \cdot 10^{-5}+26500 \cdot 3 \cdot 10^{-9}+.002 & =.0171795<.018 \\
46 \cdot 10^{-5}+1160 \cdot 3 \cdot 10^{-9}+.002 & =.00246348<.003 \\
14 \cdot 10^{-5}+800 \cdot 3 \cdot 10^{-9}+.00001 & =.0001524<.00016 .
\end{aligned}
$$

 $\square$

### 6.2 The Gaussian comparison near the first nodes

**Lemma 6.3**. For $G(s)=Q_{1} z e^{(1-s) / z}, z>0$, and every $m, v$,

$$
U_{m}[G](v) \geq Q_{1} e^{(1-m) / z} \begin{cases}(2 z)^{-1}, & v \leq 0 \\ \frac{3 z+v}{6 z^{2}+4 z v+v^{2}}, & v \geq 0\end{cases}
$$

Both bounds have their continuous meaning at $v=0$.
*Proof.* We have $G^{\prime \prime}(s)=Q_{1} z^{-1} e^{(1-s) / z}$. If $v \leq 0$, insert $G^{\prime \prime}(m+t v) \geq G^{\prime \prime}(m)$ into (26). For $v \geq 0$, put $x=v / z$. The function

$$
q(x)=e^{-x}\left(6+4 x+x^{2}\right)-6+2 x
$$

satisfies $q(0)=q^{\prime}(0)=0$ and $q^{\prime \prime}(x)=x^{2} e^{-x} \geq 0$, and therefore is nonnegative. Since

$$
\left(e^{-x}-1+x\right)\left(6+4 x+x^{2}\right)-x^{2}(3+x)=q(x),
$$

division by $x^{2}\left(6+4 x+x^{2}\right)$ and continuity at zero prove the claim. $\square$

**Proposition 6.4** (Global signs). The exact interpolation functions satisfy

$$
J_{1}(s) \leq G(s), \quad J_{2}(s) \geq 0 \quad(s \geq 0) .
$$

*Proof on $0 \leq s \leq 14.5$.* At an interpolation node the assertion follows from (39). Off the node, (40) reduces the assertion to the two deleted-jet comparisons.

On the left half-cell at 1, the polynomial tests (28) give $T_{2}>.05$ and $Q_{1} /(2 Z)-T_{1}>.05$. Since $z \leq Z$, Lemmas 6.2 and 6.3 leave a margin greater than $.05-.018=.032$ for each comparison. On the right half-cell at 1 , the side-two margin is greater than $.01-.003=.007$.

At $m=3$ the displacement satisfies $v \leq .5$. For $v \geq 0$ the rational function $r(z, v)=$ $(3 z+v) /\left(6 z^{2}+4 z v+v^{2}\right)$ decreases in both variables: the numerators of its partial derivatives are respectively $-18 z^{2}-12 z v-v^{2}$ and $-6 z^{2}-6 z v-v^{2}$. Consequently

$$
r(z, v) \geq r(Z, .5)=\frac{836500}{974643}>.8 .
$$

For $v \leq 0,(2 z)^{-1} \geq(2 Z)^{-1}>.8$. Thus $U_{3}[G](v) \geq .8 Q_{1} w$, with $w=e^{-2 / z}$. The tests at 3, followed by (43), give a margin greater than $.0004-.00016=.00024$ for both signs. At each of the remaining nodes in (42), use $U_{m}[G] \geq 0$, which follows from convexity, and the tests $T_{2}>.0004,-T_{1}>.0004$. The same margin applies.

It remains to compare side one on the right half-cell at 1. Here the Gaussian lower bound is rational in $z$, whereas $-T_{1}$ is affine in $z$ on each segment of the containing polytope. Multiplying their comparison by the positive quadratic denominator produces a cubic polynomial. Its four Bernstein coefficients are the reason for the four exceptional tests in (29).

Write $v=\tau \in[0,1]$. Fix any allowed $w, \Delta, r, p$ and any pair $(a, u)$ with $0 \leq u \leq U_{*}$ and $0 \leq a \leq Z u$. Let $A(v), D(v)$ denote $-T_{1}(v)$ at the two endpoints $z=0, Z$. Only the first component of $e=(z, 1, Z w-\Delta, w, a, u, r, p)^{\top}$ changes when $z$ varies in this segment, so

$$
-T_{1}(v)=(1-z / Z) A(v)+(z / Z) D(v) .
$$

This affine interpolation concerns the finite test polynomial on the containing polytope; it does not interpolate the physical exponential data as functions of $z$.

Put $\mathcal{B}(z)=v^{2}+4 z v+6 z^{2}$ and $B_{0}=v^{2}, B_{1}=v^{2}+2 Z v, B_{2}=v^{2}+4 Z v+6 Z^{2}$. By Lemmas 6.2 and 6.3, the desired comparison follows if

$$
Q_{1}(v+3 z)+\mathcal{B}(z)((1-z / Z)(A-.003)+(z / Z)(D-.003)) \geq 0 .
$$

Before the decrease by .003, the four degree-three Bernstein coefficients in $z / Z$ are

$$
\begin{aligned}
& v\left(Q_{1}+v A\right), \\
& Q_{1}(v+Z)+\left(2 B_{1} A+B_{0} D\right) / 3, \\
& Q_{1}(v+2 Z)+\left(B_{2} A+2 B_{1} D\right) / 3, \\
& Q_{1}(v+3 Z)+B_{2} D .
\end{aligned}
$$

These follow by multiplying the quadratic Bernstein coefficients $\left(B_{0}, B_{1}, B_{2}\right)$ by the linear coefficients $(A, D)$ and elevating the linear term $Q_{1}(v+3 z)$ to degree three. They are exactly the expressions in (29), with the first expression multiplied by $v$. On $0 \leq v \leq 1$ we have $0 \leq B_{0} \leq B_{1} \leq B_{2} \leq$ $3.481286<3.5$. After decreasing $A, D$ by .003, the first coefficient is nonnegative, and is greater than $.017 v$ if $v>0$; each of the other three remains greater than $.02-.003 \cdot 3.5=.0095$. The Bernstein basis is nonnegative on [0, 1], proving the claim. At $v=0$ its first coefficient vanishes, but the actual $z>0$ gives a positive weight to at least one of the other coefficients. Also $\mathcal{B}(z)>0$ for the actual $z>0$, so division by $\mathcal{B}(z)$ is legitimate. This completes the comparison on the exceptional half-cell. Equation (40) and the cell coverage prove the assertion through $s=14.5$. $\square$

### 6.3 The sine product and the unbounded range

We next turn the finite midpoint bounds into a lower bound for $P$ between every pair of consecutive zeros.

**Lemma 6.5** (Sine-product lower bound). If $m$ is a nearest zero of $P$ to $s$ and $s \neq m$, then

$$
P(s)>.054(s-m)^{2} .
$$

For $14.5 \leq s \leq 23$, choose a nearest node from \{16, 19, 21\}; if $s \neq m$, then $P(s)>3(s-m)^{2}$.
*Proof.* The residues in $I$ are distinct modulo 36, so every zero $m$ is double, and $P(s) /(s-m)^{2}$ has positive removable value $Q_{m}$ at $m$. On each half-gap from $m$ to an adjacent gap midpoint, this quotient is positive and log-concave. Indeed, the logarithmic second derivative of each ordinary sine-square factor is $-2 \kappa^{2} \csc ^{2}(\kappa(s-a))$. The factor whose zero is divided out contributes

$$
2\left((s-m)^{-2}-\kappa^{2} \csc ^{2}(\kappa(s-m))\right) \leq 0,
$$

using $|\sin x| \leq|x|$. Continuity gives the log-concave extension at $m$. Concavity of the logarithm now bounds the quotient below by the smaller of its two endpoint values.

Lemma 4.1 gives $Q_{m}>.157$, uniformly by periodicity. The lower bounds at the consecutive midpoints in one period are as follows; the quotient uses either adjacent node.

| midpoint | bound | midpoint | bound | midpoint | bound |
|---|---|---|---|---|---|
| .5 | .165 | 10.5 | 1.11 | 23 | 19.08 |
| 2 | .120 | 12.5 | .337 | 26 | 2.34 |
| 3.5 | .054 | 14.5 | 3.13 | 27.5 | .706 |
| 5.5 | .482 | 17.5 | 9.26 | 29.5 | 6.80 |
| 8 | .656 | 20 | 8.19 | 33.5 | 14.1 |

Every entry exceeds or equals .054, with a strict inequality for the actual quotient, proving the global bound. For the specified part of the period, the relevant midpoints are 14.5, 17.5, 20, 23, whose bounds all exceed 3; the node values $Q_{16}, Q_{19}, Q_{21}$ exceed 16. The same half-gap argument therefore gives the stronger bound. $\square$

Completion of the proof of Proposition 6.4. Write $J_{i}=C_{i} P+J_{i}^{0}$. Removing the direct constant column does not change the positive-node jets, since $P(m)=P^{\prime}(m)=0$. For $14.5 \leq s \leq 23$ choose a nearest node as follows: $m=16$ on [14.5, 17.5], $m=19$ on [17.5, 20], and $m=21$ on [20, 23]. Either choice works at an internal tie; at the external endpoints choose 16 at 14.5 and 21 at 23. The entire segment joining $s$ to $m$ then stays in [14.5, 23]. If $s>23$, every nearest node has $m \geq 25$, and the joining segment stays strictly above 23.

The finite pole lists have norm less than $3+10^{-5}<3.01$ on each side, and the tail lists have norm less than $3 \cdot 10^{-9}$. The transformed constant column remains in $J_{i}^{0}$, with coefficient of magnitude .006. Lemma 6.1 therefore bounds $\left|\left(J_{i}^{0}\right)^{\prime \prime}\right| / 2$ throughout the appropriate segment by

$$
K=3.01 q+800 \cdot 3 \cdot 10^{-9}+.006 \cdot .002, \quad q= \begin{cases}.00465, & 14.5 \leq s \leq 23, \\ .000023, & s>23 .\end{cases}
$$

The exact numerical comparisons with the sine-product barrier are

| range | $K$ | $.006 P(s) /(s-m)^{2}$ exceeds | remaining margin |
|---|---|---|---|
| [14.5, 23] | .0140109 | .018 | .0039891 |
| $(23, \infty)$ | .00008363 | .000324 | .00024037 |

for $s \neq m$, by Lemma 6.5. On side two, the zero jets and (26) imply

$$
J_{2}(s)=.006 P(s)+(s-m)^{2} U_{m}\left[J_{2}^{0}\right](s-m) \geq .006 P(s)-K(s-m)^{2} \geq 0 .
$$

On side one, convexity of $G$ and the matching jets give

$$
\begin{aligned}
J_{1}(s) & =-.006 P(s)+G(m)+(s-m) G^{\prime}(m)+(s-m)^{2} U_{m}\left[J_{1}^{0}\right](s-m) \\
& \leq G(s)-.006 P(s)+K(s-m)^{2} \leq G(s) .
\end{aligned}
$$

At a node the inequalities are the exact interpolation identities. The preceding argument treats every later gap, including all nodes outside the finite system, and completes the proof on $[0, \infty)$. $\square$

### 6.4 Normalization and completion of the theorems

Finally $Q_{1} z e^{1 / z}>0$ and, because $s=b|x|^{2}$ and $z^{-1}=\pi(\alpha / b-h)$,

$$
\frac{e^{-\pi h s} G(s)}{Q_{1} z e^{1 / z}}=e^{-\pi \alpha|x|^{2}} .
$$

Thus $f_{\alpha}=F_{1} /\left(Q_{1} z e^{1 / z}\right)$ is the claimed Gaussian minorant for $\alpha \geq 1$. Its Fourier transform is $F_{2} /\left(Q_{1} z e^{1 / z}\right) \geq 0$, and its contact and Fourier-zero conditions follow from the exact positive-node jets. Every nonzero squared-radius coordinate of $A$ or $A^{*}$ belongs to $\mathcal{N}$; the exact positive-node jets therefore supply every contact required by (1). This proves that input for every $\alpha \geq 1$. Lemma 2.1 completes Theorem 1.2 for all $\alpha>0$, and the deduction in Section 2 completes Theorem 1.1.

## A Exact evaluation of the finite certificate · 有限证书的精确计算

This appendix supplies the arithmetic proof of Lemma 4.1. All its quantities retain the definitions in Section 4; the continuous operator and sign arguments remain in Sections 5 and 6.

*Proof of Lemma 4.1.* We give the finite recipes and justify the enclosure arithmetic. They provide a reproducible certificate for every inequality in the lemma; the accompanying Python checker, verification/check_certificate.py, implements exactly these recipes using integers and assertions. No floating-point arithmetic, spatial mesh, Gaussian-parameter subdivision, or frequency quadrature is used.

First form the Laurent coefficients from

$$
\prod_{a \in I}\left(2-e^{-i \pi a / 18} X-e^{i \pi a / 18} X^{-1}\right) .
$$

Ordinary convolution stores degrees $-15, \ldots, 15$; the entries at array indices $15, \ldots, 30$ are $P_{0}, \ldots, P_{15}$. For $p_{j}=P_{j} e^{i \pi t_{j} n}$, compute

$$
Q_{n}=\operatorname{Re} \sum_{j=0}^{15} p_{j}\left(i \pi t_{j}\right)^{2}, \quad D_{n}=\frac{\operatorname{Re} \sum_{j=0}^{15} p_{j}\left(i \pi t_{j}\right)^{3}}{3 Q_{n}} .
$$

The missing factor two from folding cancels the factors 2 and 6 in $P^{\prime \prime}(n)=2 Q_{n}$ and $P^{\prime \prime \prime}(n)=6 Q_{n} D_{n}$, respectively. All node quantities repeat with period 36. Equations (11)-(12) give $M, V$. At a gap midpoint $s=\left(a+a^{\prime}\right) / 2$, the required ratio is evaluated as $4 \operatorname{Re} \sum_{j} V_{j} e^{i \pi t_{j} s} /\left(a^{\prime}-a\right)^{2}$.

Construct $R_{0}, R$ by (23). On each augmented matrix $(I \mp R \mid I)$, use diagonal-order Gauss-Jordan elimination. All pivot intervals exclude zero and meet the stated bounds. The right half encloses the inverse, so its maximum absolute column sum certifies the inverse-norm bounds. Form $A_{i}$ by (25). For the bound on $\left\|A_{i} e\right\|$, the first two columns are combined before taking absolute
values: their norm is a convex function of $z$, so its maximum on $[0, Z]$ occurs at 0 or $Z$. Bound the other column contributions separately using

$$
\left(\left|e_{3}\right|,\left|e_{4}\right|,\left|e_{5}\right|,\left|e_{6}\right|,\left|e_{7}\right|,\left|e_{8}\right|\right) \leq\left(0.0024, W_{*}, Z U_{*}, U_{*}, P_{*}, P_{*}\right) .
$$

Here $|Z w-\Delta| \leq \max \left(Z W_{*}, \Delta_{*}\right)<0.0024$.
For explicit polynomial rows, put $w_{a}=i \pi\left(t_{j}+i(k-h)\right)$ and $w_{b}=i \pi \zeta_{k, h}\left(t_{j}\right)$. For each $(k, S)=(H, M),(h, V)$ start with

$$
a_{0}=w_{a}^{2} e^{m w_{a}} / 2, \quad b_{0}=w_{b}^{2} e^{m w_{b}} \lambda_{k} / 2, \quad a_{r+1}=y w_{a} a_{r} /(r+3), \quad b_{r+1}=y w_{b} b_{r} /(r+3) .
$$

If $A_{i}^{S}$ denotes the rows belonging to $S$, the degree- $r$ row acting on $e$ in $T_{i}$ is the sum over these two matrices and the frequencies of

$$
\operatorname{Re}\left(a_{r}\left(S A_{i}^{S}\right)_{j}+b_{r}\left(S A_{3-i}^{S}\right)_{j}\right) .
$$

Constants in the tests are added to column 2, and a multiple of $w$ to column 4. To produce the exceptional polynomials, substitute $z=0, Z$ in the negative side-one rows by adding column 1 times the chosen endpoint to column 2, then zeroing column 1. Multiplication by $\tau$ or $\tau^{2}$ shifts the power rows.

We use the standard power-to-Bernstein conversion and coefficient range enclosure; see [22, Section 3, equations (9)-(10)]. For a degree- $N$ power-row array $t_{0}, \ldots, t_{N}$, the Bernstein rows are

$$
b_{i}=\sum_{r=0}^{i} \frac{\binom{i}{r}}{\binom{N}{r}} t_{r}, \quad 0 \leq i \leq N .
$$

This follows from $\tau^{r}=\sum_{i=r}^{N}\binom{i}{r}\binom{N}{r}^{-1}\binom{N}{i} \tau^{i}(1-\tau)^{N-i}$. Use $N=20$ for (28) and $N=22$ for (29), padding with zero rows when necessary. For any scalar row $(b, c, l, d, k, j, n, r)$, its exact minimum on $\mathcal{E}$ is

$$
\begin{aligned}
c+Z & \min (b, 0)+W_{*} \min (d+Z l, 0)+\Delta_{*} \min (-l, 0) \\
& +U_{*} \min (0, j, j+Z k)+P_{*}(\min (n, 0)+\min (r, 0)) .
\end{aligned}
$$

Indeed the free $z, w, \Delta, r, p$ coordinates minimize independently, and the triangle $0 \leq u \leq U_{*}$, $0 \leq a \leq Z u$ has vertices $(a, u)=(0,0),\left(0, U_{*}\right),\left(Z U_{*}, U_{*}\right)$. Applying (46) to every Bernstein row gives the displayed tables, since the Bernstein basis is nonnegative and sums to one on [0, 1].

The ordinary table comprises 27 degree- 20 polynomial tests on the 14 signed half-cells: side two on every half-cell and side one on all but the right half-cell at 1. There are 21 Bernstein rows per test. The four exceptional tests have degree at most 22 and use 23 rows each. Thus the sign tables require $27 \cdot 21+4 \cdot 23=659$ row minima, each over the full stated polytope, not values at sampled parameter points.

We finally justify rigorous evaluation of these finite expressions. Represent each real interval by two integers divided by $10^{60}$. After addition, multiplication, division, and integer powers, round the lower endpoint downward and the upper endpoint upward. Multiplication takes the minimum and maximum of all four endpoint products. Reciprocal endpoints are reversed, and reciprocation is performed only when zero is excluded. Square roots are enclosed by integer square roots of the scaled endpoints; a negative lower endpoint is clipped to zero only when the quantity being square-rooted is known nonnegative. Complex intervals are rectangles with these real component intervals. For minima and maxima, apply the operation separately to lower and upper endpoints. These operations enclose their exact real or complex results, regardless of dependencies among arguments.

The interval for $\pi$ is

$$
3.14159265358979323846264338327950288419716939937510+\left[0,10^{-50}\right] .
$$

It is checked using $16 \arctan (1 / 5)-4 \arctan (1 / 239)$ and the alternating series through power 81. The total omitted absolute error is less than $16 /\left(83 \cdot 5^{83}\right)+4 /\left(83 \cdot 239^{83}\right)<10^{-58}$; the Machin identity follows directly from the tangent addition formula and the angles' location in $(0, \pi / 2)$. To enclose $e^{w}$, divide $w$ by 1024, checking $|w / 1024| \leq 1$. Sum its Taylor terms through degree 60, add $\left[-10^{-60}, 10^{-60}\right]$ to each real component used, then square ten times. The omitted complex-modulus error is at most $2 / 61!<10^{-60}$, so this process encloses $e^{w}$. Integer phase arguments for $e^{i \pi n / 18}$ are reduced modulo 36.

Interval Gauss-Jordan elimination is sound by induction: each exact pivot lies in its computed interval, each allowed division preserves inclusion, and each subsequent row operation does likewise. Entries known algebraically to be zero or one after an elimination step may be set to those exact values. Thus no approximate inverse is silently treated as exact. Each threshold comparison made by the checker's lt helper compares the upper endpoint of the smaller quantity with the lower endpoint of the larger; separate assertions enforce the interval, type, pivot, and range preconditions. Every asserted strict comparison succeeds with this fixed precision. This certifies the finite inequalities in the lemma. $\square$

## References

- [1] Serge Bernstein. Sur les fonctions absolument monotones. Acta Mathematica, 52:1-66, 1929. doi:10.1007/BF02592679.
- [2] Emanuel Carneiro, Friedrich Littmann, and Jeffrey D. Vaaler. Gaussian subordination for the Beurling-Selberg extremal problem. Transactions of the American Mathematical Society, 365(7):3493-3534, 2013. doi:10.1090/S0002-9947-2013-05716-9.
- [3] J. W. S. Cassels. On a problem of Rankin about the Epstein zeta-function. Proceedings of the Glasgow Mathematical Association, 4(2):73-80, 1959. See corrigendum, volume 6 (1963), page 116, and the 1964 corrections by Ennola and Diananda. doi:10.1017/S2040618500033906.
- [4] J. W. S. Cassels. Corrigendum. Proceedings of the Glasgow Mathematical Association, 6(2):116, 1963. Corrigendum to "On a problem of Rankin about the Epstein zeta-function". doi:10.1017/S2040618500034833.
- [5] Henry Cohn and Matthew de Courcy-Ireland. The Gaussian core model in high dimensions. Duke Mathematical Journal, 167(13):2417-2455, 2018. doi:10.1215/00127094-2018-0018.
- [6] Henry Cohn and Noam Elkies. New upper bounds on sphere packings I. Annals of Mathematics, 157(2):689-714, 2003. doi:10.4007/annals.2003.157.689.
- [7] Henry Cohn and Abhinav Kumar. Universally optimal distribution of points on spheres. Journal of the American Mathematical Society, 20(1):99-148, 2007. doi:10.1090/S0894-0347-06-00546-7.
- [8] Henry Cohn, Abhinav Kumar, Stephen D. Miller, Danylo Radchenko, and Maryna Viazovska. Universal optimality of the $E_{8}$ and Leech lattices and interpolation formulas. Annals of Mathematics, 196(3):983-1082, 2022. doi:10.4007/annals.2022.196.3.3.

- [9] Henry Cohn and Stephen D. Miller. Some properties of optimal functions for sphere packing in dimensions 8 and 24, 2016. Version 1, March 15, 2016. https://arxiv.org/abs/1603.04759v1.
- [10] P. H. Diananda. Notes on two lemmas concerning the Epstein zeta-function. Proceedings of the Glasgow Mathematical Association, 6(4):202-204, 1964. doi:10.1017/S2040618500035036.
- [11] M. J. Dubourdieu. Sur un théorème de M. S. Bernstein relatif à la transformation de Laplace-Stieltjes. Compositio Mathematica, 7:96-111, 1940. https://www.numdam.org/item/CM_1940__7__96_0/.
- [12] Veikko Ennola. A lemma about the Epstein zeta-function. Proceedings of the Glasgow Mathematical Association, 6(4):198-201, 1964. doi:10.1017/S2040618500035024.
- [13] Markus Faulhuber, Irina Shafkulovska, and Ilia Zlotnikov. A note on energy minimization in dimension 2. Proceedings of the American Mathematical Society, Series B, 11:664-679, 2024. doi:10.1090/bproc/247.
- [14] Douglas P. Hardin and Nathaniel J. Tenpas. Universally optimal periodic configurations in the plane. Discrete Analysis, 2025. Paper No. 26, 63 pp. doi:10.19086/da.144978.
- [15] Thomas Leblé. The hexagonal lattice is universally locally optimal, 2025. Version 1, submitted November 5, 2025. https://arxiv.org/abs/2511.03353v1.
- [16] Hugh L. Montgomery. Minimal theta functions. Glasgow Mathematical Journal, 30(1):75-85, 1988. doi:10.1017/S0017089500007047.
- [17] OpenAI. A sharp Fourier certificate for planar circle packing. OpenAI Math Release preprint OAI:A-sharp-Fourier-certificate-for-planar-circle-packing-September-23-2026, 2026.
- [18] OpenAI. Universal optimality of the triangular lattice. OpenAI Math Release preprint OAI:Universal-optimality-of-the-triangular-lattice-September-23-2026, 2026.
- [19] Danylo Radchenko and Maryna Viazovska. Fourier interpolation on the real line. Publications Mathématiques de l'IHÉS, 129:51-81, 2019. doi:10.1007/s10240-018-0101-z.
- [20] R. A. Rankin. A minimum problem for the Epstein zeta-function. Proceedings of the Glasgow Mathematical Association, 1(4):149-158, 1953. doi:10.1017/S2040618500035668.
- [21] Naser Talebizadeh Sardari. Higher Fourier interpolation on the plane, 2021. Version 2, May 4, 2021. https://arxiv.org/abs/2102.08753v2.
- [22] Jihad Titi and Jürgen Garloff. Matrix methods for the tensorial Bernstein form. Applied Mathematics and Computation, 346:254-271, 2019. doi:10.1016/j.amc.2018.08.049.
- [23] D. V. Widder. Necessary and sufficient conditions for the representation of a function as a Laplace integral. Transactions of the American Mathematical Society, 33(4):851-892, 1931. doi:10.1090/S0002-9947-1931-1501621-6.
