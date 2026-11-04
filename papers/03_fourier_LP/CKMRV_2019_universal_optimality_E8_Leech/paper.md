---
title: "Universal optimality of the E₈ and Leech lattices and interpolation formulas"
author: ["Henry Cohn", "Abhinav Kumar", "Stephen D. Miller", "Danylo Radchenko", "Maryna Viazovska"]
---

Henry Cohn · Abhinav Kumar · Stephen D. Miller · Danylo Radchenko · Maryna Viazovska

[原版 PDF](source.pdf) · [全部论文](../../../library.md)

Universal optimality of the $E_{8}$ and Leech lattices and interpolation formulas

> [!abstract] Abstract
> We prove that the $E_{8}$ root lattice and the Leech lattice are universally optimal among point configurations in Euclidean spaces of dimensions 8 and 24, respectively. In other words, they minimize energy for every potential function that is a completely monotonic function of squared distance (for example, inverse power laws or Gaussians), which is a strong form of robustness not previously known for any configuration in more than one dimension. This theorem implies their recently shown optimality as sphere packings, and broadly generalizes it to allow for long-range interactions.
>
> The proof uses sharp linear programming bounds for energy. To construct the optimal auxiliary functions used to attain these bounds, we prove a new interpolation theorem, which is of independent interest. It reconstructs a radial Schwartz function $f$ from the values and radial derivatives of $f$ and its Fourier transform $\widehat{f}$ at the radii $\sqrt{2 n}$ for integers $n \geq 1$ in $\mathbb{R}^{8}$ and $n \geq 2$ in $\mathbb{R}^{24}$. To prove this theorem, we construct an interpolation basis using integral transforms of quasimodular forms, generalizing Viazovska’s work on sphere packing and placing it in the context of a more conceptual theory.

> [!note]- Original contents · PDF page numbers
> - 1. Introduction ..... 2
> - 2. Preliminaries and background on modular forms ..... 19
> - 3. Functional equations and the group algebra $\mathbb{C}\left[\mathrm{PSL}_{2}(\mathbb{Z})\right]$ ..... 28
> - 4. Solutions of functional equations and modular form kernels ..... 43
> - 5. Proof of the interpolation formula ..... 63
> - > [!note]- Source note
> Miller’s research was supported by National Science Foundation grants CNS-1526333 and CNS-1815562, and Viazovska’s research was supported by Swiss National Science Foundation project 184927. The authors thank the Rutgers Office of Advanced Research Computing for their computational support and resources. © 2022 by the authors. This paper may be reproduced, in its entirely, for noncommercial purposes.
> - 6. Positivity of kernels and universal optimality ..... 81
> - 7. Generalizations and open questions ..... 93
> - Acknowledgements ..... 96
> - References ..... 97

## 1. Introduction

What is the best way to arrange a discrete set of points in $\mathbb{R}^{d}$ ? Of course the answer depends on the objective: there are many different ways to measure the quality of a configuration for interpolation, quadrature, discretization, error correction, or other problems. A configuration that is optimal for one purpose will often be good for others, but usually not optimal for them as well. Those that optimize many different objectives simultaneously play a special role in mathematics. In this paper, we prove a broad optimality theorem for the $E_{8}$ and Leech lattices, via a new interpolation formula for radial Schwartz functions. Our results help characterize the exceptional nature of these lattices. (See \[22\] and \[18\] for their definitions and basic properties.)

### 1.1. Potential energy minimization

One particularly fruitful family of objectives to optimize is energy under different potential functions. Given a potential function $p:(0, \infty) \rightarrow \mathbb{R}$, we define the potential energy of a finite subset $\mathcal{C}$ of $\mathbb{R}^{d}$ to be

$$
\sum_{\substack{x, y \in \mathcal{C} \\ x \neq y}} p(|x-y|),
$$

where $|\cdot|$ is the Euclidean norm (note that we include each pair of points twice, which differs from the convention in physics). Our primary interest is in infinite sets $\mathcal{C}$, for which potential energy requires renormalization because the double sum often diverges. Define a point configuration, or just configuration, $\mathcal{C}$ to be a nonempty, discrete, closed subset of $\mathbb{R}^{d}$ (i.e., every ball in $\mathbb{R}^{d}$ contains only finitely many points of $\mathcal{C}$ ). We say $\mathcal{C}$ has density $\rho$ if

$$
\lim _{r \rightarrow \infty} \frac{\left|\mathcal{C} \cap B_{r}^{d}(0)\right|}{\operatorname{vol}\left(B_{r}^{d}(0)\right)}=\rho,
$$

where $B_{r}^{d}(0)$ denotes the closed ball of radius $r$ about 0 in $\mathbb{R}^{d}$. For such a set, we can renormalize the energy by considering the average energy per particle, as follows.

**Definition 1.1**. Let $p:(0, \infty) \rightarrow \mathbb{R}$ be any function. The lower $p$-energy of a point configuration $\mathcal{C}$ in $\mathbb{R}^{d}$ is

$$
E_{p}(\mathcal{C}):=\liminf _{r \rightarrow \infty} \frac{1}{\left|\mathcal{C} \cap B_{r}^{d}(0)\right|} \sum_{\substack{x, y \in \mathcal{C} \cap B_{r}^{d}(0) \\ x \neq y}} p(|x-y|) .
$$

If the limit of the above quantity exists, and not just its limit inferior, then we call $E_{p}(\mathcal{C})$ the $p$-energy of $\mathcal{C}$ (and say that its $p$-energy exists). We allow the possibility that the energy may be $\pm \infty$.

The simplest case is when the configuration is a lattice $\Lambda$, i.e., the $\mathbb{Z}$-span of a basis of $\mathbb{R}^{d}$. In that case, it has density

$$
\frac{1}{\operatorname{vol}\left(\mathbb{R}^{d} / \Lambda\right)}
$$

and $p$-energy

$$
\sum_{x \in \Lambda \backslash\{0\}} p(|x|),
$$

assuming this sum is absolutely convergent. More generally, a periodic configuration is the union of finitely many orbits under the translation action of some lattice, i.e., the union of pairwise disjoint translates $\Lambda+v_{j}$ of a lattice $\Lambda$, with $1 \leq j \leq N$. Such a configuration has density

$$
\frac{N}{\operatorname{vol}\left(\mathbb{R}^{d} / \Lambda\right)}
$$

and $p$-energy

$$
\frac{1}{N} \sum_{j, k=1}^{N} \sum_{x \in \Lambda \backslash\left\{v_{k}-v_{j}\right\}} p\left(\left|x+v_{j}-v_{k}\right|\right),
$$

again assuming absolute convergence. Many important configurations are periodic, but others are not, and we do not assume periodicity in our main theorems.

Typically we take the potential function $p$ to be decreasing, and we envision the points of $\mathcal{C}$ as particles subject to a repulsive force. Our framework is purely classical and does not incorporate quantum effects; thus, we should not think of the particles as atoms. However, classical models have other applications \[5\], such as describing mesoscale materials. Our goal is then to arrange these particles so as to minimize their $p$-energy, subject to maintaining a fixed density. ${ }^{1}$ More precisely, we compare with the lower $p$-energies of other configurations:

**Definition 1.2**. Let $\mathcal{C}$ be a point configuration in $\mathbb{R}^{d}$ with density $\rho$, where $\rho>0$, and let $p:(0, \infty) \rightarrow \mathbb{R}$ be any function. We say that $\mathcal{C}$ minimizes energy for $p$ if its $p$-energy $E_{p}(\mathcal{C})$ exists and every configuration in $\mathbb{R}^{d}$ of density $\rho$ has lower $p$-energy at least $E_{p}(\mathcal{C})$. We also call $\mathcal{C}$ a ground state for $p$.

In certain contrived cases it is easy to determine the minimal energy. For example, if $p$ vanishes at the square roots of positive integers and is nonnegative elsewhere, then $\mathbb{Z}^{d}$ clearly minimizes $p$-energy. However, rigorously determining ground states seems hopelessly difficult in general, because of the complexity of analyzing long-range interactions. This issue arises in physics and materials science as the crystallization problem \[3, 47\]: how can we understand why particles so often arrange themselves periodically at low temperatures? Even the simplest mathematical models of crystallization are enormously subtle, and surprisingly little has been proved about them.

Two important classes of potential functions are inverse power laws $r \mapsto$ $1 / r^{s}$ with $s>0$ and Gaussians $r \mapsto e^{-\alpha r^{2}}$ with $\alpha>0$. Inverse power laws are special because they are homogeneous, which implies that their ground states are scale-free: if $\mathcal{C}$ is a ground state in $\mathbb{R}^{d}$ with density 1, then $\rho^{-1 / d} \mathcal{C}$ is a ground state with density $\rho$. Gaussians lack this property, and the shape of their ground states may depend on density (see, for example, \[16\]). In applications, Gaussian potential functions are typically used to approximate effective potential functions for more complex materials. For example, for a dilute solution of polymer chains in an athermal solvent, Gaussians describe the effective interaction between the centers of mass of the polymers (see Sections 3.4 and 3.5 of \[33\]). Point particles with Gaussian interactions are known as the Gaussian core model in physics \[50\].

Both inverse power laws and Gaussians arise naturally in number theory (see, for example, \[36\] and \[44\]). Given a lattice $\Lambda$ in $\mathbb{R}^{d}$, its Epstein zeta

> [!note]- Source note
> ${ }^{1}$ Fixing the density prevents the particles from minimizing energy by receding to infinity. If fixing the density seems unphysical, we could instead impose a chemical potential that penalizes decreasing the density of the configuration, to account for exchange with the external environment. That turns out to be equivalent, in the sense that one can achieve any desired density by choosing an appropriate chemical potential. Specifically, the chemical potential is a Lagrange multiplier that converts the density-constrained optimization problem to an unconstrained problem. This approach is called the grand canonical ensemble, and it is typically set up for finite systems before taking a thermodynamic limit. See, for example, Section 1.2.1(c) and Theorem 3.4.6 in \[41\].

function is defined by

$$
\zeta_{\Lambda}(s)=\sum_{x \in \Lambda \backslash\{0\}} \frac{1}{|x|^{2 s}}
$$

for $\operatorname{Re}(s)>d / 2$ (and by analytic continuation for all $s$ except for a pole at $s=d / 2$ ), and its theta series is defined by

$$
\Theta_{\Lambda}(z)=\sum_{x \in \Lambda} e^{\pi i z|x|^{2}}
$$

for $\operatorname{Im}(z)>0$. Then the energy of $\Lambda$ under $r \mapsto 1 / r^{s}$ is $\zeta_{\Lambda}(s / 2)$ when $s>d$, while its energy under $r \mapsto e^{-\alpha r^{2}}$ is $\Theta_{\Lambda}(i \alpha / \pi)-1$. In other words, minimizing energy among lattices amounts to seeking extreme values for number-theoretic special functions. The restriction to lattices makes this problem much more tractable than the crystallization problem, but it remains difficult. The answer is known in certain special cases, such as sufficiently large $s$ when $d \leq 8$ (see \[42\]), but the only cases in which the answer was previously known for all $s$ and $\alpha$ were one or two dimensions \[36\].

Energy minimization also generalizes the sphere packing problem in $\mathbb{R}^{d}$, in which we wish to maximize the minimal distance between neighboring particles while fixing the particle density. (Centering non-overlapping spheres at the particles then yields a densest sphere packing.) One simple way to see why is to pick a constant $r_{0}$ and use the potential function

$$
p(r)= \begin{cases}0 & \text { if } r \geq r_{0}, \text { and } \\ 1 & \text { if } 0<r<r_{0} .\end{cases}
$$

Then the $p$-energy of a periodic configuration vanishes if and only if the configuration has minimal distance at least $r_{0}$. More generally, we can use a steep potential function such as $r \mapsto 1 / r^{s}$ with $s$ large (or, similarly, $r \mapsto e^{-\alpha r^{2}}$ with $\alpha$ large). As $s \rightarrow \infty$, the contribution to energy from short distances becomes increasingly important, and in the limit minimizing energy requires maximizing the minimal distance. In many cases, the ground state will be slightly distorted at any finite $s$, compared with the limit as $s \rightarrow \infty$. For example, that seems to happen in five or seven dimensions \[16\]. However, the $E_{6}$ root lattice in $\mathbb{R}^{6}$ appears to minimize energy for all sufficiently large $s$, provably among lattices \[42\] and perhaps among all configurations \[16\].

### 1.2. Universal optimality

In contrast to the sphere packing problem, even one-dimensional energy minimization is not easy to analyze. Ventevogel and Nijboer \[52\] proved that the integer lattice $\mathbb{Z}$ in $\mathbb{R}$ minimizes energy for every completely monotonic function of squared distance, i.e., every function of the form $r \mapsto g\left(r^{2}\right)$ with $g$ completely monotonic. Recall that a function $g:(0, \infty) \rightarrow \mathbb{R}$ is completely monotonic if it is infinitely differentiable and satisfies the inequalities $(-1)^{k} g^{(k)} \geq 0$ for all $k \geq 0$. In other words, $g$ is nonnegative, weakly decreasing, convex, and so on. For example, inverse power laws are completely monotonic, as are decreasing exponential functions. By Bernstein’s theorem \[48, Theorem 9.16\], every completely monotonic function $g:(0, \infty) \rightarrow \mathbb{R}$ can be written as a convergent integral

$$
g(r)=\int e^{-\alpha r} d \mu(\alpha)
$$

for some measure $\mu$ on $[0, \infty)$. Equivalently, the completely monotonic functions of squared distance are the cone spanned by the Gaussians and the constant function 1. For example, inverse power laws can be obtained via

$$
\frac{1}{r^{s}}=\int_{0}^{\infty} e^{-\alpha r^{2}} \frac{\alpha^{s / 2-1}}{\Gamma(s / 2)} d \alpha
$$

with $s>0$. By contrast, Ventevogel and Nijboer showed that $\mathbb{Z}$ does not minimize energy for the potential function $r \mapsto 1 /\left(16+r^{4}\right)$, which is not a completely monotonic function of squared distance.

It follows from Bernstein’s theorem that if a periodic configuration is a ground state for every Gaussian, then the same is true for every completely monotonic function of squared distance (by monotone convergence, because the potential is an increasing limit of weighted sums of finitely many Gaussians). Following Cohn and Kumar \[14\], who gave a different proof of optimality in one dimension, we call such a configuration universally optimal:

**Definition 1.3**. Let $\mathcal{C}$ be a point configuration in $\mathbb{R}^{d}$ with density $\rho$, where $\rho>0$. We say $\mathcal{C}$ is universally optimal if it minimizes $p$-energy whenever $p:(0, \infty) \rightarrow \mathbb{R}$ is a completely monotonic function of squared distance.

Note that the role of density in this definition is purely bookkeeping. If $\mathcal{C}$ is a universal optimum in $\mathbb{R}^{d}$ with density 1 , then $\rho^{-1 / d} \mathcal{C}$ is a universal optimum with density $\rho$ for any $\rho>0$, because the set of completely monotonic functions is invariant under rescaling the input variable. We can also reformulate universal optimality by fixing a Gaussian and varying the density: a periodic configuration $\mathcal{C}$ in $\mathbb{R}^{d}$ with density 1 is universally optimal if and only if for every $\rho>0$, the configuration $\rho^{-1 / d} \mathcal{C}$ is a ground state for $r \mapsto e^{-\pi r^{2}}$. This perspective on the Gaussian core model is common in the physics literature, such as \[50\], because varying the density of particles governed by a fixed interaction is a common occurrence in physics, while changing how they interact is more exotic.

It might seem more natural to use completely monotonic functions of distance, rather than squared distance, but squared distance turns out to be a better choice (for example, in allowing Gaussians). One can check that every completely monotonic function of distance is also a completely monotonic function of squared distance; equivalently, if $r \mapsto g\left(r^{2}\right)$ is completely monotonic, then so is $g$ itself. ${ }^{2}$ Thus, using squared distance strengthens the definition.

When a configuration is universally optimal, it has an extraordinary degree of robustness: it remains optimal for a broad range of potential functions, rather than depending on the specific potential. Numerical studies of energy minimization indicate that universal optima are rare \[16\], and this special property highlights their importance across different fields.

Before the present paper, no examples of universal optima in $\mathbb{R}^{d}$ with $d>1$ had been rigorously proved. In fact, for $d>1$ no proof was known of a ground state for any inverse power law or similarly natural repulsive potential function. The most noteworthy theorem we are aware of along these lines is a proof by Theil \[51\] of crystallization for certain Lennard-Jones-type potentials in $\mathbb{R}^{2}$. However, the potentials analyzed by Theil are attractive at long distances, and the proof makes essential use of this attraction.

Despite the lack of proof, the $A_{2}$ root lattice (i.e., the hexagonal lattice) is almost certainly universally optimal in $\mathbb{R}^{2}$. It is known to be universally optimal among lattices \[36\], and proving its universal optimality in full generality is an important open problem.

The case of three dimensions is surprisingly tricky even to describe. For the potential function $r \mapsto e^{-\pi r^{2}}$, the appropriately scaled face-centered cubic lattice is widely conjectured to be optimal among lattices of density $\rho$ as long as $\rho \leq 1$, while the body-centered cubic lattice is conjectured to be optimal when $\rho \geq 1$. At density 1, they have the same energy by Poisson summation, because they are dual to each other. However, one can sometimes lower the energy by moving beyond lattices: Stillinger \[50\] applied Maxwell’s double tangent construction to obtain a small neighborhood around density 1, namely (0.99899854 . . . , 1.00100312 . . .), in which phase coexistence between these lattices improves upon both of them by a small amount. Specifically, at density 1 phase coexistence lowers the energy by approximately 0.0004%, in a way that seemingly cannot be achieved exactly by any periodic configuration. Thus, the behavior of the Gaussian core model in three dimensions is more complex than one might expect from the case of lattices. Even guessing the ground states on the basis of simulations is far from straightforward, and proofs seem to be well beyond present-day mathematics.

In contrast, we completely resolve the cases of eight and twenty-four dimensions, as conjectured in \[14\]:

> [!note]- Source note
> ${ }^{2}$ That is, if $p$ is completely monotonic on $(0, \infty)$, then so is $r \mapsto p\left(r^{1 / 2}\right)$. More generally, if $p$ and $q^{\prime}$ are both completely monotonic functions, then so is the composition $p \circ q$. The reason is that if one computes the $k$-th derivative $(p \circ q)^{(k)}$, for example using Faà di Bruno’s formula, then each term has sign $(-1)^{k}$, as desired.

**Theorem 1.4**. The $E_{8}$ root lattice and the Leech lattice are universally optimal in $\mathbb{R}^{8}$ and $\mathbb{R}^{24}$, respectively. Furthermore, they are unique among periodic configurations, in the following sense. Let $\mathcal{C}$ be $E_{8}$ or the Leech lattice, and let $\mathcal{C}^{\prime}$ be any periodic configuration in the same dimension with the same density. If there exists a completely monotonic function of squared distance $p$ such that $E_{p}\left(\mathcal{C}^{\prime}\right)=E_{p}(\mathcal{C})<\infty$, then $\mathcal{C}^{\prime}$ is isometric to $\mathcal{C}$.

Of course, the uniqueness assertion cannot hold among all configurations, because removing a single particle changes neither the density nor the energy. Uniqueness also trivially fails when $p$ decays slowly enough that $E_{p}(\mathcal{C})=$ $\infty$, because universal optimality then implies that $E_{p}\left(\mathcal{C}^{\prime}\right)=\infty$ for every $\mathcal{C}^{\prime}$. One could attempt to renormalize a divergent potential (analogously to the analytic continuation of the Epstein zeta function), but we will not address that possibility. See \[26\] and \[44\] for more information about renormalization.

Even for lattices, Theorem 1.4 has numerous consequences, including extreme values of the theta and Epstein zeta functions. For another application, consider a flat torus $T=\mathbb{R}^{d} / \Lambda$, where $\Lambda$ is a lattice in $\mathbb{R}^{d}$. The height of $T$ is a regularization of $-\log \operatorname{det} \Delta_{T}$, where $\Delta_{T}$ is the Laplacian on $T$ (see \[6\] or \[44\]). If $T$ has volume 1, then the height is a constant depending only on $d$ plus

$$
\lim _{s \rightarrow d / 2}\left(\pi^{-d / 2} \Gamma(d / 2) \zeta_{\Lambda}(s)-\frac{1}{s-d / 2}\right),
$$

by Theorem 2.3 in \[6\]. Thus, if $\Lambda$ is universally optimal, then $T$ minimizes height among all flat $d$-dimensional tori of fixed volume. The minimal height was previously known only when $d=1$ (trivial), $d=2$ (due to Osgood, Phillips, and Sarnak \[39\]), and $d=3$ (due to Sarnak and Strömbergsson \[44\]), to which we can now add $d=8$ and $d=24$, as conjectured in \[44\]:

**Corollary 1.5**. Let $d$ be 8 or 24, and let $\Lambda_{d}$ be $E_{8}$ or the Leech lattice, accordingly. Among all lattices $\Lambda$ in $\mathbb{R}^{d}$ with determinant 1 , the minimum value of $\zeta_{\Lambda}(s)$ for each $s \in(0, \infty) \backslash\{d / 2\}$ is achieved when $\Lambda=\Lambda_{d}$, as is the minimum value of $\Theta_{\Lambda}(i t)$ for each $t>0$. Furthermore, $\mathbb{R}^{d} / \Lambda_{d}$ has the smallest height among all $d$-dimensional flat tori of volume 1 . For each of these optimization problems, $\Lambda_{d}$ is the unique optimal lattice with determinant 1, up to isometry.

Optimality and uniqueness for $\zeta_{\Lambda}(s)$ with $s>d / 2$ and for $\Theta_{\Lambda}(i t)$ follow from Theorem 1.4, as does optimality for the height. To deal with $0<s<d / 2$ and to prove uniqueness (as well as optimality) for the height, we can use the formula

$$
\begin{aligned}
\pi^{-s} \Gamma(s) \zeta_{\Lambda}(s)= & \int_{1}^{\infty}\left(\Theta_{\Lambda}(i t)-1\right) t^{s-1} d t-\frac{1}{s} \\
& +\int_{1}^{\infty}\left(\Theta_{\Lambda^{*}}(i t)-1\right) t^{d / 2-s-1} d t+\frac{1}{s-d / 2}
\end{aligned}
$$

(see, for example, equation (42) in \[44\]) to reduce to the case of $\Theta(i t)$, because $\Lambda_{d}^{*}=\Lambda_{d}$. Note also that Corollary 1.5 and the functional equation for the Epstein zeta function imply that $\zeta_{\Lambda}(s)$ is minimized at $\Lambda=\Lambda_{d}$ when $s<0$ and $\lfloor s\rfloor$ is even, and maximized when $s<0$ and $\lfloor s\rfloor$ is odd.

Although this corollary was not previously known, it is in principle more tractable than Theorem 1.4, because the lattice hypothesis reduces these assertions to optimization problems in a fixed, albeit large, number of variables.

### 1.3. Linear programming bounds

Our impetus for proving Theorem 1.4 was Viazovska’s solution of the sphere packing problem in eight dimensions \[53\], as well as our extension to twenty-four dimensions \[15\]. These papers proved conjectures of Cohn and Elkies \[12\] about the existence of certain special functions, which imply sphere packing optimality via linear programming bounds. The underlying analytic techniques are by no means limited to sphere packing, and they intrinsically take into account long-range interactions. In particular, by combining the approach of Cohn and Elkies with techniques originated by Yudin \[56\], Cohn and Kumar \[14\] extended this framework of linear programming bounds to potential energy minimization in Euclidean space. To prove Theorem 1.4, we prove Conjecture 9.4 in \[14\] for eight and twenty-four dimensions. (The case of two dimensions remains open.) As a corollary of our construction, we also obtain the values at the origin of the optimal auxiliary functions in these bounds, which agree with Conjecture 6.1 in \[17\].

Recall that linear programming bounds work as follows (see \[9, 10\] for further background). A Schwartz function $f: \mathbb{R}^{d} \rightarrow \mathbb{C}$ is an infinitely differentiable function such that for all $c>0$, the function $f(x)$ and all its partial derivatives of all orders decay as $O\left(|x|^{-c}\right)$ as $|x| \rightarrow \infty$. We normalize the Fourier transform by

$$
\widehat{f}(y)=\int_{\mathbb{R}^{d}} f(x) e^{-2 \pi i\langle x, y\rangle} d x,
$$

where $\langle\cdot, \cdot\rangle$ denotes the standard inner product on $\mathbb{R}^{d}$. Then linear programming bounds for energy amount to the following proposition:

**Proposition 1.6**. Let $p:(0, \infty) \rightarrow[0, \infty)$ be any function, and suppose $f: \mathbb{R}^{d} \rightarrow \mathbb{R}$ is a Schwartz function. If $f(x) \leq p(|x|)$ for all $x \in \mathbb{R}^{d} \backslash\{0\}$ and $\widehat{f}(y) \geq 0$ for all $y \in \mathbb{R}^{d}$, then every point configuration in $\mathbb{R}^{d}$ with density $\rho$ has lower $p$-energy at least $\rho \widehat{f}(0)-f(0)$.

In other words, we can certify a lower bound for $p$-energy by exhibiting an auxiliary function $f$ satisfying specific inequalities. There is no reason to believe a sharp lower bound can necessarily be certified in this way. Indeed, in most cases the certifiable bounds seem to be strictly less than the true ground state energy, and the gap between them can be large when the potential function is steep. For example, for configurations of density 1 in $\mathbb{R}^{3}$ under the Gaussian potential function $r \mapsto e^{-\alpha r^{2}}$, the best linear programming bound known (obtained by applying the constructions from \[1\] to potential energy) is roughly 3.59% less than the lowest energy known when $\alpha=\pi$, and 15.4% less when $\alpha=2 \pi$. Nevertheless, this technique suffices to prove Theorem 1.4.

Cohn and Kumar \[14, Proposition 9.3\] proved Proposition 1.6 for the special case of periodic configurations $\mathcal{C}$. Since the proof is short and motivates much of what we do in this paper, we include it here. The proof uses the Poisson summation formula

$$
\sum_{x \in \Lambda} f(x+v)=\frac{1}{\operatorname{vol}\left(\mathbb{R}^{d} / \Lambda\right)} \sum_{y \in \Lambda^{*}} \widehat{f}(y) e^{2 \pi i\langle v, y\rangle},
$$

which holds when $f: \mathbb{R}^{d} \rightarrow \mathbb{C}$ is a Schwartz function, $v \in \mathbb{R}^{d}, \Lambda$ is a lattice in $\mathbb{R}^{d}$, and

$$
\Lambda^{*}=\left\{y \in \mathbb{R}^{d}:\langle x, y\rangle \in \mathbb{Z} \text { for all } x \in \Lambda\right\}
$$

is its dual lattice.

> [!proof]- Proof of Proposition 1
> 6 for periodic configurations. Because $\mathcal{C}$ is periodic, we can write it as the disjoint union of $\Lambda+v_{j}$ for $1 \leq j \leq N$, where $\Lambda$ is a lattice and $v_{1}, \ldots, v_{N} \in \mathbb{R}^{d}$. Then the inequality between $f$ and $p$ and the formula (1.1) for energy yield the lower bound
>
> $$
> \begin{aligned}
> E_{p}(\mathcal{C}) & =\frac{1}{N} \sum_{j, k=1}^{N} \sum_{x \in \Lambda \backslash\left\{v_{k}-v_{j}\right\}} p\left(\left|x+v_{j}-v_{k}\right|\right) \\
> & \geq \frac{1}{N} \sum_{j, k=1}^{N} \sum_{x \in \Lambda \backslash\left\{v_{k}-v_{j}\right\}} f\left(x+v_{j}-v_{k}\right) \\
> & =\frac{1}{N} \sum_{j, k=1}^{N} \sum_{x \in \Lambda} f\left(x+v_{j}-v_{k}\right)-f(0) .
> \end{aligned}
> $$
>
> (We can apply (1.1) because $p \geq 0$ : if the sum diverges, then $E_{p}(\mathcal{C})=\infty$ anyway.) Applying Poisson summation to this lower bound and using the nonnegativity of $\widehat{f}$ and the equation $N=\rho \operatorname{vol}\left(\mathbb{R}^{d} / \Lambda\right)$ then shows that
>
> $$
> \begin{aligned}
> E_{p}(\mathcal{C}) & \geq \frac{N}{\operatorname{vol}\left(\mathbb{R}^{d} / \Lambda\right)} \sum_{y \in \Lambda^{*}} \widehat{f}(y)\left|\frac{1}{N} \sum_{j=1}^{N} e^{2 \pi i\left\langle v_{j}, y\right\rangle}\right|^{2}-f(0) \\
> & \geq \rho \widehat{f}(0)-f(0),
> \end{aligned}
> $$
>
> as desired. $\square$



This proof works only for periodic configurations, but Proposition 1.6 makes no such assumption. The general case was proved by Cohn and de Courcy-Ireland in \[11, Proposition 2.2\].

**Proposition 1.6** shows how to obtain a lower bound for $p$-energy from an auxiliary function $f$ satisfying certain inequalities, but it says nothing about how to construct $f$. Optimizing the choice of $f$ to maximize the resulting bound is an unsolved problem in general. Without loss of generality, we can assume that $f$ is a radial function (i.e., $f(x)$ depends only on $|x|$ ), because all the constraints are invariant under rotation and we can therefore radially symmetrize $f$ by averaging all its rotations. We are faced with an optimization problem over functions of just one radial variable, but this problem too seems to be intractable in general.

Fortunately, one can characterize when the bound is sharp for a periodic configuration. For simplicity, consider a lattice $\Lambda$. Examining the loss in the inequalities in the proof given above shows that $f$ proves a sharp bound for $E_{p}(\Lambda)$ if and only if both

$$
\begin{array}{ll}
f(x)=p(|x|) & \text { for all } x \in \Lambda \backslash\{0\}, \text { and } \\
\widehat{f}(y)=0 & \text { for all } y \in \Lambda^{*} \backslash\{0\} .
\end{array}
$$

Furthermore, equality must hold to second order, because $f(x) \leq p(|x|)$ and $\widehat{f}(y) \geq 0$ for all $x$ and $y$. Equivalently, if $f$ is radial, then the radial derivatives of $f$ and $\widehat{f}$ satisfy

$$
\begin{aligned}
f^{\prime}(x) & =p^{\prime}(|x|) & & \text { for all } x \in \Lambda \backslash\{0\}, \text { and } \\
\widehat{f}^{\prime}(y) & =0 & & \text { for all } y \in \Lambda^{*} \backslash\{0\} .
\end{aligned}
$$

We will see that these conditions suffice to determine $f$ in 8 or 24 dimensions.

### 1.4. Interpolation

For the analogous problem of energy minimization in compact spaces studied in \[14\], conditions (1.2) and (1.3) make it simple to construct the optimal auxiliary functions for most of the universal optima that are known. The point configurations are finite sets, and thus we have only finitely many equality constraints for $f$ to achieve a sharp bound. To construct $f$, one can simply take the lowest-degree polynomial that satisfies these constraints. It is far from obvious that this construction works, i.e., that $f$ satisfies the needed inequalities elsewhere, but at least describing this choice of $f$ is straightforward. The description amounts to polynomial interpolation (more precisely, Hermite interpolation, since one must interpolate both values and derivatives).

In Euclidean space, describing the optimal auxiliary functions is far more subtle. It again amounts to an interpolation problem, this time for radial Schwartz functions. The interpolation points are known explicitly for $\mathbb{R}^{8}$ and $\mathbb{R}^{24}$ : the nonzero vectors in $E_{8}$ have lengths $\sqrt{2 n}$ for integers $n \geq 1$, and those in the Leech lattice have lengths $\sqrt{2 n}$ for $n \geq 2$. What is required is to control the values and radial derivatives of $f$ and $\widehat{f}$ at these infinitely many points. However, simultaneously controlling $f$ and $\widehat{f}$ is not easy, and we quickly run up against uncertainty principles \[13\]. The feasibility of interpolation depends on the exact points at which we are interpolating, and we do not know how to resolve these questions in general.

The fundamental mystery is how polynomial interpolation generalizes to infinite-dimensional function spaces. One important case that has been thoroughly analyzed is Shannon sampling, which amounts to interpolating the values of a band-limited function (i.e., an entire function of exponential type) at linearly spaced points; see \[27\] for an account of this theory. Shannon sampling suffices to prove that $\mathbb{Z}$ is universally optimal \[14, p. 142\], but it cannot handle any higher-dimensional cases.

To construct the optimal auxiliary functions in $\mathbb{R}^{8}$ and $\mathbb{R}^{24}$, we prove a new interpolation theorem for radial Schwartz functions. Let $\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$ denote the set of radial Schwartz functions from $\mathbb{R}^{d}$ to $\mathbb{C}$. For $f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$, we abuse notation by applying $f$ directly to radial distances (i.e., if $r \in[0, \infty)$, then $f(r)$ denotes the common value of $f(x)$ when $|x|=r$ ), and we let $f^{\prime}$ denote the radial derivative. As above, $\widehat{f}$ denotes the $d$-dimensional Fourier transform of $f$, which is again a radial function, and $\widehat{f}^{\prime}$ denotes the radial derivative of $\widehat{f}$.

**Theorem 1.7**. Let $\left(d, n_{0}\right)$ be $(8,1)$ or (24, 2). Then every $f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$ is uniquely determined by the values $f(\sqrt{2 n}), f^{\prime}(\sqrt{2 n}), \widehat{f}(\sqrt{2 n})$, and $\widehat{f}^{\prime}(\sqrt{2 n})$ for integers $n \geq n_{0}$. Specifically, there exists an interpolation basis $a_{n}, b_{n}, \widetilde{a}_{n}, b_{n} \in$ $\mathcal{S}_{\mathrm{rad}}\left(\mathbb{R}^{d}\right)$ for $n \geq n_{0}$ such that for every $f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$ and $x \in \mathbb{R}^{d}$,

$$
\begin{aligned}
f(x)= & \sum_{n=n_{0}}^{\infty} f(\sqrt{2 n}) a_{n}(x)+\sum_{n=n_{0}}^{\infty} f^{\prime}(\sqrt{2 n}) b_{n}(x) \\
& +\sum_{n=n_{0}}^{\infty} \widehat{f}(\sqrt{2 n}) \widetilde{a}_{n}(x)+\sum_{n=n_{0}}^{\infty} \widehat{f}^{\prime}(\sqrt{2 n}) \widetilde{b}_{n}(x),
\end{aligned}
$$

where these series converge absolutely. One could likely weaken the decay and smoothness conditions on $f$, along the lines of Proposition 4 in \[40\], but determining the best possible conditions seems difficult.

**Theorem 1.7** tells us that in $\mathbb{R}^{8}$ or $\mathbb{R}^{24}$, the optimal auxiliary function $f$ for a potential function $p$ is uniquely determined by the necessary conditions (1.2) and (1.3), assuming it is a Schwartz function. Specifically, $f$ satisfies the conditions

$$
\begin{aligned}
f(\sqrt{2 n}) & =p(\sqrt{2 n}), & f^{\prime}(\sqrt{2 n}) & =p^{\prime}(\sqrt{2 n}), \\
\widehat{f}(\sqrt{2 n}) & =0, & \widehat{f}^{\prime}(\sqrt{2 n}) & =0
\end{aligned}
$$

for $n \geq n_{0}$, and (1.4) then gives a formula for $f$ in terms of the interpolation basis, which we will explicitly construct as part of the proof of Theorem 1.7. The same is also true for the auxiliary functions for sphere packing constructed in \[53\] and \[15\]:

**Corollary 1.8**. In $\mathbb{R}^{8}$ and $\mathbb{R}^{24}$, the optimal auxiliary functions for the linear programming bounds for sphere packing or Gaussian potential energy minimization are unique among radial Schwartz functions.

**Theorem 1.7** was conjectured by Viazovska as part of the strategy for her solution of the sphere packing problem in $\mathbb{R}^{8}$. Note that the interpolation formula is not at all obvious, or even particularly plausible. The lack of plausibility accounts for why it had not previously been conjectured, despite the analogy with energy minimization in compact spaces.

The proof of the interpolation formula develops the techniques introduced by Viazovska in \[53\] into a broader theory. Radchenko and Viazovska took a significant step in this direction by proving an interpolation formula for single roots in one dimension \[40\], but extending it to double roots introduces further difficulties.

**Theorem 1.7** extends naturally to characterize exactly which sequences can occur as $f(\sqrt{2 n}), f^{\prime}(\sqrt{2 n}), \widehat{f}(\sqrt{2 n})$, and $\widehat{f}^{\prime}(\sqrt{2 n})$ for $n \geq n_{0}$, with $f$ a radial Schwartz function. The only restriction on these sequences is on their decay rate. To state the result precisely, let $\mathcal{S}(\mathbb{N})$ be the space of rapidly decreasing sequences of complex numbers. In other words, $\left(x_{n}\right)_{n \geq 1} \in \mathcal{S}(\mathbb{N})$ if and only if $\lim _{n \rightarrow \infty} n^{k} x_{n}=0$ for all natural numbers $k$.

**Theorem 1.9**. Let $\left(d, n_{0}\right)$ be $(8,1)$ or $(24,2)$. Then the map sending $f \in \mathcal{S}_{\mathrm{rad}}\left(\mathbb{R}^{d}\right)$ to

$$
\left((f(\sqrt{2 n}))_{n \geq n_{0}},\left(f^{\prime}(\sqrt{2 n})\right)_{n \geq n_{0}},(\widehat{f}(\sqrt{2 n}))_{n \geq n_{0}},\left(\widehat{f}^{\prime}(\sqrt{2 n})\right)_{n \geq n_{0}}\right)
$$

is an isomorphism from $\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$ to $\mathcal{S}(\mathbb{N})^{4}$, whose inverse is given by (1.4). In other words, the inverse isomorphism maps

$$
\left(\left(\alpha_{n}\right)_{n \geq n_{0}},\left(\beta_{n}\right)_{n \geq n_{0}},\left(\widetilde{\alpha}_{n}\right)_{n \geq n_{0}},\left(\widetilde{\beta}_{n}\right)_{n \geq n_{0}}\right)
$$

to the function

$$
\sum_{n=n_{0}}^{\infty} \alpha_{n} a_{n}+\sum_{n=n_{0}}^{\infty} \beta_{n} b_{n}+\sum_{n=n_{0}}^{\infty} \widetilde{\alpha}_{n} \widetilde{a}_{n}+\sum_{n=n_{0}}^{\infty} \widetilde{\beta}_{n} \widetilde{b}_{n} .
$$

One consequence of this theorem is that there are no systematic linear relations between the values $f(\sqrt{2 n}), f^{\prime}(\sqrt{2 n}), \widehat{f}(\sqrt{2 n})$, and $\widehat{f}^{\prime}(\sqrt{2 n})$ for $n \geq n_{0}$ (i.e., relations that hold for all $f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$ ). By contrast, Poisson summation over $E_{8}$ or the Leech lattice gives such a relation between $f(\sqrt{2 n})$ and $\widehat{f}(\sqrt{2 n})$ for $n \geq 0$.

Another consequence is that the values and derivatives of the interpolation basis functions and their Fourier transforms at the interpolation points are all 0 except for a single 1, which cycles through all these possibilities. It follows from the inverse isomorphism in Theorem 1.9 that in terms of the Kronecker delta,

$$
\begin{array}{llll}
a_{n}(\sqrt{2 m})=\delta_{m, n}, & a_{n}^{\prime}(\sqrt{2 m})=0, & \widehat{a}_{n}(\sqrt{2 m})=0, & \widehat{a}_{n}^{\prime}(\sqrt{2 m})=0, \\
b_{n}(\sqrt{2 m})=0, & b_{n}^{\prime}(\sqrt{2 m})=\delta_{m, n}, & \widehat{b}_{n}(\sqrt{2 m})=0, & \widehat{b}_{n}^{\prime}(\sqrt{2 m})=0, \\
\widetilde{a}_{n}(\sqrt{2 m})=0, & \widetilde{a}_{n}^{\prime}(\sqrt{2 m})=0, & \widehat{\widetilde{a}}_{n}(\sqrt{2 m})=\delta_{m, n}, & \widehat{a}_{n}^{\prime}(\sqrt{2 m})=0, \\
\widetilde{b}_{n}(\sqrt{2 m})=0, & \widetilde{b}_{n}^{\prime}(\sqrt{2 m})=0, & \widetilde{\widetilde{b}}_{n}(\sqrt{2 m})=0, & \widetilde{\bar{b}}_{n}^{\prime}(\sqrt{2 m})=\delta_{m, n}
\end{array}
$$

for integers $m, n \geq n_{0}$. (By contrast, Theorem 1.7 allows the possibility that our interpolation basis could be redundant.) These equations uniquely determine the functions $a_{n}, b_{n}, \widetilde{a}_{n}$, and $\widetilde{b}_{n}$, by the interpolation theorem itself. Furthermore, it follows that $\widetilde{a}_{n}=\widehat{a}_{n}$ and $\widetilde{b}_{n}=\widehat{b}_{n}$.

The function $b_{1}$ is characterized by $b_{1}(\sqrt{2 n})=0, \widehat{b}_{1}(\sqrt{2 n})=0$, and $\widehat{b}_{1}^{\prime}(\sqrt{2 n})=0$ for $n \geq n_{0}$, while $b_{1}^{\prime}(\sqrt{2 n})=0$ for $n>n_{0}$ and $b_{1}^{\prime}\left(\sqrt{2 n_{0}}\right)=1$. Up to a constant factor, these equations are the same conditions satisfied by the sphere packing auxiliary functions constructed in \[53\] for $d=8$ and \[15\] for $d=24$. Thus the constructions in those papers are subsumed as a special case of the interpolation basis.

The interpolation theorem amounts to constructing certain radial analogues of Fourier quasicrystals. Define a radial Fourier quasicrystal to be a radial tempered distribution $T$ on $\mathbb{R}^{d}$ such that both $T$ and $\widehat{T}$ are supported on discrete sets of radii, where $\widehat{T}$ is characterized as usual by

$$
\int_{\mathbb{R}^{d}} \widehat{T}(x) f(x) d x=\int_{\mathbb{R}^{d}} T(x) \widehat{f}(x) d x
$$

for $f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$. To reformulate the interpolation theorem in these terms, let $\delta_{r}$ denote a spherical delta function with mass 1 on the sphere of radius $r$ about the origin, or equivalently let

$$
\int_{\mathbb{R}^{d}} f(x) \delta_{r}(x) d x=f(r)
$$

for $f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$, and define $\mu_{r}$ by

$$
\int_{\mathbb{R}^{d}} f(x) \mu_{r}(x) d x=f^{\prime}(r)
$$

for $f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$. (Note that $\mu_{r}$ is also supported on the sphere of radius $r$ about the origin.) If we set

$$
T_{x}=\sum_{n=n_{0}}^{\infty} a_{n}(x) \delta_{\sqrt{2 n}}+\sum_{n=n_{0}}^{\infty} b_{n}(x) \mu_{\sqrt{2 n}}-\delta_{|x|},
$$

then

$$
\widehat{T_{x}}=-\sum_{n=n_{0}}^{\infty} \widetilde{a}_{n}(x) \delta_{\sqrt{2 n}}-\sum_{n=n_{0}}^{\infty} \widetilde{b}_{n}(x) \mu_{\sqrt{2 n}}
$$

by Theorem 1.7. Thus, $T_{x}$ is a radial Fourier quasicrystal. Dyson \[21\] highlighted the importance of classifying Fourier quasicrystals in $\mathbb{R}^{1}$, and radial Fourier quasicrystals are a natural generalization of this problem. In the non-radial case, Fourier quasicrystals satisfying certain positivity and uniformity hypotheses can be completely described using Poisson summation \[32\], but even a conjectural classification remains elusive in general.

### 1.5. Proof techniques

In light of Theorem 1.7 and its interpolation basis, we can write down the only possible auxiliary function $f$ that could prove a sharp bound for $E_{8}$ or the Leech lattice under a potential $p$ (with $d=8$ or 24, accordingly), at least among radial Schwartz functions:

$$
f(x)=\sum_{n=n_{0}}^{\infty} p(\sqrt{2 n}) a_{n}(x)+\sum_{n=n_{0}}^{\infty} p^{\prime}(\sqrt{2 n}) b_{n}(x) .
$$

The proof of Theorem 1.4 then amounts to checking that $f(x) \leq p(|x|)$ for all $x \in \mathbb{R}^{d} \backslash\{0\}$ and $\widehat{f}(y) \geq 0$ for all $y \in \mathbb{R}^{d}$. (Once we prove these inequalities, the necessary conditions for a sharp bound become sufficient as well.) As noted above, it suffices to prove the theorem when $p$ is a Gaussian, i.e., $p(r)=e^{-\alpha r^{2}}$ for some constant $\alpha>0$.

Thus, our primary technical contribution is to construct the interpolation basis. To do so, we analyze the generating functions

$$
F(\tau, x)=\sum_{n \geq n_{0}} a_{n}(x) e^{2 \pi i n \tau}+2 \pi i \tau \sum_{n \geq n_{0}} \sqrt{2 n} b_{n}(x) e^{2 \pi i n \tau}
$$

and

$$
\widetilde{F}(\tau, x)=\sum_{n \geq n_{0}} \widetilde{a}_{n}(x) e^{2 \pi i n \tau}+2 \pi i \tau \sum_{n \geq n_{0}} \sqrt{2 n} \widetilde{b}_{n}(x) e^{2 \pi i n \tau},
$$

where $x \in \mathbb{R}^{d}$ and $\tau$ is in the upper half-plane $\mathbb{H}=\{z \in \mathbb{C}: \operatorname{Im}(z)>0\}$. These generating functions determine the basis, as we show in (3.6) and (3.7), and in

Section 5.4 we prove integral formulas for the basis functions, which generalize the formulas for $b_{1}$ from the sphere packing papers \[53, 15\].

One motivation for the seemingly extraneous factors of $2 \pi i \tau \sqrt{2 n}$ in these generating functions is that they match (1.5) with $\tau=i \alpha / \pi$ and $p(r)=e^{-\alpha r^{2}}=$ $e^{\pi i \tau r^{2}}$, because

$$
p(\sqrt{2 n})=e^{2 \pi i n \tau} \quad \text { and } \quad p^{\prime}(\sqrt{2 n})=2 \pi i \tau \sqrt{2 n} e^{2 \pi i n \tau} .
$$

In other words, the auxiliary function $f$ from (1.5) for this Gaussian potential function is given by $f(x)=F(\tau, x)=F(i \alpha / \pi, x)$.

We can write the interpolation formula for a complex Gaussian $x \mapsto e^{\pi i \tau|x|^{2}}$ in terms of $F$ and $\widetilde{F}$. Specifically, the Fourier transform of $x \mapsto e^{\pi i \tau|x|^{2}}$ as a function on $\mathbb{R}^{d}$ is $x \mapsto(i / \tau)^{d / 2} e^{\pi i(-1 / \tau)|x|^{2}}$, and hence the interpolation formula (1.4) for $x \mapsto e^{\pi i \tau|x|^{2}}$ amounts to the identity

$$
F(\tau, x)+(i / \tau)^{d / 2} \widetilde{F}(-1 / \tau, x)=e^{\pi i \tau|x|^{2}} .
$$

In Section 3.1, we will show using a density argument in $\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$ that it suffices to prove the interpolation theorem for complex Gaussians of the form $x \mapsto e^{\pi i \tau|x|^{2}}$ with $\tau \in \mathbb{H}$. Thus, constructing the interpolation basis amounts to solving the functional equation (1.8) using functions $F$ and $\widetilde{F}$ with expansions of the form (1.6) and (1.7).

These expansions for $F$ and $\widetilde{F}$ are not quite Fourier expansions in $\tau$, because they contain terms proportional to $\tau e^{2 \pi i \tau n}$. In particular, they are not periodic in $\tau$, but they are annihilated by the second-order difference operator. In other words,

$$
F(\tau+2, x)-2 F(\tau+1, x)+F(\tau, x)=0
$$

and

$$
\widetilde{F}(\tau+2, x)-2 \widetilde{F}(\tau+1, x)+\widetilde{F}(\tau, x)=0 .
$$

Subject to suitable smoothness and growth conditions, proving the interpolation theorem amounts to constructing functions $F$ and $\widetilde{F}$ satisfying the functional equations (1.8), (1.9), and (1.10), as we will show in Theorem 3.1.

To solve these functional equations, we use Laplace transforms of quasimodular forms. This approach was introduced by Viazovska in her solution of the sphere packing problem in eight dimensions \[53\], and we make heavy use of her techniques. In \[53\], only modular forms of level at most 2 and the quasimodular form $E_{2}$ were needed. However, these functions turn out to be insufficient to construct our interpolation basis, and we must augment them with a logarithm of the Hauptmodul $\lambda$ for $\Gamma(2)$. Using this enlarged set of functions, we can describe $F$ and $\widetilde{F}$ explicitly. The proof of the interpolation theorem then amounts to verifying analyticity, growth bounds, and functional equations for our formulas.

Once we have obtained these formulas, only one step remains in the proof of Theorem 1.4. Let $p$ be a Gaussian potential function, and define the auxiliary function $f$ by (1.5). To complete the proof of Theorem 1.4, we must show that $f(x) \leq p(|x|)$ for all $x \in \mathbb{R}^{d} \backslash\{0\}$ and $\widehat{f}(y) \geq 0$ for all $y \in \mathbb{R}^{d}$. These inequalities look rather different, but we will see that they are actually equivalent to each other, thanks to a duality transformation introduced in Section 6 of \[17\]. We show in Section 6.1 that the underlying inequality (Proposition 6.1) follows from the positivity of the kernel in the Laplace transform, as well as a truncated version of the kernel when $d=24$. Unfortunately we have no conceptual proof of this positivity, but we are able to prove it by combining various analytic methods, including interval arithmetic computations. This inequality then completes the proof of universal optimality.

### 1.6. Origins of the argument

The way we present the proof in this paper differs substantially from how we initially arrived at the ideas. Before we turn to the body of the paper, we will briefly outline our original approach here, to show how it is rooted in the papers \[53\] and \[15\].

We began with the Ansatz that there were basis functions $a_{n}, b_{n}, \widetilde{a}_{n}$, and $\widetilde{b}_{n}$ for which Theorems 1.7 and 1.9 held. We then tried to construct these functions using the techniques of \[53\] and \[15\], by splitting them into eigenfunctions for the Fourier transform and constructing each eigenfunction as an integral transform $\mathcal{T}(\varphi)$ of a corresponding function $\varphi$. Specifically,

$$
\mathcal{T}(\varphi)(x)=4 \sin \left(\pi|x|^{2} / 2\right)^{2} \int_{0}^{\infty} \varphi(i t) e^{-\pi|x|^{2} t} d t
$$

for sufficiently large $|x|$, and we extend it to small $|x|$ by analytic continuation. To ensure that $\mathcal{T}(\varphi)$ is an eigenfunction of the Fourier transform, the kernel $\varphi$ must satisfy certain quasimodularity hypotheses. Obtaining eigenfunctions with the desired behavior at the radii $\sqrt{2 m}$ amounts to controlling the asymptotic behavior of $\varphi(i t)$ as $t \rightarrow \infty$ up to an additive $o(1)$ term (i.e., specifying the non-decaying terms in its $q$-expansion).

In each case we examined with eigenvalue +1, we could construct a suitable kernel $\varphi$ by using modular forms for $\mathrm{SL}_{2}(\mathbb{Z})$ and the quasimodular form $E_{2}$, just as in \[53\] and \[15\]. However, we were unable to construct the -1 eigenfunctions using only modular forms of level 2, as we had hoped based on the earlier papers. These modular forms sufficed to solve the sphere packing problem in dimensions 8 and 24, but there were simply not enough of them to construct the putative interpolation basis. Instead, we found a natural generalization of the proof technique that would require a special function satisfying certain transformation laws, which we will state as (2.17) below. This function would play a role analogous to that of $E_{2}$.

We managed to obtain such a function as an integral, after which we recognized it as a logarithm $\mathcal{L}$ of the Hauptmodul $\lambda$. Using this expanded set of functions, we seemed to be able to obtain any given interpolation basis function we wanted (by constructing both the +1 and the -1 eigenfunction components), but the kernel $\varphi$ grew more complicated as the index $n$ of the basis function increased, and the general pattern remained unclear. Ad hoc constructions of individual basis functions did not supply enough information for us to understand the basis as a whole.

To try to clarify the pattern, we sought generating functions $\mathcal{K}(\tau, z)$ and $\widetilde{\mathcal{K}}(\tau, z)$ along the lines of (1.6) and (1.7) for the kernels, rather than the interpolation basis functions. For example,

$$
\mathcal{K}(\tau, z)=\sum_{n \geq n_{0}} \varphi_{n}(z) e^{2 \pi i n \tau}+2 \pi i \tau \sum_{n \geq n_{0}} \sqrt{2 n} \psi_{n}(z) e^{2 \pi i n \tau},
$$

where the kernels $\varphi_{n}$ and $\psi_{n}$ satisfy $\mathcal{T}\left(\varphi_{n}\right)=a_{n}$ and $\mathcal{T}\left(\psi_{n}\right)=b_{n}$. Duke and Jenkins \[20\] had analyzed generating functions for a similar but simpler scenario, and we adapted their techniques. We guessed by analogy with their work that our generating functions would have denominator $\Delta(\tau) \Delta(z)^{2}(j(\tau)-j(z))$ and numerators given by linear combinations of $1, E_{2}$, and $\mathcal{L}$ with modular forms of certain weights in $\tau$ and $z$ as coefficients. In other words, the numerators could be parametrized by finitely many undetermined coefficients. We then solved for the numerators by computing enough kernels to determine them uniquely. Once we had arrived at explicit formulas for the generating functions, we proved using techniques inspired by \[20\] that the formulas were correct, i.e., that the resulting interpolation basis functions had the desired values and radial derivatives at the radii $\sqrt{2 m}$.

These generating functions provided a construction of the interpolation basis, but we still did not know that this basis sufficed to reconstruct every radial Schwartz function. To analyze the basis further, we had to deal with analytic difficulties. For example, one might naively hope to obtain the interpolation basis generating function $F(\tau, x)$ from the kernel generating function $\mathcal{K}(\tau, z)$ when $|x|$ is sufficiently large via

$$
F(\tau, x)=4 \sin \left(\pi|x|^{2} / 2\right)^{2} \int_{0}^{\infty} \mathcal{K}(\tau, i t) e^{-\pi|x|^{2} t} d t
$$

by interchanging the integral transform with the sum in the generating function. However, the integral and sum cannot be interchanged, and this formula is incorrect. Instead, the right side needs an extra $e^{\pi i \tau|x|^{2}}$ term. These sorts of analytic issues arise frequently in the study of $F$ and $\mathcal{K}$, because $z \mapsto \mathcal{K}(\tau, z)$ has poles at many of the points in the $\operatorname{SL}_{2}(\mathbb{Z})$-orbit of $\tau$ (where the $j(\tau)-j(z)$ factor in the denominator vanishes). Understanding these poles and their residues turns out to be crucial for our proof of the interpolation theorem.

As we developed this theory further, our focus shifted to the generating functions $F$ and $\widetilde{F}$ and their functional equations, and our original derivation of the kernel generating functions was no longer needed. In the present paper, the kernel generating functions are analyzed differently in Section 4, and it is only after completing the proof of the interpolation theorem that we show they fulfill their original purpose in Section 5.4. Instead of starting with the kernel generating function, we begin instead by analyzing the functional equations for $F$ and $\widetilde{F}$, before relating them to kernels constructed using modular forms.

### 1.7. Organization of the paper

We begin by collecting background information about modular forms, elliptic integrals, and radial Schwartz functions in Section 2. Sections 3 and 4 are the heart of the paper. Section 3 shows how to reduce the interpolation theorem to the existence of generating functions with certain properties, and Section 4 describes the generating functions explicitly as integral transforms of kernels obtained by carefully analyzing an action of $\operatorname{PSL}_{2}(\mathbb{Z})$. It is not obvious that this construction has all the necessary properties, and Section 5 completes the proof of the interpolation theorem by verifying analytic continuation and growth bounds. Proving universal optimality requires additional inequalities, which are established in Section 6. Finally, we discuss generalizations and open problems in Section 7.

## 2. Preliminaries and background on modular forms

Much of the machinery of our proof rests on properties of classical modular forms, in particular their growth rates and transformation laws. This section summarizes those features which are used later in the paper, as well as background about elliptic integrals and radial Schwartz functions. For more information about modular forms, see \[8, 28, 46, 57\].

### 2.1. Modular and quasimodular forms

Let $\mathbb{H}$ denote the complex upper half-plane $\{z \in \mathbb{C}: \operatorname{Im}(z)>0\}$. The group $\operatorname{SL}_{2}(\mathbb{R})$ acts on $\mathbb{H}$ by fractional linear transformations

$$
\left(\begin{array}{ll}
a & b \\
c & d
\end{array}\right) \cdot z=\frac{a z+b}{c z+d} .
$$

For any integer $k$ and $\gamma=\left(\begin{array}{cc}a & b \\ c & d\end{array}\right) \in \operatorname{SL}_{2}(\mathbb{R})$, define the slash operator on functions $f: \mathbb{H} \rightarrow \mathbb{C}$ by the rule ${ }^{3}$

$$
\left(\left.f\right|_{k} \gamma\right)(z)=(c z+d)^{-k} f\left(\frac{a z+b}{c z+d}\right) .
$$

> [!note]- Source note
> ${ }^{3}$ When necessary, we will abuse notation by using a superscript on the slash notation to disambiguate which variable it applies to. For example, we write $\left.f(\tau, z)\right|_{2} ^{z}\left(\begin{array}{cc}0 & -1 \\ 1 & 0\end{array}\right)$ or $\left(f \left\lvert\,{ }_{2}^{z}\left(\begin{array}{rr}0 & -1 \\ 1 & 0\end{array}\right)\right.\right)(\tau, z)$ for $z^{-2} f(\tau,-1 / z)$.

We define the factor of automorphy $j(\gamma, z)$ by

$$
j(\gamma, z)=c z+d ;
$$

note that it satisfies the identity $j\left(\gamma_{1} \gamma_{2}, z\right)=j\left(\gamma_{1}, \gamma_{2} z\right) j\left(\gamma_{2}, z\right)$, which implies that $\left.f\right|_{k}\left(\gamma_{1} \gamma_{2}\right)=\left.\left(\left.f\right|_{k} \gamma_{1}\right)\right|_{k} \gamma_{2}$.

Let $\Gamma$ be a discrete subgroup of $\operatorname{SL}_{2}(\mathbb{R})$ such that the quotient $\Gamma \backslash \mathbb{H}$ has finite volume. Recall that a holomorphic modular form of weight $k$ for $\Gamma$ is a holomorphic function $f: \mathbb{H} \rightarrow \mathbb{C}$ such that $\left.f\right|_{k} \gamma=f$ for all $\gamma \in \Gamma$, and that furthermore satisfies a polynomial boundedness condition at each cusp (see \[8, 28, 46\] for details). The space of holomorphic modular forms of weight $k$ for $\Gamma$ will be denoted $\mathcal{M}_{k}(\Gamma)$. It contains the subspace $\mathcal{S}_{k}(\Gamma)$ of weight $k$ cusp forms for $\Gamma$; these are the modular forms that vanish at all the cusps of $\Gamma \backslash \mathbb{H}$. On the other hand, we may relax the definition to allow modular functions that are holomorphic on $\mathbb{H}$ but merely meromorphic at the cusps (equivalently, they satisfy an exponential growth bound near the cusps). This defines the space $\mathcal{M}_{k}^{!}(\Gamma)$ of weakly holomorphic modular forms, which is infinite-dimensional whenever $\Gamma$ has a cusp.

When $\Gamma$ is a congruence subgroup of $\mathrm{SL}_{2}(\mathbb{Z})$, i.e., one that contains

$$
\Gamma(N)=\left\{\gamma \in \operatorname{SL}_{2}(\mathbb{Z}): \gamma \equiv\left(\begin{array}{ll}
1 & 0 \\
0 & 1
\end{array}\right) \quad(\bmod N)\right\}
$$

for some $N$, the boundedness condition defining $\mathcal{M}_{k}(\Gamma)$ is simply that $\left|\left(\left.f\right|_{k} \gamma\right)(z)\right|$ is bounded as $\operatorname{Im}(z) \rightarrow \infty$, for every $\gamma \in \operatorname{SL}_{2}(\mathbb{Z})$. Similarly, $\mathcal{S}_{k}(\Gamma)$ is defined by the condition that $\left(\left.f\right|_{k} \gamma\right)(z) \rightarrow 0$ as $\operatorname{Im}(z) \rightarrow \infty$, while $\mathcal{M}_{k}^{!}(\Gamma)$ is defined by the condition that $\left|\left(\left.f\right|_{k} \gamma\right)(z)\right|$ is bounded above by a polynomial in $e^{\operatorname{Im}(z)}$. Since $\operatorname{SL}_{2}(\mathbb{Z})$ is generated by

$$
T=\left(\begin{array}{ll}
1 & 1 \\
0 & 1
\end{array}\right) \quad \text { and } \quad S=\left(\begin{array}{rr}
0 & -1 \\
1 & 0
\end{array}\right),
$$

we will often indicate the action of $\mathrm{SL}_{2}(\mathbb{Z})$ on a modular form for a congruence subgroup by giving the action of the slash operators corresponding to $S$ and $T$.

The element $-I \in \operatorname{SL}_{2}(\mathbb{R})$ acts trivially on $\mathbb{H}$, and thus the action of $\mathrm{SL}_{2}(\mathbb{R})$ descends to an action of $\mathrm{PSL}_{2}(\mathbb{R})=\mathrm{SL}_{2}(\mathbb{R}) /\{ \pm I\}$. We write $\bar{\Gamma}$ to denote the image of a subgroup $\Gamma$ of $\operatorname{SL}_{2}(\mathbb{R})$ in $\operatorname{PSL}_{2}(\mathbb{R})$. The group $\operatorname{PSL}_{2}(\mathbb{Z})=$ $\mathrm{SL}_{2}(\mathbb{Z})$ has an elegant presentation in terms of the generators $S$ and $T$, namely $\operatorname{PSL}_{2}(\mathbb{Z})=\left\langle S, T \mid S^{2}=(S T)^{3}=I\right\rangle$, and its subgroup $\overline{\Gamma(2)}$ of index 6 is freely generated by $T^{2}$ and $S T^{2} S$ (with cusps 0, 1, and $\infty$ ).

We next describe the structure of the graded rings

$$
\mathcal{M}^{!}(\Gamma)=\bigoplus_{k \in \mathbb{Z}} \mathcal{M}_{k}^{!}(\Gamma)
$$

and

$$
\mathcal{M}(\Gamma)=\bigoplus_{k \in \mathbb{Z}} \mathcal{M}_{k}(\Gamma)
$$

for the cases of interest in this paper, which are the congruence subgroups $\Gamma=\Gamma(N)$ for $N=1,2$. In these cases, the weight $k$ of any nonzero modular form is necessarily even because $-I \in \Gamma$.

### 2.1.1. Modular forms for $\Gamma(1)=\mathrm{SL}_{2}(\mathbb{Z})$

Here all modular forms can be described in terms of the Eisenstein series

$$
\begin{aligned}
E_{k}(z) & =\frac{1}{2 \zeta(k)} \sum_{\substack{(m, n) \in \mathbb{Z}^{2} \\
(m, n) \neq(0,0)}}(m z+n)^{-k} \\
& =1-\frac{2 k}{B_{k}} \sum_{n=1}^{\infty} \sigma_{k-1}(n) e^{2 \pi i n z}
\end{aligned}
$$

for even integers $k \geq 4$, where $B_{k}$ is the $k$-th Bernoulli number and $\sigma_{\ell}(n)=$ $\sum_{d \mid n} d^{\ell}$ is the $\ell$-th power divisor sum function. The ring $\mathcal{M}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)$ is the free polynomial ring over $\mathbb{C}$ with generators

$$
\begin{aligned}
& E_{4}(z)=1+240 \sum_{n=1}^{\infty} \sigma_{3}(n) q^{n} \text { and } \\
& E_{6}(z)=1-504 \sum_{n=1}^{\infty} \sigma_{5}(n) q^{n},
\end{aligned}
$$

where we use the customary shorthand $q=e^{2 \pi i z}$. In particular,

$$
\operatorname{dim} \mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)=\left\lfloor\frac{k}{12}\right\rfloor+ \begin{cases}1 & \text { for } k \equiv 0,4,6,8,10(\bmod 12), \text { and } \\ 0 & \text { for } k \equiv 2(\bmod 12)\end{cases}
$$

for even integers $k \geq 0$, and the identities $E_{8}=E_{4}^{2}, E_{10}=E_{4} E_{6}$ and $E_{14}=$ $E_{4}^{2} E_{6}$ hold because the modular forms of weight 8, 10, or 14 form a one-dimensional space. Let

$$
\Delta(z)=\frac{E_{4}(z)^{3}-E_{6}(z)^{2}}{1728}=q \prod_{n=1}^{\infty}\left(1-q^{n}\right)^{24}
$$

denote Ramanujan’s cusp form of weight 12 . The product formula shows that $\Delta$ does not vanish on $\mathbb{H}$ and satisfies the decay estimate

$$
\Delta(x+i y)=O\left(e^{-2 \pi y}\right)
$$

for $y \geq 1$, uniformly in $x \in \mathbb{R}$. In particular, $\Delta^{-1}$ is a weakly holomorphic modular form for $\mathrm{SL}_{2}(\mathbb{Z})$. Furthermore, since $\Delta$ vanishes to first order at the unique cusp of $\mathrm{SL}_{2}(\mathbb{Z})$, we can use it to cancel the pole of any form $f \in \mathcal{M}^{!}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)$ : if $f$ has weight $k$ and a pole of order $r$ at the cusp, then $\Delta^{r} f \in \mathcal{M}_{k+12 r}\left(\operatorname{SL}_{2}(\mathbb{Z})\right)$. It follows that

$$
\mathcal{M}^{\prime}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)=\mathbb{C}\left[E_{4}, E_{6}, \Delta^{-1}\right] .
$$

For example, the modular $j$-invariant defined by

$$
j(z)=\frac{E_{4}(z)^{3}}{\Delta(z)}=q^{-1}+744+196884 q+21493760 q^{2}+\cdots
$$

is in $\mathcal{M}_{0}^{!}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)$, and its derivative, which is in $\mathcal{M}_{2}^{!}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)$, can be expressed as

$$
j^{\prime}(z)=2 \pi i q \frac{d j}{d q}=-2 \pi i \frac{E_{14}(z)}{\Delta(z)},
$$

since both sides share the same leading asymptotics as $\operatorname{Im}(z) \rightarrow \infty$ and $j^{\prime} \Delta$ lies in the one-dimensional space $\mathcal{M}_{14}\left(\operatorname{SL}_{2}(\mathbb{Z})\right)$.

An important role in this paper (as well as in \[53, 15\]) is played by the quasimodular form

$$
E_{2}(z)=1-24 \sum_{n=1}^{\infty} \sigma_{1}(n) q^{n}=\frac{1}{2 \pi i} \frac{\Delta^{\prime}(z)}{\Delta(z)},
$$

which just barely fails to be modular:

$$
E_{2}(z+1)=E_{2}(z) \quad \text { and } \quad E_{2}\left(\frac{-1}{z}\right)=z^{2} E_{2}(z)-\frac{6 i z}{\pi} .
$$

General quasimodular forms for congruence subgroups are polynomials in $E_{2}$ with modular form coefficients; they may also be obtained by differentiating modular forms. More precisely, a holomorphic function $f: \mathbb{H} \rightarrow \mathbb{C}$ is a quasimodular form for $\Gamma(N)$ of weight $k$ and depth at most $p$ if it is an element of $\bigoplus_{j=0}^{p} E_{2}^{j} \mathcal{M}_{k-2 j}(\Gamma(N))$. In other words, depth $p$ corresponds to a degree $p$ polynomial in $E_{2}$ or to taking the $p$-th derivative of a modular form (see \[7\], \[30\], and \[57, Prop. 20\]). ${ }^{4}$

### 2.1.2. Modular forms for $\Gamma$ (2)

Recall the Jacobi theta functions

$$
\begin{aligned}
& \Theta_{3}(z)=\theta_{00}(z)=\sum_{n \in \mathbb{Z}} e^{\pi i n^{2} z}, \\
& \Theta_{4}(z)=\theta_{01}(z)=\sum_{n \in \mathbb{Z}}(-1)^{n} e^{\pi i n^{2} z}, \quad \text { and } \\
& \Theta_{2}(z)=\theta_{10}(z)=\sum_{n \in \mathbb{Z}} e^{\pi i\left(n+\frac{1}{2}\right)^{2} z}
\end{aligned}
$$

> [!note]- Source note
> ${ }^{4}$ For a more intrinsic definition of quasimodular form, which applies to non-congruence subgroups of $\operatorname{SL}_{2}(\mathbb{R})$ as well, see \[57, Section 5.3\].

(with their historical numbering), which arise in the classical theory of theta functions. We define

$$
\begin{aligned}
U(z) & =\theta_{00}(z)^{4} \\
V(z) & =\theta_{10}(z)^{4}, \quad \text { and } \\
W(z) & =\theta_{01}(z)^{4} .
\end{aligned}
$$

These functions are modular forms of weight 2 for $\Gamma(2)$, they satisfy the Jacobi identity

$$
U=V+W,
$$

and $\mathcal{M}(\Gamma(2))$ is the polynomial ring generated by $V$ and $W$. As was the case for $\Gamma=\Gamma(1)$, multiplication by powers of $\Delta$ removes singularities at cusps while increasing the weight. Thus any element of $\mathcal{M}^{!}(\Gamma(2))$ is again the quotient of an element of $\mathcal{M}(\Gamma(2))$ by some power of $\Delta$, with the behavior at cusps determined by the numerator and the power of $\Delta$. (In fact, $\mathcal{M}^{!}(\Gamma)=\mathcal{M}(\Gamma)\left[\Delta^{-1}\right]$ for any congruence subgroup $\Gamma$, because $\Delta$ is in $\mathcal{M}(\Gamma)$ and vanishes at all cusps.)

The modular forms $U, V$, and $W$ transform under $\operatorname{SL}_{2}(\mathbb{Z})$ as follows:

$$
\begin{array}{lll}
\left.U\right|_{2} T=W, & \left.V\right|_{2} T=-V, & \left.W\right|_{2} T=U, \\
\left.U\right|_{2} S=-U, & \left.V\right|_{2} S=-W, & \left.W\right|_{2} S=-V .
\end{array}
$$

These formulas specify how modular forms for $\Gamma(2)$ transform under the larger group $\mathrm{SL}_{2}(\mathbb{Z})$. Conversely, every modular form for $\mathrm{SL}_{2}(\mathbb{Z})$ is a modular form for $\Gamma(2)$ and thus can be written in terms of $U, V$, and $W$. For example,

$$
\begin{aligned}
E_{4} & =\frac{1}{2}\left(U^{2}+V^{2}+W^{2}\right), \\
E_{6} & =\frac{1}{2}(U+V)(U+W)(W-V), \quad \text { and } \\
\Delta & =\frac{1}{256}(U V W)^{2} .
\end{aligned}
$$

It will also be convenient to use the holomorphic square root of $\Delta$ defined by

$$
\sqrt{\Delta}=\frac{1}{16} U V W,
$$

which is a modular form of weight 6 for $\Gamma(2)$. Eichler and Zagier \[24, Remark after Theorem 8.4\] showed as part of a general result that the algebra $\mathcal{M}(\Gamma(2))$ is a six-dimensional free module over $\mathcal{M}_{1}:=\mathcal{M}(\Gamma(1))$. Their proof shows that

$$
\mathcal{M}(\Gamma(2))=\mathcal{M}_{1} \oplus U \mathcal{M}_{1} \oplus V \mathcal{M}_{1} \oplus U^{2} \mathcal{M}_{1} \oplus V^{2} \mathcal{M}_{1} \oplus U V W \mathcal{M}_{1},
$$

with the only subtlety being to show that the modular form $U V W$ of weight six does not lie in the direct sum of the first five factors. For comparison, $U V$ lies in $\mathcal{M}_{1} \oplus U^{2} \mathcal{M}_{1} \oplus V^{2} \mathcal{M}_{1}$, because $U V=U^{2}+V^{2}-E_{4}$ by (2.10) and (2.12). As $\mathcal{M}_{1}$ is itself the free polynomial ring in $U^{2}+V^{2}+W^{2}$ and $(U+V)(U+W)(W-V)$, the decomposition (2.13) can also be deduced from the theory of symmetric polynomials. This decomposition will be used in Section 4.2 in the solution of some functional equations.

### 2.1.3. The modular function $\lambda$ and its logarithm

The modular function $\lambda=V / U$ mapping $\mathbb{H}$ to $\mathbb{C} \backslash\{0,1\}$ is a Hauptmodul for the modular curve $X(2)=\Gamma(2) \backslash\left(\mathbb{H} \cup \mathbb{P}^{1}(\mathbb{Q})\right)$ (that is, a generator of its function field over $\mathbb{C}$ ). For example, it is related to the Hauptmodul $j$ for $\Gamma(1)$ from (2.5) by

$$
j=\frac{256\left(1-\lambda+\lambda^{2}\right)^{3}}{\lambda^{2}(1-\lambda)^{2}} .
$$

The function $\lambda$ takes the values 0, 1, and $\infty$ at the cusps $\infty$, 0, and -1, respectively, and its restriction $\lambda(i t)$ to the positive imaginary axis decreases from 1 to 0 as $t$ increases from 0 to $\infty$. If we let

$$
\lambda_{S}(z):=\left(\left.\lambda\right|_{0} S\right)(z)=\lambda\left(-z^{-1}\right)=1-\lambda(z),
$$

then these functions also satisfy the properties

$$
\lambda(z+1)=\frac{\lambda(z)}{\lambda(z)-1}=-\frac{\lambda(z)}{\lambda_{S}(z)} \quad \text { and } \quad \lambda_{S}(z+1)=\frac{1}{\lambda_{S}(z)}
$$

for $z \in \mathbb{H}$. The nonvanishing of $\lambda$ and $\lambda_{S}$ on $\mathbb{H}$ allows us to define

$$
\mathcal{L}(z)=\int_{0}^{z} \frac{\lambda^{\prime}(w)}{\lambda(w)} d w \quad \text { and } \quad \mathcal{L}_{S}(z)=-\int_{z}^{\infty} \frac{\lambda_{S}^{\prime}(w)}{\lambda_{S}(w)} d w,
$$

where the contours are chosen to approach the singularities 0 or $\infty$ on vertical lines. These functions satisfy

$$
\mathcal{L}(i t)=\log (\lambda(i t)) \quad \text { and } \quad \mathcal{L}_{S}(i t)=\log \left(\lambda_{S}(i t)\right)=\log (1-\lambda(i t))
$$

for $t>0$, and as such are holomorphic functions for which $e^{\mathcal{L}}=\lambda$ and $e^{\mathcal{L}_{S}}=\lambda_{S}$; however, they are not in general the principal branches of the logarithms of $\lambda$ or $\lambda_{S}$. We note the asymptotics

$$
\begin{aligned}
\mathcal{L}(z) & =\pi i z+4 \log (2)-8 q^{1 / 2}+O(q) \quad \text { and } \\
\mathcal{L}_{S}(z) & =-16 q^{1 / 2}-\frac{64 q^{3 / 2}}{3}+O\left(q^{5 / 2}\right)
\end{aligned}
$$

as $q \rightarrow 0$, where $q^{n / 2}=e^{2 \pi i n z / 2}$. The functions $\mathcal{L}$ and $\mathcal{L}_{S}$ have the transformation properties

$$
\begin{array}{ll}
\left.\mathcal{L}\right|_{0} T=\mathcal{L}-\mathcal{L}_{S}+\pi i, & \left.\mathcal{L}_{S}\right|_{0} T=-\mathcal{L}_{S}, \\
\left.\mathcal{L}\right|_{0} S=\mathcal{L}_{S}, & \left.\mathcal{L}_{S}\right|_{0} S=\mathcal{L} .
\end{array}
$$

Indeed, the last pair of assertions follows directly from the definitions and holomorphy. The first two assertions, which read

$$
\mathcal{L}(z+1)=\mathcal{L}(z)-\mathcal{L}_{S}(z)+\pi i \quad \text { and } \quad \mathcal{L}_{S}(z+1)=-\mathcal{L}_{S}(z),
$$

are proved by showing that the derivatives of both sides are equal (using the derivatives of the identities in (2.15)) and by comparing the asymptotics (2.16) to determine the constant of integration.

### 2.2. Elliptic integrals

We normalize the complete elliptic integral of the first kind by

$$
K(m)=\int_{0}^{\pi / 2} \frac{d \theta}{\sqrt{1-m \sin ^{2} \theta}}
$$

and of the second kind by

$$
E(m)=\int_{0}^{\pi / 2} \sqrt{1-m \sin ^{2} \theta} d \theta
$$

Note that many references, such as \[38, Chapter 19\], define $K$ and $E$ in terms of the elliptic modulus $k$, so that the complete elliptic integrals are what we call $k \mapsto K\left(k^{2}\right)$ and $k \mapsto E\left(k^{2}\right)$. Our normalization is less principled from the perspective of elliptic function theory, but it has the advantage of simplifying various expressions that occur later in our paper.

These elliptic integrals satisfy a plethora of beautiful identities, a few of which we list below. First, $E$ and $K$ are related by

$$
K^{\prime}(m)=\frac{E(m)}{2 m(1-m)}-\frac{K(m)}{2 m} .
$$

(Here, $K^{\prime}$ denotes the derivative of $K$. In the elliptic function literature, $K^{\prime}$ is often used instead to denote the elliptic integral with respect to the complementary modulus $k^{\prime}=\sqrt{1-k^{2}}$.) Legendre proved the identity

$$
K(m) E(1-m)+E(m) K(1-m)-K(m) K(1-m)=\frac{\pi}{2}
$$

(see \[35, pp. 68-69\]). The two identities above can be combined to obtain

$$
K(m) K^{\prime}(1-m)+K^{\prime}(m) K(1-m)=\frac{\pi}{4 m(1-m)} .
$$

In other words, the Wronskian of $K$ and $m \mapsto K(1-m)$ has a simple form. Elliptic integrals are also related to the modular forms of Section 2.1 via classical identities dating back to Jacobi. For $z \in \mathbb{H}$ on the imaginary axis, the key identity is the inversion formula

$$
\Theta_{3}(z)^{2}=2 \pi^{-1} K(\lambda(z))
$$

(see \[54, §21.61 and §22.301\] or \[45, Theorem 5.8\]). It follows that for such $z$,

$$
\begin{aligned}
U(z) & =4 \pi^{-2} K(\lambda(z))^{2}, \\
V(z) & =4 \pi^{-2} \lambda(z) K(\lambda(z))^{2}, \quad \text { and } \\
W(z) & =4 \pi^{-2} \lambda_{S}(z) K(\lambda(z))^{2},
\end{aligned}
$$

because $U=\Theta_{3}^{4}, \lambda=V / U$, and $U=V+W$. Using (2.14) and Jacobi’s transformation law

$$
\Theta_{3}(-1 / z)^{2}=-i z \Theta_{3}(z)^{2}
$$

(which follows immediately from Poisson summation), we obtain

$$
\frac{K(1-\lambda(z))}{K(\lambda(z))}=-i z .
$$

Differentiation combined with (2.19) yields the identity

$$
\lambda^{\prime}(z)=4 i \pi^{-1} \lambda(z)(1-\lambda(z)) K(\lambda(z))^{2} .
$$

Finally, we can use (2.7), (2.12), (2.18), and (2.20) to write

$$
E_{2}(z)=4 \pi^{-2} K(\lambda(z))(3 E(\lambda(z))-(2-\lambda(z)) K(\lambda(z))) .
$$

In Section 6 we will use equations (2.12), (2.20), (2.21), and (2.22) to write the restriction of elements of $\mathcal{M}^{!}(\Gamma(2))$ (and related quasimodular expressions) to the imaginary axis in terms of elliptic integrals of $\lambda$.

The elliptic integrals $E$ and $K$ are holomorphic in the open unit disk. Their behavior near 1 is governed by

$$
E(1-z)=A_{1}(z)+A_{2}(z) \log (z) \quad \text { and } \quad K(1-z)=A_{3}(z)+A_{4}(z) \log (z),
$$

where each $A_{j}$ is a holomorphic function on the open unit disk with real Taylor coefficients about the origin (see \[38, Section 19.12\] for explicit formulas). Furthermore, $A_{1}$ and $A_{3}$ have nonnegative coefficients, while $A_{2}$ and $A_{4}$ have nonpositive coefficients.

### 2.3. Radial Schwartz functions

For a smooth function $f$ on $\mathbb{R}^{d}$, define the Schwartz seminorms by

$$
\|f\|_{\alpha, \beta}=\sup _{x \in \mathbb{R}^{d}}\left|x^{\alpha} \partial^{\beta} f(x)\right|,
$$

for $\alpha, \beta \in \mathbb{Z}_{\geq 0}^{d}$, where we use the multi-index notation

$$
x^{\alpha}=x_{1}^{\alpha_{1}} \cdots x_{d}^{\alpha_{d}} \quad \text { and } \quad \partial^{\beta}=\left(\frac{\partial}{\partial x_{1}}\right)^{\beta_{1}} \cdots\left(\frac{\partial}{\partial x_{d}}\right)^{\beta_{d}} .
$$

By definition, $f$ is a Schwartz function if and only if $\|f\|_{\alpha, \beta}<\infty$ for all $\alpha$ and $\beta$, and these seminorms define the Schwartz space topology on $\mathcal{S}\left(\mathbb{R}^{d}\right)$. The radial Schwartz space $\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$ is the subspace of radial functions in $\mathcal{S}\left(\mathbb{R}^{d}\right)$, with the induced topology.

**Lemma 2.1**. A Schwartz function $f$ on $\mathbb{R}^{d}$ is radial if and only if there exists an even Schwartz function $f_{0}$ on $\mathbb{R}$ such that $f(x)=f_{0}(|x|)$ for all $x \in \mathbb{R}^{d}$. Furthermore, the map $f_{0} \mapsto f$ is an isomorphism of topological vector spaces from $\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{1}\right)$ to $\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$.

Of course $\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{1}\right)$ consists of the even functions in $\mathcal{S}\left(\mathbb{R}^{1}\right)$. For a proof of Lemma 2.1 (in fact, of a slightly stronger result), see \[25, Section 3\].

For our purposes, the significance of Lemma 2.1 is that we can restrict our attention to radial derivatives when dealing with radial Schwartz functions. Let $D$ denote the radial derivative, defined by $D f(x)=f_{0}^{\prime}(|x|)$, and define the radial seminorms by

$$
\|f\|_{k, \ell}^{\mathrm{rad}}=\sup _{x \in \mathbb{R}^{d}}|x|^{k}\left|D^{\ell} f(x)\right|
$$

for $k, \ell \in \mathbb{Z}_{\geq 0}$. (Note that $\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$ is not closed under $D$, because the derivative of an even function is odd, but $D^{\ell} f(x)$ is nevertheless well defined.) Then Lemma 2.1 tells us that a smooth, radial function $f$ is a Schwartz function if and only if $\|f\|_{k, \ell}^{\text {rad }}<\infty$ for all $k$ and $\ell$, and these seminorms characterize the topology of $\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$.

We will also need the first part of the following lemma, which we prove using the techniques from \[40, Section 6\]. See also Lemma 2 and Remark 4 in \[29\] for a more general density result.

**Lemma 2.2**. The complex Gaussians $x \mapsto e^{\pi i \tau|x|^{2}}$ with $\tau \in \mathbb{H}$ span a dense subspace of $\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$. In fact, for any $y>0$, the same is true if we use only complex Gaussians with $\operatorname{Im}(\tau)=y$.

> [!proof]- Proof
> Compactly supported functions are dense in $\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$, as is easily shown by multiplying by a suitable bump function. Thus it will suffice to show that compactly supported, smooth, radial functions can be approximated arbitrarily well by linear combinations of complex Gaussians with $\operatorname{Im}(\tau)=y$.
>
> Removing a factor of $e^{\pi y|x|^{2}}$ shows that every compactly supported, smooth, radial $f$ on $\mathbb{R}^{d}$ can be written as
>
> $$
> f(x)=g\left(|x|^{2}\right) e^{-\pi y|x|^{2}},
> $$
>
> where $g$ is a smooth, compactly supported function on $\mathbb{R}$. Let $\widehat{g}$ be its one-dimensional Fourier transform
>
> $$
> \widehat{g}(t)=\int_{\mathbb{R}} g(x) e^{-2 \pi i t x} d x .
> $$
>
> Then
>
> $$
> g\left(|x|^{2}\right)=\int_{\mathbb{R}} \widehat{g}(t) e^{2 \pi i t|x|^{2}} d t=\lim _{T \rightarrow \infty} \int_{-T}^{T} \widehat{g}(t) e^{2 \pi i t|x|^{2}} d t
> $$
>
> by Fourier inversion, and hence
>
> $$
> f(x)=\lim _{T \rightarrow \infty} \int_{-T}^{T} \widehat{g}(t) e^{\pi i(2 t+i y)|x|^{2}} d t
> $$
>
> The functions
>
> $$
> x \mapsto \int_{-T}^{T} \widehat{g}(t) e^{\pi i(2 t+i y)|x|^{2}} d t
> $$
>
> are Schwartz functions that converge to $f$ in $\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$ as $T \rightarrow \infty$, because $\widehat{g}$ is rapidly decreasing and we can therefore control the radial Schwartz seminorms of the error term
>
> $$
> x \mapsto \int_{\mathbb{R} \backslash[-T, T]} \widehat{g}(t) e^{\pi i(2 t+i y)|x|^{2}} d t .
> $$
>
> Furthermore, for each $T$, equally spaced Riemann sums for (2.24) converge to this function in $\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$, by the usual error estimate in terms of the derivative. These Riemann sums are linear combinations of complex Gaussians with $\tau=$ $2 t+i y$ for different values of $t$ in $\mathbb{R}$, as desired. $\square$



## 3. Functional equations and the group algebra $\mathbb{C}\left[\mathbf{P S L}_{2}(\mathbb{Z})\right]$

### 3.1. From interpolation to functional equations and back

As mentioned in (1.6) and (1.7), we consider the generating functions

$$
F(\tau, x)=\sum_{n \geq n_{0}} a_{n}(x) e^{2 \pi i n \tau}+2 \pi i \tau \sum_{n \geq n_{0}} \sqrt{2 n} b_{n}(x) e^{2 \pi i n \tau}
$$

and

$$
\widetilde{F}(\tau, x)=\sum_{n \geq n_{0}} \widetilde{a}_{n}(x) e^{2 \pi i n \tau}+2 \pi i \tau \sum_{n \geq n_{0}} \sqrt{2 n} \widetilde{b}_{n}(x) e^{2 \pi i n \tau}
$$

for the interpolation basis, where $x \in \mathbb{R}^{d}$ and $\tau$ is in the upper half-plane $\mathbb{H}=\{z \in \mathbb{C}: \operatorname{Im}(z)>0\}$. In equations (1.8)-(1.10), we derived functional equations for $F$ and $\widetilde{F}$ from the existence of an interpolation basis. We now show that the converse holds as well: the existence of a well-behaved solution to the functional equations (1.8)-(1.10) implies an interpolation theorem, regardless of the dimension.

**Theorem 3.1**. Suppose there exist smooth functions $F, \widetilde{F}: \mathbb{H} \times \mathbb{R}^{d} \rightarrow \mathbb{C}$ such that

- (1)  $F(\tau, x)$ and $\widetilde{F}(\tau, x)$ are holomorphic in $\tau$,

- (2)  $F(\tau, x)$ and $\widetilde{F}(\tau, x)$ are radial in $x$,

- (3)  for all nonnegative integers $k$ and $\ell$, the radial derivative $D_{x}$ with respect to $x$ satisfies the uniform bounds

  

$$
|x|^{k}\left|D_{x}^{\ell} F(\tau, x)\right|<\alpha_{k, \ell} \operatorname{Im}(\tau)^{-\beta_{k, \ell}}+\gamma_{k, \ell}|\tau|^{\delta_{k, \ell}}
$$

<!-- -->

- and

  

$$
|x|^{k}\left|D_{x}^{\ell} \widetilde{F}(\tau, x)\right|<\alpha_{k, \ell} \operatorname{Im}(\tau)^{-\beta_{k, \ell}}+\gamma_{k, \ell}|\tau|^{\delta_{k, \ell}}
$$

  for some nonnegative constants $\alpha_{k, \ell}, \beta_{k, \ell}, \gamma_{k, \ell}$, and $\delta_{k, \ell}$,

- (4)  in the special case $(k, \ell)=(0,0)$,

  

$$
\max (|F(\tau, x)|,|\widetilde{F}(\tau, x)|) \leq \alpha_{0,0} \operatorname{Im}(\tau)^{-\beta_{0,0}}
$$

  for $-1 \leq \operatorname{Re}(\tau) \leq 1$ and $x \in \mathbb{R}^{d}$, with $\beta_{0,0}>0$, and

- (5)  $F$ and $\widetilde{F}$ satisfy the functional equations (1.8)-(1.10), i.e.,

  

$$
\begin{aligned}
F(\tau+2, x)-2 F(\tau+1, x)+F(\tau, x) & =0, \\
\widetilde{F}(\tau+2, x)-2 \widetilde{F}(\tau+1, x)+\widetilde{F}(\tau, x) & =0, \text { and } \\
F(\tau, x)+(i / \tau)^{d / 2} \widetilde{F}(-1 / \tau, x) & =e^{\pi i \tau|x|^{2}} .
\end{aligned}
$$

Then $F$ and $\widetilde{F}$ have expansions of the form (3.1) and (3.2) with $n_{0}=1$, for some radial Schwartz functions $a_{n}, b_{n}, \widetilde{a}_{n}, \widetilde{b}_{n}$. Moreover, for every radial Schwartz function $f: \mathbb{R}^{d} \rightarrow \mathbb{R}$, the interpolation formula

$$
\begin{aligned}
f(x)= & \sum_{n=1}^{\infty} f(\sqrt{2 n}) a_{n}(x)+\sum_{n=1}^{\infty} f^{\prime}(\sqrt{2 n}) b_{n}(x) \\
& +\sum_{n=1}^{\infty} \widehat{f}(\sqrt{2 n}) \widetilde{a}_{n}(x)+\sum_{n=1}^{\infty} \widehat{f}^{\prime}(\sqrt{2 n}) \widetilde{b}_{n}(x),
\end{aligned}
$$

holds, and the right side converges absolutely. Finally, for fixed $k$ and $\ell$, the radial seminorms

$$
\begin{array}{ll}
\sup _{x \in \mathbb{R}^{d}}|x|^{k}\left|a_{n}^{(\ell)}(x)\right|, & \sup _{x \in \mathbb{R}^{d}}|x|^{k}\left|b_{n}^{(\ell)}(x)\right|, \\
\sup _{x \in \mathbb{R}^{d}}|x|^{k}\left|\widetilde{a}_{n}^{(\ell)}(x)\right|, & \sup _{x \in \mathbb{R}^{d}}|x|^{k}\left|\widetilde{b}_{n}^{(\ell)}(x)\right|
\end{array}
$$

all grow at most polynomially in $n$. Furthermore, $a_{1}=\widetilde{a}_{1}=b_{1}=\widetilde{b}_{1}=0$ if and only if $F(\tau, x)$ and $\widetilde{F}(\tau, x)$ are $o\left(e^{-2 \pi \operatorname{Im}(\tau)}\right)$ as $\operatorname{Im}(\tau) \rightarrow \infty$ in the strip $-1 \leq \operatorname{Re}(\tau) \leq 1$ with $x$ fixed.

This last statement concerns starting the interpolation formula at $n_{0}=2$, which Theorem 1.7 asserts is the case for $d=24$. The separate condition (4) is important for ruling out a contribution from $n=0$ in the interpolation formula; the restriction to the strip $-1 \leq \operatorname{Re}(\tau) \leq 1$ is because generic solutions to the recurrences in part (5) grow linearly in $\operatorname{Re}(\tau)$ (see (3.5)).

> [!proof]- Proof
> We begin by obtaining the expansion of $F$. The difference
>
> $$
> F(\tau+1, x)-F(\tau, x)
> $$
>
> is holomorphic in $\tau$ and invariant under $\tau \mapsto \tau+1$, by the functional equation
>
> $$
> F(\tau+2, x)-2 F(\tau+1, x)+F(\tau, x)=0 .
> $$
>
> Thus, for each $x$ there is a holomorphic function $g_{x}$ on the punctured disk $\{z \in \mathbb{C}: 0<|z|<1\}$ such that
>
> $$
> F(\tau+1, x)-F(\tau, x)=g_{x}\left(e^{2 \pi i \tau}\right),
> $$
>
> because $\tau \mapsto e^{2 \pi i \tau}$ is a covering map from $\mathbb{H}$ to the punctured disk. Furthermore, it follows from part (4) of the hypotheses that
>
> $$
> \lim _{z \rightarrow 0} g_{x}(z)=0
> $$
>
> and thus $g_{x}$ extends to a holomorphic function that vanishes at 0. By taking the Taylor series of $g_{x}$ about 0, we obtain coefficients $b_{n}(x)$ for $n \geq 1$ such that
>
> $$
> F(\tau+1, x)-F(\tau, x)=2 \pi i \sum_{n \geq 1} \sqrt{2 n} b_{n}(x) e^{2 \pi i n \tau} .
> $$
>
> To obtain $a_{n}(x)$, we remove the $b_{n}(x)$ terms and instead look at
>
> $$
> F(\tau, x)-\tau(F(\tau+1, x)-F(\tau, x)),
> $$
>
> which is again holomorphic in $\tau$ and invariant under $\tau \mapsto \tau+1$. The parenthetical expression decays exponentially as $\operatorname{Im}(\tau) \rightarrow \infty$ by (3.3), so the bound in part (4) again yields coefficients $a_{n}(x)$ for $n \geq 1$ such that
>
> $$
> F(\tau, x)-\tau(F(\tau+1, x)-F(\tau, x))=\sum_{n \geq 1} a_{n}(x) e^{2 \pi i n \tau} .
> $$
>
> Thus,
>
> $$
> F(\tau, x)=\sum_{n \geq 1} a_{n}(x) e^{2 \pi i n \tau}+2 \pi i \tau \sum_{n \geq 1} \sqrt{2 n} b_{n}(x) e^{2 \pi i n \tau} .
> $$
>
> Because of the symmetry of the hypotheses, the case of $\widetilde{F}$ works exactly the same way, with coefficients $\widetilde{a}_{n}(x)$ and $\widetilde{b}_{n}(x)$. The assertion at the end of the theorem statement about when $a_{1}=\widetilde{a}_{1}=b_{1}=\widetilde{b}_{1}=0$ is then an immediate consequence of formula (3.5) and its counterpart for $\widetilde{F}$.
>
> To check that the coefficients are radial Schwartz functions, we note that for any $y>0$,
>
> $$
> a_{n}(x)=\int_{-1+i y}^{i y}(F(\tau, x)-\tau(F(\tau+1, x)-F(\tau, x))) e^{-2 \pi i n \tau} d \tau
> $$
>
> and
>
> $$
> b_{n}(x)=\frac{1}{2 \pi i \sqrt{2 n}} \int_{-1+i y}^{i y}(F(\tau+1, x)-F(\tau, x)) e^{-2 \pi i n \tau} d \tau
> $$
>
> by orthogonality using (3.4) and (3.3). We can take radial derivatives in $x$ under the integral sign, because all the derivatives are continuous. If we do so and apply part (3) of the hypotheses, we find that the radial seminorms
>
> $$
> \sup _{x \in \mathbb{R}^{d}}|x|^{k}\left|a_{n}^{(\ell)}(x)\right| \quad \text { and } \quad \sup _{x \in \mathbb{R}^{d}}|x|^{k}\left|b_{n}^{(\ell)}(x)\right|
> $$
>
> are all finite, for any $k, \ell$, and $n$. Thus, $a_{n}$ and $b_{n}$ are Schwartz functions (see Lemma 2.1). Furthermore, if we take $y=1 / n$ and integrate over the straight line from -1+iy to $i y$, we find that these radial seminorms of $a_{n}$ and $b_{n}$ grow at most polynomially in $n$ for each $k$ and $\ell$. By symmetry, the same holds for $\widetilde{a}_{n}$ and $\widetilde{b}_{n}$ as well.
>
> These estimates imply that the sum
>
> $$
> \begin{aligned}
> & \sum_{n=1}^{\infty} f(\sqrt{2 n}) a_{n}(x)+\sum_{n=1}^{\infty} f^{\prime}(\sqrt{2 n}) b_{n}(x) \\
> & +\sum_{n=1}^{\infty} \widehat{f}(\sqrt{2 n}) \widetilde{a}_{n}(x)+\sum_{n=1}^{\infty} \widehat{f}^{\prime}(\sqrt{2 n}) \widetilde{b}_{n}(x),
> \end{aligned}
> $$
>
> converges absolutely whenever $f$ is a radial Schwartz function, and that this formula defines a continuous linear functional on $\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$.
>
> All that remains is to prove the interpolation formula. Fix $x_{0} \in \mathbb{R}^{d}$, and define the functional $\Lambda$ on $\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$ by
>
> $$
> \begin{aligned}
> \Lambda(f)= & \sum_{n=1}^{\infty} f(\sqrt{2 n}) a_{n}\left(x_{0}\right)+\sum_{n=1}^{\infty} f^{\prime}(\sqrt{2 n}) b_{n}\left(x_{0}\right) \\
> & +\sum_{n=1}^{\infty} \widehat{f}(\sqrt{2 n}) \widetilde{a}_{n}\left(x_{0}\right)+\sum_{n=1}^{\infty} \widehat{f}^{\prime}(\sqrt{2 n}) \widetilde{b}_{n}\left(x_{0}\right) \\
> & -f\left(x_{0}\right),
> \end{aligned}
> $$
>
> so that the interpolation formula for $x_{0}$ is equivalent to $\Lambda=0$. Because $\Lambda$ is continuous, it suffices to prove that $\Lambda(f)$ vanishes when $f$ is a complex Gaussian, i.e., $f(x)=e^{\pi i \tau|x|^{2}}$ with $\tau \in \mathbb{H}$, by Lemma 2.2. This condition amounts to the function equation
>
> $$
> F\left(\tau, x_{0}\right)+(i / \tau)^{d / 2} \widetilde{F}\left(-1 / \tau, x_{0}\right)=e^{\pi i \tau\left|x_{0}\right|^{2}},
> $$
>
> because $\widehat{f}(x)=(i / \tau)^{d / 2} e^{\pi i(-1 / \tau)|x|^{2}}$. Thus, the interpolation formula holds for all radial Schwartz functions, as desired. $\square$



**Theorem 3.1** reduces Theorem 1.7 to constructing $F$ and $\widetilde{F}$, but the only hint it gives for how to do so is the functional equations they must satisfy. The rest of Sections 3 and 4 consists of a detailed study of these functional equations, in terms of the right action of $\operatorname{PSL}_{2}(\mathbb{Z})$ via the slash operator $\left.\right|_{d / 2} ^{\tau}$ in the $\tau$ variable (assuming $d / 2$ is an even integer). Using the standard generators $S$ and $T$ from (2.3), the equation

$$
F(\tau, x)+(i / \tau)^{d / 2} \widetilde{F}(-1 / \tau, x)=e^{\pi i \tau|x|^{2}}
$$

expresses $F$ in terms of $\left.\widetilde{F}\right|_{d / 2} ^{\tau} S$ and vice versa (because $S^{2}=I$ ). It therefore suffices to construct $F$, from which we can obtain $\widetilde{F}$. The remaining functional equations are best stated in terms of the linear extension of the slash operator action (2.1) of $\mathrm{PSL}_{2}(\mathbb{Z})$ to the group algebra

$$
R=\mathbb{C}\left[\operatorname{PSL}_{2}(\mathbb{Z})\right]
$$

of finite formal linear combinations of elements of $\mathrm{PSL}_{2}(\mathbb{Z})$. The equation

$$
F(\tau+2, x)-2 F(\tau+1, x)+F(\tau, x)=0
$$

says $F$ is annihilated by the element $(T-I)^{2}=T^{2}-2 T+I$ of $R$, while

$$
\widetilde{F}(\tau+2, x)-2 \widetilde{F}(\tau+1, x)+\widetilde{F}(\tau, x)=0
$$

specifies the action of $S(T-I)^{2}$ on $F$ (see (4.5) below). Thus, the functional equations specify the action of the right ideal $\mathcal{I}=(T-I)^{2} \cdot R+S(T-I)^{2} \cdot R$ on $F$. This ideal does not amount to all of $R$, and in fact $\operatorname{dim}_{\mathbb{C}}(R / \mathcal{I})=6$, as we will see in Proposition 3.9. (For simplicity we write $R / \mathcal{I}$ rather than $\mathcal{I} \backslash R$, despite the fact that $\mathcal{I}$ is a right ideal.) To make further progress, we must understand the structure of $\mathcal{I}$ and the action of $\operatorname{PSL}_{2}(\mathbb{Z})$ on the six-dimensional vector space $R / \mathcal{I}$.

### 3.2. A six-dimensional representation of $\mathrm{SL}_{2}(\mathbb{Z})$

Many of our arguments use facts about a particular six-dimensional representation $\sigma$ of $\mathrm{SL}_{2}(\mathbb{Z})$, which we collect here for later reference. We will see in (3.18) that this representation describes the action of $\operatorname{PSL}_{2}(\mathbb{Z})$ on $R / \mathcal{I}$.

Recall that $\operatorname{PSL}_{2}(\mathbb{Z})$ has the subgroup $\overline{\Gamma(2)}$ of index 6, which is freely generated by $T^{2}=\left(\begin{array}{ll}1 & 2 \\ 0 & 1\end{array}\right)$ and $S T^{2} S=\left(\begin{array}{cc}-1 & 0 \\ 2 & -1\end{array}\right)$. The following lemma gives some standard bounds on the length of a word in these generators by the size of the matrix, in a way which will be useful for later applications such as Proposition 4.2. It follows from work of Eichler \[23\], but we give a direct proof. The idea of column domination that appears in part (1) dates back at least to Markov’s 1954 book on algorithms \[34, Chapter VI §10 2.5\].

Let $\|\gamma\|_{\text {Frob }}=\left(\operatorname{Tr}\left(\gamma \gamma^{t}\right)\right)^{1 / 2}$ denote the Frobenius norm of $\gamma \in \operatorname{SL}_{2}(\mathbb{R})$, i.e.,

$$
\left\|\left(\begin{array}{ll}
a & b \\
c & d
\end{array}\right)\right\|_{\text {Frob }}^{2}=a^{2}+b^{2}+c^{2}+d^{2} .
$$

We apply this norm also to elements of $\operatorname{PSL}_{2}(\mathbb{R})$, because $\|\gamma\|_{\text {Frob }}=\|-\gamma\|_{\text {Frob }}$. Recall that it is submultiplicative: $\left\|\gamma \gamma^{\prime}\right\|_{\text {Frob }} \leq\|\gamma\|_{\text {Frob }}\left\|\gamma^{\prime}\right\|_{\text {Frob }}$ for all $\gamma$ and $\gamma^{\prime}$.

**Lemma 3.2**. Let $\gamma_{1}=T^{2}$ and $\gamma_{2}=S T^{2} S$, so that every element $\gamma \in$ $\overline{\Gamma(2)} \subseteq \mathrm{PSL}_{2}(\mathbb{Z})$ has a unique expression as a finite reduced word $\gamma_{1}^{e_{1}} \gamma_{2}^{f_{1}} \gamma_{1}^{e_{2}} \cdots$, with each $e_{i}, f_{i} \in \mathbb{Z} \backslash\{0\}$ except perhaps $e_{1}=0$.

- (1)  (Column domination property) The second column of $\gamma$ has strictly greater Euclidean norm than the first column if and only if $\gamma$ ’s reduced word ends in a nonzero power of $\gamma_{1}=T^{2}$.

- (2)  The Frobenius norm of $\gamma$ satisfies

  

$$
\left|e_{1}\right|+\left|f_{1}\right|+\left|e_{2}\right|+\cdots \leq\|\gamma\|_{\text {Frob }}^{2} \leq\left(2+4 e_{1}^{2}\right)\left(2+4 f_{1}^{2}\right)\left(2+4 e_{2}^{2}\right) \cdots .
$$

- (3)  The initial subwords

  

$$
\gamma_{1}^{\operatorname{sgn}\left(e_{1}\right)}, \gamma_{1}^{2 \operatorname{sgn}\left(e_{1}\right)}, \ldots, \gamma_{1}^{e_{1}}, \gamma_{1}^{e_{1}} \gamma_{2}^{\operatorname{sgn}\left(f_{1}\right)}, \ldots, \gamma_{1}^{e_{1}} \gamma_{2}^{f_{1}}, \ldots, \gamma
$$

  of the reduced word of $\gamma$ have strictly increasing Frobenius norms.

Of course the column vectors of an element of $\mathrm{PSL}_{2}(\mathbb{Z})$ are defined only modulo multiplication by ±1, but that suffices for their norms to be well defined. The bounds in part (2) are not sharp, but they will suffice for our purposes.

> [!proof]- Proof
> Note that conjugating by $S$ maps $\left(\begin{array}{cc}a & b \\ c & d\end{array}\right)$ to $\left(\begin{array}{rr}d & -c \\ -b & a\end{array}\right)$, which interchanges the column norms as well as the generators $\gamma_{1}=T^{2}$ and $\gamma_{2}=S T^{2} S$. Because of this symmetry, part (1) implies that the first column of $\gamma$ has strictly greater Euclidean norm than the second column if and only if $\gamma$ ’s reduced word ends in a nonzero power of $\gamma_{2}=S T^{2} S$, and that only the identity element of $\overline{\Gamma(2)}$ has columns of the same Euclidean norm. We will prove these three statements together by induction on the total number of factors $\gamma_{1}^{e_{i}}$ or $\gamma_{2}^{f_{i}}$ in $\gamma$ ’s reduced word. The base case of powers $\gamma_{1}^{e_{1}}$ and $\gamma_{2}^{f_{1}}$ is straightforward. For the inductive step, by symmetry we reduce to the case where $\gamma$ has the form
>
> $$
> \gamma=\left(\begin{array}{ll}
> a & b \\
> c & d
> \end{array}\right)\left(\begin{array}{cc}
> 1 & 2 e \\
> 0 & 1
> \end{array}\right)=\left(\begin{array}{ll}
> a & b+2 e a \\
> c & d+2 e c
> \end{array}\right),
> $$
>
> where $\left(\begin{array}{cc}a & b \\ c & d\end{array}\right) \in \operatorname{PSL}_{2}(\mathbb{Z})$ is not the identity element, $e$ is a nonzero integer, and $a^{2}+c^{2}>b^{2}+d^{2}$ by the inductive assumption. The Euclidean norm squared of $\gamma$ ’s second column is
>
> $$
> h(e):=b^{2}+d^{2}+4 e^{2}\left(a^{2}+c^{2}\right)+4 e(a b+c d),
> $$
>
> and we must show that $h(e)>a^{2}+c^{2}$ when $e \neq 0$. Because $h(e)$ is quadratic in $e$ and $h(0)<a^{2}+c^{2}$, it suffices to show that $h( \pm 1)>a^{2}+c^{2}$. Indeed,
>
> $$
> \begin{aligned}
> h( \pm 1) & \geq b^{2}+d^{2}+4\left(a^{2}+c^{2}\right)-4 \sqrt{a^{2}+c^{2}} \sqrt{b^{2}+d^{2}} \\
> & =\left(2 \sqrt{a^{2}+c^{2}}-\sqrt{b^{2}+d^{2}}\right)^{2}>a^{2}+c^{2},
> \end{aligned}
> $$
>
> as desired, where the first inequality follows from the Cauchy-Schwarz inequality. This proves part (1).
>
> The upper bound in part (2) follows from the submultiplicativity of the Frobenius norm. The lower bound follows from part (3), because there are $\left|e_{1}\right|+\left|f_{1}\right|+\left|e_{2}\right|+\cdots$ initial subwords. Finally, part (3) follows from part (1) and the fact that $h(e)$ increases for $e \geq 1$ and decreases for $e \leq-1$ (it is a quadratic function of $e$ whose minimum occurs between $e=-1$ and $e=1$ ). $\square$



We next introduce some representations of $\mathrm{SL}_{2}(\mathbb{Z})$. First, we define the three-dimensional representation $\rho_{3}: \mathrm{SL}_{2}(\mathbb{Z}) \rightarrow \mathrm{GL}_{3}(\mathbb{Z})$ by the formula

$$
\rho_{3}\left(\begin{array}{ll}
a & b \\
c & d
\end{array}\right)=\left(\begin{array}{ccc}
a^{2} & 2 a b & -b^{2} \\
a c & a d+b c & -b d \\
-c^{2} & -2 c d & d^{2}
\end{array}\right) ;
$$

it is the restriction of a three-dimensional representation ${ }^{5}$ of $\operatorname{SL}_{2}(\mathbb{R})$ to $\operatorname{SL}_{2}(\mathbb{Z})$. We define $\rho_{2}: \mathrm{SL}_{2}(\mathbb{Z}) \rightarrow \mathrm{GL}_{2}(\mathbb{Z})$ by its action on the generators,

$$
\rho_{2}(T)=\rho_{2}\left(\begin{array}{ll}
1 & 1 \\
0 & 1
\end{array}\right)=\left(\begin{array}{rl}
-1 & 1 \\
0 & 1
\end{array}\right) \text { and } \rho_{2}(S)=\rho_{2}\left(\begin{array}{rr}
0 & -1 \\
1 & 0
\end{array}\right)=\left(\begin{array}{rr}
0 & -1 \\
-1 & 0
\end{array}\right) ;
$$

its image is a dihedral group of order 6 and its kernel is $\Gamma(2)$, so $\rho_{2}$ is just a faithful representation of the dihedral group $\operatorname{SL}_{2}(\mathbb{Z}) / \Gamma(2)$. Finally, define the function $\vec{v}: \mathrm{SL}_{2}(\mathbb{Z}) \rightarrow \mathbb{Z}^{2}$ by $\vec{v}(S)=(0,0)$ and $\vec{v}(T)=(1,-1)$ (thought of as row vectors), and then in general by the cocycle formula

$$
\vec{v}\left(\gamma \gamma^{\prime}\right)=\vec{v}(\gamma) \rho_{2}\left(\gamma^{\prime}\right)+\vec{v}\left(\gamma^{\prime}\right) ;
$$

to check that this cocycle is well defined, we can define it via (3.9) on the free group generated by $S$ and $T$, and then check that it annihilates $S^{2}$ and $(S T)^{3}$, so that it factors though $\operatorname{PSL}_{2}(\mathbb{Z})$. Then

$$
\rho(\gamma)=\left(\begin{array}{ccc}
\rho_{3}(\gamma) & 0 & 0 \\
0 & 1 & \vec{v}(\gamma) \\
0 & 0 & \rho_{2}(\gamma)
\end{array}\right)
$$

defines a six-dimensional representation of $\operatorname{SL}_{2}(\mathbb{Z})$. Many of our later calculations use a conjugate $\sigma$ of $\rho$ defined by

$$
\sigma(\gamma)=g_{\rho \sigma}^{-1} \rho(\gamma) g_{\rho \sigma},
$$

where

$$
g_{\rho \sigma}=\left(\begin{array}{rrrrrr}
1 & 0 & 1 & -1 & 0 & -1 \\
1 & 0 & 0 & -1 & 0 & 0 \\
1 & -1 & 0 & -1 & 1 & 0 \\
3 & -1 & -1 & 3 & -1 & -1 \\
-2 & 0 & 2 & -2 & 0 & 2 \\
2 & -2 & 0 & 2 & -2 & 0
\end{array}\right),
$$

> [!note]- Source note
> ${ }^{5}$ There is a unique irreducible, continuous representation of $\mathrm{SL}_{2}(\mathbb{R})$ of each finite dimension, up to isomorphism.

which is characterized by its values

$$
\sigma(S)=\left(\begin{array}{llllll}
0 & 0 & 0 & 1 & 0 & 0 \\
0 & 0 & 1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 & 0 & 0 \\
1 & 0 & 0 & 0 & 0 & 0 \\
0 & 0 & 0 & 0 & 0 & 1 \\
0 & 0 & 0 & 0 & 1 & 0
\end{array}\right) \quad \text { and } \quad \sigma(T)=\left(\begin{array}{rrrrrr}
0 & 1 & 0 & 0 & 0 & 0 \\
-1 & 2 & 0 & 0 & 0 & 0 \\
2 & 0 & 0 & 0 & 0 & -1 \\
0 & 0 & 0 & 0 & 1 & 0 \\
0 & 0 & 0 & -1 & 2 & 0 \\
0 & 0 & -1 & 2 & 0 & 0
\end{array}\right)
$$

on the generators (2.3). See the paragraph after the proof of Proposition 3.9 for more discussion of the role of $\sigma$ in this paper and its relationship with $\rho$.

The next result shows that the (integral) matrix entries of $\rho(\gamma)$ and $\sigma(\gamma)$ do not grow quickly in terms of those of $\gamma$.

**Lemma 3.3**. There exist absolute constants $C, N>0$ such that each matrix entry of $\rho\left(\begin{array}{cc}a & b \\ c & d\end{array}\right)$ and of $\sigma\left(\begin{array}{cc}a & b \\ c & d\end{array}\right)$ is bounded by $C\left(a^{2}+b^{2}+c^{2}+d^{2}\right)^{N}$ in absolute value.

The boundedness assertion in this lemma depends on the realization of the abstract group $\mathrm{SL}_{2}(\mathbb{Z})$ in integer matrices. In particular, it implies that the restrictions of $\rho$ or $\sigma$ to free subgroups of $\mathrm{SL}_{2}(\mathbb{Z})$ satisfy the same bound, a fact that is false for general representations of these subgroups. For example, the entries of $\sigma(T)^{n}$ grow only polynomially in $n$, while exponential growth can occur for other representations of the subgroup $\langle T\rangle$.

> [!proof]- Proof
> The assertions for these two conjugate representations are equivalent. The representation $\rho_{3}$ satisfies this boundedness condition by virtue of its explicit algebraic formula in (3.8), while $\rho_{2}$ has a finite image. Thus it suffices to verify that $\vec{v}(\gamma)$ with $\gamma=\left(\begin{array}{cc}a & b \\ c & d\end{array}\right)$ satisfies the claimed bound. Furthermore, formula (3.9) with $\gamma \in \Gamma(2)$ and $\gamma^{\prime}$ one of the six coset representatives for $\Gamma(2)$ shows that it suffices to prove this last bound for $\gamma \in \Gamma(2)$. Because $\Gamma(2)$ is the kernel of $\rho_{2}$, formula (3.9) restricted to $\Gamma(2)$ shows that $\vec{v}$ is a homomorphism from $\Gamma(2)$ to $\mathbb{Z} \oplus \mathbb{Z}$. Writing $\gamma$ as $\gamma_{1}^{e_{1}} \gamma_{2}^{f_{1}} \gamma_{1}^{e_{2}} \cdots$ as in the statement of Lemma 3.2, we see that the entries of $\vec{v}(\gamma)$ are bounded in absolute value by a constant multiple of $\left|e_{1}\right|+\left|f_{1}\right|+\left|e_{2}\right|+\cdots$, and the result follows from part (2) of Lemma 3.2. □



### 3.3. The group algebra $R=\mathbb{C}\left[\operatorname{PSL}_{2}(\mathbb{Z})\right]$

In constructing a solution to the identities (1.8)-(1.10), it is convenient to use the slash operator action of $R=\mathbb{C}\left[\operatorname{PSL}_{2}(\mathbb{Z})\right]$. Then (1.8)-(1.10) state that

$$
F+\left.i^{d / 2} \widetilde{F}\right|_{d / 2} ^{\tau} S=e^{\pi i \tau|x|^{2}} \quad \text { and }\left.\quad F\right|_{d / 2} ^{\tau}(T-I)^{2}=\left.\widetilde{F}\right|_{d / 2} ^{\tau}(T-I)^{2}=0,
$$

where $I$ denotes the identity element while $S$ and $T$ are defined by (2.3). This subsection is devoted to studying some properties of $R$ that are used later in the paper, in particular quotients of the translation action of $\operatorname{PSL}_{2}(\mathbb{Z})$ on $R$. Recall that $\operatorname{PSL}_{2}(\mathbb{Z})$ is the free product of the subgroups $\{I, S\}$ and $\{I, S T, S T S T\}$. If we write

$$
x=S \quad \text { and } \quad y=S T,
$$

then every element $\gamma$ of $\Gamma=\operatorname{PSL}_{2}(\mathbb{Z})=\left\langle x, y \mid x^{2}=y^{3}=1\right\rangle$ has a unique reduced expression as a product $w_{1} w_{2} \cdots w_{\ell}$, where $\ell=\ell(\gamma)$ is the length of the product, each $w_{j}$ is either $x, y$, or $y^{2}$, and the only allowable consecutive pairs $w_{j}$ and $w_{j+1}$ are

$$
\left(w_{j}, w_{j+1}\right)=(x, y),\left(x, y^{2}\right),(y, x), \text { or }\left(y^{2}, x\right) .
$$

We extend the notion of length to $R=\mathbb{C}[\Gamma]$ by defining $\ell\left(\sum_{\gamma \in \Gamma} c_{\gamma} \gamma\right)$ to be the maximum of all $\ell(\gamma)$ for which $c_{\gamma} \neq 0$ (otherwise, $\ell(0)=-\infty$ ).

The order two element $x=S$ acts by left multiplication on $R$, which can be diagonalized into ±1 eigenspaces using the decomposition

$$
r=\frac{I+S}{2} r+\frac{I-S}{2} r
$$

for $r \in R$. In particular,

$$
\{r \in R:(S \pm I) r=0\}=(S \mp I) R .
$$

Similarly we obtain

$$
\{r \in R:(y-1) r=0\}=\left(y^{2}+y+1\right) R
$$

from the idempotent decomposition

$$
r=\sum_{j=0}^{2} \frac{1+e^{2 \pi i j / 3} y+e^{4 \pi i j / 3} y^{2}}{3} r
$$

into three distinct eigenspaces for left multiplication by $y$. The equation $(T-I) v=w$ is a discretization of the derivative from singlevariable calculus, and it can be solved using a discretization of the integral as follows.

**Lemma 3.4**. Let $w=\sum_{\gamma \in \Gamma} c_{\gamma} \gamma$ with $c_{\gamma} \in \mathbb{C}$. Then there exists a solution $v \in R$ to

$$
(T-I) v=(x y-1) v=w
$$

if and only if $\sum_{n \in \mathbb{Z}} c_{(x y)^{n} \gamma}=0$ for all $\gamma$, in which case the unique solution in $R$ is $v=\sum_{\gamma \in \Gamma} d_{\gamma} \gamma$ with $d_{\gamma}=\sum_{n>0} c_{(x y)^{n} \gamma}$.

> [!proof]- Proof
> Suppose $v=\sum_{\gamma \in \Gamma} d_{\gamma} \gamma$. Then $(x y-1) v=w$ means $c_{\gamma}=d_{(x y)^{-1} \gamma}-$ $d_{\gamma}$ for all $\gamma$, and hence $\sum_{n \in \mathbb{Z}} c_{(x y)^{n} \gamma}=0$ via telescoping. Conversely, if $\sum_{n \in \mathbb{Z}} c_{(x y)^{n} \gamma}=0$ for all $\gamma$, then only finitely many of the numbers $d_{\gamma}:=$ $\sum_{n>0} c_{(x y)^{n} \gamma}$ are nonzero, and they satisfy $d_{(x y)^{-1} \gamma}-d_{\gamma}=c_{\gamma}$, as desired. To see that the solution is unique, note that $(x y-1) v=0$ implies $d_{\gamma}=d_{(x y)^{-1} \gamma}$ for all $\gamma$, which can happen only when $v=0$ because the coefficients have finite support. $\square$



**Corollary 3.5**. Suppose $w=\sum_{\gamma} c_{\gamma} \gamma$ and there exists $\gamma \in \Gamma$ such that $c_{(x y)^{n} \gamma} \neq 0$ for exactly one $n \in \mathbb{Z}$. Then $w \notin(T-I) R$.

**Lemma 3.6**. The set of all $v \in R$ for which there exist $w \in R$ satisfying

$$
(T-I) v=(S+I) w
$$

is the right ideal $\left(y^{2}-y+1\right)(x+1) R$. In other words,

$$
\{v \in R:(x y-1) v \in(x+1) R\}=\left(y^{2}-y+1\right)(x+1) R .
$$

> [!proof]- Proof
> Because $x y-1=(x+1) y-(y+1)$, we see that $(x y-1) v \in(x+1) R$ if and only if $(y+1) v \in(x+1) R$. However, $y+1$ is invertible in the ring $R$, with multiplicative inverse $\left(y^{2}-y+1\right) / 2$, because $y^{3}=1$. Thus, $(y+1) v \in(x+1) R$ is equivalent to $v \in\left(y^{2}-y+1\right)(x+1) R$, as desired. $\square$



**Lemma 3.7**. The set of all $v \in R$ for which there exist $w \in R$ satisfying

$$
(T-I) v=(S-I) w
$$

is the right ideal $\left(y^{2}+y+1\right) R$.

> [!proof]- Proof
> The identity $(x y-1)\left(y^{2}+y+1\right)=(x-1)\left(y^{2}+y+1\right)$ shows that any element of that ideal provides a solution. Conversely, if $(x y-1) v=(x-1) w$, then multiplying by $x$ shows that
>
> $$
> (1-x) w=(y-x) v=(y-1) v-(x-1) v
> $$
>
> and hence $(y-1) v \in(x-1) R$. We will show that $(x-1) R \cap(y-1) R=\{0\}$, from which it follows that $(y-1) v=0$ and thus $v \in\left(y^{2}+y+1\right) R$ by (3.14), as needs to be shown. If $(y-1) v \in(x-1) R$, we may write $y v-v=x u-u$, for some $u=\sum_{\gamma} c_{\gamma} \gamma$ for which $c_{\gamma}=0$ if $\gamma$ ’s reduced word begins with $x$ (such $\gamma$ can be replaced by $-x \gamma$, which does not start with $x$, because $(x-1)(-x)=x-1$ ). Multiplying both sides by $y^{2}+y+1$ on the left annihilates $(y-1) v$ and yields $y^{2} x u+y x u=y^{2} u+y u-x u+u$. If $u$ is nonzero, then the right side of this equation has length at most $\ell(u)+1$, while the left side has terms having length $\ell(u)+2$ which cannot cancel each other. Thus $u=0$, proving that $(x-I) R \cap(y-I) R=\{0\}$. $\square$



### 3.3.1. Some ideals of $R=\mathbb{C}\left[\operatorname{PSL}_{2}(\mathbb{Z})\right]$

Define the right ideals

$$
\begin{aligned}
\mathcal{I} & =(T-I)^{2} \cdot R+S(T-I)^{2} \cdot R, \\
\mathcal{I}_{+} & =(S+I) \cdot R+(T-I)^{2} \cdot R, \\
\mathcal{I}_{-} & =(S-I) \cdot R+(T-I)^{2} \cdot R, \\
\widetilde{\mathcal{I}}_{+} & =\left(T-2 I+T^{-1}-2 S\right) \cdot R+(I-S T S) \cdot R, \text { and } \\
\widetilde{\mathcal{I}}_{-} & =\left(T-2 I+T^{-1}+2 S\right) \cdot R+(I+S T S) \cdot R
\end{aligned}
$$

of $R$. (We treat $\pm 1$ and ± synonymously in subscripts.) As mentioned at the end of Section 3.1, $\mathcal{I}$ consists of the elements of $R$ whose action on the generating function $F$ is determined by the functional equations from Theorem 3.1. The ideals $\mathcal{I}_{ \pm}$play the same role when we decompose $F$ into eigenfunctions for $S$ (see also part (3) of Proposition 3.9), while the ideals $\widetilde{\mathcal{I}}_{ \pm}$are characterized by Proposition 3.11 and will be used to describe the residues of the kernels constructed in Theorem 4.3. Note in particular that $\mathcal{I} \subseteq \mathcal{I}_{ \pm}$, because $S(T-$ $I)^{2}=(S \pm I)(T-I)^{2} \mp(T-I)^{2}$, and $\mathcal{I}_{+} \cap \mathcal{I}_{-}=\mathcal{I}$, because $S r \equiv \pm r(\bmod \mathcal{I})$ for $r \in \mathcal{I}_{ \pm}$, so $r \equiv-r(\bmod \mathcal{I})$ for $r \in \mathcal{I}_{+} \cap \mathcal{I}_{-}$.

**Proposition 3.8**. The sums defining the ideals $\mathcal{I}, \mathcal{I}_{+}$, and $\mathcal{I}_{-}$are all direct sums (i.e., these ideals are free modules of rank 2 over $R$ ).

> [!proof]- Proof
> To deal with $\mathcal{I}$, suppose that $(T-I)^{2} r=S(T-I)^{2} r^{\prime}$ for some $r, r^{\prime} \in R$. Multiply both sides by $S$ and combine to obtain the identity $(I-\varepsilon S)(T-I)^{2}\left(r+\varepsilon r^{\prime}\right)=0$ for $\varepsilon= \pm 1$. By (3.13), this shows $(T-I)^{2}\left(r+\varepsilon r^{\prime}\right) \in$ $(S+\varepsilon I) R$. From this we see that the assertion for $\mathcal{I}$ follows from those for $\mathcal{I}_{ \pm}$.
>
> First consider $\mathcal{I}_{+}$and $u, w \in R$ for which $(T-I)^{2} u=(S+I) w$. By Lemma 3.6, $(T-I) u \in\left(y^{2}-y+1\right)(x+1) R$, where $x=S$ and $y=S T$ as above. We will prove that there is no $u$ for which $(T-I) u$ is a nonzero member of this ideal, using Corollary 3.5. Suppose $(T-I) u=\left(y^{2}-y+1\right)(x+1) r$ for some $r \in R$. Without loss of generality, we may assume $r=r_{0}+y r_{1}+y^{2} r_{2}$, where $r_{0} \in \mathbb{C}$ and the reduced words occurring in $r_{1}$ or $r_{2}$ all start with $x$ or are the identity. (The nontrivial part of this assertion is that we can take $r_{0} \in \mathbb{C}$, which holds because we can use the identity $(x+1) x=x+1$ to incorporate any other terms from $r_{0}$ to $\mathbb{C}, r_{1}$, or $r_{2}$.) Then $\left(y^{2}-y+1\right)(x+1) r$ equals
>
> $$
> \begin{aligned}
> & y^{2} x\left(r_{0}+y r_{1}+y^{2} r_{2}\right)-y x\left(r_{0}+y r_{1}+y^{2} r_{2}\right)+x\left(r_{0}+y r_{1}+y^{2} r_{2}\right) \\
> & \quad+y^{2}\left(r_{0}+y r_{1}+y^{2} r_{2}\right)-y\left(r_{0}+y r_{1}+y^{2} r_{2}\right)+\left(r_{0}+y r_{1}+y^{2} r_{2}\right) .
> \end{aligned}
> $$
>
> Assume now that $r_{1}$ and $r_{2}$ are not both zero and that $\ell\left(r_{2}\right) \geq \ell\left(r_{1}\right)$, so that $\ell((T-I) u) \leq \ell\left(r_{2}\right)+3$. Choose $\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})$ occurring in $r_{2}$ with $\ell(\gamma)=\ell\left(r_{2}\right)$. The group elements $(x y)^{n} y x y^{2} \gamma=\left(y^{2} x\right)^{-n} y x y^{2} \gamma$ have length $2 n+2+\ell\left(r_{2}\right)$ (if $n \geq 1)$ or $-2 n+3+\ell\left(r_{2}\right)$ (if $n \leq 0$ ), and so cannot occur in $(T-I) u$ unless $n=0$, when they occur in exactly one place, namely in $-y x y^{2} r_{2}$ (they do not occur in the three terms in the second line because those have length at most $\ell\left(r_{2}\right)+1$ ). Corollary 3.5 then proves there is no solution in this case. The same argument applies if $\ell\left(r_{1}\right)>\ell\left(r_{2}\right)$ : if $\gamma$ occurs in $r_{1}$ with $\ell(\gamma)=\ell\left(r_{1}\right)$, then the group elements $(x y)^{n} y x y \gamma$ occur only in $-y x y r_{1}$ and with $n=0$. Thus $r_{1}=r_{2}=0$, and unless $r_{0}=0$ we may renormalize to set $r_{0}=1$ and obtain $(T-I) u=y^{2} x-y x+x+y^{2}-y+1$. Now $y x$ is the only term in this expression of the form $(x y)^{n} y x$, and we again obtain a contradiction from Corollary 3.5.
>
> The case of $\mathcal{I}_{-}$is slightly simpler: here $(T-I)^{2} u=(S-I) w$ implies $(T-I) u \in\left(y^{2}+y+1\right) R$ by Lemma 3.7. Suppose $(T-I) u=\left(y^{2}+y+1\right) r$ with $r \in R$. This time there is no loss in generality in assuming $r=r_{0}+x r_{1}$, where $r_{0} \in \mathbb{C}$ and $r_{1}$ does not begin with $x$, because $y^{2}+y+1$ annihilates both $y-1$ and $y^{2}-1$. Now
>
> $$
> \left(y^{2}+y+1\right) r=r_{0} y^{2}+r_{0} y+r_{0}+y^{2} x r_{1}+y x r_{1}+x r_{1} .
> $$
>
> The terms occurring in $(x y)^{n} y x r_{1}$ occur in this expression only if $n=0$, and thus Corollary 3.5 applies unless possibly $r_{1}=0$. If $r_{1}=0$, then the term $(x y)^{n} y$ occurs only for $n=0$, and so we conclude that $(T-I) u=0$, as desired. $\square$



**Proposition 3.9**. The ideals $\mathcal{I}, \mathcal{I}_{+}$, and $\mathcal{I}_{-}$of $R$ have the following properties:

- (1)  $\operatorname{dim}_{\mathbb{C}} R / \mathcal{I}=6$ and

  

$$
M_{1}=I, \quad M_{2}=T, \quad M_{3}=T S, \quad M_{4}=S, \quad M_{5}=S T, \quad M_{6}=S T S
$$

  are a basis of $R / \mathcal{I}$,

- (2)  $\operatorname{dim}_{\mathbb{C}} R / \mathcal{I}_{ \pm}=3$ and $I, T, T S$ are a basis of $R / \mathcal{I}_{ \pm}$, and

- (3)  $\mathcal{I}_{\varepsilon}=\{r \in R:(S-\varepsilon I) r \in \mathcal{I}\}$ for $\varepsilon= \pm 1$.

> [!proof]- Proof
> Consider the six-dimensional representation $\sigma$ of $\operatorname{PSL}_{2}(\mathbb{Z})$ defined in (3.10). By linearity $\sigma$ further extends to an algebra homomorphism from $R=\mathbb{C}\left[\operatorname{PSL}_{2}(\mathbb{Z})\right]$ to $\mathbb{C}^{6 \times 6}$, whose first row vanishes on $\mathcal{I}$ because the first rows of both $\sigma\left(S(T-I)^{2}\right)$ and $\sigma\left((T-I)^{2}\right)$ vanish.
>
> We begin by proving that $M_{1}, \ldots, M_{6}$ span $R / \mathcal{I}$. If $\vec{M}$ denotes the column vector $\left(M_{1}, \ldots, M_{6}\right) \in R^{6}$, then the calculations
>
> $$
> \begin{aligned}
> \vec{M} \cdot S & =\left(\begin{array}{c}
> S \\
> T S \\
> T \\
> T \\
> S T S \\
> S T
> \end{array}\right)=\sigma(S) \vec{M} \quad \text { and } \\
> \vec{M} \cdot T & =\left(\begin{array}{c}
> T \\
> T^{2} \\
> T S T \\
> S T \\
> S T T^{2} \\
> S T S T
> \end{array}\right)=\left(\begin{array}{c}
> T \\
> -I+2 T+(T-I)^{2} \\
> 2-S T S+S(T-I)^{2} T^{-1} S \\
> S T \\
> 2 S T-S+S(T-I)^{2} \\
> 2 S-T S+(T-I)^{2} T^{-1} S
> \end{array}\right) \\
> & =\sigma(T) \vec{M}+(T-I)^{2} \cdot\left(\begin{array}{c}
> 0 \\
> I \\
> 0 \\
> 0 \\
> 0 \\
> T^{-1} S
> \end{array}\right)+S(T-I)^{2} \cdot\left(\begin{array}{c}
> 0 \\
> 0 \\
> T^{-1} S \\
> 0 \\
> 0
> \end{array}\right)
> \end{aligned}
> $$
>
> show that
>
> $$
> \vec{M} \cdot \gamma \in \sigma(\gamma) \vec{M}+\mathcal{I}^{6}
> $$
>
> for every $\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})$, because we inductively obtain
>
> $$
> \vec{M} \cdot \gamma \gamma^{\prime} \in\left(\sigma(\gamma) \vec{M}+\mathcal{I}^{6}\right) \cdot \gamma^{\prime} \in \sigma(\gamma) \sigma\left(\gamma^{\prime}\right) \vec{M}+\mathcal{I}^{6} .
> $$
>
> (In fact, (3.18) is the motivation for our definition of $\sigma$.) It follows that $\gamma$, which is the first entry of $\vec{M} \cdot \gamma$, is a linear combination of $M_{1}, \ldots, M_{6}$ plus an element of $\mathcal{I}$.
>
> To show that $M_{1}, \ldots, M_{6}$ are linearly independent in $R / \mathcal{I}$, we begin by checking that $\sigma\left(M_{i}\right)$ has first row entries that are all 0 except for a 1 in the $i$-th position. Because the first row of $\sigma(r)$ vanishes for all $r \in \mathcal{I}$, no nontrivial linear combination of $M_{1}, \ldots, M_{6}$ can lie in $\mathcal{I}$, which completes the proof of part (1). (Note also that examining the first row of $\sigma$ gives a convenient algorithm for reducing elements of $\operatorname{PSL}_{2}(\mathbb{Z})$ modulo $\mathcal{I}$.)
>
> Next we prove part (2). First, we observe that left multiplication by $S$ preserves each of $\mathcal{I}$ and $\mathcal{I}_{ \pm}$; for $\mathcal{I}$ this preservation follows immediately from the definition of $\mathcal{I}$, and for $\mathcal{I}_{ \pm}$it follows from the calculations in the paragraph containing (3.15). Because $I, T, T S, S, S T$, and $S T S$ span $R / \mathcal{I}$, and $S$ acts on the left by $\mp 1$ modulo $\mathcal{I}_{ \pm}$, we see that $I, T$, and $T S$ span $R / \mathcal{I}_{ \pm}$. Now let $\pi: R \rightarrow\left(R / \mathcal{I}_{+}\right) \oplus\left(R / \mathcal{I}_{-}\right)$be the direct sum of the projections modulo these ideals. Because $\mathcal{I}_{+} \cap \mathcal{I}_{-}=\mathcal{I}$, the kernel of $\pi$ is $\mathcal{I}$, and thus $R / \mathcal{I}$ maps injectively to $\left(R / \mathcal{I}_{+}\right) \oplus\left(R / \mathcal{I}_{-}\right)$. We have seen that $R / \mathcal{I}_{ \pm}$are both at most three-dimensional, while $R / \mathcal{I}$ is six-dimensional by part (1). Thus, $\operatorname{dim}_{\mathbb{C}} R / \mathcal{I}_{ \pm}=3$, and $I, T$, and $T S$ form a basis.
>
> All that remains is to prove part (3). Since $(S-\varepsilon I)(S+\varepsilon I)=0$ and $(S-\varepsilon I)(T-I)^{2} r=S(T-I)^{2} r+(T-I)^{2}(-\varepsilon r)$ lies in $\mathcal{I}$ for all $r \in R$, it is clear that left multiplication by $S-\varepsilon I$ maps $\mathcal{I}_{\varepsilon}$ to $\mathcal{I}$. To show the reverse inclusion, suppose that
>
> $$
> (S-\varepsilon I) r=(T-I)^{2} r_{1}+S(T-I)^{2} r_{2} \in \mathcal{I}
> $$
>
> for some $r, r_{1}, r_{2} \in R$, and hence after multiplying both sides by $S$,
>
> $$
> -\varepsilon(S-\varepsilon I) r=(T-I)^{2} r_{2}+S(T-I)^{2} r_{1} .
> $$
>
> Combining, we see that $2(S-\varepsilon I) r=(S-\varepsilon I)(T-I)^{2}\left(r_{2}-\varepsilon r_{1}\right)$ and hence $(S-\varepsilon I)\left(2 r-(T-I)^{2}\left(r_{2}-\varepsilon r_{1}\right)\right)=0$. By (3.13), $2 r-(T-I)^{2}\left(r_{2}-\varepsilon r_{1}\right) \in(S+\varepsilon I) R$, which implies $r \in \mathcal{I}_{\varepsilon}$. $\square$



Note that (3.18) gives us a natural interpretation of $\sigma$ in terms of the right action of $\operatorname{PSL}_{2}(\mathbb{Z})$ on the six-dimensional vector space $R / \mathcal{I}$. From this perspective, the conjugacy between $\sigma$ and $\rho$ in Section 3.2 means $R / \mathcal{I}$ must decompose into the direct sum of two three-dimensional right $R$-modules. These submodules are the subspaces $\mathcal{I}_{ \pm} / \mathcal{I}$ of $R / \mathcal{I}$, which are spanned by $I \pm S$, $(I \pm S) T$, and $(I \pm S) T S$. Here, $\mathcal{I}_{-} / \mathcal{I}$ corresponds to $\rho_{3}$, while $\mathcal{I}_{+} / \mathcal{I}$ has a two-dimensional submodule corresponding to $\rho_{2}$, namely $\left(\mathcal{I}_{+} \cap \mathcal{I}_{\text {aug }}\right) / \mathcal{I}$, where $\mathcal{I}_{\text {aug }}$ is the augmentation ideal of $R$. (Recall that the augmentation ideal is the two-sided ideal generated by $\gamma-I$ with $\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})$. It follows immediately from the definitions of $\mathcal{I}_{ \pm}$that $\mathcal{I}_{-} \subseteq \mathcal{I}_{\text {aug }}$, while $\mathcal{I}_{+} \nsubseteq \mathcal{I}_{\text {aug }}$.) Choosing a basis compatible with the above structure led us to the representation $\rho$ and the intertwining operator $g_{\rho \sigma}$ introduced in Section 3.2. Note that the reason why $\mathcal{I}_{+} / \mathcal{I}$ has a two-dimensional submodule rather than a two-dimensional quotient is that $\sigma$ is a left representation, while we have a right action of $R$ on $R / \mathcal{I}$. This discrepancy is unfortunate, but avoiding it would require breaking convention by either using right representations or replacing the slash operator with a left action.

Since $\mathcal{I}=(T-I)^{2} \cdot R+S(T-I)^{2} \cdot R$ is free as a right $R$-module, for each $r \in R$ there exist unique column vectors $\vec{N}_{1}(r), \vec{N}_{2}(r) \in R^{6}$ such that

$$
\vec{M} \cdot r=\sigma(r) \vec{M}+(T-I)^{2} \cdot \vec{N}_{1}(r)+S(T-I)^{2} \cdot \vec{N}_{2}(r) .
$$

It follows that

$$
\vec{N}_{i}\left(r_{1} r_{2}\right)=\sigma\left(r_{1}\right) \vec{N}_{i}\left(r_{2}\right)+\vec{N}_{i}\left(r_{1}\right) \cdot r_{2}
$$

for $i=1,2$ and $r_{1}, r_{2} \in R$, with the cocycle relation (3.20) describing the composition law for multiple applications of (3.19). Repeated applications of (3.20) result in the more general formula

$$
\begin{aligned}
\vec{N}_{i}\left(r_{1} r_{2} \cdots r_{n}\right)= & \sigma\left(r_{1} \cdots r_{n-1}\right) \vec{N}_{i}\left(r_{n}\right) \\
& +\sigma\left(r_{1} \cdots r_{n-2}\right) \vec{N}_{i}\left(r_{n-1}\right) \cdot r_{n} \\
& +\sigma\left(r_{1} \cdots r_{n-3}\right) \vec{N}_{i}\left(r_{n-2}\right) \cdot r_{n-1} r_{n} \\
& +\cdots+\vec{N}_{i}\left(r_{1}\right) \cdot r_{2} \cdots r_{n}
\end{aligned}
$$

for more than two factors.

**Lemma 3.10**. There exist positive constants $C$ and $N$ such that for all $\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})$, the entries of $\vec{N}_{i}(\gamma)$ have the form $\sum_{\delta \in \operatorname{PSL}_{2}(\mathbb{Z})} n_{\delta} \delta$, with $\sum_{\delta}\left|n_{\delta}\right| \leq$ $C\|\gamma\|_{\text {Frob }}^{N}$ and $\|\delta\|_{\text {Frob }} \leq C\|\gamma\|_{\text {Frob }}$ whenever $n_{\delta} \neq 0$.

> [!proof]- Proof
> Formula (3.20) reduces the claim to $\gamma \in \overline{\Gamma(2)}$, as can be seen by taking $r_{2} \in \overline{\Gamma(2)}$ and $r_{1}$ one of the six coset representatives of $\overline{\Gamma(2)}$. Lemma 3.3 shows the existence of constants $C_{0}, N_{0}>0$ such that the matrix entries of $\sigma(\gamma)$ are bounded by $C_{0}\|\gamma\|_{\text {Frob }}^{N_{0}}$ in absolute value. Factor $\gamma=\gamma_{1}^{e_{1}} \gamma_{2}^{f_{1}} \gamma_{1}^{e_{2}} \cdots$, with $\gamma_{1}=T^{2}$ and $\gamma_{2}=S T^{2} S$ as in Lemma 3.2, and refine the factorization to $\gamma=r_{1} \ldots r_{n}$ with $r_{i} \in\left\{\gamma_{1}^{ \pm 1}, \gamma_{2}^{ \pm 1}\right\}$ and $n=\left|e_{1}\right|+\left|f_{1}\right|+\left|e_{2}\right|+\cdots \leq\|\gamma\|_{\text {Frob }}^{2}$ by part (2) of Lemma 3.2. By part (3) of Lemma 3.2, $\left\|r_{1} r_{2} \cdots r_{i}\right\|_{\text {Frob }}$ is an increasing function of $i$, while $\left\|r_{i} r_{i+1} \cdots r_{n}\right\|_{\text {Frob }}$ is decreasing. Then (3.21) expresses $\vec{N}_{i}(\gamma)$ as a combination of $n$ terms, each of which satisfies the asserted bounds. $\square$



Like all group rings, $R$ is equipped with the anti-involution $\iota$ that sends $\sum_{\gamma} c_{\gamma} \gamma$ to $\sum_{\gamma} c_{\gamma} \gamma^{-1}$.

**Proposition 3.11**. Define linear functionals $\phi_{ \pm}: R / \mathcal{I}_{ \pm} \rightarrow \mathbb{C}$ on the basis vectors from Proposition 3.9 by setting

$$
\phi_{ \pm}(I)=0, \quad \phi_{ \pm}(T)=1, \quad \text { and } \quad \phi_{ \pm}(T S)=0 .
$$

Then

$$
\widetilde{\mathcal{I}}_{ \pm}=\left\{r \in R: \phi_{ \pm}\left(r^{\prime} \cdot \iota(r)\right)=0 \text { for all } r^{\prime} \in R\right\},
$$

and $I, S, T$ are a basis of $R / \widetilde{\mathcal{I}}_{ \pm}$. The motivation for the maps $\phi_{ \pm}$is that they describe the residues in part (3) of Theorem 4.3, and therefore they play a key role in the contour shifts in Section 5.

> [!proof]- Proof
> Let $\varepsilon= \pm 1$, let $r_{1}=T-2 I+T^{-1}-2 \varepsilon S$ and $r_{2}=I-\varepsilon S T S=$ $I-\varepsilon T^{-1} S T^{-1}$ be the generators of $\widetilde{\mathcal{I}}_{\varepsilon}$ from its definition (3.15), and let
>
> $$
> J_{\varepsilon}=\left\{r \in R: \phi_{\varepsilon}\left(r^{\prime} \cdot \iota(r)\right)=0 \text { for all } r^{\prime} \in R\right\},
> $$
>
> which we will show equals $\widetilde{\mathcal{I}}_{\varepsilon}$. To prove that $\widetilde{\mathcal{I}}_{\varepsilon} \subseteq J_{\varepsilon}$, note first that $J_{\varepsilon}$ is a right ideal. It will therefore suffice to show that $\phi_{\varepsilon}$ annihilates $\iota\left(r_{i}\right), T \iota\left(r_{i}\right)$, and $T S \iota\left(r_{i}\right)$ for $i=1,2$, because $I, T$, and $T S$ span $R / \mathcal{I}_{\varepsilon}$ by part (2) of Proposition 3.9. We check in succession that
>
> $$
> \begin{aligned}
> \phi_{\varepsilon}(S) & =-\varepsilon \phi_{\varepsilon}(I)=0, \\
> \phi_{\varepsilon}(S T) & =-\varepsilon \phi_{\varepsilon}(T)=-\varepsilon, \\
> \phi_{\varepsilon}\left(T^{2}\right) & =\phi_{\varepsilon}(2 T-I)=2 \phi_{\varepsilon}(T)=2, \\
> \phi_{\varepsilon}\left(T^{-1}\right) & =\phi_{\varepsilon}(2 I-T)=-\phi_{\varepsilon}(T)=-1, \\
> \phi_{\varepsilon}\left(T^{-1} S\right) & =\phi_{\varepsilon}((2 I-T) S)=0, \\
> \phi_{\varepsilon}(T S T) & =\phi_{\varepsilon}\left(S T^{-1} S\right)=-\varepsilon \phi_{\varepsilon}\left(T^{-1} S\right)=0, \\
> \phi_{\varepsilon}\left(S T^{-1}\right) & =-\varepsilon \phi_{\varepsilon}\left(T^{-1}\right)=\varepsilon, \\
> \phi_{\varepsilon}\left(T^{-1} S T^{-1}\right) & =\phi_{\varepsilon}(S T S)=-\varepsilon \phi_{\varepsilon}(T S)=0, \\
> \phi_{\varepsilon}\left(T S T^{-1}\right) & =\phi_{\varepsilon}\left(\left(2 I-T^{-1}\right) S T^{-1}\right)=2 \varepsilon, \quad \text { and } \\
> \phi_{\varepsilon}\left(T^{2} S T\right) & =\phi_{\varepsilon}((2 T-I) S T)=\varepsilon .
> \end{aligned}
> $$
>
> It is then straightforward to verify by direct calculation than $\phi_{\varepsilon}$ evaluates to zero on $\iota\left(r_{i}\right), T \iota\left(r_{i}\right)$, and $T S \iota\left(r_{i}\right)$, because $\iota\left(r_{1}\right)=r_{1}$ and $\iota\left(r_{2}\right)=I-\varepsilon S T^{-1} S=$ $I-\varepsilon T S T$. Thus, $\widetilde{\mathcal{I}}_{\varepsilon} \subseteq J_{\varepsilon}$.
>
> To complete the proof, we will show that $\operatorname{dim}\left(R / \widetilde{\mathcal{I}}_{\varepsilon}\right) \leq \operatorname{dim}\left(R / J_{\varepsilon}\right)$. We first note that the map $\psi: R \rightarrow \operatorname{Hom}_{\mathbb{C}}\left(R / \mathcal{I}_{\varepsilon}, \mathbb{C}\right)$ taking $r$ to $r^{\prime} \mapsto \phi_{\varepsilon}\left(r^{\prime} \cdot \iota(r)\right)$ has kernel $J_{\varepsilon}$ by definition and is surjective, because the linear functionals $\psi(I)$, $\psi(S)$, and $\psi(T)$ satisfy
>
> $$
> \begin{array}{lll}
> \psi(I)(I)=0, & \psi(I)(T)=1, & \psi(I)(T S)=0, \\
> \psi(S)(I)=0, & \psi(S)(T)=0, & \psi(S)(T S)=1, \\
> \psi(T)(I)=-1, & \psi(T)(T)=0, & \psi(T)(T S)=2 \varepsilon
> \end{array}
> $$
>
> and hence span the three-dimensional space of linear functionals. Therefore $R / J_{\varepsilon}$ is a three-dimensional vector space, and it suffices to show that $I, S$, and $T \operatorname{span} R / \widetilde{\mathcal{I}}_{\varepsilon}$.
>
> To prove that $I, S$, and $T$ span $R / \widetilde{\mathcal{I}}_{\varepsilon}$, we begin by reducing $S T, S T^{-1}$, $T S, T^{-1}$, and $T^{2}$ to linear combinations of $I, S$, and $T$ modulo $\widetilde{\mathcal{I}}_{\varepsilon}$ via
>
> $$
> \begin{aligned}
> S T & =\varepsilon S-\varepsilon r_{2} S \\
> & \equiv \varepsilon S \quad\left(\bmod \widetilde{\mathcal{I}}_{\varepsilon}\right), \\
> S T^{-1} & =\varepsilon S+r_{2} S T^{-1} \\
> & \equiv \varepsilon S \quad\left(\bmod \widetilde{\mathcal{I}}_{\varepsilon}\right), \\
> T S & =2 \varepsilon I+2 S-T^{-1} S+r_{1} S \\
> & \equiv 2 \varepsilon I+2 S-T^{-1} S \quad\left(\bmod \widetilde{\mathcal{I}}_{\varepsilon}\right) \\
> & =2 \varepsilon I+2 S-\varepsilon T+\varepsilon r_{2} T \\
> & \equiv 2 \varepsilon I+2 S-\varepsilon T \quad\left(\bmod \widetilde{\mathcal{I}}_{\varepsilon}\right), \\
> T^{-1} & =\varepsilon T S-\varepsilon r_{2} T S \\
> & \equiv \varepsilon T S \equiv 2 I+2 \varepsilon S-T \quad\left(\bmod \widetilde{\mathcal{I}}_{\varepsilon}\right), \quad \text { and } \\
> T^{2} & =2 T-I+2 \varepsilon S T+r_{1} T \\
> & \equiv 2 T-I+2 \varepsilon S T \quad\left(\bmod \widetilde{\mathcal{I}}_{\varepsilon}\right) \\
> & \equiv 2 T-I+2 S \quad\left(\bmod \widetilde{\mathcal{I}}_{\varepsilon}\right) .
> \end{aligned}
> $$
>
> Using these relations, we can reduce any $\gamma \in \bar{\Gamma}$ (and therefore any $r \in R$ ) to a linear combination of $I, S$, and $T$ modulo $\widetilde{\mathcal{I}}_{\varepsilon}$, by starting from the left of the reduced word representing $\gamma$. $\square$



## 4. Solutions of functional equations and modular form kernels

### 4.1. The action of $R$ on holomorphic functions and integral kernels

We begin by recalling a commonly used class of functions on the upper half-plane $\mathbb{H}$, which appears in the literature dating at least as far back as 1974 in work of Knopp \[31\]: those satisfying a bound of the form

$$
|F(\tau)| \leq \alpha\left(\operatorname{Im}(\tau)^{-\beta}+|\tau|^{\gamma}\right)
$$

for some $\alpha, \beta, \gamma \geq 0$. Such a bound has already appeared in part (3) of Theorem 3.1, and it is satisfied by any power series in $e^{\pi i \tau}$ whose coefficients grow more slowly than some polynomial (e.g., the classical modular forms $E_{k}$ and theta functions from Section 2.1). Conversely, the boundedness condition in the definition of modular form is automatic for functions satisfying (4.1).

Recall also that a function $F$ has moderate growth on the symmetric space $\mathbb{H}$ if

$$
|F(g \cdot i)| \leq C\|g\|^{N}
$$

for some $C, N \geq 0$, where $g \cdot i=\frac{a i+b}{c i+d}$ denotes the action of $g=\left(\begin{array}{cc}a & b \\ c & d\end{array}\right) \in \operatorname{SL}_{2}(\mathbb{R})$ on $i \in \mathbb{H}$ (with $i^{2}=-1$ ) and $\|\cdot\|$ is some fixed matrix norm on $\operatorname{SL}_{2}(\mathbb{R})$, such as the Frobenius norm. This notion is independent of the choice of matrix norm.

In fact, moderate growth is equivalent to (4.1). First, note that the notion of moderate growth does not depend on the choice of $g$ : if $g \cdot i=g^{\prime} \cdot i$ with $g, g^{\prime} \in \operatorname{SL}_{2}(\mathbb{R})$, then $g^{-1} g^{\prime} \in \operatorname{SO}_{2}(\mathbb{R})$ and hence $\|g\|_{\text {Frob }}=\left\|g^{\prime}\right\|_{\text {Frob }}$. Now to see the equivalence between the two bounds, write $\tau=x+i y$ and let $g_{\tau}=y^{-1 / 2}\left(\begin{array}{cc}y & x \\ 0 & 1\end{array}\right)$. Then $g_{\tau} \cdot i=\tau$ and

$$
\begin{aligned}
\left\|g_{\tau}\right\|_{\text {Frob }}^{2} & =y^{-1}+y^{-1}\left(x^{2}+y^{2}\right) \\
& \leq y^{-1}+\left(y^{-2}+\left(x^{2}+y^{2}\right)^{2}\right) / 2 \\
& =O\left(y^{-2}+\left(x^{2}+y^{2}\right)^{2}\right) .
\end{aligned}
$$

Thus, moderate growth implies (4.1). For the other direction, we must bound $y^{-1}$ and $x^{2}+y^{2}$ by polynomials in $\left\|g_{\tau}\right\|_{\text {Frob }}^{2}$. To do so, we note that

$$
y^{-1} \leq \frac{1+x^{2}+y^{2}}{y}=\left\|g_{\tau}\right\|_{\text {Frob }}^{2} \quad \text { and } \quad y^{2} \leq\left(\frac{1+x^{2}+y^{2}}{y}\right)^{2}=\left\|g_{\tau}\right\|_{\text {Frob }}^{4},
$$

and hence

$$
x^{2}+y^{2}=y \frac{x^{2}+y^{2}}{y} \leq \frac{1}{2}\left(y^{2}+\frac{\left(x^{2}+y^{2}\right)^{2}}{y^{2}}\right) \leq\left\|g_{\tau}\right\|_{\text {Frob }}^{4},
$$

as desired. When $\mathcal{S}$ is a subset of $\mathbb{H}$, we accordingly use the term moderate growth on $\mathcal{S}$ to describe functions satisfying the bound (4.1) for $\tau \in \mathcal{S}$. Following Knopp’s notation, let

$$
\mathcal{P}=\{F: \mathbb{H} \rightarrow \mathbb{C}: F \text { is holomorphic and satisfies (4.1) for all } \tau \in \mathbb{H}\}
$$

denote the space of holomorphic functions having moderate growth on the full upper half-plane. In terms of the unit disk model of the hyperbolic plane, $\mathcal{P}$ corresponds to holomorphic functions on $\{z \in \mathbb{C}:|z|<1\}$ that are bounded in absolute value by $C(1-|z|)^{-N}$ for some constants $C, N \geq 0$.

**Lemma 4.1**. Let $F$ be a holomorphic function on $\mathbb{H}$, and $\mathcal{S} \subseteq \mathbb{H}$. If

$$
|F(g \cdot i)| \leq C\|g\|_{\mathrm{Frob}}^{N}
$$

for all $g \in \operatorname{SL}_{2}(\mathbb{R})$ such that $g \cdot i \in \mathcal{S}$, then

$$
\left|\left(\left.F\right|_{k} \gamma\right)(g \cdot i)\right| \leq C\|\gamma\|_{\text {Frob }}^{N+|k|}\|g\|_{\text {Frob }}^{N+2|k|}
$$

for all $\gamma, g \in \operatorname{SL}_{2}(\mathbb{R})$ such that $g \cdot i \in \gamma^{-1} \mathcal{S}$. In particular, $\mathcal{P}$ is preserved by the slash operation (2.1). It is consequently a representation space for $\mathrm{SL}_{2}(\mathbb{Z})$, and for $\mathrm{PSL}_{2}(\mathbb{Z})$ and thus $R=\mathbb{C}\left[\mathrm{PSL}_{2}(\mathbb{Z})\right]$ when $k$ is even (so that $\pm \gamma$ act the same for $\gamma \in \mathrm{SL}_{2}(\mathbb{Z})$; see \[8, Section 1.1.6\]).

> [!proof]- Proof
> The factor of automorphy $j(g, z)=c z+d$ for a matrix $g=\left(\begin{array}{cc}a & b \\ c & d\end{array}\right) \in$ $\mathrm{SL}_{2}(\mathbb{R})$ and point $z \in \mathbb{H}$ satisfies the bounds $\|g\|_{\text {Frob }}^{-1} \leq|j(g, i)| \leq\|g\|_{\text {Frob }}$. The upper bound is trivial, while the lower bound follows from $\|g\|_{\text {Frob }}^{2}>a^{2}+b^{2} \geq$ $\left(c^{2}+d^{2}\right)^{-1}$, where the last inequality $\left(a^{2}+b^{2}\right)\left(c^{2}+d^{2}\right) \geq 1=(a d-b c)^{2}$ is itself a consequence of the Cauchy-Schwarz inequality. Note that the same inequality also shows that $\|g\|_{\text {Frob }} \geq \sqrt{2}$. Let $g_{\tau}$ be some element of $\operatorname{SL}_{2}(\mathbb{R})$ for which $g_{\tau} \cdot i=\tau$. The identity $j\left(g_{1} g_{2}, z\right)=j\left(g_{1}, g_{2} z\right) j\left(g_{2}, z\right)$ shows that $j(\gamma, \tau)=j\left(\gamma g_{\tau}, i\right) / j\left(g_{\tau}, i\right)$, and thus
>
> $$
> |j(\gamma, \tau)|,|j(\gamma, \tau)|^{-1} \leq\left\|g_{\tau}\right\|_{\text {Frob }}\left\|\gamma g_{\tau}\right\|_{\text {Frob }} \leq\|\gamma\|_{\text {Frob }}\left\|g_{\tau}\right\|_{\text {Frob }}^{2}
> $$
>
> for all $\gamma \in \mathrm{SL}_{2}(\mathbb{R})$ and $\tau \in \mathbb{H}$. Now the desired bound follows from the definition
>
> $$
> \left(\left.F\right|_{k} \gamma\right)(z)=j(\gamma, z)^{-k} F(\gamma \cdot z)
> $$
>
> of the slash operation. $\square$



We now algebraically reformulate the system (3.11) in terms of this action on $\mathcal{P}$. For simplicity we assume $d$ is a multiple of 4, so that $\operatorname{PSL}_{2}(\mathbb{Z})$ can act with weight $d / 2$. Then if we let $\widetilde{F}=\left.i^{-d / 2}\left(e^{\pi i \tau|x|^{2}}-F\right)\right|_{d / 2} ^{\tau} S$, system (3.11) becomes

$$
\left.F\right|_{d / 2} ^{\tau}(T-I)^{2}=0 \quad \text { and }\left.\quad F\right|_{d / 2} ^{\tau} S(T-I)^{2}=\left.e^{\pi i \tau|x|^{2}}\right|_{d / 2} ^{\tau} S(T-I)^{2} .
$$

Since $\mathcal{I}=(T-I)^{2} \cdot R+S(T-I)^{2} \cdot R$, these equations govern the slash operator action of $\mathcal{I}$ on $F$ in the $\tau$ variable. After we solve for $F$ in this section, bounds on $F$ (e.g., to show membership in $\mathcal{P}$ ) will be shown in Section 5. Let

$$
\mathcal{D}=\left\{z \in \mathbb{H}: \operatorname{Re}(z) \in(-1,1),\left|z-\frac{1}{2}\right|>\frac{1}{2},\left|z+\frac{1}{2}\right|>\frac{1}{2}\right\}
$$

and

$$
\mathcal{F}=\{z \in \mathbb{H}: \operatorname{Re}(z) \in(0,1),|z|>1,|z-1|>1\}
$$

be the fundamental domains for $\Gamma(2)$ and $\operatorname{SL}_{2}(\mathbb{Z})$, respectively, which are shown in Figure 4.1 and satisfy

$$
\overline{\mathcal{D}}=\overline{\mathcal{F} \cup T^{-1} \mathcal{F} \cup S T S \mathcal{F} \cup S \mathcal{F} \cup S T^{-1} \mathcal{F} \cup T S \mathcal{F}} .
$$

The following proposition shows that functions with symmetry properties generalizing (4.5) are determined by their behavior on the closure $\overline{\mathcal{D}}$ of $\mathcal{D}$ in $\mathbb{H}$.

![Figure 1](<https://cdn.mathpix.com/cropped/09e838ae-4a79-406d-bc21-4d249ad811be-046.jpg?height=838&width=1193&top_left_y=413&top_left_x=461>)

Figure 4.1. The fundamental domain $\mathcal{D}$ for $\Gamma(2)$ defined in (4.6) is shaded, with the fundamental domain $\mathcal{F}$ for $\operatorname{SL}_{2}(\mathbb{Z})$ defined in (4.7) shaded darker (note that $\mathcal{F} \subseteq \mathcal{D}$ ). The six marked points in the interior of $\mathcal{D}$ are the images of a point $\tau \in \mathcal{F}$.

**Proposition 4.2**. Let $k$ be an even integer, and let $h_{1}, h_{2}: \mathbb{H} \rightarrow \mathbb{C}$ be continuous functions. Then the following hold:

- (1)  (Analytic continuation) Suppose $h_{1}$ and $h_{2}$ are holomorphic. Let $\mathcal{O} \subseteq \mathbb{H}$ denote an open neighborhood of $\overline{\mathcal{D}}$, and let $f: \mathcal{O} \rightarrow \mathbb{C}$ be a holomorphic function satisfying the transformation laws

$$
\left.f\right|_{k}(T-I)^{2}=h_{1} \quad \text { and }\left.\quad f\right|_{k} S(T-I)^{2}=h_{2}
$$

whenever both sides are defined (that is, on $\mathcal{O} \cap T^{-1} \mathcal{O} \cap T^{-2} \mathcal{O}$ for the first equation, and on $S \mathcal{O} \cap T^{-1} S \mathcal{O} \cap T^{-2} S \mathcal{O}$ for the second equation). Then $f$ extends to a holomorphic function on $\mathbb{H}$ satisfying (4.9).

- (2)  (Propagation of the moderate growth bound) Suppose $f: \mathbb{H} \rightarrow \mathbb{C}$ is a continuous function that satisfies the transformation laws (4.9) on $\mathbb{H}$ and grows moderately on $\mathcal{D}$; i.e., there exist nonnegative constants $C_{f}$ and $N_{f}$ such that

$$
|f(g \cdot i)| \leq C_{f}\|g\|_{\text {Frob }}^{N_{f}}
$$

for $g \cdot i \in \mathcal{D}$ (see (4.2)). Suppose also that $h_{1}$ and $h_{2}$ have moderate growth, and let $C_{h_{1}}, C_{h_{2}}, N_{h_{1}}$, and $N_{h_{2}}$ be nonnegative constants such that

$$
\left|h_{1}(g \cdot i)\right| \leq C_{h_{1}}\|g\|_{\text {Frob }}^{N_{h_{1}}} \quad \text { and } \quad\left|h_{2}(g \cdot i)\right| \leq C_{h_{2}}\|g\|_{\text {Frob }}^{N_{h_{2}}}
$$

for $g \in \operatorname{SL}_{2}(\mathbb{R})$. Then $f$ has the following moderate growth bound on all of $\mathbb{H}$ : for some constants $C, N \geq 0$ depending only on $N_{f}, N_{h_{1}}, N_{h_{2}}$, and $k$,

$$
|f(g \cdot i)| \leq C\left(C_{f}+C_{h_{1}}+C_{h_{2}}\right)\|g\|_{\text {Frob }}^{N}
$$

for $g \in \operatorname{SL}_{2}(\mathbb{R})$. In particular, if $f, h_{1}$, and $h_{2}$ are all holomorphic, then $f \in \mathcal{P}$.

The fact that the bound (4.12) depends linearly on $C_{f}, C_{h_{1}}$, and $C_{h_{2}}$ will be used to obtain uniform moderate growth bounds in Section 5.

> [!proof]- Proof
> For expositional reasons we begin with the proof of part (2). When we refer to a "constant" in this proof, we mean that it can depend only on $N_{f}, N_{h_{1}}, N_{h_{2}}$, and $k$, and not on $C_{f}, C_{h_{1}}$, or $C_{h_{2}}$. By increasing the exponents if necessary, we may assume $N_{h_{1}}=N_{h_{2}}=N_{f}$. Since $f$ is continuous the moderate growth bound (4.10) holds over the closure $\overline{\mathcal{D}}$. Recall the matrices $M_{i} \in \operatorname{SL}_{2}(\mathbb{Z})$ from (3.16):
>
> $$
> \left(M_{1}, M_{2}, M_{3}, M_{4}, M_{5}, M_{6}\right)=(I, T, T S, S, S T, S T S) .
> $$
>
> It follows from the assumptions and (4.8) that (4.10) holds on $M_{1} \mathcal{F}=\mathcal{F}$, $M_{3} \mathcal{F}=T S \mathcal{F}, M_{4} \mathcal{F}=S \mathcal{F}$, and $M_{6} \mathcal{F}=S T S \mathcal{F}$ (i.e., whenever $g \cdot i$ is in these sets). Our first step is to check such an inequality on $M_{2} \mathcal{F}=T \mathcal{F}$ and $M_{5} \mathcal{F}=S T \mathcal{F}$.
>
> We can analyze the growth of $f$ on $T \mathcal{F}$ as follows, using $f$ ’s moderate growth on $\mathcal{F} \cup T^{-1} \mathcal{F} \subseteq \mathcal{D}$ and the functional equations (4.9). By Lemma 4.1, the moderate growth of $f$ on $T^{-1} \mathcal{F}$ implies that $\left.f\right|_{k} T^{-1}$ has moderate growth on $\mathcal{F}$, with suitably adjusted constants as in the lemma, and the moderate growth of $h_{1}$ from (4.11) implies that $\left.h_{1}\right|_{k} T^{-1}$ also has moderate growth. Now we write $\left.f\right|_{k} T=\left.f\right|_{k}\left(2 I-T^{-1}\right)+\left.h_{1}\right|_{k} T^{-1}$ by (4.9), to deduce that $\left.f\right|_{k} T$ has moderate growth on $\mathcal{F}$; hence $f$ has moderate growth on $T \mathcal{F}$ by Lemma 4.1 again. Written out more explicitly, $|f(g \cdot i)| \leq\left(c_{1} C_{f}+c_{2} C_{h_{1}}\right)\|g\|_{\text {Frob }}^{N_{f}+4|k|}$ on $M_{2} \mathcal{F}=T \mathcal{F}$, for some constants $c_{1}, c_{2}>0$. Likewise, the moderate growth on $S \mathcal{F}$ and $S T^{-1} \mathcal{F}$ implies a bound of the form $|f(g \cdot i)| \leq\left(c_{1}^{\prime} C_{f}+c_{2}^{\prime} C_{h_{2}}\right)\|g\|_{\text {Frob }}^{N_{f}+4|k|}$ on $M_{5} \mathcal{F}=\left(S T^{2}\right) T^{-1} \mathcal{F}=S T \mathcal{F}$, for some constants $c_{1}^{\prime}, c_{2}^{\prime}>0$. Thus, by Lemma 4.1, there exist constants $C_{1}, N_{1} \geq 0$ such that
>
> $$
> \left|\left(\left.f\right|_{k} M_{j}\right)(g \cdot i)\right| \leq C_{1}\left(C_{f}+C_{h_{1}}+C_{h_{2}}\right)\|g\|_{\text {Frob }}^{N_{1}}
> $$
>
> for $g \cdot i \in \overline{\mathcal{F}}$ and each $j \leq 6$. For $\tau \in \mathbb{H}$ choose $\gamma=\left(\begin{array}{cc}a & b \\ c & d\end{array}\right) \in \operatorname{SL}_{2}(\mathbb{Z})$ such that $w:=\gamma^{-1} \cdot \tau \in \overline{\mathcal{F}}$. Consider (3.19) with $r=\gamma$, so that $\gamma=I \cdot \gamma$ is the first entry of $\sigma(\gamma) \vec{M}+(T-I)^{2}$. $\vec{N}_{1}(\gamma)+S(T-I)^{2} \cdot \vec{N}_{2}(\gamma)$. We next bound $\left(\left.f\right|_{k} \gamma\right)(w)$ by expanding it according to this last decomposition. Write the matrix entries of $\sigma(\gamma)$ as $\sigma(\gamma)_{i j}$, and the first vector entries of $\vec{N}_{1}(\gamma)$ and $\vec{N}_{2}(\gamma)$ as $\sum_{\delta \in \operatorname{PSL}_{2}(\mathbb{Z})} n_{\delta} \delta$ and $\sum_{\delta \in \operatorname{PSL}_{2}(\mathbb{Z})} n_{\delta}^{\prime} \delta$, respectively (bounds on these quantities are given in Lemmas 3.3 and 3.10). Let $g_{\tau}$ and $g_{w}=\gamma^{-1} g_{\tau}$ be matrices in $\operatorname{SL}_{2}(\mathbb{R})$ which map $i$ to $\tau$ and $w$, respectively. Then
>
> $$
> \begin{aligned}
> (c w+d)^{-k} f(\tau)= & \left(\left.f\right|_{k} \gamma\right)\left(g_{w} \cdot i\right) \\
> = & \sum_{j \leq 6} \sigma(\gamma)_{1 j}\left(\left.f\right|_{k} M_{j}\right)\left(g_{w} \cdot i\right) \\
> & +\sum_{\delta \in \mathrm{PSL}_{2}(\mathbb{Z})}\left(n_{\delta}\left(\left.h_{1}\right|_{k} \delta\right)\left(g_{w} \cdot i\right)+n_{\delta}^{\prime}\left(\left.h_{2}\right|_{k} \delta\right)\left(g_{w} \cdot i\right)\right) .
> \end{aligned}
> $$
>
> Invoking (4.10) and (4.11), along with Lemma 4.1 and (4.13), yields the bound
>
> $$
> \begin{aligned}
> \left|(c w+d)^{-k} f(\tau)\right| \leq C_{2}\left(C_{f}+C_{h_{1}}+C_{h_{2}}\right) & \left(\sum_{j \leq 6}\left|\sigma(\gamma)_{1 j}\right|\left\|g_{w}\right\|_{\text {Frob }}^{N_{2}}\right. \\
> & \left.+\sum_{\delta}\left(\left|n_{\delta}\right|+\left|n_{\delta}^{\prime}\right|\right)\|\delta\|_{\text {Frob }}^{N_{2}}\left\|g_{w}\right\|_{\text {Frob }}^{N_{2}}\right)
> \end{aligned}
> $$
>
> for some constants $C_{2}, N_{2} \geq 0$. The estimates from Lemmas 3.3 and 3.10 show that the sums are at most $C_{3}\|\gamma\|_{\text {Frob }}^{N_{3}}\left\|g_{w}\right\|_{\text {Frob }}^{N_{3}}$ for some constants $C_{3}, N_{3} \geq 0$. The factor of automorphy $c w+d=j(\gamma, w)$ has a bound of the same form in (4.4), and thus
>
> $$
> |f(\tau)| \leq C_{4}\left(C_{f}+C_{h_{1}}+C_{h_{2}}\right)\|\gamma\|_{\text {Frob }}^{N_{4}}\left\|g_{w}\right\|_{\text {Frob }}^{N_{4}}
> $$
>
> for some constants $C_{4}, N_{4} \geq 0$. We now claim that for $z$ in the standard "keyhole" fundamental domain $\left\{z \in \mathbb{H}:|z| \geq 1,-\frac{1}{2} \leq \operatorname{Re}(z) \leq \frac{1}{2}\right\}$,
>
> $$
> \left\|g_{z}\right\|_{\text {Frob }} \leq\left\|\delta g_{z}\right\|_{\text {Frob }}
> $$
>
> for all $\delta \in \mathrm{SL}_{2}(\mathbb{Z})$, where $g_{z}$ is some matrix in $\mathrm{SL}_{2}(\mathbb{R})$ with $g_{z} \cdot i=z$ (this defines $g_{z}$ uniquely up to right multiplication by an element of $\mathrm{SO}_{2}(\mathbb{R})$, so the quantities on both sides of inequality are independent of such a choice). Indeed, writing $z=x+i y$ and $\delta=\left(\begin{array}{cc}p & q \\ r & s\end{array}\right)$, we may take $g_{z}=y^{-1 / 2}\left(\begin{array}{cc}y & x \\ 0 & 1\end{array}\right)$, compute the norms squared, and reduce the claim to showing that
>
> $$
> \left(x^{2}+y^{2}-1\right)\left(p^{2}+r^{2}-1\right)+p^{2}+q^{2}+r^{2}+s^{2}+2 x(p q+r s)-2 \geq 0
> $$
>
> for all $\delta \in \mathrm{SL}_{2}(\mathbb{Z})$. Using the defining inequalities on $z$, the expression on the left is at least $p^{2}-|p q|+q^{2}+r^{2}-|r s|+s^{2}-2$, which is nonnegative because the rows of $\delta$ are nonzero and the integral quadratic form $m^{2}-m n+n^{2}$ takes positive integer values on integer pairs $(m, n) \neq(0,0)$.
>
> Half of the fundamental domain $\mathcal{F}$ lies in the keyhole fundamental domain, while the other half lies in its translate by $T$. Therefore (4.15) and the submultiplicativity of the Frobenius norm imply that there exists a positive constant $C^{\prime \prime}$ such that
>
> $$
> \left\|g_{w}\right\|_{\text {Frob }} \leq C^{\prime \prime}\left\|\delta g_{w}\right\|_{\text {Frob }}
> $$
>
> for all $\delta \in \mathrm{SL}_{2}(\mathbb{Z})$. (Specifically, if $w$ is not in the keyhole fundamental domain, then $g_{w}=T g_{z}$ with $z$ in it. In that case $\left\|\delta g_{w}\right\|_{\text {Frob }}=\left\|\delta T g_{z}\right\|_{\text {Frob }} \geq\left\|g_{z}\right\|_{\text {Frob }} \geq$ $\|T\|_{\text {Frob }}^{-1}\left\|g_{w}\right\|_{\text {Frob }}$, so we can take $C^{\prime \prime}=\|T\|_{\text {Frob }}=\sqrt{3}$.) Now we can use the inequality
>
> $$
> \|\gamma\|_{\text {Frob }} \leq\left\|g_{\tau}\right\|_{\text {Frob }}\left\|g_{w}^{-1}\right\|_{\text {Frob }}=\left\|g_{\tau}\right\|_{\text {Frob }}\left\|g_{w}\right\|_{\text {Frob }} \leq C^{\prime \prime}\left\|g_{\tau}\right\|_{\text {Frob }}^{2}
> $$
>
> (the second step using the fact $\left\|g_{w}\right\|_{\text {Frob }}=\left\|g_{w}^{-1}\right\|_{\text {Frob }}$ for $g_{w} \in \operatorname{SL}_{2}(\mathbb{R})$ ) to deduce that
>
> $$
> \begin{aligned}
> |f(\tau)| & \leq C_{4}\left(C_{f}+C_{h_{1}}+C_{h_{2}}\right)\|\gamma\|_{\text {Frob }}^{N_{4}}\left\|g_{w}\right\|_{\text {Frob }}^{N_{4}} \\
> & \leq C_{4}\left(C_{f}+C_{h_{1}}+C_{h_{2}}\right)\left(C^{\prime \prime}\right)^{N_{4}}\left\|g_{\tau}\right\|_{\text {Frob }}^{3 N_{4}},
> \end{aligned}
> $$
>
> which completes the proof of part (2). We now turn to the proof of part (1), which shares similar ingredients but instead works with a different basis for $R / \mathcal{I}$, namely the entries of the column vector
>
> $$
> \vec{M}^{\prime}=\left(M_{1}^{\prime}, M_{2}^{\prime}, M_{3}^{\prime}, M_{4}^{\prime}, M_{5}^{\prime}, M_{6}^{\prime}\right)=\left(I, T^{-1}, S T S, S, S T^{-1}, T S\right)
> $$
>
> coming from (4.8) (i.e., specifying the translates of $\mathcal{F}$ that tile $\mathcal{D}$ ). Checking that $\overrightarrow{M^{\prime}}$ consists of a basis amounts to observing that $T^{-1} \equiv 2 I-T(\bmod \mathcal{I})$ and $S T^{-1} \equiv 2 S-S T(\bmod \mathcal{I})$.
>
> As was the case in (3.19), there exist a representation $\sigma^{\prime}: \operatorname{PSL}_{2}(\mathbb{Z}) \rightarrow$ $\operatorname{GL}_{6}(\mathbb{Z})$ and maps $\vec{N}_{i}^{\prime}: \operatorname{PSL}_{2}(\mathbb{Z}) \rightarrow R^{6}$ such that
>
> $$
> \vec{M}^{\prime} \cdot \gamma=\sigma^{\prime}(\gamma) \vec{M}^{\prime}+(T-I)^{2} \cdot \vec{N}_{1}^{\prime}(\gamma)+S(T-I)^{2} \cdot \vec{N}_{2}^{\prime}(\gamma)
> $$
>
> for all $\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})$, and such that these maps satisfy the analogous cocycle relation to (3.20). In particular, $\vec{M}^{\prime}$ is an integral change of basis from $\vec{M}$ modulo $\mathcal{I}^{6}$, and thus $\sigma^{\prime}$ is the corresponding conjugate of $\sigma$.
>
> By shrinking $\mathcal{O}$ if necessary, we assume that its only $\Gamma(2)$-translates which intersect it are $T^{2} \mathcal{O}, T^{-2} \mathcal{O}, S T^{2} S \mathcal{O}$, and $S T^{-2} S \mathcal{O}$ (coming from the boundaries of $\mathcal{D}$ ). There exists an open neighborhood $\mathcal{O}_{\mathcal{F}}$ of $\overline{\mathcal{F}}$ such that $\bigcup_{j \leq 6} M_{j}^{\prime} \mathcal{O}_{\mathcal{F}} \subseteq \mathcal{O}$; in particular, $\left.f\right|_{k} M_{j}^{\prime}$ is defined on $\mathcal{O}_{\mathcal{F}}$ for each $j \leq 6$. By shrinking $\mathcal{O}_{\mathcal{F}}$ if necessary, we may assume that $\gamma \mathcal{O}_{\mathcal{F}}$ intersects $\mathcal{O}_{\mathcal{F}}$ with $\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})$ only when $\gamma \overline{\mathcal{F}}$ and $\overline{\mathcal{F}}$ share a boundary point. Accordingly, let
>
> $$
> \begin{aligned}
> \Omega & =\left\{\omega \in \operatorname{PSL}_{2}(\mathbb{Z}): \omega \mathcal{O}_{\mathcal{F}} \cap \mathcal{O}_{\mathcal{F}} \neq \emptyset\right\} \\
> & =\left\{S, T, T^{-1}, S T^{-1}, T S, T S T^{-1}\right\} .
> \end{aligned}
> $$
>
> Consider a pair $\tau, \tau^{\prime} \in \mathcal{O}_{\mathcal{F}}$ such that $\tau^{\prime}=\omega \tau$ for some $\omega \in \Omega$. We claim for each $i \leq 6$ that
>
> $$
> \begin{aligned}
> \left(\left.f\right|_{k} M_{i}^{\prime} \omega\right)(\tau)= & \sum_{j \leq 6} \sigma_{i j}^{\prime}(\omega)\left(\left.f\right|_{k} M_{j}^{\prime}\right)(\tau) \\
> & +\left(\left.h_{1}\right|_{k} N_{1 i}^{\prime}(\omega)\right)(\tau)+\left(\left.h_{2}\right|_{k} N_{2 i}^{\prime}(\omega)\right)(\tau),
> \end{aligned}
> $$
>
> where $\sigma_{i j}^{\prime}(\omega)$ denote the matrix entries of $\sigma^{\prime}(\omega)$, and $N_{1 i}^{\prime}(\omega)$ and $N_{2 i}^{\prime}(\omega)$ denote the vector entries of $\vec{N}_{1}^{\prime}(\omega)$ and $\vec{N}_{2}^{\prime}(\omega)$, respectively. This claim would follow immediately from (4.16) if we knew we could apply the functional equations (4.9), and so all we must do is to verify the hypotheses of (4.9), namely that $\gamma \tau \in \mathcal{O} \cap T^{-1} \mathcal{O} \cap T^{-2} \mathcal{O}$ for every term $\gamma$ that occurs in $N_{1 i}^{\prime}(\omega)$, and $\gamma \tau \in S \mathcal{O} \cap T^{-1} S \mathcal{O} \cap T^{-2} S \mathcal{O}$ for every term $\gamma$ in $N_{2 i}^{\prime}(\omega)$. To begin, we write (4.16) as
>
> $$
> M_{i}^{\prime} \omega-\sum_{j \leq 6} \sigma_{i j}^{\prime}(\omega) M_{j}^{\prime}=(T-I)^{2} N_{1 i}^{\prime}(\omega)+S(T-I)^{2} N_{2 i}^{\prime}(\omega) .
> $$
>
> Similarly to (3.17), it is straightforward to check for each possible choice of $i$ and $\omega$ that either $N_{1 i}^{\prime}(\omega)=N_{2 i}^{\prime}(\omega)=0$, in which case the hypotheses of (4.9) hold vacuously and (4.17) follows, or one of $N_{1 i}^{\prime}(\omega)$ and $N_{2 i}^{\prime}(\omega)$ is zero and the other is a group element $\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})$. In other words, the right side of (4.18) is of the form $(T-I)^{2} \gamma$ or $S(T-I)^{2} \gamma$ with $\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})$ whenever is it nonzero. Since $M_{i}^{\prime} \omega \tau=M_{i}^{\prime} \tau^{\prime} \in \mathcal{O}$ and $M_{j}^{\prime} \tau \in \mathcal{O}$ for all $i$ and $j$, all the terms on the left side of (4.18) map $\tau$ to points in $\mathcal{O}$; therefore $\tau$ is mapped to $\mathcal{O}$ by all of $T^{2} \gamma, T \gamma, \gamma$ or $S T^{2} \gamma, S T \gamma, S \gamma$ (depending on which form the right side has). This assertion is the hypothesis needed for (4.9) to apply at the point $\gamma \tau$, and (4.17) follows by applying the slash operator to $f$.
>
> Having shown (4.17), we now extend $f$ to arbitrary $w \in \mathbb{H}$ by imitating (4.14) (but with slightly different notation). Namely, we write $w$ as $\gamma \tau$ with $\tau \in \mathcal{O}_{\mathcal{F}}$ and $\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})$, and we define $f(w)$ by
>
> $$
> \begin{aligned}
> j(\gamma, \tau)^{-k} f(w) & =\left(\left.f\right|_{k} \gamma\right)(\tau) \\
> & =\sum_{j \leq 6} \sigma_{1 j}^{\prime}(\gamma)\left(\left.f\right|_{k} M_{j}^{\prime}\right)(\tau)+\left(\left.h_{1}\right|_{k} N_{11}^{\prime}(\gamma)\right)(\tau)+\left(\left.h_{2}\right|_{k} N_{21}^{\prime}(\gamma)\right)(\tau),
> \end{aligned}
> $$
>
> where as usual $j(\gamma, \tau)$ is the factor of automorphy from (2.2). That $f(w)$ is well defined follows from (4.17) and the cocycle relation for $\sigma^{\prime}, \vec{N}_{1}^{\prime}$, and $\vec{N}_{2}^{\prime}$ analogous to (3.20). Specifically, suppose that $w=\gamma \tau=\gamma^{\prime} \tau^{\prime}$, with $\tau, \tau^{\prime} \in \mathcal{O}_{\mathcal{F}}$ and $\gamma, \gamma^{\prime} \in \operatorname{PSL}_{2}(\mathbb{Z})$. Then $\tau^{\prime}=\omega \tau$ for some $\omega \in \Omega$, and hence $\gamma=\gamma^{\prime} \omega$. Starting with the definition of $j(\gamma, \tau)^{-k} f(w)$ given above, we expand the right side using $\sigma^{\prime}(\gamma)=\sigma^{\prime}\left(\gamma^{\prime}\right) \sigma^{\prime}(\omega)$ and the cocycle relations to obtain
>
> $$
> \begin{aligned}
> & \sum_{i \leq 6} \sigma_{1 i}^{\prime}\left(\gamma^{\prime}\right)\left(\sum_{j \leq 6} \sigma_{i j}^{\prime}(\omega)\left(\left.f\right|_{k} M_{j}^{\prime}\right)(\tau)+\left(\left.h_{1}\right|_{k} N_{1 i}^{\prime}(\omega)\right)(\tau)+\left(\left.h_{2}\right|_{k} N_{2 i}^{\prime}(\omega)\right)(\tau)\right) \\
> & +\left(\left.h_{1}\right|_{k} N_{11}^{\prime}\left(\gamma^{\prime}\right) \omega\right)(\tau)+\left(\left.h_{2}\right|_{k} N_{21}^{\prime}\left(\gamma^{\prime}\right) \omega\right)(\tau) .
> \end{aligned}
> $$
>
> Applying (4.17) to the expression in parentheses shows that $j(\gamma, \tau)^{-k} f(w)$ equals
>
> $$
> \sum_{i \leq 6} \sigma_{1 i}^{\prime}\left(\gamma^{\prime}\right)\left(\left.f\right|_{k} M_{i}^{\prime} \omega\right)(\tau)+\left(\left.h_{1}\right|_{k} N_{11}^{\prime}\left(\gamma^{\prime}\right) \omega\right)(\tau)+\left(\left.h_{2}\right|_{k} N_{21}^{\prime}\left(\gamma^{\prime}\right) \omega\right)(\tau),
> $$
>
> or equivalently
>
> $$
> j(\omega, \tau)^{-k}\left(\sum_{i} \sigma_{1 i}^{\prime}\left(\gamma^{\prime}\right)\left(\left.f\right|_{k} M_{i}^{\prime}\right)+\left(\left.h_{1}\right|_{k} N_{1 i}^{\prime}\left(\gamma^{\prime}\right)\right)+\left(\left.h_{2}\right|_{k} N_{2 i}^{\prime}\left(\gamma^{\prime}\right)\right)\right)(\omega \tau)
> $$
>
> by the definition of the slash operator $\left.\right|_{k} \omega$. Finally, using $\omega \tau=\tau^{\prime}$ and $j(\gamma, \tau)=$ $j\left(\gamma^{\prime}, \tau^{\prime}\right) j(\omega, \tau)$ yields
>
> $$
> j\left(\gamma^{\prime}, \tau^{\prime}\right)^{-k} f(w)=\sum_{i} \sigma_{1 i}^{\prime}\left(\gamma^{\prime}\right)\left(\left.f\right|_{k} M_{i}^{\prime}\right)\left(\tau^{\prime}\right)+\left(\left.h_{1}\right|_{k} N_{1 i}^{\prime}\left(\gamma^{\prime}\right)\right)\left(\tau^{\prime}\right)+\left(\left.h_{2}\right|_{k} N_{2 i}^{\prime}\left(\gamma^{\prime}\right)\right)\left(\tau^{\prime}\right),
> $$
>
> which is the definition of $f(w)$ as we would obtain by using $\tau^{\prime}$ and $\gamma^{\prime}$. Therefore $f(w)$ is well defined.
>
> We have now defined a holomorphic function on $\mathbb{H}$ agreeing with $f$ on the open neighborhood $\bigcup_{i \leq 6} M_{j}^{\prime} \mathcal{O}_{\mathcal{F}}$ of $\mathcal{D}$ (and thus also the original neighborhood $\mathcal{O}$ ). Since the holomorphic identity (4.9) holds for the original function, it must hold for the extension as well. $\square$



Equation (4.5) recasts the interpolation formula (1.4) from Theorem 1.7 in terms of properties of the function $F: \mathbb{H} \times \mathbb{R}^{d} \rightarrow \mathbb{R}$. To construct $F$, we make the Ansatz that $\left.\widetilde{F}\right|_{d / 2} ^{\tau} S$ can (essentially) be written as a Laplace transform, which is equivalent to a contour integral construction introduced by Viazovska in her work on sphere packing \[53\] and motivated by cycle integrals of modular forms appearing in \[19\]. Specifically, we will construct an integral kernel $\mathcal{K}$ on $\mathbb{H} \times \mathbb{H}$ such that

$$
F(\tau, x)=e^{\pi i \tau|x|^{2}}+4 \sin \left(\pi|x|^{2} / 2\right)^{2} \int_{0}^{\infty} \mathcal{K}(\tau, i t) e^{-\pi|x|^{2} t} d t
$$

at least for $|x|$ sufficiently large and $\tau$ inside the fundamental domain $\mathcal{F}$ for the action of $\mathrm{SL}_{2}(\mathbb{Z})$ on $\mathbb{H}$ defined in (4.7). Such a formula requires initially restricting $\tau$, because the kernel $\mathcal{K}(\tau, z)$ will have poles; see part (1) of Theorem 4.3. This is the reason we have taken the fundamental domain $\mathcal{F}$ to be different from the usual keyhole fundamental domain for $\mathrm{SL}_{2}(\mathbb{Z}) \backslash \mathbb{H}$, so that in particular $\mathcal{F}$ does not intersect the imaginary axis $z=i t$.

It is natural here to decompose the proposed kernel into eigenfunctions of $\left.\right|_{d / 2} ^{\tau} S$ as $\mathcal{K}=\frac{1}{2}\left(\mathcal{K}_{+}+\mathcal{K}_{-}\right)$using (3.12), where

$$
\mathcal{K}_{ \pm}(\tau, z):=\left.\mathcal{K}(\tau, z)\right|_{d / 2} ^{\tau}(I \mp S) .
$$

Note that $\mathcal{K}_{ \pm}$has eigenvalue $\mp 1$ under $\left.\right|_{d / 2} ^{\tau} S$, not ±1. However, the notation is consistent with our use of signs elsewhere, such as in part (2) of the next theorem. This labeling reflects the fact that $\mathcal{K}_{ \pm}$contributes to the decomposition of $F$ into eigenfunctions of the Fourier transform with eigenvalue ±1. In terms of the relationship $\widetilde{F}=\left.\left(e^{\pi i \tau|x|^{2}}-F\right)\right|_{d / 2} ^{\tau} S$ between $\widetilde{F}$ and $F$ when $d$ is a multiple of 8, the right side contains $-\left.F\right|_{d / 2} ^{\tau} S$, which introduces an extra minus sign.

The next result, which is proved in Section 4.4, shows the existence of a kernel $\mathcal{K}$ that will be used to construct the solution $F$ of the functional equations (4.5) via (4.19) and later extensions of this formula.

**Theorem 4.3**. For dimensions $d=8$ and 24 there exist unique meromorphic functions $\mathcal{K}=\mathcal{K}^{(d)}$ and $\mathcal{K}_{ \pm}=\mathcal{K}_{ \pm}^{(d)}$ for $d=8$ and 24 (related by (4.20)) on $\mathbb{H} \times \mathbb{H}$ satisfying the following properties.

- (1)  For fixed $z \in \mathbb{H}$ the poles of $\mathcal{K}(\tau, z)$ and $\mathcal{K}_{ \pm}(\tau, z)$ as functions of $\tau$ are all simple and contained in the $\mathrm{SL}_{2}(\mathbb{Z})$-orbit of $z$.

- (2)  The kernel $\mathcal{K}$ satisfies the functional equations

  

$$
\left.\mathcal{K}(\tau, z)\right|_{d / 2} ^{\tau}(T-I)^{2}=0 \quad \text { and }\left.\quad \mathcal{K}(\tau, z)\right|_{d / 2} ^{\tau} S(T-I)^{2}=0 ;
$$

  that is, $\left.\mathcal{K}\right|_{d / 2} ^{\tau} r=0$ for all $r \in \mathcal{I}$. Also, $\mathcal{K}_{+}$and $\mathcal{K}_{-}$satisfy the functional equations

  

$$
\left.\mathcal{K}_{ \pm}(\tau, z)\right|_{d / 2} ^{\tau}(T-I)^{2}=0 \quad \text { and }\left.\quad \mathcal{K}_{ \pm}(\tau, z)\right|_{d / 2} ^{\tau}(S \pm I)=0 ;
$$

  that is, $\left.\mathcal{K}_{ \pm}\right|_{d / 2} ^{\tau} r=0$ for all $r \in \mathcal{I}_{ \pm}$.

- (3)  For $z \in \mathbb{H}$ and $r \in R$, the residues of $\mathcal{K}$ and $\mathcal{K}_{ \pm}$as functions of $\tau$ satisfy

  

$$
\operatorname{Res}_{\tau=z}\left(\left.\mathcal{K}\right|_{d / 2} ^{\tau} r\right)=-\frac{1}{2 \pi} \phi(r)
$$

  and

  

$$
\operatorname{Res}_{\tau=z}\left(\left.\mathcal{K}_{ \pm}\right|_{d / 2} ^{\tau} r\right)=-\frac{1}{2 \pi} \phi_{ \pm}(r),
$$

  where $\phi: R / \mathcal{I} \rightarrow \mathbb{C}$ is the linear map defined by

  

$$
\begin{aligned}
\phi(I) & =0, & \phi(T) & =1, & \phi(T S) & =0, \\
\phi(S) & =0, & \phi(S T) & =0, & \phi(S T S) & =0
\end{aligned}
$$

  and $\phi_{ \pm}: R / \mathcal{I}_{ \pm} \rightarrow \mathbb{C}$ is the linear map from (3.22) defined by

  

$$
\phi_{ \pm}(I)=0, \quad \phi_{ \pm}(T)=1, \quad \phi_{ \pm}(T S)=0 .
$$

  (Note that $\phi$ and $\phi_{ \pm}$are defined modulo $\mathcal{I}$ and $\mathcal{I}_{ \pm}$thanks to part (2) above, so it suffices to define them on the bases from Proposition 3.9.)

<!-- -->

- (4)  The functions

  

$$
\Delta(\tau) \Delta(z)(j(\tau)-j(z)) \mathcal{K}_{ \pm}^{(8)}(\tau, z)
$$

  and

  

$$
\Delta(\tau) \Delta(z)^{2}(j(\tau)-j(z)) \mathcal{K}_{ \pm}^{(24)}(\tau, z)
$$

  are in the class $\mathcal{P}$ both as functions of $\tau$ and $z$. Furthermore, for $z$ fixed the kernels satisfy the bounds

  

$$
\mathcal{K}_{ \pm}^{(8)}(\tau, z)=O\left(\left|\tau e^{2 \pi i \tau}\right|\right) \quad \text { and } \quad \mathcal{K}_{ \pm}^{(24)}(\tau, z)=O\left(\left|\tau e^{4 \pi i \tau}\right|\right)
$$

  as $\operatorname{Im}(\tau) \rightarrow \infty$.

It is not difficult to check that the functional equations for $\mathcal{K}_{ \pm}$in part (2) are equivalent to those for $\mathcal{K}$, and the same is true for the residue calculations in part (3). We have stated both cases for completeness.

Our first step in proving Theorem 4.3 is to solve the functional equations satisfied by $\mathcal{K}_{ \pm}$. Part (2) of the theorem asserts that $\left.\mathcal{K}_{ \pm}(\tau, z)\right|_{d / 2} ^{\tau} r=0$ for all $r \in \mathcal{I}_{ \pm}$, and we will see in Proposition 4.10 that $\left.\mathcal{K}_{ \pm}(\tau, z)\right|_{2-d / 2} ^{z} r=0$ for all $r \in \widetilde{\mathcal{I}}_{ \pm}$. Furthermore, part (4) reduces the problem to the case of functions in $\mathcal{P}$, with the factors of $\Delta(\tau)$ and $\Delta(z)$ changing the weights of the actions in $\tau$ and $z$.

### 4.2. Functions in $\mathcal{P}$ annihilated by $\mathcal{I}_{ \pm}$and $\widetilde{\mathcal{I}}_{ \pm}$

Given a right ideal $J$ of $R=\mathbb{C}\left[\operatorname{PSL}_{2}(\mathbb{Z})\right]$ and an even integer $k$, let

$$
\operatorname{Ann}_{k}(J, \mathcal{P})=\left\{f \in \mathcal{P}:\left.f\right|_{k} r=0 \text { for all } r \in J\right\} .
$$

The following four propositions describe $\operatorname{Ann}_{k}(J, \mathcal{P})$ for $J=\mathcal{I}_{ \pm}=(S \pm I) \cdot R+$ $(T-I)^{2} \cdot R$ and $\widetilde{\mathcal{I}}_{ \pm}=\left(T-2 I+T^{-1} \mp 2 S\right) \cdot R+(I \mp S T S) \cdot R$ from (3.15).

**Proposition 4.4**. Let $k$ be an even integer. The space $\operatorname{Ann}_{k}\left(\mathcal{I}_{+}, \mathcal{P}\right)$, i.e., the solutions $f \in \mathcal{P}$ to the system

$$
\left.f\right|_{k}(T-I)^{2}=0 \quad \text { and }\left.\quad f\right|_{k}(S+I)=0,
$$

is equal to

$$
\varphi_{2} \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\varphi_{0} \mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\varphi_{-2} \mathcal{M}_{k+2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right),
$$

where

$$
\varphi_{2}(\tau)=\tau E_{2}(\tau)^{2}-\frac{6 i}{\pi} E_{2}(\tau), \quad \varphi_{0}(\tau)=\tau E_{2}(\tau)-\frac{3 i}{\pi}, \quad \text { and } \quad \varphi_{-2}(\tau)=\tau .
$$

In particular, the dimension of the space of solutions equals $\max \left(0,\left\lceil\frac{k}{4}\right\rceil+1\right)$.

> [!proof]- Proof
> Suppose that $f \in \mathcal{P}$ is a solution to (4.22). The vector space spanned by $f,\left.f\right|_{k} T$, and $\left.f\right|_{k} T S$ is preserved by the action of $R$, because $I, T, T S$ are a basis of $R / \mathcal{I}_{+}$by part (2) of Proposition 3.9, and the remainder of the proof will consist of a careful study of this action.
>
> Set
>
> $$
> \begin{aligned}
> & g_{0}:=\left.f\right|_{k}(T-I)=\left.f\right|_{k} T-f, \\
> & g_{1}:=f, \text { and } \\
> & g_{2}:=\left.f\right|_{k}(T-I) S=\left.f\right|_{k} T S+f,
> \end{aligned}
> $$
>
> from which it follows that
>
> $$
> \begin{aligned}
> & \left(\begin{array}{l}
> \left.g_{0}\right|_{k} T \\
> \left.g_{1}\right|_{k} T \\
> \left.g_{2}\right|_{k} T
> \end{array}\right)=\left(\begin{array}{lll}
> 1 & 0 & 0 \\
> 1 & 1 & 0 \\
> 1 & 2 & 1
> \end{array}\right)\left(\begin{array}{l}
> g_{0} \\
> g_{1} \\
> g_{2}
> \end{array}\right) \quad \text { and } \\
> & \left(\begin{array}{l}
> \left.g_{0}\right|_{k} S \\
> \left.g_{1}\right|_{k} S \\
> \left.g_{2}\right|_{k} S
> \end{array}\right)=\left(\begin{array}{rrr}
> 0 & 0 & 1 \\
> 0 & -1 & 0 \\
> 1 & 0 & 0
> \end{array}\right)\left(\begin{array}{l}
> g_{0} \\
> g_{1} \\
> g_{2}
> \end{array}\right) .
> \end{aligned}
> $$
>
> Define $h_{0}, h_{1}, h_{2}$ by
>
> $$
> \left(\begin{array}{c}
> h_{0}(\tau) \\
> h_{1}(\tau) \\
> h_{2}(\tau)
> \end{array}\right)=\left(\begin{array}{ccc}
> 1 & 0 & 0 \\
> -2 \tau & 2 & 0 \\
> \tau^{2} & -2 \tau & 1
> \end{array}\right)\left(\begin{array}{l}
> g_{0}(\tau) \\
> g_{1}(\tau) \\
> g_{2}(\tau)
> \end{array}\right) .
> $$
>
> Denote the above matrix by $M(\tau)$, and the column vectors by $H(\tau)$ and $G(\tau)$, so that $H(\tau)=M(\tau) G(\tau)$, and denote the matrices from (4.24) for the actions of $\left.\right|_{k} T$ and $\left.\right|_{k} S$ on $G$ by $T_{G}$ and $S_{G}$, respectively. Then
>
> $$
> \left(\left.H\right|_{k} T\right)(\tau)=M(\tau+1) T_{G} M(\tau)^{-1} H(\tau)=\left(\begin{array}{lll}
> 1 & 0 & 0 \\
> 0 & 1 & 0 \\
> 0 & 0 & 1
> \end{array}\right) H(\tau)=H(\tau)
> $$
>
> and
>
> $$
> \left(\left.H\right|_{k} S\right)(\tau)=M(-1 / \tau) S_{G} M(\tau)^{-1} H(\tau)=\left(\begin{array}{ccc}
> \tau^{2} & \tau & 1 \\
> 0 & 1 & 2 / \tau \\
> 0 & 0 & 1 / \tau^{2}
> \end{array}\right) H(\tau) .
> $$
>
> In other words,
>
> $$
> \begin{aligned}
> & \left.h_{2}\right|_{k-2} T=h_{2},\left.\quad h_{2}\right|_{k-2} S=h_{2}, \\
> & \left.h_{1}\right|_{k} T=h_{1}, \quad\left(\left.h_{1}\right|_{k} S\right)(\tau)=h_{1}(\tau)+2 \tau^{-1} h_{2}(\tau), \\
> & \left.h_{0}\right|_{k+2} T=h_{0}, \quad \text { and } \quad\left(\left.h_{0}\right|_{k+2} S\right)(\tau)=h_{0}(\tau)+\tau^{-1} h_{1}(\tau)+\tau^{-2} h_{2}(\tau) .
> \end{aligned}
> $$
>
> Therefore, $h_{2} \in \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)$ because of this invariance and since it has moderate growth (it is an element of $\mathcal{P}$ ). It follows from (2.8) and the transformation properties of $h_{1}$ that $h_{1}-\frac{\pi i}{3} h_{2} E_{2} \in \mathcal{M}_{k}\left(\operatorname{SL}_{2}(\mathbb{Z})\right)$; in particular, $h_{1}$ is a quasimodular form of weight $k$ and depth at most 1 for $\operatorname{SL}_{2}(\mathbb{Z})$. Similarly, $h_{0}-\frac{\pi i}{6} h_{1} E_{2}-\frac{\pi^{2}}{36} h_{2} E_{2}^{2} \in \mathcal{M}_{k+2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)$, and $h_{0}$ is therefore a quasimodular form of weight $k+2$ and depth at most 2 for $\operatorname{SL}_{2}(\mathbb{Z})$.
>
> Thus we have shown the existence of modular forms $f_{0} \in \mathcal{M}_{k+2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)$, $f_{1} \in \mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)$, and $f_{2} \in \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)$ such that $h_{0}=f_{0}+f_{1} E_{2}+f_{2} E_{2}^{2}$.
>
> Expanding and comparing with the last transformation law for $\left.h_{0}\right|_{k+2} S$ in (4.26), we deduce from the periodicity of $h_{0}, h_{1}$, and $h_{2}$ that $h_{1}=-\frac{6 i}{\pi}\left(f_{1}+2 f_{2} E_{2}\right)$ and $h_{2}=-\frac{36}{\pi^{2}} f_{2}$, and thus
>
> $$
> f=g_{1}=\tau h_{0}+\frac{1}{2} h_{1}=\varphi_{-2} f_{0}+\varphi_{0} f_{1}+\varphi_{2} f_{2} .
> $$
>
> Hence $f$ lies in (4.23), and it is straightforward to verify that all elements of (4.23) satisfy the conditions in (4.22). Finally, the dimension assertion follows directly from (2.4). $\square$



**Proposition 4.5**. Let $k$ be an even integer. The space $\operatorname{Ann}_{k}\left(\mathcal{I}_{-}, \mathcal{P}\right)$, i.e., the space of solutions $f \in \mathcal{P}$ to the system

$$
\left.f\right|_{k}(T-I)^{2}=0 \quad \text { and }\left.\quad f\right|_{k}(S-I)=0,
$$

is equal to

$$
\psi_{4} \mathcal{M}_{k-4}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\psi_{2} \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\psi_{0} \mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right),
$$

where

$$
\psi_{4}=\xi_{4} \cdot \mathcal{L}+\left(\left.\xi_{4}\right|_{4} S\right) \cdot \mathcal{L}_{S}, \quad \psi_{2}=\xi_{2} \cdot \mathcal{L}+\left(\left.\xi_{2}\right|_{2} S\right) \cdot \mathcal{L}_{S}, \quad \text { and } \quad \psi_{0}=1,
$$

with

$$
\xi_{4}=U^{2}+W^{2}-2 V^{2} \quad \text { and } \quad \xi_{2}=U+W
$$

defined in terms of the theta functions in (2.9). In particular, the dimension of the space of solutions equals $\max \left(0,\left\lceil\frac{k-2}{4}\right\rceil+1\right)$.

> [!proof]- Proof
> As with the proof of Proposition 4.4, it is straightforward to use (2.11) and (2.17) to verify that all elements of (4.28) satisfy (4.27), as well as to deduce the dimension formula from (2.4). Thus we will show that any solution $f \in \mathcal{P}$ to (4.27) lies in (4.28). Set $h_{0}:=f, h_{1}:=\left.f\right|_{k}(T-I) S$, and $h_{2}:=\left.f\right|_{k}(T-I)$, from which it follows that
>
> $$
> \left(\begin{array}{l}
> \left.h_{0}\right|_{k} T \\
> \left.h_{1}\right|_{k} T \\
> \left.h_{2}\right|_{k} T
> \end{array}\right)=\left(\begin{array}{rrr}
> 1 & 0 & 1 \\
> 0 & -1 & -1 \\
> 0 & 0 & 1
> \end{array}\right)\left(\begin{array}{l}
> h_{0} \\
> h_{1} \\
> h_{2}
> \end{array}\right) \text { and }\left(\begin{array}{l}
> \left.h_{0}\right|_{k} S \\
> \left.h_{1}\right|_{k} S \\
> \left.h_{2}\right|_{k} S
> \end{array}\right)=\left(\begin{array}{lll}
> 1 & 0 & 0 \\
> 0 & 0 & 1 \\
> 0 & 1 & 0
> \end{array}\right)\left(\begin{array}{l}
> h_{0} \\
> h_{1} \\
> h_{2}
> \end{array}\right) .
> $$
>
> From this we see that $\left.h_{2}\right|_{k} T$ and $\left.h_{2}\right|_{k}\left(S T^{2} S\right)$ equal $h_{2}$. Since $f \in \mathcal{P}, h_{2}(\tau)=$ $f(\tau+1)-f(\tau)$ grows at most polynomially as $\operatorname{Im}(\tau) \rightarrow \infty$, and the same is true for $\left.h_{2}\right|_{k} S=h_{1}$. Hence $h_{2} \in \mathcal{M}_{k}\left(\Gamma_{0}(2)\right)$, where $\Gamma_{0}(2)=\left\langle T, S T^{2} S\right\rangle$ is the subgroup of matrices in $\mathrm{SL}_{2}(\mathbb{Z})$ whose bottom-left entries are even. Furthermore, $\left.h_{2}\right|_{k}(I+S+S T)=0$ and $h_{0}$ satisfies the system
>
> $$
> \left.h_{0}\right|_{k}(S-I)=0 \quad \text { and }\left.\quad h_{0}\right|_{k}(T-I)=h_{2} .
> $$
>
> A solution to (4.29) is given by the function
>
> $$
> g_{0}:=\frac{1}{\pi i}\left(h_{2} \cdot \mathcal{L}+h_{1} \cdot \mathcal{L}_{S}\right),
> $$
>
> as can be seen by inserting the transformation laws (2.17), and thus $h_{0}-g_{0} \in$ $\mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)$, since it satisfies the homogeneous version of (4.29) and inherits polynomial growth from $\mathcal{P}$ and (2.16).
>
> Thus
>
> $$
> f=h_{0}=h \cdot \mathcal{L}+\left(\left.h\right|_{k} S\right) \cdot \mathcal{L}_{S}+g,
> $$
>
> where $h=\frac{1}{\pi i} h_{2} \in \mathcal{M}_{k}\left(\Gamma_{0}(2)\right)$ satisfies $\left.h\right|_{k}(I+S+S T)=0$, and $g \in \mathcal{M}_{k}\left(\operatorname{SL}_{2}(\mathbb{Z})\right)$. We now invoke (2.13) and write $h$ uniquely as
>
> $$
> h=f_{1}+U f_{2}+V f_{3}+U^{2} f_{4}+V^{2} f_{5}+U V W f_{6},
> $$
>
> where $f_{1} \in \mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right), f_{2}, f_{3} \in \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right), f_{4}, f_{5} \in \mathcal{M}_{k-4}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)$, and $f_{6} \in \mathcal{M}_{k-6}\left(\operatorname{SL}_{2}(\mathbb{Z})\right)$. Using (2.11), we can compute the set of all solutions to the system $\left.h\right|_{k}(I+S+S T)=\left.h\right|_{k}(T-I)=0$ in $\mathcal{M}_{k}(\Gamma(2))$. For instance, the latter condition alone forces $f_{6}=f_{4}=0$ and $f_{2}=-2 f_{3}$. We find that the space of solutions is $\xi_{4} \mathcal{M}_{k-4}\left(\operatorname{SL}_{2}(\mathbb{Z})\right)+\xi_{2} \mathcal{M}_{k-2}\left(\operatorname{SL}_{2}(\mathbb{Z})\right)$, which then implies $f$ lies in (4.28). $\square$



For small values of $k$ the solution spaces in Propositions 4.4 and 4.5 are small enough to rule out certain asymptotic behaviors. For example, the following lemma, which is used below to show various uniqueness statements, can be proved by direct computation of asymptotics as $\operatorname{Im}(\tau) \rightarrow \infty$ using $q$-expansions (i.e., expansions in possibly fractional powers of $q=e^{2 \pi i z}$ or $e^{2 \pi i \tau}$, where we allow polynomials in $z$ or $\tau$ as coefficients).

**Lemma 4.6**. No nonzero $f \in \operatorname{Ann}_{4}\left(\mathcal{I}_{ \pm}, \mathcal{P}\right)$ satisfies the bound $f(\tau)=o(1)$ as $\operatorname{Im}(\tau) \rightarrow \infty$ with $-1 \leq \operatorname{Re}(\tau) \leq 1$. Likewise, no nonzero $f \in \operatorname{Ann}_{12}\left(\mathcal{I}_{ \pm}, \mathcal{P}\right)$ satisfies the bound $f(\tau)=o\left(e^{-2 \pi \operatorname{Im}(\tau)}\right)$ as $\operatorname{Im}(\tau) \rightarrow \infty$ with $-1 \leq \operatorname{Re}(\tau) \leq 1$.

**Proposition 4.7**. Let $k$ be an even integer. The space $\operatorname{Ann}_{k}\left(\widetilde{\mathcal{I}}_{+}, \mathcal{P}\right)$, i.e., the solutions $f \in \mathcal{P}$ to the system

$$
\left.f\right|_{k}\left(T-2 I+T^{-1}-2 S\right)=0 \quad \text { and }\left.\quad f\right|_{k}(I-S T S)=0,
$$

is equal to

$$
\widetilde{\varphi}_{2} \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\widetilde{\varphi}_{0} \mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\widetilde{\varphi}_{-2} \mathcal{M}_{k+2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right),
$$

where

$$
\widetilde{\varphi}_{2}(z)=z^{2}\left(\left(\left.E_{2}\right|_{2} S\right)(z)\right)^{2}, \quad \widetilde{\varphi}_{0}(z)=z^{2}\left(\left.E_{2}\right|_{2} S\right)(z), \quad \text { and } \quad \widetilde{\varphi}_{-2}(z)=z^{2} .
$$

In particular, the dimension of the space of solutions equals $\max \left(0,\left\lceil\frac{k}{4}\right\rceil+1\right)$.

> [!proof]- Proof
> Given a solution $f \in \mathcal{P}$ to (4.30), let
>
> $$
> g_{0}=\left.f\right|_{k} S, \quad g_{1}=-\left.\frac{1}{2} f\right|_{k}(I+S-T), \quad \text { and } \quad g_{2}=f .
> $$
>
> Using the fact that $I-S T S=S(I-T) S$, one verifies that $g_{0}, g_{1}, g_{2}$ satisfy the transformation law (4.24). As was shown in the proof of Proposition 4.4, $g_{0}$ is consequently a quasimodular form of weight $k+2$ and depth at most 2 for $\mathrm{SL}_{2}(\mathbb{Z})$. Thus, $g_{0} \in E_{2}^{2} \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+E_{2} \mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\mathcal{M}_{k+2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)$. It follows that $f=\left.g_{0}\right|_{k} S$ lies in (4.31). The other aspects of the proof are straightforward to verify as above. $\square$



**Proposition 4.8**. Let $k$ be an even integer. The space $\operatorname{Ann}_{k}\left(\widetilde{\mathcal{I}}_{-}, \mathcal{P}\right)$, i.e., the solutions $f \in \mathcal{P}$ to the system

$$
\left.f\right|_{k}\left(T-2 I+T^{-1}+2 S\right)=0 \quad \text { and }\left.\quad f\right|_{k}(I+S T S)=0,
$$

is equal to

$$
\widetilde{\psi}_{4} \mathcal{M}_{k-4}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\widetilde{\psi}_{2} \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\widetilde{\psi}_{0} \mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right),
$$

where

$$
\widetilde{\psi}_{4}=U^{2}-V^{2}, \quad \widetilde{\psi}_{2}=W, \quad \text { and } \quad \widetilde{\psi}_{0}=\mathcal{L} .
$$

In particular, the dimension of the space of solutions equals $\max \left(0,\left\lceil\frac{k-2}{4}\right\rceil+1\right)$.

> [!proof]- Proof
> For the same reasons as before, we again restrict our attention to showing that solutions $f \in \mathcal{P}$ to (4.32) lie in (4.33). Let $g=\left.f\right|_{k}(S+T-I)$. We check that $\left.g\right|_{k} S=\left.g\right|_{k} T=g$, and so $g \in \mathcal{M}_{k}\left(\operatorname{SL}_{2}(\mathbb{Z})\right)$ since it has moderate growth. Because
>
> $$
> \left.(g \cdot \mathcal{L})\right|_{k}(S+T-I)=\pi i g,
> $$
>
> the function $h:=f-\frac{1}{\pi i} g \cdot \mathcal{L}$ has moderate growth and satisfies the homogeneous equations
>
> $$
> \left.h\right|_{k}(S+T-I)=0 \quad \text { and }\left.\quad h\right|_{k} S(T+I)=0,
> $$
>
> with the latter equation being a restatement of the second equation in (4.32) since $\left.\mathcal{L}_{S}\right|_{0}(T+I)=0$. Then $h$ is a modular form of weight $k$ for $\Gamma(2)$, because
>
> $$
> T^{2}-I=(S+T-I)(T+I)-S(T+I)
> $$
>
> and
>
> $$
> S T^{2} S-I=(S T+S)(T S-S) .
> $$
>
> We complete the proof by arguing, as in the proof of Proposition 4.5, and again using (2.13), that these conditions force
>
> $$
> h \in \widetilde{\psi}_{4} \mathcal{M}_{k-4}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\widetilde{\psi}_{2} \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right) .
> $$
>
> $\square$



### 4.3. Uniqueness of $\mathcal{K}_{ \pm}$and their transformation properties

The characterizations of $\operatorname{Ann}_{k}\left(\mathcal{I}_{ \pm}, \mathcal{P}\right)$ in Section 4.2 can now be used to establish the uniqueness assertion in Theorem 4.3. Indeed, suppose $\mathcal{K}(\tau, z)$ and $\mathcal{K}^{\prime}(\tau, z)$ are two kernels satisfying conditions (1)-(4). Then for fixed $z \in \mathbb{H}$, the function $\tau \mapsto \mathcal{K}_{ \pm}(\tau, z)-\mathcal{K}_{ \pm}^{\prime}(\tau, z)$ is annihilated by $\left.\right|_{d / 2} ^{\tau} r$ for all $r \in \mathcal{I}_{ \pm}$by part (2), and it is holomorphic at all $\tau \in \mathbb{H}$ by parts (1) and (3). Furthermore, it is in $\mathcal{P}$ by part (4) combined with the following lemma (recall that $\mathcal{I} \subseteq \mathcal{I}_{ \pm}$). By

**Lemma 4.6** the growth condition (4.21) forces $\mathcal{K}_{ \pm}(\tau, z)-\mathcal{K}_{ \pm}^{\prime}(\tau, z)$ to vanish identically, and hence uniqueness follows.

**Lemma 4.9**. Suppose $f: \mathbb{H} \rightarrow \mathbb{C}$ is holomorphic, $k$ is an even integer, $\left.f\right|_{k} r=0$ for all $r \in \mathcal{I}$, and $\tau \mapsto \Delta(\tau)(j(\tau)-j(z)) f(\tau)$ is in $\mathcal{P}$ for some fixed $z \in \mathbb{H}$. Then $f \in \mathcal{P}$.

> [!proof]- Proof
> The function $f$ has moderate growth on $\mathcal{D}$, because
>
> $$
> (\Delta(\tau)(j(\tau)-j(z)))^{-1}
> $$
>
> is bounded as $\tau$ approaches any cusp from inside $\mathcal{D}$ (specifically, $\Delta$ is a cusp form and $j$ has a pole at infinity). Now Part (2) of Proposition 4.2 with $h_{1}=h_{2}=0$ shows that $f \in \mathcal{P}$, as desired. $\square$



Next we show that the kernels $K_{ \pm}(\tau, z)$ also satisfy modular functional equations in the variable $z$. In order to do this, first we generalize the residue statements of part (3) of Theorem 4.3 to an action in the variable $z$, in addition to $\tau$. Suppose first that $f$ is a meromorphic function on $\mathbb{H}$, with at most simple poles. Then for any $\alpha \in \operatorname{SL}_{2}(\mathbb{Z})$ and $k \in \mathbb{Z}$,

$$
\operatorname{Res}_{\tau=\tau_{0}}\left(\left.f\right|_{k} \alpha\right)(\tau)=j\left(\alpha, \tau_{0}\right)^{2-k} \operatorname{Res}_{\tau=\alpha \tau_{0}} f(\tau)
$$

in terms of the factor of automorphy from (2.2). Therefore

$$
\operatorname{Res}_{\tau=z}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \alpha\right|_{2-d / 2} ^{z} \alpha\right)(\tau, z)=\operatorname{Res}_{\tau=\alpha z} \mathcal{K}(\tau, \alpha z),
$$

since both sides are equal to $\operatorname{Res}_{\tau=z} j(\alpha, z)^{d / 2-2}\left(\left.\mathcal{K}\right|_{d / 2} ^{\tau} \alpha\right)(\tau, \alpha z)$. This allows us to compute

$$
\begin{aligned}
\operatorname{Res}_{\tau=z}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \alpha\right|_{2-d / 2} ^{z} \beta\right)(\tau, z) & =\operatorname{Res}_{\tau=z}\left(\left.\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \alpha \beta^{-1}\right|_{d / 2} ^{\tau} \beta\right|_{2-d / 2} ^{z} \beta\right)(\tau, z) \\
& =\operatorname{Res}_{\tau=\beta z}\left(\left.\mathcal{K}\right|_{d / 2} ^{\tau} \alpha \beta^{-1}\right)(\tau, \beta z)
\end{aligned}
$$

for $\alpha, \beta \in \mathrm{SL}_{2}(\mathbb{Z})$. Of course these identities also hold with $\mathcal{K}$ replaced by $\mathcal{K}_{ \pm}$. Combining them with (4.34), we see that part (3) of Theorem 4.3 generalizes to

$$
\left.\left.\operatorname{Res}_{\tau=\gamma z} \mathcal{K}_{ \pm}\right|_{d / 2} ^{\tau} \alpha\right|_{2-d / 2} ^{z} \beta=-\frac{j(\gamma, z)^{d / 2-2}}{2 \pi} \phi_{ \pm}\left(\alpha \gamma \beta^{-1}\right)
$$

for $\alpha, \beta, \gamma \in \operatorname{PSL}_{2}(\mathbb{Z})$, because

$$
\begin{aligned}
\frac{\left.\left.\operatorname{Res}_{\tau=\gamma z} \mathcal{K}_{ \pm}\right|_{d / 2} ^{\tau} \alpha\right|_{2-d / 2} ^{z} \beta}{j(\gamma, z)^{d / 2-2}} & =\left.\left.\left.\operatorname{Res}_{\tau=z} \mathcal{K}_{ \pm}\right|_{d / 2} ^{\tau} \alpha\right|_{2-d / 2} ^{z} \beta\right|_{d / 2} ^{\tau} \gamma \\
& =\left.\left.\operatorname{Res}_{\tau=z} \mathcal{K}_{ \pm}\right|_{d / 2} ^{\tau} \alpha \gamma\right|_{2-d / 2} ^{z} \beta \\
& =\operatorname{Res}_{\tau=\beta z}\left(\left.\mathcal{K}_{ \pm}\right|_{d / 2} ^{\tau} \alpha \gamma \beta^{-1}\right)(\tau, \beta z) \\
& =-\frac{\phi_{ \pm}\left(\alpha \gamma \beta^{-1}\right)}{2 \pi} .
\end{aligned}
$$

Furthermore, for all $r \in R=\mathbb{C}\left[\mathrm{PSL}_{2}(\mathbb{Z})\right]$ and $\alpha \in \mathrm{PSL}_{2}(\mathbb{Z})$, we have the residue formula

$$
\operatorname{Res}_{\tau=\alpha z}\left(\left.\mathcal{K}_{ \pm}\right|_{2-d / 2} ^{z} r\right)(\tau, z)=-\frac{j(\alpha, z)^{d / 2-2}}{2 \pi} \phi_{ \pm}(\alpha \cdot \iota(r)) ;
$$

indeed, by linearity it suffices to verify this formula in the case that $r=\iota(r)^{-1} \in$ $\operatorname{PSL}_{2}(\mathbb{Z})$, in which case it follows from (4.36).

**Proposition 4.10**. Let $\mathcal{K}_{ \pm}$be the kernels whose existence and uniqueness are guaranteed by Theorem 4.3. Then

$$
\left.\mathcal{K}_{ \pm}(\tau, z)\right|_{2-d / 2} ^{z} r=0
$$

for all $r \in \widetilde{\mathcal{I}}_{ \pm}$.

> [!proof]- Proof
> Let $r \in \widetilde{\mathcal{I}}_{ \pm}$and consider the function $g_{r}:=\left.\mathcal{K}_{ \pm}\right|_{2-d / 2} ^{z} r$ on $\mathbb{H} \times \mathbb{H}$. Part (1) of Theorem 4.3 implies that all possible poles of $g_{r}(\tau, z)$ in $\tau$ lie at points $\tau=\alpha z$, where $\alpha \in \operatorname{SL}_{2}(\mathbb{Z})$. The residues at such points are computed by formula (4.37), and actually vanish since $\phi_{ \pm}(\alpha \cdot \iota(r))=0$ by Proposition 3.11. Thus $\tau \mapsto g_{r}(\tau, z)$ is holomorphic, and it is in $\mathcal{P}$ by Lemma 4.9 and part (4) of Theorem 4.3. Thus it vanishes by Lemma 4.6 and the bounds (4.21). $\square$

 4.4. Proof of Theorem 4.3 and kernel asymptotics. We can now write down the kernels in Theorem 4.3 explicitly. We claim that they are given by

$$
\begin{aligned}
& \mathcal{K}_{+}^{(d)}(\tau, z)=\left(\begin{array}{c}
\varphi_{-2}(\tau) \\
\varphi_{0}(\tau) \\
\varphi_{2}(\tau)
\end{array}\right)^{t} \cdot \Upsilon_{+}^{(d)}(\tau, z) \cdot\left(\begin{array}{c}
\widetilde{\varphi}_{-2}(z) \\
\widetilde{\varphi}_{0}(z) \\
\widetilde{\varphi}_{2}(z)
\end{array}\right) \quad \text { and } \\
& \mathcal{K}_{-}^{(d)}(\tau, z)=\left(\begin{array}{c}
\psi_{0}(\tau) \\
\psi_{2}(\tau) \\
\psi_{4}(\tau)
\end{array}\right)^{t} \cdot \Upsilon_{-}^{(d)}(\tau, z) \cdot\left(\begin{array}{c}
\widetilde{\psi}_{0}(z) \\
\widetilde{\psi}_{2}(z) \\
\widetilde{\psi}_{4}(z)
\end{array}\right)
\end{aligned}
$$

in terms of the bases defined in Propositions 4.4 through 4.8, for certain coefficient matrices $\Upsilon_{ \pm}^{(d)}(\tau, z)$. The entries of these matrices can be written with denominators given by $\Delta(\tau) \Delta(z)(j(\tau)-j(z))$ when $d=8$ and $\Delta(\tau) \Delta(z)^{2}(j(\tau)-$ $j(z))$ when $d=24$, in accordance with part (4) of Theorem 4.3, and numerators that are modular forms for $\mathrm{SL}_{2}(\mathbb{Z})$ in $\tau$ and $z$. Specifically, the matrix $\Upsilon_{+}^{(d)}$ will have rows of weight $d / 2+2, d / 2$, and $d / 2-2$ in $\tau$ and columns of weight $4-d / 2,2-d / 2$, and $-d / 2$ in $z$, while $\Upsilon_{-}^{(d)}$ will have rows of weight $d / 2$, $d / 2-2$, and $d / 2-4$ in $\tau$ and columns of weight $2-d / 2,-d / 2$, and $-2-d / 2$ in $z$. (Note that although these weights can be negative, the numerator of each entry has positive weights when we use the denominator specified above.) By Propositions 4.4 through 4.8, these weights ensure that $\left.\mathcal{K}_{ \pm}^{(d)}\right|_{d / 2} ^{\tau} r=0$ for all $r \in \mathcal{I}_{ \pm}$and $\left.\mathcal{K}_{ \pm}^{(d)}\right|_{2-d / 2} ^{z} r=0$ for all $r \in \widetilde{\mathcal{I}}_{ \pm}$, as required by Theorem 4.3 and Proposition 4.10.

The entries of the matrices $\Upsilon_{ \pm}^{(d)}$ are by no means obvious, but they are uniquely determined by the list of required properties for $\mathcal{K}_{ \pm}^{(d)}$ in Theorem 4.3. One can solve for them explicitly, with the following result. Let

$$
\left(f_{-2}, f_{0}, f_{2}, \ldots, f_{14}\right)=\left(E_{10} / \Delta, 1, E_{14} / \Delta, E_{4}, E_{6}, E_{8}, E_{10}, \Delta, E_{14}\right),
$$

let $\Pi_{k_{1}, k_{2}, k_{3}}$ be the diagonal matrix $\operatorname{diag}\left(f_{k_{1}}, f_{k_{2}}, f_{k_{3}}\right)$, and let us abbreviate $j_{\tau}=j(\tau), j_{z}=j(z), j_{\tau, z}=j(\tau)-j(z)$, and $N=1728$. Then we define

$$
\begin{gathered}
\Upsilon_{+}^{(8)}(\tau, z)=\frac{\Pi_{6,4,2}(\tau)\left(\begin{array}{ccc}
j_{\tau, z} & 0 & 1 \\
-2 j_{\tau, z} & -2 & 0 \\
1 & 0 & 0
\end{array}\right) \Pi_{12,10,8}(z)}{36 \pi^{-2} i \Delta(z)(j(\tau)-j(z))}, \\
\Upsilon_{+}^{(24)}(\tau, z)=\frac{\Pi_{14,12,10}(\tau)\left(\begin{array}{ccc}
6 & 0 & N j_{\tau, z}^{-1}-6 \\
-12 j_{\tau}+5 N & -2 N j_{\tau, z}^{-1} & 12 j_{\tau}-7 N \\
N j_{\tau, z}^{-1}+6 & 0 & -6
\end{array}\right) \Pi_{4,2,0}(z)}{36 N \pi^{-2} i \Delta(z)}, \\
\Upsilon_{-}^{(8)}(\tau, z)=\frac{\Pi_{4,2,0}(\tau)\left(\begin{array}{ccc}
-2 N & 0 & 0 \\
0 & 1 & -1 \\
0 & N-j_{\tau} & j_{\tau}
\end{array}\right) \Pi_{10,8,6}(z)}{2 N \pi \Delta(z)(j(\tau)-j(z))},
\end{gathered}
$$

and

$$
\Upsilon_{-}^{(24)}(\tau, z)=\frac{\Pi_{12,10,8}(\tau)\left(\begin{array}{ccc}
-2 N & -2 N j_{\tau, z} & 0 \\
0 & j_{\tau}+2 j_{\tau, z} & -1 \\
0 & N-2 j_{\tau, z}-j_{\tau} & 1
\end{array}\right) \Pi_{2,0,-2}(z)}{2 N \pi \Delta(z)(j(\tau)-j(z))} .
$$

Note that the particular form in which we have written these matrices has no special significance beyond being fairly compact (and it does not make the denominators readily apparent).

All that remains in the proof of Theorem 4.3 is to verify that these formulas work. Poles occur in the entries of $\Upsilon_{ \pm}^{(d)}(\tau, z)$ only from dividing by $j(\tau)-j(z)$. Thus, the poles of these matrix entries in $\tau$ are contained in the $\mathrm{SL}_{2}(\mathbb{Z})$-orbit of $z$, and they are all simple poles unless $j^{\prime}(z)=0$. Because $j^{\prime}=-2 \pi i E_{4}^{2} E_{6} / \Delta$ by (2.6), that can happen only if $E_{4}(z)=0$ or $E_{6}(z)=0$. The Eisenstein series $E_{4}$ and $E_{6}$ have single roots on the $\mathrm{SL}_{2}(\mathbb{Z})$-orbits of $e^{2 \pi i / 3}$ and $i$, respectively, and no other roots by \[8, Proposition 5.6.5\]; the function $j=1728 E_{4}^{3} /\left(E_{4}^{3}-E_{6}^{2}\right)$ takes the values 0 and 1728 on these orbits. Using these facts, one can check that the matrices $\Upsilon_{ \pm}^{(d)}(\tau, z)$ never have poles in $\tau$ of order greater than one.

We can calculate residues by using the identity

$$
\lim _{\tau \rightarrow z} \frac{f(\tau)(\tau-z)}{j(\tau)-j(z)}=\frac{f(z)}{j^{\prime}(z)}=\frac{i f(z) \Delta(z)}{2 \pi E_{14}(z)}
$$

for a holomorphic function $f$ on a neighborhood of $z$, where we interpret the right side by continuity if $f(z)=j^{\prime}(z)=0$. We find that for both $d=8$ and 24,

$$
\begin{aligned}
& \operatorname{Res}_{\tau=z} \Upsilon_{+}^{(d)}(\tau, z)=\frac{\pi}{72}\left(\begin{array}{ccc}
0 & 0 & 1 \\
0 & -2 & 0 \\
1 & 0 & 0
\end{array}\right) \quad \text { and } \\
& \operatorname{Res}_{\tau=z} \Upsilon_{-}^{(d)}(\tau, z)=\frac{i}{6912 \pi^{2} \Delta(z)}\left(\begin{array}{ccc}
-3456 \Delta(z) & 0 & 0 \\
0 & E_{4}(z)^{2} & -E_{6}(z) \\
0 & -E_{6}(z) & E_{4}(z)
\end{array}\right) .
\end{aligned}
$$

For matrices $\alpha, \beta \in \mathrm{SL}_{2}(\mathbb{Z})$,

$$
\left(\left.\left.\mathcal{K}_{+}^{(d)}\right|_{d / 2} ^{\tau} \alpha\right|_{2-d / 2} ^{z} \beta\right)(\tau, z)=\left(\begin{array}{c}
\left(\left.\varphi_{-2}\right|_{-2} \alpha\right)(\tau) \\
\left(\left.\varphi_{0}\right|_{0} \alpha\right)(\tau) \\
\left(\left.\varphi_{2}\right|_{2} \alpha\right)(\tau)
\end{array}\right)^{t} \cdot \Upsilon_{+}^{(d)}(\tau, z) \cdot\left(\begin{array}{c}
\left(\left.\widetilde{\varphi}_{-2}\right|_{-2} \beta\right)(z) \\
\left(\left.\widetilde{\varphi}_{0}\right|_{0} \beta\right)(z) \\
\left(\left.\widetilde{\varphi}_{2}\right|_{2} \beta\right)(z)
\end{array}\right)
$$

and

$$
\left(\left.\left.\mathcal{K}_{-}^{(d)}\right|_{d / 2} ^{\tau} \alpha\right|_{2-d / 2} ^{z} \beta\right)(\tau, z)=\left(\begin{array}{c}
\left(\left.\psi_{0}\right|_{0} \alpha\right)(\tau) \\
\left(\left.\psi_{2}\right|_{2} \alpha\right)(\tau) \\
\left(\left.\psi_{4}\right|_{4} \alpha\right)(\tau)
\end{array}\right)^{t} \cdot \Upsilon_{-}^{(d)}(\tau, z) \cdot\left(\begin{array}{c}
\left(\left.\widetilde{\psi}_{0}\right|_{0} \beta\right)(z) \\
\left(\left.\widetilde{\psi}_{2}\right|_{2} \beta\right)(z) \\
\left(\left.\widetilde{\psi}_{4}\right|_{4} \beta\right)(z)
\end{array}\right),
$$

using the $\mathrm{SL}_{2}(\mathbb{Z})$-automorphy properties of the matrix entries of $\Upsilon_{ \pm}^{(d)}(\tau, z)$.

**Theorem 4.3** can now be straightforwardly verified from these formulas. The uniqueness was already shown in Section 4.3, we have seen that property (1) holds, and property (2) follows from Propositions 4.4 and 4.5 and the weights of the coefficients of $\varphi_{k}$ and $\psi_{k}$. The residue property (3) follows from computing $\left.\operatorname{Res}_{\tau=z} \mathcal{K}_{+}^{(d)}\right|_{d / 2} ^{\tau} \alpha$ as

$$
\frac{\pi}{72}\left(\begin{array}{c}
\left(\left.\varphi_{-2}\right|_{-2} \alpha\right)(z) \\
\left(\left.\varphi_{0}\right|_{0} \alpha\right)(z) \\
\left(\left.\varphi_{2}\right|_{2} \alpha\right)(z)
\end{array}\right)^{t} \cdot\left(\begin{array}{rrr}
0 & 0 & 1 \\
0 & -2 & 0 \\
1 & 0 & 0
\end{array}\right) \cdot\left(\begin{array}{c}
\widetilde{\varphi}_{-2}(z) \\
\widetilde{\varphi}_{0}(z) \\
\widetilde{\varphi}_{2}(z)
\end{array}\right)
$$

and $\left.\operatorname{Res}_{\tau=z} \mathcal{K}_{-}^{(d)}\right|_{d / 2} ^{\tau} \alpha$ as

$$
\frac{i}{6912 \pi^{2} \Delta(z)}\left(\begin{array}{c}
\left(\left.\psi_{0}\right|_{0} \alpha\right)(z) \\
\left(\left.\psi_{2}\right|_{2} \alpha\right)(z) \\
\left(\left.\psi_{4}\right|_{4} \alpha\right)(z)
\end{array}\right)^{t} \cdot\left(\begin{array}{ccc}
-3456 \Delta(z) & 0 & 0 \\
0 & E_{4}(z)^{2} & -E_{6}(z) \\
0 & -E_{6}(z) & E_{4}(z)
\end{array}\right) \cdot\left(\begin{array}{c}
\widetilde{\psi}_{0}(z) \\
\widetilde{\psi}_{2}(z) \\
\widetilde{\psi}_{4}(z)
\end{array}\right)
$$

for $\alpha \in\{I, T, T S\}$. Finally, the membership in $\mathcal{P}$ asserted in property (4) follows from the formulas by using $j \Delta \in \mathcal{P}$, and (4.21) follows from a $q$-expansion calculation. This completes the proof of Theorem 4.3.

For the detailed analysis of the generating functions $F$ and $\widetilde{F}$ in Section 5, we will need to understand the non-decaying asymptotics of $\mathcal{K}_{ \pm}^{(d)}(\tau, i t)$ as $t \rightarrow \infty$ with $t \in \mathbb{R}$. To do so, we expand $\mathcal{K}_{ \pm}^{(d)}(\tau, z)$ as a series in powers of $e^{\pi i z}$, whose coefficients are functions of $\tau$ and polynomials in $z$ of degree at most 2, and we define $\mathcal{G}_{ \pm}^{(d)}(\tau, z)$ to be the sum of the $e^{n \pi i z}$ terms for $n \leq 0$. Then $\mathcal{K}_{ \pm}^{(d)}(\tau, i t)=\mathcal{G}_{ \pm}^{(d)}(\tau, i t)+O\left(t^{2} e^{-\pi t}\right)$ as $t \rightarrow \infty$.

Explicit calculation shows that these functions can be expanded in $z$ as

$$
\mathcal{G}_{ \pm}^{(d)}(\tau, z)=\sum_{k=-1}^{0} \sum_{j=0}^{1} z^{j} e^{2 \pi i k z} \mathcal{G}_{k, j, \pm}^{(d)}(\tau),
$$

where the coefficient functions $\mathcal{G}_{k, j, \pm}^{(d)}(\tau)$ are polynomials in $\tau, E_{2}(\tau), U(\tau)$, $V(\tau), W(\tau), \mathcal{L}(\tau)$, and $\mathcal{L}_{S}(\tau)$, and so in particular they lie in $\mathcal{P}$. Note that there are no terms with $j=2$ in $\mathcal{G}_{ \pm}^{(d)}(\tau, z)$, although such terms occur elsewhere in these series expansions of $\mathcal{K}_{ \pm}^{(d)}(\tau, z)$. In addition,

$$
\mathcal{G}_{-1, j, \pm}^{(8)}=0,
$$

which will be important in Sections 5 and 6. We furthermore define $\mathcal{G}^{(d)}=$ $\frac{1}{2}\left(\mathcal{G}_{+}^{(d)}+\mathcal{G}_{-}^{(d)}\right)$ to correspond with $\mathcal{K}^{(d)}$, and set $\mathcal{G}_{k, j}^{(d)}=\frac{1}{2}\left(\mathcal{G}_{k, j,+}^{(d)}+\mathcal{G}_{k, j,-}^{(d)}\right)$ so that

$$
\mathcal{G}^{(d)}(\tau, z)=\sum_{k=-1}^{0} \sum_{j=0}^{1} z^{j} e^{2 \pi i k z} \mathcal{G}_{k, j}^{(d)}(\tau) .
$$

We will need the following lemma in Section 5.

**Lemma 4.11**. Let

$$
n_{+, \tau}=0, \quad n_{-, \tau}=1, \quad n_{+, z}=2, \quad n_{-, z}=1, \quad \widehat{n}_{\tau}^{(8)}=2, \quad \text { and } \widehat{n}_{\tau}^{(24)}=4 .
$$

For each $\delta>0$ and $\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})$, there exists a constant $C=C_{\gamma, \delta}>0$ such that for $d \in\{8,24\}$,

$$
\begin{aligned}
& \left|\left(\left.\left.\mathcal{K}_{ \pm}^{(d)}\right|_{d / 2} ^{\tau} \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z)\right| \leq C\left|\frac{e^{\pi i\left(n_{ \pm, \tau} \tau+n_{ \pm, z} z\right)} \tau^{2} z^{2}}{\Delta(\tau) \Delta(z)(j(\tau)-j(z))}\right|, \\
& \left|\left(\left.\left(\mathcal{K}_{ \pm}^{(d)}-\mathcal{G}_{ \pm}^{(d)}\right)\right|_{d / 2} ^{\tau} \gamma\right)(\tau, z)\right| \leq C\left|\frac{e^{\pi i n_{ \pm, z} z} \tau^{2} z^{2}}{\Delta(\tau) \Delta(z)(j(\tau)-j(z))}\right|,
\end{aligned}
$$

and

$$
\left|\left(\left.\mathcal{K}_{ \pm}^{(d)}\right|_{2-d / 2} ^{z} S\right)(\tau, z)\right| \leq C\left|\frac{e^{\pi i\left(\hat{n}_{\tau}^{(d)} \tau+z\right)} \tau^{2} z^{2}}{\Delta(\tau) \Delta(z)(j(\tau)-j(z))}\right|,
$$

for $\operatorname{Im}(\tau), \operatorname{Im}(z) \geq \delta$ with $j(\tau) \neq j(z)$.

> [!proof]- Proof
> The kernels $\mathcal{K}_{ \pm}^{(d)}$ are annihilated by $\mathcal{I}_{ \pm}$under $\left.\right|_{d / 2} ^{\tau}$, and one can check that the same is true for $\mathcal{G}_{ \pm}^{(d)}$. Thus, to cover all $\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})$ it suffices to check the cases $\gamma=I, T$, or $T S$, because they form a basis of $R / \mathcal{I}_{ \pm}$by Proposition 3.9.
>
> For each of these three cases, the explicit formulas for the kernels show that the expressions inside the absolute values on the left sides, when multiplied by $\Delta(\tau) \Delta(z)(j(\tau)-j(z))$, are finite sums of the form $\sum_{j=0}^{2} \sum_{k=0}^{2} \phi_{j k}(\tau, z) \tau^{j} z^{k}$, where $\phi_{j k}$ is a holomorphic function on $\mathbb{H} \times \mathbb{H}$ satisfying $\phi_{j k}(\tau+2, z)=$ $\phi_{j k}(\tau, z)=\phi_{j k}(\tau, z+2)$. The claims then follow from the form of the double power series expansion of $\phi_{j k}(\tau, z)$ in $e^{\pi i \tau}$ and $e^{\pi i z}$, which can be shown by direct calculation to vanish to the asserted order in these exponentials. $\square$



Note that the denominators of $\Delta(\tau) \Delta(z)(j(\tau)-j(z))$ are not an obstacle to computing asymptotics. For example, if $\tau$ is fixed and $z=i t$ with $t \in(0, \infty)$, then $\Delta(\tau) \Delta(i t)(j(\tau)-j(i t))$ approaches $-\Delta(\tau)$ as $t \rightarrow \infty$, and it is asymptotic to $-t^{-12} \Delta(\tau)$ as $t \rightarrow 0$ by modularity, as in the proof of Lemma 4.9.

## 5. Proof of the interpolation formula

### 5.1. The continuation of $F$ from $\mathcal{D}$ to $\mathbb{H}$

Let $d$ be 8 or 24, and let $\mathcal{K}$ and $\mathcal{K}_{ \pm}$be the kernels from Theorem 4.3 for this value of $d$ (we also suppress superscripts $(d)$ for $\mathcal{G}$ and similar terms). As before, we identify radially symmetric functions of $x \in \mathbb{R}^{d}$ with functions of $r=|x|$. Analytic continuation will be important in both $\tau$ and $r$, and so we view $r$ as a complex variable.

Using the kernel $\mathcal{K}$, we can now construct the generating function $F$ we need for Theorem 3.1. We start with the formal expression (4.19), which we decompose as $F(\tau, r)=F_{1}(\tau, r)+F_{2}(\tau, r)$, where

$$
F_{1}(\tau, r)=e^{\pi i \tau r^{2}} \quad \text { and } \quad F_{2}(\tau, r)=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \mathcal{K}(\tau, i t) e^{-\pi r^{2} t} d t .
$$

We have not yet addressed when the integral is defined. Part (1) of Theorem 4.3 shows that the poles of the integrand in $\tau$ are constrained to $\mathrm{SL}_{2}(\mathbb{Z})$-translates of the imaginary axis. None of these translates intersects $\mathcal{D}$ aside from the imaginary axis itself, which in fact does not contribute any poles since part (3) of Theorem 4.3 shows that $\mathcal{K}(\tau, i t)$ is holomorphic at $\tau=i t$ and $\tau=i / t$ (as $\phi(I)=\phi(S)=0$ ). Thus, poles are not an obstacle when $\tau \in \mathcal{D}$.

To analyze the convergence of the integral in (5.1), we must understand how $\mathcal{K}(\tau, i t)$ behaves as $t \rightarrow 0$ or $t \rightarrow \infty$. Inequality (4.40) (with $\gamma=I$ ) in Lemma 4.11 shows that it decays exponentially in $1 / t$ as $t \rightarrow 0$ (see also the paragraph after Lemma 4.11), while it grows at most exponentially as $t \rightarrow \infty$ because $\mathcal{K}(\tau, i t)=\mathcal{G}(\tau, i t)+O\left(t^{2} e^{-\pi t}\right)$. Therefore the integral in (5.1) is convergent for $\tau \in \mathcal{D}$ and $r$ in some open set $\mathcal{O} \subseteq \mathbb{C}$ containing all sufficiently large real numbers. More precisely, our analysis of $\mathcal{G}(\tau, i t)$ in Section 4.4 shows that it suffices to take $|r|>0$ for $d=8$ and $|r|>\sqrt{2}$ for $d=24$. Furthermore, $F_{2}(\tau, r)$ is holomorphic as a function of either variable on these sets. (This is a general principle about integrals of analytic functions: by Morera’s theorem, it suffices to show that contour integrals vanish, and that reduces to the analyticity of the integrand by Fubini’s theorem.)

**Theorem 3.1** also involves the function $\widetilde{F}=\left.\left(e^{\pi i r^{2} \tau}-F\right)\right|_{d / 2} ^{\tau} S=-\left.F_{2}\right|_{d / 2} ^{\tau} S$ defined just above (4.5). Since $S \mathcal{D}=\mathcal{D}$ and $-\left.\mathcal{K}\right|_{d / 2} ^{\tau} S=\frac{1}{2}\left(\mathcal{K}_{+}-\mathcal{K}_{-}\right)=\widehat{\mathcal{K}}$, we may use (5.1) to write

$$
\widetilde{F}(\tau, r)=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \widehat{\mathcal{K}}(\tau, i t) e^{-\pi r^{2} t} d t
$$

for $\tau \in \mathcal{D}$ and $r \in \mathcal{O}$. We next analytically continue $r \mapsto F_{2}(\tau, r)$ to an open neighborhood of $\mathbb{R}$ in $\mathbb{C}$ by breaking up the integral as follows. For $\tau \in \mathcal{D}, r \in \mathcal{O}$, and fixed $p>0$ we decompose $F_{2}(\tau, r)$ as

$$
F_{2}(\tau, r)=F_{2, \text { low }}(\tau, r)+F_{2, \text { trunc }}(\tau, r)+F_{2, \text { high }}(\tau, r),
$$

where

$$
\begin{aligned}
F_{2, \text { low }}(\tau, r) & =4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{p} \mathcal{K}(\tau, i t) e^{-\pi r^{2} t} d t, \\
F_{2, \text { trunc }}(\tau, r) & =4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{p}^{\infty}(\mathcal{K}(\tau, i t)-\mathcal{G}(\tau, i t)) e^{-\pi r^{2} t} d t, \quad \text { and } \\
F_{2, \text { high }}(\tau, r) & =4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{p}^{\infty} \mathcal{G}(\tau, i t) e^{-\pi r^{2} t} d t \\
& =\frac{4 \sin \left(\pi r^{2} / 2\right)^{2}}{\pi} \sum_{k=-1}^{0} e^{-p \pi\left(2 k+r^{2}\right)}\left(\frac{\mathcal{G}_{k, 0}(\tau)}{2 k+r^{2}}\right. \\
& \left.\quad+\frac{i\left(1+2 k p \pi+p \pi r^{2}\right) \mathcal{G}_{k, 1}(\tau)}{\pi\left(2 k+r^{2}\right)^{2}}\right),
\end{aligned}
$$

where $\mathcal{G}_{k, 0}(\tau)$ and $\mathcal{G}_{k, 1}(\tau)$ are as in (4.38). As noted above, the first two integrals are absolutely convergent because of the exponential decay in $z$ in (4.40) and (4.41) with $\gamma=I$. Thus both integrals define holomorphic functions for $r$ in a neighborhood of $\mathbb{R}$ in $\mathbb{C}$. Furthermore, they are both averages of Gaussians, with the first weighted by $\mathcal{K}(\tau, i t)$ (which decays exponentially in $1 / t$ as $t \rightarrow 0$ by (4.40), and hence damps the contributions of $e^{-\pi r^{2} t}$ for $t$ small) and the second by $\mathcal{K}(\tau, i t)-\mathcal{G}(\tau, i t)$ (which decays exponentially as $t \rightarrow \infty$ ). To analyze the Schwartz seminorms, we can use the identity

$$
\max _{r \in \mathbb{R}}\left|r^{c} e^{-\pi r^{2} t}\right|=\left(\frac{c}{2 \pi e t}\right)^{c / 2}
$$

for $c \geq 0$ and $t>0$, where we interpret the right side of (5.5) as 1 when $c=0$. It follows by differentiating under the integral sign and using (5.5) to bound the integrand that the first two integrals in (5.4) define Schwartz functions, and that for any fixed $k, \ell \geq 0$, the Schwartz seminorms

$$
\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2, \text { low }}(\tau, r)\right| \quad \text { and } \quad \max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2, \text { trunc }}(\tau, r)\right|
$$

are bounded as $\tau$ ranges over any fixed compact subset of $\mathcal{D}$. (Recall from Lemma 2.1 that it suffices to use radial seminorms.) Note that the uniformity in $\tau$ makes use of (4.41) and (4.42), and not just our previous estimate $\mathcal{K}^{(d)}(\tau, i t)=$ $\mathcal{G}^{(d)}(\tau, i t)+O\left(t^{2} e^{-\pi t}\right)$ as $t \rightarrow \infty$, although that would suffice to analyze the case of fixed $\tau$.

The explicit evaluation of $F_{2, \text { high }}(\tau, r)$ shows that it is in fact entire in $r$, since the possible singularities at $r^{2}=-2 k$ are compensated for by the vanishing of $\sin \left(\pi r^{2} / 2\right)^{2}$ at those points. Furthermore, for any fixed $k, \ell \geq 0$ the map $\tau \mapsto \max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2, \text { high }}(\tau, r)\right|$ is in $\mathcal{P}$ since each $\mathcal{G}_{k, j} \in \mathcal{P}$. Formulas (5.3) and (5.4) accordingly serve as our definition of $F_{2}(\tau, r)$, and in turn $F(\tau, r)=e^{\pi i \tau r^{2}}+F_{2}(\tau, r)$, for arbitrary $\tau \in \mathcal{D}$ and $r \in \mathbb{R}$. Note that although the integrals in (5.4) all depend on a parameter $p$, their sum is independent of $p$ for large $r$ by construction and hence for all $r \in \mathbb{R}$ by analytic continuation. Aside from a technical point in the proof of Proposition 5.1 that requires two different choices of $p$, this parameter will be fixed and hence suppressed from the notation (in Section 6 a similar construction uses the value $p=1.01$ ).

Having defined $F_{2}(\tau, r)$ for $\tau \in \mathcal{D}$, we next turn to its analytic continuation to the full upper half-plane $\mathbb{H}$. The anticipated transformation laws (4.5) for $F$ can be restated via (5.1) as

$$
\begin{aligned}
& F_{2}(\tau+2, r)-2 F_{2}(\tau+1, r)+F_{2}(\tau, r)=4 e^{\pi i r^{2}(\tau+1)} \sin \left(\pi r^{2} / 2\right)^{2} \quad \text { and } \\
& \left(\left.F_{2}\right|_{d / 2} ^{\tau} S\right)(\tau+2, r)-2\left(\left.F_{2}\right|_{d / 2} ^{\tau} S\right)(\tau+1, r)+\left(\left.F_{2}\right|_{d / 2} ^{\tau} S\right)(\tau, r)=0 .
\end{aligned}
$$

In fact, we will use (5.6) to define the extension from $\mathcal{D}$ to $\mathbb{H}$, via Proposition 4.2. To satisfy the hypotheses of Proposition 4.2, we will need the following extension of $F_{2}$ to an open neighborhood of the closure $\overline{\mathcal{D}}$ of $\mathcal{D}$ :

**Proposition 5.1**. There exists an open subset $\mathcal{D}_{+}$of $\mathbb{H}$ containing $\overline{\mathcal{D}}$ such that for each $r$, the function $\tau \mapsto F_{2}(\tau, r)$ extends to a holomorphic function on $\mathcal{D}_{+}$, which satisfies the recurrences (5.6) whenever the left sides are defined. Moreover, $r \mapsto F_{2}(\tau, r)$ is a Schwartz function for each $\tau$, and for any fixed integers $k, \ell \geq 0$ the Schwartz seminorm $\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2}(\tau, r)\right|$ is bounded as $\tau$ ranges over any compact subset of $\mathcal{D}_{+}$.

> [!proof]- Proof
> We first show the continuation to the right of $\operatorname{Re}(\tau)=1$. The continuation to the left of $\operatorname{Re}(\tau)=-1$ is nearly identical, and those across the bottom two semicircles of the boundary of $\mathcal{D}$ are drastically simpler (owing to the homogeneity of the second equation in (5.6) and the absence of poles as one crosses those boundaries).
>
> ![Figure 1](<https://cdn.mathpix.com/cropped/09e838ae-4a79-406d-bc21-4d249ad811be-066.jpg?height=847&width=1195&top_left_y=412&top_left_x=458>)
>
> Figure 5.1. The regions $\mathcal{U}, \mathcal{U}^{\prime}=\{\tau \in \mathbb{C}:-\bar{\tau} \in \mathcal{U}\}, T S \mathcal{U}=S \mathcal{U}^{\prime}$, and $T^{-1} S \mathcal{U}^{\prime}=S \mathcal{U}=\{\tau \in \mathbb{C}:-\bar{\tau} \in T S \mathcal{U}\}$ in the proof of continuation of $F_{2}(\tau, r)$. The shaded region is the domain $\mathcal{D}$ from (4.6), and $\overline{\mathcal{D}}, \mathcal{U}, \mathcal{U}^{\prime}, T S \mathcal{U}$, and $T^{-1} S \mathcal{U}^{\prime}$ together form $\mathcal{D}_{+}$.
>
> Let $\mathcal{U}$ denote the interior of the closure of
>
> $$
> T\left\{\tau \in \mathcal{F}: \operatorname{Re}(\tau)<\frac{1}{2}\right\} \cup T S T^{-1}\left\{\tau \in \mathcal{F}: \operatorname{Re}(\tau)>\frac{1}{2}\right\} .
> $$
>
> Then its closure $\overline{\mathcal{U}}$ includes the line $\operatorname{Re}(\tau)=1$ but intersects no other $\operatorname{SL}_{2}(\mathbb{Z})$ -translate of the imaginary axis (see Figure 5.1). For $\tau \in \mathcal{U}$ and $|r|$ sufficiently large, define
>
> $$
> F_{2}^{\sharp}(\tau, r):=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \mathcal{K}(\tau, i t) e^{-\pi r^{2} t} d t,
> $$
>
> i.e., by the same integral formula as in (5.1). It, too, has an analytic continuation to a neighborhood of $\mathbb{R}$ in $\mathbb{C}$ using the integral formulas in (5.4), for exactly the same reason as before.
>
> To relate $F_{2}^{\sharp}$ and $F_{2}$, we will examine the poles of $\mathcal{K}(\tau, z)$ using part (3) of Theorem 4.3 and equation (4.37) (with the group algebra element $r$ in this equation given by $r=1$ ). For $\tau \in \overline{\mathcal{U}}$ the only possible singularities of the integrand with $z=i t$ are at $z=T^{-1} \tau$ or $z=S T^{-1} \tau$, with $\tau$ on the left boundary of $\mathcal{U}$. For $\alpha \in \operatorname{PSL}_{2}(\mathbb{Z})$, there is a pole at $z=\alpha \tau$ if and only if
>
> ![Figure 1](<https://cdn.mathpix.com/cropped/09e838ae-4a79-406d-bc21-4d249ad811be-067.jpg?height=600&width=675&top_left_y=414&top_left_x=719>)
>
> Figure 5.2. A contour achieving analytic continuation for $\tau$ near $1+i t_{0}$.
>
> $\phi\left(\alpha^{-1}\right) \neq 0$, because $z=\alpha \tau$ means $\tau=\alpha^{-1} z$, and by (4.37) the residue is
>
> $$
> \begin{aligned}
> \operatorname{Res}_{z=\alpha \tau} \mathcal{K}(\tau, z) & =\left.\left(\operatorname{Res}_{w=\alpha^{-1} z} \mathcal{K}(w, z)\right)\right|_{z=\alpha \tau} \lim _{z \rightarrow \alpha \tau} \frac{z-\alpha \tau}{\tau-\alpha^{-1} z} \\
> & =-\frac{j\left(\alpha^{-1}, \alpha \tau\right)^{d / 2-2}}{2 \pi} \phi\left(\alpha^{-1}\right)\left(-\frac{1}{j(\alpha, \tau)^{2}}\right) \\
> & =\frac{\phi\left(\alpha^{-1}\right)}{2 \pi j(\alpha, \tau)^{d / 2}} .
> \end{aligned}
> $$
>
> Thus, there is no pole at $S T^{-1} \tau$, because $\phi(T S)=0$. On the other hand, there is a pole with residue $1 /(2 \pi)$ at $z=T^{-1} \tau$, because $\phi(T)=1$. We must account for this pole if we wish to cross the line $\operatorname{Re}(\tau)=1$.
>
> To cross this line, we return to the integrals defining $F_{2}(\tau, r)$ in (5.3) and (5.4), which are contour integrals along pieces of the imaginary axis in the variable $z=i t$. Consider a point $i t_{0}$ on one of these contours; we wish to continue $\tau \mapsto F_{2}(\tau, r)$ from $\operatorname{Re}(\tau)$ slightly less than 1 to a neighborhood of $1+i t_{0}$. As shown in Figure 5.2, to do so we can shift the integration in $z$ from the segment from $i\left(t_{0}-\varepsilon\right)$ to $i\left(t_{0}+\varepsilon\right)$ to the semicircle $z=i t_{0}+e^{i \theta} \varepsilon$ with $-\pi / 2 \leq \theta \leq \pi / 2$, where the radius $\varepsilon=\varepsilon\left(t_{0}\right)$ is taken to be small enough that this semicircle remains inside $\mathcal{D}$; it is at this point that we may need two different choices of $p$ (e.g., $p=1$ and $p=2$ ), so that we can ensure that $\left|p-t_{0}\right|>\varepsilon$ and thus $i p$ is either above or below this semicircle. The contours having been moved out of the way of the poles of the integrand, these integrals now give an expression for $F_{2}(\tau, r)$ that is holomorphic for $T^{-1} \tau$ slightly to the left of the contour, in particular, for $\tau$ in a ball of radius $\varepsilon / 2$ around $1+i t_{0}$. We now claim that $F_{2}(\tau, r)$ is a Schwartz function of $r$ whose Schwartz seminorms are bounded in the region $\left\{\tau \in \mathbb{C}:\left|\tau-1-i t_{0}\right| \leq \varepsilon / 2\right\}$. Indeed, the contribution of the integral from the undeformed contour along the imaginary axis retains this property, just as it did for $\tau \in \mathcal{D}$ in the comments following (5.5). Meanwhile, $\mathcal{K}(\tau, z)$ is continuous and hence bounded in terms of $t_{0}$ for such $\tau$ and for $z$ on the deformed semicircle, which establishes the claimed seminorm bound, just as right after (5.5).
>
> Having shown the analytic continuation of $F_{2}(\tau, r)$ past $\operatorname{Re}(\tau)=1$ to an open subset of $\mathcal{U}$, we next claim that
>
> $$
> F_{2}(\tau, r)=F_{2}^{\sharp}(\tau, r)+4 e^{\pi i r^{2}(\tau-1)} \sin \left(\pi r^{2} / 2\right)^{2}
> $$
>
> on this common domain of definition. For sufficiently large $r$, this identity follows from moving the deformed semicircles back into place and using $\operatorname{Res}_{z=\tau-1} \mathcal{K}(\tau, z)=1 /(2 \pi)$, and hence it holds for all $r \in \mathbb{R}$ by analytic continuation.
>
> Arguing similarly, one continues $\tau \mapsto F_{2}(\tau, r)$ across $\operatorname{Re}(\tau)=-1$ to the reflected region $\mathcal{U}^{\prime}=\{\tau \in \mathbb{C}:-\bar{\tau} \in \mathcal{U}\}$, as well as across the bottom semicircles $|\tau \pm 1 / 2|=1 / 2$ to $T S \mathcal{U}$ and $T^{-1} S \mathcal{U}^{\prime}=\{\tau \in \mathbb{C}:-\bar{\tau} \in T S \mathcal{U}\}$. In particular, the integral (5.1) extends holomorphically for large $r$ to these last two domains, because part (3) of Theorem 4.3 shows there is no pole on those bottom semicircles. (Specifically, the residue of $\mathcal{K}(\tau, z)$ at $\tau=\gamma z$ is proportional to $\phi(\gamma)$, and $\phi(S T S)=\phi(S T)=\phi\left(S T^{-1}\right)=\phi\left(S T^{-1} S\right)=0$; note also that $\phi(T S)=\phi\left(T^{-1} S\right)=0$, so there is no need to take care with inverses.)
>
> So far, we have seen how to analytically continue $\tau \mapsto F_{2}(\tau, r)$ to all of $\mathcal{D}_{+}:=\overline{\mathcal{D}} \cup \mathcal{U} \cup \mathcal{U}^{\prime} \cup T S \mathcal{U} \cup T^{-1} S \mathcal{U}^{\prime}$, and the boundedness of the Schwartz seminorms holds for the same reason as above. All that remains is to prove the recurrences (5.6). We begin with the first equation in (5.6), namely
>
> $$
> \left.F_{2}(\tau, r)\right|_{d / 2} ^{\tau}(T-I)^{2}=4 e^{\pi i r^{2}(\tau+1)} \sin \left(\pi r^{2} / 2\right)^{2}
> $$
>
> whenever $\tau, \tau+1, \tau+2 \in \mathcal{D}_{+}$. The set of such $\tau$ is connected (it is the interior of the closure of $\mathcal{U}^{\prime} \cup T^{-2} \mathcal{U}$ ), and so by analyticity it suffices to prove this identity when $r$ is sufficiently large and $\tau+2 \in \mathcal{U}$, in which case $\tau, \tau+1 \in \mathcal{D}$. Then
>
> $$
> F_{2}(\tau+2, r)=F_{2}^{\sharp}(\tau+2, r)+4 e^{\pi i r^{2}(\tau+1)} \sin \left(\pi r^{2} / 2\right)^{2}
> $$
>
> by (5.7), and therefore
>
> $$
> \begin{aligned}
> \left.F_{2}(\tau, r)\right|_{d / 2} ^{\tau}(T-I)^{2}= & 4 e^{\pi i r^{2}(\tau+1)} \sin \left(\pi r^{2} / 2\right)^{2} \\
> & +\left.F_{2}^{\sharp}(\tau, r)\right|_{d / 2} ^{\tau} T^{2}-\left.2 F_{2}(\tau, r)\right|_{d / 2} ^{\tau} T+F_{2}(\tau, r) \\
> = & 4 e^{\pi i r^{2}(\tau+1)} \sin \left(\pi r^{2} / 2\right)^{2} \\
> & +4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty}\left(\left.\mathcal{K}(\tau, i t)\right|_{d / 2} ^{\tau}(T-I)^{2}\right) e^{-\pi r^{2} t} d t .
> \end{aligned}
> $$
>
> Because $\left.\mathcal{K}(\tau, i t)\right|_{d / 2} ^{\tau}(T-I)^{2}=0$, we obtain
>
> $$
> \left.F_{2}(\tau, r)\right|_{d / 2} ^{\tau}(T-I)^{2}=4 e^{\pi i r^{2}(\tau+1)} \sin \left(\pi r^{2} / 2\right)^{2},
> $$
>
> which is the first identity in (5.6). The second identity states that
>
> $$
> \left.F_{2}(\tau, r)\right|_{d / 2} ^{\tau} S(T-I)^{2}=0,
> $$
>
> and it is proved almost exactly the same way. Because $\mathcal{D}_{+}$is invariant under $S$, the set of $\tau$ such that $S \tau, S T \tau, S T^{2} \tau \in \mathcal{D}_{+}$is again connected (it is the same as the set of $\tau$ such that $\tau, T \tau, T^{2} \tau \in \mathcal{D}_{+}$). We can assume $S T^{2} \tau \in T^{-1} S \mathcal{U}^{\prime}=S \mathcal{U}$ and $r$ is sufficiently large. Then $S T \tau, S \tau \in \mathcal{D}$, and each of the three terms in $\left.F_{2}(\tau, r)\right|_{d / 2} ^{\tau} S(T-I)^{2}$ can be computed using the integral (5.1) when $r$ is large enough. Thus, the second identity follows from $\left.\mathcal{K}(\tau, i t)\right|_{d / 2} ^{\tau} S(T-I)^{2}=0$. $\square$



We conclude this subsection with some implications of Proposition 5.1 and both parts of Proposition 4.2.

**Corollary 5.2**. The function $\tau \mapsto F_{2}(\tau, r)$ extends to a holomorphic function on $\mathbb{H}$ satisfying the identities

$$
\left.F_{2}\right|_{d / 2} ^{\tau}(T-I)^{2}=-\left.e^{\pi i r^{2} \tau}\right|_{d / 2} ^{\tau}(T-I)^{2} \quad \text { and }\left.\quad F_{2}\right|_{d / 2} ^{\tau} S(T-I)^{2}=0,
$$

and consequently $F=F_{1}+F_{2}$ extends to a holomorphic function on $\mathbb{H}$ satisfying (4.5); in particular, conditions (1) and (5) of Theorem 3.1 hold with $\widetilde{F}=$ $\left.\left(e^{\pi i \tau|x|^{2}}-F\right)\right|_{d / 2} ^{\tau} S$. Furthermore, condition (3) of Theorem 3.1 holds if and only if $\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2}(\tau, r)\right|$ has moderate growth on $\overline{\mathcal{D}}$.

Of course moderate growth on $\overline{\mathcal{D}}$ is equivalent to that on $\mathcal{D}$, by continuity.

> [!proof]- Proof
> The extension and the identities in (5.8) follow immediately from part (1) of Proposition 4.2, with $f(\tau)=F_{2}(\tau, r), h_{1}=-\left.e^{\pi i r^{2} \tau}\right|_{d / 2} ^{\tau}(T-I)^{2}$, and $h_{2}=0$. Equation (4.5) is a restatement of condition (5) of Theorem 3.1, since we have defined $\widetilde{F}=\left.\left(e^{\pi i r^{2} \tau}-F\right)\right|_{d / 2} ^{\tau} S$. As for condition (3) of Theorem 3.1, the corresponding estimate for $F_{2}$, namely that $\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2}(\tau, r)\right|$ has moderate growth on $\mathbb{H}$, implies those for $F(\tau, r)=e^{\pi i r^{2} \tau}+F_{2}(\tau, r)$ and $\widetilde{F}=-\left.F_{2}\right|_{d / 2} ^{\tau} S$. (Here we have used that $e^{\pi i r^{2} \tau}$ and all its derivatives with respect to $r$ have moderate growth in $\tau$, uniformly in $r$, which follows from (5.5).) To reduce the moderate growth to $\overline{\mathcal{D}} \subseteq \mathbb{H}$, we can apply part (2) of Proposition 4.2 with $f(\tau)=r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2}(\tau, r), h_{1}=-\left.r^{k} \frac{d^{\ell}}{d r^{\ell}} e^{\pi i r^{2} \tau}\right|_{d / 2} ^{\tau}(T-I)^{2}$, and $h_{2}=0$. For fixed $r \in \mathbb{R}$ the bound (4.12) then shows moderate growth in $\tau$ with constants coming from the Schwartz seminorms of $F_{2}(\tau, r)$ and $h_{1}$, and the final statement follows by maximizing over $r \in \mathbb{R}$. $\square$

 5.2. Proof of Theorem 1.7. The interpolation formula (1.4) will follow from Theorem 3.1 once we verify all the latter’s hypotheses. The radial hypothesis (2) holds by construction, and hypotheses (1) and (5) were just demonstrated in Corollary 5.2, which also reduced hypothesis (3) to checking the moderate growth of $\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2}(\tau, r)\right|$ for $\tau \in \overline{\mathcal{D}}$. Since the seminorm boundedness assertion in Proposition 5.1 gives the boundedness of $\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2}(\tau, r)\right|$ for $\tau$ in any fixed compact subset of $\overline{\mathcal{D}}$, it further suffices to verify the moderate growth for $\tau$ lying in a neighborhood in $\overline{\mathcal{D}}$ of one of its cusps. Thus to finish the proof of Theorem 1.7 we will show that

$$
\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2}(\tau, r)\right| \text { has moderate growth for } \tau \text { near cusps of } \overline{\mathcal{D}} \text {, }
$$

and that there is an absolute constant $A>0$ such that

$$
F^{(8)}(\tau, x), \widetilde{F}^{(8)}(\tau, x)=O\left(|\tau|^{A} e^{-\pi \operatorname{Im}(\tau)}\right)
$$

and

$$
F^{(24)}(\tau, x), \widetilde{F}^{(24)}(\tau, x)=O\left(|\tau|^{A} e^{-3 \pi \operatorname{Im}(\tau)}\right)
$$

as $\operatorname{Im}(\tau) \rightarrow \infty$ with $-1 \leq \operatorname{Re}(\tau) \leq 1$. Indeed, (5.10) and (5.11) are stronger than hypothesis (4) and the concluding statement in Theorem 3.1, which allows us to deduce $n_{0}=2$ in $d=24$ dimensions.

The fundamental domain $\mathcal{D}$ has four cusps, namely -1, 0, 1, and $\infty$ (see Figure 4.1). Neighborhoods of these cusps are respectively parametrized by the following elements of $\operatorname{SL}_{2}(\mathbb{Z})$ acting on $\tau$ with large imaginary part in the following strips: $T^{-1} S$ applied to $-1 \leq \operatorname{Re}(\tau) \leq 0 ; S$ applied to $-1 \leq \operatorname{Re}(\tau) \leq 1$; $T S$ applied to $0 \leq \operatorname{Re}(\tau) \leq 1$; and $I$ applied to $-1 \leq \operatorname{Re}(\tau) \leq 1$. Since factors of automorphy do not affect moderate growth by (4.4), assertion (5.9) is equivalent to the moderate growth of $\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}}\left(\left.F_{2}\right|_{d / 2} ^{\tau} \gamma\right)(\tau, r)\right|$ for each of these group elements $\gamma$ and $\tau$ with large imaginary part in its corresponding strip. Alternatively, since the corresponding seminorm growth assertion holds for $F_{1}(\tau, r)=e^{\pi i \tau r^{2}}$, for each of these $\gamma$ it is equivalent to replace $F_{2}$ by $F$ in this last assertion. For the rest of this subsection we thus assume

$$
-1 \leq \operatorname{Re}(\tau) \leq 1 \text { and } \operatorname{Im}(\tau) \text { is large. }
$$

Our key tool is a contour shift very similar to the proof of \[53, Proposition 2\]. For $|r|$ and $\operatorname{Im}(\tau)$ both sufficiently large, we write the factor $\sin \left(\pi r^{2} / 2\right)^{2}$ in terms of complex exponentials, incorporate them into the integrand from (5.1), and set $z=i t$ to obtain

$$
\begin{aligned}
F_{2}(\tau, r)= & i \int_{1}^{1+i \infty} \mathcal{K}(\tau, z-1) e^{\pi i r^{2} z} d z+i \int_{-1}^{-1+i \infty} \mathcal{K}(\tau, z+1) e^{\pi i r^{2} z} d z \\
& -2 i \int_{0}^{i \infty} \mathcal{K}(\tau, z) e^{\pi i r^{2} z} d z
\end{aligned}
$$

where all the contours are vertical rays. We now claim that a shift to the contours $\alpha_{-1}, \alpha_{0}, \alpha_{1}$, and $\alpha_{\infty}$ shown in Figure 5.3 yields

$$
\begin{aligned}
F(\tau, r)= & e^{\pi i r^{2} \tau}+F_{2}(\tau, r) \\
= & i \int_{\alpha_{1}} \mathcal{K}(\tau, z-1) e^{\pi i r^{2} z} d z+i \int_{\alpha_{-1}} \mathcal{K}(\tau, z+1) e^{\pi i r^{2} z} d z \\
& -2 i \int_{\alpha_{0}} \mathcal{K}(\tau, z) e^{\pi i r^{2} z} d z \\
& +i \int_{\alpha_{\infty}}\left(\left.\mathcal{K}\right|_{2-d / 2} ^{z}\left(T+T^{-1}-2 I\right)\right)(\tau, z) e^{\pi i r^{2} z} d z
\end{aligned}
$$

Specifically, we must shift the contours involving $\mathcal{K}(\tau, z-1)$ and $\mathcal{K}(\tau, z+1)$, and the only poles that can intervene in this contour shift are the poles of $z \mapsto \mathcal{K}(\tau, z \pm 1)$ at $z=\tau$, with residues

$$
\operatorname{Res}_{z=\tau} \mathcal{K}(\tau, z \pm 1)=\mp \frac{1}{2 \pi}
$$

by part (3) of Theorem 4.3. When $\operatorname{Re}(\tau)>0$, we obtain a contribution from $\mathcal{K}(\tau, z-1)$ at $z=\tau$, while $\mathcal{K}(\tau, z+1)$ has no pole at $z=\tau-1$; when $\operatorname{Re}(\tau)<0$, we obtain a contribution from $\mathcal{K}(\tau, z+1)$ at $z=\tau$, while $\mathcal{K}(\tau, z-1)$ has no pole at $z=\tau+1$; finally, when $\operatorname{Re}(\tau)=0$ both contour shifts contribute half as much (alternatively, this case follows by continuity). In each case, the residues cancel the $e^{\pi i r^{2} \tau}$ term from $F(\tau, r)=e^{\pi i r^{2} \tau}+F_{2}(\tau, r)$ and we obtain (5.12).

We can rewrite the last integrand in (5.12) using

$$
\begin{aligned}
\left.\mathcal{K}\right|_{2-d / 2} ^{z}\left(T+T^{-1}-2 I\right)= & \left.\frac{1}{2} \mathcal{K}_{+}\right|_{2-d / 2} ^{z}\left(T+T^{-1}-2 I\right) \\
& +\left.\frac{1}{2} \mathcal{K}_{-}\right|_{2-d / 2} ^{z}\left(T+T^{-1}-2 I\right) \\
= & \left.\mathcal{K}_{+}\right|_{2-d / 2} ^{z} S-\left.\mathcal{K}_{-}\right|_{2-d / 2} ^{z} S \\
= & \left.2 \widehat{\mathcal{K}}\right|_{2-d / 2} ^{z} S \\
= & -\left.\left.2 \mathcal{K}\right|_{d / 2} ^{\tau} S\right|_{2-d / 2} ^{z} S
\end{aligned}
$$

![Figure 1](<https://cdn.mathpix.com/cropped/09e838ae-4a79-406d-bc21-4d249ad811be-072.jpg?height=615&width=1274&top_left_y=410&top_left_x=419>)

Figure 5.3. The contours $\alpha_{-1}, \alpha_{0}, \alpha_{1}, \alpha_{\infty}, S T \alpha_{-1}$, and $S T^{-1} \alpha_{1}$ superimposed on the fundamental domain $\mathcal{D}$ shown in Figure 4.1. All four contours on the left share a common terminus at $6 i / 5$, with $\alpha_{-1}, \alpha_{0}$, and $\alpha_{1}$ ending there and $\alpha_{\infty}$ starting there, while those on the right go from $i \infty$ to $-1 /( \pm 1+6 i / 5)$.

by Proposition 4.10, the definition of $\widetilde{\mathcal{I}}_{ \pm}$from (3.15), and (4.20). Thus,

$$
\begin{aligned}
F(\tau, r)= & i \int_{\alpha_{1}} \mathcal{K}(\tau, z-1) e^{\pi i r^{2} z} d z+i \int_{\alpha_{-1}} \mathcal{K}(\tau, z+1) e^{\pi i r^{2} z} d z \\
& -2 i \int_{\alpha_{0}} \mathcal{K}(\tau, z) e^{\pi i r^{2} z} d z \\
& -2 i \int_{\alpha_{\infty}}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} S\right|_{2-d / 2} ^{z} S\right)(\tau, z) e^{\pi i r^{2} z} d z
\end{aligned}
$$

If we instead start with formula (5.2) for $\widetilde{F}=-\left.F_{2}\right|_{d / 2} ^{\tau} S$, or with (5.1) for $\left.F_{2}\right|_{d / 2} ^{\tau} T S$ or $\left.F_{2}\right|_{d / 2} ^{\tau} T^{-1} S$, then no poles are encountered in these contour shifts, again because of the residue formula from part (3) of Theorem 4.3. Thus after a change of variables (5.13) generalizes to

$$
\begin{aligned}
\Phi(\tau, r)= & i \int_{S T-1}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z) e^{\pi i r^{2}(1-1 / z)} \frac{d z}{z^{d / 2}} \\
& +i \int_{S T \alpha_{-1}}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z) e^{\pi i r^{2}(-1-1 / z)} \frac{d z}{z^{d / 2}} \\
& -2 i \int_{S \alpha_{0}}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z) e^{\pi i r^{2}(-1 / z)} \frac{d z}{z^{d / 2}} \\
& -2 i \int_{\alpha_{\infty}}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} S \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z) e^{\pi i r^{2} z} d z,
\end{aligned}
$$

where $(\Phi, \gamma)$ is one of the four pairs

$$
\begin{array}{ll}
(F, I), & (-\widetilde{F}, S), \\
\left(\left.F_{2}\right|_{d / 2} ^{\tau} T S, T S\right), & \left(\left.F_{2}\right|_{d / 2} ^{\tau} T^{-1} S, T^{-1} S\right),
\end{array}
$$

and we assume $-1 \leq \operatorname{Re}(\tau) \leq 1$ and $\operatorname{Im}(\tau)$ is large. Note that these pairs are exactly the cases we must analyze to treat the four cusps of $\mathcal{D}$. Since

$$
\mathcal{K}=\frac{1}{2}\left(\mathcal{K}_{+}+\mathcal{K}_{-}\right) \quad \text { and } \quad \widehat{\mathcal{K}}=-\left.\mathcal{K}\right|_{d / 2} ^{\tau} S=\frac{1}{2}\left(\mathcal{K}_{+}-\mathcal{K}_{-}\right),
$$

estimates on the first two kernels in (5.15) are provided in (4.42), and estimates on the last two kernels are provided in (4.40).

Though its derivation initially assumed $|r|$ large, formula (5.14) actually gives an analytic continuation to all $r \in \mathbb{R}$, as can be seen from (4.40) and (4.42), which show that each of its four integrals is absolutely convergent and can be differentiated under the integral sign. In particular, letting

$$
e_{k, \ell}(z, r)=r^{k} \frac{d^{\ell}}{d r^{\ell}} e^{\pi i z r^{2}},
$$

we have

$$
\begin{aligned}
r^{k} \frac{d^{\ell}}{d r^{\ell}} \Phi(\tau, r)= & i \int_{S T^{-1} \alpha_{1}}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z) e_{k, \ell}(1-1 / z, r) \frac{d z}{z^{d / 2}} \\
& +i \int_{S T \alpha_{-1}}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z) e_{k, \ell}(-1-1 / z, r) \frac{d z}{z^{d / 2}} \\
& -2 i \int_{S \alpha_{0}}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z) e_{k, \ell}(-1 / z, r) \frac{d z}{z^{d / 2}} \\
& -2 i \int_{\alpha_{\infty}}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} S \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z) e_{k, \ell}(z, r) d z .
\end{aligned}
$$

Claims (5.9)-(5.11) are now reduced to bounding the four integrals in (5.17). Each of these four contours in (5.17) lies above $\operatorname{Im}(z)=1 / 3$, and consists of a semi-infinite ray along the imaginary axis (possibly) together with a compact curve in $\mathbb{H}$ (see Figure 5.3). Thus for $\operatorname{Im}(\tau)$ sufficiently large the only $\operatorname{SL}_{2}(\mathbb{Z})$ -translates of $\tau$ near any of these contours are $\tau-1, \tau$, and $\tau+1$, which can only possibly contribute poles for $z$ on the imaginary axis portion of the contour.

We shift the contours (if necessary) to keep $z$ at distance at least 1/4 from any of these potential poles, in particular by taking the integration over $C_{1} \cup C_{2} \cup C_{3}$, where $C_{1}$ runs along the compact curve and the imaginary axis between $i$ and $i(\operatorname{Im}(\tau)-1 / 4), C_{2}$ is a contour between $i(\operatorname{Im}(\tau)-1 / 4)$ and $i(\operatorname{Im}(\tau)+1 / 4)$ keeping distance at least 1/4 from any $\operatorname{SL}_{2}(\mathbb{Z})$-translate of $\tau$, and $C_{3}$ runs along the imaginary axis between $i(\operatorname{Im}(\tau)+1 / 4)$ and $\infty$ (see Figure 5.4).

![Figure 1](<https://cdn.mathpix.com/cropped/09e838ae-4a79-406d-bc21-4d249ad811be-074.jpg?height=703&width=1275&top_left_y=409&top_left_x=419>)

Figure 5.4. The contours $C_{1}, C_{2}$, and $C_{3}$ (shown here for $S T \alpha_{-1}$ ) keep distance at least 1/4 from any $\mathbb{Z}$-translate of $\tau$.

Next we use (5.16) with the estimates (4.40) and (4.42) from Lemma 4.11 to bound the kernel factors by positive linear combinations of terms of the form

$$
\left|\frac{e^{\pi i\left(B_{\tau} \tau+B_{z} z\right)} \tau^{2} z^{2}}{\Delta(\tau) \Delta(z)(j(\tau)-j(z))}\right|,
$$

with the integers $B_{\tau}$ and $B_{z}$ coming from the exponents on the right sides of those bounds. We claim this last expression is itself bounded by a constant multiple of

$$
\left|\frac{e^{\pi i\left(B_{\tau} \tau+B_{z} z\right)} \tau^{2} z^{2}}{e^{2 \pi i \tau}-e^{2 \pi i z}}\right|
$$

for $\operatorname{Im}(z) \geq 1 / 3$ and sufficiently large $\operatorname{Im}(\tau)$. Indeed, writing $j$ ’s $q$-expansion (2.5) as

$$
j(w)=J\left(e^{2 \pi i w}\right)=e^{-2 \pi i w}+744+\widetilde{J}\left(e^{2 \pi i n w}\right),
$$

where $\widetilde{J}(u)=\sum_{n \geq 1} c_{j}(n) u^{n}$, we see that $\widetilde{J}^{\prime}(u)=O(1)$ as $|u| \rightarrow 0$ and hence

$$
j(\tau)-j(z)=J\left(e^{2 \pi i \tau}\right)-J\left(e^{2 \pi i z}\right)=e^{-2 \pi i \tau}-e^{-2 \pi i z}+\int_{e^{2 \pi i z}}^{e^{2 \pi i \tau}} \widetilde{J}^{\prime}(u) d u,
$$

which is $\left(e^{2 \pi i z}-e^{2 \pi i \tau}\right)\left(e^{-2 \pi i(\tau+z)}+O(1)\right)$ for $\operatorname{Im}(\tau), \operatorname{Im}(z) \geq 1 / 3$. Furthermore, the product formula for $\Delta$ implies that $|\Delta(z)| \gg\left|e^{2 \pi i z}\right|$ for $\operatorname{Im}(z) \geq 1 / 3$, where $\gg$ indicates inequality up to a positive constant factor. Hence for sufficiently large $\operatorname{Im}(\tau)$, the $O(1)$ term is less than half the $e^{-2 \pi i(\tau+z)}$ to which it is added, so $|\Delta(\tau) \Delta(z)(j(\tau)-j(z))| \gg\left|e^{2 \pi i \tau}-e^{2 \pi i z}\right|$, and the claim follows.

To deal with the functions $e_{k, \ell}$ appearing in (5.17), we note that for each $k$ and $\ell$, there exists a constant $A$ such that

$$
\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} e^{\pi i z r^{2}}\right| \ll|z|^{A},
$$

and the same holds if $z$ is replaced with $-1 / z, 1-1 / z$, or $-1-1 / z$ on the left side of the inequality (this follows from (5.5) and $\operatorname{Im}(-1 / z)=\operatorname{Im}(z) /|z|^{2}$ ). We can assume that $A \geq 0$ because $\operatorname{Im}(z)$ is bounded away from 0 . We have thus reduced the verification of (5.9)-(5.11) to estimates for large $\operatorname{Im}(\tau)$ of the three integrals

$$
I_{j}(\tau)=\int_{C_{j}}\left|\frac{e^{\pi i\left(B_{\tau} \tau+B_{z} z\right)}}{e^{2 \pi i \tau}-e^{2 \pi i z}}\right||z|^{A} d z
$$

for $j=1,2,3$, where $A$ is a positive integer depending on $k$ and $\ell$. In all cases

$$
1 \leq B_{z} \leq 2 \quad \text { and } \quad B_{\tau}+B_{z} \geq 2,
$$

by (4.39). For $z \in C_{1}$, the denominator $\left|e^{2 \pi i \tau}-e^{2 \pi i z}\right|$ in (5.18) is at least a constant multiple of $\left|e^{2 \pi i z}\right|$, and

$$
\left|I_{1}(\tau)\right| \ll|\tau|^{A} e^{-\pi B_{\tau} \operatorname{Im}(\tau)}\left(1+\int_{1}^{\operatorname{Im}(\tau)-1 / 4} e^{\left(2-B_{z}\right) \pi t} d t\right)
$$

which is $O\left(e^{-\pi\left(B_{\tau}+B_{z}-2\right) \operatorname{Im}(\tau)}|\tau|^{A+1}\right)$; note that in the displayed formula above, the term 1 inside the parentheses accounts for the portion of the contour below imaginary part 1. Next, let $z \in C_{2}$, which keeps distance at least 1/4 from all integral translates of $\tau$, but has imaginary part within 1/4 of $\operatorname{Im}(\tau)$; that is,

$$
z-\tau \in\left\{w \in \mathbb{C}:|\operatorname{Im}(w)| \leq \frac{1}{4} \text { and }|w-n| \geq \frac{1}{4} \text { for all } n \in \mathbb{Z}\right\} \text {. }
$$

The image of this last region under the map $w \mapsto e^{2 \pi i w}$ is compact but omits 1, and hence is bounded away from 1. It follows that the denominator $\left|e^{2 \pi i \tau}-e^{2 \pi i z}\right|=e^{-2 \pi \operatorname{Im}(\tau)}\left|1-e^{2 \pi i(z-\tau)}\right|$ is at least some constant multiple of $e^{-2 \pi \operatorname{Im}(\tau)}$. Consequently,

$$
\left|I_{2}(\tau)\right| \ll e^{-\pi\left(B_{\tau}+B_{z}-2\right) \operatorname{Im}(\tau)}|\tau|^{A} .
$$

Finally, for $z \in C_{3}$ the denominator satisfies $\left|e^{2 \pi i \tau}-e^{2 \pi i z}\right| \gg\left|e^{2 \pi i \tau}\right|$, and the fact that $B_{z} \geq 1$ allows us to show

$$
\begin{aligned}
\left|I_{3}(\tau)\right| & \leq e^{-\pi\left(B_{\tau}-2\right) \operatorname{Im}(\tau)} \int_{\operatorname{Im}(\tau)+1 / 4}^{\infty} e^{-\pi B_{z} t} t^{A} d t \\
& \ll e^{-\pi\left(B_{\tau}+B_{z}-2\right) \operatorname{Im}(\tau)}|\tau|^{A} .
\end{aligned}
$$

Combined, $I_{1}(\tau)+I_{2}(\tau)+I_{3}(\tau)=O\left(e^{-\pi\left(B_{\tau}+B_{z}-2\right) \operatorname{Im}(\tau)}|\tau|^{A+1}\right)$. Thus (5.9) follows, since $B_{\tau}+B_{z}=2$ in all cases in (4.40) (recall (5.16)). Finally, the estimates (4.42) imply (5.10) (with $B_{\tau}+B_{z}=3$ ) and (5.11) (with $B_{\tau}+B_{z}=5$ ), which completes the proof of Theorem 1.7. 5.3. Proof of Theorem 1.9. The following lemma is a direct consequence of applying Lemma 4.6 to the eigenfunctions $g \pm \widetilde{g}$ of $\left.\right|_{d / 2} S$ :

$$
\begin{aligned}
& g(\tau+2)-2 g(\tau+1)+g(\tau)=0, \\
& \widetilde{g}(\tau+2)-2 \widetilde{g}(\tau+1)+\widetilde{g}(\tau)=0, \\
& \quad g(\tau)+(i / \tau)^{d / 2} \widetilde{g}(-1 / \tau)=0,
\end{aligned}
$$

and $g(\tau), \widetilde{g}(\tau)=o\left(e^{-2 \pi\left(n_{0}-1\right) \operatorname{Im}(\tau)}\right)$ as $\operatorname{Im}(\tau) \rightarrow \infty$ with $-1 \leq \operatorname{Re}(\tau) \leq 1$, then $g=\widetilde{g}=0$.

Recall that the conditions of Theorem 3.1 for $F(\tau, x)$ and $\widetilde{F}(\tau, x)$ were shown to hold in the previous subsection. Therefore $F(\tau, x)$ and $\widetilde{F}(\tau, x)$ have the form (3.1) and (3.2), and it follows that they and their partial derivatives of all orders in $x$ are $o\left(e^{-2 \pi\left(n_{0}-1\right) \operatorname{Im}(\tau)}\right)$ as $\operatorname{Im}(\tau) \rightarrow \infty$, for any fixed $x$. Furthermore, for any fixed $x$, the functions $F(\tau, x)$ and $\widetilde{F}(\tau, x)$ satisfy the first two equations in (5.19), and an inhomogeneous variant of the third, in which the right side is replaced by $e^{\pi i \tau|x|^{2}}$. For $m \geq n_{0}$ and $|x|=\sqrt{2 m}$, the pair of functions $g(\tau)=F(\tau, \sqrt{2 m})-e^{2 \pi i m \tau}$ and $\widetilde{g}(\tau)=\widetilde{F}(\tau, \sqrt{2 m})$ satisfies (5.19), since $e^{2 \pi i m \tau}$ is periodic. Thus the lemma shows $g$ and $\widetilde{g}$ are identically zero, i.e.,

$$
F(\tau, \sqrt{2 m})=e^{2 \pi i m \tau} \quad \text { and } \quad \widetilde{F}(\tau, \sqrt{2 m})=0 .
$$

In terms of the coefficients of the Fourier series expansion (1.6), we deduce for $m, n \geq n_{0}$ that $a_{n}(\sqrt{2 m})=\delta_{n, m}$ and $b_{n}(\sqrt{2 m})=\widetilde{a}_{n}(\sqrt{2 m})=\widetilde{b}_{n}(\sqrt{2 m})=0$.

Next consider the radial derivatives (i.e., derivatives with respect to $r=|x|$ ) of equations (1.8)-(1.10), which again have unique solutions for any fixed $x$ by the same logic as above. Suppose $n, m \geq n_{0}$. At $|x|=\sqrt{2 m}$ we similarly deduce that $\frac{\partial F}{\partial r}(\tau, \sqrt{2 m})=2 \pi i \sqrt{2 m} \tau e^{2 \pi i m \tau}$ and $\frac{\partial \widetilde{F}}{\partial r}(\tau, \sqrt{2 m})=0$, from which we obtain $b_{n}^{\prime}(\sqrt{2 m})=\delta_{n, m}$ and $a_{n}^{\prime}(\sqrt{2 m})=\widetilde{a}_{n}^{\prime}(\sqrt{2 m})=\widetilde{b}_{n}^{\prime}(\sqrt{2 m})=0$.

Applying the Fourier transform $\mathcal{F}_{x}$ in $x$ and replacing $\tau$ with $-1 / \tau$ in equations (1.8)-(1.10) shows that if $(F(\tau, x), \widetilde{F}(\tau, x))$ is a solution to these three equations, then so is $\left(\mathcal{F}_{x} \widetilde{F}(\tau, x), \mathcal{F}_{x} F(\tau, x)\right)$. Applying the lemma to the difference of these two solutions shows that $\widetilde{F}(\tau, x)=\mathcal{F}_{x} F(\tau, x)$. In terms of the Fourier series (1.6) and (1.7), $\widetilde{a}_{n}=\widehat{a}_{n}$ and $\widetilde{b}_{n}=\widehat{b}_{n}$. This shows that (1.4) is in fact inverse to the map in the statement of Theorem 1.9. The image of the latter map is contained in $\mathcal{S}(\mathbb{N})^{4}$ because of the decay of Schwartz functions, and the image of the inverse map is a radial Schwartz function because the radial seminorms of the interpolation basis grow at most polynomially by Theorem 3.1. This completes the proof of Theorem 1.9.

### 5.4. Integral formulas for the interpolation basis

We can now prove integral formulas for the interpolation basis, which generalize the formulas for the sphere packing auxiliary functions from \[53, 15\]. These formulas are not needed to prove the interpolation theorem or universal optimality, but they are of interest in their own right, and they help clarify the relationship with the sphere packing constructions.

We begin by noting that for $z$ in any fixed compact subset of $\mathbb{H}$, whenever $\operatorname{Im}(\tau)$ is sufficiently large the kernels can be expanded as

$$
\mathcal{K}(\tau, z)=\sum_{n \geq n_{0}} \alpha_{n}(z) e^{2 \pi i n \tau}+2 \pi i \tau \sum_{n \geq n_{0}} \sqrt{2 n} \beta_{n}(z) e^{2 \pi i n \tau}
$$

and

$$
\widehat{\mathcal{K}}(\tau, z)=\sum_{n \geq n_{0}} \widetilde{\alpha}_{n}(z) e^{2 \pi i n \tau}+2 \pi i \tau \sum_{n \geq n_{0}} \sqrt{2 n} \widetilde{\beta}_{n}(z) e^{2 \pi i n \tau}
$$

for some functions $\alpha_{n}, \beta_{n}, \widetilde{\alpha}_{n}$, and $\widetilde{\beta}_{n}$ that depend only on the dimension $d \in\{8,24\}$. The existence of expansions of these forms is ensured by parts (2) and (4) of Theorem 4.3. To obtain the explicit expansions, we use the $q$-series in $\tau$ for the quasimodular forms appearing in the explicit constructions of $\mathcal{K}$ and $\widehat{\mathcal{K}}$, as well as the analogous expansions of $\mathcal{L}$ and $\mathcal{L}_{S}$, and we write

$$
\frac{1}{j(\tau)-j(z)}=\sum_{n \geq 0} \frac{j(z)^{n}}{j(\tau)^{n+1}}
$$

to deal with the factor of $j(\tau)-j(z)$ in the denominator. (Note that $1 / j(\tau)$ has an expansion in terms of positive powers of $e^{2 \pi i \tau}$.)

**Proposition 5.4**. For $d \in\{8,24\}$, the interpolation basis functions from Theorem 1.7 satisfy

$$
a_{n}(r)=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \alpha_{n}(i t) e^{-\pi r^{2} t} d t
$$

and

$$
b_{n}(r)=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \beta_{n}(i t) e^{-\pi r^{2} t} d t
$$

whenever $r^{2}>2 n$, and

$$
\widetilde{a}_{n}(r)=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \widetilde{\alpha}_{n}(i t) e^{-\pi r^{2} t} d t
$$

and

$$
\widetilde{b}_{n}(r)=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \widetilde{\beta}_{n}(i t) e^{-\pi r^{2} t} d t
$$

whenever $r^{2}>0$ for $d=8$, and whenever $r^{2}>2$ for $d=24$.

In other words, the interpolation basis functions are integral transforms of the coefficients in the series expansions of $\mathcal{K}$ and $\widehat{\mathcal{K}}$. As usual, one can meromorphically continue the integrals in $r$ by removing the non-decaying terms from the $q$-expansion of the integrand and handling them separately. Specifically, one can show (using the proof of Proposition 5.4 and the explicit formulas for the kernels $\mathcal{K}$ and $\widehat{\mathcal{K}}$ ) that the coefficients have expansions of the form

$$
\begin{aligned}
& \alpha_{n}(z)=-i z e^{-2 \pi i n z}+\sum_{m \geq m_{0}}\left(\alpha_{0, m, n}+\alpha_{1, m, n} z+\alpha_{2, m, n} z^{2}\right) e^{\pi i m z}, \\
& \beta_{n}(z)=\frac{e^{-2 \pi i n z}}{2 \pi \sqrt{2 n}}+\sum_{m \geq m_{0}}\left(\beta_{0, m, n}+\beta_{1, m, n} z+\beta_{2, m, n} z^{2}\right) e^{\pi i m z}, \\
& \widetilde{\alpha}_{n}(z)=\sum_{m \geq m_{0}}\left(\widetilde{\alpha}_{0, m, n}+\widetilde{\alpha}_{1, m, n} z+\widetilde{\alpha}_{2, m, n} z^{2}\right) e^{\pi i m z}, \quad \text { and } \\
& \widetilde{\beta}_{n}(z)=\sum_{m \geq m_{0}}\left(\widetilde{\beta}_{0, m, n}+\widetilde{\beta}_{1, m, n} z+\widetilde{\beta}_{2, m, n} z^{2}\right) e^{\pi i m z}
\end{aligned}
$$

for some constants $\alpha_{\ell, m, n}, \beta_{\ell, m, n}, \widetilde{\alpha}_{\ell, m, n}$, and $\widetilde{\beta}_{\ell, m, n}$, where $m_{0}=0$ for $d=8$ and $m_{0}=-2$ for $d=24$. However, we will not need these expansions.

> [!proof]- Proof of Proposition 5
> 4. As in (3.6) and (3.7), we can write the basis functions as integrals involving the generating functions $F$ and $\widetilde{F}$. We begin with $\widetilde{F}$, for which the subsequent analysis is a little simpler. For any $y>0$, the analogues of (3.6) and (3.7) for $\widetilde{a}_{n}$ and $\widetilde{b}_{n}$ are
>
> $$
> \widetilde{a}_{n}(r)=\int_{-1+i y}^{i y}(\widetilde{F}(\tau, r)-\tau(\widetilde{F}(\tau+1, r)-\widetilde{F}(\tau, r))) e^{-2 \pi i n \tau} d \tau
> $$
>
> and
>
> $$
> \widetilde{b}_{n}(r)=\frac{1}{2 \pi i \sqrt{2 n}} \int_{-1+i y}^{i y}(\widetilde{F}(\tau+1, r)-\widetilde{F}(\tau, r)) e^{-2 \pi i n \tau} d \tau .
> $$
>
> Now we use the identity (5.2), i.e.,
>
> $$
> \widetilde{F}(\tau, r)=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \widehat{\mathcal{K}}(\tau, i t) e^{-\pi r^{2} t} d t,
> $$
>
> which holds for $\tau \in \mathcal{D}$ and $|r|$ sufficiently large (specifically, $r^{2}>0$ when $d=8$ and $r^{2}>2$ when $d=24$ ). We would like to use the formulas
>
> $$
> \widetilde{\alpha}_{n}(z)=\int_{-1+i y}^{i y}(\widehat{\mathcal{K}}(\tau, z)-\tau(\widehat{\mathcal{K}}(\tau+1, z)-\widehat{\mathcal{K}}(\tau, z))) e^{-2 \pi i n \tau} d \tau
> $$
>
> and
>
> $$
> \widetilde{\beta}_{n}(z)=\frac{1}{2 \pi i \sqrt{2 n}} \int_{-1+i y}^{i y}(\widehat{\mathcal{K}}(\tau+1, z)-\widehat{\mathcal{K}}(\tau, z)) e^{-2 \pi i n \tau} d \tau,
> $$
>
> ![Figure 1](<https://cdn.mathpix.com/cropped/09e838ae-4a79-406d-bc21-4d249ad811be-079.jpg?height=340&width=505&top_left_y=421&top_left_x=803>)
>
> Figure 5.5. Contour shift when $\operatorname{Im}(z)>1$.
>
> which hold for sufficiently large $y$ (depending on $z$ ) because of the series expansions (5.20) and (5.21). Before we can use these formulas, we must check whether there is a single choice of $y$ that works for all $z$ on the imaginary axis. Fortunately, any $y \geq 1$ will work. Specifically, it follows from the residue formulas in part (3) of Theorem 4.3 that $\tau \mapsto \widehat{\mathcal{K}}(\tau, z)$ has no poles at $z,-1 / z$, $z \pm 1$, or $-1 / z \pm 1$. In particular, if $z$ is on the imaginary axis, then this function is holomorphic for $\operatorname{Im}(\tau) \geq 1$ and $-1 \leq \operatorname{Re}(\tau) \leq 1$. Therefore the contour integral of the integrands in (5.26) and (5.27) around the rectangle with vertex set $\left\{-1+i y, i y, i y^{\prime},-1+i y^{\prime}\right\}$ is zero for any $y, y^{\prime} \geq 1$. The contributions from the vertical sides cancel since the integrand is invariant under $\tau \mapsto \tau+1$, which proves that the integrals in (5.26) and (5.27) are independent of $y$ as long as $y \geq 1$.
>
> Now we substitute (5.25) into (5.23) and (5.24) for an arbitrary choice of $y \geq 1$. By the Fubini-Tonelli theorem we can interchange the order of integration. (To prove absolute convergence of the iterated integral, we can use inequalities (4.40) and (4.41) from Lemma 4.11 with $\gamma=I$ to obtain bounds on the integrand as $t \rightarrow 0$ or $t \rightarrow \infty$ that are uniform in $\tau$. Again we need $r^{2}>0$ when $d=8$ and $r^{2}>2$ when $d=24$, because of the behavior of $\mathcal{G}_{ \pm}^{(d)}$ in these cases.) When we do so and apply (5.26) and (5.27), we arrive at the desired formulas for $\widetilde{a}_{n}$ and $\widetilde{b}_{n}$ in terms of $\widetilde{\alpha}_{n}$ and $\widetilde{\beta}_{n}$.
>
> The case of $a_{n}$ and $b_{n}$ involves two complications. The function $\tau \mapsto \mathcal{K}(\tau, z)$ has no poles at $z,-1 / z$, or $-1 / z \pm 1$, but it has poles at $z+1$ and $z-1$ with residues $-1 /(2 \pi)$ and $1 /(2 \pi)$, respectively. Furthermore, we must account for the $e^{\pi i \tau r^{2}}$ term in (5.1), which says that
>
> $$
> F(\tau, r)=e^{\pi i \tau r^{2}}+4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \mathcal{K}(\tau, i t) e^{-\pi r^{2} t} d t
> $$
>
> as long as $\tau \in \mathcal{D}$ and $r$ satisfies $r^{2}>0$ when $d=8$ and $r^{2}>2$ when $d=24$. The $e^{\pi i \tau r^{2}}$ term will turn out to cancel the contributions from the poles.
>
> We begin by analyzing the effects of the poles. As above,
>
> $$
> \alpha_{n}(z)=\int_{-1+i y}^{i y}(\mathcal{K}(\tau, z)-\tau(\mathcal{K}(\tau+1, z)-\mathcal{K}(\tau, z))) e^{-2 \pi i n \tau} d \tau
> $$
>
> and
>
> $$
> \beta_{n}(z)=\frac{1}{2 \pi i \sqrt{2 n}} \int_{-1+i y}^{i y}(\mathcal{K}(\tau+1, z)-\mathcal{K}(\tau, z)) e^{-2 \pi i n \tau} d \tau
> $$
>
> when $z$ is on the imaginary axis and $y$ is sufficiently large. If $\operatorname{Im}(z)<1$, then we can shift the contour in these integrals for $\alpha_{n}$ and $\beta_{n}$ to $y=1$, as in the case of $\widetilde{\alpha}_{n}$ and $\widetilde{\beta}_{n}$, because the integrand is holomorphic (since $\tau \mapsto \mathcal{K}(\tau, z)$ has no poles at $-1 / z$ and $-1 / z \pm 1$ ). We may and shall ignore the case of $z=i$, since it has measure zero in the integrals for $a_{n}$ and $b_{n}$ and the integrand is not singular there. If $\operatorname{Im}(z)>1$, then the integrand has poles at $z-1$ and $z$. If we shift the contour to $y=1$ by passing to the right of these poles, as in Figure 5.5, then this contour shift contributes a residue from integrating the terms involving $\mathcal{K}(\tau+1, z)$ clockwise around the pole at $z$. Thus, we obtain the formulas
>
> $$
> \alpha_{n}(z)=-i z e^{-2 \pi i n z}+\int_{-1+i}^{i}(\mathcal{K}(\tau, z)-\tau(\mathcal{K}(\tau+1, z)-\mathcal{K}(\tau, z))) e^{-2 \pi i n \tau} d \tau
> $$
>
> and
>
> $$
> \beta_{n}(z)=\frac{1}{2 \pi i \sqrt{2 n}}\left(i e^{-2 \pi i n z}+\int_{-1+i}^{i}(\mathcal{K}(\tau+1, z)-\mathcal{K}(\tau, z)) e^{-2 \pi i n \tau} d \tau\right)
> $$
>
> for $\operatorname{Im}(z)>1$ (note that the terms coming from the poles are the dominant terms in the first two asymptotic expansions listed in (5.22)).
>
> Now substituting (5.28) into (3.6) and (3.7) and interchanging the order of integration yields
>
> $$
> \begin{aligned}
> a_{n}(r)= & \int_{-1+i}^{i}\left(e^{\pi i \tau r^{2}}-\tau\left(e^{\pi i(\tau+1) r^{2}}-e^{\pi i \tau r^{2}}\right)\right) e^{-2 \pi i n \tau} d \tau \\
> & +4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{1} \alpha_{n}(i t) e^{-\pi r^{2} t} d t \\
> & +4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{1}^{\infty}\left(\alpha_{n}(i t)-t e^{2 \pi n t}\right) e^{-\pi r^{2} t} d t
> \end{aligned}
> $$
>
> and
>
> $$
> \begin{aligned}
> b_{n}(r)= & \frac{1}{2 \pi i \sqrt{2 n}} \int_{-1+i}^{i}\left(e^{\pi i(\tau+1) r^{2}}-e^{\pi i \tau r^{2}}\right) e^{-2 \pi i n \tau} d \tau \\
> & +4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{1} \beta_{n}(i t) e^{-\pi r^{2} t} d t \\
> & +4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{1}^{\infty}\left(\beta_{n}(i t)-\frac{e^{2 \pi n t}}{2 \pi \sqrt{2 n}}\right) e^{-\pi r^{2} t} d t .
> \end{aligned}
> $$
>
> As above, the estimates (4.40) and (4.41) imply absolute convergence for the original integrals, and then the Fubini-Tonelli theorem shows that the interchanged integrals converge absolutely and the interchange is justified, as long as $r$ satisfies $r^{2}>0$ when $d=8$ and $r^{2}>2$ when $d=24$, to justify the application of (5.28). If furthermore $r^{2}>2 n$, then $t \mapsto \alpha_{n}(i t) e^{-\pi r^{2} t}$ and $t \mapsto \beta_{n}(i t) e^{-\pi r^{2} t}$ are integrable over $[1, \infty)$, because the equations
>
> $$
> \alpha_{n}(i t) e^{-\pi r^{2} t}=\left(\alpha_{n}(i t)-t e^{2 \pi n t}\right) e^{-\pi r^{2} t}+t e^{-\pi\left(r^{2}-2 n\right) t}
> $$
>
> and
>
> $$
> \beta_{n}(i t) e^{-\pi r^{2} t}=\left(\beta_{n}(i t)-\frac{e^{2 \pi n t}}{2 \pi \sqrt{2 n}}\right) e^{-\pi r^{2} t}+\frac{e^{-\pi\left(r^{2}-2 n\right) t}}{2 \pi \sqrt{2 n}}
> $$
>
> express them as the sum of integrable functions. Thus,
>
> $$
> \int_{1}^{\infty}\left(\alpha_{n}(i t)-t e^{2 \pi n t}\right) e^{-\pi r^{2} t} d t=\int_{1}^{\infty} \alpha_{n}(i t) e^{-\pi r^{2} t} d t-\int_{1}^{\infty} t e^{-\pi\left(r^{2}-2 n\right) t} d t
> $$
>
> and
>
> $$
> \int_{1}^{\infty}\left(\beta_{n}(i t)-\frac{e^{2 \pi n t}}{2 \pi \sqrt{2 n}}\right) e^{-\pi r^{2} t} d t=\int_{1}^{\infty} \beta_{n}(i t) e^{-\pi r^{2} t} d t-\int_{1}^{\infty} \frac{e^{-\pi\left(r^{2}-2 n\right) t}}{2 \pi \sqrt{2 n}} d t
> $$
>
> All the extraneous terms not involving $\alpha_{n}$ or $\beta_{n}$ cancel, and we obtain the desired formulas for $a_{n}$ and $b_{n}$. $\square$



## 6. Positivity of kernels and universal optimality

### 6.1. Sharp bounds for energy

In this section we will prove that $E_{8}$ and the Leech lattice are universally optimal (Theorem 1.4). Let $d$ be 8 or 24, with $\Lambda_{d}$ being the corresponding lattice and $F$ the generating function from Theorem 3.1. The key inequality is the following proposition:

**Proposition 6.1**. Suppose $\operatorname{Re}(\tau)=0$ and $r>0$. Then $\widetilde{F}(\tau, r) \geq 0$, with equality if and only if $r^{2}$ is an even integer and $r^{2} \geq 2 n_{0}$, where $n_{0}=1$ if $d=8$ and $n_{0}=2$ if $d=24$.

The rest of this section is devoted to proving Proposition 6.1, but first we show in this subsection that it implies universal optimality.

**Lemma 6.2**. For $\alpha>0$, the function $f: \mathbb{R}^{d} \rightarrow \mathbb{R}$ defined by $f(x)=$ $F(i \alpha / \pi, x)$ is a Schwartz function and satisfies the inequalities $f(x) \leq e^{-\alpha|x|^{2}}$ and $\widehat{f}(x) \geq 0$ for all $x \in \mathbb{R}^{d}$. When $x \neq 0$, equality holds if and only if $|x|$ is the length of a nonzero vector in $\Lambda_{d}$.

In fact, equality does not hold when $x=0$ either. That follows from (6.1) below, but we will not need it.

> [!proof]- Proof
> This function is a Schwartz function since $F$ satisfies condition (3) from Theorem 3.1, so the substantive content of the lemma is the inequalities. The second inequality follows directly from Proposition 6.1, because $\widehat{f}(x)=$ $\widetilde{F}(i \alpha / \pi, x)$ (as shown at the end of Section 5.3). To prove that $f(x) \leq e^{-\alpha|x|^{2}}$, we use the functional equation $F(\tau, x)+(i / \tau)^{d / 2} \widetilde{F}(-1 / \tau, x)=e^{\pi i \tau|x|^{2}}$ with $\tau=i \alpha / \pi$ to obtain
>
> $$
> e^{-\alpha|x|^{2}}-f(x)=(\pi / \alpha)^{d / 2} \widetilde{F}(i \pi / \alpha, x) .
> $$
>
> Thus, the first inequality amounts to Proposition 6.1 as well, as do the conditions for equality. $\square$



Although the inequalities $f(x) \leq e^{-\alpha|x|^{2}}$ and $\widehat{f}(x) \geq 0$ look different, the preceding proof derives them from the same underlying inequality. More generally, Cohn and Miller \[17, Section 6\] observed a duality principle when the potential function $p$ is a Schwartz function: the auxiliary function $f$ proves a bound for $p$-energy in Proposition 1.6 if and only if $\widehat{p}-\widehat{f}$ proves a bound for $\widehat{p}-$energy, and this transformation interchanges the two inequalities. Furthermore, a lattice $\Lambda$ attains the $p$-energy bound proved by $f$ if and only if $\Lambda^{*}$ attains the $\widehat{p}$-energy bound proved by $\widehat{p}-\widehat{f}$.

It follows immediately from Lemma 6.2 that $\Lambda_{d}$ minimizes energy for all Gaussian potential functions (recall the conditions (1.2) for equality in the linear programming bounds). Furthermore, we can prove uniqueness among periodic configurations under Gaussian potential functions as follows. If $\mathcal{C}$ is any periodic configuration in $\mathbb{R}^{d}$ of density 1 with the same energy as $\Lambda_{d}$ under some Gaussian, then the distances between points in $\mathcal{C}$ must be a subset of those in $\Lambda_{d}$, because of the equality conditions. Without loss of generality we can assume $0 \in \mathcal{C}$. Then, by \[12, Lemma 8.2\], $\mathcal{C}$ is contained in an even integral lattice (namely, the subgroup of $\mathbb{R}^{d}$ generated by $\mathcal{C}$ ), because all the distances between points in $\mathcal{C}$ are square roots of even integers. Because $\mathcal{C}$ has density 1, it must be the entire lattice. We conclude that it must be isometric to $\Lambda_{d}$, because there is only one such lattice with minimal vector length $\sqrt{2 n_{0}}$ (see \[18, Chapters 16 and 18\]). Thus, Theorem 1.4 holds for Gaussian potential functions.

Handling other potential functions via linear programming bounds is slightly more technical, because the potential function might decrease too slowly for any Schwartz function to interpolate its values. For example, no Schwartz function can directly prove a sharp bound for energy under an inverse power law potential in Proposition 1.6. Nevertheless, we will show that Schwartz functions come arbitrarily close to a sharp bound. Suppose we are using a completely monotonic function of squared distance $p:(0, \infty) \rightarrow \mathbb{R}$. By Bernstein’s theorem \[48, Theorem 9.16\], there is some measure $\mu$ on $[0, \infty)$ such that

$$
p(r)=\int e^{-\alpha r^{2}} d \mu(\alpha)
$$

for all $r \in(0, \infty)$ (which implies that $\mu$ must be locally finite). Without loss of generality we can assume $\mu(\{0\})=0$, since otherwise all configurations of density 1 have infinite energy. We would like to use

$$
f(x)=\int F(i \alpha / \pi, x) d \mu(\alpha)
$$

as an auxiliary function for the potential function $p$, and it might plausibly work under the weaker hypotheses for linear programming bounds proved in \[11, Proposition 2.2\]. However, it will not be a Schwartz function in general, and we will not analyze the behavior of this integral. Instead, let

$$
f_{\varepsilon}(x)=\int_{\varepsilon}^{1 / \varepsilon} F(i \alpha / \pi, x) d \mu(\alpha),
$$

which defines a Schwartz function for each $\varepsilon>0$ because $F$ satisfies condition (3) of Theorem 3.1. Then

$$
\widehat{f}_{\varepsilon}(y)=\int_{\varepsilon}^{1 / \varepsilon} \widetilde{F}(i \alpha / \pi, y) d \mu(\alpha),
$$

and the inequalities $f_{\varepsilon}(x) \leq p(|x|)$ for all $x \in \mathbb{R}^{d} \backslash\{0\}$ and $\widehat{f_{\varepsilon}}(y) \geq 0$ for all $y \in \mathbb{R}^{d}$ follow from Lemma 6.2. Thus, every configuration in $\mathbb{R}^{d}$ of density 1 has lower $p$-energy at least $\widehat{f_{\varepsilon}}(0)-f_{\varepsilon}(0)$, by Proposition 1.6. Because of the sharp bound for each $\alpha$,

$$
\begin{aligned}
\widehat{f_{\varepsilon}}(0)-f_{\varepsilon}(0) & =\int_{\varepsilon}^{1 / \varepsilon} E_{r \mapsto e^{-\alpha r^{2}}}\left(\Lambda_{d}\right) d \mu(\alpha) \\
& =\int_{\varepsilon}^{1 / \varepsilon} \sum_{x \in \Lambda_{d} \backslash\{0\}} e^{-\alpha|x|^{2}} d \mu(\alpha) \\
& =\sum_{x \in \Lambda_{d} \backslash\{0\}} \int_{\varepsilon}^{1 / \varepsilon} e^{-\alpha|x|^{2}} d \mu(\alpha) .
\end{aligned}
$$

As $\varepsilon \rightarrow 0$, this bound converges to the $p$-energy of $\Lambda_{d}$ by monotone convergence since $\mu(\{0\})=0$, and we conclude that $\Lambda_{d}$ has minimal $p$-energy.

Uniqueness among periodic configurations also follows from Bernstein’s theorem. Suppose $\mathcal{C}$ is any periodic configuration of density 1 that is not isometric to $\Lambda_{d}$. We have seen that the energy of $\mathcal{C}$ under $r \mapsto e^{-\alpha r^{2}}$ is strictly greater than that of $\Lambda_{d}$ for each $\alpha>0$, and these energies are continuous functions of $\alpha$ by (1.1). By continuity, for each compact subinterval $I$ of $(0, \infty)$, there exists $\varepsilon>0$ such that the energy gap between $\mathcal{C}$ and $\Lambda_{d}$ is at least $\varepsilon$ for all $\alpha \in I$. Thus, Bernstein’s theorem and monotone convergence show that $E_{p}(\mathcal{C}) \geq E_{p}\left(\Lambda_{d}\right)+\delta$ for some $\delta>0$. In particular, $E_{p}(\mathcal{C})>E_{p}\left(\Lambda_{d}\right)$ if $E_{p}\left(\Lambda_{d}\right)<\infty$, as desired. This completes the proof of Theorem 1.4, except for proving Proposition 6.1.

In addition to proving universal optimality, our construction also establishes other properties of the optimal auxiliary functions. For example, the following proposition follows directly from (5.1), (5.3), and (5.4) for $\tau \in \mathcal{D}$, and for all $\tau \in \mathbb{H}$ by analytic continuation:

**Proposition 6.3**. For all $\tau \in \mathbb{H}$ and $d \in\{8,24\}$,

$$
\begin{aligned}
F(\tau, 0) & =1+i \mathcal{G}_{0,1}(\tau), \\
F(\tau, \sqrt{2}) & =e^{2 \pi i \tau}+i \mathcal{G}_{-1,1}(\tau), \\
\left.\frac{\partial^{2}}{\partial r^{2}}\right|_{r=0} F(\tau, r) & =2 \pi i \tau+2 \pi \mathcal{G}_{0,0}(\tau), \quad \text { and } \\
\left.\frac{\partial}{\partial r}\right|_{r=\sqrt{2}} F(\tau, r) & =2 \pi i \sqrt{2} e^{2 \pi i \tau}+2 \pi \sqrt{2} \mathcal{G}_{-1,0}(\tau) .
\end{aligned}
$$

Equivalently, the proposition specifies these values and derivatives of the interpolation basis functions. It gives another interpretation of the non-decaying asymptotics $\mathcal{G}_{k, j}$ of the kernel $\mathcal{K}$, and it generalizes the computation of special values of the optimal sphere packing auxiliary functions in \[53, Propositions 4 and 8\] and \[15, Sections 2 and 3\].

If one computes $\widetilde{F}(\tau, 0)$ using Proposition 6.3 and the functional equation relating $F$ and $\widetilde{F}$, one obtains $\tau$ times an explicit quasimodular form. Using the theta series for $\Lambda_{d}$ and Ramanujan’s derivative formulas for modular forms \[57, Section 5\], a straightforward calculation shows that

$$
\widetilde{F}(\tau, 0)=-\frac{2 \pi i \tau}{d} \sum_{x \in \Lambda_{d}}|x|^{2} e^{\pi i|x|^{2} \tau} .
$$

Equivalently, if $f$ is the auxiliary function from Lemma 6.2 for the potential function $r \mapsto e^{-\alpha r^{2}}$ (corresponding to $\tau=i \alpha / \pi$ in the formula above), then

$$
\widehat{f}(0)=\frac{2 \alpha}{d} E_{r \mapsto r^{2} e^{-\alpha r^{2}}}\left(\Lambda_{d}\right),
$$

in agreement with the prediction in \[17, Conjecture 6.1\].

### 6.2. Reduction to positivity of kernels

To complete the proof of universal optimality, all that remains is to prove Proposition 6.1, i.e., the inequality $F(\tau, r) \geq 0$ and the conditions for equality. For the rest of the section we thus assume $\operatorname{Re}(\tau)=0$ (in particular, $\tau \in \mathcal{D}$ ).

The first obstacle to proving that $\widetilde{F}(\tau, r) \geq 0$ is dealing with the integral transform that defines $\widetilde{F}$ in terms of the kernel $\widehat{\mathcal{K}}$. The kernel is written explicitly in terms of well-known special functions, and we will deduce the positivity of the integral at the level of the kernel itself. As in the sphere packing papers \[53\] and \[15\], that will involve additional complications for $d=24$ beyond those that occur in the case of $d=8$.

Specifically, recall from (5.2) that

$$
\widetilde{F}(\tau, r)=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \widehat{\mathcal{K}}(\tau, i t) e^{-\pi r^{2} t} d t
$$

which is absolutely convergent for $\tau \in \mathcal{D}$ and $|r|$ sufficiently large, and has an analytic continuation to $r$ in some open neighborhood of $\mathbb{R}$ in $\mathbb{C}$. We showed in Section 5.1 that this continuation of (6.2) can be achieved by subtracting pieces of the asymptotics of $\mathcal{K}(\tau, i t)$ as $t \rightarrow \infty$, as in (5.3) and (5.4). Since Proposition 6.1 does not involve the point $r=0$, here it suffices to perform a milder truncation by subtracting only the $k=-1$ terms in (4.38), and only for dimension $d=24$, since for $d=8$ the $k=-1$ terms vanish and the integral in (6.2) is absolutely convergent for all $r>0$.

When $d=8$, our strategy for proving Proposition 6.1 is to show that $\widehat{\mathcal{K}}^{(8)}(\tau, i t)>0$, which immediately implies both the desired inequality and the equality conditions. The analogous inequality $\widehat{\mathcal{K}}^{(24)}(\tau, i t)>0$ for $d=24$ holds as well, but additional work is needed to deal with small $r$. Specifically, we write $\widehat{\mathcal{K}}^{(24)}(\tau, i t)=\widehat{\mathcal{E}}(\tau, i t)+O(t)$ as $t \rightarrow \infty$, where

$$
\widehat{\mathcal{E}}(\tau, z)=\frac{e^{-2 \pi i z}}{3456 \pi}\left(z \widehat{\mathcal{E}}_{1}(\tau)+\widehat{\mathcal{E}}_{0}(\tau)\right) \quad \text { and } \quad \widehat{\mathcal{E}}_{j}(\tau)=\tau \widehat{\mathcal{E}}_{j, 1}(\tau)+\widehat{\mathcal{E}}_{j, 0}(\tau),
$$

with

$$
\begin{aligned}
& \widehat{\mathcal{E}}_{0,0}=-6912 \log (2) \Delta-36 E_{2} E_{4} E_{6}+16 E_{4}^{3}+20 E_{6}^{2}+108 E_{4} \sqrt{\Delta}\left(V \mathcal{L}+W \mathcal{L}_{S}\right), \\
& \widehat{\mathcal{E}}_{0,1}=-\pi i\left(6 E_{2}^{2} E_{4} E_{6}-5 E_{2} E_{4}^{3}-7 E_{2} E_{6}^{2}+6 E_{4}^{2} E_{6}\right), \\
& \widehat{\mathcal{E}}_{1,0}=12 \pi i\left(-E_{2} E_{4} E_{6}+E_{6}^{2}+720 \Delta\right), \quad \text { and } \\
& \widehat{\mathcal{E}}_{1,1}=2 \pi^{2}\left(E_{2}^{2} E_{4} E_{6}-2 E_{2} E_{6}^{2}-1728 E_{2} \Delta+E_{4}^{2} E_{6}\right)
\end{aligned}
$$

expressed in terms of quasimodular forms, $\mathcal{L}$, and $\mathcal{L}_{S}$. For $d=24$ the integral in (6.2) converges absolutely for $|r|>\sqrt{2}$. For the range $0<|r| \leq \sqrt{2}$ we will use the truncation method from \[15\], by instead setting $p=1.01$ and writing

$$
\int_{0}^{\infty} \widehat{\mathcal{K}}^{(24)}(\tau, i t) e^{-\pi r^{2} t} d t=\int_{0}^{\infty} \widehat{\mathcal{K}}^{\text {trunc }}(\tau, i t) e^{-\pi r^{2} t} d t+\int_{p}^{\infty} \widehat{\mathcal{E}}(\tau, i t) e^{-\pi r^{2} t} d t
$$

where

$$
\widehat{\mathcal{K}}^{\text {trunc }}(\tau, i t)= \begin{cases}\widehat{\mathcal{K}}^{(24)}(\tau, i t) & \text { for } t<p, \text { and } \\ \widehat{\mathcal{K}}^{(24)}(\tau, i t)-\widehat{\mathcal{E}}(\tau, i t) & \text { for } t \geq p .\end{cases}
$$

The value of $p$ has been chosen to ensure the positivity properties below, in particular so that $\lambda(i p)<0.49$, where $\lambda$ is the modular function from Section 2.1.3 (for comparison, $\lambda(i)=1 / 2$ ). The last integral in (6.3) can be evaluated as

$$
\begin{aligned}
\int_{p}^{\infty} \frac{i t \widehat{\mathcal{E}}_{1}(\tau)+\widehat{\mathcal{E}}_{0}(\tau)}{3456 \pi} e^{\pi\left(2-r^{2}\right) t} d t & = \\
\frac{e^{-p \pi\left(r^{2}-2\right)}}{\left(r^{2}-2\right)^{2}} \cdot & \frac{\widehat{\mathcal{E}}_{0}(\tau) \pi\left(r^{2}-2\right)+i \widehat{\mathcal{E}}_{1}(\tau)\left(1+p \pi\left(r^{2}-2\right)\right)}{3456 \pi^{3}} .
\end{aligned}
$$

The singularities from the factor of $\left(r^{2}-2\right)^{2}$ in the denominator are compensated for by the vanishing of the $\sin \left(\pi r^{2} / 2\right)^{2}$ factor in (6.2). Because $n_{0}=2$ and $\sin \left(\pi r^{2} / 2\right)^{2}$ vanishes at other $r^{2} \in 2 \mathbb{Z}$, we deduce that Proposition 6.1 is a consequence of the following three statements for $\operatorname{Re}(\tau)=0$ and $t \in(0, \infty)$ :

$$
\begin{aligned}
& \text { (1) } \widehat{\mathcal{K}}^{(d)}(\tau, i t)>0 \text { for } d \in\{8,24\} \text {, } \\
& \text { (2) } \widehat{\mathcal{K}}^{\text {trunc }}(\tau, i t)>0 \text { for } t \geq p \text {, and } \\
& \text { (3) } \widehat{\mathcal{E}}_{0}(\tau) \pi\left(r^{2}-2\right)+i \widehat{\mathcal{E}}_{1}(\tau)\left(1+p \pi\left(r^{2}-2\right)\right)>0 \text { for } r \leq \sqrt{2} \text {. }
\end{aligned}
$$

Statement (3) is itself a consequence of

$$
\begin{aligned}
& \text { (3a) } \widehat{\mathcal{E}}_{0}(\tau)+i p \widehat{\mathcal{E}}_{1}(\tau)<0 \text {, and } \\
& \text { (3b) } i \widehat{\mathcal{E}}_{1}(\tau)>0 \text {. }
\end{aligned}
$$

We have no simple proof of these inequalities, but we will outline below how we have proved them by mathematically rigorous computer calculations.

Proving inequalities of this sort for quasimodular forms also arose in the sphere packing papers \[53\] and \[15\], but the computations are much more challenging in our case. In the sphere packing cases, all that was needed was to prove positivity for relatively simple functions of a single variable. Asymptotic calculations reduce the proof to analyzing functions on compact intervals, and that is a straightforward and manageable computation using any of several techniques (\[53\] used interval arithmetic and \[15\] used $q$-expansions).

By contrast, inequalities (1) and (2) in (6.4) involve much more complicated functions of two variables. We must analyze singularities along curves, which are more subtle than the point singularities in one dimension. Furthermore, these curves intersect, and the intersection points are particularly troublesome. In the rest of this section we explain how to overcome these obstacles.

Inequalities (3a) and (3b) involve only a single variable $\tau$, and can be verified using the methods from \[15, Appendix A\], or the $\lambda$ function coordinates that we use below for the other inequalities. We thus focus on inequalities (1) and (2), describing the underlying mathematical ideas that were rigorously verified by a computer calculation.

### 6.3. Passing to the unit square

Recall from Section 2.1.3 that $t \mapsto \lambda(i t)$ is a decreasing function mapping $(0, \infty)$ onto ( 0,1 ). Our first step is to express the kernels $\widehat{\mathcal{K}}^{(d)}$ and $\widehat{\mathcal{K}}^{\text {trunc }}$ in terms of functions on the interior of the unit square by inverting the map $(\tau, z) \mapsto(\lambda(\tau), \lambda(z))$. Rewriting the kernels in this way is not logically necessary, but it has the advantage of expressing everything in terms of a small number of functions that can be bounded systematically and efficiently, and we can take advantage of relationships between these functions to obtain more accurate estimates when proving bounds.

Specifically, if we use the identities (2.12), (2.20), (2.21), and (2.22) to write modular forms, $z, \tau$, and $E_{2}$ in terms of $\lambda$ and write $\mathcal{L}=\log (\lambda)$ and $\mathcal{L}_{S}=\log (1-\lambda)$ on the imaginary axis, we obtain functions $L^{(d)}$ and $L^{\text {trunc }}$ on $(0,1) \times(0,1)$ such that

$$
\mathcal{K}^{(d)}(\tau, z)=L^{(d)}(\lambda(\tau), \lambda(z)) \quad \text { and } \quad \mathcal{K}^{\text {trunc }}(\tau, z)=L^{\text {trunc }}(\lambda(\tau), \lambda(z))
$$

when $\operatorname{Re}(\tau)=\operatorname{Re}(z)=0$. The resulting functions $L^{(d)}(x, y)$ are rational functions of $x, y$, and the logarithms and complete elliptic integrals of $x, 1-x$, $y$, and $1-y$, while $L^{\text {trunc }}$ is slightly more complicated, as described below.

The inequalities (1) and (2) in (6.4) thus transform into the assertions that

$$
L^{(d)}(x, y)>0
$$

for $0<x, y<1$ and $d=8$ or 24, and that

$$
L^{\text {trunc }}(x, y)=L^{(24)}(x, y)-\psi^{\text {trunc }}(x, y)>0
$$

for $0<x<1$ and $0<y<0.49$, where $\psi^{\text {trunc }}(\lambda(\tau), \lambda(z))=\widehat{\mathcal{E}}(\tau, z)$ by (6.3) and the constant 0.49 is just slightly larger than $\lambda(i p)=\lambda(1.01 i)=0.4891135 \ldots$. One complication with $L^{\text {trunc }}$ is that $\widehat{\mathcal{E}}(\tau, z)$ involves a factor of $e^{-2 \pi i z}$, which becomes $e^{2 \pi K(1-y) / K(y)}$ by (2.21) when we set $y=\lambda(z)$. We write

$$
\psi^{\text {trunc }}(x, y)=e^{2 \pi K(1-y) / K(y)} \widetilde{\psi}^{\text {trunc }}(x, y),
$$

where $\widetilde{\psi}^{\text {trunc }}(\lambda(\tau), \lambda(z))=\left(z \widehat{\mathcal{E}}_{1}(\tau)+\widehat{\mathcal{E}}_{0}(\tau)\right) /(3456 \pi)$. Observe that

$$
L^{\text {trunc }}(x, y) \geq L^{(24)}(x, y)
$$

whenever $\widetilde{\psi}^{\text {trunc }}(x, y) \leq 0$, and otherwise $L^{\text {trunc }}(x, y)$ is bounded below by

$$
\widetilde{L}^{\text {trunc }}(x, y):=L^{(24)}(x, y)-\left(\frac{256}{y^{2}}-\frac{256}{y}+24+\frac{4 \cdot 10^{9}}{970299} y^{2}\right) \widetilde{\psi}^{\text {trunc }}(x, y)
$$

according to (6.5) below. In particular, inequality (1) in (6.4) and the positivity of $\widetilde{L}^{\text {trunc }}(x, y)$ for $0<x<1$ and $0<y<0.49$ together imply inequality (2).

The lower bound used above can be obtained by truncating the Taylor series of $e^{2 \pi K(1-y) / K(y)}$ and bounding the omitted coefficients. It is most convenient to obtain such bounds via complex analysis. For example, the functions $A_{j}(z)$ in (2.23), along with $E(z), K(z)$, and $\log (1-z)$, all have modulus bounded by 5 on $\{z \in \mathbb{C}:|z|=0.99\}$, and so their Taylor series coefficients of $z^{n}$ are bounded above by $5 \cdot 0.99^{-n}$. (This bound of 5, which is easily improved for some of these individual functions, comes from the constant sign of the coefficients of $z^{n}$ for $n>1$ and the value at $z=0.99$.) For the bound needed above, one can check that $z^{2} e^{2 \pi K(1-z) / K(z)}$ is holomorphic on the open unit disk and

$$
e^{2 \pi K(1-y) / K(y)} \leq \frac{256}{y^{2}}-\frac{256}{y}+24+\frac{4 \cdot 10^{9}}{970299} y^{2}
$$

for $0<y<1 / 2$, where the error term comes from the bound $|K(z)| \geq 1.3$ for $|z|=0.99$ (which itself can be shown by evaluation at close points on the circle and derivative bounds).

The next several subsections describe the verification of inequalities (1) and (2) in (6.4). The primary difficulty is dealing with singularities. Since our formulas for the kernels involve denominators of $j(\tau)-j(z)$, which vanish when $\tau=z$ or $\tau=-1 / z$, our formulas for $L^{(d)}(x, y)$ and $\widetilde{L}^{\text {trunc }}(x, y)$ naively yield 0/0 when $x=y$ or $x=1-y$. The kernels themselves are not actually singular along these lines, because $\phi(I)=\phi(S)=0$ in the residue formulas from part (3) of Theorem 4.3, but in practice we must treat the diagonal lines $x=y$ and $x=1-y$ as singularities in the formulas. In addition, there are singularities at the edges of the unit square coming from (2.23). In this rest of this section, we describe the methods used to treat these singularities, starting away from any singularities and working our way up to the most singular points: the four corners of the unit square, at which three singularities meet.

In our numerical calculations, it is convenient to remove obviously positive factors from $L^{(d)}(x, y)$ and $\widetilde{L}^{\text {trunc }}(x, y)$. To do so, we multiply each of them by

$$
(1-x y)(1-x(1-y))(1-y(1-x))(1-(1-x)(1-y)),
$$

and we furthermore multiply $L^{(8)}(x, y)$ by

$$
\frac{\pi^{4} K(y)^{2} K(1-x)}{K(x)^{4}},
$$

$L^{(24)}(x, y)$ by

$$
\frac{6 \pi^{4} y^{2}(1-y)^{2} K(y)^{10} K(1-x)}{K(x)^{12}},
$$

and $\widetilde{L}^{\text {trunc }}(x, y)$ by

$$
\frac{54 \pi^{14} y^{2}(1-y)^{2} K(y)^{12}}{K(x)^{11}} .
$$

For simplicity of notation, in the remainder of Section 6 we use the notation $L^{(d)}(x, y)$ and $\widetilde{L}^{\text {trunc }}(x, y)$ to refer to the functions after removing these factors.

### 6.4. Interval bounds for elliptic integrals

Away from all singularities it is possible to prove positivity via interval arithmetic estimates on $L^{(d)}(x, y)$ and $\widetilde{L}^{\text {trunc }}(x, y)$. Interval arithmetic provides rigorous upper and lower bounds on the values of a function over a given interval (see, for example, \[37\]). It works beautifully for small intervals and well-behaved functions, but the bounds become much less tight for large intervals or near singularities. In practice, instead of simply subdividing intervals to improve the bounds, we obtained better results by using interval arithmetic to evaluate Taylor series expansions, while controlling the error terms by using crude interval arithmetic bounds on partial derivatives, because these error bounds do not need to be tight.

Interval arithmetic for polynomials and logarithms is standard and is part of many software packages. We will next describe how to obtain rigorous interval bounds for the complete elliptic integrals $E$ and $K$ by adapting the arithmetic-geometric mean algorithms for computing them from \[4, Chapter 1\]. Consider the sequences $\left(a_{n}\right)_{n \geq 0}$ and $\left(b_{n}\right)_{n \geq 0}$ with $a_{0} \geq b_{0}>0$ and

$$
a_{n+1}=\frac{a_{n}+b_{n}}{2} \quad \text { and } \quad b_{n+1}=\sqrt{a_{n} b_{n}} .
$$

Then $b_{n} \leq b_{n+1} \leq a_{n+1} \leq a_{n}$ and both $a_{n}$ and $b_{n}$ converge to the same limit $M\left(a_{0}, b_{0}\right)$ (the arithmetic-geometric mean of $a_{0}$ and $b_{0}$ ), which is related to the complete elliptic integral $K$ by

$$
K(x)=\frac{\pi}{2 M(1, \sqrt{1-x})}
$$

for $0<x<1$. Since the interval $\left[b_{n}, a_{n}\right]$ contains $M\left(a_{0}, b_{0}\right)$, these recurrences give a fast interval-arithmetic algorithm for $K$.

Computations of $E$ are more subtle and use the formula

$$
\frac{E(x)}{K(x)}=1-\sum_{n \geq 0} 2^{n-1} c_{n}^{2}
$$

from \[4, Algorithm 1.2\], where $c_{0}=\sqrt{x}$ and

$$
c_{n+1}=\frac{a_{n}-b_{n}}{2}
$$

with $a_{n}$ and $b_{n}$ defined as above, starting with $\left(a_{0}, b_{0}\right)=(1, \sqrt{1-x})$; one can show that $c_{n+1}=c_{n}^{2} /\left(4 a_{n+1}\right)$, which avoids potential precision loss from subtracting $a_{n}$ and $b_{n}$. Since

$$
c_{n}=\frac{a_{n-1}-b_{n-1}}{2} \leq \frac{a_{n-1}}{2} \leq a_{n} \leq 2 a_{n+1},
$$

we have

$$
c_{n+1}=\frac{c_{n}^{2}}{4 a_{n+1}} \leq \frac{c_{n}}{2},
$$

and therefore the tail of the series is

$$
\sum_{n>m} 2^{n-1} c_{n}^{2} \leq \sum_{n>m} 2^{n-1}\left(2^{m+1-n} c_{m+1}\right)^{2}=2^{m+1} c_{m+1}^{2} .
$$

From this tail bound, truncating the series in (6.6) yields interval bounds for the ratio $E(x) / K(x)$, and hence $E(x)$ itself in light of the algorithm for $K(x)$ above.

### 6.5. Near the diagonals and their crossing

After removing factors that are obviously positive as discussed above, the kernels $L^{(d)}(x, y)$ and $\widetilde{L}^{\text {trunc }}(x, y)$ have denominator $(x-y)(1-x-y)$, and numerators that vanish at $x=y$ and $x=1-y$, as they must in order to be well defined on the interior of the unit square. We use Taylor expansions in one of the variables (along with rigorous interval bounds on partial derivatives, which are themselves expressible in terms of polynomials, logarithms, $E$, and $K$ ) to prove that the kernels are positive near the diagonals. For this purpose it is convenient to work with the coordinate system $(u, v)=(x-y, 1-x-y)$ and take partial derivatives in $u$ and $v$.

The most subtle point is the diagonal crossing point $(x, y)=\left(\frac{1}{2}, \frac{1}{2}\right)$. There both $u=x-y$ and $v=1-x-y$ vanish, and so $L^{(d)}(x, y)$ and $\widetilde{L}^{\text {trunc }}(x, y)$ can each be written in the form $\frac{f(u, v)}{u v}$, where $f(u, 0)=f(0, v)=0$ for all $u$ and $v$. To analyze these functions, we obtain bounds on their Taylor series coefficients by writing

$$
\frac{f(u, v)}{u v}=\int_{0}^{1} \int_{0}^{1} f^{(1,1)}(u s, v t) d s d t
$$

where $f^{(i, j)}(u, v)$ denotes $\left(\partial^{i} / \partial u^{i}\right)\left(\partial^{j} / \partial v^{j}\right) f(u, v)$, and hence

$$
\frac{\partial^{i}}{\partial u^{i}} \frac{\partial^{j}}{\partial v^{j}} \frac{f(u, v)}{u v}=\int_{0}^{1} \int_{0}^{1} s^{i} t^{j} f^{(i+1, j+1)}(u s, v t) d s d t .
$$

It follows that

$$
\left|\frac{\partial^{i}}{\partial u^{i}} \frac{\partial^{j}}{\partial v^{j}} \frac{f(u, v)}{u v}\right| \leq \frac{\max _{0 \leq s, t \leq 1}\left|f^{(i+1, j+1)}(u s, v t)\right|}{(i+1)(j+1)} .
$$

Interval arithmetic bounds on the derivatives then gives rigorous upper bounds on the error terms in the Taylor expansion, which can be used to show positivity close to $(x, y)=\left(\frac{1}{2}, \frac{1}{2}\right)$.

### 6.6. Near the edges

For the rest of this section, we reduce to the situation of $0<x, y \leq \frac{1}{2}$ by changing coordinates from $x$ to $1-x$ and from $y$ to $1-y$ as needed. The singularities at the edges come from logarithms as well as the logarithmic behavior of the elliptic integrals $E(z)$ and $K(z)$ near $z=1$ from (2.23). After substituting those formulas for $E$ and $K$, we arrive at a sum of powers of logarithms times holomorphic functions. We compute Taylor series for these holomorphic functions in the direction orthogonal to the edge in question, and use interval arithmetic in the tangential direction, while taking into account the Taylor coefficient bounds for special functions mentioned in the paragraph containing (6.5). On narrow strips near the edges we obtain a lower bound for $L^{(d)}(x, y)$ and $\widetilde{L}^{\text {trunc }}(x, y)$ as a linear or quadratic polynomial in the logarithm that is responsible for the singularity, whose positivity is straightforward to verify (e.g., using Sturm’s theorem or interval arithmetic).

### 6.7. The corners

The corners are intersections of three distinct singular curves. As in Section 6.6, we change coordinates if necessary so that the corner is at $(x, y)=(0,0)$. After substituting the formulas in (2.23), we obtain expressions for $L^{(d)}(x, y)$ and $\widetilde{L}^{\text {trunc }}(x, y)$ of the form

$$
\mathcal{H}(x, y)=\frac{1}{x-y} \sum_{i, j \geq 0} h_{i, j}(x, y) \log (x)^{i} \log (y)^{j}
$$

where the sum contains only finitely many terms and each coefficient function $h_{i, j}(x, y)$ is holomorphic in $\{x \in \mathbb{C}:|x|<1\} \times\{y \in \mathbb{C}:|y|<1\}$. In particular, these coefficient functions can be written in terms of $\log (1-u), E(u), K(u)$, and the functions $A_{j}(u)$ from (2.23) for $u=x$ and $u=y$.

Since the kernel $\mathcal{H}(x, y)$ is well defined on the diagonal, the sum in (6.7) must vanish there, but the individual coefficients $h_{i, j}(x, y)$ might not. To remedy this, we choose $\beta \in \mathbb{Z}$ and write

$$
\begin{aligned}
\mathcal{H}(x, y)= & \sum_{i, j \geq 0} \frac{\widetilde{h}_{i, j}(x, y)}{x-y} \log (x)^{i} \log (y)^{j} \\
& +\left(\frac{y}{x}\right)^{\beta} \sum_{i, j} h_{i, j}(x, x) \frac{\log (x)^{i} \log (y)^{j}}{x-y},
\end{aligned}
$$

with

$$
\widetilde{h}_{i, j}(x, y)=h_{i, j}(x, y)-\left(\frac{y}{x}\right)^{\beta} h_{i, j}(x, x),
$$

so that $\widetilde{h}_{i, j}(x, x)=0$ and therefore $\widetilde{h}_{i, j}(x, y) /(x-y)$ is holomorphic at $x=y$. This procedure is required in only one corner for $L^{(8)}(x, y)$ and $L^{(24)}(x, y)$ (with $\beta=0$ ), and one corner of $\widetilde{L}^{\text {trunc }}(x, y)$ (with $\beta=2$, in order to obtain better estimates).

Each function $\widetilde{h}_{i, j}(x, y)$ has a Taylor series expansion $\sum_{n, m \geq 0} b_{n, m} x^{n} y^{m}$ that vanishes on the diagonal. In other words,

$$
\sum_{n, m \geq 0} b_{n, m} y^{n} y^{m}=0,
$$

and therefore

$$
\frac{\widetilde{h}_{i, j}(x, y)}{x-y}=\sum_{n, m \geq 0} b_{n, m} \frac{x^{n} y^{m}-y^{n} y^{m}}{x-y}=\sum_{n, m \geq 0} b_{n, m}\left(x^{n-1}+x^{n-2} y+\cdots+y^{n-1}\right) y^{m}
$$

gives a series expansion of this ratio. The individual coefficients $b_{n, m}$ can be computed from the Taylor series of $\log (1-z), E(z), K(z)$, and $A_{j}(z)$, while at the same time the $5 \cdot 0.99^{-n}$ bound on the Taylor coefficients of these special functions gives an upper bound on all $b_{n, m}$. Computing a finite number of coefficients explicitly and using this upper bound on the rest, we obtain a rigorous lower bound on the first sum in (6.8).

When $h_{i, j}(x, x)$ is nonzero, direct computations show that it has a fairly simple form, from which its positivity for small values of $x$ is manifest. For example, $\widetilde{L}^{\text {trunc }}(x, y)$ has $h_{i, j}(x, x)$ nonzero only for one corner and two choices of indices $(i, j)$, where it equals

$$
(2-x)(x-1)^{4}(x+1)(1-2 x)\left(x^{2}-x+1\right)^{2} K(x)^{2}
$$

up to a positive constant factor (as well as the obviously positive factors that were removed from $L^{(d)}$ and $\widetilde{L}^{\text {trunc }}$ earlier, as mentioned above). Similar, and in fact simpler, formulas hold in all other cases, and direct computation shows that the second sum in (6.8), namely

$$
\sum_{i, j} h_{i, j}(x, x) \frac{\log (x)^{i} \log (y)^{j}}{x-y},
$$

can be rewritten as $(\log (y)-\log (x)) /(y-x)$ times an explicit, manifestly positive holomorphic function $d(x, y)$. From this we obtain a rigorous lower bound for $\mathcal{H}(x, y)$ for $0<x, y \leq \frac{1}{2}$, of the form

$$
\sum_{i, j} p_{i, j}(x, y) \log (x)^{i} \log (y)^{j}+d(x, y) \frac{\log (y)-\log (x)}{y-x}
$$

with $p_{i, j}(x, y) \in \mathbb{R}[x, y]$ coming from the Taylor series argument above. The coefficient functions $p_{i, j}(x, y)$ and $d(x, y)$ can all be approximated well on small regions using interval arithmetic, as can the quotient $(\log (y)-\log (x)) /(y-x)$. To obtain the positivity as both $x$ and $y$ approach zero, we found it efficient in situations where $d(x, y)$ vanishes identically and $p_{i, j}(0,0)=0$ to deduce lower bounds on (6.9) and similar expressions via lower bounds on gradients, for which interval arithmetic had better behavior. These arguments complete the proof of Proposition 6.1, and thus Theorem 1.4.

### 6.8. Computer implementation

Code to prove the inequalities needed for Proposition 6.1 is available from the MIT Libraries at https://hdl.handle. net/1721.1/141226. We provide two implementations, one via Mathematica notebooks \[55\] and the other via Sage code \[49\].

The Mathematica notebooks closely follow the techniques we have outlined in this section. They run for about a week on a 16-core server. Documentation is included in the notebooks, and we provide a README file that gives an overview of how to use the notebooks.

The Sage code is a revised and optimized version of the proof. The fundamental approach to treating the diagonals, edges, and corners remains the same, but instead of using the arithmetic-geometric mean algorithm from Section 6.4 to compute elliptic integrals, we instead expand all the functions we use as multivariate power series and derive bounds for the error introduced by truncation. These techniques and bounds are explained in the documentation provided with the code. The resulting calculations finish in less than an hour on a single core.

## 7. Generalizations and open questions

**Theorem 1.7** is ideally suited to proving universal optimality for $E_{8}$ and the Leech lattice, but the underlying analytic phenomena are not limited to 8 and 24 dimensions. Instead, it seems that the remarkable aspect of these dimensions is the existence of the lattices, while interpolation theorems may hold much more broadly.

Open Problem 7.1. Let $d$ and $k$ be positive integers. If $f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$ satisfies $f^{(j)}(\sqrt{k n})=\widehat{f}^{(j)}(\sqrt{k n})=0$ for all integers $n \geq 0$ and $0 \leq j<k$, then must $f$ vanish identically?

The answer is yes when $k=d=1$ by \[40, Corollary 1\], and it follows for $k=1$ and all dimensions using the techniques of \[40\] without much difficulty. It also holds when $(d, k)=(8,2)$ or $(d, k)=(24,2)$ by Theorem 1.7, and likely holds more broadly for $k=2$. As far as we know, interpolation theorems of this form would not lead to any optimality theorems in packing or energy minimization beyond $E_{8}$ and the Leech lattice.

The special nature of the interpolation points $\sqrt{2 n}$ plays an essential role in our proofs. For example, the functional equations

$$
F(\tau+2, x)-2 F(\tau+1, x)+F(\tau, x)=0
$$

and

$$
\widetilde{F}(\tau+2, x)-2 \widetilde{F}(\tau+1, x)+\widetilde{F}(\tau, x)=0
$$

encode algebraic properties of $\sqrt{2 n}$, without which we would be unable to construct the interpolation basis. This framework (i.e., Theorem 3.1) generalizes naturally to the interpolation points $\sqrt{k n}$ from Open Problem 7.1, with the corresponding functional equations using a $k$-th difference operator in $\tau$. However, our methods cannot apply to $k>2$ without serious modification.

There is no reason why interpolation theorems should be restricted to radii that are square roots of integers. We expect that far more is true, at the cost of giving up the algebraic structure behind our proofs. In particular, optimizing the linear programming bound for Gaussian energy seems to lead to interpolation formulas, except in low dimensions. Recall that the optimal functions for linear programming bounds seem to work as specified by the following conjecture, which is a variant of \[12, Section 7\] and \[14, Section 9\]:

**Conjecture 7.2**. Fix a dimension $d \geq 3$, density $\rho=1$, and $\alpha>0$. Then the optimal linear programming bound $\widehat{f}(0)-f(0)$ from Proposition 1.6 for the potential $p(r)=e^{-\alpha r^{2}}$ is achieved by some radial Schwartz function $f$, the radii $|x|$ for which $f(x)=e^{-\alpha|x|^{2}}$ are the same as the radii $|y|$ for which $\widehat{f}(y)=0$, they form a discrete, infinite set, and these radii do not depend on $\alpha$.

Note that at least one implication holds among the assertions of this conjecture: the radii at which $f(x)=e^{-\alpha|x|^{2}}$ must be the same as those for which $\widehat{f}(y)=0$ if all these radii are independent of $\alpha$, thanks to the duality symmetry from \[17, Section 6\].

Open Problem 7.3. Let $r_{1}, r_{2}, \ldots$ be the radii from Conjecture 7.2 for some $d$. For which $d$ is every $f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)$ uniquely determined by the values $f\left(r_{n}\right), f^{\prime}\left(r_{n}\right), \widehat{f}\left(r_{n}\right)$, and $\widehat{f}^{\prime}\left(r_{n}\right)$ for $n \geq 1$ through an interpolation formula?

Numerically constructing the interpolation basis seems to work about as well for general $d \geq 3$ as it does for $d=8$ or $d=24$, which suggests that interpolation holds for many or even all such $d$. In particular, simple variants of the algorithms from \[12\] and \[13\] yield interpolation formulas of this sort for all functions of the form $x \mapsto p\left(|x|^{2}\right) e^{-\pi|x|^{2}}$, where $p$ is a polynomial of degree at most some bound $N$. As $N$ grows, these interpolation formulas seem to converge to well-behaved limits when $d \geq 3$.

From an interpolation perspective, the numerical evidence suggests that these dimensions behave much like $d=8$ and $d=24$. On the other hand, we know of no simple description of the interpolation points $r_{1}, r_{2}, \ldots$ when $d \notin\{8,24\}$, and we are not aware of any point configurations in $\mathbb{R}^{d}$ that meet the optimal linear programming bounds in these cases. In other words, $d=8$ and $d=24$ differ both algebraically and geometrically from the other dimensions.

When $d \leq 2$, universally optimal configurations exist (conjecturally for $d=2$ ), but the radii $r_{1}, r_{2}, \ldots$ are more sparsely spaced, seemingly too much so to allow for an interpolation theorem. For $d=1$, we can in fact rule out an interpolation theorem corresponding to the point configuration $\mathbb{Z}$ :

**Lemma 7.4**. Radial Schwartz functions $f: \mathbb{R} \rightarrow \mathbb{R}$ are not uniquely determined by the values $f(n), f^{\prime}(n), \widehat{f}(n)$, and $\widehat{f}^{\prime}(n)$ for integers $n \geq 1$.

This lemma follows immediately from \[40, Theorem 2\], but for completeness we will give a simpler, direct proof.

> [!proof]- Proof
> Let $t$ be the tent function
>
> $$
> t(x)= \begin{cases}1-|x| & \text { if }|x| \leq 1, \text { and } \\ 0 & \text { otherwise }\end{cases}
> $$
>
> Then
>
> $$
> \widehat{t}(y)=\left(\frac{\sin \pi y}{\pi y}\right)^{2},
> $$
>
> which vanishes to second order at all nonzero integers. Now let $b$ be any even, smooth, nonnegative function with support contained in $\left[-\frac{1}{2}, \frac{1}{2}\right]$, and consider the convolution $f=b * t$. This function is smooth and compactly supported, and it is therefore a Schwartz function, whose Fourier transform $\widehat{f}=\widehat{b} \widehat{t}$ again vanishes to second order at all nonzero integers. Furthermore, $f$ vanishes to infinite order at all nonzero integers other than $\pm 1$, because its support is contained in \[-3/2, 3/2\]. If the interpolation property in the lemma statement held, then $f$ would be uniquely determined by $f(1)$ and $f^{\prime}(1)$. In other words, there would be just a two-dimensional space of functions of this form. Furthermore, those two dimensions would have to correspond to the support of $f$ and scalar multiplication. Thus, $f$ would be completely determined by the support and total integral of $b$. However, that is manifestly false: the value
>
> $$
> f(0)=\int_{-1}^{1} b(x)(1-|x|) d x
> $$
>
> is not determined by the support and integral of $b$. $\square$



The two-dimensional case is more difficult to analyze. If we scale the hexagonal lattice so that it has density 1, then the distances between the lattice points are given by

$$
(4 / 3)^{1 / 4} \sqrt{j^{2}+j k+k^{2}},
$$

where $j$ and $k$ range over the integers. Bernays \[2\] proved that as $N \rightarrow \infty$, the number of such distances between 0 and $N$ (counted without multiplicity) is asymptotic to

$$
\frac{C N^{2}}{\sqrt{\log N}}
$$

for some positive constant $C$. Thus, the distances in the hexagonal lattice are slightly sparser than those in $E_{8}$ or the Leech lattice, for which the corresponding counts of distinct distances are $N^{2} / 2+O(1)$. This sparsity suggests that the interpolation property might fail in $\mathbb{R}^{2}$, and numerical computations indicate that it does:

**Conjecture 7.5**. Let $r_{1}, r_{2}, \ldots$ be the positive real numbers of the form $(4 / 3)^{1 / 4} \sqrt{j^{2}+j k+k^{2}}$, where $j$ and $k$ are integers. Then radial Schwartz functions $f: \mathbb{R}^{2} \rightarrow \mathbb{R}$ are not uniquely determined by the values $f\left(r_{n}\right), f^{\prime}\left(r_{n}\right)$, $\widehat{f}\left(r_{n}\right)$, and $\widehat{f}^{\prime}\left(r_{n}\right)$ for integers $n \geq 1$.

Indeed, this conjecture has subsequently been proved by Sardari \[43\]. More generally, in each dimension we expect that interpolation fails whenever the sequence $r_{1}, r_{2}, \ldots$ contains only $o\left(N^{2}\right)$ elements between 0 and $N$ as $N \rightarrow \infty$, and perhaps even $(c+o(1)) N^{2}$ elements for some constant $c<\frac{1}{2}$. However, we have not explored this possibility thoroughly. Note that the interpolation property cannot depend solely on the asymptotic growth rate of the radii, because it is sensitive to deleting a single interpolation point. We have no characterization of when the interpolation property holds, and it is unclear just how sensitive it is. For example, does moving (but not removing) finitely many interpolation points preserve the interpolation property?

Cohn and Kumar \[14\] conjectured that the linear programming bounds are sharp in two dimensions and prove the universal optimality of the hexagonal lattice. There is strong numerical evidence in favor of this conjecture, and in fact the numerics converge far more quickly than in eight or twenty-four dimensions. However, it seems surprisingly difficult to prove that they converge to a sharp bound. Assuming Conjecture 7.5 holds, one cannot prove universal optimality in $\mathbb{R}^{2}$ via a straightforward adaptation of the interpolation strategy used in $\mathbb{R}^{8}$ and $\mathbb{R}^{24}$. Instead, a more sophisticated approach may be needed.

Despite Lemma 7.4, universal optimality in $\mathbb{R}^{1}$ can be proved using an interpolation theorem for a different function space, namely Shannon sampling for band-limited functions (see \[14, p. 142\]). Is it possible that universal optimality in $\mathbb{R}^{2}$ also corresponds to an interpolation theorem for some space of radial functions? That would establish a satisfying pattern, but we are unable to propose what the relevant function space might be.

## Acknowledgements

We are grateful to Ganesh Ajjanagadde, Andriy Bondarenko, Matthew de Courcy-Ireland, Bill Duke, Noam Elkies, Yuri Gurevich, Tom Hales, Mathieu Lewin, Ed Saff, Peter Sarnak, Sylvia Serfaty, Rich Schwartz, Sal Torquato, Ramarathnam Venkatesan, Akshay Venkatesh, and Don Zagier for helpful conversations. We also thank Princeton and the Institute for Advanced Study for hosting Viazovska during part of this work.

## References

- [1] N. Afkhami-Jeddi, H. Cohn, T. Hartman, D. de Laat, and A. Tajdini, Highdimensional sphere packing and the modular bootstrap, J. High Energy Phys. 2020, no. 12, Paper No. 066, 44 pp. https://doi.org/10.1007/jhep12(2020)066arXiv:2006.02560

- [2] P. Bernays, Über die Darstellung von positiven, ganzen Zahlen durch die primitiven, binären quadratischen Formen einer nicht-quadratischen Diskriminante, dissertation, Göttingen, 1912. https://resolver.sub.uni-goettingen.de/purl?PPN313341249

- [3] X. Blanc and M. Lewin, The crystallization conjecture: a review, EMS Surv. Math. Sci. 2 (2015), no. 2, 225-306. https://doi.org/10.4171/EMSS/13 arXiv:1504.01153

- [4] J. Borwein and P. Borwein, Pi and the AGM: A Study in Analytic Number Theory and Computational Complexity, Canadian Mathematical Society Series of Monographs and Advanced Texts 4, John Wiley & Sons, Inc., New York, 1998.

- [5] M. Bowick and L. Giomi, Two-dimensional matter: order, curvature and defects, Adv. in Phys. 58 (2009), no. 5, 449-563. https://doi.org/10.1080/00018730903043166 arXiv:0812.3064

- [6] P. Chiu, Height of flat tori, Proc. Amer. Math. Soc. 125 (1997), no. 3, 723-730. https://doi.org/10.1090/S0002-9939-97-03872-0

- [7] Y. Choie and M. H. Lee, Quasimodular forms and Jacobi-like forms, Math. Z. 280 (2015), no. 3-4, 643-667. https://doi.org/10.1007/s00209-015-1441-8

- [8] H. Cohen and F. Strömberg, Modular Forms: A Classical Approach, Graduate Studies in Mathematics 179, American Mathematical Society, Providence, RI, 2017.

- [9] H. Cohn, Order and disorder in energy minimization, in Proceedings of the International Congress of Mathematicians (Hyderabad, August 19-27, 2010) (R. Bhatia, A. Pal, G. Rangarajan, V. Srinivas, and M. Vanninathan, eds.), Volume IV, pp. 2416-2443, Hindustan Book Agency, New Delhi, 2010. https://doi.org/10.1142/9789814324359_0152 arXiv:1003.3053

- [10] H. Cohn, A conceptual breakthrough in sphere packing, Notices Amer. Math. Soc. 64 (2017), no. 2, 102-115. https://doi.org/10.1090/noti1474 arXiv:1611.01685

- [11] H. Cohn and M. de Courcy-Ireland, The Gaussian core model in high dimensions, Duke Math. J. 167 (2018), no. 13, 2417-2455. https://doi.org/10.1215/00127094-2018-0018 arXiv:1603.09684

- [12] H. Cohn and N. Elkies, New upper bounds on sphere packings I, Ann. of Math. (2) 157 (2003), no. 2, 689-714. https://doi.org/10.4007/annals.2003.157.689arXiv:math/0110009

- [13] H. Cohn and F. Gonçalves, An optimal uncertainty principle in twelve dimensions via modular forms, Invent. Math. 217 (2019), no. 3, 799-831. https://doi.org/10.1007/s00222-019-00875-4 arXiv:1712.04438

- [14] H. Cohn and A. Kumar, Universally optimal distribution of points on spheres, J. Amer. Math. Soc. 20 (2007), no. 1, 99-148. https://doi.org/10.1090/S0894-0347-06-00546-7 arXiv:math/0607446

<!-- -->

- [15] H. Cohn, A. Kumar, S. D. Miller, D. Radchenko, and M. Viazovska, The sphere packing problem in dimension 24, Ann. of Math. (2) 185 (2017), no. 3, 1017-1033. https://doi.org/10.4007/annals.2017.185.3.8 arXiv:1603.06518

- [16] H. Cohn, A. Kumar, and A. Schürmann, Ground states and formal duality relations in the Gaussian core model, Phys. Rev. E (3) 80 (2009), no. 6, 061116, 7 pp. https://doi.org/10.1103/PhysRevE.80.061116 arXiv:0911.2169

- [17] H. Cohn and S. D. Miller, Some properties of optimal functions for sphere packing in dimensions 8 and 24, preprint, 2016. arXiv:1603.04759

- [18] J. H. Conway and N. J. A. Sloane, Sphere Packings, Lattices and Groups, third edition, Grundlehren der Mathematischen Wissenschaften 290, Springer, New York, 1999. https://doi.org/10.1007/978-1-4757-6568-7

- [19] W. Duke, Ö. Imamoḡlu, and Á. Tóth, Cycle integrals of the $j$-function and mock modular forms, Ann. of Math. (2) 173 (2011), no. 2, 947-981. https://doi.org/10.4007/annals.2011.173.2.8

- [20] W. Duke and P. Jenkins, On the zeros and coefficients of certain weakly holomorphic modular forms, Pure Appl. Math. Q. 4 (2008), no. 4, 1327-1340. https://doi.org/10.4310/PAMQ.2008.v4.n4.a15

- [21] F. Dyson, Birds and frogs, Notices Amer. Math. Soc. 56 (2009), no. 2, 212-223.

- [22] W. Ebeling, Lattices and Codes: A Course Partially Based on Lectures by Friedrich Hirzebruch, third edition, Advanced Lectures in Mathematics, Springer Spektrum, Wiesbaden, 2013. https://doi.org/10.1007/978-3-658-00360-9

- [23] M. Eichler, Grenzkreisgruppen und kettenbruchartige Algorithmen, Acta Arith. 11 (1965), 169-180. https://doi.org/10.4064/aa-11-2-169-180

- [24] M. Eichler and D. Zagier, The Theory of Jacobi Forms, Progress in Mathematics 55, Birkhäuser Boston, Inc., Boston, MA, 1985. https://doi.org/10.1007/978-1-4684-9162-3

- [25] L. Grafakos and G. Teschl, On Fourier transforms of radial functions and distributions, J. Fourier Anal. Appl. 19 (2013), no. 1, 167-179. https://doi.org/10.1007/s00041-012-9242-5 arXiv:1112.5469

- [26] D. P. Hardin, E. B. Saff, and B. Simanek, Periodic discrete energy for long-range potentials, J. Math. Phys. 55 (2014), no. 12, 123509, 27 pp. https://doi.org/10.1063/1.4903975 arXiv:1403.7505

- [27] J. R. Higgins, Five short stories about the cardinal series, Bull. Amer. Math. Soc. (N.S.) 12 (1985), no. 1, 45-89. https://doi.org/10.1090/S0273-0979-1985-15293-0

- [28] H. Iwaniec, Topics in classical automorphic forms, Graduate Studies in Mathematics 17, American Mathematical Society, Providence, RI, 1997. https://doi.org/10.1090/gsm/017

- [29] N. K. Johnson-McDaniel, A dimensionally continued Poisson summation formula, J. Fourier Anal. Appl. 18 (2012), no. 2, 367-385. https://doi.org/10.1007/s00041-011-9207-0 arXiv:1011.3790

- [30] M. Kaneko and D. Zagier, A generalized Jacobi theta function and quasimodular forms, in The Moduli Space of Curves (R. Dijkgraaf, C. Faber, and G. van der Geer, eds.), pp. 165-172, Progress in Mathematics 129, Birkhäuser Boston, Inc., Boston, MA, 1995. https://doi.org/10.1007/978-1-4612-4264-2_6

<!-- -->

- [31] M. I. Knopp, Some new results on the Eichler cohomology of automorphic forms, Bull. Amer. Math. Soc. 80 (1974), no. 4, 607-632. https://doi.org/10.1090/S0002-9904-1974-13520-2

- [32] N. Lev and A. Olevskii, Quasicrystals and Poisson’s summation formula, Invent. Math. 200 (2015), no. 2, 585-606. https://doi.org/10.1007/s00222-014-0542-zarXiv:1312.6884

- [33] C. N. Likos, Effective interactions in soft condensed matter physics, Phys. Rep. 348 (2001), no. 4-5, 267-439. https://doi.org/10.1016/S0370-1573(00)00141-1

- [34] A. A. Markov, Theory of Algorithms (Russian), Trudy Mat. Inst. Steklov. 42, Acad. Sci. USSR, Moscow, 1954, http://mi.mathnet.ru/eng/tm1178; English translation in Theory of Algorithms, Israel Program for Scientific Translations, Jerusalem, 1961.

- [35] H. McKean and V. Moll, Elliptic Curves: Function Theory, Geometry, Arithmetic, Cambridge University Press, Cambridge, 1997. https://doi.org/10.1017/CBO9781139174879

- [36] H. L. Montgomery, Minimal theta functions, Glasgow Math. J. 30 (1988), no. 1, 75-85. https://doi.org/10.1017/S0017089500007047

- [37] R. E. Moore, R. B. Kearfott, and M. J. Cloud, Introduction to Interval Analysis, Society for Industrial and Applied Mathematics, Philadelphia, PA, 2009. https://doi.org/10.1137/1.9780898717716

- [38] F. W. J. Olver, D. W. Lozier, R. F. Boisvert, and C. W. Clark, eds., NIST Handbook of Mathematical Functions, National Institute of Standards and Technology, U.S. Department of Commerce, Washington, DC and Cambridge University Press, Cambridge, 2010. https://dlmf.nist.gov/

- [39] B. Osgood, R. Phillips, and P. Sarnak, Extremals of determinants of Laplacians, J. Funct. Anal. 80 (1988), no. 1, 148-211. https://doi.org/10.1016/0022-1236(88)90070-5

- [40] D. Radchenko and M. Viazovska, Fourier interpolation on the real line, Publ. Math. Inst. Hautes Études Sci. 129 (2019), 51-81. https://doi.org/10.1007/s10240-018-0101-z arXiv:1701.00265.

- [41] D. Ruelle, Statistical Mechanics: Rigorous Results, reprint of the 1989 edition, World Scientific Publishing Co., Inc., River Edge, NJ; Imperial College Press, London, 1999. https://doi.org/10.1142/4090

- [42] S. S. Ryshkov, On the question of final $\zeta$-optimality of lattices providing the closest lattice packing of $n$-dimensional spheres (Russian), Sibirsk. Mat. Ž. 14 (1973), no. 5, 1065-1075; English translation in Siberian Math. J. 14 (1973), no. 5, 743-750. https://doi.org/10.1007/BF00969911

- [43] N. T. Sardari, Higher Fourier interpolation on the plane, preprint, 2021. arXiv:2102.08753

- [44] P. Sarnak and A. Strömbergsson, Minima of Epstein’s zeta function and heights of flat tori, Invent. Math. 165 (2006), no. 1, 115-151. https://doi.org/10.1007/s00222-005-0488-2

- [45] S. L. Segal, Nine Introductions in Complex Analysis, revised edition, North-Holland Mathematical Studies 208, Elsevier Science B.V., Amsterdam, 2008.

<!-- -->

- [46] J.-P. Serre, A Course in Arithmetic, Graduate Texts in Mathematics 7, Springer, New York, 1973. https://doi.org/10.1007/978-1-4684-9884-4

- [47] B. Simon, Fifteen problems in mathematical physics, in Perspectives in Mathematics: Anniversary of Oberwolfach 1984 (W. Jäger, J. Moser, and R. Remmert, eds.), pp. 423-454, Birkhäuser Verlag, Basel, 1984.

- [48] B. Simon, Convexity: An Analytic Viewpoint, Cambridge Tracts in Mathematics 187, Cambridge University Press, Cambridge, 2011. https://doi.org/10.1017/CBO9780511910135

- [49] W. A. Stein et al., Sage Mathematics Software (Version 9.5), The Sage Development Team, 2022, https://www.sagemath.org.

- [50] F. H. Stillinger, Phase transitions in the Gaussian core system, J. Chem. Phys. 65 (1976), no. 10, 3968-3974. https://doi.org/10.1063/1.432891

- [51] F. Theil, A proof of crystallization in two dimensions, Comm. Math. Phys. 262 (2006), no. 1, 209-236. https://doi.org/10.1007/s00220-005-1458-7

- [52] W. J. Ventevogel and B. R. A. Nijboer, On the configuration of systems of interacting particles with minimum potential energy per particle, Phys. A 98 (1979), no. 1-2, 274-288. https://doi.org/10.1016/0378-4371(79)90178-X

- [53] M. S. Viazovska, The sphere packing problem in dimension 8, Ann. of Math. (2) 185 (2017), no. 3, 991-1015. https://doi.org/10.4007/annals.2017.185.3.7arXiv:1603.04246

- [54] E. T. Whittaker and G. N. Watson, A Course of Modern Analysis, reprint of the fourth edition, Cambridge Mathematical Library, Cambridge University Press, Cambridge, 1996. https://doi.org/10.1017/CBO9780511608759

- [55] Wolfram Research, Inc., Mathematica (Version 11.1.1), Champaign, IL, 2017.

- [56] V. A. Yudin, The minimum of potential energy of a system of point charges (Russian), Diskret. Mat. 4 (1992), no. 2, 115-121; English translation in Discrete Math. Appl. 3 (1993), no. 1, 75-81. https://doi.org/10.1515/dma.1993.3.1.75

- [57] D. Zagier, Elliptic modular forms and their applications, in The 1-2-3 of Modular Forms (K. Ranestad, ed.), pp. 1-103, Universitext, Springer, Berlin, 2008. https://doi.org/10.1007/978-3-540-74119-0_1

- Microsoft Research New England, Cambridge, MA, USA E-mail: cohn@microsoft.com

- Stony Brook University, Stony Brook, NY, USA E-mail: thenav@gmail.com

- Rutgers University, Piscataway, NJ, USA E-mail: miller@math.rutgers.edu

- Max Planck Institute for Mathematics, Bonn, Germany E-mail: danradchenko@gmail.com

- École Polytechnique Fédérale de Lausanne, Lausanne, Switzerland E-mail: viazovska@gmail.com
