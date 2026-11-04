\title{
Universal optimality of the \(E_{8}\) and Leech lattices and interpolation formulas
}

\author{
By Henry Cohn, Abhinav Kumar, Stephen D. Miller, Danylo Radchenko, and Maryna Viazovska
}

\begin{abstract}
We prove that the \(E_{8}\) root lattice and the Leech lattice are universally optimal among point configurations in Euclidean spaces of dimensions 8 and 24, respectively. In other words, they minimize energy for every potential function that is a completely monotonic function of squared distance (for example, inverse power laws or Gaussians), which is a strong form of robustness not previously known for any configuration in more than one dimension. This theorem implies their recently shown optimality as sphere packings, and broadly generalizes it to allow for long-range interactions.

The proof uses sharp linear programming bounds for energy. To construct the optimal auxiliary functions used to attain these bounds, we prove a new interpolation theorem, which is of independent interest. It reconstructs a radial Schwartz function \(f\) from the values and radial derivatives of \(f\) and its Fourier transform \(\widehat{f}\) at the radii \(\sqrt{2 n}\) for integers \(n \geq 1\) in \(\mathbb{R}^{8}\) and \(n \geq 2\) in \(\mathbb{R}^{24}\). To prove this theorem, we construct an interpolation basis using integral transforms of quasimodular forms, generalizing Viazovska's work on sphere packing and placing it in the context of a more conceptual theory.
\end{abstract}

\section*{Contents}
1. Introduction ..... 2
2. Preliminaries and background on modular forms ..... 19
3. Functional equations and the group algebra \(\mathbb{C}\left[\mathrm{PSL}_{2}(\mathbb{Z})\right]\) ..... 28
4. Solutions of functional equations and modular form kernels ..... 43
5. Proof of the interpolation formula ..... 63

\footnotetext{
Miller's research was supported by National Science Foundation grants CNS-1526333 and CNS-1815562, and Viazovska's research was supported by Swiss National Science Foundation project 184927. The authors thank the Rutgers Office of Advanced Research Computing for their computational support and resources.
© 2022 by the authors. This paper may be reproduced, in its entirely, for noncommercial purposes.
}
6. Positivity of kernels and universal optimality ..... 81
7. Generalizations and open questions ..... 93
Acknowledgements ..... 96
References ..... 97

\section*{1. Introduction}

What is the best way to arrange a discrete set of points in \(\mathbb{R}^{d}\) ? Of course the answer depends on the objective: there are many different ways to measure the quality of a configuration for interpolation, quadrature, discretization, error correction, or other problems. A configuration that is optimal for one purpose will often be good for others, but usually not optimal for them as well. Those that optimize many different objectives simultaneously play a special role in mathematics. In this paper, we prove a broad optimality theorem for the \(E_{8}\) and Leech lattices, via a new interpolation formula for radial Schwartz functions. Our results help characterize the exceptional nature of these lattices. (See [22] and [18] for their definitions and basic properties.)
1.1. Potential energy minimization. One particularly fruitful family of objectives to optimize is energy under different potential functions. Given a potential function \(p:(0, \infty) \rightarrow \mathbb{R}\), we define the potential energy of a finite subset \(\mathcal{C}\) of \(\mathbb{R}^{d}\) to be
\[
\sum_{\substack{x, y \in \mathcal{C} \\ x \neq y}} p(|x-y|),
\]
where \(|\cdot|\) is the Euclidean norm (note that we include each pair of points twice, which differs from the convention in physics). Our primary interest is in infinite sets \(\mathcal{C}\), for which potential energy requires renormalization because the double sum often diverges. Define a point configuration, or just configuration, \(\mathcal{C}\) to be a nonempty, discrete, closed subset of \(\mathbb{R}^{d}\) (i.e., every ball in \(\mathbb{R}^{d}\) contains only finitely many points of \(\mathcal{C}\) ). We say \(\mathcal{C}\) has density \(\rho\) if
\[
\lim _{r \rightarrow \infty} \frac{\left|\mathcal{C} \cap B_{r}^{d}(0)\right|}{\operatorname{vol}\left(B_{r}^{d}(0)\right)}=\rho,
\]
where \(B_{r}^{d}(0)\) denotes the closed ball of radius \(r\) about 0 in \(\mathbb{R}^{d}\). For such a set, we can renormalize the energy by considering the average energy per particle, as follows.

Definition 1.1. Let \(p:(0, \infty) \rightarrow \mathbb{R}\) be any function. The lower \(p\)-energy of a point configuration \(\mathcal{C}\) in \(\mathbb{R}^{d}\) is
\[
E_{p}(\mathcal{C}):=\liminf _{r \rightarrow \infty} \frac{1}{\left|\mathcal{C} \cap B_{r}^{d}(0)\right|} \sum_{\substack{x, y \in \mathcal{C} \cap B_{r}^{d}(0) \\ x \neq y}} p(|x-y|) .
\]
If the limit of the above quantity exists, and not just its limit inferior, then we call \(E_{p}(\mathcal{C})\) the \(p\)-energy of \(\mathcal{C}\) (and say that its \(p\)-energy exists). We allow the possibility that the energy may be \(\pm \infty\).

The simplest case is when the configuration is a lattice \(\Lambda\), i.e., the \(\mathbb{Z}\)-span of a basis of \(\mathbb{R}^{d}\). In that case, it has density
\[
\frac{1}{\operatorname{vol}\left(\mathbb{R}^{d} / \Lambda\right)}
\]
and \(p\)-energy
\[
\sum_{x \in \Lambda \backslash\{0\}} p(|x|),
\]
assuming this sum is absolutely convergent. More generally, a periodic configuration is the union of finitely many orbits under the translation action of some lattice, i.e., the union of pairwise disjoint translates \(\Lambda+v_{j}\) of a lattice \(\Lambda\), with \(1 \leq j \leq N\). Such a configuration has density
\[
\frac{N}{\operatorname{vol}\left(\mathbb{R}^{d} / \Lambda\right)}
\]
and \(p\)-energy
\[
\frac{1}{N} \sum_{j, k=1}^{N} \sum_{x \in \Lambda \backslash\left\{v_{k}-v_{j}\right\}} p\left(\left|x+v_{j}-v_{k}\right|\right),
\]
again assuming absolute convergence. Many important configurations are periodic, but others are not, and we do not assume periodicity in our main theorems.

Typically we take the potential function \(p\) to be decreasing, and we envision the points of \(\mathcal{C}\) as particles subject to a repulsive force. Our framework is purely classical and does not incorporate quantum effects; thus, we should not think of the particles as atoms. However, classical models have other applications [5], such as describing mesoscale materials. Our goal is then to arrange these particles so as to minimize their \(p\)-energy, subject to maintaining
a fixed density. \({ }^{1}\) More precisely, we compare with the lower \(p\)-energies of other configurations:

Definition 1.2. Let \(\mathcal{C}\) be a point configuration in \(\mathbb{R}^{d}\) with density \(\rho\), where \(\rho>0\), and let \(p:(0, \infty) \rightarrow \mathbb{R}\) be any function. We say that \(\mathcal{C}\) minimizes energy for \(p\) if its \(p\)-energy \(E_{p}(\mathcal{C})\) exists and every configuration in \(\mathbb{R}^{d}\) of density \(\rho\) has lower \(p\)-energy at least \(E_{p}(\mathcal{C})\). We also call \(\mathcal{C}\) a ground state for \(p\).

In certain contrived cases it is easy to determine the minimal energy. For example, if \(p\) vanishes at the square roots of positive integers and is nonnegative elsewhere, then \(\mathbb{Z}^{d}\) clearly minimizes \(p\)-energy. However, rigorously determining ground states seems hopelessly difficult in general, because of the complexity of analyzing long-range interactions. This issue arises in physics and materials science as the crystallization problem [3, 47]: how can we understand why particles so often arrange themselves periodically at low temperatures? Even the simplest mathematical models of crystallization are enormously subtle, and surprisingly little has been proved about them.

Two important classes of potential functions are inverse power laws \(r \mapsto\) \(1 / r^{s}\) with \(s>0\) and Gaussians \(r \mapsto e^{-\alpha r^{2}}\) with \(\alpha>0\). Inverse power laws are special because they are homogeneous, which implies that their ground states are scale-free: if \(\mathcal{C}\) is a ground state in \(\mathbb{R}^{d}\) with density 1, then \(\rho^{-1 / d} \mathcal{C}\) is a ground state with density \(\rho\). Gaussians lack this property, and the shape of their ground states may depend on density (see, for example, [16]). In applications, Gaussian potential functions are typically used to approximate effective potential functions for more complex materials. For example, for a dilute solution of polymer chains in an athermal solvent, Gaussians describe the effective interaction between the centers of mass of the polymers (see Sections 3.4 and 3.5 of [33]). Point particles with Gaussian interactions are known as the Gaussian core model in physics [50].

Both inverse power laws and Gaussians arise naturally in number theory (see, for example, [36] and [44]). Given a lattice \(\Lambda\) in \(\mathbb{R}^{d}\), its Epstein zeta

\footnotetext{
\({ }^{1}\) Fixing the density prevents the particles from minimizing energy by receding to infinity. If fixing the density seems unphysical, we could instead impose a chemical potential that penalizes decreasing the density of the configuration, to account for exchange with the external environment. That turns out to be equivalent, in the sense that one can achieve any desired density by choosing an appropriate chemical potential. Specifically, the chemical potential is a Lagrange multiplier that converts the density-constrained optimization problem to an unconstrained problem. This approach is called the grand canonical ensemble, and it is typically set up for finite systems before taking a thermodynamic limit. See, for example, Section 1.2.1(c) and Theorem 3.4.6 in [41].
}
function is defined by
\[
\zeta_{\Lambda}(s)=\sum_{x \in \Lambda \backslash\{0\}} \frac{1}{|x|^{2 s}}
\]
for \(\operatorname{Re}(s)>d / 2\) (and by analytic continuation for all \(s\) except for a pole at \(s=d / 2\) ), and its theta series is defined by
\[
\Theta_{\Lambda}(z)=\sum_{x \in \Lambda} e^{\pi i z|x|^{2}}
\]
for \(\operatorname{Im}(z)>0\). Then the energy of \(\Lambda\) under \(r \mapsto 1 / r^{s}\) is \(\zeta_{\Lambda}(s / 2)\) when \(s>d\), while its energy under \(r \mapsto e^{-\alpha r^{2}}\) is \(\Theta_{\Lambda}(i \alpha / \pi)-1\). In other words, minimizing energy among lattices amounts to seeking extreme values for number-theoretic special functions. The restriction to lattices makes this problem much more tractable than the crystallization problem, but it remains difficult. The answer is known in certain special cases, such as sufficiently large \(s\) when \(d \leq 8\) (see [42]), but the only cases in which the answer was previously known for all \(s\) and \(\alpha\) were one or two dimensions [36].

Energy minimization also generalizes the sphere packing problem in \(\mathbb{R}^{d}\), in which we wish to maximize the minimal distance between neighboring particles while fixing the particle density. (Centering non-overlapping spheres at the particles then yields a densest sphere packing.) One simple way to see why is to pick a constant \(r_{0}\) and use the potential function
\[
p(r)= \begin{cases}0 & \text { if } r \geq r_{0}, \text { and } \\ 1 & \text { if } 0<r<r_{0} .\end{cases}
\]
Then the \(p\)-energy of a periodic configuration vanishes if and only if the configuration has minimal distance at least \(r_{0}\). More generally, we can use a steep potential function such as \(r \mapsto 1 / r^{s}\) with \(s\) large (or, similarly, \(r \mapsto e^{-\alpha r^{2}}\) with \(\alpha\) large). As \(s \rightarrow \infty\), the contribution to energy from short distances becomes increasingly important, and in the limit minimizing energy requires maximizing the minimal distance. In many cases, the ground state will be slightly distorted at any finite \(s\), compared with the limit as \(s \rightarrow \infty\). For example, that seems to happen in five or seven dimensions [16]. However, the \(E_{6}\) root lattice in \(\mathbb{R}^{6}\) appears to minimize energy for all sufficiently large \(s\), provably among lattices [42] and perhaps among all configurations [16].
1.2. Universal optimality. In contrast to the sphere packing problem, even one-dimensional energy minimization is not easy to analyze. Ventevogel and Nijboer [52] proved that the integer lattice \(\mathbb{Z}\) in \(\mathbb{R}\) minimizes energy for every completely monotonic function of squared distance, i.e., every function of the form \(r \mapsto g\left(r^{2}\right)\) with \(g\) completely monotonic. Recall that a function \(g:(0, \infty) \rightarrow \mathbb{R}\) is completely monotonic if it is infinitely differentiable and satisfies the inequalities \((-1)^{k} g^{(k)} \geq 0\) for all \(k \geq 0\). In other words, \(g\) is
nonnegative, weakly decreasing, convex, and so on. For example, inverse power laws are completely monotonic, as are decreasing exponential functions. By Bernstein's theorem [48, Theorem 9.16], every completely monotonic function \(g:(0, \infty) \rightarrow \mathbb{R}\) can be written as a convergent integral
\[
g(r)=\int e^{-\alpha r} d \mu(\alpha)
\]
for some measure \(\mu\) on \([0, \infty)\). Equivalently, the completely monotonic functions of squared distance are the cone spanned by the Gaussians and the constant function 1. For example, inverse power laws can be obtained via
\[
\frac{1}{r^{s}}=\int_{0}^{\infty} e^{-\alpha r^{2}} \frac{\alpha^{s / 2-1}}{\Gamma(s / 2)} d \alpha
\]
with \(s>0\). By contrast, Ventevogel and Nijboer showed that \(\mathbb{Z}\) does not minimize energy for the potential function \(r \mapsto 1 /\left(16+r^{4}\right)\), which is not a completely monotonic function of squared distance.

It follows from Bernstein's theorem that if a periodic configuration is a ground state for every Gaussian, then the same is true for every completely monotonic function of squared distance (by monotone convergence, because the potential is an increasing limit of weighted sums of finitely many Gaussians). Following Cohn and Kumar [14], who gave a different proof of optimality in one dimension, we call such a configuration universally optimal:

Definition 1.3. Let \(\mathcal{C}\) be a point configuration in \(\mathbb{R}^{d}\) with density \(\rho\), where \(\rho>0\). We say \(\mathcal{C}\) is universally optimal if it minimizes \(p\)-energy whenever \(p:(0, \infty) \rightarrow \mathbb{R}\) is a completely monotonic function of squared distance.

Note that the role of density in this definition is purely bookkeeping. If \(\mathcal{C}\) is a universal optimum in \(\mathbb{R}^{d}\) with density 1 , then \(\rho^{-1 / d} \mathcal{C}\) is a universal optimum with density \(\rho\) for any \(\rho>0\), because the set of completely monotonic functions is invariant under rescaling the input variable. We can also reformulate universal optimality by fixing a Gaussian and varying the density: a periodic configuration \(\mathcal{C}\) in \(\mathbb{R}^{d}\) with density 1 is universally optimal if and only if for every \(\rho>0\), the configuration \(\rho^{-1 / d} \mathcal{C}\) is a ground state for \(r \mapsto e^{-\pi r^{2}}\). This perspective on the Gaussian core model is common in the physics literature, such as [50], because varying the density of particles governed by a fixed interaction is a common occurrence in physics, while changing how they interact is more exotic.

It might seem more natural to use completely monotonic functions of distance, rather than squared distance, but squared distance turns out to be a better choice (for example, in allowing Gaussians). One can check that every completely monotonic function of distance is also a completely monotonic
function of squared distance; equivalently, if \(r \mapsto g\left(r^{2}\right)\) is completely monotonic, then so is \(g\) itself. \({ }^{2}\) Thus, using squared distance strengthens the definition.

When a configuration is universally optimal, it has an extraordinary degree of robustness: it remains optimal for a broad range of potential functions, rather than depending on the specific potential. Numerical studies of energy minimization indicate that universal optima are rare [16], and this special property highlights their importance across different fields.

Before the present paper, no examples of universal optima in \(\mathbb{R}^{d}\) with \(d>1\) had been rigorously proved. In fact, for \(d>1\) no proof was known of a ground state for any inverse power law or similarly natural repulsive potential function. The most noteworthy theorem we are aware of along these lines is a proof by Theil [51] of crystallization for certain Lennard-Jones-type potentials in \(\mathbb{R}^{2}\). However, the potentials analyzed by Theil are attractive at long distances, and the proof makes essential use of this attraction.

Despite the lack of proof, the \(A_{2}\) root lattice (i.e., the hexagonal lattice) is almost certainly universally optimal in \(\mathbb{R}^{2}\). It is known to be universally optimal among lattices [36], and proving its universal optimality in full generality is an important open problem.

The case of three dimensions is surprisingly tricky even to describe. For the potential function \(r \mapsto e^{-\pi r^{2}}\), the appropriately scaled face-centered cubic lattice is widely conjectured to be optimal among lattices of density \(\rho\) as long as \(\rho \leq 1\), while the body-centered cubic lattice is conjectured to be optimal when \(\rho \geq 1\). At density 1, they have the same energy by Poisson summation, because they are dual to each other. However, one can sometimes lower the energy by moving beyond lattices: Stillinger [50] applied Maxwell's double tangent construction to obtain a small neighborhood around density 1, namely (0.99899854 . . . , 1.00100312 . . .), in which phase coexistence between these lattices improves upon both of them by a small amount. Specifically, at density 1 phase coexistence lowers the energy by approximately 0.0004\%, in a way that seemingly cannot be achieved exactly by any periodic configuration. Thus, the behavior of the Gaussian core model in three dimensions is more complex than one might expect from the case of lattices. Even guessing the ground states on the basis of simulations is far from straightforward, and proofs seem to be well beyond present-day mathematics.

In contrast, we completely resolve the cases of eight and twenty-four dimensions, as conjectured in [14]:

\footnotetext{
\({ }^{2}\) That is, if \(p\) is completely monotonic on \((0, \infty)\), then so is \(r \mapsto p\left(r^{1 / 2}\right)\). More generally, if \(p\) and \(q^{\prime}\) are both completely monotonic functions, then so is the composition \(p \circ q\). The reason is that if one computes the \(k\)-th derivative \((p \circ q)^{(k)}\), for example using Faà di Bruno's formula, then each term has sign \((-1)^{k}\), as desired.
}

Theorem 1.4. The \(E_{8}\) root lattice and the Leech lattice are universally optimal in \(\mathbb{R}^{8}\) and \(\mathbb{R}^{24}\), respectively. Furthermore, they are unique among periodic configurations, in the following sense. Let \(\mathcal{C}\) be \(E_{8}\) or the Leech lattice, and let \(\mathcal{C}^{\prime}\) be any periodic configuration in the same dimension with the same density. If there exists a completely monotonic function of squared distance \(p\) such that \(E_{p}\left(\mathcal{C}^{\prime}\right)=E_{p}(\mathcal{C})<\infty\), then \(\mathcal{C}^{\prime}\) is isometric to \(\mathcal{C}\).

Of course, the uniqueness assertion cannot hold among all configurations, because removing a single particle changes neither the density nor the energy. Uniqueness also trivially fails when \(p\) decays slowly enough that \(E_{p}(\mathcal{C})=\) \(\infty\), because universal optimality then implies that \(E_{p}\left(\mathcal{C}^{\prime}\right)=\infty\) for every \(\mathcal{C}^{\prime}\). One could attempt to renormalize a divergent potential (analogously to the analytic continuation of the Epstein zeta function), but we will not address that possibility. See [26] and [44] for more information about renormalization.

Even for lattices, Theorem 1.4 has numerous consequences, including extreme values of the theta and Epstein zeta functions. For another application, consider a flat torus \(T=\mathbb{R}^{d} / \Lambda\), where \(\Lambda\) is a lattice in \(\mathbb{R}^{d}\). The height of \(T\) is a regularization of \(-\log \operatorname{det} \Delta_{T}\), where \(\Delta_{T}\) is the Laplacian on \(T\) (see [6] or [44]). If \(T\) has volume 1, then the height is a constant depending only on \(d\) plus
\[
\lim _{s \rightarrow d / 2}\left(\pi^{-d / 2} \Gamma(d / 2) \zeta_{\Lambda}(s)-\frac{1}{s-d / 2}\right),
\]
by Theorem 2.3 in [6]. Thus, if \(\Lambda\) is universally optimal, then \(T\) minimizes height among all flat \(d\)-dimensional tori of fixed volume. The minimal height was previously known only when \(d=1\) (trivial), \(d=2\) (due to Osgood, Phillips, and Sarnak [39]), and \(d=3\) (due to Sarnak and Strömbergsson [44]), to which we can now add \(d=8\) and \(d=24\), as conjectured in [44]:

Corollary 1.5. Let \(d\) be 8 or 24, and let \(\Lambda_{d}\) be \(E_{8}\) or the Leech lattice, accordingly. Among all lattices \(\Lambda\) in \(\mathbb{R}^{d}\) with determinant 1 , the minimum value of \(\zeta_{\Lambda}(s)\) for each \(s \in(0, \infty) \backslash\{d / 2\}\) is achieved when \(\Lambda=\Lambda_{d}\), as is the minimum value of \(\Theta_{\Lambda}(i t)\) for each \(t>0\). Furthermore, \(\mathbb{R}^{d} / \Lambda_{d}\) has the smallest height among all \(d\)-dimensional flat tori of volume 1 . For each of these optimization problems, \(\Lambda_{d}\) is the unique optimal lattice with determinant 1, up to isometry.

Optimality and uniqueness for \(\zeta_{\Lambda}(s)\) with \(s>d / 2\) and for \(\Theta_{\Lambda}(i t)\) follow from Theorem 1.4, as does optimality for the height. To deal with \(0<s<d / 2\) and to prove uniqueness (as well as optimality) for the height, we can use the formula
\[
\begin{aligned}
\pi^{-s} \Gamma(s) \zeta_{\Lambda}(s)= & \int_{1}^{\infty}\left(\Theta_{\Lambda}(i t)-1\right) t^{s-1} d t-\frac{1}{s} \\
& +\int_{1}^{\infty}\left(\Theta_{\Lambda^{*}}(i t)-1\right) t^{d / 2-s-1} d t+\frac{1}{s-d / 2}
\end{aligned}
\]
(see, for example, equation (42) in [44]) to reduce to the case of \(\Theta(i t)\), because \(\Lambda_{d}^{*}=\Lambda_{d}\). Note also that Corollary 1.5 and the functional equation for the Epstein zeta function imply that \(\zeta_{\Lambda}(s)\) is minimized at \(\Lambda=\Lambda_{d}\) when \(s<0\) and \(\lfloor s\rfloor\) is even, and maximized when \(s<0\) and \(\lfloor s\rfloor\) is odd.

Although this corollary was not previously known, it is in principle more tractable than Theorem 1.4, because the lattice hypothesis reduces these assertions to optimization problems in a fixed, albeit large, number of variables.
1.3. Linear programming bounds. Our impetus for proving Theorem 1.4 was Viazovska's solution of the sphere packing problem in eight dimensions [53], as well as our extension to twenty-four dimensions [15]. These papers proved conjectures of Cohn and Elkies [12] about the existence of certain special functions, which imply sphere packing optimality via linear programming bounds. The underlying analytic techniques are by no means limited to sphere packing, and they intrinsically take into account long-range interactions. In particular, by combining the approach of Cohn and Elkies with techniques originated by Yudin [56], Cohn and Kumar [14] extended this framework of linear programming bounds to potential energy minimization in Euclidean space. To prove Theorem 1.4, we prove Conjecture 9.4 in [14] for eight and twenty-four dimensions. (The case of two dimensions remains open.) As a corollary of our construction, we also obtain the values at the origin of the optimal auxiliary functions in these bounds, which agree with Conjecture 6.1 in [17].

Recall that linear programming bounds work as follows (see [9, 10] for further background). A Schwartz function \(f: \mathbb{R}^{d} \rightarrow \mathbb{C}\) is an infinitely differentiable function such that for all \(c>0\), the function \(f(x)\) and all its partial derivatives of all orders decay as \(O\left(|x|^{-c}\right)\) as \(|x| \rightarrow \infty\). We normalize the Fourier transform by
\[
\widehat{f}(y)=\int_{\mathbb{R}^{d}} f(x) e^{-2 \pi i\langle x, y\rangle} d x,
\]
where \(\langle\cdot, \cdot\rangle\) denotes the standard inner product on \(\mathbb{R}^{d}\). Then linear programming bounds for energy amount to the following proposition:

Proposition 1.6. Let \(p:(0, \infty) \rightarrow[0, \infty)\) be any function, and suppose \(f: \mathbb{R}^{d} \rightarrow \mathbb{R}\) is a Schwartz function. If \(f(x) \leq p(|x|)\) for all \(x \in \mathbb{R}^{d} \backslash\{0\}\) and \(\widehat{f}(y) \geq 0\) for all \(y \in \mathbb{R}^{d}\), then every point configuration in \(\mathbb{R}^{d}\) with density \(\rho\) has lower \(p\)-energy at least \(\rho \widehat{f}(0)-f(0)\).

In other words, we can certify a lower bound for \(p\)-energy by exhibiting an auxiliary function \(f\) satisfying specific inequalities. There is no reason to believe a sharp lower bound can necessarily be certified in this way. Indeed, in most cases the certifiable bounds seem to be strictly less than the true
ground state energy, and the gap between them can be large when the potential function is steep. For example, for configurations of density 1 in \(\mathbb{R}^{3}\) under the Gaussian potential function \(r \mapsto e^{-\alpha r^{2}}\), the best linear programming bound known (obtained by applying the constructions from [1] to potential energy) is roughly 3.59\% less than the lowest energy known when \(\alpha=\pi\), and 15.4\% less when \(\alpha=2 \pi\). Nevertheless, this technique suffices to prove Theorem 1.4.

Cohn and Kumar [14, Proposition 9.3] proved Proposition 1.6 for the special case of periodic configurations \(\mathcal{C}\). Since the proof is short and motivates much of what we do in this paper, we include it here. The proof uses the Poisson summation formula
\[
\sum_{x \in \Lambda} f(x+v)=\frac{1}{\operatorname{vol}\left(\mathbb{R}^{d} / \Lambda\right)} \sum_{y \in \Lambda^{*}} \widehat{f}(y) e^{2 \pi i\langle v, y\rangle},
\]
which holds when \(f: \mathbb{R}^{d} \rightarrow \mathbb{C}\) is a Schwartz function, \(v \in \mathbb{R}^{d}, \Lambda\) is a lattice in \(\mathbb{R}^{d}\), and
\[
\Lambda^{*}=\left\{y \in \mathbb{R}^{d}:\langle x, y\rangle \in \mathbb{Z} \text { for all } x \in \Lambda\right\}
\]
is its dual lattice.
Proof of Proposition 1.6 for periodic configurations. Because \(\mathcal{C}\) is periodic, we can write it as the disjoint union of \(\Lambda+v_{j}\) for \(1 \leq j \leq N\), where \(\Lambda\) is a lattice and \(v_{1}, \ldots, v_{N} \in \mathbb{R}^{d}\). Then the inequality between \(f\) and \(p\) and the formula (1.1) for energy yield the lower bound
\[
\begin{aligned}
E_{p}(\mathcal{C}) & =\frac{1}{N} \sum_{j, k=1}^{N} \sum_{x \in \Lambda \backslash\left\{v_{k}-v_{j}\right\}} p\left(\left|x+v_{j}-v_{k}\right|\right) \\
& \geq \frac{1}{N} \sum_{j, k=1}^{N} \sum_{x \in \Lambda \backslash\left\{v_{k}-v_{j}\right\}} f\left(x+v_{j}-v_{k}\right) \\
& =\frac{1}{N} \sum_{j, k=1}^{N} \sum_{x \in \Lambda} f\left(x+v_{j}-v_{k}\right)-f(0) .
\end{aligned}
\]
(We can apply (1.1) because \(p \geq 0\) : if the sum diverges, then \(E_{p}(\mathcal{C})=\infty\) anyway.) Applying Poisson summation to this lower bound and using the nonnegativity of \(\widehat{f}\) and the equation \(N=\rho \operatorname{vol}\left(\mathbb{R}^{d} / \Lambda\right)\) then shows that
\[
\begin{aligned}
E_{p}(\mathcal{C}) & \geq \frac{N}{\operatorname{vol}\left(\mathbb{R}^{d} / \Lambda\right)} \sum_{y \in \Lambda^{*}} \widehat{f}(y)\left|\frac{1}{N} \sum_{j=1}^{N} e^{2 \pi i\left\langle v_{j}, y\right\rangle}\right|^{2}-f(0) \\
& \geq \rho \widehat{f}(0)-f(0),
\end{aligned}
\]
as desired. \(\square\)

This proof works only for periodic configurations, but Proposition 1.6 makes no such assumption. The general case was proved by Cohn and de Courcy-Ireland in [11, Proposition 2.2].

Proposition 1.6 shows how to obtain a lower bound for \(p\)-energy from an auxiliary function \(f\) satisfying certain inequalities, but it says nothing about how to construct \(f\). Optimizing the choice of \(f\) to maximize the resulting bound is an unsolved problem in general. Without loss of generality, we can assume that \(f\) is a radial function (i.e., \(f(x)\) depends only on \(|x|\) ), because all the constraints are invariant under rotation and we can therefore radially symmetrize \(f\) by averaging all its rotations. We are faced with an optimization problem over functions of just one radial variable, but this problem too seems to be intractable in general.

Fortunately, one can characterize when the bound is sharp for a periodic configuration. For simplicity, consider a lattice \(\Lambda\). Examining the loss in the inequalities in the proof given above shows that \(f\) proves a sharp bound for \(E_{p}(\Lambda)\) if and only if both
\[
\begin{array}{ll}
f(x)=p(|x|) & \text { for all } x \in \Lambda \backslash\{0\}, \text { and } \\
\widehat{f}(y)=0 & \text { for all } y \in \Lambda^{*} \backslash\{0\} .
\end{array}
\]
Furthermore, equality must hold to second order, because \(f(x) \leq p(|x|)\) and \(\widehat{f}(y) \geq 0\) for all \(x\) and \(y\). Equivalently, if \(f\) is radial, then the radial derivatives of \(f\) and \(\widehat{f}\) satisfy
\[
\begin{aligned}
f^{\prime}(x) & =p^{\prime}(|x|) & & \text { for all } x \in \Lambda \backslash\{0\}, \text { and } \\
\widehat{f}^{\prime}(y) & =0 & & \text { for all } y \in \Lambda^{*} \backslash\{0\} .
\end{aligned}
\]
We will see that these conditions suffice to determine \(f\) in 8 or 24 dimensions.
1.4. Interpolation. For the analogous problem of energy minimization in compact spaces studied in [14], conditions (1.2) and (1.3) make it simple to construct the optimal auxiliary functions for most of the universal optima that are known. The point configurations are finite sets, and thus we have only finitely many equality constraints for \(f\) to achieve a sharp bound. To construct \(f\), one can simply take the lowest-degree polynomial that satisfies these constraints. It is far from obvious that this construction works, i.e., that \(f\) satisfies the needed inequalities elsewhere, but at least describing this choice of \(f\) is straightforward. The description amounts to polynomial interpolation (more precisely, Hermite interpolation, since one must interpolate both values and derivatives).

In Euclidean space, describing the optimal auxiliary functions is far more subtle. It again amounts to an interpolation problem, this time for radial Schwartz functions. The interpolation points are known explicitly for \(\mathbb{R}^{8}\) and
\(\mathbb{R}^{24}\) : the nonzero vectors in \(E_{8}\) have lengths \(\sqrt{2 n}\) for integers \(n \geq 1\), and those in the Leech lattice have lengths \(\sqrt{2 n}\) for \(n \geq 2\). What is required is to control the values and radial derivatives of \(f\) and \(\widehat{f}\) at these infinitely many points. However, simultaneously controlling \(f\) and \(\widehat{f}\) is not easy, and we quickly run up against uncertainty principles [13]. The feasibility of interpolation depends on the exact points at which we are interpolating, and we do not know how to resolve these questions in general.

The fundamental mystery is how polynomial interpolation generalizes to infinite-dimensional function spaces. One important case that has been thoroughly analyzed is Shannon sampling, which amounts to interpolating the values of a band-limited function (i.e., an entire function of exponential type) at linearly spaced points; see [27] for an account of this theory. Shannon sampling suffices to prove that \(\mathbb{Z}\) is universally optimal [14, p. 142], but it cannot handle any higher-dimensional cases.

To construct the optimal auxiliary functions in \(\mathbb{R}^{8}\) and \(\mathbb{R}^{24}\), we prove a new interpolation theorem for radial Schwartz functions. Let \(\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\) denote the set of radial Schwartz functions from \(\mathbb{R}^{d}\) to \(\mathbb{C}\). For \(f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\), we abuse notation by applying \(f\) directly to radial distances (i.e., if \(r \in[0, \infty)\), then \(f(r)\) denotes the common value of \(f(x)\) when \(|x|=r\) ), and we let \(f^{\prime}\) denote the radial derivative. As above, \(\widehat{f}\) denotes the \(d\)-dimensional Fourier transform of \(f\), which is again a radial function, and \(\widehat{f}^{\prime}\) denotes the radial derivative of \(\widehat{f}\).

Theorem 1.7. Let \(\left(d, n_{0}\right)\) be \((8,1)\) or (24, 2). Then every \(f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\) is uniquely determined by the values \(f(\sqrt{2 n}), f^{\prime}(\sqrt{2 n}), \widehat{f}(\sqrt{2 n})\), and \(\widehat{f}^{\prime}(\sqrt{2 n})\) for integers \(n \geq n_{0}\). Specifically, there exists an interpolation basis \(a_{n}, b_{n}, \widetilde{a}_{n}, b_{n} \in\) \(\mathcal{S}_{\mathrm{rad}}\left(\mathbb{R}^{d}\right)\) for \(n \geq n_{0}\) such that for every \(f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\) and \(x \in \mathbb{R}^{d}\),
\[
\begin{aligned}
f(x)= & \sum_{n=n_{0}}^{\infty} f(\sqrt{2 n}) a_{n}(x)+\sum_{n=n_{0}}^{\infty} f^{\prime}(\sqrt{2 n}) b_{n}(x) \\
& +\sum_{n=n_{0}}^{\infty} \widehat{f}(\sqrt{2 n}) \widetilde{a}_{n}(x)+\sum_{n=n_{0}}^{\infty} \widehat{f}^{\prime}(\sqrt{2 n}) \widetilde{b}_{n}(x),
\end{aligned}
\]
where these series converge absolutely.
One could likely weaken the decay and smoothness conditions on \(f\), along the lines of Proposition 4 in [40], but determining the best possible conditions seems difficult.

Theorem 1.7 tells us that in \(\mathbb{R}^{8}\) or \(\mathbb{R}^{24}\), the optimal auxiliary function \(f\) for a potential function \(p\) is uniquely determined by the necessary conditions (1.2) and (1.3), assuming it is a Schwartz function. Specifically, \(f\) satisfies the
conditions
\[
\begin{aligned}
f(\sqrt{2 n}) & =p(\sqrt{2 n}), & f^{\prime}(\sqrt{2 n}) & =p^{\prime}(\sqrt{2 n}), \\
\widehat{f}(\sqrt{2 n}) & =0, & \widehat{f}^{\prime}(\sqrt{2 n}) & =0
\end{aligned}
\]
for \(n \geq n_{0}\), and (1.4) then gives a formula for \(f\) in terms of the interpolation basis, which we will explicitly construct as part of the proof of Theorem 1.7. The same is also true for the auxiliary functions for sphere packing constructed in [53] and [15]:

Corollary 1.8. In \(\mathbb{R}^{8}\) and \(\mathbb{R}^{24}\), the optimal auxiliary functions for the linear programming bounds for sphere packing or Gaussian potential energy minimization are unique among radial Schwartz functions.

Theorem 1.7 was conjectured by Viazovska as part of the strategy for her solution of the sphere packing problem in \(\mathbb{R}^{8}\). Note that the interpolation formula is not at all obvious, or even particularly plausible. The lack of plausibility accounts for why it had not previously been conjectured, despite the analogy with energy minimization in compact spaces.

The proof of the interpolation formula develops the techniques introduced by Viazovska in [53] into a broader theory. Radchenko and Viazovska took a significant step in this direction by proving an interpolation formula for single roots in one dimension [40], but extending it to double roots introduces further difficulties.

Theorem 1.7 extends naturally to characterize exactly which sequences can occur as \(f(\sqrt{2 n}), f^{\prime}(\sqrt{2 n}), \widehat{f}(\sqrt{2 n})\), and \(\widehat{f}^{\prime}(\sqrt{2 n})\) for \(n \geq n_{0}\), with \(f\) a radial Schwartz function. The only restriction on these sequences is on their decay rate. To state the result precisely, let \(\mathcal{S}(\mathbb{N})\) be the space of rapidly decreasing sequences of complex numbers. In other words, \(\left(x_{n}\right)_{n \geq 1} \in \mathcal{S}(\mathbb{N})\) if and only if \(\lim _{n \rightarrow \infty} n^{k} x_{n}=0\) for all natural numbers \(k\).

Theorem 1.9. Let \(\left(d, n_{0}\right)\) be \((8,1)\) or \((24,2)\). Then the map sending \(f \in \mathcal{S}_{\mathrm{rad}}\left(\mathbb{R}^{d}\right)\) to
\[
\left((f(\sqrt{2 n}))_{n \geq n_{0}},\left(f^{\prime}(\sqrt{2 n})\right)_{n \geq n_{0}},(\widehat{f}(\sqrt{2 n}))_{n \geq n_{0}},\left(\widehat{f}^{\prime}(\sqrt{2 n})\right)_{n \geq n_{0}}\right)
\]
is an isomorphism from \(\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\) to \(\mathcal{S}(\mathbb{N})^{4}\), whose inverse is given by (1.4). In other words, the inverse isomorphism maps
\[
\left(\left(\alpha_{n}\right)_{n \geq n_{0}},\left(\beta_{n}\right)_{n \geq n_{0}},\left(\widetilde{\alpha}_{n}\right)_{n \geq n_{0}},\left(\widetilde{\beta}_{n}\right)_{n \geq n_{0}}\right)
\]
to the function
\[
\sum_{n=n_{0}}^{\infty} \alpha_{n} a_{n}+\sum_{n=n_{0}}^{\infty} \beta_{n} b_{n}+\sum_{n=n_{0}}^{\infty} \widetilde{\alpha}_{n} \widetilde{a}_{n}+\sum_{n=n_{0}}^{\infty} \widetilde{\beta}_{n} \widetilde{b}_{n} .
\]

One consequence of this theorem is that there are no systematic linear relations between the values \(f(\sqrt{2 n}), f^{\prime}(\sqrt{2 n}), \widehat{f}(\sqrt{2 n})\), and \(\widehat{f}^{\prime}(\sqrt{2 n})\) for \(n \geq n_{0}\) (i.e., relations that hold for all \(f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\) ). By contrast, Poisson summation over \(E_{8}\) or the Leech lattice gives such a relation between \(f(\sqrt{2 n})\) and \(\widehat{f}(\sqrt{2 n})\) for \(n \geq 0\).

Another consequence is that the values and derivatives of the interpolation basis functions and their Fourier transforms at the interpolation points are all 0 except for a single 1, which cycles through all these possibilities. It follows from the inverse isomorphism in Theorem 1.9 that in terms of the Kronecker delta,
\[
\begin{array}{llll}
a_{n}(\sqrt{2 m})=\delta_{m, n}, & a_{n}^{\prime}(\sqrt{2 m})=0, & \widehat{a}_{n}(\sqrt{2 m})=0, & \widehat{a}_{n}^{\prime}(\sqrt{2 m})=0, \\
b_{n}(\sqrt{2 m})=0, & b_{n}^{\prime}(\sqrt{2 m})=\delta_{m, n}, & \widehat{b}_{n}(\sqrt{2 m})=0, & \widehat{b}_{n}^{\prime}(\sqrt{2 m})=0, \\
\widetilde{a}_{n}(\sqrt{2 m})=0, & \widetilde{a}_{n}^{\prime}(\sqrt{2 m})=0, & \widehat{\widetilde{a}}_{n}(\sqrt{2 m})=\delta_{m, n}, & \widehat{a}_{n}^{\prime}(\sqrt{2 m})=0, \\
\widetilde{b}_{n}(\sqrt{2 m})=0, & \widetilde{b}_{n}^{\prime}(\sqrt{2 m})=0, & \widetilde{\widetilde{b}}_{n}(\sqrt{2 m})=0, & \widetilde{\bar{b}}_{n}^{\prime}(\sqrt{2 m})=\delta_{m, n}
\end{array}
\]
for integers \(m, n \geq n_{0}\). (By contrast, Theorem 1.7 allows the possibility that our interpolation basis could be redundant.) These equations uniquely determine the functions \(a_{n}, b_{n}, \widetilde{a}_{n}\), and \(\widetilde{b}_{n}\), by the interpolation theorem itself. Furthermore, it follows that \(\widetilde{a}_{n}=\widehat{a}_{n}\) and \(\widetilde{b}_{n}=\widehat{b}_{n}\).

The function \(b_{1}\) is characterized by \(b_{1}(\sqrt{2 n})=0, \widehat{b}_{1}(\sqrt{2 n})=0\), and \(\widehat{b}_{1}^{\prime}(\sqrt{2 n})=0\) for \(n \geq n_{0}\), while \(b_{1}^{\prime}(\sqrt{2 n})=0\) for \(n>n_{0}\) and \(b_{1}^{\prime}\left(\sqrt{2 n_{0}}\right)=1\). Up to a constant factor, these equations are the same conditions satisfied by the sphere packing auxiliary functions constructed in [53] for \(d=8\) and [15] for \(d=24\). Thus the constructions in those papers are subsumed as a special case of the interpolation basis.

The interpolation theorem amounts to constructing certain radial analogues of Fourier quasicrystals. Define a radial Fourier quasicrystal to be a radial tempered distribution \(T\) on \(\mathbb{R}^{d}\) such that both \(T\) and \(\widehat{T}\) are supported on discrete sets of radii, where \(\widehat{T}\) is characterized as usual by
\[
\int_{\mathbb{R}^{d}} \widehat{T}(x) f(x) d x=\int_{\mathbb{R}^{d}} T(x) \widehat{f}(x) d x
\]
for \(f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\). To reformulate the interpolation theorem in these terms, let \(\delta_{r}\) denote a spherical delta function with mass 1 on the sphere of radius \(r\) about the origin, or equivalently let
\[
\int_{\mathbb{R}^{d}} f(x) \delta_{r}(x) d x=f(r)
\]
for \(f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\), and define \(\mu_{r}\) by
\[
\int_{\mathbb{R}^{d}} f(x) \mu_{r}(x) d x=f^{\prime}(r)
\]
for \(f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\). (Note that \(\mu_{r}\) is also supported on the sphere of radius \(r\) about the origin.) If we set
\[
T_{x}=\sum_{n=n_{0}}^{\infty} a_{n}(x) \delta_{\sqrt{2 n}}+\sum_{n=n_{0}}^{\infty} b_{n}(x) \mu_{\sqrt{2 n}}-\delta_{|x|},
\]
then
\[
\widehat{T_{x}}=-\sum_{n=n_{0}}^{\infty} \widetilde{a}_{n}(x) \delta_{\sqrt{2 n}}-\sum_{n=n_{0}}^{\infty} \widetilde{b}_{n}(x) \mu_{\sqrt{2 n}}
\]
by Theorem 1.7. Thus, \(T_{x}\) is a radial Fourier quasicrystal.
Dyson [21] highlighted the importance of classifying Fourier quasicrystals in \(\mathbb{R}^{1}\), and radial Fourier quasicrystals are a natural generalization of this problem. In the non-radial case, Fourier quasicrystals satisfying certain positivity and uniformity hypotheses can be completely described using Poisson summation [32], but even a conjectural classification remains elusive in general.
1.5. Proof techniques. In light of Theorem 1.7 and its interpolation basis, we can write down the only possible auxiliary function \(f\) that could prove a sharp bound for \(E_{8}\) or the Leech lattice under a potential \(p\) (with \(d=8\) or 24, accordingly), at least among radial Schwartz functions:
\[
f(x)=\sum_{n=n_{0}}^{\infty} p(\sqrt{2 n}) a_{n}(x)+\sum_{n=n_{0}}^{\infty} p^{\prime}(\sqrt{2 n}) b_{n}(x) .
\]
The proof of Theorem 1.4 then amounts to checking that \(f(x) \leq p(|x|)\) for all \(x \in \mathbb{R}^{d} \backslash\{0\}\) and \(\widehat{f}(y) \geq 0\) for all \(y \in \mathbb{R}^{d}\). (Once we prove these inequalities, the necessary conditions for a sharp bound become sufficient as well.) As noted above, it suffices to prove the theorem when \(p\) is a Gaussian, i.e., \(p(r)=e^{-\alpha r^{2}}\) for some constant \(\alpha>0\).

Thus, our primary technical contribution is to construct the interpolation basis. To do so, we analyze the generating functions
\[
F(\tau, x)=\sum_{n \geq n_{0}} a_{n}(x) e^{2 \pi i n \tau}+2 \pi i \tau \sum_{n \geq n_{0}} \sqrt{2 n} b_{n}(x) e^{2 \pi i n \tau}
\]
and
\[
\widetilde{F}(\tau, x)=\sum_{n \geq n_{0}} \widetilde{a}_{n}(x) e^{2 \pi i n \tau}+2 \pi i \tau \sum_{n \geq n_{0}} \sqrt{2 n} \widetilde{b}_{n}(x) e^{2 \pi i n \tau},
\]
where \(x \in \mathbb{R}^{d}\) and \(\tau\) is in the upper half-plane \(\mathbb{H}=\{z \in \mathbb{C}: \operatorname{Im}(z)>0\}\). These generating functions determine the basis, as we show in (3.6) and (3.7), and in

Section 5.4 we prove integral formulas for the basis functions, which generalize the formulas for \(b_{1}\) from the sphere packing papers [53, 15].

One motivation for the seemingly extraneous factors of \(2 \pi i \tau \sqrt{2 n}\) in these generating functions is that they match (1.5) with \(\tau=i \alpha / \pi\) and \(p(r)=e^{-\alpha r^{2}}=\) \(e^{\pi i \tau r^{2}}\), because
\[
p(\sqrt{2 n})=e^{2 \pi i n \tau} \quad \text { and } \quad p^{\prime}(\sqrt{2 n})=2 \pi i \tau \sqrt{2 n} e^{2 \pi i n \tau} .
\]
In other words, the auxiliary function \(f\) from (1.5) for this Gaussian potential function is given by \(f(x)=F(\tau, x)=F(i \alpha / \pi, x)\).

We can write the interpolation formula for a complex Gaussian \(x \mapsto e^{\pi i \tau|x|^{2}}\) in terms of \(F\) and \(\widetilde{F}\). Specifically, the Fourier transform of \(x \mapsto e^{\pi i \tau|x|^{2}}\) as a function on \(\mathbb{R}^{d}\) is \(x \mapsto(i / \tau)^{d / 2} e^{\pi i(-1 / \tau)|x|^{2}}\), and hence the interpolation formula (1.4) for \(x \mapsto e^{\pi i \tau|x|^{2}}\) amounts to the identity
\[
F(\tau, x)+(i / \tau)^{d / 2} \widetilde{F}(-1 / \tau, x)=e^{\pi i \tau|x|^{2}} .
\]
In Section 3.1, we will show using a density argument in \(\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\) that it suffices to prove the interpolation theorem for complex Gaussians of the form \(x \mapsto e^{\pi i \tau|x|^{2}}\) with \(\tau \in \mathbb{H}\). Thus, constructing the interpolation basis amounts to solving the functional equation (1.8) using functions \(F\) and \(\widetilde{F}\) with expansions of the form (1.6) and (1.7).

These expansions for \(F\) and \(\widetilde{F}\) are not quite Fourier expansions in \(\tau\), because they contain terms proportional to \(\tau e^{2 \pi i \tau n}\). In particular, they are not periodic in \(\tau\), but they are annihilated by the second-order difference operator. In other words,
\[
F(\tau+2, x)-2 F(\tau+1, x)+F(\tau, x)=0
\]
and
\[
\widetilde{F}(\tau+2, x)-2 \widetilde{F}(\tau+1, x)+\widetilde{F}(\tau, x)=0 .
\]
Subject to suitable smoothness and growth conditions, proving the interpolation theorem amounts to constructing functions \(F\) and \(\widetilde{F}\) satisfying the functional equations (1.8), (1.9), and (1.10), as we will show in Theorem 3.1.

To solve these functional equations, we use Laplace transforms of quasimodular forms. This approach was introduced by Viazovska in her solution of the sphere packing problem in eight dimensions [53], and we make heavy use of her techniques. In [53], only modular forms of level at most 2 and the quasimodular form \(E_{2}\) were needed. However, these functions turn out to be insufficient to construct our interpolation basis, and we must augment them with a logarithm of the Hauptmodul \(\lambda\) for \(\Gamma(2)\). Using this enlarged set of functions, we can describe \(F\) and \(\widetilde{F}\) explicitly. The proof of the interpolation theorem then amounts to verifying analyticity, growth bounds, and functional equations for our formulas.

Once we have obtained these formulas, only one step remains in the proof of Theorem 1.4. Let \(p\) be a Gaussian potential function, and define the auxiliary function \(f\) by (1.5). To complete the proof of Theorem 1.4, we must show that \(f(x) \leq p(|x|)\) for all \(x \in \mathbb{R}^{d} \backslash\{0\}\) and \(\widehat{f}(y) \geq 0\) for all \(y \in \mathbb{R}^{d}\). These inequalities look rather different, but we will see that they are actually equivalent to each other, thanks to a duality transformation introduced in Section 6 of [17]. We show in Section 6.1 that the underlying inequality (Proposition 6.1) follows from the positivity of the kernel in the Laplace transform, as well as a truncated version of the kernel when \(d=24\). Unfortunately we have no conceptual proof of this positivity, but we are able to prove it by combining various analytic methods, including interval arithmetic computations. This inequality then completes the proof of universal optimality.
1.6. Origins of the argument. The way we present the proof in this paper differs substantially from how we initially arrived at the ideas. Before we turn to the body of the paper, we will briefly outline our original approach here, to show how it is rooted in the papers [53] and [15].

We began with the Ansatz that there were basis functions \(a_{n}, b_{n}, \widetilde{a}_{n}\), and \(\widetilde{b}_{n}\) for which Theorems 1.7 and 1.9 held. We then tried to construct these functions using the techniques of [53] and [15], by splitting them into eigenfunctions for the Fourier transform and constructing each eigenfunction as an integral transform \(\mathcal{T}(\varphi)\) of a corresponding function \(\varphi\). Specifically,
\[
\mathcal{T}(\varphi)(x)=4 \sin \left(\pi|x|^{2} / 2\right)^{2} \int_{0}^{\infty} \varphi(i t) e^{-\pi|x|^{2} t} d t
\]
for sufficiently large \(|x|\), and we extend it to small \(|x|\) by analytic continuation. To ensure that \(\mathcal{T}(\varphi)\) is an eigenfunction of the Fourier transform, the kernel \(\varphi\) must satisfy certain quasimodularity hypotheses. Obtaining eigenfunctions with the desired behavior at the radii \(\sqrt{2 m}\) amounts to controlling the asymptotic behavior of \(\varphi(i t)\) as \(t \rightarrow \infty\) up to an additive \(o(1)\) term (i.e., specifying the non-decaying terms in its \(q\)-expansion).

In each case we examined with eigenvalue +1, we could construct a suitable kernel \(\varphi\) by using modular forms for \(\mathrm{SL}_{2}(\mathbb{Z})\) and the quasimodular form \(E_{2}\), just as in [53] and [15]. However, we were unable to construct the -1 eigenfunctions using only modular forms of level 2, as we had hoped based on the earlier papers. These modular forms sufficed to solve the sphere packing problem in dimensions 8 and 24, but there were simply not enough of them to construct the putative interpolation basis. Instead, we found a natural generalization of the proof technique that would require a special function satisfying certain transformation laws, which we will state as (2.17) below. This function would play a role analogous to that of \(E_{2}\).

We managed to obtain such a function as an integral, after which we recognized it as a logarithm \(\mathcal{L}\) of the Hauptmodul \(\lambda\). Using this expanded set of functions, we seemed to be able to obtain any given interpolation basis function we wanted (by constructing both the +1 and the -1 eigenfunction components), but the kernel \(\varphi\) grew more complicated as the index \(n\) of the basis function increased, and the general pattern remained unclear. Ad hoc constructions of individual basis functions did not supply enough information for us to understand the basis as a whole.

To try to clarify the pattern, we sought generating functions \(\mathcal{K}(\tau, z)\) and \(\widetilde{\mathcal{K}}(\tau, z)\) along the lines of (1.6) and (1.7) for the kernels, rather than the interpolation basis functions. For example,
\[
\mathcal{K}(\tau, z)=\sum_{n \geq n_{0}} \varphi_{n}(z) e^{2 \pi i n \tau}+2 \pi i \tau \sum_{n \geq n_{0}} \sqrt{2 n} \psi_{n}(z) e^{2 \pi i n \tau},
\]
where the kernels \(\varphi_{n}\) and \(\psi_{n}\) satisfy \(\mathcal{T}\left(\varphi_{n}\right)=a_{n}\) and \(\mathcal{T}\left(\psi_{n}\right)=b_{n}\). Duke and Jenkins [20] had analyzed generating functions for a similar but simpler scenario, and we adapted their techniques. We guessed by analogy with their work that our generating functions would have denominator \(\Delta(\tau) \Delta(z)^{2}(j(\tau)-j(z))\) and numerators given by linear combinations of \(1, E_{2}\), and \(\mathcal{L}\) with modular forms of certain weights in \(\tau\) and \(z\) as coefficients. In other words, the numerators could be parametrized by finitely many undetermined coefficients. We then solved for the numerators by computing enough kernels to determine them uniquely. Once we had arrived at explicit formulas for the generating functions, we proved using techniques inspired by [20] that the formulas were correct, i.e., that the resulting interpolation basis functions had the desired values and radial derivatives at the radii \(\sqrt{2 m}\).

These generating functions provided a construction of the interpolation basis, but we still did not know that this basis sufficed to reconstruct every radial Schwartz function. To analyze the basis further, we had to deal with analytic difficulties. For example, one might naively hope to obtain the interpolation basis generating function \(F(\tau, x)\) from the kernel generating function \(\mathcal{K}(\tau, z)\) when \(|x|\) is sufficiently large via
\[
F(\tau, x)=4 \sin \left(\pi|x|^{2} / 2\right)^{2} \int_{0}^{\infty} \mathcal{K}(\tau, i t) e^{-\pi|x|^{2} t} d t
\]
by interchanging the integral transform with the sum in the generating function. However, the integral and sum cannot be interchanged, and this formula is incorrect. Instead, the right side needs an extra \(e^{\pi i \tau|x|^{2}}\) term. These sorts of analytic issues arise frequently in the study of \(F\) and \(\mathcal{K}\), because \(z \mapsto \mathcal{K}(\tau, z)\) has poles at many of the points in the \(\operatorname{SL}_{2}(\mathbb{Z})\)-orbit of \(\tau\) (where the \(j(\tau)-j(z)\) factor in the denominator vanishes). Understanding these poles and their residues turns out to be crucial for our proof of the interpolation theorem.

As we developed this theory further, our focus shifted to the generating functions \(F\) and \(\widetilde{F}\) and their functional equations, and our original derivation of the kernel generating functions was no longer needed. In the present paper, the kernel generating functions are analyzed differently in Section 4, and it is only after completing the proof of the interpolation theorem that we show they fulfill their original purpose in Section 5.4. Instead of starting with the kernel generating function, we begin instead by analyzing the functional equations for \(F\) and \(\widetilde{F}\), before relating them to kernels constructed using modular forms.
1.7. Organization of the paper. We begin by collecting background information about modular forms, elliptic integrals, and radial Schwartz functions in Section 2. Sections 3 and 4 are the heart of the paper. Section 3 shows how to reduce the interpolation theorem to the existence of generating functions with certain properties, and Section 4 describes the generating functions explicitly as integral transforms of kernels obtained by carefully analyzing an action of \(\operatorname{PSL}_{2}(\mathbb{Z})\). It is not obvious that this construction has all the necessary properties, and Section 5 completes the proof of the interpolation theorem by verifying analytic continuation and growth bounds. Proving universal optimality requires additional inequalities, which are established in Section 6. Finally, we discuss generalizations and open problems in Section 7.

\section*{2. Preliminaries and background on modular forms}

Much of the machinery of our proof rests on properties of classical modular forms, in particular their growth rates and transformation laws. This section summarizes those features which are used later in the paper, as well as background about elliptic integrals and radial Schwartz functions. For more information about modular forms, see [8, 28, 46, 57].
2.1. Modular and quasimodular forms. Let \(\mathbb{H}\) denote the complex upper half-plane \(\{z \in \mathbb{C}: \operatorname{Im}(z)>0\}\). The group \(\operatorname{SL}_{2}(\mathbb{R})\) acts on \(\mathbb{H}\) by fractional linear transformations
\[
\left(\begin{array}{ll}
a & b \\
c & d
\end{array}\right) \cdot z=\frac{a z+b}{c z+d} .
\]
For any integer \(k\) and \(\gamma=\left(\begin{array}{cc}a & b \\ c & d\end{array}\right) \in \operatorname{SL}_{2}(\mathbb{R})\), define the slash operator on functions \(f: \mathbb{H} \rightarrow \mathbb{C}\) by the rule \({ }^{3}\)
\[
\left(\left.f\right|_{k} \gamma\right)(z)=(c z+d)^{-k} f\left(\frac{a z+b}{c z+d}\right) .
\]

\footnotetext{
\({ }^{3}\) When necessary, we will abuse notation by using a superscript on the slash notation to disambiguate which variable it applies to. For example, we write \(\left.f(\tau, z)\right|_{2} ^{z}\left(\begin{array}{cc}0 & -1 \\ 1 & 0\end{array}\right)\) or \(\left(f \left\lvert\,{ }_{2}^{z}\left(\begin{array}{rr}0 & -1 \\ 1 & 0\end{array}\right)\right.\right)(\tau, z)\) for \(z^{-2} f(\tau,-1 / z)\).
}

We define the factor of automorphy \(j(\gamma, z)\) by
\[
j(\gamma, z)=c z+d ;
\]
note that it satisfies the identity \(j\left(\gamma_{1} \gamma_{2}, z\right)=j\left(\gamma_{1}, \gamma_{2} z\right) j\left(\gamma_{2}, z\right)\), which implies that \(\left.f\right|_{k}\left(\gamma_{1} \gamma_{2}\right)=\left.\left(\left.f\right|_{k} \gamma_{1}\right)\right|_{k} \gamma_{2}\).

Let \(\Gamma\) be a discrete subgroup of \(\operatorname{SL}_{2}(\mathbb{R})\) such that the quotient \(\Gamma \backslash \mathbb{H}\) has finite volume. Recall that a holomorphic modular form of weight \(k\) for \(\Gamma\) is a holomorphic function \(f: \mathbb{H} \rightarrow \mathbb{C}\) such that \(\left.f\right|_{k} \gamma=f\) for all \(\gamma \in \Gamma\), and that furthermore satisfies a polynomial boundedness condition at each cusp (see [8, 28, 46] for details). The space of holomorphic modular forms of weight \(k\) for \(\Gamma\) will be denoted \(\mathcal{M}_{k}(\Gamma)\). It contains the subspace \(\mathcal{S}_{k}(\Gamma)\) of weight \(k\) cusp forms for \(\Gamma\); these are the modular forms that vanish at all the cusps of \(\Gamma \backslash \mathbb{H}\). On the other hand, we may relax the definition to allow modular functions that are holomorphic on \(\mathbb{H}\) but merely meromorphic at the cusps (equivalently, they satisfy an exponential growth bound near the cusps). This defines the space \(\mathcal{M}_{k}^{!}(\Gamma)\) of weakly holomorphic modular forms, which is infinite-dimensional whenever \(\Gamma\) has a cusp.

When \(\Gamma\) is a congruence subgroup of \(\mathrm{SL}_{2}(\mathbb{Z})\), i.e., one that contains
\[
\Gamma(N)=\left\{\gamma \in \operatorname{SL}_{2}(\mathbb{Z}): \gamma \equiv\left(\begin{array}{ll}
1 & 0 \\
0 & 1
\end{array}\right) \quad(\bmod N)\right\}
\]
for some \(N\), the boundedness condition defining \(\mathcal{M}_{k}(\Gamma)\) is simply that \(\left|\left(\left.f\right|_{k} \gamma\right)(z)\right|\) is bounded as \(\operatorname{Im}(z) \rightarrow \infty\), for every \(\gamma \in \operatorname{SL}_{2}(\mathbb{Z})\). Similarly, \(\mathcal{S}_{k}(\Gamma)\) is defined by the condition that \(\left(\left.f\right|_{k} \gamma\right)(z) \rightarrow 0\) as \(\operatorname{Im}(z) \rightarrow \infty\), while \(\mathcal{M}_{k}^{!}(\Gamma)\) is defined by the condition that \(\left|\left(\left.f\right|_{k} \gamma\right)(z)\right|\) is bounded above by a polynomial in \(e^{\operatorname{Im}(z)}\). Since \(\operatorname{SL}_{2}(\mathbb{Z})\) is generated by
\[
T=\left(\begin{array}{ll}
1 & 1 \\
0 & 1
\end{array}\right) \quad \text { and } \quad S=\left(\begin{array}{rr}
0 & -1 \\
1 & 0
\end{array}\right),
\]
we will often indicate the action of \(\mathrm{SL}_{2}(\mathbb{Z})\) on a modular form for a congruence subgroup by giving the action of the slash operators corresponding to \(S\) and \(T\).

The element \(-I \in \operatorname{SL}_{2}(\mathbb{R})\) acts trivially on \(\mathbb{H}\), and thus the action of \(\mathrm{SL}_{2}(\mathbb{R})\) descends to an action of \(\mathrm{PSL}_{2}(\mathbb{R})=\mathrm{SL}_{2}(\mathbb{R}) /\{ \pm I\}\). We write \(\bar{\Gamma}\) to denote the image of a subgroup \(\Gamma\) of \(\operatorname{SL}_{2}(\mathbb{R})\) in \(\operatorname{PSL}_{2}(\mathbb{R})\). The group \(\operatorname{PSL}_{2}(\mathbb{Z})=\) \(\mathrm{SL}_{2}(\mathbb{Z})\) has an elegant presentation in terms of the generators \(S\) and \(T\), namely \(\operatorname{PSL}_{2}(\mathbb{Z})=\left\langle S, T \mid S^{2}=(S T)^{3}=I\right\rangle\), and its subgroup \(\overline{\Gamma(2)}\) of index 6 is freely generated by \(T^{2}\) and \(S T^{2} S\) (with cusps 0, 1, and \(\infty\) ).

We next describe the structure of the graded rings
\[
\mathcal{M}^{!}(\Gamma)=\bigoplus_{k \in \mathbb{Z}} \mathcal{M}_{k}^{!}(\Gamma)
\]
and
\[
\mathcal{M}(\Gamma)=\bigoplus_{k \in \mathbb{Z}} \mathcal{M}_{k}(\Gamma)
\]
for the cases of interest in this paper, which are the congruence subgroups \(\Gamma=\Gamma(N)\) for \(N=1,2\). In these cases, the weight \(k\) of any nonzero modular form is necessarily even because \(-I \in \Gamma\).
2.1.1. Modular forms for \(\Gamma(1)=\mathrm{SL}_{2}(\mathbb{Z})\). Here all modular forms can be described in terms of the Eisenstein series
\[
\begin{aligned}
E_{k}(z) & =\frac{1}{2 \zeta(k)} \sum_{\substack{(m, n) \in \mathbb{Z}^{2} \\
(m, n) \neq(0,0)}}(m z+n)^{-k} \\
& =1-\frac{2 k}{B_{k}} \sum_{n=1}^{\infty} \sigma_{k-1}(n) e^{2 \pi i n z}
\end{aligned}
\]
for even integers \(k \geq 4\), where \(B_{k}\) is the \(k\)-th Bernoulli number and \(\sigma_{\ell}(n)=\) \(\sum_{d \mid n} d^{\ell}\) is the \(\ell\)-th power divisor sum function. The ring \(\mathcal{M}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)\) is the free polynomial ring over \(\mathbb{C}\) with generators
\[
\begin{aligned}
& E_{4}(z)=1+240 \sum_{n=1}^{\infty} \sigma_{3}(n) q^{n} \text { and } \\
& E_{6}(z)=1-504 \sum_{n=1}^{\infty} \sigma_{5}(n) q^{n},
\end{aligned}
\]
where we use the customary shorthand \(q=e^{2 \pi i z}\). In particular,
\[
\operatorname{dim} \mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)=\left\lfloor\frac{k}{12}\right\rfloor+ \begin{cases}1 & \text { for } k \equiv 0,4,6,8,10(\bmod 12), \text { and } \\ 0 & \text { for } k \equiv 2(\bmod 12)\end{cases}
\]
for even integers \(k \geq 0\), and the identities \(E_{8}=E_{4}^{2}, E_{10}=E_{4} E_{6}\) and \(E_{14}=\) \(E_{4}^{2} E_{6}\) hold because the modular forms of weight 8, 10, or 14 form a one-dimensional space. Let
\[
\Delta(z)=\frac{E_{4}(z)^{3}-E_{6}(z)^{2}}{1728}=q \prod_{n=1}^{\infty}\left(1-q^{n}\right)^{24}
\]
denote Ramanujan's cusp form of weight 12 . The product formula shows that \(\Delta\) does not vanish on \(\mathbb{H}\) and satisfies the decay estimate
\[
\Delta(x+i y)=O\left(e^{-2 \pi y}\right)
\]
for \(y \geq 1\), uniformly in \(x \in \mathbb{R}\). In particular, \(\Delta^{-1}\) is a weakly holomorphic modular form for \(\mathrm{SL}_{2}(\mathbb{Z})\). Furthermore, since \(\Delta\) vanishes to first order at the unique cusp of \(\mathrm{SL}_{2}(\mathbb{Z})\), we can use it to cancel the pole of any form
\(f \in \mathcal{M}^{!}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)\) : if \(f\) has weight \(k\) and a pole of order \(r\) at the cusp, then \(\Delta^{r} f \in \mathcal{M}_{k+12 r}\left(\operatorname{SL}_{2}(\mathbb{Z})\right)\). It follows that
\[
\mathcal{M}^{\prime}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)=\mathbb{C}\left[E_{4}, E_{6}, \Delta^{-1}\right] .
\]
For example, the modular \(j\)-invariant defined by
\[
j(z)=\frac{E_{4}(z)^{3}}{\Delta(z)}=q^{-1}+744+196884 q+21493760 q^{2}+\cdots
\]
is in \(\mathcal{M}_{0}^{!}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)\), and its derivative, which is in \(\mathcal{M}_{2}^{!}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)\), can be expressed as
\[
j^{\prime}(z)=2 \pi i q \frac{d j}{d q}=-2 \pi i \frac{E_{14}(z)}{\Delta(z)},
\]
since both sides share the same leading asymptotics as \(\operatorname{Im}(z) \rightarrow \infty\) and \(j^{\prime} \Delta\) lies in the one-dimensional space \(\mathcal{M}_{14}\left(\operatorname{SL}_{2}(\mathbb{Z})\right)\).

An important role in this paper (as well as in [53, 15]) is played by the quasimodular form
\[
E_{2}(z)=1-24 \sum_{n=1}^{\infty} \sigma_{1}(n) q^{n}=\frac{1}{2 \pi i} \frac{\Delta^{\prime}(z)}{\Delta(z)},
\]
which just barely fails to be modular:
\[
E_{2}(z+1)=E_{2}(z) \quad \text { and } \quad E_{2}\left(\frac{-1}{z}\right)=z^{2} E_{2}(z)-\frac{6 i z}{\pi} .
\]
General quasimodular forms for congruence subgroups are polynomials in \(E_{2}\) with modular form coefficients; they may also be obtained by differentiating modular forms. More precisely, a holomorphic function \(f: \mathbb{H} \rightarrow \mathbb{C}\) is a quasimodular form for \(\Gamma(N)\) of weight \(k\) and depth at most \(p\) if it is an element of \(\bigoplus_{j=0}^{p} E_{2}^{j} \mathcal{M}_{k-2 j}(\Gamma(N))\). In other words, depth \(p\) corresponds to a degree \(p\) polynomial in \(E_{2}\) or to taking the \(p\)-th derivative of a modular form (see [7], [30], and [57, Prop. 20]). \({ }^{4}\)
2.1.2. Modular forms for \(\Gamma\) (2). Recall the Jacobi theta functions
\[
\begin{aligned}
& \Theta_{3}(z)=\theta_{00}(z)=\sum_{n \in \mathbb{Z}} e^{\pi i n^{2} z}, \\
& \Theta_{4}(z)=\theta_{01}(z)=\sum_{n \in \mathbb{Z}}(-1)^{n} e^{\pi i n^{2} z}, \quad \text { and } \\
& \Theta_{2}(z)=\theta_{10}(z)=\sum_{n \in \mathbb{Z}} e^{\pi i\left(n+\frac{1}{2}\right)^{2} z}
\end{aligned}
\]

\footnotetext{
\({ }^{4}\) For a more intrinsic definition of quasimodular form, which applies to non-congruence subgroups of \(\operatorname{SL}_{2}(\mathbb{R})\) as well, see [57, Section 5.3].
}
(with their historical numbering), which arise in the classical theory of theta functions. We define
\[
\begin{aligned}
U(z) & =\theta_{00}(z)^{4} \\
V(z) & =\theta_{10}(z)^{4}, \quad \text { and } \\
W(z) & =\theta_{01}(z)^{4} .
\end{aligned}
\]
These functions are modular forms of weight 2 for \(\Gamma(2)\), they satisfy the Jacobi identity
\[
U=V+W,
\]
and \(\mathcal{M}(\Gamma(2))\) is the polynomial ring generated by \(V\) and \(W\). As was the case for \(\Gamma=\Gamma(1)\), multiplication by powers of \(\Delta\) removes singularities at cusps while increasing the weight. Thus any element of \(\mathcal{M}^{!}(\Gamma(2))\) is again the quotient of an element of \(\mathcal{M}(\Gamma(2))\) by some power of \(\Delta\), with the behavior at cusps determined by the numerator and the power of \(\Delta\). (In fact, \(\mathcal{M}^{!}(\Gamma)=\mathcal{M}(\Gamma)\left[\Delta^{-1}\right]\) for any congruence subgroup \(\Gamma\), because \(\Delta\) is in \(\mathcal{M}(\Gamma)\) and vanishes at all cusps.)

The modular forms \(U, V\), and \(W\) transform under \(\operatorname{SL}_{2}(\mathbb{Z})\) as follows:
\[
\begin{array}{lll}
\left.U\right|_{2} T=W, & \left.V\right|_{2} T=-V, & \left.W\right|_{2} T=U, \\
\left.U\right|_{2} S=-U, & \left.V\right|_{2} S=-W, & \left.W\right|_{2} S=-V .
\end{array}
\]
These formulas specify how modular forms for \(\Gamma(2)\) transform under the larger group \(\mathrm{SL}_{2}(\mathbb{Z})\). Conversely, every modular form for \(\mathrm{SL}_{2}(\mathbb{Z})\) is a modular form for \(\Gamma(2)\) and thus can be written in terms of \(U, V\), and \(W\). For example,
\[
\begin{aligned}
E_{4} & =\frac{1}{2}\left(U^{2}+V^{2}+W^{2}\right), \\
E_{6} & =\frac{1}{2}(U+V)(U+W)(W-V), \quad \text { and } \\
\Delta & =\frac{1}{256}(U V W)^{2} .
\end{aligned}
\]
It will also be convenient to use the holomorphic square root of \(\Delta\) defined by
\[
\sqrt{\Delta}=\frac{1}{16} U V W,
\]
which is a modular form of weight 6 for \(\Gamma(2)\).
Eichler and Zagier [24, Remark after Theorem 8.4] showed as part of a general result that the algebra \(\mathcal{M}(\Gamma(2))\) is a six-dimensional free module over \(\mathcal{M}_{1}:=\mathcal{M}(\Gamma(1))\). Their proof shows that
\[
\mathcal{M}(\Gamma(2))=\mathcal{M}_{1} \oplus U \mathcal{M}_{1} \oplus V \mathcal{M}_{1} \oplus U^{2} \mathcal{M}_{1} \oplus V^{2} \mathcal{M}_{1} \oplus U V W \mathcal{M}_{1},
\]
with the only subtlety being to show that the modular form \(U V W\) of weight six does not lie in the direct sum of the first five factors. For comparison, \(U V\) lies in \(\mathcal{M}_{1} \oplus U^{2} \mathcal{M}_{1} \oplus V^{2} \mathcal{M}_{1}\), because \(U V=U^{2}+V^{2}-E_{4}\) by (2.10) and (2.12). As \(\mathcal{M}_{1}\)
is itself the free polynomial ring in \(U^{2}+V^{2}+W^{2}\) and \((U+V)(U+W)(W-V)\), the decomposition (2.13) can also be deduced from the theory of symmetric polynomials. This decomposition will be used in Section 4.2 in the solution of some functional equations.
2.1.3. The modular function \(\lambda\) and its logarithm. The modular function \(\lambda=V / U\) mapping \(\mathbb{H}\) to \(\mathbb{C} \backslash\{0,1\}\) is a Hauptmodul for the modular curve \(X(2)=\Gamma(2) \backslash\left(\mathbb{H} \cup \mathbb{P}^{1}(\mathbb{Q})\right)\) (that is, a generator of its function field over \(\mathbb{C}\) ). For example, it is related to the Hauptmodul \(j\) for \(\Gamma(1)\) from (2.5) by
\[
j=\frac{256\left(1-\lambda+\lambda^{2}\right)^{3}}{\lambda^{2}(1-\lambda)^{2}} .
\]
The function \(\lambda\) takes the values 0, 1, and \(\infty\) at the cusps \(\infty\), 0, and -1, respectively, and its restriction \(\lambda(i t)\) to the positive imaginary axis decreases from 1 to 0 as \(t\) increases from 0 to \(\infty\). If we let
\[
\lambda_{S}(z):=\left(\left.\lambda\right|_{0} S\right)(z)=\lambda\left(-z^{-1}\right)=1-\lambda(z),
\]
then these functions also satisfy the properties
\[
\lambda(z+1)=\frac{\lambda(z)}{\lambda(z)-1}=-\frac{\lambda(z)}{\lambda_{S}(z)} \quad \text { and } \quad \lambda_{S}(z+1)=\frac{1}{\lambda_{S}(z)}
\]
for \(z \in \mathbb{H}\).
The nonvanishing of \(\lambda\) and \(\lambda_{S}\) on \(\mathbb{H}\) allows us to define
\[
\mathcal{L}(z)=\int_{0}^{z} \frac{\lambda^{\prime}(w)}{\lambda(w)} d w \quad \text { and } \quad \mathcal{L}_{S}(z)=-\int_{z}^{\infty} \frac{\lambda_{S}^{\prime}(w)}{\lambda_{S}(w)} d w,
\]
where the contours are chosen to approach the singularities 0 or \(\infty\) on vertical lines. These functions satisfy
\[
\mathcal{L}(i t)=\log (\lambda(i t)) \quad \text { and } \quad \mathcal{L}_{S}(i t)=\log \left(\lambda_{S}(i t)\right)=\log (1-\lambda(i t))
\]
for \(t>0\), and as such are holomorphic functions for which \(e^{\mathcal{L}}=\lambda\) and \(e^{\mathcal{L}_{S}}=\lambda_{S}\); however, they are not in general the principal branches of the logarithms of \(\lambda\) or \(\lambda_{S}\). We note the asymptotics
\[
\begin{aligned}
\mathcal{L}(z) & =\pi i z+4 \log (2)-8 q^{1 / 2}+O(q) \quad \text { and } \\
\mathcal{L}_{S}(z) & =-16 q^{1 / 2}-\frac{64 q^{3 / 2}}{3}+O\left(q^{5 / 2}\right)
\end{aligned}
\]
as \(q \rightarrow 0\), where \(q^{n / 2}=e^{2 \pi i n z / 2}\).
The functions \(\mathcal{L}\) and \(\mathcal{L}_{S}\) have the transformation properties
\[
\begin{array}{ll}
\left.\mathcal{L}\right|_{0} T=\mathcal{L}-\mathcal{L}_{S}+\pi i, & \left.\mathcal{L}_{S}\right|_{0} T=-\mathcal{L}_{S}, \\
\left.\mathcal{L}\right|_{0} S=\mathcal{L}_{S}, & \left.\mathcal{L}_{S}\right|_{0} S=\mathcal{L} .
\end{array}
\]

Indeed, the last pair of assertions follows directly from the definitions and holomorphy. The first two assertions, which read
\[
\mathcal{L}(z+1)=\mathcal{L}(z)-\mathcal{L}_{S}(z)+\pi i \quad \text { and } \quad \mathcal{L}_{S}(z+1)=-\mathcal{L}_{S}(z),
\]
are proved by showing that the derivatives of both sides are equal (using the derivatives of the identities in (2.15)) and by comparing the asymptotics (2.16) to determine the constant of integration.
2.2. Elliptic integrals. We normalize the complete elliptic integral of the first kind by
\[
K(m)=\int_{0}^{\pi / 2} \frac{d \theta}{\sqrt{1-m \sin ^{2} \theta}}
\]
and of the second kind by
\[
E(m)=\int_{0}^{\pi / 2} \sqrt{1-m \sin ^{2} \theta} d \theta
\]
Note that many references, such as [38, Chapter 19], define \(K\) and \(E\) in terms of the elliptic modulus \(k\), so that the complete elliptic integrals are what we call \(k \mapsto K\left(k^{2}\right)\) and \(k \mapsto E\left(k^{2}\right)\). Our normalization is less principled from the perspective of elliptic function theory, but it has the advantage of simplifying various expressions that occur later in our paper.

These elliptic integrals satisfy a plethora of beautiful identities, a few of which we list below. First, \(E\) and \(K\) are related by
\[
K^{\prime}(m)=\frac{E(m)}{2 m(1-m)}-\frac{K(m)}{2 m} .
\]
(Here, \(K^{\prime}\) denotes the derivative of \(K\). In the elliptic function literature, \(K^{\prime}\) is often used instead to denote the elliptic integral with respect to the complementary modulus \(k^{\prime}=\sqrt{1-k^{2}}\).) Legendre proved the identity
\[
K(m) E(1-m)+E(m) K(1-m)-K(m) K(1-m)=\frac{\pi}{2}
\]
(see [35, pp. 68-69]). The two identities above can be combined to obtain
\[
K(m) K^{\prime}(1-m)+K^{\prime}(m) K(1-m)=\frac{\pi}{4 m(1-m)} .
\]
In other words, the Wronskian of \(K\) and \(m \mapsto K(1-m)\) has a simple form.
Elliptic integrals are also related to the modular forms of Section 2.1 via classical identities dating back to Jacobi. For \(z \in \mathbb{H}\) on the imaginary axis, the key identity is the inversion formula
\[
\Theta_{3}(z)^{2}=2 \pi^{-1} K(\lambda(z))
\]
(see [54, §21.61 and §22.301] or [45, Theorem 5.8]). It follows that for such \(z\),
\[
\begin{aligned}
U(z) & =4 \pi^{-2} K(\lambda(z))^{2}, \\
V(z) & =4 \pi^{-2} \lambda(z) K(\lambda(z))^{2}, \quad \text { and } \\
W(z) & =4 \pi^{-2} \lambda_{S}(z) K(\lambda(z))^{2},
\end{aligned}
\]
because \(U=\Theta_{3}^{4}, \lambda=V / U\), and \(U=V+W\). Using (2.14) and Jacobi's transformation law
\[
\Theta_{3}(-1 / z)^{2}=-i z \Theta_{3}(z)^{2}
\]
(which follows immediately from Poisson summation), we obtain
\[
\frac{K(1-\lambda(z))}{K(\lambda(z))}=-i z .
\]
Differentiation combined with (2.19) yields the identity
\[
\lambda^{\prime}(z)=4 i \pi^{-1} \lambda(z)(1-\lambda(z)) K(\lambda(z))^{2} .
\]
Finally, we can use (2.7), (2.12), (2.18), and (2.20) to write
\[
E_{2}(z)=4 \pi^{-2} K(\lambda(z))(3 E(\lambda(z))-(2-\lambda(z)) K(\lambda(z))) .
\]
In Section 6 we will use equations (2.12), (2.20), (2.21), and (2.22) to write the restriction of elements of \(\mathcal{M}^{!}(\Gamma(2))\) (and related quasimodular expressions) to the imaginary axis in terms of elliptic integrals of \(\lambda\).

The elliptic integrals \(E\) and \(K\) are holomorphic in the open unit disk. Their behavior near 1 is governed by
\[
E(1-z)=A_{1}(z)+A_{2}(z) \log (z) \quad \text { and } \quad K(1-z)=A_{3}(z)+A_{4}(z) \log (z),
\]
where each \(A_{j}\) is a holomorphic function on the open unit disk with real Taylor coefficients about the origin (see [38, Section 19.12] for explicit formulas). Furthermore, \(A_{1}\) and \(A_{3}\) have nonnegative coefficients, while \(A_{2}\) and \(A_{4}\) have nonpositive coefficients.
2.3. Radial Schwartz functions. For a smooth function \(f\) on \(\mathbb{R}^{d}\), define the Schwartz seminorms by
\[
\|f\|_{\alpha, \beta}=\sup _{x \in \mathbb{R}^{d}}\left|x^{\alpha} \partial^{\beta} f(x)\right|,
\]
for \(\alpha, \beta \in \mathbb{Z}_{\geq 0}^{d}\), where we use the multi-index notation
\[
x^{\alpha}=x_{1}^{\alpha_{1}} \cdots x_{d}^{\alpha_{d}} \quad \text { and } \quad \partial^{\beta}=\left(\frac{\partial}{\partial x_{1}}\right)^{\beta_{1}} \cdots\left(\frac{\partial}{\partial x_{d}}\right)^{\beta_{d}} .
\]
By definition, \(f\) is a Schwartz function if and only if \(\|f\|_{\alpha, \beta}<\infty\) for all \(\alpha\) and \(\beta\), and these seminorms define the Schwartz space topology on \(\mathcal{S}\left(\mathbb{R}^{d}\right)\). The radial Schwartz space \(\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\) is the subspace of radial functions in \(\mathcal{S}\left(\mathbb{R}^{d}\right)\), with the induced topology.

Lemma 2.1. A Schwartz function \(f\) on \(\mathbb{R}^{d}\) is radial if and only if there exists an even Schwartz function \(f_{0}\) on \(\mathbb{R}\) such that \(f(x)=f_{0}(|x|)\) for all \(x \in \mathbb{R}^{d}\). Furthermore, the map \(f_{0} \mapsto f\) is an isomorphism of topological vector spaces from \(\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{1}\right)\) to \(\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\).

Of course \(\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{1}\right)\) consists of the even functions in \(\mathcal{S}\left(\mathbb{R}^{1}\right)\). For a proof of Lemma 2.1 (in fact, of a slightly stronger result), see [25, Section 3].

