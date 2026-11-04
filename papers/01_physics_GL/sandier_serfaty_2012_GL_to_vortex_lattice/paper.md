---
title: "From the Ginzburg-Landau model to vortex lattice problems"
author: ["Etienne Sandier", "Sylvia Serfaty"]
---

Etienne Sandier · Sylvia Serfaty

[原版 PDF](source.pdf) · [全部论文](../../../library.md)

> [!abstract] Abstract
> We introduce a "Coulombian renormalized energy" $W$ which is a logarithmic type of interaction between points in the plane, computed by a "renormalization." We prove various of its properties, such as the existence of minimizers, and show in particular, using results from number theory, that among lattice configurations the triangular lattice is the unique minimizer. Its minimization in general remains open.
>
> Our motivation is the study of minimizers of the two-dimensional Ginzburg-Landau energy with applied magnetic field, between the first and second critical fields $H_{c_{1}}$ and $H_{c_{2}}$. In that regime, minimizing configurations exhibit densely packed triangular vortex lattices, called Abrikosov lattices. We derive, in some asymptotic regime, $W$ as a $\Gamma$-limit of the Ginzburg-Landau energy. More precisely we show that the vortices of minimizers of Ginzburg-Landau, blown-up at a suitable scale, converge to minimizers of $W$, thus providing a first rigorous hint at the Abrikosov lattice. This is a next order effect compared to the mean-field type results we previously established.
>
> The derivation of $W$ uses energy methods: the framework of $\Gamma$-convergence, and an abstract scheme for obtaining lower bounds for "2-scale energies" via the ergodic theorem that we introduce.

Second version, January 2012

keywords: Ginzburg-Landau, vortices, Abrikosov lattice, triangular lattice, renormalized energy, Gamma-convergence. MSC classification: 35B25, 82D55, 35Q99, 35J20, 52C17.

## 1 Introduction

In this paper, we are interested in deriving a "Coulombian renormalized energy" from the Ginzburg-Landau model of superconductivity. We will start by defining and presenting the renormalized energy in Section 1.1, then state some results about it in Section 1.2. In Section 1.3, we then present an abstract method for lower bounds for two-scale energies using ergodic theory. In Sections 1.5-1.10 we turn to the Ginzburg-Landau model, and give our main results about it as well as ingredients for the proof.

### 1.1 The Coulombian renormalized energy $W$

The interaction energy $W$ that we wish to define just below is a natural energy for the Coulombian interaction of charged particles in the plane screened by a uniform background: it could be called a "screened Coulombian renormalized energy". It can be seen in our context as the analogue for an infinite number of points in $\mathbb{R}^{2}$ of the renormalized energy $W$ introduced in Bethuel-Brezis-Hélein \[BBH\] for a finite number of points in a bounded domain, or of the

Kirchhof-Onsager function. We believe that this energy is quite ubiquitous in all problems that have an underlying Coulomb interaction: it already arises in the study of weighted Fekete sets and of the statistical mechanics of Coulomb gases and random matrices \[SS6\], as well as a limit in some parameter regime for the Ohta-Kawasaki model \[GMS2\]. In \[SS7\] we introduce a one-dimensional analogue (a renormalized logarithmic interaction for points on the line) which we also connect to one-dimensional Fekete sets as well as "log gases" and random matrices.

We will discuss more at the end of this subsection and in the next, but let us first give the precise definition.

In all the paper, $B_{R}$ denotes the ball centered at 0 and of radius $R$, and $|\cdot|$ denotes the area of a set.

**Definition 1.1**. Let $m$ be a positive number. Let $j$ be a vector field in $\mathbb{R}^{2}$. We say $j$ belongs to the admissible class $\mathcal{A}_{m}$ if

$$
\operatorname{curl} j=\nu-m, \quad \operatorname{div} j=0,
$$

where $\nu$ has the form

$$
\nu=2 \pi \sum_{p \in \Lambda} \delta_{p} \quad \text { for some discrete set } \Lambda \subset \mathbb{R}^{2} \text {, }
$$

and

$$
\frac{\nu\left(B_{R}\right)}{\left|B_{R}\right|} \quad \text { is bounded by a constant independent of } R>1 \text {. }
$$

For any family of sets $\left\{\mathbf{U}_{R}\right\}_{R>0}$ in $\mathbb{R}^{2}$ we use the notation $\chi_{\mathbf{U}_{R}}$ for positive cutoff functions satisfying, for some constant $C$ independent of $R$,

$$
\left|\nabla \chi_{\mathbf{U}_{R}}\right| \leq C, \quad \operatorname{Supp}\left(\chi_{\mathbf{U}_{R}}\right) \subset \mathbf{U}_{R}, \quad \chi_{\mathbf{U}_{R}}(x)=1 \text { if } d\left(x, \mathbf{U}_{R}{ }^{c}\right) \geq 1 .
$$

We will always implicitly assume that $\left\{\mathbf{U}_{R}\right\}_{R>0}$ is an increasing family of bounded open sets, and we will use the following set of additional assumptions:

- • 

  

$$
\left\{\mathbf{U}_{R}\right\} \text { is a Vitali family and } \lim _{R \rightarrow+\infty} \frac{\left|\left(\lambda+\mathbf{U}_{R}\right) \Delta \mathbf{U}_{R}\right|}{\left|\mathbf{U}_{R}\right|}=0 .
$$

  for any $\lambda \in \mathbb{R}^{2}$. Here, a Vitali family (see \[Ri\]) means that the intersection of the closures is $\{0\}$, that $R \mapsto\left|\mathbf{U}_{R}\right|$ is left continuous, and that $\left|\mathbf{U}_{R}-\mathbf{U}_{R}\right| \leq C\left|\mathbf{U}_{R}\right|$ for some constant $C>0$ independent of $R$.

- -  There exists $\theta<2$ such that for any $R>0$

  

$$
\mathbf{U}_{R}+B(0,1) \subset \mathbf{U}_{R+C}, \quad \mathbf{U}_{R+1} \subset \mathbf{U}_{R}+B(0, C), \quad\left|\mathbf{U}_{R+1} \backslash \mathbf{U}_{R}\right|=O\left(R^{\theta}\right) .
$$

**Definition 1.2**. The Coulombian renormalized energy $W$ is defined, for $j \in \mathcal{A}_{m}$, by

$$
W(j)=\limsup _{R \rightarrow \infty} \frac{W\left(j, \chi_{B_{R}}\right)}{\left|B_{R}\right|},
$$

where for any function $\chi$ we denote

$$
W(j, \chi)=\lim _{\eta \rightarrow 0}\left(\frac{1}{2} \int_{\mathbb{R}^{2} \backslash \cup_{p \in \Lambda} B(p, \eta)} \chi|j|^{2}+\pi \log \eta \sum_{p \in \Lambda} \chi(p)\right) .
$$

We similarly define the renormalized energy relative to the family $\left\{\mathbf{U}_{R}\right\}_{R>0}$ by

$$
W_{U}(j)=\limsup _{R \rightarrow \infty} \frac{W\left(j, \chi_{\mathbf{U}_{R}}\right)}{\left|\mathbf{U}_{R}\right|} .
$$

Let us make several remarks about the definition.

- 1.  We will see in Theorem 1 that the value of $W$ does not depend on $\left\{\chi_{B_{R}}\right\}_{R}$ as long as it satisfies (1.3). The corresponding statement holds for $W_{U}$ under the assumptions (1.4)-(1.5).

- 2.  Since in the neighborhood of $p \in \Lambda$ we have curl $j=2 \pi \delta_{p}-1$, div $j=0$, we have near $p$ the decomposition $j(x)=\nabla^{\perp} \log |x-p|+f(x)$ where $f$ is smooth, and it easily follows that the limit (1.7) exists. It also follows that $j$ belongs to $L_{\text {loc }}^{p}$ for any $p<2$.

- 3.  From (1.1) we have $j=-\nabla^{\perp} H$ for some $H$, and then

  

$$
-\Delta H=2 \pi \sum_{p \in \Lambda} \delta_{p}-m
$$

  Then the energy in (1.7) can be seen as the (renormalized) interaction energy between the "charged particles" at $p \in \Lambda$ and between them and a constant background $-m$. We prefer to take $j=-\nabla^{\perp} H$ as the unknown, though, because it is related to the superconducting current $j_{\varepsilon}$.

- 4.  We will see in Theorem 1 that the minimizers and the value of the minimum of $W_{U}$ are independent of $U$, provided (1.4) and (1.5) hold. However there are examples of admissible $j$ ’s (nonminimizers) for which $W_{U}(j)$ depends on the family of shapes $\left\{\mathbf{U}_{R}\right\}_{R>0}$ which is used.

- 5.  Because the number of points is infinite, the interaction over large balls needs to be normalized by the volume and thus $W$ does not feel compact perturbations of the configuration of points. Even though the interactions are long-range, this is not difficult to justify rigorously.

- 6.  The cut-off function $\chi_{R}$ cannot simply be replaced by the characteristic function of $B_{R}$ because for every $p \in \Lambda$

  

$$
\lim _{\substack{R \rightarrow|p| \\ R<|p|}} W\left(j, \mathbf{1}_{B_{R}}\right)=+\infty, \quad \lim _{\substack{R \rightarrow|p| \\ R>|p|}} W\left(j, \mathbf{1}_{B_{R}}\right)=-\infty .
$$

- 7.  It is easy to check that if $j$ belongs to $\mathcal{A}_{m}$ then $j^{\prime}=\frac{1}{\sqrt{m}} j(\cdot / \sqrt{m})$ belongs to $\mathcal{A}_{1}$ and

  

$$
W(j)=m\left(W\left(j^{\prime}\right)-\frac{1}{4} \log m\right) .
$$

  so we may reduce to the study of $W$ over $\mathcal{A}_{1}$.

When the set of points $\Lambda$ is periodic with respect to some lattice $\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}$ then it can be viewed as a set of $n$ points $a_{1}, \cdots, a_{n}$ over the torus $\mathbb{T}_{(\vec{u}, \vec{v})}=\mathbb{R}^{2} /(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v})$. There also exists a unique periodic (with same period) $j_{\left\{a_{i}\right\}}$ with mean zero and satisfying (1.1) for some $m$ which from (1.1) and the periodicity of $j_{\left\{a_{i}\right\}}$ must be equal to $2 \pi n$ divided by the surface of the periodicity cell. Moreover $j_{\left\{a_{i}\right\}}$ minimizes $W$ among $(\vec{u}, \vec{v})$-periodic solutions of (1.1) (see Proposition 3.1). The computation of $W$ in this setting where both $\Lambda$ and $j$ are periodic is quite simpler (the need for the limit $R \rightarrow \infty$ and the cutoff function disappear). By the scaling formula (1.9), we may reduce to working in $\mathcal{A}_{n}$ in a situation where the volume of the torus is $2 \pi$. Then we will see in Section 3.1 the following

**Lemma 1.3**. With the above notation, we have

$$
W\left(j_{\left\{a_{i}\right\}}\right)=\frac{1}{2} \sum_{i \neq j} G\left(a_{i}-a_{j}\right)+n c_{(\vec{u}, \vec{v})}
$$

where $c_{(\vec{u}, \vec{v})}$ is a constant depending only on $(\vec{u}, \vec{v})$ and $G$ is the Green function of the torus with respect to its volume form, i.e. the solution to

$$
-\Delta G(x)=2 \pi \delta_{0}-1 \quad \text { in } \quad \mathbb{T}_{(\vec{u}, \vec{v})} .
$$

Moreover, $j_{\left\{a_{i}\right\}}$ is the minimizer of $W(j)$ among all $\mathbb{T}_{(\vec{u}, \vec{v})}$-periodic $j$ ’s satisfying (1.1).

**Remark 1.4**. The Green function of the torus admits an explicit Fourier series expansion, through this we can obtain a more explicit formula for the right-hand side of (1.10):

$$
W\left(j_{\left\{a_{i}\right\}}\right)=\frac{1}{2} \sum_{i \neq j} \sum_{p \in(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v})^{*} \backslash\{0\}} \frac{e^{2 i \pi p \cdot\left(a_{i}-a_{j}\right)}}{4 \pi^{2}|p|^{2}}+\frac{n}{2} \lim _{x \rightarrow 0}\left(\sum_{p \in(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v})^{*} \backslash\{0\}} \frac{e^{2 i \pi p \cdot x}}{4 \pi^{2}|p|^{2}}+\log |x|\right)
$$

where \* refers to the dual of a lattice. The function $\sum_{i \neq j} G\left(a_{i}-a_{j}\right)$ is the sum of pairwise Coulombian interactions between particles on a torus. It arises for example in number theory (Arakelov theory), see La2\] p. 150, where a result attributed to Elkies is stated: $\sum_{i \neq j} G\left(a_{i}-a_{j}\right) \geq-\frac{n}{4} \log n+O(n)$ (on any Riemann surface of genus $\geq 1$ ). Note that we can retrieve this estimate in the case of the torus by using the fact that $\min _{\mathcal{A}_{1}} W$ is finite and formula (1.12) with $m=n$.

So conversely, another way of looking at our energy $W$ is that it provides a way of computing an analogue of $\sum_{i \neq j} G\left(a_{i}-a_{j}\right)$ in an infinite-size domain.

### 1.2 Results and conjecture on the renormalized energy

The following theorem summarizes the basic results about the minimization of $W$. Note that by the scaling relation (1.9) we may reduce to the case of $\mathcal{A}_{1}$, and we have

$$
\min _{\mathcal{A}_{m}} W=m\left(\min _{\mathcal{A}_{1}} W-\frac{1}{4} \log m\right) .
$$

**Theorem 1**. Let $W$ be as in Definition 1.2.

- 1.  Let $\left\{\mathbf{U}_{R}\right\}_{R>0}$ be a family of sets satisfying (1.4)-(1.5), then for any $j \in \mathcal{A}_{1}$, the value of $W_{U}(j)$ is independent of the choice of $\chi_{\mathbf{U}_{R}}$ in its definition as long as it satisfies (1.3).

<!-- -->

- 2.  $W$ is Borel measurable on $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right), p<2$.

- 3.  $\min _{\mathcal{A}_{1}} W_{U}$ is achieved and finite, and it is independent of the choice of $U$, as long as $\left\{\mathbf{U}_{R}\right\}$ satisfies (1.4) -(1.5).

- 4.  There exists a minimizing sequence $\left\{j_{n}\right\}_{n \in \mathbb{N}}$ for $\min _{\mathcal{A}_{1}} W$ consisting of vector-fields which are periodic (with respect to a square lattice of sidelength $\sqrt{2 \pi n}$ ).

The question of identifying the minimum and minimizers of $W$ seems very difficult. In fact it is natural to expect that the triangular lattice (of appropriate volume) minimizes $W$ over any $\mathcal{A}_{m}$, we will come back to this below. We show here a weaker but nontrivial result: the triangular lattice is the unique minimizer among lattice configurations.

When the set of points $\Lambda$ itself is a lattice, i.e. of the form $\mathbb{Z} \vec{u} \oplus \mathbb{Z} \vec{v}$, denoting by $j_{\Lambda}$ the $j$ which is as in Lemma 1.3, that lemma shows that $W\left(j_{\Lambda}\right)$ is equal to $c_{(\vec{u}, \vec{v})}$ and only depends on the lattice $\Lambda$. We will denote it in this case by $W(\Lambda)$. For the sake of generality, we state the result for any volume normalization:

**Theorem 2**. Let $\mathcal{L}=\left\{\Lambda \mid \Lambda\right.$ is a lattice and $\left.j_{\Lambda} \in \mathcal{A}_{m}\right\}$. Then the minimum of $\Lambda \mapsto W(\Lambda)$ over $\mathcal{L}$ is achieved uniquely, modulo rotation, by the triangular lattice

$$
\Lambda_{m}=\sqrt{\frac{4 \pi}{m \sqrt{3}}}\left((1,0) \mathbb{Z} \oplus\left(\frac{1}{2}, \frac{\sqrt{3}}{2}\right) \mathbb{Z}\right) .
$$

The normalizing factor ensures that the periodicity cell has area $2 \pi / m$, or equivalently that $\Lambda_{m} \in \mathcal{A}_{m}$.

**Remark 1.5**. The value of $W$ for the triangular lattice with $m=1$ estimated numerically from formula (3.6) or (3.10) is $\simeq-0.2011$. For the square lattice it is $\simeq-0.1958$.

Theorem 2 is proven by expressing $j_{\Lambda}$ using Fourier series. Then minimizing $W$ over $\mathcal{L}$ is a limit case of minimizing the Epstein $\zeta$ function

$$
\Lambda \mapsto \sum_{p \in \Lambda \backslash\{0\}} \frac{1}{|p|^{2+x}}
$$

over $\mathcal{L}$ when $x \rightarrow 0$. This question was answered by Cassels, Rankin, Ennola, Diananda, \[Cas, Ran, En1, En2, Di\]. In a later self-contained paper \[Mont\], Montgomery shows that the $\zeta$-function is actually the Mellin transform of another classical function from number theory: the Theta function

$$
\theta_{\Lambda}(\alpha)=\sum_{p \in \Lambda} e^{-\pi \alpha|p|^{2}} .
$$

He then deduces the minimality of the $\zeta$ function at the triangular lattice from the corresponding result for the $\theta$ function (we will give more details in Section 3).

The main open question is naturally to show that the triangular lattice is a minimizer among all configurations:

**Conjecture 1**. The lattice $\Lambda_{m}$ being defined as in Theorem 2, we have $W\left(\Lambda_{m}\right)=\min _{\mathcal{A}_{m}} W$.

Note that a minimizer of $W$ cannot be unique since compact perturbations do not affect the value of $W$, as seen in the fifth remark in Section 1.1. However, it could be that the triangular lattice is the only minimizer which is also a local minimizer in the following sense: if $\Lambda^{\prime}$ is any set of points differing from $\Lambda$ by a finite number of points, and $j_{\Lambda^{\prime}}$ a corresponding perturbation of $j_{\Lambda}$, then

$$
\lim _{R \rightarrow \infty} W\left(j_{\Lambda^{\prime}}, \chi_{B_{R}}\right)-W\left(j_{\Lambda}, \chi_{B_{R}}\right) \geq 0 .
$$

(Note that here we do not normalize by $\left|B_{R}\right|$.) A first motivation for this conjecture comes from the physics: in the experiments on superconductors, triangular lattices of vortices, called Abrikosov lattices, are observed, as predicted by the physicist Abrikosov from Ginzburg-Landau theory. But we shall prove here, cf. Theorem 4, that vortices of minimizers of the Ginzburg-Landau energy functional (or rather, their associated "currents") converge in some asymptotic limit to minimizers of $W$, so if one believes experiments show ground states, then it can be expected that the triangular lattice corresponds to a minimizer of $W$. Another motivation for this conjecture is that, returning to the expression (1.6)-(1.7), $W$ can be seen as a renormalized way of computing $\left\|2 \pi \sum_{p} \delta_{p}-1\right\|_{H^{-1}}$, thus minimizing $W$ over $\mathcal{A}_{1}$ is heuristically like trying to minimize $\left\|2 \pi \sum_{p} \delta_{p}-1\right\|_{H^{-1}}$ over points in the plane, or trying to allocate points in the plane in the most uniform manner. By analogy with packing problems and other crystallisation problems, it seems natural, although far out of reach, that this could be accomplished by the triangular lattice. Positive answers are found in \[Rad\] for packing problems, \[Th\] for some very short-range pairwise interaction potential, and one also finds the same conjecture and some supporting arguments in \[CK\] Section 9, for a certain (but different) class of interaction potentials. But we note however again that here the interaction between the points is logarithmic hence long range, in contrast with these known results. Finally, in dimension 1, the situation is much easier, since we can prove in \[SS7\] that the minimum of the one-dimensional analogue of $W$ is indeed achieved by the perfect lattice $\mathbb{Z}$ (suitably rescaled).

We have seen in Theorem 1 that $W$ has a minimizer which is a limit of periodic configurations with large period. This will be used crucially for the energy upper bound on Ginzburg-Landau in Section 7. It also connects the question of minimizing $W$ in all generality to the simpler one of minimizing it in the periodic setting. By the formula (1.10) the problem in the periodic setting reduces to minimizing $\sum_{i \neq j} G\left(a_{i}-a_{j}\right)$ or (1.11) over the torus. The points that achieve such minima (on all types of surfaces) are called Fekete points (or weighted Fekete sets) and are important in potential theory, random matrices, approximation, see \[ST\]. Their average distribution is well-known (see \[ST\]), in our setting it is uniform, but their precise location is more delicate to study (in \[SS6\] we make progress in that direction and connect them to $W$ ). As already mentioned in the last remark of the previous subsection, estimates on the minimum value of $W$ in this setting are also used in number theory.

The energy $W$ also bears some ressemblance with a nonlocal interaction energy related to diblock copolymers, sometimes called "Ohta-Kawasaki model" and studied in particular in a recent paper of Alberti, Choksi and Otto \[ACO\], see also \[Mu, GMS1\] (and previous references therein): there, one also has a logarithmic interaction, but the Dirac masses are replaced by nonsingular charges, and so no renormalization is needed. More precisely the interaction energy is $\|u-m\|_{H^{-1}}$ where $m$ is a fixed constant in \[-1, 1\] and $u$ takes values in $\{-1,1\}$, whose $B V$ norm is also penalized. There, triangular lattice configurations are also observed, it can even be shown \[GMS2\] that the energy $W$ can be derived as a limit in the regime where $m \rightarrow 1$ (in this regime, the problem becomes singular again). Also, the analogue result to our Theorem 2 is proven for that model in \[CO\] using also modular functions. In \[ACO\] it is proven that for all $m \in[-1,1]$ the energy for minimizers is uniformly distributed. Our study of $W$ in Section 4 is similar in spirit. Note that results of equidistribution of energy analogous to \[ACO\] could also most likely be proven with our method.

### 1.3 Lower bounds for two-scale energies via the ergodic theorem

In this subsection we present an abstract framework for proving lower bounds on energies which contain two scales (one much smaller than the other). This framework will then be crucially used in this paper, both for proving the results of $W$ in Theorem 1 and for obtaining the lower bounds for Ginzburg-Landau in Theorem 4 and 5. We believe it is of independent interest as well.

The question is to deduce from a $\Gamma$-convergence (in the sense of De Giorgi) result at a certain scale a statement at a larger scale. The framework can thus be seen as a type of $\Gamma$ -convergence result for 2-scale energies. The lower bound is expressed in terms of a probability measure, which can be seen as a Young measure on profiles (i.e. limits of the configuration functions viewed in the small scale). Following the suggestion of Varadhan, this is achieved by using Wiener’s multiparameter ergodic theorem, as stated in Becker \[Be\]. Alberti and Müller introduced in \[AM\] a different framework for a somewhat similar goal, with a similar notion of Young measure, that they called "Young measures on micropatterns". In contrast with Young measures, these measures (just like ours) are not a probability measure on values taken by the functions, but rather probability measures on the whole limiting profile. The spirit of both frameworks is the same, however Alberti and Müller’s method did not use the ergodic theorem. It was also a bit more general since it dealt with problems that are not homogeneous at the larger scale but admit slowly varying parameters (however we generalize to such dependence in forthcoming work), and it adressed the $\Gamma$-limsup aspect as well. Our method is more rudimentary, but maybe also more flexible. In forthcoming work, we refine it and include a version with dependence on the "slow (larger scale) variable" in \[SS6\], as well as an application to random homogenization in \[BSS\].

Let $X$ denote a Polish metric space (for reference see \[Du\]). When we speak of measurable functions on $X$ we will always mean Borel-measurable. We assume that there exists an $n$ -parameter group of transformations $\theta_{\lambda}$ acting continuously on $X$. More precisely we require that

- -  For all $u \in X$ and $\lambda, \mu \in \mathbb{R}^{n}, \theta_{\lambda}\left(\theta_{\mu} u\right)=\theta_{\lambda+\mu} u, \theta_{0} u=u$.

- -  The map $(\lambda, u) \mapsto \theta_{\lambda} u$ is measurable on $\mathbb{R}^{n} \times X$.

- -  The map $(\lambda, u) \mapsto \theta_{\lambda} u$ is continuous with respect to each variable (hence measurable with respect to both).

Typically we think of $X$ as a space of functions defined on $\mathbb{R}^{n}$ and $\theta$ as the action of translations, i.e. $\theta_{\lambda} u(x)=u(x+\lambda)$.

We also consider a family $\left\{\omega_{\varepsilon}\right\}_{\varepsilon}$ of domains of $\mathbb{R}^{n}$ such that for any $R>0$ and letting $\omega_{\varepsilon, R}=\left\{x \in \omega_{\varepsilon} \mid \operatorname{dist}\left(x, \partial \omega_{\varepsilon}\right)>R\right\}$, we have

$$
\left|\omega_{\varepsilon}\right| \sim\left|\omega_{\varepsilon, R}\right| \text { as } \varepsilon \rightarrow 0 .
$$

In particular the diameter of $\omega_{\varepsilon}$ tends to $+\infty$ as $\varepsilon \rightarrow 0$. Finally we let $\left\{f_{\varepsilon}\right\}_{\varepsilon}$ and $f$ be measurable nonnegative functions on $X$, and assume that for any family $\left\{u_{\varepsilon}\right\}_{\varepsilon}$ such that

$$
\forall R>0, \quad \limsup _{\varepsilon \rightarrow 0} \int_{B_{R}} f_{\varepsilon}\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda<+\infty
$$

the following holds:

- 1.  (Coercivity) $\left\{u_{\varepsilon}\right\}_{\varepsilon}$ admits a convergent subsequence.

- 2.  ( $\Gamma$-liminf) If $\left\{u_{\varepsilon}\right\}_{\varepsilon}$ is a convergent subsequence (not relabeled) and $u$ is its limit, then

  

$$
\liminf _{\varepsilon \rightarrow 0} f_{\varepsilon}\left(u_{\varepsilon}\right) \geq f(u) .
$$

The abstract result is

**Theorem 3**. Let $\left\{\theta_{\lambda}\right\}_{\lambda},\left\{\omega_{\varepsilon}\right\}_{\varepsilon}$ and $\left\{f_{\varepsilon}\right\}_{\varepsilon}, f$ be as above. Let $\left\{\mathbf{U}_{R}\right\}_{R>0}$ be a family satisfying (1.4). Let

$$
F_{\varepsilon}(u)=\int_{\omega_{\varepsilon}} f_{\varepsilon}\left(\theta_{\lambda} u\right) d \lambda .
$$

Assume that $\left\{F_{\varepsilon}\left(u_{\varepsilon}\right)\right\}_{\varepsilon}$ is bounded. Let $P_{\varepsilon}$ be the image of the normalized Lebesgue measure on $\omega_{\varepsilon}$ under the map $\lambda \mapsto \theta_{\lambda} u_{\varepsilon}$. Then $P_{\varepsilon}$ converges along a subsequence to a Borel probability measure $P$ on $X$ invariant under the action $\theta$ and such that

$$
\liminf _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) \geq \int f(u) d P(u)
$$

Moreover, for any family $\left\{\mathbf{U}_{R}\right\}_{R>0}$ satisfying (1.4), we have

$$
\int f(u) d P(u)=\int f^{*}(u) d P(u)
$$

with $f^{*}$ given by

$$
f^{*}(u):=\lim _{R \rightarrow+\infty} \int_{\mathbf{U}_{R}} f\left(\theta_{\lambda} u\right) d \lambda .
$$

In particular, the right-hand side of (1.19) is independent of the choice of $\left\{\mathbf{U}_{R}\right\}_{R>0}$.

**Remark 1.6**. The result (1.19) is simply the ergodic theorem in multiparameter form. Part of the result is that the limit in (1.19) exists for $P$-almost every $u$.

The probability measure $P$ is the "Young measure" on limiting profiles we were referring to before, indeed it encodes the limit of all translates of $u_{\varepsilon}$. Note that $P_{\varepsilon} \rightarrow P$ implies that $P$ almost every $u$ is of the form $\lim _{\varepsilon \rightarrow 0} \theta_{\lambda_{\varepsilon}} u_{\varepsilon}$. The limit defining $f^{*}$ can be viewed as a "cell problem", using the terminology of homogenization, providing the limiting small scale functional.

To illustrate this result, we shall give two examples, in order of increasing generality, both models for what we will use here.

**Example 1**. Consider $X=\mathcal{M}\left(\mathbb{R}^{n}\right)$ the set of positive bounded measures on $\mathbb{R}^{n}$, and $\theta_{\lambda}$ the action of translations of $\mathbb{R}^{n}$. Let $\chi$ be a given nonnegative smooth function with support in the unit ball of $\mathbb{R}^{n}$, and define $f_{\varepsilon}(\mu)=f(\mu)=\int_{\mathbb{R}^{n}} \chi d \mu$. Then one can check that $F_{\varepsilon}$, as defined in (1.17), is

$$
F_{\varepsilon}(\mu)=\frac{1}{\left|\omega_{\varepsilon}\right|} \int_{\mathbb{R}^{n}} \chi * \mathbf{1}_{\omega_{\varepsilon}} d \mu
$$

The result of the theorem (choosing balls for example) is the the assertion that

$$
\liminf _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(\mu_{\varepsilon}\right) \geq \int f(\mu) d P(\mu)=\mathbb{E}^{P}\left(\lim _{R \rightarrow+\infty} \int \chi * \mathbf{1}_{B_{R}} d \mu\right) .
$$

The probability $P$ gives a measure over all limiting profiles of $\mu_{\varepsilon}$ (depending on the centering point), and the result says that the quantity we are computing, here the average of $\mu_{\varepsilon}$ over the large sets $\omega_{\varepsilon}$, can be bounded below by an average, this time over $P$, of a similar quantity for the limiting profiles. This implies in particular that there is a $\mu_{0}$ in the support of $P$, hence of the form $\lim _{\varepsilon \rightarrow 0} \mu_{\varepsilon}\left(\lambda_{\varepsilon}+\cdot\right)$ such that

$$
\liminf _{\varepsilon \rightarrow 0} \frac{1}{\left|\omega_{\varepsilon}\right|} \int_{\mathbb{R}^{n}} \chi * \mathbf{1}_{\omega_{\varepsilon}} d \mu_{\varepsilon} \geq \lim _{R \rightarrow+\infty} \int \chi * \mathbf{1}_{B_{R}} d \mu_{0} .
$$

In other words we can find a good centering sequence $\lambda_{\varepsilon}$ such that the average of $\mu_{\varepsilon}$ over the large sets $\omega_{\varepsilon}$ can be bounded from below by the average over large balls of the limit after centering, $\mu_{0}$. The averages over $\omega_{\varepsilon}$ or $B_{R}$, and the average with respect to $P$ are not of the same nature (in standard ergodic settings, the first ones are usually time averages, while the latter is a space average).

**Example 2**. Let us assume we want to bound from below an energy which is the average over large (as $\varepsilon \rightarrow 0$ ) domains $\omega_{\varepsilon}$ of some nonnegative energy density $e_{\varepsilon}(u)$, defined on a space of functions $X$ (functions over $\mathbb{R}^{n}$ ), $f_{\omega_{\varepsilon}} e_{\varepsilon}(u(x)) d x$, and we know the $\Gamma$-liminf behavior of $e_{\varepsilon}(u)$ on small (i.e. here, bounded) scales, say we know how to prove that $\liminf _{\varepsilon \rightarrow 0} \int_{B_{R}} e_{\varepsilon}(u) d x \geq$ $\int_{B_{R}} e(u) d x$. We cannot always directly apply such a knowledge to obtain a lower bound on the average over large domains, this may be due to a loss of boundary information, or due to the difficulty to reverse limits $R \rightarrow \infty$ and $\varepsilon \rightarrow 0$. (These are two obstructions that we encounter specifically both for Ginzburg-Landau and $W$, as illustrated by the 6th remark in Section 1.1) What we can do is let $\chi$ be a smooth cutoff function as above, and define the functions $f_{\varepsilon}$ by

$$
f_{\varepsilon}(u)=\int e_{\varepsilon}(u(x)) \chi(x) d x
$$

that is $f_{\varepsilon}$ can be seen as the small scale local functional. Since we know the $\Gamma$-liminf behavior of the energy density $e_{\varepsilon}$ on small scales, let us assume we can prove that (1.16) holds for some function(al) $f$, a function on $u$ (we may expect that $f$ will also be of the form $\int e(u(x)) \chi(x) d x$.)

Defining $F_{\varepsilon}$ as in (1.17) and using Fubini’s theorem, we see that

$$
F_{\varepsilon}(u)=\int_{\omega_{\varepsilon}} \int_{\mathbb{R}^{n}} e_{\varepsilon}(u(x+y)) \chi(x) d x d y=\frac{1}{\left|\omega_{\varepsilon}\right|} \int_{z \in \omega_{\varepsilon}-x} \int_{x} e_{\varepsilon}(u(z)) \chi(x) d x d z .
$$

Since $\chi$ is supported in $B_{1}, \int \chi=1$, and $\omega_{\varepsilon}$ satisfies (1.14), we check that

$$
F_{\varepsilon}(u) \sim_{\varepsilon \rightarrow 0} \int_{\omega_{\varepsilon}} e_{\varepsilon}(u(y) d y
$$

hence $F_{\varepsilon}$ is asymptotically equal to the average we wanted to bound from below. We may thus apply the theorem and it yields a lower bound for the desired quantity:

$$
\liminf _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) \geq \int f^{*}(u) d P(u)
$$

with

$$
f^{*}(u)=\lim _{R \rightarrow \infty} f_{B_{R}} f(u(x+\cdot)) d x
$$

The "cell-function" $f^{*}$ is simply an average over large balls of the local $\Gamma$-liminf $f$. If typically $f$ is of the form $\int e(u(x)) \chi(x) d x$ then we can compute by Fubini that

$$
f^{*}(u)=\lim _{R \rightarrow \infty} \frac{1}{\left|B_{R}\right|} \int e(u(x))\left(\chi * \mathbf{1}_{B_{R}}\right)(x) d x
$$

### 1.4 The Ginzburg-Landau model

Our original motivation in this article is to analyze the behaviour of minimizers of the Ginzburg-Landau energy, given by

$$
G_{\varepsilon}(u, A)=\frac{1}{2} \int_{\Omega}\left|\nabla_{A} u\right|^{2}+\left|\operatorname{curl} A-h_{\mathrm{ex}}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} .
$$

This is a celebrated model in physics, introduced by Ginzburg and Landau in the 1950’s as a model for superconductivity. Here $\Omega$ is a two dimensional bounded and simply connected domain, $u$ is a complex-valued function, "order parameter" in physics, describing the local state of the superconductor, $A: \Omega \mapsto \mathbb{R}^{2}$ is the vector potential of the magnetic field $h=$ $\operatorname{curl} A=\nabla \times A$, and $\nabla_{A}$ denotes the operator $\nabla-i A$. Finally the parameter $h_{\mathrm{ex}}$ denotes the intensity of the applied magnetic field and $\varepsilon$ is a constant corresponding to a characteristic lengthscale (of the material). It is the inverse of $\kappa$, the Ginzburg-Landau parameter in physics. We are interested in the $\varepsilon \rightarrow 0$ asymptotics. The quantity $|u|^{2}$ measures the local density of superconducting electron pairs $(|u| \leq 1)$. The material is in the superconducting phase wherever $|u| \simeq 1$ and in the normal phase where $|u| \simeq 0$. We focus our attention on the zeroes of $u$ with nonzero topological degree (recall that $u$ is complex-valued), also known as the vortices of $u$. Here the typical lengthscale of the set where $|u|$ is small, hence of the vortex "cores", is $\varepsilon$.

The Euler-Lagrange equations associated to this energy with natural boundary conditions are the Ginzburg-Landau equations

$$
\begin{cases}-\left(\nabla_{A}\right)^{2} u=\frac{u}{\varepsilon^{2}}\left(1-|u|^{2}\right) & \text { in } \Omega \\ -\nabla^{\perp} h=\left(i u, \nabla_{A} u\right) & \text { in } \Omega \\ h=h_{\mathrm{ex}} & \text { on } \partial \Omega \\ \nu \cdot \nabla_{A} u=0 & \text { on } \partial \Omega .\end{cases}
$$

where $\nabla^{\perp}$ denotes the operator $\left(-\partial_{2}, \partial_{1}\right), \nu$ the outer unit normal to $\partial \Omega$ and $(\cdot, \cdot)$ the canonical scalar product in $\mathbb{C}$ obtained by identifying $\mathbb{C}$ with $\mathbb{R}^{2}$.

This model is also famous as the simplest "Abelian gauge theory". Indeed it admits the $\mathbb{U}(1)$ gauge-invariance : the energy (1.22), the equation (1.23), and all the physical quantities are invariant under the transformation

$$
\left\{\begin{array}{l}
u \rightarrow u e^{i \Phi} \\
A \rightarrow A+\nabla \Phi .
\end{array}\right.
$$

For a more detailed mathematical presentation of the functional, one may refer to \[SS4\] and the references therein.

### 1.5 Physical behaviour: critical fields and vortex lattices

Here and in all the paper $a \ll b$ means $\lim a / b=0$. For $\varepsilon$ small, the minimizers of (1.22) depend on the intensity $h_{\mathrm{ex}}$ of the applied field as follows.

- -  If $h_{\mathrm{ex}}$ is below a critical value called the first critical field and denoted by $H_{c_{1}}$, the superconductor is in the so-called Meissner state characterized by the expulsion of the magnetic field and the fact that $|u| \simeq 1$ everywhere. Vortices are absent in this phase.

- -  If $h_{\mathrm{ex}}$ is above $H_{c_{1}}$, which is equivalent to $\lambda_{\Omega}|\log \varepsilon|$ as $\varepsilon \rightarrow 0$, then energy minimizers have one vortex, then two,... The number of vortices increases with $h_{\mathrm{ex}}$, so as to become equal to leading order to $h_{\mathrm{ex}} / 2 \pi$ for fields much larger than $|\log \varepsilon|$ (see \[SS4\]). In this case, according to the picture we owe to A. Abrikosov and dating back to the late 1950’s, vortices repell each other and organize themselves in triangular lattices named Abrikosov lattices. The theoretical predictions of Abrikosov have received ample experimental confirmation and there are numerous and striking observations of the lattices.

- -  If $h_{\mathrm{ex}}$ increases beyond a second critical value $H_{c_{2}}=1 / \varepsilon^{2}$, another phase transition occurs where superconductivity disappears from the material, except for a boundary layer. Even this boundary layer completely disappears when $h_{\mathrm{ex}}$ is above a third critical field $H_{c_{3}}$.

Since the works of Ginzburg, Landau and Abrikosov, this model has been largely studied in the physics literature. We refer to the classic monographs and textbooks by De Gennes \[DeG\], Saint-James Sarma - Thomas \[SST\], Tinkham \[Ti\].

The above picture describes the phenomenology of the model for small values of $\varepsilon$ (or high values of $\kappa$ ) in a casual way, but by now many rigorous mathematical results support this picture. Except for the third critical field however, whose existence was proven in a strong sense by Fournais and Helffer \[FH1, FH2\], mathematical results really prove the existence of intervals where the transition between the different types of behaviour occur, rather than critical values, with estimates on these intervals as $\varepsilon \rightarrow 0$.

Our goal is the study and description of the vortices in the whole range $H_{c_{1}}<h_{\mathrm{ex}} \ll H_{c_{2}}$, where minimizers of the Ginzburg-Landau energy have a large number of vortices, expected to form Abrikosov lattices.

### 1.6 Connection to earlier mathematical works

There is an abundant mathematical literature related to the study of (1.22) and to the justification of the physics picture above. A relatively extensive bibliography is given in \[SS4\], Chap. 14.

The techniques most relevant to us for the description of vortices originate in the pioneering book of Bethuel-Brezis-Hélein \[BBH\] and have been further expanded by several authors including in particular Jerrard, Soner \[Je, JS\], ourselves, etc... For a more detailed description of these techniques we refer to \[SS4\]. In that book we describe how these techniques allow to derive the asymptotic values of the critical field $H_{c_{1}}$ as $\varepsilon \rightarrow 0$ as well as the mean-field description of minimizers and their vortices in the regimes $h_{\mathrm{ex}} \ll H_{c_{2}}$.

In order to describe the vortices of minimizers, one introduces the vorticity associated to a configuration $(u, A)$, defined by

$$
\mu(u, A)=\operatorname{curl} j(u, A)+\operatorname{curl} A, \quad \text { where } j(u, A):=\left(i u, \nabla_{A} u\right)
$$

is the superconducting current. Here $(a, b)$ denotes the Euclidean scalar product in $\mathbb{C}$ identified with $\mathbb{R}^{2}$, so $j(u, A)$ may also be written as $\frac{i}{2}\left(u \overline{\nabla_{A} u}-\bar{u} \nabla_{A} u\right)$, or as $\rho^{2}(\nabla \varphi-A)$ if $u=\rho e^{i \varphi}$, at least where $\rho \neq 0$.

This vorticity is the appropriate quantity to consider in this context, rather than the quantity curl $\left(i u, \nabla_{A} u\right)$ which could come to mind first. It may be seen as a gauge-invariant version of $\operatorname{curl}(i u, \nabla u)$ which is also (twice) the Jacobian determinant of $u$. Indeed if $A=0$, then $\mu(u, A)=2 \partial_{x} u \times \partial_{y} u$. One can prove (this is the so-called Jacobian estimate, see \[JS, SS4\]) that assuming a suitable bound on $G_{\varepsilon}(u, A)$, the vorticity $\mu(u, A)$ is well approximated, in some weak sense, as $\varepsilon \rightarrow 0$ by a measure of the form $2 \pi \sum_{i} d_{i} \delta_{a_{i}}$. As points of concentration of the vorticity, the points $\left\{a_{i}\right\}_{i}$ are naturally called vortices of $u$ and $d_{i}$, which is an integer, is called the degree of $a_{i}$. The vorticity $\mu(u, A)$ may either describe individual vortices or, after normalization by the number of vortices, their density.

In previous work (summarized in \[SS4\], Chap. 7) we showed that

$$
H_{c_{1}} \sim \lambda_{\Omega}|\log \varepsilon|,
$$

for a constant $\lambda_{\Omega}>\frac{1}{2}$ depending only on $\Omega$ (and such that $\lambda_{\Omega} \rightarrow \frac{1}{2}$ as $\Omega \rightarrow \mathbb{R}^{2}$ ). More precisely, letting $h_{\mathrm{ex}}=\lambda|\log \varepsilon|$, we established by a $\Gamma$-convergence approach that minimizers $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ of $G_{\varepsilon}$ satisfy

$$
\frac{\operatorname{curl} A_{\varepsilon}}{h_{\mathrm{ex}}} \text { converges to } h_{\lambda}, \quad \frac{\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)}{h_{\mathrm{ex}}} \text { converges to } \mu_{\lambda}, \text { as } \varepsilon \rightarrow 0,
$$

where $\mu_{\lambda}=-\Delta h_{\lambda}+h_{\lambda}$, and $h_{\lambda}$ is the solution of the following minimization problem

$$
\min _{h-1 \in H_{0}^{1}(\Omega)} \frac{1}{2 \lambda} \int_{\Omega}|-\Delta h+h|+\frac{1}{2} \int_{\Omega}|\nabla h|^{2}+|h-1|^{2} .
$$

This problem is in turn equivalent to an obstacle problem, and as a consequence there exists a subdomain $\omega_{\lambda}$ such that

$$
\mu_{\lambda}=m_{\lambda} \mathbf{1}_{\omega_{\lambda}}, \quad \text { where } m_{\lambda}=1-\frac{1}{2 \lambda},
$$

and where $\mathbf{1}_{A}$ denotes the characteristic function of $A$. In other words the optimal limiting vortex density $\mu_{\lambda}$ is uniform and equal to $m_{\lambda}$ over a subregion of $\Omega$, completely determined by $\lambda$ i.e. by the applied field $h_{\mathrm{ex}}$. The constant $\lambda_{\Omega}$ introduced in (1.25) is characterized by the fact that $\omega_{\lambda}=\varnothing$ if and only if $\lambda<\lambda_{\Omega}$. Since $\lambda_{\Omega}>\frac{1}{2}$, if $\omega_{\lambda} \neq \varnothing$ we have

$$
1 \geq m_{\lambda} \geq 1-\frac{1}{2 \lambda_{\Omega}}>0 .
$$

Since the number of vortices is proportional to $h_{\mathrm{ex}}=\lambda|\log \varepsilon|$, it tends to $+\infty$ as $\varepsilon \rightarrow 0$. It is also established in \[SS4\] that as $\varepsilon \rightarrow 0$, the minimal energy has the following expansion,

$$
\min G_{\varepsilon}=\frac{1}{2} h_{\mathrm{ex}} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}} \int_{\Omega} \mu_{\lambda}+\frac{h_{\mathrm{ex}}^{2}}{2} \int_{\Omega}\left|\nabla h_{\lambda}\right|^{2}+\left|h_{\lambda}-1\right|^{2}+o\left(h_{\mathrm{ex}} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}\right) .
$$

When the applied field is much larger than $|\log \varepsilon|$, but much less than $1 / \varepsilon^{2}$, (1.26) and (1.30) still hold, replacing $\lambda$ by $+\infty$. In this case $h_{\lambda}=1$ and $\omega_{\lambda}=\Omega$.

There are other cases where the distribution of vortices for minimizers of the Ginzburg-Landau functional is understood. First in a periodic setting: Minimizing the Ginzburg-Landau energy among configurations $(u, A)$ which are periodic (modulo gauge equivalence) with respect to a certain lattice independent of $\varepsilon$, one obtains (see \[Ay, AyS\]) as above a limiting vortex density $\mu_{\lambda}=-\Delta h_{\lambda}+h_{\lambda}$ where $h_{\lambda}$ minimizes the energy in (1.27) among periodic functions. The minimizer in this case is clearly a constant, which is easily found to be $\max \left(1-\frac{1}{2 \lambda}, 0\right)$.

Second, in the regime of applied fields $h_{\mathrm{ex}}$ where the number of vortices tends to $+\infty$, but is negligible compared to $|\log \varepsilon|$, (this corresponds to applied fields such that $\log |\log \varepsilon| \ll$ $h_{\mathrm{ex}}-\lambda_{\Omega}|\log \varepsilon| \ll|\log \varepsilon|$ as $\varepsilon \rightarrow 0$ ), it is shown in \[SS4\] that for simply connected domains satisfying a certain generic property (see (1.31) below) - including convex domains - vortices concentrate around a single point (a finite number of points for general simply connected domains). Then, blowing up at the suitable scale and normalizing the vorticity, one obtains in the limit a probability measure $\mu$ which describes the distribution of vortices around the point, and $\mu$ is the unique minimizer among probability measures in $\mathbb{R}^{2}$ of

$$
I(\mu)=-\pi \iint \log |x-y| d \mu(x) d \mu(y)+\pi \int Q(x) d \mu(x)
$$

Note that here $Q$ is a positive definite quadratic form which depends on the domain $\Omega$. It is the Hessian of a certain function at the point of concentration of the vortices. Note that the precise regime of applied field modifies the number of vortices, i.e. the normalizing factor of the vorticity, and the scaling, but does not influence the limit distribution $\mu$, which is a characteristic of $Q$.

In our previous work, the treatment for the "intermediate" regime $\log |\log \varepsilon| \ll h_{\mathrm{ex}}-$ $\lambda_{\Omega}|\log \varepsilon| \ll|\log \varepsilon|$ and for the regime $h_{\mathrm{ex}}=\lambda|\log \varepsilon|, \lambda>\lambda_{\Omega}$ were different, the former one being more delicate. Here we provide (and this is part of the technical difficulties) a unified approach for both, and treat all regimes $h_{\mathrm{ex}} \ll H_{c_{2}}$ where the number of vortices is blowing up.

### 1.7 Main result on Ginzburg-Landau

The mean field description above tells us that the vortices tend to be distributed uniformly in $\omega_{\lambda}$ but is insensitive to the pattern formed by vortices. This pattern is in fact, as we shall see, selected by the minimization of the next term in the asymptotic expansion of the energy as $\varepsilon \rightarrow 0$. The proof of this is achieved in this paper by a splitting of the energy that separates the leading order term found in (1.30) from a remainder term, and then by studying the remainder term after blow up at the scale of the expected intervortex distance, which from the above considerations is of the order of $1 / \sqrt{h_{\mathrm{ex}}}$; this remainder term is then shown to $\Gamma$-converge to $W$ (as introduced in Section 1.1), hence allows to distinguish among vortex configurations.

As before, we use the current $j(u, A)=\left(i u, \nabla_{A} u\right)$ (cf. (1.24)) to describe the vortex locations, we study through the abstract framework of Section 1.3 the probability measure carried by all possible limiting profiles of blow ups of $j$ at the scale $1 / \sqrt{h_{\mathrm{ex}}}$ centered at all possible blow-up points in $\omega_{\lambda}$, and show that this probability is concentrated on minimizers of $W$.

Before stating the simplest form of our main result, let us explain the main assumptions we need to make. First, we make the simplifying assumption that the domain $\Omega$ is convex. This is only used at one point in the proof (the upper bound construction) and avoids the possibility that $\omega_{\lambda}$ may have cusps. We believe our results still hold without this restriction. Then letting $h_{0}$ be the solution to $-\Delta h_{0}+h_{0}=0$ with $h_{0}=1$ on $\partial \Omega$ - which is consistent with the definition of $h_{\lambda}$ in (1.27) - it is known (see Caffarelli-Friedman \[CF\], the result in dimensions greater than two can be found in \[KL\]) that in the case where $\Omega$ is convex, $h_{0}$ is strictly convex hence achieves its minimum at a unique point $x_{0} \in \Omega$. Moreover this minimum is nondegenerate:

$$
\min _{\Omega} h_{0} \text { is achieved at a unique point } x_{0} \text { and } Q:=D^{2} h_{0}\left(x_{0}\right) \text { is positive definite. }
$$

For a family $\left(u_{\varepsilon}, A_{\varepsilon}\right)$, we denote

$$
\tilde{\jmath}_{\varepsilon, x}(\cdot):=\frac{1}{\sqrt{h_{\mathrm{ex}}}} j\left(u_{\varepsilon}, A_{\varepsilon}\right)\left(x+\frac{\cdot}{\sqrt{h_{\mathrm{ex}}}}\right)
$$

their blown-up current, where in the right-hand side $j\left(u_{\varepsilon}, A_{\varepsilon}\right)$ is implicitly extended by 0 outside the domain $\Omega$.

We have

**Theorem 4**. Assume that $\Omega$ is convex, so that (1.31) is satisfied, and that

$$
h_{\mathrm{ex}}=\lambda|\log \varepsilon| \text { with } \lambda>\lambda_{\Omega} .
$$

Let $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ be a minimizer of $G_{\varepsilon}$, and let $\tilde{\jmath}_{\varepsilon, x}$ be as in (1.32) for $x \in \omega_{\lambda}$. Then, given $1<p<2$, there exists a probability measure $P$ on $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ such that the following hold:

- 1.  Up to extraction, for any bounded continuous function $\Phi$ on $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$, we have

  

$$
\lim _{\varepsilon \rightarrow 0} \frac{1}{\left|\omega_{\lambda}\right|} \int_{\omega_{\lambda}} \Phi\left(\tilde{\jmath}_{\varepsilon, x}\right) d x=\int \Phi(j) d P(j)
$$

- 2.  $P$-almost every $j$ minimizes $W$ over $\mathcal{A}_{m_{\lambda}}$ and

  

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)=G_{\varepsilon}^{N_{0}}+h_{\mathrm{ex}}\left|\omega_{\lambda}\right|(\min W+c s t)+o\left(h_{\mathrm{ex}}\right) \quad \text { as } \varepsilon \rightarrow 0,
$$

  where $G_{\varepsilon}^{N_{0}} \in \mathbb{R}$ is explicited in (1.39) below.

We may informally describe $G_{\varepsilon}^{N_{0}}$ : It is the minimum value for an obstacle problem similar to (1.27). But whereas (1.27) is derived assuming the vortex energy is $\pi|\log \varepsilon|$, to obtain $G_{\varepsilon}^{N_{0}}$ we must use instead the more precise value $\pi\left|\log \varepsilon^{\prime}\right|$, where

$$
\varepsilon^{\prime}=\varepsilon \sqrt{h_{\mathrm{ex}}} .
$$

As $\varepsilon \rightarrow 0$ we have $|\log \varepsilon| \approx\left|\log \varepsilon^{\prime}\right|$, but using $\left|\log \varepsilon^{\prime}\right|$ induces a correction which is not $o\left(h_{\mathrm{ex}}\right)$, hence is important to us.

As we have seen in Section 1.2, $W$ allows to distinguish between configurations of points since it distinguishes between lattices, and it is expected to favor the triangular lattice. The result of Theorem 4 can be informally understood as follows: if one chooses a point at random in $\omega_{\lambda}$ and blows up at the scale $1 / \sqrt{h_{\mathrm{ex}}}$, then in the limit $\varepsilon \rightarrow 0$, almost surely (with respect to the blow up center), one sees a minimizer of $W$. This derivation of this limiting energy $W$ is, to our knowledge, the first rigorous justification of the Abrikosov triangular lattice in this regime: at least the triangular lattice is the best among lattice configurations, and it is conjectured to be a global minimizer (see Section 1.2).

In Theorem 5 below, we will give a more precise and a full $\Gamma$-convergence version of Theorem 4, valid for the other regimes of applied field where vortex lattices are expected to arise. The latter result encompasses the regimes of Theorems 1.3, 1.4 and 1.5 in \[SS4\] and allows to reprove these results.

Returning to the reference to the Theta function (1.13) in Section 1.2, it is striking to observe that the problem of minimizing the Theta function also arises in the context of Ginzburg-Landau, but in a very different regime: when $h_{\mathrm{ex}} \sim H_{c_{2}}$ or more precisely when $h_{\mathrm{ex}}=\frac{b}{\varepsilon^{2}}$ with $b \nearrow 1$. As seen in SS2, AS this is a regime which is essentially linear (contrarily to the one we study here) and the energy minimization can be reduced to the minimization of a function on a finite dimensional space (the "lowest Landau level"- this is essentially the result of Abrikosov’s original calculation). This function can be viewed as the linear analogue of $W$ and reduces, in the case where the points are on a lattice, to the $\theta$ function $\theta_{\Lambda}$ (and so again the optimal lattice is the triangular one). In that sense the limiting lattice energies for Ginzburg-Landau in the regime $H_{c_{1}} \ll h_{\mathrm{ex}} \ll H_{c_{2}}$ and in the regime $h_{\mathrm{ex}} \sim H_{c_{2}}$ can be viewed as Mellin transforms of each other.

We now go into more detail on the method of the proof of Theorem 4. It follows from a result of $\Gamma$-convergence, i.e. by showing a general lower bound for the energy and a matching upper bound via an explicit construction. Thus the minimality of $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ and the Euler-Lagrange equation it solves is not used per se. The proof of the lower bound involves three ingredients: an energy splitting, a blow-up, and the abstract method of Theorem 3.

### 1.8 The energy splitting

The first ingredient of the proof, detailed in Section 5, is a new algebraic splitting of the energy, which allows to isolate the constant leading order part from the next-order.

First we define a mean field $h_{0, \varepsilon}$ similar to $h_{\mathrm{ex}} h_{\lambda}$, except that when computing it we take more precisely into account the cost of a vortex which is $\pi\left|\log \varepsilon^{\prime}\right|$, where we recall $\varepsilon^{\prime}=\varepsilon \sqrt{h_{\mathrm{ex}}}$. Accordingly, assuming $h_{\mathrm{ex}}<1 / \varepsilon^{2}$, we let $h_{0, \varepsilon}$ be the minimizer of

$$
\min _{h-h_{\mathrm{ex}} \in H_{0}^{1}(\Omega)} \frac{1}{2}\left|\log \varepsilon^{\prime}\right| \int_{\Omega}|-\Delta h+h|+\frac{1}{2} \int_{\Omega}|\nabla h|^{2}+\left|h-h_{\mathrm{ex}}\right|^{2} .
$$

Thus $h_{0, \varepsilon} / h_{\mathrm{ex}}$ solves (1.27), with $\lambda$ replaced by $\lambda_{\varepsilon}=\frac{h_{\mathrm{ex}}}{\left|\log \varepsilon^{\prime}\right|}$. This is equivalent (see \[Br, BS\]) to saying that $h_{0, \varepsilon} / h_{\mathrm{ex}}$ minimizes the $H^{1}$ norm subject to the constraints $h_{0, \varepsilon} / h_{\mathrm{ex}}=1$ on $\partial \Omega$ and

$$
\frac{h_{0, \varepsilon}}{h_{\mathrm{ex}}} \geq m_{0, \varepsilon}:=1-\frac{\left|\log \varepsilon^{\prime}\right|}{2 h_{\mathrm{ex}}} \quad \text { in } \Omega .
$$

In other words $h_{0, \varepsilon}$ is the solution to an obstacle problem with constant obstacle. Letting then $\mu_{0, \varepsilon}=-\Delta h_{0, \varepsilon}+h_{0, \varepsilon}$, we have

$$
\mu_{0, \varepsilon}=m_{0, \varepsilon} h_{\mathrm{ex}} \mathbf{1}_{\omega_{0, \varepsilon}}, \quad \text { where } \quad \omega_{0, \varepsilon}=\left\{x \mid h_{0, \varepsilon}(x)=h_{\mathrm{ex}} m_{0, \varepsilon}\right\} .
$$

We define

$$
N_{0}=\frac{1}{2 \pi} \int_{\Omega} \mu_{0, \varepsilon} .
$$

The splitting function could be taken to be $h_{0, \varepsilon}$ in most regimes of applied field. Then one should define $G_{\varepsilon}^{N_{0}}$ in Theorem 4 as

$$
G_{\varepsilon}^{N_{0}}:=\pi N_{0}\left|\log \varepsilon^{\prime}\right|+\frac{1}{2}\left\|h_{0, \varepsilon}-h_{\mathrm{ex}}\right\|_{H^{1}(\Omega)}^{2},
$$

where $\|\cdot\|_{H^{1}}$ denotes the Sobolev space norm $\left(\|\cdot\|_{L^{2}}^{2}+\|\nabla \cdot\|_{L^{2}}^{2}\right)^{\frac{1}{2}}$. However, when $h_{\mathrm{ex}}-\lambda_{\Omega}|\log \varepsilon| \ll|\log \varepsilon|$ - i.e. when the number of vortices is small compared to $h_{\mathrm{ex}}$ though divergent as $\varepsilon \rightarrow 0$ - then (1.35), which is a refinement of (1.27), must itself be refined to take into account the constraint that the vorticity is quantized. For the other regimes, the error made by ignoring this constraint is negligible in our analysis.

More precisely, given $N$ such that $0 \leq N \leq \frac{1}{2 \pi} h_{\mathrm{ex}}|\Omega|$, we consider $h_{\varepsilon, N}$ the minimizer of

$$
\min _{\substack{h-h_{\mathrm{ex}} \in H_{0}^{1}(\Omega) \\ \int_{\Omega}|\Delta h+h|=2 \pi N}} \frac{1}{2} \int_{\Omega}|\nabla h|^{2}+\left|h-h_{\mathrm{ex}}\right|^{2},
$$

and we define

$$
G_{\varepsilon}^{N}:=\pi N\left|\log \varepsilon^{\prime}\right|+\frac{1}{2}\left\|h_{\varepsilon, N}-h_{\mathrm{ex}}\right\|_{H^{1}(\Omega)}^{2} .
$$

Since $h_{\mathrm{ex}}$ will be a given function of $\varepsilon$, we denote the dependence of $h_{\varepsilon, N}$ as of $\varepsilon$ instead of $h_{\mathrm{ex}}$. $G_{\varepsilon}^{N}$ is minimal at $N=N_{0}$ and we will see that $h_{\varepsilon, N_{0}}=h_{0, \varepsilon}$.

The refinement with respect to (1.35) consists in taking $N$ to be an integer, when $N_{0}$ is not necessarily one. More precisely, $N$ will be taken to be either $N_{0}^{-}$, the largest integer $\leq N_{0}$, or $N_{0}^{+}$, the smallest integer $\geq N_{0}$. With that choice, we will sometimes call $h_{\varepsilon, N}$ the "splitting function".

The leading order term in the energy is not exactly $G_{\varepsilon}^{N_{0}}$ but rather $\min _{N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}} G_{\varepsilon}^{N}$. We may immediately check however that for $N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}$, as $\varepsilon \rightarrow 0$,

$$
G_{\varepsilon}^{N} \sim G_{\varepsilon}^{N_{0}} \sim \frac{1}{2} h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right| \int_{\Omega} \mu_{\lambda}+\frac{h_{\mathrm{ex}}{ }^{2}}{2} \int_{\Omega}\left|\nabla h_{\lambda}\right|^{2}+\left|h_{\lambda}-1\right|^{2}
$$

when $h_{\mathrm{ex}} \sim \lambda|\log \varepsilon|$ in the notation of Section 1.6, hence it recovers the leading order term of the minimal energy (1.30). The difference between $\min _{N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}} G_{\varepsilon}^{N}$ and $G_{\varepsilon}^{N_{0}}$ is $o\left(h_{\mathrm{ex}}\right)$ hence it is negliglible for the precision of $o(N)$ we want to achieve as soon as $\lambda>\lambda_{\Omega}$, but not always when $\lambda=\lambda_{\Omega}$. $h_{\varepsilon, N}$ is the solution to an obstacle problem and we have $h_{\varepsilon, N} \geq m_{\varepsilon, N} h_{\mathrm{ex}}$ and $-\Delta h_{\varepsilon, N}+$ $h_{\varepsilon, N}=h_{\mathrm{ex}} m_{\varepsilon, N} \mathbf{1}_{\omega_{\varepsilon, N}}$ where $\omega_{\varepsilon, N}=\left\{h_{\varepsilon, N}=m_{\varepsilon, N} h_{\mathrm{ex}}\right\}$ is called the coincidence set, for some constant $m_{\varepsilon, N}$ such that $m_{\varepsilon, N} \rightarrow m_{\lambda}$ as $\varepsilon \rightarrow 0$. Note that $\omega_{\varepsilon, N}$ will depend on the choice of $N=N_{0}^{-}$or $N_{0}^{+}$but sometimes we will forget it and simply write $\omega_{\varepsilon}$. We let $\mu_{\varepsilon, N}=-\Delta h_{\varepsilon, N}+h_{\varepsilon, N}=h_{\mathrm{ex}} m_{\varepsilon, N} \mathbf{1}_{\omega_{\varepsilon, N}}$. It is a perturbation of $\mu_{\lambda}$ and $\omega_{\varepsilon, N}$ a perturbation of $\omega_{\lambda}$, defined in Section 1.6. We have the relation

$$
\left|\omega_{\varepsilon, N}\right| m_{\varepsilon, N} h_{\mathrm{ex}}=\int_{\Omega} \mu_{\varepsilon, N}=2 \pi N .
$$

Then we (temporarily) introduce $A_{0, \varepsilon}=\nabla^{\perp} h_{\varepsilon, N}$. Letting $(u, A)$ be a configuration of finite energy, we will write

$$
A_{1, \varepsilon}=A-A_{0, \varepsilon}=A-\nabla^{\perp} h_{\varepsilon, N},
$$

where $A_{0, \varepsilon}=\nabla^{\perp} h_{\varepsilon, N}$ is understood as the leading order term, and $A_{1, \varepsilon}$ as a remainder term. The energy-splitting is the observation of the following identity (valid even if $N$ is not an integer):

$$
\begin{aligned}
G_{\varepsilon}(u, A)=G_{\varepsilon}^{N}+\int_{\Omega}\left(h_{\varepsilon, N}-h_{\mathrm{ex}}\right) \mu\left(u, A_{1, \varepsilon}\right)+\frac{1}{2} \int_{\Omega} & \left|\nabla_{A_{1, \varepsilon}} u\right|^{2}+\left|\operatorname{curl} A_{1, \varepsilon}-\mu_{\varepsilon, N}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \\
& -c_{\varepsilon, N} \int_{\Omega} \mu_{\varepsilon, N}-\frac{1}{2} \int_{\Omega}\left(1-|u|^{2}\right)\left|\nabla h_{\varepsilon, N}\right|^{2},
\end{aligned}
$$

where we recall (1.24), and $c_{\varepsilon, N}$ is a constant explicited in (5.3). The last term in (1.43) can be shown to be negligible if $G_{\varepsilon}(u, A)$ is not too large. Thus the study of the energy near its minimum reduces to that of the remainder

$$
\begin{aligned}
F_{\varepsilon}\left(u, A_{1, \varepsilon}\right):=\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1, \varepsilon}} u\right|^{2}+\mid \operatorname{curl} A_{1, \varepsilon} & -\left.\mu_{\varepsilon, N}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \\
& +\int_{\Omega}\left(h_{\varepsilon, N}-h_{\mathrm{ex}}\right) \mu\left(u, A_{1, \varepsilon}\right)-c_{\varepsilon, N} \int_{\Omega} \mu_{\varepsilon, N} .
\end{aligned}
$$

It turns out that when we make the right specific choice $N=N_{0}^{-}$or $N=N_{0}^{+}$(depending on $\left.\left(u_{\varepsilon}, A_{\varepsilon}\right)\right)$, this expression simplifies and one has

$$
F_{\varepsilon}\left(u, A_{1, \varepsilon}\right) \geq \frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1, \varepsilon}} u\right|^{2}+\left|\operatorname{curl} A_{1, \varepsilon}-\mu_{\varepsilon, N}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}-\int_{\Omega} \zeta_{\varepsilon} \mu\left(u, A_{1, \varepsilon}\right)+o(1)
$$

where $\zeta_{\varepsilon}$ is a positive function, equal to its maximum $\frac{1}{2}\left|\log \varepsilon^{\prime}\right|$ on $\omega_{\varepsilon, N}=\operatorname{Supp}\left(\mu_{\varepsilon, N}\right)$. It is this remainder $F_{\varepsilon}$ (with this choice of $N$ ) whose $\Gamma$-convergence we study. We will see through the upper bound construction that

$$
\min F_{\varepsilon} \leq C h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|
$$

(this is equivalent to $\min F_{\varepsilon} \leq C N$ or $\leq C N_{0}$ from (1.42)), and we will work in that class $F_{\varepsilon}\left(u, A_{1, \varepsilon}\right) \leq C N_{0}$, thus reducing to a relatively narrow class of "almost minimizers" i.e. configurations whose leading order energy is the minimal one $G_{\varepsilon}^{N_{0}}$. Note that once we know that this remainder $F_{\varepsilon}$ is of lower order, this shows that the leading order component in $A=\nabla^{\perp} h_{\varepsilon, N}+A_{1, \varepsilon}$ is $\nabla^{\perp} h_{\varepsilon, N}$ (in other words $A_{1, \varepsilon} \ll A_{0, \varepsilon}$ ) so also at leading order $\mu\left(u_{\varepsilon}, A_{\varepsilon}\right) \sim$ $\mu_{\varepsilon, N} \sim \mu_{\lambda}$ and this allows to recover in essence the results of \[SS4\] Theorems 1.3, 1.4, 1.5 for all configurations in this almost minimizing class.

The next step is to make the change of scales $x^{\prime}=\sqrt{h_{\mathrm{ex}}} x$ in order to study (1.44). Under this rescaling, the inter-vortex distance becomes of order 1 (recall that the average vortex density is precisely $m_{\varepsilon, N} h_{\mathrm{ex}} \mathbf{1}_{\omega_{\varepsilon}}$ with $m_{\varepsilon, N} \rightarrow m_{\lambda}$ and (1.28)). After this change of scales the right-hand side of (1.45) becomes, in terms of $u^{\prime}\left(x^{\prime}\right)=u(x)$ and $A^{\prime}\left(x^{\prime}\right)=A(x) / \sqrt{h_{\mathrm{ex}}}$, and $\zeta_{\varepsilon}^{\prime}\left(x^{\prime}\right)=\zeta(x)$,

$$
F_{\varepsilon}^{\prime}\left(u^{\prime}, A^{\prime}\right)=\frac{1}{2} \int_{\Omega_{\varepsilon}^{\prime}}\left|\nabla_{A^{\prime}} u^{\prime}\right|^{2}+h_{\mathrm{ex}}\left|\operatorname{curl} A^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right|^{2}+\frac{\left(1-\left|u^{\prime}\right|^{2}\right)^{2}}{2 \varepsilon^{\prime 2}}-\int_{\Omega_{\varepsilon}^{\prime}} \zeta_{\varepsilon}^{\prime}\left(x^{\prime}\right) \mu\left(u^{\prime}, A^{\prime}\right)+o(1)
$$

where $\omega_{\varepsilon}^{\prime}$ is the rescaled domain $\sqrt{h_{\mathrm{ex}}} \omega_{\varepsilon, N}$ and we recall $\varepsilon^{\prime}=\varepsilon \sqrt{h_{\mathrm{ex}}}$. Combining all these elements, the conclusion of the splitting procedure, found in Section 5 is

**Proposition 1.7**. For any $(u, A)$, there exists $N \in\left\{N_{0}^{+}, N_{0}^{-}\right\}$such that

$$
G_{\varepsilon}(u, A) \geq G_{\varepsilon}^{N}+F_{\varepsilon}^{\prime}\left(u^{\prime}, A^{\prime}\right)+o(1)
$$

where $F_{\varepsilon}^{\prime}$ is as in (1.46), $u^{\prime}\left(x^{\prime}\right)=u\left(x^{\prime} / \sqrt{h_{\mathrm{ex}}}\right), A^{\prime}\left(x^{\prime}\right)=A\left(x^{\prime} / \sqrt{h_{\mathrm{ex}}}\right)$ and $\zeta^{\prime}$ is a positive function, equal to its maximum $\frac{1}{2}\left|\log \varepsilon^{\prime}\right|$ on $\omega_{\varepsilon}^{\prime}$.

### 1.9 Full version of the main result

We may now give the more complete version of Theorem 4 and the stronger statement of $\Gamma$-convergence of $\frac{1}{N}\left(G_{\varepsilon}(u, A)-G_{\varepsilon}^{N}\right)$. In all the paper, the weak convergence of probabilities will mean convergence against bounded continuous test-functions, see \[Bi\]. We will say that a probability measure is concentrated on a set if that set has probability 1.

We consider configurations $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ and assume that $\left|u_{\varepsilon}\right| \leq 1$ everywhere together with the second Ginzburg-Landau equation, i.e. we assume

$$
|u| \leq 1 \text { in } \Omega, \quad-\nabla^{\perp} \operatorname{curl} A=\left(i u, \nabla_{A} u\right) \text { in } \Omega
$$

is satisfied. This is obviously true for minimizers and critical points of (1.22). Moreover given $(u, A)$, replacing $u$ by $u /|u|$ wherever $|u| \geq 1$ and replacing $A$ by the minimizer of $A \mapsto G_{\varepsilon}(u, A)$, with $u$ remaining fixed, decreases the energy without displacing the vortices, and the modified $(u, A)$ verify (1.47). Since the change can only decrease the energy, our results allow to bound from below $G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)$ for the original arbitrary $(u, A)$. Thus, assuming (1.47) is no loss of generality. Note that the only consequence of (1.47) that we will really use is that $\operatorname{div} j(u, A)=0$.

Note that when $h_{\mathrm{ex}}-\lambda_{\Omega}|\log \varepsilon|=O(\log |\log \varepsilon|)$ we already know from \[SS4\], Chap. 12, that the number of vortices remains bounded as $\varepsilon \rightarrow 0$ and we already characterized their limiting location. For $h_{\mathrm{ex}} \geq \frac{\beta}{\varepsilon^{2}}$ the study of vortices involves an analysis quite different from that used in the present paper, see \[SS2, AS, FH2\]. So we focus on the remaining regimes, namely

$$
\log |\log \varepsilon| \ll h_{\mathrm{ex}}-\lambda_{\Omega}|\log \varepsilon| \quad \text { and } \quad h_{\mathrm{ex}} \ll 1 / \varepsilon^{2},
$$

and we have

**Theorem 5**. Assume $\Omega$ is convex, hence satisfies (1.31). Assume (1.48) and $\frac{h_{\mathrm{ex}}}{|\log \varepsilon|} \rightarrow \lambda \in$ $\left[\lambda_{\Omega},+\infty\right]$ as $\varepsilon \rightarrow 0$. Let any $1<p<2$ be chosen.

- 1.  Let $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ satisfy (1.47), and

  

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq \min _{N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}} G_{\varepsilon}^{N}+C N_{0}
$$

  for some $C$ independent of $\varepsilon$. Then there is a choice of $N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}$such that, letting $P_{\varepsilon}$ be the probability measure on $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ defined as the push-forward of the normalized uniform measure on $\omega_{\varepsilon, N}$ by the map $x \mapsto \tilde{\jmath}_{\varepsilon, x}$ (cf. (1.32)), as $\varepsilon \rightarrow 0$ the measures $\left\{P_{\varepsilon}\right\}_{\varepsilon}$ converge up to extraction to a probability measure $P$ on $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ which is invariant under the action of translations, concentrated on $\mathcal{A}_{m_{\lambda}}$ ( $m_{\lambda}$ as in (1.28) ) and

  

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \geq \min _{N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}} G_{\varepsilon}^{N}+N\left(\frac{2 \pi}{m_{\lambda}} \int W_{U}(j) d P(j)+\gamma+o(1)\right),
$$

  where $\gamma$ is defined in (1.52), and $W_{U}$ is computed according to (1.8) relatively to any family of sets satisfying (1.4)-(1.5). In the case $h_{\mathrm{ex}} \leq \frac{1}{\varepsilon^{\beta}}$ for some $\beta>0$ small enough, then

  

$$
\left\|\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)-\mu_{\varepsilon, N}\right\|_{W^{-1, p}(\Omega)} \leq C_{p} \sqrt{N} .
$$

- 2.  For any probability $P$ on $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ which is invariant under the action of translations and concentrated on $\mathcal{A}_{m_{\lambda}}$ and for every $N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}$, there exists $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ such that, letting $P_{\varepsilon}$ be the push-forward of the normalized Lebesgue measure on $\omega_{\varepsilon, N}$ by the map $x \mapsto \frac{1}{\sqrt{h_{\mathrm{ex}}}} j\left(u_{\varepsilon}, A_{\varepsilon}\right)\left(x+\frac{\cdot}{\sqrt{h_{\mathrm{ex}}}}\right)$, we have as $\varepsilon \rightarrow 0, P_{\varepsilon} \rightarrow P$ and

  

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq G_{\varepsilon}^{N}+N\left(\frac{2 \pi}{m_{\lambda}} \int W_{K}(j) d P(j)+\gamma+o(1)\right),
$$

  where $W_{K}$ is the renormalized energy relative to the family of squares $\left\{K_{R}\right\}_{R}$, where $K_{R}=[-R / 2, R / 2]^{2}$, as defined in (1.8).

- 3.  If we assume that $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ minimizes $G_{\varepsilon}$ then it satisfies all the assumptions of item 1), $P$-almost every $j$ minimizes $W$ over $\mathcal{A}_{m_{\lambda}}$, and there is equality in (1.49).

**Remark 1.8**. - The constant $\gamma$ in (1.49) and (1.51) was introduced in \[BBH\] and may be defined by

$$
\gamma=\lim _{R \rightarrow \infty}\left(\frac{1}{2} \int_{B_{R}}\left|\nabla u_{0}\right|^{2}+\frac{\left(1-\left|u_{0}\right|^{2}\right)^{2}}{2}-\pi \log R\right),
$$

where $u_{0}(r, \theta)=f(r) e^{i \theta}$ is the unique (up to translation and rotation) radially symmetric degree-one vortex (see \[BBH, Mil\]).

- -  There exists $\left\{\left(u_{\varepsilon}, A_{\varepsilon}\right)\right\}_{\varepsilon}$ satisfying (1.51) for any $N$ such that $1 \ll N \leq \frac{h_{\mathrm{ex}}|\Omega|}{2 \pi}$, see Theorem 7 in Section 7.

- -  As we already mentioned in Section 1.8, this theorem allows to retrieve the results of \[SS4\], but it gives a stronger result: in \[SS4\] we establish the leading order behaviour of the vorticity for minimizers: $\mu\left(u_{\varepsilon}, A_{\varepsilon}\right) \sim h_{\mathrm{ex}} \mu_{\lambda} \sim \mu_{\varepsilon, N}$, while here (1.50) gives (at least for small enough applied fields) for the whole class of "almost minimizers" the order of the fluctuations of the vorticity around the constant density $\mu_{\varepsilon, N}$ : it is of order $\sqrt{N}$, hence in particular the number of vortices is $N$ with an error of order $\sqrt{N}$.

- -  For energy minimizers it is possible to deduce from this result that $\bar{N}$, now being defined as the total degree of the vortices, satisfies $G_{\varepsilon}^{\bar{N}}=\min _{N \in \mathbb{N}} G_{\varepsilon}^{N}+o(\bar{N})$. On the other hand $\min _{N \in \mathbb{N}} G_{\varepsilon}^{N}$ is achieved at $N_{0}^{-}$or $N_{0}^{+}$. From examining carefully the variations of $N \mapsto G_{\varepsilon}^{N}$ one should be able to deduce that $\bar{N}=N_{0}^{-}$or $N_{0}^{+}$with a smaller error than previously (at least for $h_{\mathrm{ex}} \leq H_{c_{1}}+O(\sqrt{|\log \varepsilon|})$ we expect this error to be 0), see Remark 6.7 for more details. So we expect, for small enough fields, to be able to estimate exactly the total degree of the vortices of a minimizer, and for larger fields, to estimate it with an error which is at least better than $\sqrt{N}$.

### 1.10 Use of the ergodic theorem for Ginzburg-Landau

As announced, the method consists in applying the framework of Section 1.3 to the Ginzburg-Landau energy.

We sketch the method in the case $h_{\mathrm{ex}}=\lambda|\log \varepsilon|, \lambda_{\Omega}<\lambda<+\infty$. The case of higher fields $h_{\mathrm{ex}} \gg|\log \varepsilon|$ will reduce to this one by scaling.

Let $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ - or $\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)$ in rescaled coordinates - denote a minimizer of $G_{\varepsilon}$ and let $\mu_{\varepsilon}^{\prime}=\mu\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)$. The splitting result of Section 1.8 combined with the blow up procedure reduces us (cf. Proposition 1.7) to bounding from below $F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)$.

Thus we are in the setting of Example 2 in Section 1.3, i.e. the case where we want to bound from below the average over large domains $\omega_{\varepsilon}^{\prime}$ of some energy density $e_{\varepsilon}$. Here the energy density is of the form

$$
e_{\varepsilon}(u, A)=\frac{1}{2}\left|\nabla_{A} u\right|^{2}+h_{\mathrm{ex}}\left|\operatorname{curl} A-m \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right|^{+} \frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}-\int \zeta^{\prime} d \mu(u, A) .
$$

From the Jacobian estimate $\mu_{\varepsilon}^{\prime}$ is well approximated by $\nu_{\varepsilon}=2 \pi \sum_{i} d_{i} \delta_{a_{i}}$ (where $a_{i}$ denotes the vortex center and $d_{i}$ its degree) and we should have $a_{i} \in \omega_{\varepsilon}^{\prime}$. Using in addition that $\zeta^{\prime}=\frac{1}{2}\left|\log \varepsilon^{\prime}\right|$ there, we may thus formally replace the energy-density above by

$$
e_{\varepsilon}(u, A)=\frac{1}{2}\left|\nabla_{A} u\right|^{2}+h_{\mathrm{ex}}\left|\operatorname{curl} A-m \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}-\pi \sum|\log \varepsilon| \sum_{i} d_{i} \delta_{a_{i}} .
$$

To apply the framework of Section 1.3 we need to check the coercivity and $\Gamma$-liminf properties of $f_{\varepsilon}(u, A)=\int e_{\varepsilon}(u, A) \chi$ for a cut-off function $\chi$ as in the example of Section 1.3. But the framework also requires that $f_{\varepsilon}$ be nonnegative (or bounded below by a constant will do) but this is obviously not the case, and one of the major difficulties of our analysis consists in getting around this problem. This part of the analysis was carried out in our companion paper \[SS3\], where we introduced a method that consists in displacing the negative part of $e_{\varepsilon}$ so as to absorb it into the positive part and to obtain a density bounded below, called $g_{\varepsilon}$. We show there that $e_{\varepsilon}$ can be replaced by $g_{\varepsilon} \geq-C$ with making only a small error (in average at the small scale). Note that since we are dealing with cancelling leading order terms, we need very precise estimates of the free-energy $f_{\varepsilon}$, in fact we need to make errors which are at most $o(1)$ per vortex (the total acceptable error is $o(N)$ ). Hence in \[SS3\] we need refined estimates in the "ball construction methods" which are devised to obtain general lower bounds for the energy of the vortices even when their number is unbounded. We also show in \[SS3\] the crucial fact that $g_{\varepsilon}$ controls the number of vortices.

Returning to the question of proving the coercivity of $f_{\varepsilon}$, we may now heuristically replace $e_{\varepsilon}$ by $g_{\varepsilon}$, and the coercivity requires proving 1.15 which in our case becomes

$$
\forall R>0, \limsup _{\varepsilon \rightarrow 0} \int g_{\varepsilon}\left(\chi * \mathbf{1}_{B_{R}}\right)<\infty \Longrightarrow\left(u_{\varepsilon}, A_{\varepsilon}\right) \text { compact. }
$$

This is satisfied thanks to the fact that $g_{\varepsilon}$ controls the number of vortices, in other words we have roughly

$$
\forall R>0, \limsup _{\varepsilon \rightarrow 0} \int g_{\varepsilon}\left(\chi * \mathbf{1}_{B_{R}}\right)<\infty \Longrightarrow \sum_{a_{i} \in B_{R}}\left|d_{i}\right| \leq C_{R} .
$$

To prove the $\Gamma$-liminf relation on $f_{\varepsilon}$, we may reduce to that setting, i.e. that where the number of vortices is bounded independently of $\varepsilon$ on the compact support of $\chi$. In that setting, it is now standard to retrieve very precise estimates for the Ginzburg-Landau energy, using an analysis of the type of \[BBH\]. This way, we obtain the precise $\Gamma$-liminf for $f_{\varepsilon}$ and can show it can be expressed as a function of $j$ (limit of $j\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)$ and is equal (up to a constant) to $f(j)=W(j, \chi)$. But then, using the definition (1.20), the "cell-energy" is

$$
f^{*}(j)=\lim _{R \rightarrow+\infty} \int_{\mathbf{U}_{R}} W(j(\lambda+\cdot), \chi) d \lambda .
$$

One may immediately check, using Fubini, that this is equal to $\lim _{R \rightarrow+\infty} \frac{1}{\left|\mathbf{U}_{R}\right|} W\left(j, \chi * \mathbf{1}_{\mathbf{U}_{R}}\right)$, which is in turn clearly equal to $W_{U}(j)$ (cf. (1.8) and the first item in Theorem 1). Combining all these elements, the result of Theorem 3 yields

$$
\liminf _{\varepsilon \rightarrow 0} f_{\omega_{\varepsilon}^{\prime}} \frac{1}{2}\left|\nabla_{A_{\varepsilon}^{\prime}} u_{\varepsilon}^{\prime}\right|^{2}+h_{\mathrm{ex}}\left|\operatorname{curl} A_{\varepsilon}^{\prime}-m \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right|^{+} \frac{\left(1-\left|u_{\varepsilon}^{\prime}\right|^{2}\right)^{2}}{2 \varepsilon^{2}}-\int \zeta^{\prime} d \mu\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq \int W(j) d P(j)
$$

which is essentially the desired lower bound. The rigorous proof of this is detailed in Section 6.

### 1.11 Plan of the paper

The paper contains two parts. The first part is completely independent of the Ginzburg-Landau energy and can thus be read independently. It starts in Section 2 with the proof of Theorem 3. In Section 3, we prove Theorem 2 i.e. that $W$ is minimized among lattice configurations by the triangular lattice. In Section 4, we study $W$ more generally, and prove Theorem 1.

The second part is about the application of the tools of the first part to the Ginzburg-Landau energy and the derivation of $W$ as its $\Gamma$-limit. In Section 5, we prove the new energy-splitting formula, in the same section we recall or prove some results on the splitting function that will be needed in the sequel and we also derive simple a priori bounds for energy-minimizers. In Section 6, we show how to apply the abstract framework of Section 1.3 in the specific case of the Ginzburg-Landau energy, and this way we obtain the main energy lower bound, and prove Theorems 4 and 5 assuming the upper bound, which is proven in Section 7. This requires the improved lower bounds for the energy of vortices borrowed from \[SS3\]. In Section 7, we prove the matching upper bound for the energy via an explicit construction, using the periodic minimizing sequence found in Theorem 1.

In the Appendix, we prove some additional qualitative results on the solutions to the obstacle problem which can be of independent interest, in particular estimates when the size of the coincidence set is small, which are needed in the regime $h_{\mathrm{ex}}-H_{c_{1}} \ll|\log \varepsilon|$.

Acknowledgements: We would like to thank warmly S.R.S. Varadhan for his suggestion to use the ergodic theorem. Many thanks also to our colleagues A. Venkatesh, C.S. Guntürk, L. Caffarelli, A. Chambert-Loir, N. Fournier, L. Mazet, M. Traizet and E. Lesigne for providing information and/or help on various steps. We also thank the referee, as well as our students and post-docs H. Ben Moussa, D. Goldman and A. Contreras, for their careful and critical reading. This work would also not have been possible without several invitations of E.S to New York University and S.S to Paris XII. We thank these two institutions, and acknowledge the financial support of the National Science Foundation, an EURYI award (SS), and the Institut Universitaire de France (ES).

## Part I The renormalized energy

## 2 Proof of Theorem 3

Before giving the proof of the theorem, we state a preliminary lemma.

**Lemma 2.1**. (E. Lesigne) Assume $P_{n}$ are Borel probability measures on a Polish metric space $X$ and that for any $\delta>0$ there exists $\left\{K_{n}\right\}_{n}$ such that $P_{n}\left(K_{n}\right) \geq 1-\delta$ for every $n$ and such that if $\left\{x_{n}\right\}_{n}$ satisfies for every $n$ that $x_{n} \in K_{n}$, then any subsequence of $\left\{x_{n}\right\}_{n}$ admits a convergent subsequence (note that we do not assume $K_{n}$ to be compact).

Then $\left\{P_{n}\right\}_{n}$ admits a subsequence which converges tightly, i.e. converges weakly to a probability measure $P$.

> [!proof]- Proof
> From Prohorov’s Theorem, it suffices to show that the sequence of measures is tight. As a finite Borel measure on a Polish space, the measure $P_{n}$ is regular \[Co\], thus there is a compact subset $K_{n}^{\prime} \subset K_{n}$ such that $P_{n}\left(K_{n}^{\prime}\right) \geq 1-2 \delta$. Then, letting
>
> $$
> K=\overline{\bigcup_{n} K_{n}^{\prime}},
> $$
>
> we have $P_{n}(K) \geq 1-2 \delta$ for every $n$ and the assumption made on $\left\{K_{n}\right\}_{n}$ implies that $K$ is compact. Indeed, a sequence in $K$ is either included in a finite union of the compact sets $K_{n}$ (then is compact) or has a subsequence which can be relabelled $\left(x_{n}\right)$ and satisfied $x_{n}^{\prime} \in K_{n}^{\prime}$ along a subsequence $n^{\prime}$, hence compact by assumption. Therefore $\left\{P_{n}\right\}_{n}$ is tight. $\square$



We now start proving the theorem. First we choose a sequence $\left\{\varepsilon_{n}\right\}_{n}$ tending to 0 such that

$$
\lim _{n \rightarrow+\infty} F_{\varepsilon_{n}}\left(u_{\varepsilon_{n}}\right)=\liminf _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) .
$$

In this proof, $\varepsilon$ will always be assumed to belong to this sequence, and $\lim _{\varepsilon \rightarrow 0}$ will mean the limit along this sequence.

Recall that $P_{\varepsilon}$ is the image of the normalized Lebesgue measure restricted to $\omega_{\varepsilon}$ under the map $\lambda \mapsto \theta_{\lambda} u_{\varepsilon}$. In particular for any positive measurable function $\Phi$ on $X$

$$
\int \Phi(u) d P_{\varepsilon}(u)=\int_{\omega_{\varepsilon}} \Phi\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda
$$

Step 1: $\left\{P_{\varepsilon}\right\}_{\varepsilon}$ is tight. Letting $\omega_{\varepsilon, R}=\left\{x \in \omega_{\varepsilon} \mid \operatorname{dist}\left(x, \partial \omega_{\varepsilon}\right)>R\right\}$ we have

$$
\begin{aligned}
\int_{\omega_{\varepsilon, R}} \int_{B_{R}} f_{\varepsilon}\left(\theta_{\lambda+\mu} u_{\varepsilon}\right) d \lambda d \mu & =\iint_{\mathbb{R}^{2} \times \mathbb{R}^{2}} \mathbf{1}_{\omega_{\varepsilon, R}}(\lambda) \mathbf{1}_{B_{R}}(\mu) f_{\varepsilon}\left(\theta_{\lambda+\mu} u_{\varepsilon}\right) d \lambda d \mu \\
& =\int_{\mathbb{R}^{2}} \mathbf{1}_{\omega_{\varepsilon, R}} * \mathbf{1}_{B_{R}}(\lambda) f_{\varepsilon}\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda \\
& \leq\left|B_{R}\right| \int_{\omega_{\varepsilon}} f_{\varepsilon}\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda \leq C\left|B_{R}\right|\left|\omega_{\varepsilon}\right|
\end{aligned}
$$

Let us denote $Y_{\varepsilon, R}$ the image of $\omega_{\varepsilon, R}$ by $\lambda \mapsto \theta_{\lambda} u_{\varepsilon}$, and

$$
X_{R, K}^{\varepsilon}=\left\{u \in X \mid \int_{B_{R}} f_{\varepsilon}\left(\theta_{\lambda} u\right) d \lambda>K\right\} .
$$

The left-hand side in (2.2) is larger than $K\left|B_{R}\right|\left|\omega_{\varepsilon}\right| P_{\varepsilon}\left(X_{R, K}^{\varepsilon} \cap Y_{\varepsilon, R}\right)$. In addition $P_{\varepsilon}\left(X_{R, K}^{\varepsilon}\right) \geq$ $P_{\varepsilon}\left(X_{R, K}^{\varepsilon} \cap Y_{\varepsilon, R}\right)-P_{\varepsilon}\left(Y_{\varepsilon, R}^{c}\right) \geq P_{\varepsilon}\left(X_{R, K}^{\varepsilon} \cap Y_{\varepsilon, R}\right)-\frac{\left|\omega_{\varepsilon}\right| \omega_{\varepsilon, R} \mid}{\left|\omega_{\varepsilon}\right|}$, so we deduce from (2.2) that

$$
P_{\varepsilon}\left(X_{R, K}^{\varepsilon}\right) \leq \frac{C}{K}+\frac{\left|\omega_{\varepsilon}\right| \omega_{\varepsilon, R} \mid}{\left|\omega_{\varepsilon}\right|} .
$$

From (1.14) and for any $\delta>0$, there exists a subsequence $\left\{\varepsilon_{n}\right\}_{n}$ such that

$$
\frac{\left|\omega_{\varepsilon_{n}}\right| \omega_{\varepsilon_{n}, R} \mid}{\left|\omega_{\varepsilon_{n}}\right|}<\delta 2^{-n}
$$

and then

$$
P_{\varepsilon_{n}}\left(\cup_{k=1}^{n} X_{k, 2^{k} / \delta}^{\varepsilon_{n}}\right) \leq C \delta .
$$

Now we have that the hypotheses of Lemma 2.1 are satisfied. Indeed, letting $K_{n}$ be the complement of $\cup_{k=1}^{n} X_{k, 2^{k} / \delta}^{\varepsilon_{n}}$, we have $P_{\varepsilon_{n}}\left(K_{n}\right) \geq 1-C \delta$. Moreover, if $u_{n} \in K_{n}$ for every $n$ then $\forall R>0, \forall n>R$ we have $u_{n} \notin X_{R, 2^{R} / \delta}^{\varepsilon_{n}}$, i.e.

$$
f_{B_{R}} f_{\varepsilon_{n}}\left(\theta_{\lambda} u_{n}\right) d \lambda \leq \frac{2^{R}}{\delta} .
$$

Then, from the coercivity assumption, a subsequence of $\left\{u_{n}\right\}$ converges. Applying Lemma 2.1 we can conclude that $\left\{P_{\varepsilon_{n}}\right\}$ is tight and then that a subsequence converges weakly to a probability measure $P$. $\square$

Step 2: $P$ is $\theta$-invariant. Let $\Phi$ be bounded continuous on $X$. Then from the definition of $P_{\varepsilon}$,

$$
\int \Phi(u) d P(u)=\lim _{\varepsilon \rightarrow 0} \int \Phi(u) d P_{\varepsilon}(u)=\lim _{\varepsilon \rightarrow 0} \int_{\omega_{\varepsilon}} \Phi\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda
$$

Moreover,

$$
\int_{\omega_{\varepsilon}} \Phi\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda-\int_{\omega_{\varepsilon}} \Phi\left(\theta_{\lambda+\lambda_{0}} u_{\varepsilon}\right) d \lambda=\int_{\omega_{\varepsilon}} \Phi\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda-\int_{\omega_{\varepsilon}+\lambda_{0}} \Phi\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda
$$

Thus,

$$
\left|f_{\omega_{\varepsilon}} \Phi\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda-f_{\omega_{\varepsilon}} \Phi\left(\theta_{\lambda+\lambda_{0}} u_{\varepsilon}\right) d \lambda\right| \leq \frac{\left|\omega_{\varepsilon} \triangle\left(\omega_{\varepsilon}+\lambda_{0}\right)\right|}{\left|\omega_{\varepsilon}\right|}\|\Phi\|_{L^{\infty}},
$$

where △ denotes the symmetric difference between sets, and follows from (1.14) that $\mid \omega_{\varepsilon}$ △ $\left(\omega_{\varepsilon}+\lambda_{0}\right) \mid=o\left(\left|\omega_{\varepsilon}\right|\right)$ as $\varepsilon \rightarrow 0$. We deduce that

$$
\int \Phi(u) d P(u)=\lim _{\varepsilon \rightarrow 0} \int_{\omega_{\varepsilon}} \Phi\left(\theta_{\lambda+\lambda_{0}} u_{\varepsilon}\right) d \lambda=\int \Phi\left(\theta_{\lambda_{0}} u\right) d P(u)
$$

hence $P$ is invariant under the action $\theta$. $\square$

We state the proof of (1.18) as a lemma.

**Lemma 2.2**. Assume that $X$ is a Polish metric space, that $\left\{P_{\varepsilon}\right\}_{\varepsilon>0}, P$ are Borel probability measures on $X$ such that $P_{\varepsilon} \rightarrow P$ as $\varepsilon \rightarrow 0$, and that $\left\{f_{\varepsilon}\right\}_{\varepsilon>0}$ and $f$ are positive measurable functions on $X$ such that $\liminf _{\varepsilon \rightarrow 0} f_{\varepsilon}\left(x_{\varepsilon}\right) \geq f(x)$ whenever $x_{\varepsilon} \rightarrow x$.

Then,

$$
\liminf _{\varepsilon \rightarrow 0} \int f_{\varepsilon} d P_{\varepsilon} \geq \int f d P .
$$

This is (1.18) since $\int f_{\varepsilon} d P_{\varepsilon}=f_{\omega_{\varepsilon}} f_{\varepsilon}\left(\theta_{\lambda} u\right) d \lambda$.

> [!proof]- Proof of the Lemma
> It suffices to show that for any $\lambda, \delta>0$, we have
>
> $$
> \liminf _{\varepsilon \rightarrow 0} P_{\varepsilon}\left(\left\{f_{\varepsilon}>\lambda-\delta\right\}\right) \geq P(\{f>\lambda\}) .
> $$
>
> Indeed, using the standard expression for the integral of a positive function $f$
>
> $$
> \int f(x) d \mu(x)=\int_{0}^{\infty} \mu(\{f>\lambda\}) d \lambda
> $$
>
> we find by applying it to $f_{\varepsilon}$ and $P_{\varepsilon}$, and then to $f$ and $P$, in view of (2.4) that
>
> $$
> \begin{aligned}
> \liminf _{\varepsilon \rightarrow 0} \int f_{\varepsilon}(u) d P_{\varepsilon}(u) & =\liminf _{\varepsilon \rightarrow 0} \int_{0}^{\infty} P_{\varepsilon}\left(\left\{f_{\varepsilon}>\lambda\right\}\right) d \lambda \\
> & \geq \int_{0}^{\infty} \liminf _{\varepsilon \rightarrow 0} P_{\varepsilon}\left(\left\{f_{\varepsilon}>\lambda\right\}\right) d \lambda \\
> & \geq \int_{0}^{\infty} P(\{f>\lambda+\delta\}) d \lambda \\
> & \geq \int_{0}^{\infty} P(\{f>\lambda\}) d \lambda-\delta \\
> & =\int f(u) d P(u)-\delta,
> \end{aligned}
> $$
>
> where we have used Fatou’s lemma, and the fact that $P$ is a probability measure. Since this is true for any $\delta>0$, we have (2.3).
>
> We prove (2.4). For any $\delta>0$ and $u \in X$ we claim that there exists an open neighborhood $V_{u}$ of $u$ and $\eta>0$ such that,
>
> $$
> \forall \varepsilon<\eta, \forall v \in V_{u}, f_{\varepsilon}(v)>F(u)-\delta .
> $$
>
> Indeed, assume this were wrong, then there would exist $\delta>0$ and $u \in X$ together with a sequence $\{\varepsilon\}$ tending to 0 and a corresponding sequence $\left\{u_{\varepsilon}\right\}_{\varepsilon}$ tending to $u$ such that $f_{\varepsilon}\left(u_{\varepsilon}\right) \leq f(u)-\delta$, thus contradicting the $\Gamma$-liminf assumption. Hence (2.5) holds.
>
> We denote by $\mathcal{V}_{\eta}$ the set of $u$ ’s such that $f_{\varepsilon}(v)>F(u)-\delta$ holds on $V_{u}$ for every $\varepsilon<\eta$. Clearly, $\left\{\mathcal{V}_{\eta}\right\}_{\eta}$ is decreasing and from the above $\cup_{\eta>0} \mathcal{V}_{\eta}=X$. Thus, if we let for some $\lambda>0$
>
> $$
> E=\{u \in X \mid f(u)>\lambda\}, \quad E_{\eta}=E \cap \mathcal{V}_{\eta},
> $$
>
> then $\left\{E_{\eta}\right\}_{\eta}$ is decreasing and $E=\cup_{\eta} E_{\eta}$. Moreover, from the definition of $\mathcal{V}_{\eta}$, we have $f_{\varepsilon}>$ $\lambda-\delta$ on the open set $O_{\eta}=\cup_{u \in E_{\eta}} V_{u}$ for every $\varepsilon<\eta$.
>
> It follows that for any $\varepsilon<\eta$,
>
> $$
> P_{\varepsilon}\left(\left\{f_{\varepsilon}>\lambda-\delta\right\}\right) \geq P_{\varepsilon}\left(O_{\eta}\right) .
> $$
>
> Then, since $P_{\varepsilon} \rightarrow P$ and since $O_{\eta}$ is open and contains $E_{\eta}$, we have
>
> $$
> \liminf _{\varepsilon \rightarrow 0} P_{\varepsilon}\left(O_{\eta}\right) \geq P\left(O_{\eta}\right) \geq P\left(E_{\eta}\right) .
> $$
>
> It then follows from (2.6) that
>
> $$
> \liminf _{\varepsilon \rightarrow 0} P_{\varepsilon}\left(\left\{f_{\varepsilon}>\lambda-\delta\right\}\right) \geq P\left(E_{\eta}\right) .
> $$
>
> Since $E_{\eta} \nearrow E$ as $\eta \searrow 0$ we deduce by monotone convergence that (2.4) holds. $\square$



Step 4: Proof of (1.19). Since $P$ is invariant w.r.t. the action $\theta$, we may apply the ergodic theorem as stated in \[Be\] to obtain that

$$
\mathbf{E}^{P}(f(u))=\mathbf{E}^{P}\left(f^{*}(u)\right),
$$

where $f^{*}$ is $\theta$-invariant and $P$-a.e. equal to

$$
\lim _{R \rightarrow \infty} \int_{B_{R}} f\left(\theta_{\lambda} u\right) d \lambda .
$$

It is also true (see \[Be\]) that this limit exists for $P$-a.e. $u$, and that balls may be replaced by any Vitali family satisfying (1.4). This proves (1.19). $\square$

## Remark 2.3.

- 1.  The lower bound of Theorem 3 implies in particular that $\liminf _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) \geq \min f^{*}$ where $f^{*}$ is given by (2.7). If we assume in addition that for some family there is equality i.e. that $\limsup _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) \leq \min f^{*}$, then comparing with the lower bound obtained in Theorem 3 we deduce that we have

  

$$
f^{*}(u)=\min f^{*} \quad \text { for } P-\text { a.e.u. }
$$

<!-- -->

- 2.  We may apply the same reasoning as Theorem 3 in $B\left(x_{\varepsilon}, R\right)$ instead of $\omega_{\varepsilon}$, with $R$ large, to the functional $f_{B\left(x_{\varepsilon}, R\right)} f_{\varepsilon}\left(\theta_{\lambda} u\right) d \lambda$, and we will obtain

  

$$
\liminf _{\varepsilon \rightarrow 0} f_{B\left(x_{\varepsilon}, R\right)} f_{\varepsilon}\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda \geq \min f^{*}+o_{R}(1)
$$

  where $o_{R}(1) \rightarrow 0$ as $R \rightarrow \infty$ (the $o_{R}(1)$ is due to near boundary errors). If in addition we know that for some $x_{\varepsilon}$,

  

$$
\limsup _{\varepsilon \rightarrow 0} f_{B\left(x_{\varepsilon}, R\right)} f_{\varepsilon}\left(\theta_{\lambda} u\right) d \lambda \leq \min f^{*}+o_{R}(1)
$$

  we deduce

  

$$
\lim _{R \rightarrow \infty} \lim _{\varepsilon \rightarrow 0} f_{B\left(x_{\varepsilon}, R\right)} f_{\varepsilon}\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda=\min f^{*}
$$

  But if we assume $\limsup _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) \leq \min f^{*}$, by a Fubini argument (2.8) holds for most $x_{\varepsilon} \in \omega_{\varepsilon}$, so the local estimate (2.9) too. This says that when the upper and lower bounds match, the energy density is essentially uniformly distributed, at any scale \>\> 1.

## 3 Minimization of $W$ in the periodic case : optimality of the triangular lattice

### 3.1 Calculation of $\boldsymbol{W}$ in the periodic case

In this section we study the minimization of the renormalized energy $W(j)$ among lattices in the following sense: We assume that $\Lambda=\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}$, where the vectors $(\vec{u}, \vec{v})$ form a basis of $\mathbb{R}^{2}$, that $j$ is invariant w.r.t. translations by the vectors $\vec{u}, \vec{v}$ and

$$
\operatorname{curl} j=2 \pi \sum_{p \in \Lambda} \delta_{p}-1, \quad \operatorname{div} j=0 .
$$

It is not difficult to check that there exists such a current $j$ if and only if $\operatorname{det}(\vec{u}, \vec{v})=2 \pi$. We will denote $\mathbb{T}_{\Lambda}$ the torus $\mathbb{T}_{\Lambda}=\mathbb{R}^{2} / \Lambda$. We have

**Proposition 3.1**. Assume $\Lambda=\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}$ and $j$ are as above. Then, letting $\left\{\mathbf{U}_{R}\right\}$ be any family satisfying (1.4), (1.5), defining $W_{U}(j)$ as in (1.8) we have

$$
W_{U}(j)=\lim _{\eta \rightarrow 0} \frac{1}{2 \pi}\left(\frac{1}{2} \int_{\mathbb{T}_{\Lambda} \backslash B(0, \eta)}|j|^{2}+\pi \log \eta\right) .
$$

Moreover, letting $H_{\Lambda}$ be the unique solution (with mean zero) on $\mathbb{T}_{\Lambda}$ to

$$
-\Delta H_{\Lambda}=2 \pi \delta_{0}-1,
$$

and denoting

$$
j_{\Lambda}=-\nabla^{\perp} H_{\Lambda}
$$

we have that $j-j_{\Lambda}$ is a constant and

$$
W_{U}(j) \geq W_{U}\left(j_{\Lambda}\right)
$$

with equality if and only if $j=j_{\Lambda}$.

We will denote $W_{U}\left(j_{\Lambda}\right)$ simply $W(\Lambda)$ : it is the minimum of $W_{U}(j)$ among $\Lambda$-periodic configurations, and using (3.1) it is given by

$$
W(\Lambda)=\lim _{\eta \rightarrow 0} \frac{1}{2 \pi}\left(\frac{1}{2} \int_{\mathbb{T}_{\Lambda} \backslash B(0, \eta)}\left|\nabla H_{\Lambda}\right|^{2}+\pi \log \eta\right) .
$$

> [!proof]- Proof
> Since $\operatorname{curl}\left(j-j_{\Lambda}\right)=\operatorname{div}\left(j-j_{\Lambda}\right)=0$ and $j, j_{\Lambda}$ are periodic, we have that $j-j_{\Lambda}$ is constant. We now prove (3.1). Let us denote by $\mathcal{K}$ the set of cells $K$ of the form $\{t \vec{u}+s \vec{v}, t \in$ $\left.\left(l-\frac{1}{2}, l+\frac{1}{2}\right), s \in\left(m-\frac{1}{2}, m+\frac{1}{2}\right)\right\}$, where $l, m \in \mathbb{Z}$. For $K \in \mathcal{K}$, let $c_{K}$ be the center of the cell. The cells of $\mathcal{K}$ tile $\mathbb{R}^{2}$, hence for every $R>0$, writing $\chi_{R}$ for $\chi_{\mathbf{U}_{R}}$,
>
> $$
> W\left(j, \chi_{R}\right)=\lim _{\eta \rightarrow 0} \sum_{K \in \mathcal{K}} \frac{1}{2} \int_{K \backslash B\left(c_{K}, \eta\right)}|j|^{2} \chi_{R}+\pi \chi_{R}\left(c_{K}\right) \log \eta .
> $$
>
> There are only finitely many $K$ ’s on which $\chi_{R}$ is not identically zero, thus we may write
>
> $$
> W\left(j, \chi_{R}\right)=\sum_{K \in \mathcal{K}} w_{K}\left(j, \chi_{R}\right)
> $$
>
> where
>
> $$
> w_{K}\left(j, \chi_{R}\right)=\lim _{\eta \rightarrow 0} \frac{1}{2} \int_{K \backslash B\left(c_{K}, \eta\right)}|j|^{2} \chi_{R}+\pi \chi_{R}\left(c_{K}\right) \log \eta .
> $$
>
> Then, if $\chi_{R} \equiv 1$ on $K$, we have (by periodicity of $j$ )
>
> $$
> w_{K}\left(j, \chi_{R}\right)=\lim _{\eta \rightarrow 0} \int_{\mathbb{T}_{\Lambda} \backslash B(0, \eta)}|j|^{2}+\pi \log \eta .
> $$
>
> On the other hand, there exists $C>0$ such that,
>
> $$
> \forall R>0, \forall K \in \mathcal{K}, \quad\left|w_{K}\left(j, \chi_{R}\right)\right| \leq C .
> $$
>
> Indeed, $j=c s t-\nabla^{\perp} H_{\Lambda}$ with $H_{\Lambda}(x)=-\log |x|+U(x)$ where $U$ is a $C^{2}$ function, so for any $r>0$, we have
>
> $$
> E(r):=\frac{1}{2} \int_{\mathbb{T}_{\Lambda} \backslash B(0, r)}|j|^{2} \leq C+\pi \log \frac{1}{r} .
> $$
>
> From this we deduce first, by letting $r=\eta$, that
>
> $$
> \left.\left.\left|\frac{1}{2} \int_{\mathbb{T}_{\Lambda} \backslash B(0, \eta)}\right| j\right|^{2} \chi_{R}(0)+\pi \chi_{R}(0) \log \eta \right\rvert\, \leq C,
> $$
>
> and second, that, since $\left|\nabla \chi_{R}\right| \leq C$, for any $0<\eta<r_{0}$,
>
> $$
> \begin{aligned}
> \left.\left.\left|\int_{B\left(0, r_{0}\right) \backslash B(0, \eta)}\right| j\right|^{2}\left(\chi_{R}-\chi_{R}(0)\right)\left|\leq C \int_{B\left(0, r_{0}\right) \backslash B(0, \eta)}\right| j\right|^{2}|x| & =-C \int_{\eta}^{r_{0}} E^{\prime}(t) t d t \\
> & =-C\left(E\left(r_{0}\right) r_{0}-E(\eta) \eta+\int_{\eta}^{r_{0}} E(r) d r\right) \leq C .
> \end{aligned}
> $$
>
> Adding the two proves (3.5). To conclude, we note that by definition of $\chi_{R}$ and (1.5)
>
> $$
> \begin{gathered}
> \#\left\{K \in \mathcal{K} \mid \chi_{R} \equiv 1 \text { on } K\right\} \sim_{R \rightarrow \infty} \frac{\left|\mathbf{U}_{R}\right|}{2 \pi} \\
> \#\left\{K \in \mathcal{K} \mid \chi_{R} \not \equiv 0 \text { and } \chi_{R} \not \equiv 1 \text { on } K\right\}=o\left(\left|\mathbf{U}_{R}\right|\right) \text { as } R \rightarrow+\infty .
> \end{gathered}
> $$
>
> Together with (3.4)-(3.5) this yields
>
> $$
> W\left(j, \chi_{R}\right)=\frac{\left|\mathbf{U}_{R}\right|}{2 \pi} \lim _{\eta \rightarrow 0} \int_{\mathbb{T}_{\Lambda} \backslash B(0, \eta)}|j|^{2}+\pi \log \eta+o\left(\left|\mathbf{U}_{R}\right|\right) .
> $$
>
> Combining with (1.8), we deduce (3.1). It remains to show that $W_{U}(j) \geq W_{U}\left(j_{\Lambda}\right)$ with equality iff $j=j_{\Lambda}$. Since $j=j_{\Lambda}+c$, using (3.1), we have
>
> $$
> 4 \pi W_{U}(j)=\lim _{\eta \rightarrow 0} \int_{\mathbb{T}_{\Lambda} \backslash B(0, \eta)}\left|j_{\Lambda}\right|^{2}+|c|^{2}+2 c \cdot j_{\Lambda}+\pi \log \eta=4 \pi W_{U}\left(j_{\Lambda}\right)+\left|\mathbb{T}_{\Lambda}\right| c^{2}
> $$
>
> since $\int_{\mathbb{T}_{\Lambda}} c \cdot j_{\Lambda}=-c \cdot \int_{\mathbb{T}_{\Lambda}} \nabla^{\perp} H_{\Lambda}=0$. The result follows. $\square$



We next express $W(\Lambda)$ as a series using the Fourier decomposition of $H_{\Lambda}$.

**Lemma 3.2**. For all $\Lambda \in \mathcal{L}$ we have

$$
W(\Lambda)=\frac{1}{2} \lim _{x \rightarrow 0}\left(\sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{e^{2 i \pi p \cdot x}}{4 \pi^{2}|p|^{2}}+\log |x|\right),
$$

where $\Lambda^{*}$ denotes the lattice dual to $\Lambda$.

> [!proof]- Proof
> Integrating by parts and using (3.2) we find
>
> $$
> \frac{1}{2} \int_{\mathbb{T}_{\Lambda} \backslash B(0, \eta)}\left|\nabla H_{\Lambda}\right|^{2}+\pi \log \eta=\frac{1}{2}\left(\int_{\partial(B(0, \eta))} H_{\Lambda} \frac{\partial H_{\Lambda}}{\partial \nu}-\int_{\mathbb{T}_{\Lambda} \backslash B(0, \eta)} H_{\Lambda}\right)+\pi \log \eta .
> $$
>
> But $\int_{\mathbb{T}_{\Lambda}} H_{\Lambda}=0$ and $H_{\Lambda}(x)+\log |x|$ is a $C^{1}$ function in a neighbourhood of 0, thus passing to the limit $\eta \rightarrow 0$ above we find
>
> $$
> W(\Lambda)=\frac{1}{2} \lim _{x \rightarrow 0}\left(H_{\Lambda}(x)+\log |x|\right) .
> $$
>
> Using the following normalisation of the Fourier transform
>
> $$
> \hat{f}(y)=\int_{\mathbb{R}^{2}} f(x) e^{-2 i \pi x \cdot y} d x
> $$
>
> since $-\Delta H_{\Lambda}=2 \pi \sum_{p \in \Lambda} \delta_{p}-1$ in $\mathbb{R}^{2}$ and $H_{\Lambda}$ has zero mean we have
>
> $$
> \hat{H}_{\Lambda}(y)=\frac{1}{4 \pi^{2}|y|^{2}} \sum_{p \in \Lambda^{*} \backslash\{0\}} \delta_{p}(y),
> $$
>
> where $\Lambda^{*}$ is the dual lattice of $\Lambda$, i.e. the set of vectors $q$ such that $p \cdot q \in \mathbb{Z}$ for every $p \in \Lambda$. By Fourier inversion formula, we obtain the expression of $H_{\Lambda}$ in Fourier series:
>
> $$
> H_{\Lambda}(x)=\sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{e^{2 i \pi p \cdot x}}{4 \pi^{2}|p|^{2}},
> $$
>
> and the result follows from (3.8). $\square$



We may now prove Lemma 1.3. For the more general periodic situation of Lemma 1.3 where $\Lambda$ is assumed to be merely $(\vec{u}, \vec{v})$ periodic instead of being itself a lattice, and $j$ is also $(\vec{u}, \vec{v})$ periodic with $\operatorname{curl} j=2 \pi \sum_{p \in \Lambda} \delta_{p}-n$, we observe that Proposition 3.1 can be adapted with identical proofs. In this case, denoting by $\mathbb{T}_{(\vec{u}, \vec{v})}$ the quotient $\mathbb{R}^{2} /(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v})$, the configuration $\Lambda$ may be seen as a finite family of points $\left(a_{1}, \ldots, a_{n}\right)$ in $\mathbb{T}_{(\vec{u}, \vec{v})}$, and the statements of Proposition 3.1 remain true, replacing $\mathbb{T}_{\Lambda}$ by $\mathbb{T}_{(\vec{u}, \vec{v})}$, replacing $\mathbb{T}_{\Lambda} \backslash B(0, \eta)$ by $\mathbb{T}_{(\vec{u}, \vec{v})} \backslash \cup_{i} B\left(a_{i}, \eta\right)$ and replacing $-\Delta H_{\Lambda}=2 \pi \delta_{0}-1$ by $-\Delta H_{\left\{a_{i}\right\}}=2 \pi \sum_{i=1}^{n} \delta_{a_{i}}-n$, in particular $W_{U}\left(j_{\left\{a_{i}\right\}}\right)=\frac{1}{2 \pi} W\left(j_{\left\{a_{i}\right\}}, \mathbf{1}_{\mathbb{T}(\vec{u}, \vec{v})}\right)$. Moreover, writing $j_{\left\{a_{i}\right\}}$ as $-\nabla^{\perp} H_{\left\{a_{i}\right\}}$ and using the translation invariance of the equation, we have

$$
H_{\left\{a_{i}\right\}}(x)=\sum_{i=1}^{n} G\left(x-a_{i}\right)
$$

where $G$ is the solution to $-\Delta G(x)=2 \pi \delta_{0}-1$ on the torus $\mathbb{T}_{(\vec{u}, \vec{v})}$. We may also define $R(x)=G(x)+\log |x|$, which is known to be a continuous function. Next, integrating by parts exactly as in (3.7)-(3.8), we easily find that

$$
W\left(j_{\left\{a_{i}\right\}}\right)=\frac{1}{2}\left(\sum_{i \neq j} G\left(a_{i}-a_{j}\right)+\sum_{i=1}^{n} R(0)\right),
$$

i.e. we deduce the result of Lemma 1.3. Note that we may also compute $W$ in Fourier series just as above and we find (1.11) i.e.

$$
W\left(j_{\left\{a_{i}\right\}}\right)=\frac{1}{2} \sum_{i \neq j} \sum_{p \in(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v})^{*} \backslash\{0\}} \frac{e^{2 i \pi p \cdot\left(a_{i}-a_{j}\right)}}{4 \pi^{2}|p|^{2}}+\frac{n}{2} \lim _{x \rightarrow 0}\left(\sum_{p \in(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v})^{*} \backslash\{0\}} \frac{e^{2 i \pi p \cdot x}}{4 \pi^{2}|p|^{2}}+\log |x|\right),
$$

which is formula (1.11). This may also be rewritten in the form

$$
W\left(j_{\left\{a_{i}\right\}}\right)=\frac{1}{2} \sum_{i \neq j} H_{\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}}\left(a_{i}-a_{j}\right)+n W(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v})
$$

where $H_{\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}}$ is as in (3.2) or (3.9) and $W(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v})$ as in (3.8). This way $W$ is expressed as a sum of the form $\sum_{i \neq j} f\left(a_{i}-a_{j}\right)$. Note that the series defining $H_{\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}}$ is an Eisenstein series and can thus be expressed in terms of the Dedekind eta function via the "second Kronecker limit formula" as in the proof of Lemma 3.3 below, see also \[BoS\] for more computations.

### 3.2 Proof of Theorem 2

First, from (1.12) we may consider only the case $m=1$. Thus the lattice $\Lambda$ is in $\mathcal{L}$ iff its fundamental cell has area $2 \pi$. We return to the expression (3.6) for $W(\Lambda)$, and, using standard functions and formulas from number theory, give a closed form for it in terms of the Dedekind eta function. One can also view the series expression of $W(\Lambda)$ as a regularization, or renormalization, of the divergent series

$$
\sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{1}{8 \pi^{2}|p|^{2}} .
$$

We also show that modulo a constant independent of $\Lambda$, this particular regularization is equal to the regularization which uses the Zeta functions

$$
\zeta_{\Lambda^{*}}(x)=\sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{1}{8 \pi^{2}|p|^{2+x}},
$$

for which the minimizers w.r.t. $\Lambda$ are known. Both results are the object of the following lemmas:

**Lemma 3.3**. We have

$$
W(\Lambda)=-\frac{1}{2} \log \left(\sqrt{2 \pi b}|\eta(\tau)|^{2}\right)
$$

with $\eta$ the Dedekind eta function, where the dual lattice $\Lambda^{*}$ to $\Lambda$ has, up to rotation, a fundamental cell given by the vectors $\frac{1}{\sqrt{2 \pi b}}(1,0)$ and $\frac{1}{\sqrt{2 \pi b}}(a, b)$, and $\tau$ denotes $a+i b$.

> [!proof]- Proof
> We may parametrize $\Lambda^{*}$ as $\left\{\frac{1}{\sqrt{2 \pi b}}(m \tau+n),(m, n) \in \mathbb{Z}^{2}\right\}$. Then for $x=\left(x_{1}, x_{2}\right)$ we have
>
> $$
> \sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{e^{2 i \pi p \cdot x}}{4 \pi^{2}|p|^{2}}=\frac{1}{2 \pi} \sum_{(m, n) \in \mathbb{Z}^{2} \backslash\{0\}} e^{\frac{2 i \pi}{\sqrt{2 \pi b}}\left(m\left(a x_{1}+b x_{2}\right)+n x_{1}\right)} \frac{b}{|m \tau+n|^{2}} .
> $$
>
> One can recognize that this is an Eisenstein series i.e. of the form
>
> $$
> E_{u, v}(\tau)=\sum_{(m, n) \in \mathbb{Z}^{2} \backslash\{0\}} e^{2 i \pi(m u+n v)} \frac{b}{|m \tau+n|^{2}}
> $$
>
> with $\tau=a+i b, u=\frac{1}{\sqrt{2 \pi b}}\left(a x_{1}+b x_{2}\right)$ and $v=\frac{1}{\sqrt{2 \pi b}} x_{1}$. But the "second Kronecker limit formula" (see \[La1\]) states that
>
> $$
> E_{u, v}(\tau)=-2 \pi \log \left|f(u-v \tau, \tau) q^{v^{2} / 2}\right|
> $$
>
> where
>
> $$
> f(z, \tau):=q^{1 / 12}\left(p^{1 / 2}-p^{-1 / 2}\right) \prod_{n \geq 1}\left(1-q^{n} p\right)\left(1-q^{n} / p\right)
> $$
>
> with $q=e^{2 i \pi \tau}, p=e^{2 i \pi z}$. Here $z=u-v \tau=\sqrt{\frac{b}{2 \pi}}\left(x_{2}-i x_{1}\right)$. As $x \rightarrow 0$, we have $p \rightarrow 1$, and then the expression above can be expressed in terms of the Dedekind eta function
>
> $$
> \eta(\tau):=q^{1 / 24} \prod_{n \geq 1}\left(1-q^{n}\right) .
> $$
>
> Inserting all the above in (3.11) we obtain that as $|x| \rightarrow 0$,
>
> $$
> \sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{e^{2 i \pi p \cdot x}}{4 \pi^{2}|p|^{2}} \sim-\log \left(\sqrt{2 \pi b}|\eta(\tau)|^{2}|x|\right)
> $$
>
> and combining with (3.6) we find the result (3.10). $\square$



**Lemma 3.4**. There exists $C \in \mathbb{R}$ such that for any $\Lambda \in \mathcal{L}$ we have

$$
W(\Lambda)=C+\lim _{x \rightarrow 0}\left(\zeta_{\Lambda^{*}}(x)-\int_{\mathbb{R}^{2}} \frac{\pi}{1+4 \pi^{2}|y|^{2+x}} d y\right)
$$

Two proofs can be given for this : one, which we give in the following subsection below, uses standard analysis methods. The other uses the closed form (3.10) and the fact that the Dedekind eta function is in turn related to the Epstein zeta function

$$
Z(\tau, s)=\sum_{(m, n) \in \mathbb{Z}^{2} \backslash 0} \frac{b^{s}}{|m \tau+n|^{2 s}}=\frac{1}{(2 \pi)^{s}} \sum_{p \in \frac{1}{\sqrt{2 \pi b}}(\mathbb{Z}+\tau \mathbb{Z}) \backslash 0} \frac{1}{|p|^{2 s}}
$$

via the "first Kronecker limit formula"

$$
Z(\tau, s)=\frac{\pi}{s-1}+2 \pi\left(\gamma_{0}-\log 2-\log \left(\sqrt{b}|\eta(\tau)|^{2}\right)\right)+O(s-1) \quad \text { as } s \rightarrow 1,
$$

where $\gamma_{0}$ is this time the Euler constant. Putting these pieces together correctly yields a proof of Lemma 3.4.

Then, in order to minimize $W(\Lambda)$ over $\mathcal{L}$, i.e. over lattices under the constraint $\left|\mathbb{T}_{\Lambda}\right|=2 \pi$, one is reduced to the question of minimizing $\zeta_{\Lambda^{*}}(x)$. It is proven in Mont that

$$
\frac{2^{1+\frac{x}{2}} 8 \pi^{2} \Gamma(1+x / 2)}{(2 \pi)^{1+x / 2}} \zeta_{\Lambda^{*}}(x)=\frac{2}{x}-\frac{1}{1+\frac{x}{2}}+\int_{1}^{\infty}\left(\theta_{\Lambda^{*}}(a)-1\right)\left(a^{-x / 2}+a^{1+x / 2}\right) \frac{d a}{a}
$$

where

$$
\theta_{\Lambda}(a)=\sum_{p \in \Lambda} e^{-\pi a|p|^{2}}
$$

is the Jacobi Theta function and $\Gamma$ is the Gamma function. Moreover, from \[Cas, Ran, En1, Di, Mont\] and modulo rotation, the minimum of $\theta$ over $\mathcal{L}^{*}$ is uniquely achieved by $\left(\Lambda_{0}\right)^{*}$, where $\Lambda_{0}=\alpha(\mathbb{Z}(1,0)+\mathbb{Z}(1 / 2, \sqrt{3} / 2))$ and the factor $\alpha$ is chosen such that $\left|\mathbb{T}_{\Lambda_{0}}\right|=2 \pi$. But, from the above formula,

$$
\frac{2^{1+\frac{x}{2}} 8 \pi^{2} \Gamma(1+x / 2)}{(2 \pi)^{1+x / 2}}\left(\zeta_{\Lambda^{*}}(x)-\zeta_{\Lambda_{0}^{*}}(x)\right)=\int_{1}^{\infty}\left(\theta_{\Lambda^{*}}(a)-\theta_{\Lambda_{0}^{*}}(a)\right)\left(a^{-x / 2}+a^{1+x / 2}\right) \frac{d a}{a} .
$$

In view of (3.12) the integrand in (3.13) is dominated by an integrable function independently of $x$. Hence, letting $x$ tend to 0, Lebesgue’s dominated convergence theorem yields

$$
8 \pi \Gamma(1) \lim _{x \rightarrow 0} \zeta_{\Lambda^{*}}(x)-\zeta_{\Lambda_{0}^{*}}(x)=\int_{1}^{\infty}\left(\theta_{\Lambda^{*}}(a)-\theta_{\Lambda_{0}^{*}}(a)\right)(1+a) \frac{d a}{a}
$$

Hence, using Lemma 3.4, we have

$$
8 \pi \Gamma(1)\left(W(\Lambda)-W\left(\Lambda_{0}\right)\right)=\int_{1}^{\infty}\left(\theta_{\Lambda^{*}}(a)-\theta_{\Lambda_{0}^{*}}(a)\right)(1+a) \frac{d a}{a}
$$

We deduce that $W(\Lambda) \geq W\left(\Lambda_{0}\right)$ for any $\Lambda$, with equality if and only if $\theta_{\Lambda^{*}}(a)=\theta_{\Lambda_{0}^{*}}(a)$ for almost every $a$, i.e. if, modulo rotations, $\Lambda=\Lambda_{0}$. This proves Theorem 2.

## Analytic proof of Lemma 3.4

Denoting by $G_{0}$ the unique solution of $-\Delta G_{0}+G_{0}=2 \pi \delta_{0}$ in $\mathbb{R}^{2}$, we may write

$$
H_{\Lambda}(x)+\log |x|=U_{\Lambda}+\left(G_{0}(x)+\log |x|\right),
$$

where $U_{\Lambda}=H_{\Lambda}-G_{0}$ and $G_{0}(x)+\log |x|$ are $C^{1}$ near the origin. Taking limits, we obtain from (3.8)

$$
W(\Lambda)=\gamma_{0}+\frac{1}{2} U_{\Lambda}(0),
$$

where $\gamma_{0}=\frac{1}{2} \lim _{x \rightarrow 0}\left(G_{0}(x)+\log |x|\right)$. Denote by $\varphi(x)=(2 \pi)^{-1} e^{-|x|^{2} / 2}$ the Gaussian distribution in $\mathbb{R}^{2}$ and for any $n \in \mathbb{N}$ let $\varphi_{n}(x)=n^{2} \varphi(n x)$, so that $\left\{\varphi_{n}\right\}_{n}$ is an approximate identity. We have $\hat{\varphi}_{n}(y)=e^{-|y|^{2} / 2 n^{2}}$. Then, since $U_{\Lambda}$ is continuous at 0 and bounded in $\mathbb{R}^{2}$, we have

$$
U_{\Lambda}(0)=\lim _{n \rightarrow+\infty} w(n, \Lambda), \text { where } w(n, \Lambda)=\int_{\mathbb{R}^{2}} \varphi_{n}(x) U_{\Lambda}(x) d x=\int_{\mathbb{R}^{2}} \hat{\varphi}_{n}(y) \hat{U}_{\Lambda}(y) d y .
$$

Also, it is standard that $\hat{G}_{0}=2 \pi /\left(1+4 \pi^{2}|y|^{2}\right)$. Then, since $\hat{U}_{\Lambda}=\hat{H}_{\Lambda}-\hat{G}_{0}$, we get

$$
w(n, \Lambda)=\sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{e^{-|p|^{2} / 2 n^{2}}}{4 \pi^{2}|p|^{2}}-2 \pi \int_{\mathbb{R}^{2}} \frac{e^{-|y|^{2} / 2 n^{2}}}{1+4 \pi^{2}|y|^{2}} d y
$$

Note that $\left|\mathbb{T}_{\Lambda^{*}}\right|=1 /\left|\mathbb{T}_{\Lambda}\right|^{-1}=1 / 2 \pi$, which accounts for the factor $2 \pi$ in front of the integral. The second step is to show that

$$
\lim _{n \rightarrow+\infty} w(n, \Lambda)=\lim _{x \rightarrow 0} v(x, \Lambda), \text { where } v(x, \Lambda)=\sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{1}{4 \pi^{2}|p|^{2+x}}-\int_{\mathbb{R}^{2}} \frac{2 \pi}{1+4 \pi^{2}|y|^{2+x}} d y .
$$

First we truncate $w(n, \Lambda)$ and $v(x, \Lambda)$, letting for each $N \in \mathbb{N}$

$$
w^{N}(n, \Lambda)=\sum_{\substack{p \in \Lambda^{*} \backslash\{0\} \\|p|<N}} \frac{e^{-|p|^{2} / 2 n^{2}}}{4 \pi^{2}|p|^{2}}-2 \pi \int_{B(0, N)} \frac{e^{-|y|^{2} / 2 n^{2}}}{1+4 \pi^{2}|y|^{2}} d y, \quad \tilde{w}^{N}(n, \Lambda)=w(n, \Lambda)-w^{N}(n, \Lambda),
$$

and defining similarly $v^{N}(x, \Lambda), \tilde{v}^{N}(x, \Lambda)$. It is clear that for any $N$

$$
\lim _{n \rightarrow+\infty} w^{N}(n, \Lambda)=\lim _{x \rightarrow 0} v^{N}(x, \Lambda)=\frac{1}{4 \pi^{2}} \sum_{\substack{p \in \Lambda^{*} \backslash\{0\} \\|p|<N}} \frac{1}{|p|^{2}}-2 \pi \int_{B(0, N)} \frac{1}{1+4 \pi^{2}|y|^{2}} d y
$$

Then we claim that

$$
\lim _{N \rightarrow+\infty} \lim _{n \rightarrow+\infty} \tilde{w}^{N}(n, \Lambda)=\lim _{N \rightarrow+\infty} \lim _{x \rightarrow 0} \tilde{v}^{N}(x, \Lambda)=0,
$$

which together with (3.15) clearly implies (3.14). To prove (3.16), for any $p \in \Lambda^{*}$ we let $K_{p}$ be the Voronoi cell centered at $p$, i.e. the set of points in $\mathbb{R}^{2}$ which are closer to $p$ than to any other point of $\Lambda^{*}$. Then

$$
\tilde{w}^{N}(n, \Lambda)=\sum_{\substack{p \in \Lambda^{*} \backslash\{0\} \\|p| \geq N}} f_{K_{p}} \frac{e^{-|p|^{2} / 2 n^{2}}}{4 \pi^{2}|p|^{2}}-\frac{e^{-|y|^{2} / 2 n^{2}}}{1+4 \pi^{2}|y|^{2}} d y+\delta(N, n, \Lambda),
$$

where

$$
\delta(N, n, \Lambda)=2 \pi\left(\sum_{p \notin B(0, N)} \int_{K_{p} \cap B(0, N)} \frac{e^{-|y|^{2} / 2 n^{2}}}{1+4 \pi^{2}|y|^{2}} d y-\sum_{p \in B(0, N)} \int_{K_{p} \backslash B(0, N)} \frac{e^{-|y|^{2} / 2 n^{2}}}{1+4 \pi^{2}|y|^{2}} d y\right) .
$$

We can bound $|\delta|$ by the integral of $\left(1+4 \pi^{2}|y|^{2}\right)^{-1}$ over those cells which intersect both $B(0, N)$ and its complement, the union of which is included in $B\left(0, N+C_{\Lambda}\right) \backslash B\left(0, N-C_{\Lambda}\right)$. Thus we have for every $\Lambda$

$$
\lim _{N \rightarrow+\infty} \lim _{n \rightarrow+\infty} \delta(N, n, \Lambda)=0 .
$$

Then we consider the sum in (3.17). If $|p|>n^{2}$ it is straightforward to bound the contribution of $K_{p}$, which we denote $M_{p}$, by $C_{\Lambda} e^{-|p| / 2} /|p|^{2}$, and from there to deduce

$$
\lim _{N \rightarrow+\infty} \lim _{n \rightarrow+\infty} \sum_{\substack{p \in \Lambda^{*} \backslash\{0\} \\|p| \geq n^{2}}}\left|M_{p}\right|=0 .
$$

If $|p| \leq n^{2}$, we use the fact that the gradient of $y \rightarrow e^{-|y|^{2} / 2 n^{2}}$ is bounded by $C / n$ on $\mathbb{R}^{2}$, and that $e^{-|p|^{2} / 2 n^{2}} \leq 1$ to write

$$
\left|M_{p}\right| \leq\left|f_{K_{p}} \frac{1}{4 \pi^{2}|p|^{2}}-\frac{1}{1+4 \pi^{2}|y|^{2}} d y\right|+\frac{C}{n} f_{K_{p}} \frac{d y}{1+4 \pi^{2}|y|^{2}} .
$$

The sum w.r.t $p \in \Lambda^{*}$ of the first term on the right-hand side is convergent, therefore the sum w.r.t $p \in \Lambda^{*}, n^{2} \geq|p| \geq N$ tends to 0 as $N \rightarrow+\infty$, uniformly in $n$. For the second term, the corresponding sum may be compared with the integral

$$
\frac{C}{n} 2 \pi \int_{N \leq|y| \leq n^{2}} \frac{d y}{1+4 \pi^{2}|y|^{2}},
$$

which is $O(\log n / n)$ as $n \rightarrow+\infty$. Therefore

$$
\lim _{N \rightarrow+\infty} \lim _{n \rightarrow+\infty} \sum_{\substack{p \in \Lambda^{*} \backslash\{0\} \\ n^{2} \geq|p| \geq N}}\left|M_{p}\right|=0 .
$$

Together with (3.19) and (3.18), this proves that $\lim _{N \rightarrow+\infty} \lim _{n \rightarrow+\infty} \tilde{w}^{N}(n, \Lambda)=0$. The proof that $\lim _{N \rightarrow+\infty} \lim _{x \rightarrow 0} \tilde{v}^{N}(x, \Lambda)=0$ is similar, we omit it. Then (3.16) holds, which proves (3.14) and the lemma.

## 4 The renormalized energy in the general case: proof of Theorem 1

In this section we prove Theorem 1. We recall that we can reduce by scaling to studying the case of $\mathcal{A}_{m}=\mathcal{A}_{1}$ i.e. where (see Definition 1.1)

$$
\operatorname{curl} j=\nu-1 \quad \operatorname{div} j=0,
$$

where $\nu=2 \pi \sum_{p \in \Lambda} \delta_{p}$ is such that $\left\{\frac{\nu\left(B_{R}\right)}{\left|B_{R}\right|}\right\}_{R}$ is bounded. For convenience, once the class $\mathcal{A}_{1}$ has been chosen, if $p<2$ we may extend the definition of $W_{U}$ to all $j \in L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ by letting

$$
W_{U}(j)=+\infty \quad \text { if } j \notin \mathcal{A}_{1} .
$$

We now assume $W$ has been likewise extended for a certain $1<p<2$. In what follows we will show that the minimizers and the minimum of $W_{U}$ do not depend on $U$. However $W_{U}$ itself does. When a statement is independent of $U$, we will sometimes write $W$ instead of $W_{U}$.

One of the difficulties about $W$ is that it is not lower semi-continuous. Here is a hint as to why: consider a set of points $\Lambda_{n}$ which is equal to the square lattice (of density 1 ) in the ball $B_{n}$ and to the triangular lattice (of density 1) outside $B_{n}$. Let $j_{n}$ be corresponding vector fields. Then, since $W$ is insensitive to compact perturbations, we have for every $n$, in informal notation, $W\left(j_{n}\right)=W$ (triangular). On the other hand, as $n \rightarrow \infty, j_{n} \rightarrow j_{\text {square }}$ by construction. So if $W$ was lower semi-continuous, we should have $W$ (square) $\leq W$ (triangular), which is false by Theorem 2.

However, we will show that $W$ is lower semi-continuous "up to translations". We split the results into several propositions:

**Proposition 4.1**. Let $U$ refer to any family $\left\{\mathbf{U}_{R}\right\}$ satisfying (1.4), (1.5). Let $1<p<2$. We have:

- -  The value of $W_{U}(j)$ is independent of the choice of cutoff functions $\left\{\chi_{\mathbf{U}_{R}}\right\}_{R}$ satisfying (1.3).

- -  $W_{U}: L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right) \rightarrow \mathbb{R} \cup\{+\infty\}$ is a Borel function.

- -  The sublevel sets $\left\{j, W_{U}(j) \leq \alpha\right\}$ are "compact in $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ up to translation", more precisely: for every $j_{n}$ such that $\limsup _{n \rightarrow \infty} W\left(j_{n}\right)<+\infty$, after extraction of a subsequence, there exists a sequence $\lambda_{n} \in \mathbb{R}^{2}$ and $j \in L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ such that $j_{n}\left(\lambda_{n}+\cdot\right) \rightarrow j$ in $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ and

  

$$
W_{U}(j) \leq \liminf _{n \rightarrow \infty} W_{U}\left(j_{n}\right) .
$$

  In particular $\inf _{L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)} W_{U}=\inf _{\mathcal{A}_{1}} W_{U}$ is achieved and is finite.

- -  The minimizers and the value of the minimum of $W_{U}$ are independent of $U$.

We will also prove a result of uniform approximation by construction, which implies in particular that the minimum of $W$ may be approximated by suitable periodic configurations. This construction will be crucial in particular in constructing test functions. In what follows $K_{R}$ denotes the square $[-R, R]^{2}$, and $W_{K}$ denotes the renormalized energy relative to $\left\{K_{R}\right\}_{R}$. In the following results, squares could easily be replaced by arbitrary parallelograms.

**Proposition 4.2**. Let $G \subset \mathcal{A}_{1}$ be such that there exist $C>0$ such that for any $j \in G$, we have

$$
\forall R>1, \quad \frac{\nu\left(K_{R}\right)}{\left|K_{R}\right|}<C
$$

for the associated $\nu$ ’s and such that, uniformly with respect to $j \in G$,

$$
\lim _{R \rightarrow+\infty} \frac{W\left(j, \chi_{K_{R}}\right)}{\left|K_{R}\right|}=W_{K}(j) \leq C .
$$

Then for any $\varepsilon>0$, there exists $R_{0}>0$ such that if $R>R_{0}$ and $\left|K_{R}\right| \in 2 \pi \mathbb{N}$, for any $j \in G$ there exists $j_{R}$ such that

$$
\begin{cases}\operatorname{curl} j_{R}=2 \pi \sum_{p \in \Lambda_{R}} \delta_{p}-1 & \text { in } K_{R} \\ j_{R} \cdot \tau=0 & \text { on } \partial K_{R}\end{cases}
$$

where $\Lambda_{R}$ is a discrete subset of the interior of $K_{R}$, and

- -  if $x \in K_{R-2 R^{3 / 4}}$ then $j_{R}(x)=j(x)$,

- $-\frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq W_{K}(j)+\varepsilon$.

**Remark 4.3**. An inspection of the proof allows to see that the construction can alternatively be made in any rectangle which is a small perturbation of the square $K_{R}$, i.e whose sidelengths are in $[2 R, 2 R(1+\eta)]$, where $\eta$ depends on $\varepsilon$.

Note that this result is close to establishing that $\mathcal{A}_{1}$ is "uniformly $W$-approximable" in the sense of \[AM\], Definition 4.14.

The following corollaries are proved at the end of this section.

**Corollary 4.4**. Given any $j$ such that $W_{K}(j)<\infty$, there exists a sequence $\left\{j_{R}\right\}_{R^{2} \in 2 \pi \mathbb{N}}$ in $\mathcal{A}_{1}$ such that each $j_{R}$ is $K_{R}$ periodic (i.e. $j_{R}\left(x+2 R k e_{1}+2 R l e_{2}\right)=j_{R}(x)$ for $k, l \in \mathbb{Z}$ where $\left(e_{1}, e_{2}\right)$ is the canonical basis of $\mathbb{R}^{2}$ ) and

$$
\limsup _{R \rightarrow \infty} W_{K}\left(j_{R}\right)=\limsup _{R \rightarrow \infty} \frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq W_{K}(j) .
$$

In particular there exists a minimizing sequence for $\min _{\mathcal{A}_{1}} W$ consisting of periodic vectorfields.

**Corollary 4.5**. Let $p<2$ and let $P$ be a probability measure on $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ which is invariant under the action of translations and concentrated in $\mathcal{A}_{1}$. Then there exists a sequence $R \rightarrow$ $+\infty$ and a sequence $\left\{j_{R}\right\}_{R}$ of vector fields defined over $K_{R}$ such that

- -  There exists a finite subset $\Lambda_{R}$ of the interior of $K_{R}$ such that

  

$$
\begin{cases}\operatorname{curl} j_{R}=2 \pi \sum_{p \in \Lambda_{R}} \delta_{p}-1 & \text { in } K_{R} \\ j_{R} \cdot \tau=0 & \text { on } \partial K_{R} .\end{cases}
$$

- -  Letting $P_{R}$ be the probability measure on $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ which is defined as the image of the normalized Lebesgue measure on $K_{R}$ by $x \mapsto j_{R}(x+\cdot)$ where $j_{R}$ is extended periodically to the whole $\mathbb{R}^{2}$, we have $P_{R} \rightarrow P$ weakly as $R \rightarrow \infty$.

- $-\limsup _{R \rightarrow \infty} \frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq \int W_{K}(j) d P(j)$.

### 4.1 A mass displacement result

In this subsection, we show that even though the integrand in the definition of $W$ is not bounded below, we can somehow reduce to that case by a "mass displacement" method, which is an adaptation of that of \[SS3\]. The situation is much simpler here due to the fact that all degrees are +1. It follows the same steps however, consisting in ball construction combined with mass displacement.

We begin with a ball construction argument à la Sandier and Jerrard Sa, Je\]. For the sake of generality, we prove the result for an average density $m$ which may depend on $x$.

**Proposition 4.6**. Assume $\operatorname{curl} j=\nu-m$ in the sense of distributions in some open set $U$, where $m \in L^{\infty}(U)$ and $\nu=2 \pi \sum_{p \in \Lambda} \delta_{p}$ for some finite subset $\Lambda$ of $U$, and that $j \in L_{\text {loc }}^{2}(U \backslash \Lambda)$. Let $n=\# \Lambda$ and $\eta_{0}>0$ be the minimal distance between points of $\Lambda$. Then there exists for any $r \in(0,1]$ a family of disjoint closed balls $\mathcal{B}_{r}$ of total radius $r$ covering $\Lambda$ such that:

- -  If $\Lambda=\{p\}$ then $\mathcal{B}_{r}=\{B(p, r)\}$.

- -  If $r / n \leq \eta_{0}$, then $\mathcal{B}_{r}=\left\{B\left(p, \frac{r}{n}\right)\right\}_{p \in \Lambda}$.

- -  The set $\cup_{B \in \mathcal{B}_{r}} B$ is increasing as a function of $r$. Moreover, for any $\eta \leq r / n$, and every $B \in \mathcal{B}_{r}$ such that $B \subset U$ we have, letting $d_{B}=\#(\Lambda \cap B)$,

  

$$
\frac{1}{2} \int_{B \backslash \cup_{p \in \Lambda} B(p, \eta)}|j|^{2} \geq \pi d_{B}\left(\log \frac{r}{n \eta}-\|m\|_{\infty} \frac{r^{2}}{2}\right) .
$$

- -  If $B \in \mathcal{B}_{r}$ and $\chi$ is a positive function with support in $U$, then

  

$$
\int_{B \backslash \cup_{p \in \Lambda} B(p, \eta)} \chi|j|^{2}-2 \pi\left(\log \frac{r}{n \eta}-\|m\|_{\infty} \frac{r^{2}}{2}\right) \sum_{p \in B \cap \Lambda} \chi(p) \geq-2 r \nu(B)\|\nabla \chi\|_{\infty} .
$$

> [!proof]- Proof of the first three items
> We let $M=\|m\|_{\infty}$. The first items are obtained by a standard ball construction argument à la Jerrard/Sandier. Since curl $j=\nu-m$ we have for any circle $C=\partial B$ of radius $r(B)$ not intersecting $\Lambda$, and letting $d_{B}=\#(\Lambda \cap B)$,
>
> $$
> \int_{C} j \cdot \tau \geq \nu(B)-M \pi r_{B}^{2}=2 \pi d_{B}-M \pi r_{B}^{2}
> $$
>
> Using the Cauchy-Schwarz inequality and the fact that $d_{B}$ is a nonnegative integer, we deduce that
>
> $$
> \int_{C}|j|^{2} \geq \frac{2 \pi}{r_{B}}\left(d_{B}\right)^{2}-2 \pi M d_{B} r_{B} \geq 2 \pi d_{B}\left(\frac{1}{r_{B}}-M r_{B}\right) .
> $$
>
> Define $\mathcal{F}(x, r)=\int_{B(x, r)}|j|^{2}$. The above yields
>
> $$
> \frac{\partial \mathcal{F}}{\partial r} \geq 2 \pi d_{B}\left(\frac{1}{r_{B}}-M r_{B}\right) .
> $$
>
> In order to define $\mathcal{B}_{r}$, we first fix a reference family of balls produced via a ball-growth. Set $\eta_{1}=\min \left\{\eta_{0} / 3,1 /(n+1)\right\}$ and let $\mathcal{B}_{0}=\left\{\bar{B}\left(p, \eta_{1}\right)\right\}_{p \in \Lambda}$. According to the definition of $\eta_{0}$, we have that $\mathcal{B}_{0}$ is a finite, disjoint collection of closed balls of total radius $n \eta_{1}<1$. We then apply Theorem 4.2 of \[SS4\] to $\mathcal{B}_{0}$ to produce a family of collections $\{\mathcal{B}(s)\}_{s \in\left[0, \log \frac{1}{n \eta_{1}}\right]}$, such that the total radius of the balls in $\mathcal{B}(s)$ is $r=n \eta_{1} e^{s}$. Then, given $n \eta_{1}<r<1$ we may choose $s=\log \frac{r}{n \eta_{1}}$ and write $\mathcal{B}_{r}$ for $\mathcal{B}(s)$. We then extend this reference family "backward" to radii smaller than $n \eta_{1}$ by letting $\mathcal{B}_{r}=\{\bar{B}(p, r / n)\}_{p \in \Lambda}$ for any $0<r \leq n \eta_{1}$.
>
> Since the balls in these collections never become tangent when $r<n \eta_{1}$, for any $\eta>0$ we may trivially view $\{\mathcal{B}(s)\}_{s}$, where $\mathcal{B}(s)=\mathcal{B}_{r}$, with $r=n \eta e^{s}$ as having been generated by a ball-growth from $\mathcal{B}(0)=\{\bar{B}(p, \eta)\}_{p \in \Lambda}$, i.e. satisfying all the results of Theorem 4.2 in \[SS4\]. Then each $\mathcal{B}_{r}$ has total radius $r$ and covers $\Lambda$ and from Proposition 4.1 in \[SS4\] for every $B \in \mathcal{B}_{r}=\mathcal{B}(s)$, with $r=n \eta e^{s}$,
>
> $$
> \int_{B \backslash \cup_{p \in \Lambda} B(p, \eta)}|j|^{2} \geq \int_{0}^{s} \sum_{\substack{B^{\prime} \in \mathcal{B}(t) \\ B^{\prime} \subset B}} 2 \pi d_{B^{\prime}}\left(1-M r_{B^{\prime}}^{2}\right) d t
> $$
>
> Since the sum of the $d_{B^{\prime}}$ ’s is $\#(B \cap \Lambda)$ and since the sum of the $r_{B^{\prime}}$ ’s is less than $n \eta e^{t}$, we find
>
> $$
> \int_{B \backslash \cup_{p \in \Lambda} B(p, \eta)}|j|^{2} \geq 2 \pi d_{B} \int_{0}^{s}\left(1-M\left(n \eta e^{t}\right)^{2}\right) d t=2 \pi d_{B}\left(\log \frac{r}{n \eta}-M \frac{r^{2}-n^{2} \eta^{2}}{2}\right) .
> $$
>
> Since this is true for any $0<\eta<r / n$, the first three items are satisfied. $\square$



> [!proof]- Proof of the last item
> Let $B_{\eta}=B \backslash \cup_{p \in \Lambda} B(p, \eta)$. Then by the "layer-cake" theorem
>
> $$
> \int_{B_{\eta}} \chi|j|^{2}=\int_{0}^{+\infty}\left(\int_{B_{\eta} \cap\{\chi>t\}}|j|^{2}\right) d t .
> $$
>
> Now if $a \in \Lambda \cap B$, then for any $s \in(0, r]$ there exists a closed ball $B_{a, s} \in \mathcal{B}_{s}$ containing $a$. For $t>0$ we call
>
> $$
> s(a, t)=\sup \left\{s \in(0,1], B_{a, s} \subset\{\chi>t\}\right\}
> $$
>
> if this set is nonempty, and let $s(a, t)=0$ otherwise, i.e. if $\chi(a) \leq t$. Then we let $B_{a}^{t}=B_{a, s(a, t)}$. Note that $a$ is not necessarily the center of $B_{a}^{t}$, note also that $s(a, t)$ bounds from above the radius of $B_{a}^{t}$, but is not necessarily equal to it.
>
> As noted above $s(a, t)=0$ iff $\chi(a) \leq t$ while if $s(a, t) \in(0, r)$ then $B_{a}^{t} \not \subset\{\chi>t\}$, otherwise there would exist $s^{\prime}>s(a, t)$ such that $B_{a, s^{\prime}} \subset\{\chi>t\}$, contradicting the definition of $s(a, t)$. Thus, choosing $y$ in $B_{a}^{t} \backslash\{\chi>t\}$, we have
>
> $$
> \chi(a)-t \leq \chi(a)-\chi(y) \leq 2 s(a, t)\|\nabla \chi\|_{\infty} .
> $$
>
> Also, for any $t \geq 0$ the collection $\left\{B_{a}^{t}\right\}_{a}$, where $a \in \Lambda$ and the $a$ ’s for which $s(a, t)=0$ have been excluded, is disjoint. Indeed if $a, b \in \Lambda$ and $s(a, t) \geq s(b, t)$ then, since $\mathcal{B}_{s(a, t)}$ is disjoint, the balls $B_{a, s(a, t)}$ and $B_{b, s(a, t)}$ are either equal or disjoint. If they are disjoint we note that $s(a, t) \geq s(b, t)$ implies that $B_{b, s(b, t)} \subset B_{b, s(a, t)}$ and therefore $B_{b}^{t}=B_{b, s(b, t)}$ and $B_{a}^{t}=B_{a, s(a, t)}$ are disjoint. If they are equal, then $B_{b, s(a, t)} \subset E_{t} \cap B$ and therefore $s(b, t) \geq s(a, t)$, which implies $s(b, t)=s(a, t)$ and then $B_{b}^{t}=B_{a}^{t}$.
>
> Now assume that $B^{\prime} \in\left\{B_{a}^{t}\right\}_{a}$ and let $s$ be the common value of $s(a, t)$ for $a$ ’s in $B^{\prime} \cap \Lambda$ and $n=\# \Lambda$. Then the previous item of the proposition yields for any $\eta<\min \left(\eta_{0}, r / n\right)$ (but the inequality is trivially true if $\eta>r / n$ ),
>
> $$
> \int_{B^{\prime} \backslash \cup_{p \in \Lambda} B(p, \eta)}|j|^{2} \geq \nu\left(B^{\prime}\right)\left(\log \frac{s}{n \eta}-M \frac{s^{2}}{2}\right)_{+} .
> $$
>
> We may rewrite the above as
>
> $$
> \int_{B^{\prime} \backslash \cup_{p \in \Lambda} B(p, \eta)}|j|^{2} \geq 2 \pi \sum_{a \in B^{\prime} \cap \Lambda}\left(\log \frac{s(a, t)}{n \eta}-M \frac{s(a, t)^{2}}{2}\right)_{+}
> $$
>
> and summing over $B^{\prime} \in\left\{B_{a}^{t}\right\}_{a}$ we deduce, noting that the $a$ ’s for which $s(a, t)=0$ do not contribute to the sum,
>
> $$
> \int_{B_{\eta} \cap\{\chi>t\}}|j|^{2} \geq 2 \pi \sum_{a \in B \cap \Lambda}\left(\log \frac{s(a, t)}{n \eta}-M \frac{s(a, t)^{2}}{2}\right)_{+} .
> $$
>
> Integrating the above in view of (4.9) yields, using (4.10) and the fact that $s(a, t) \leq r$,
>
> $$
> \begin{aligned}
> \int_{B_{\eta}} \chi|j|^{2} \geq 2 \pi \sum_{a \in B \cap \Lambda} \int_{0}^{\chi(a)} & \left(\log \frac{s(a, t)}{n \eta}-M \frac{s(a, t)^{2}}{2}\right)+d t \geq \\
> & 2 \pi \sum_{a \in B \cap \Lambda} \int_{0}^{\chi(a)}\left(\log \frac{r}{n \eta}+\log \left(\frac{\chi(a)-t}{2 r\|\nabla \chi\|_{\infty}} \wedge 1\right)-M \frac{r^{2}}{2}\right) d t .
> \end{aligned}
> $$
>
> The right-hand side is greater than
>
> $$
> 2 \pi \sum_{a \in B \cap \Lambda}\left(\chi(a)\left(\log \frac{r}{n \eta}-M \frac{r^{2}}{2}\right)-2 r\|\nabla \chi\|_{\infty}\right),
> $$
>
> which proves the result. $\square$



We deduce a control of $j$ by $W$, which we point out is substantially improved in \[ST\] into a control in a critical Lorentz space.

**Lemma 4.7**. Let $\chi$ be a positive function compactly supported in an open set $U$ and assume that $\operatorname{curl} j=\nu-m$ in

$$
\widehat{U}:=\{x \mid d(x, U)<1\}
$$

where $\nu=2 \pi \sum_{p \in \Lambda} \delta_{p}$ for some finite subset $\Lambda$ of $\widehat{U}$. Then, there exists $C>0$ universal and for any $p \in[1,2), C_{p}>0$ depending only on $p$, such that

$$
\int_{U} \chi^{p / 2}|j|^{p} \leq C\left(|U|+C_{p}\right)^{1-p / 2}\left(W(j, \chi)+n\left(\log n+\|m\|_{\infty}\right)\|\chi\|_{\infty}+n\|\nabla \chi\|_{\infty}\right)^{p / 2} .
$$

where $n=\nu(\widehat{U}) / 2 \pi=\# \Lambda$.

> [!proof]- Proof
> We use an argument of M. Struwe \[St\]. Let $M=\|m\|_{\infty}$. We construct as above balls $\mathcal{B}_{r}$ in $\widehat{U}$ and define for $k \geq 1$ the set $U_{k}=\mathcal{B}_{2^{-k}} \backslash \mathcal{B}_{2^{-(k+1)}}$ and $U_{0}=\widehat{U} \backslash \mathcal{B}_{1 / 2}$. Then since $\chi$ is supported in $U$, we have by Hölder’s inequality,
>
> $$
> \int_{U} \chi^{p / 2}|j|^{p}=\int_{\widehat{U}} \chi^{p / 2}|j|^{p}=\sum_{k=0}^{\infty} \int_{U_{k}} \chi^{p / 2}|j|^{p} \leq \sum_{k=0}^{\infty}\left|U_{k}\right|^{1-p / 2}\left(\int_{U_{k}} \chi|j|^{2}\right)^{p / 2} .
> $$
>
> For any given $k \in \mathbb{N}$ and if $\eta$ is small enough we have $U_{k} \subset U_{\eta} \backslash\left(\mathcal{B}_{2^{-(k+1)}}\right)_{\eta}$, where we have written $A_{\eta}=A \backslash \cup_{p \in \Lambda} B(p, \eta)$. For any ball $B \in \mathcal{B}_{2^{-(k+1)}}$, if $B$ intersects the support of $\chi$ then $B \subset \widehat{U}$ and thus the previous proposition yields
>
> $$
> \int_{B_{\eta}} \chi|j|^{2} \geq 2 \pi\left(\log \frac{2^{-(k+1)}}{n \eta}-C M\right) \sum_{p \in B \cap \Lambda} \chi(p)-C \nu(B)\|\nabla \chi\|_{\infty} .
> $$
>
> Summing over balls in $\mathcal{B}_{2^{-(k+1)}}$ and subtracting from $\int_{U_{\eta}} \chi|j|^{2}$ we find
>
> $$
> \int_{U_{k}} \chi|j|^{2} \leq \int_{U_{\eta}} \chi|j|^{2}-2 \pi\left(\log \frac{2^{-(k+1)}}{n \eta}-C M\right) \sum_{p \in U \cap \Lambda} \chi(p)+C \nu(U)\|\nabla \chi\|_{\infty} .
> $$
>
> Taking the limit $\eta \rightarrow 0$ and plugging into (4.11) we find, recalling that $n=\# \Lambda$,
>
> $$
> \int_{U} \chi^{p / 2}|j|^{p} \leq \sum_{k=0}^{\infty}\left|U_{k}\right|^{1-p / 2}\left(W(j, \chi)+C n(M+k+\log n)\|\chi\|_{\infty}+C n\|\nabla \chi\|_{\infty}\right)^{p / 2} .
> $$
>
> We have $\left|U_{0}\right| \leq|U|$ while for $k \geq 1$ we have $\left|U_{k}\right| \leq C 2^{-k}$. It follows easily that for some $C_{p}, C>0$,
>
> $$
> \int_{U} \chi^{p / 2}|j|^{p} \leq C\left(|U|+C_{p}\right)^{1-p / 2}\left(2 W(j, \chi)+n(\log n+M)\|\chi\|_{\infty}+n\|\nabla \chi\|_{\infty}\right)^{p / 2} .
> $$
>
> $\square$



**Lemma 4.8**. Assume that $m \in L^{\infty}\left(B_{R}\right)$ and $\left\{\left(j_{n}, \nu_{n}\right)\right\}_{n}$ is a sequence in $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right) \times \mathcal{M}$ such that $\nu_{n}$ restricted to $B_{R}$ is of the form $2 \pi \sum_{i} \delta_{a_{i}}$ for every $n$, with div $j_{n}=0$ and $\operatorname{curl} j_{n}=\nu_{n}-m$, and which converges in the distributional sense to $(j, \nu)$ on $B_{R}$.

Then $\operatorname{div} j=0$ and $\operatorname{curl} j=\nu-m$ on $B_{R}$, where $\nu$ is a locally finite sum of the form $2 \pi \sum_{p \in \Lambda} d_{p} \delta_{p}$, where $\Lambda$ is a discrete subset of $B_{R}$ and $d_{p} \in \mathbb{N}^{*}$. Moreover, if $\chi \in C_{c}^{\infty}\left(B_{R}\right)$ is positive and $\sup _{n} W\left(j_{n}, \chi\right)<+\infty$, then $d_{p}=1$ for every $p$ such that $\chi(p) \neq 0$. In addition, for any smooth function $\xi$ compactly supported in $\{\chi>0\}$ we have

$$
\liminf _{n \rightarrow+\infty} W\left(j_{n}, \xi\right)=W(j, \xi) .
$$

> [!proof]- Proof
> This is essentially a consequence of the type of analysis of \[BBH\]. First, since $\nu_{n}$ is positive for each $n$, the distributional convergence of $\left\{\nu_{n}\right\}_{n}$ is in fact a weak convergence of the measures, and $\left\{\nu_{n}\right\}_{n}$ is locally bounded on $B_{R}$, and we deduce that $\nu$ is of the form $2 \pi \sum_{p \in \Lambda} d_{p} \delta_{p}$ with $d_{p} \in \mathbb{N}^{*}$. That $\operatorname{div} j=0$ and $\operatorname{curl} j=\nu-m$ on $B_{R}$ follows by passing to the limit in the corresponding equations satisfied by $j_{n}, \nu_{n}$.
>
> Now assume $\sup _{n} W\left(j_{n}, \chi\right)<+\infty$, let $U$ be an open set compactly included in $B_{R}$ and containing the support of $\chi$, and choose $\eta>0$. Let $U_{\eta}=U \backslash \cup_{p \in \Lambda} B(p, \eta)$. If $n$ is large enough depending on $\eta$ we have $\Lambda_{n} \cap U_{\eta}=\varnothing$ hence $\operatorname{div}\left(j-j_{n}\right)=\operatorname{curl}\left(j-j_{n}\right)=0$ in $U_{\eta}$. Elliptic regularity then implies that $j_{n} \rightarrow j$ in $C^{k}\left(U_{2 \eta}\right)$ for any $k \in \mathbb{N}$ and thus we have convergence in $C_{\text {loc }}^{k}\left(B_{R} \backslash \Lambda\right)$. In particular we have for any $\rho>0$
>
> $$
> \lim _{n \rightarrow \infty} \frac{1}{2} \int_{U_{\rho}} \chi\left|j_{n}\right|^{2}=\frac{1}{2} \int_{U_{\rho}} \chi|j|^{2} .
> $$
>
> We choose $\rho$ small enough so that the balls $B(p, \rho)$ for $p \in \Lambda \cap U$ are disjoint. Then for each $p \in \Lambda \cap U$ and $n$ large enough, there are exactly $d_{p} \geq 1$ points $p_{n}^{1}, \ldots, p_{n}^{d_{p}}$ in $\Lambda_{n} \cap B(p, \rho)$, and these points converge to $p$. We apply Proposition 4.6 to $\left(j_{n}, \nu_{n}\right)$ in $B(p, \rho)$, with $r=\rho^{2}$. We deduce the existence of a family of balls $\mathcal{B}_{n}$ of total radius $\rho^{2}$ containing the points $p_{n}^{k}$ and such that for $\eta>0$ small enough
>
> $$
> \int_{\mathcal{B}_{n} \backslash \cup_{k} B\left(p_{n}^{k}, \eta\right)} \chi\left|j_{n}\right|^{2}-2 \pi\left(\log \frac{\rho^{2}}{d_{p} \eta}-C M\right) \sum_{k=1}^{d_{p}} \chi\left(p_{n}^{k}\right) \geq-C d_{p} \rho^{2}\|\nabla \chi\|_{\infty} .
> $$
>
> Moreover, since the $p_{n}^{k}$ ’s converge to $p$ as $n \rightarrow+\infty$, if $n$ is chosen large enough then they are at distance less than $\rho^{2}$ from $p$ hence $\mathcal{B}_{n} \subset B\left(p, 2 \rho^{2}\right)$. Using (4.8) to bound from below $\int_{\partial B(p, t)}\left|j_{n}\right|^{2}$ for $2 \rho^{2}<t<\rho$, we find
>
> $$
> \frac{1}{2} \int_{B(p, \rho) \backslash \mathcal{B}_{n}} \chi\left|j_{n}\right|^{2} \geq \frac{1}{2}\left(\min _{B(p, \rho)} \chi\right) \int_{B(p, \rho) \backslash \mathcal{B}_{n}}\left|j_{n}\right|^{2} \geq \pi\left(\min _{B(p, \rho)} \chi\right) d_{p}^{2} \log \frac{\rho}{2 \rho^{2}}-C d_{p} \rho .
> $$
>
> Also, since on $B(p, \rho)$ we have $\min _{B(p, \rho)} \chi \geq \chi-2 \rho\|\nabla \chi\|_{\infty}$, we may write
>
> $$
> \left(\min _{B(p, \rho)} \chi\right) d_{p}^{2} \geq \sum_{k} \chi\left(p_{n}^{k}\right)+\chi(p)\left(d_{p}^{2}-d_{p}\right)-C \rho d_{p}^{2}\|\nabla \chi\|_{\infty} .
> $$
>
> Putting together the above lower bounds, replacing $\chi\left(p_{n}^{k}\right)$ by $\chi(p)-C \rho\|\nabla \chi\|_{\infty}$, and summing with respect to $k$ and $p$, we deduce
>
> $$
> \begin{aligned}
> & \frac{1}{2} \int_{U \backslash \cup_{p \in \Lambda_{n}} B(p, \eta)} \chi\left|j_{n}\right|^{2} \geq \frac{1}{2} \int_{U_{\rho}} \chi\left|j_{n}\right|^{2}+\pi \log \frac{\rho^{2}}{\eta} \sum_{p \in \Lambda_{n}} \chi(p)+\pi \log \frac{\rho}{2 \rho^{2}} \sum_{p \in \Lambda_{n}} \chi(p) \\
> & \quad+\pi \log \frac{\rho}{2 \rho^{2}} \sum_{p \in \Lambda}\left(d_{p}^{2}-d_{p}\right) \chi(p)-C \sum_{p \in \Lambda} d_{p}\left(\log d_{p}+1\right) C(\chi)-C \rho \log \frac{1}{2 \rho} \sum_{p \in \Lambda} d_{p}^{2} C(\chi),
> \end{aligned}
> $$
>
> where $C(\chi)$ denotes a constant depending only on the function $\chi$ and possibly on $M$. Adding $\pi \log \eta \sum_{p} \chi(p)$ on both sides and passing to the limit $\eta \rightarrow 0$ we find
>
> $$
> W\left(j_{n}, \chi\right) \geq \frac{1}{2} \int_{U_{\rho}} \chi\left|j_{n}\right|^{2}+\pi \log \frac{\rho}{2} \sum_{p \in \Lambda_{n}} \chi(p)+\pi \log \frac{1}{2 \rho} \sum_{p \in \Lambda}\left(d_{p}^{2}-d_{p}\right) \chi(p)-R
> $$
>
> where the error term $R$ is bounded independently of $\rho \in(0,1], n$. This inequality is true for $n$ large enough, but the left-hand side was assumed to be bounded above independently of $n$, hence the right-hand side is bounded above independently of $\rho, n$, which can only be true if $\left(d_{p}{ }^{2}-d_{p}-1\right) \chi(p) \leq 0$ for every $p \in \Lambda$, i.e. (since $d_{p}$ is a nonzero integer) if $d_{p}=1$ for every $p \in \Lambda$ such that $\chi(p) \neq 0$.
>
> We now prove that $\liminf _{n \rightarrow+\infty} W\left(j_{n}, \xi\right)=W(j, \xi)$ if $\operatorname{Supp}(\xi) \subset\{\chi>0\}$. For this we note that since $j_{n} \rightarrow j$ in $C_{\text {loc }}^{k}\left(B_{R} \backslash \Lambda\right)$, then for any $\rho>0$ we have
>
> $$
> I\left(j_{n}, \rho\right):=\frac{1}{2} \int_{U_{\rho}} \xi\left|j_{n}\right|^{2}+\pi \sum_{p \in \Lambda_{n}} \xi(p) \log \rho \xrightarrow{n \rightarrow+\infty} I(j, \rho) .
> $$
>
> Then, the convergence of $W\left(j_{n}, \xi\right)$ to $W(j, \xi)$ will follow if we may reverse the limits $n \rightarrow \infty$ and $\rho \rightarrow 0$, which is the case provided for instance that $I\left(j_{n}, \rho\right)$ tends to $W\left(j_{n}, \xi\right)$ as $\rho \rightarrow 0$ uniformly with respect to $n$.
>
> We prove this fact. Denote by $\left\{p_{1}, \ldots, p_{k}\right\}$ the set $\Lambda \cap \operatorname{Supp}(\xi)$. We know already that the points are distinct hence there exist a neighborhood $\mathcal{V}$ of $\operatorname{Supp}(\xi)$ and $k$ sequences $\left\{p_{i}^{n}\right\}_{n}$, $1 \leq i \leq k$ such that $\Lambda_{n} \cap \mathcal{V}=\left\{p_{i}^{n}\right\}_{i}$ and such that $p_{i}^{n} \rightarrow p_{i}$ as $n \rightarrow+\infty$. There exists $N_{0}$ such that if $n>N_{0}$ then $\left|p_{i}^{n}-p_{i}\right|<\rho_{0}$ when $i \neq j$, where $\rho_{0}=\frac{1}{4} m i n_{i \neq j}\left|p_{i}-p_{j}\right|$.
>
> Now choose $\rho_{1}<\rho_{2}<\rho_{0}$ and $n>N_{0}$. We have $j_{n}=-\nabla^{\perp} H_{n}$, where $-\Delta H_{n}=2 \pi \delta_{p_{i}^{n}}-m$ in $B\left(p_{i}^{n}, 2 \rho_{0}\right)$ with $\|m\|_{\infty}<M$. Then $H_{n}=\log \left|\cdot-p_{i}^{n}\right|+H_{i, n}$, where $H_{i, n}$ is bounded by a constant independent of $n$ in $C^{1}\left(B\left(p_{i}^{n}, \rho\right)\right)$. It follows straightforwardly by writing $\left|j_{n}\right|^{2}=\left|\nabla \log +\nabla H_{i, n}\right|^{2}$, expanding and estimating each term, that
>
> $$
> \left.\left.\left|\frac{1}{2} \int_{B\left(p_{i}^{n}, \rho_{2}\right) \backslash B\left(p_{i}^{n}, \rho_{1}\right)} \xi\right| j_{n}\right|^{2}-\pi \xi\left(p_{i}^{n}\right) \log \frac{\rho_{2}}{\rho_{1}} \right\rvert\, \leq C \rho_{2}\|\nabla \xi\|_{\infty}+C \sqrt{\rho_{2}}\|\xi\|_{\infty},
> $$
>
> where $C$ is independent of $n \leq N_{0}$. The left-hand side is nothing but $\left|I\left(j_{n}, \rho_{2}\right)-I\left(j_{n}, \rho_{1}\right)\right|$ thus we have proved the uniform convergence w.r.t. $n$ of $I\left(j_{n}, \rho\right)$ as $\rho \rightarrow 0$, and then it follows that $W\left(j_{n}, \xi\right) \rightarrow W(j, \xi)$. $\square$



The energy density defining $W,|j|^{2}+\log \eta \sum_{p} \delta_{p}$ has no sign, which makes it impossible to apply directly Theorem 3 to it. We now show that it can be modified into a density bounded below by a constant, using again the mass displacement method introduced in \[SS3\] (but in a simpler setting), that is by absorbing the negative part into the positive part while making a controlled error.

The next proposition summarizes the properties of the modified density $g$.

**Proposition 4.9**. Assume $U \subset \mathbb{R}^{2}$ is open and $(j, \nu)$ are such that $\nu=2 \pi \sum_{p \in \Lambda} \delta_{p}$ for some finite subset $\Lambda$ of $\widehat{U}$ and $\operatorname{curl} j=\nu-m, \operatorname{div} j=0$ in $\widehat{U}$, where $m \in L^{\infty}(\widehat{U})$. Then there exists a measure $g$ supported on $\widehat{U}$ and such that

- -  $g \geq-C\left(\|m\|_{\infty}^{2}+1\right)$ on $\widehat{U}$, where $C$ is a universal constant.

- -  For any function $\chi$ compactly supported in $U$ we have

  

$$
\left|W(j, \chi)-\int \chi d g\right| \leq C n\left(\log n+\|m\|_{\infty}\right)\|\nabla \chi\|_{\infty},
$$

  where $n=\#\{p \in \Lambda \mid B(p, C) \cap \operatorname{Supp}(\nabla \chi) \neq \varnothing\}$ and $C$ is universal.

- -  For any $E \subset U$,

  

$$
\#(\Lambda \cap E) \leq C\left(1+\|m\|_{\infty}^{2}|\widehat{E}|+g(\widehat{E})\right),
$$

  where $C$ is universal.

> [!proof]- Proof
> The proof follows the method of \[SS3\]. Throughout $M=\|m\|_{\infty}$. We cover $\mathbb{R}^{2}$ by the balls of radius $1 / 4$ whose centers are in $\frac{\mathbb{Z}}{4} \times \frac{\mathbb{Z}}{4}$. We call this cover $\left\{U_{\alpha}\right\}_{\alpha}$ and $\left\{x_{\alpha}\right\}_{\alpha}$ the centers. In each $U_{\alpha} \cap \widehat{U}$ and for any $r \in(0,1 / 4)$ we construct disjoint balls $\mathcal{B}_{r}^{\alpha}$ using Proposition 4.6. Then choosing a small enough $\rho \in(0,1 / 4)$ to be specified below, we may extract from $\cup_{\alpha} \mathcal{B}_{\rho}^{\alpha}$ a disjoint family which still covers $\Lambda$ as follows: Denoting by $\mathcal{C}$ a connected component of $\cup_{\alpha} \mathcal{B}_{\rho}^{\alpha}$, we claim that there exists $\alpha_{0}$ such that $\mathcal{C} \subset U_{\alpha_{0}}$. Indeed if $x \in \mathcal{C}$ and letting $\ell$ be a Lebesgue number of the covering $\left\{U_{\alpha}\right\}_{\alpha}$ (in our case $\ell \leq 1 / 4$ ), there exists $\alpha_{0}$ such that $B(x, \ell) \subset U_{\alpha_{0}}$. If $\mathcal{C}$ intersected the complement of $U_{\alpha_{0}}$, there would exist a chain of balls connecting $x$ to $\left(U_{\alpha_{0}}\right)^{c}$, each of which would intersect $U_{\alpha_{0}}$. Each of the balls in the chain would belong to some $\mathcal{B}_{\rho}^{\beta}$ with $\beta$ such that dist $\left(U_{\beta}, U_{\alpha_{0}}\right) \leq 2 \rho<1 / 2$. Thus, calling $k$ the maximum number of $\beta$ ’s such that dist $\left(U_{\beta}, U_{\alpha_{0}}\right)<1 / 2$, the length of the chain is at most $2 k \rho$ and thus $\ell \leq 2 k \rho$. If we choose $\rho<\ell / 2 k$, this is impossible and the claim is proven. Let us then choose $\rho=\ell / 4 k$. By the above, each $\mathcal{C}$ is included in some $U_{\alpha}$.
>
> Then, to obtain a disjoint cover of $\Lambda$ from $\cup_{\alpha} \mathcal{B}_{\rho}^{\alpha}$, we let $\mathcal{C}$ run over all the connected components of $\cup_{\alpha} \mathcal{B}_{\rho}^{\alpha}$ and for a given $\mathcal{C}$ such that $\mathcal{C} \subset U_{\alpha_{0}}$, we remove from $\mathcal{C}$ the balls which do not belong to $\mathcal{B}_{\rho}^{\alpha_{0}}$. We will still denote $\mathcal{B}_{\rho}^{\alpha}$ the family with deleted balls, and let $\mathcal{B}_{\rho}=\cup_{\alpha} \mathcal{B}_{\rho}^{\alpha}$. Then $\mathcal{B}_{\rho}$ covers $\Lambda$ and is disjoint.
>
> We then proceed to the mass displacement. Note that by construction every ball in $\mathcal{B}_{\rho}^{\alpha}$ is included in $U_{\alpha}$.
>
> From the last item of Proposition 4.6 applied to a ball $B \in \mathcal{B}_{\rho}^{\alpha}$, if $\eta$ is small enough then, letting $B_{\eta}=B \backslash \cup_{p \in \Lambda} B(p, \eta)$, for any function $\chi$ vanishing outside $B \cap \widehat{U}$ we have
>
> $$
> \int_{B_{\eta}} \chi|j|^{2}-2 \pi\left(\log \frac{\rho}{n_{\alpha} \eta}-C M\right) \sum_{p \in B \cap \Lambda} \chi(p) \geq-C \nu(B)\|\nabla \chi\|_{L^{\infty}(B)},
> $$
>
> where $n_{\alpha}=\nu\left(U_{\alpha}\right)$ and $M=\|m\|_{\infty}$. Then applying Lemma 3.1 of \[SS3\] to
>
> $$
> f_{B, \eta}=\frac{1}{2}\left(|j|^{2} \mathbf{1}_{B_{\eta}}-\left(\log \frac{\rho}{n_{\alpha} \eta}-C M\right) 2 \pi \sum_{p \in B \cap \Lambda} \delta_{p}\right)
> $$
>
> we deduce the existence of a positive measure $g_{B, \eta}$ such that $\left\|f_{B, \eta}-g_{B, \eta}\right\| \leq C \nu(B)$, where the norm is that of the dual of the space Lip of Lipschitz functions in $B$ which vanish outside $B \cap \widehat{U}$. Now we let $\eta \rightarrow 0$. Since $g_{B, \eta} \geq 0$, it subsequentially converges to a positive measure $g_{B}$ and for any $\chi \in \operatorname{Lip}$,
>
> $$
> \left|\int \chi d g_{B}-W_{B}(j, \chi)\right| \leq C \nu(B)\|\nabla \chi\|_{L^{\infty}(B)}, \quad \text { where } \quad W_{B}(j, \chi)=\lim _{\eta \rightarrow 0} \int \chi d f_{B, \eta} .
> $$
>
> Next we note that, letting $W^{\prime}(j, \chi)=W(j, \chi)-\sum_{B \in \mathcal{B}_{\rho}} W_{B}(j, \chi)$, we have
>
> $$
> W^{\prime}(j, \chi)=\int \chi d f^{\prime}, \quad \text { where } \quad f^{\prime}=\frac{1}{2}|j|^{2} \mathbf{1}_{U \backslash \mathcal{B}_{\rho}}+\pi \sum_{p \in \Lambda}\left(\log \frac{\rho}{n_{\alpha_{p}}}-C M\right) \delta_{p},
> $$
>
> where, denoting $\Lambda_{\alpha}$ the set of $p \in \Lambda$ belonging to a ball of $\mathcal{B}_{\rho}^{\alpha}$, we define $\alpha_{p}$ as the index $\alpha$ such that $p$ belongs to $\Lambda_{\alpha}$.
>
> We define a set $C_{\alpha}$ as follows: recall that $\rho$ was assumed equal to $\ell / 4 k$, where $\ell \leq 1 / 4$ and $k$ bounds the number of $\beta$ ’s such that dist $\left(U_{\beta}, U_{\alpha}\right)<1 / 2$ for any given $\alpha$. Therefore the total radius of the balls in $\mathcal{B}_{\rho}$ which are at distance less than $\frac{1}{2}$ from $U_{\alpha}$ is at most $k \rho<1 / 16$. In particular, letting $T_{\alpha}$ denote the set of $t \in\left(\frac{1}{4}, \frac{1}{2}\right)$ such that the circle of center $x_{\alpha}$ (where we recall $x_{\alpha}$ is the center of $U_{\alpha}$ ) and radius $t$ does not intersect $\mathcal{B}_{\rho}^{\alpha}$, we have $\left|T_{\alpha}\right| \geq 3 / 16$. We let $C_{\alpha}=\left\{x| | x-x_{\alpha} \mid \in T_{\alpha}\right\}$ and $D_{\alpha}=U_{\alpha} \cup C_{\alpha}$. If $U_{\alpha} \cap U \neq \varnothing$ then $d\left(x_{\alpha}, U\right) \leq 1 / 4$ hence $B\left(x_{\alpha}, \frac{1}{2}\right) \subset \widehat{U}$. In particular, we have $C_{\alpha} \subset D_{\alpha} \subset \widehat{U}$. Then there exists universal constants $c>0$ and $C$ such that
>
> $$
> \int_{C_{\alpha}}|j|^{2} \geq c n_{\alpha}^{2}-C M^{2} .
> $$
>
> To see this, apply the lower bound (4.8) on the circle $S_{t}=\left\{\left|x-x_{\alpha}\right|=t\right\}$, i.e. with $r_{B}=t$ and $d_{B}=\#\left(\Lambda \cap B\left(x_{\alpha}, t\right)\right)$. Using $d_{B} \geq n_{\alpha}$ and $t \in\left(\frac{1}{8}, \frac{1}{2}\right)$ we deduce that $\int_{S_{t}}|j|^{2} \geq \pi\left(n_{\alpha}\right)^{2}-\pi M n_{\alpha}$ and integrating with respect to $t \in T_{\alpha}$ yields (4.15).
>
> The overlap number of the sets $\left\{C_{\alpha}\right\}_{\alpha}$, defined as the maximum number of sets to which a given $x$ belongs is bounded by the overltap number of $\left\{B\left(x_{\alpha}, 3 / 4\right)\right\}_{\alpha}$, call it $k^{\prime}$. Then, letting
>
> $$
> f_{\alpha}=\frac{1}{2 k^{\prime}}|j|^{2} \mathbf{1}_{C_{\alpha}}+\pi \sum_{p \in \Lambda_{\alpha}}\left(\log \frac{\rho}{n_{\alpha}}-C M\right) \delta_{p},
> $$
>
> we have
>
> $$
> f^{\prime}-\sum_{\alpha} f_{\alpha} \geq|j|^{2} \mathbf{1}_{U \backslash \mathcal{B}_{\rho}}-\frac{1}{2 k^{\prime}}|j|^{2} \mathbf{1}_{C_{\alpha}} \geq \frac{1}{2}|j|^{2} \mathbf{1}_{U \backslash \mathcal{B}_{\rho}} \geq 0
> $$
>
> and, from (4.15),
>
> $$
> f_{\alpha}\left(D_{\alpha}\right)=\frac{1}{2 k^{\prime}} \int_{C_{\alpha}}|j|^{2}+\pi n_{\alpha}\left(\log \frac{\rho}{n_{\alpha}}-C M\right) \geq c n_{\alpha}^{2}-C\left(M^{2}+1\right),
> $$
>
> where the constants may have changed. We then apply \[SS3\] Lemma 3.2 over $D_{\alpha}$ to $f_{\alpha}+$ $\frac{C\left(M^{2}+1\right)}{\left|D_{\alpha}\right|}$, where $C$ is the constant in the right-hand side of (4.17). We deduce for any $\alpha$ such that $U_{\alpha} \cap U \neq \varnothing$ the existence of a measure $g_{\alpha}$ supported in $D_{\alpha}$ such that $g_{\alpha} \geq-\frac{C\left(M^{2}+1\right)}{\left|D_{\alpha}\right|}$ and such that, for every Lipschitz function $\chi$
>
> $$
> \int \chi d\left(f_{\alpha}-g_{\alpha}\right) \leq C\|\nabla \chi\|_{L^{\infty}\left(D_{\alpha}\right)}\left(f_{\alpha}\right)_{-}\left(D_{\alpha}\right) \leq C n_{\alpha}\left(\log n_{\alpha}+C(M+1)\right)\|\nabla \chi\|_{L^{\infty}\left(D_{\alpha}\right)} .
> $$
>
> In particular, taking $\chi=1$,
>
> $$
> g_{\alpha}\left(D_{\alpha}\right)=f_{\alpha}\left(D_{\alpha}\right) \geq c n_{\alpha}^{2}-C\left(M^{2}+1\right) .
> $$
>
> Now we let
>
> $$
> g=\sum_{B \in \mathcal{B}_{\rho}} g_{B}+\sum_{\substack{\alpha \text { s.t. } \\ U_{\alpha} \cap U \neq \varnothing}} g_{\alpha}+\left(f^{\prime}-\sum_{\alpha} f_{\alpha}\right) .
> $$
>
> The term $g_{B}$ is positive for every $B, f^{\prime}-\sum_{\alpha} f_{\alpha}$ is bounded below by (4.16), and $\sum_{\alpha} g_{\alpha}$ is bounded below by $-k^{\prime} C\left(M^{2}+1\right)$ since $g_{\alpha} \geq-C\left(M^{2}+1\right)$. Thus $g$ is bounded below by $\frac{1}{2}|j|^{2} \mathbf{1}_{U \backslash \mathcal{B}_{\rho}}-C\left(M^{2}+1\right) \geq-C\left(M^{2}+1\right)$, and we have proved the first item. In addition, if $\chi$ has support in $U$ then
>
> $$
> \sum_{\alpha} \int \chi d f_{\alpha}=\sum_{\substack{\alpha \text { s.t. } \\ U_{\alpha} \cap U ́ \neq \varnothing}} \int \chi d f_{\alpha}
> $$
>
> hence
>
> $$
> \begin{aligned}
> \int \chi d g=\int \chi d\left(\sum_{B} g_{B}+\sum_{\substack{\alpha \text { s.t. } \\
> U_{\alpha} \cap U \neq \varnothing}}\left(g_{\alpha}-f_{\alpha}\right)+f^{\prime}\right)= & \\
> & \sum_{B} \int \chi d g_{B}+\sum_{\substack{\alpha \text { s.t. } \\
> U_{\alpha} \cap U \neq \varnothing}} \int \chi d\left(g_{\alpha}-f_{\alpha}\right)+W^{\prime}(j, \chi)
> \end{aligned}
> $$
>
> hence in view of the definition of $W^{\prime}$, (4.14) and (4.18),
>
> $$
> \begin{aligned}
> \int \chi d g-W(j, \chi) & =\sum_{B \in \mathcal{B}_{\rho}}\left(\int \chi d g_{B}-W_{B}(j, \chi)\right)+\sum_{\substack{\alpha \text { s.t. } \\
> U \alpha \cap U \neq \varnothing}} \int \chi d\left(g_{\alpha}-f_{\alpha}\right) \\
> & \leq C\left(\sum_{B \in \mathcal{B}_{\rho}} \nu(B)\|\nabla \chi\|_{L^{\infty}(B)}+\sum_{\alpha} n_{\alpha}\left(\log n_{\alpha}+C(M+1)\right)\|\nabla \chi\|_{L^{\infty}\left(D_{\alpha}\right)}\right) .
> \end{aligned}
> $$
>
> Then if we denote by $A$ the set of $\alpha$ ’s such that $\|\nabla \chi\|_{L^{\infty}\left(D_{\alpha}\right)} \neq 0$, and $k$ is the overlap number of the $U_{\alpha}$ ’s,
>
> $$
> 2 \pi \sum_{\alpha \in A} n_{\alpha} \leq k \nu\left(\cup_{\alpha \in A} U_{\alpha}\right),
> $$
>
> and $x \in U_{\alpha}$ with $\alpha \in A$ implies that $\nabla \chi(y) \neq 0$ for some $y \in D_{\alpha}$ hence $B(x, 5 / 4) \cap \operatorname{Supp} \nabla \chi \neq$ $\varnothing$. It follows that $\sum_{\alpha \in A} n_{\alpha} \leq k n$, where $n$ is defined after (4.12). Similarly, the sum of $\nu(B)$ for $B$ ’s in $\mathcal{B}_{\rho}$ such that $\|\nabla \chi\|_{L^{\infty}(B)} \neq 0$ is less then $2 \pi n$. Thus (4.20) may be rewritten as (4.12).
>
> Finally, summing (4.19) for $\alpha$ ’s such that $U_{\alpha} \cap E \neq \varnothing$ and recalling that $g-\sum_{\alpha} g_{\alpha} \geq 0$, we easily deduce (4.13). $\square$



**Remark 4.10**. We have in fact proved the following stronger property on $g$ : There exists $\rho>0$ and a family $\mathcal{B}_{\rho}$ of disjoint closed balls covering $\Lambda$, such that the sum of the radii of the balls in $\mathcal{B}_{\rho}$ intersected with any ball of radius 1 is bounded by $C \rho<\frac{1}{2}$, and such that on $\hat{U}$

$$
g \geq-C\left(\|m\|_{\infty}^{2}+1\right)+\frac{1}{2}|j|^{2} \mathbf{1}_{U \backslash \mathcal{B}_{\rho}} .
$$

### 4.2 Application: proof of Proposition 4.1

We start with

**Lemma 4.11**. Assume $j \in \mathcal{A}_{1}$. Then, for any family $\left\{\mathbf{U}_{R}\right\}_{R}$ satisfying (1.5) and $R>C$, for any $p>1$,

$$
\max \left\{\left|\nu\left(\mathbf{U}_{R}\right)-\left|\mathbf{U}_{R}\right|\right|, \nu\left(\widehat{\mathbf{U}_{R}}\right)-\nu\left(\mathbf{U}_{R}\right)\right\} \leq C\left(R^{\theta}+R^{\theta\left(1-\frac{1}{p}\right)}\right)\left(\|j\|_{L^{p}\left(\mathbf{U}_{R+C}\right)}+1\right),
$$

where $\theta<2$ is the exponent in (1.5), and $C$ only depends on the constants in (1.5).

> [!proof]- Proof
> Let $d_{R}$ denote the signed distance to $\partial \mathbf{U}_{R}$, i.e. $d_{R}(x)=-d\left(x, \mathbf{U}_{R}{ }^{c}\right)$ if $x \in \mathbf{U}_{R}$ and $d_{R}(x)=d\left(x, \mathbf{U}_{R}\right)$ otherwise. Let $\mathbf{U}_{R}{ }^{t}=\left\{x \mid d_{R}(x) \leq t.\right\}$.
>
> Integrating (4.1) over $\mathbf{U}_{R}{ }^{t}$ and using Hölder’s inequality we find
>
> $$
> \left|\nu\left(\mathbf{U}_{R}^{t}\right)-\left|\mathbf{U}_{R}^{t}\right|\right|=\left|\int_{\partial \mathbf{U}_{R}^{t}} j \cdot \tau\right| \leq\left|\partial \mathbf{U}_{R}^{t}\right|^{1-\frac{1}{p}}\|j\|_{L^{p}\left(\partial \mathbf{U}_{R}^{t}\right)}
> $$
>
> Then, using the coarea formula,
>
> $$
> \int_{0}^{1}\left|\partial \mathbf{U}_{R}{ }^{t}\right| d t=\left|\mathbf{U}_{R}{ }^{1} \backslash \mathbf{U}_{R}\right|, \quad \int_{0}^{1}\|j\|_{L^{p}\left(\partial \mathbf{U}_{R}{ }^{t}\right)}^{p} d t=\|j\|_{L^{p}\left(\mathbf{U}_{R}{ }^{1} \backslash \mathbf{U}_{R}\right)}^{p}
> $$
>
> and from (1.5) there exists $C>0$ such that $\mathbf{U}_{R}{ }^{1} \subset \mathbf{U}_{R+C}$. Using a mean-value argument and (1.5) again there exists $t \in(0,1)$ such that
>
> $$
> \left|\partial \mathbf{U}_{R}{ }^{t}\right| \leq C R^{\theta}, \quad\|j\|_{L^{p}\left(\partial \mathbf{U}_{R}{ }^{t}\right)}^{p} \leq 2\|j\|_{L^{p}\left(\mathbf{U}_{R}{ }^{1}\right)}^{p} \leq 2\|j\|_{L^{p}\left(\mathbf{U}_{R+C}\right)}^{p},
> $$
>
> and therefore
>
> $$
> \left|\nu\left(\mathbf{U}_{R}^{t}\right)-\left|\mathbf{U}_{R}^{t}\right|\right| \leq C R^{\theta\left(1-\frac{1}{p}\right)}\|j\|_{L^{p}\left(\mathbf{U}_{R+C}\right)} .
> $$
>
> A similar mean value argument yields the existence of $s \in(-1,0)$ such that
>
> $$
> \left|\nu\left(\mathbf{U}_{R}^{s}\right)-\right| \mathbf{U}_{R}^{s}\left\|\leq C R^{\theta\left(1-\frac{1}{p}\right)}\right\| j \|_{L^{p}\left(\mathbf{U}_{R}\right)} .
> $$
>
> Since $t \mapsto \nu\left(\mathbf{U}_{R}{ }^{t}\right)$ is increasing we deduce, since $\mathbf{U}_{R-C} \subset \mathbf{U}_{R}{ }^{s}$,
>
> $$
> \nu\left(\mathbf{U}_{R}^{s}\right)-\left|\mathbf{U}_{R}^{s}\right| \leq \nu\left(\mathbf{U}_{R}\right)-\left|\mathbf{U}_{R}\right|+\left|\mathbf{U}_{R} \backslash \mathbf{U}_{R-C}\right| \leq \nu\left(\mathbf{U}_{R}^{t}\right)-\left|\mathbf{U}_{R}^{t}\right|+\left|\mathbf{U}_{R+C} \backslash \mathbf{U}_{R-C}\right|,
> $$
>
> which in view of (4.21)-(4.22) and (1.5) proves the bound for $\left|\nu\left(\mathbf{U}_{R}\right)-\left|\mathbf{U}_{R}\right|\right|$. The bound for $\nu\left(\widehat{\mathbf{U}_{R}}\right)-\nu\left(\mathbf{U}_{R}\right)$ follows easily since $\mathbf{U}_{R} \subset \widehat{\mathbf{U}_{R}} \subset \mathbf{U}_{R+C}$. $\square$



**Corollary 4.12**. Assume that $j \in \mathcal{A}_{1}$, that $\left\{\mathbf{U}_{R}\right\}_{R},\left\{\mathbf{V}_{R}\right\}_{R}$ satisfy (1.5) and that $c>0$ is such that $\mathbf{U}_{c R} \subset \mathbf{V}_{R}$ for any $R \geq 1$ (it is easy to show from (1.5) that such a $c$ exists). We assume that either $W_{U}(j)<+\infty$, or $W_{V}(j)<+\infty$.

Then, denoting $g_{\mathbf{U}_{R}}$ the result of applying Proposition 4.9 to $(j, \nu)$ in $\mathbf{U}_{R}$, we have

$$
\lim _{R \rightarrow+\infty} \frac{1}{R^{2}}\left(\int_{\mathbf{U}_{c R}} \chi_{\mathbf{U}_{c R}} d g_{\mathbf{v}_{R}}-W\left(j, \chi_{\mathbf{U}_{c R}}\right)\right)=0
$$

In particular if $\left\{\mathbf{V}_{R}\right\}_{R}=\left\{\mathbf{U}_{R}\right\}_{R}$, we may take $c=1$ to obtain

$$
\lim _{R \rightarrow+\infty} \frac{1}{R^{2}}\left(\int_{\mathbf{U}_{R}} \chi_{\mathbf{U}_{R}} d g_{\mathbf{U}_{R}}-W\left(j, \chi_{\mathbf{U}_{R}}\right)\right)=0
$$

As a consequence, $W_{U}$ does not depend on the particular choice of $\chi_{\mathbf{U}_{R}}$ satisfying (1.3).

**Remark 4.13**. Let $G \subset \mathcal{A}_{1}$ satisfy the hypothesis of Proposition 4.2 and let $\left\{\mathbf{U}_{R}\right\}_{R}=\left\{K_{R}\right\}_{R}$. Then the convergence in (4.24) is uniform with respect to $j \in G$.

> [!proof]- Proof
> Since $W_{U}(j)<+\infty$ and $j \in \mathcal{A}_{1}$, both $W\left(j, \chi_{\mathbf{U}_{R}}\right)$ and $\nu\left(\mathbf{U}_{R}\right)$ are $O\left(R^{2}\right)$ as $R \rightarrow \infty$. Applying Lemma 4.7 in $\mathbf{U}_{R+C}$ we find, choosing some $p \in(1,2)$, that $\int_{\mathbf{U}_{R}}|j|^{p}=O\left(R^{2} \log R\right)$. Then, using Lemma 4.11, we have $\left|\nu\left(\widehat{\mathbf{U}_{R}}\right)-\nu\left(\mathbf{U}_{R}\right)\right|=O\left(R^{\theta_{p}}\right)$ for some exponent $\theta_{p} \in(0,2)$, and thus the same holds for $\left|\nu\left(\mathbf{U}_{R}\right)-\nu\left(\mathbf{U}_{R-C}\right)\right|$. Inserting into (4.12) yields
>
> $$
> \left|\frac{W\left(j, \chi_{\mathbf{U}_{c R}}\right)}{\left|\mathbf{U}_{c R}\right|}-\int_{\mathbf{U}_{c R}} \chi_{\mathbf{U}_{c R}} d g_{\mathbf{V}_{R}}\right| \xrightarrow{R \rightarrow+\infty} 0
> $$
>
> hence (4.23), and (4.24) easily follows. In view of (4.24), proving that the definition of $W_{U}$ is independent of the choice of $\left\{\chi_{\mathbf{U}_{R}}\right\}_{R}$ satisfying (1.3) now reduces to proving the same statement for
>
> $$
> \limsup _{R \rightarrow+\infty} f_{\mathbf{U}_{R}} \chi_{\mathbf{U}_{R}} d g_{\mathbf{U}_{R}} .
> $$
>
> But, since $g_{\mathbf{U}_{R}} \geq-C$ and since $\mathbf{U}_{R-C} \subset\left\{\chi_{\mathbf{U}_{R}}=1\right\}$,
>
> $$
> g_{\mathbf{U}_{R}}\left(\mathbf{U}_{R-C}\right)-C\left|\mathbf{U}_{R} \backslash \mathbf{U}_{R-C}\right| \leq \int_{\mathbf{U}_{R}} \chi \mathbf{U}_{R} d g_{\mathbf{U}_{R}} \leq g_{\mathbf{U}_{R}}\left(\mathbf{U}_{R}\right)+C\left|\mathbf{U}_{R} \backslash \mathbf{U}_{R-C}\right| .
> $$
>
> Dividing by $\left|\mathbf{U}_{R}\right|$ and in view of (1.5) we obtain that
>
> $$
> \limsup _{R \rightarrow+\infty} \int_{\mathbf{U}_{R}} \chi_{\mathbf{U}_{R}} d g_{\mathbf{U}_{R}}=\limsup _{R \rightarrow+\infty} \frac{g_{\mathbf{U}_{R}}\left(\mathbf{U}_{R}\right)}{\left|\mathbf{U}_{R}\right|},
> $$
>
> which is clearly independent of $\chi_{\mathbf{U}_{R}}$ and finite thanks to (4.24). The proof of Remark 4.13 follows from the fact that under the hypothesis of Proposition 4.2 we clearly have bounds $\nu\left(K_{R}\right)<C R^{2}$ and $W\left(j, \chi_{K_{R}}\right)<C R^{2}$ which are uniform with respect to $j \in G$ and thus that the convergence in (4.25) is uniform with respect to $j \in G$ as well, when $\left\{\mathbf{U}_{R}\right\}_{R}=\left\{K_{R}\right\}_{R}$. $\square$



We may now give the proof of Proposition 4.1, in several steps. $W_{U}$ is measurable. First we show that $\mathcal{A}_{1}$ (recall Definition 1.1) is a Borel subset of $X:=$ $L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$. For $R, \varepsilon>0$ we let $A_{R, \varepsilon}$ be the set of $j \in L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ such that first curl $j=\nu-1$ and $\operatorname{div} j=0$, where the restriction of $\nu$ to $B_{2 R}$ is of the form $2 \pi \sum_{i} \delta_{a_{i}}$ with $a_{i} \in B_{R}$ and $\left|a_{i}-a_{j}\right| \geq \varepsilon$ (in particular the sum is finite), and second $\|j\|_{L^{p}\left(B_{2 R}\right)} \leq 1 / \varepsilon$. We also let

$$
A_{R, \varepsilon, C}=\left\{j \in A_{R, \varepsilon} \mid \nu\left(B_{R}\right) \leq C R^{2}\right\} .
$$

Clearly both $A_{R, \varepsilon}$, and $A_{R, \varepsilon, C}$ are closed. Noting that

$$
\mathcal{A}_{1}=\left(\cup_{C>1} \cap_{R>1} \cup_{\varepsilon>0} A_{R, \varepsilon, C}\right),
$$

we find that $\mathcal{A}_{1}$ is a Borel subset of $X$. For $j \in \mathcal{A}_{1}$ we have $W(j)=\limsup _{R} W\left(j, \chi_{\mathbf{U}_{R}}\right) /\left|\mathbf{U}_{R}\right|$, hence proving that $W$ is Borel reduces to proving that

$$
W_{\chi}: j \mapsto \begin{cases}W(j, \chi) & \text { if } j \in \mathcal{A}_{1} \\ +\infty & \text { otherwise }\end{cases}
$$

is Borel for any smooth, positive $\chi$ with compact support.

This follows from Lemma 4.8. Choosing $R>0$ such that $\operatorname{Supp}(\chi) \subset B_{R}$ the lemma implies that $W_{\chi}$ restricted to the closed set $A_{R, \varepsilon}$ is continuous, therefore $\left\{j \in A_{R, \varepsilon} \mid W_{\chi} \leq t\right\}$ is closed for any $t$, and

$$
\left\{j \in \mathcal{A}_{1} \mid W_{\chi}(j) \leq t\right\}=\mathcal{A}_{1} \cap\left(\cap_{R>0} \cup_{\varepsilon>0}\left\{j \in A_{R, \varepsilon} \mid W_{\chi} \leq t\right\}\right)
$$

is Borel. $\square$ $\inf _{\mathcal{A}_{1}} W_{U}$ is finite. The results of Section 3 for example show that $\inf W_{U}<+\infty$. The fact that $\inf W_{U}>-\infty$ is a direct consequence of Corollary 4.12 and the fact that for any $R>0$ we have $g_{\mathbf{U}_{R}} \geq-C$, where $g_{\mathbf{U}_{R}}$ is the result of applying Proposition 4.9 on $\mathbf{U}_{R}$. $\square$

Sub-level sets are compact up to translation, $\min W_{U}$ is achieved. Consider a family $\left\{\mathbf{V}_{R}\right\}_{R}$ satisfying (1.4)-(1.5) and consider a sequence $\left\{\bar{\jmath}_{n}\right\}_{n}$ such that $W_{V}\left(\bar{\jmath}_{n}\right) \leq \alpha$. In particular $\bar{\jmath}_{n} \in \mathcal{A}_{1}$. Let $\bar{\nu}_{n}$ be $\operatorname{curl} \bar{\jmath}_{n}+1$. Then since $\bar{\nu}_{n}\left(B_{R}\right)=O\left(R^{2}\right)$ and from the definition of $W_{V}$ as a lim sup, for any fixed arbitrary $C>0$ and any $\theta>1$ there exists a sequence $R_{n} \rightarrow+\infty$ such that

$$
\liminf _{n \rightarrow+\infty}\left(W_{V}\left(\bar{\jmath}_{n}\right)-\frac{W\left(\bar{\jmath}_{n}, \chi_{V_{R_{n}}}\right)}{\left|V_{R_{n}}\right|}\right) \geq 0, \quad \bar{\nu}_{n}\left(V_{R_{n}+C} \backslash V_{R_{n}-C}\right) \leq R_{n}{ }^{\theta} .
$$

Indeed, given $n$, the second relation is satisfied by arbitrarily large $R$ ’s, using a mean value argument.

Now, letting $V_{n}=V_{R_{n}}$, we apply Proposition 4.9 to $\left(\bar{\jmath}_{n}, \bar{\nu}_{n}\right)$ with $U=V_{n}$ and deduce the existence of a measure $\bar{g}_{n} \geq-C$ satisfying the properties described there. The choice of $\left\{R_{n}\right\}_{n}$ ensures that

$$
\liminf _{n \rightarrow+\infty} W_{V}\left(\bar{\jmath}_{n}\right) \geq \liminf _{n \rightarrow+\infty} \frac{W\left(\bar{\jmath}_{n}, \chi_{V_{n}}\right)}{\left|V_{n}\right|}=\liminf _{n \rightarrow+\infty} \int_{V_{n}} \chi_{V_{n}} d \bar{g}_{n},
$$

using (4.12). Now we apply the abstract scheme described in Theorem 3. Let $X=L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right) \times \mathcal{M}_{0}$, where $\mathcal{M}_{0}$ is the space of Radon measures on $\mathbb{R}^{2}$ bounded below by twice the fixed constant given by item 1 of Proposition 4.9 (this means that we are considering measures $\mu$ such that $\mu+C$ is a positive Radon measure), and the topology is that of convergence in $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ and weak convergence on $\mathcal{M}_{0} . X$ is a Polish space, and on it we have the natural continuous action $\theta_{\lambda}(j, g)=(j(\lambda+\cdot), g(\lambda+\cdot))$. We may check the hypotheses of Section 2 are satisfied. Then we choose a smooth positive $\chi$ with compact support in $B(0,1)$ and integral 1 , we let $V_{n}^{\prime}=V_{R_{n}-C}$ where $C$ is chosen (according to (1.5)) such that

$$
\chi_{V_{n}} \geq \chi * \mathbf{1}_{V_{n}^{\prime}} \text { everywhere } \text { and } \chi_{V_{n}}=\chi * \mathbf{1}_{V_{n}^{\prime}}=1 \text { in } V_{R_{n}-2 C}
$$

and define

$$
\mathbf{f}_{n}(j, g)= \begin{cases}\int \chi(y) d g(y) & \text { if there exists } \lambda \in V_{n}^{\prime} \text { such that }(j, g)=\theta_{\lambda}\left(\bar{\jmath}_{n}, \bar{g}_{n}\right) \\ +\infty & \text { otherwise. }\end{cases}
$$

We also let

$$
\mathbf{F}_{n}(j, g)=\int_{V_{n}^{\prime}} \mathbf{f}_{n}\left(\theta_{\lambda}(j, g)\right) d \lambda= \begin{cases}\frac{1}{\left|V_{n}^{\prime}\right|} \int \chi * \mathbf{1}_{V_{n}^{\prime}} d \bar{g}_{n} & \text { if }(j, g)=\left(\bar{\jmath}_{n}, \bar{g}_{n}\right) \\ +\infty & \text { otherwise. }\end{cases}
$$

Since $\bar{g}_{n} \geq-C$, the property (4.27) implies that

$$
\int \chi_{V_{n}} d \bar{g}_{n} \geq\left|V_{n}^{\prime}\right| \mathbf{F}_{n}\left(\bar{\jmath}_{n}, \bar{g}_{n}\right)-O\left(R_{n}\right)
$$

Then we check the coercivity and $\Gamma$-liminf properties of $\left\{\mathbf{f}_{n}\right\}_{n}$ as in (1.15)-(1.16). The latter is the trivial observation that if $\left(j_{n}, g_{n}\right) \rightarrow(j, g)$ then for any subsequence (not relabeled) such that $\left\{\mathbf{f}_{n}\left(j_{n}, g_{n}\right)\right\}_{n}$ is bounded we have

$$
\lim _{n \rightarrow \infty} \mathbf{f}_{n}\left(j_{n}, g_{n}\right)=\lim _{n \rightarrow+\infty} \int \chi d g_{n}=\mathbf{f}(j, g), \quad \text { where } \quad \mathbf{f}(j, g)=\int \chi d g .
$$

To prove coercivity, assume as in (1.15) that for every $R$

$$
\limsup _{n \rightarrow+\infty} \int_{B_{R}} \mathbf{f}_{n}\left(\theta_{\lambda}\left(j_{n}, g_{n}\right)\right) d \lambda<+\infty .
$$

Then for every $R$, if $n$ is large enough the integrand is finite a.e. hence there exists $\lambda_{n} \in V_{n}^{\prime}$ such that $\left(j_{n}, g_{n}\right)=\theta_{\lambda_{n}}\left(\bar{\jmath}_{n}, \bar{g}_{n}\right)$ and $\lambda+\lambda_{n} \in V_{n}^{\prime}$ for almost every $\lambda \in B_{R}$, i.e. $\lambda_{n}+B_{R} \subset V_{n}^{\prime}$. Then (4.29) reads

$$
\limsup _{n \rightarrow+\infty} \int_{B_{R}} \int \chi\left(x-\lambda_{n}-\lambda\right) d \bar{g}_{n}(x) d \lambda=\int \chi * \mathbf{1}_{\lambda_{n}+B_{R}} d \bar{g}_{n}<+\infty,
$$

which is equivalent to saying that $\left\{g_{n}=\bar{g}_{n}\left(\lambda_{n}+\cdot\right)\right\}_{n}$ is bounded in $L^{1}\left(B_{R}\right)$ for every $R$. This implies that a subsequence converges in $\mathcal{M}_{0}$.

Then, in view of (4.13) this proves that $\left\{\bar{\nu}_{n}\left(\lambda_{n}+\cdot\right)\right\}_{n}$ is locally bounded. Inserting this information into (4.12) we find that $\left\{W\left(\bar{\jmath}_{n}\left(\lambda_{n}+\cdot\right), \chi_{R}\right)\right\}_{n}$ is bounded and then using Lemma 4.7 we deduce that $\left\{\bar{\jmath}_{n}\left(\lambda_{n}+\cdot\right)\right\}_{n}$ is bounded in $L^{p}\left(B_{R}\right)$ for any $R$. Thus going to a further subsequence $\left\{j_{n}=\bar{\jmath}_{n}\left(\lambda_{n}+\cdot\right)\right\}_{n}$ converges to $j$ locally weakly in $L^{p}$. Moreover $\operatorname{div} j_{n}=0$ and by the above $\operatorname{curl} j_{n}$ is locally bounded in the sense of measure, hence weakly compact in $W_{\text {loc }}^{-1, p}$. By elliptic regularity it follows that the convergence of $j_{n}$ to $j$ is strong in $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$. This proves coercivity.

We may now apply Theorem 3. Letting $P_{n}$ be the image of the normalized Lebesgue measure on $B_{n}^{\prime}$ by the map $\lambda \mapsto \theta_{\lambda}\left(\bar{\jmath}_{n}, \bar{g}_{n}\right)$, there is a subsequence such that $P_{n} \rightarrow P$, where $P$ is a probability measure on $X$ and

$$
\liminf _{n \rightarrow+\infty} \mathbf{F}_{n}\left(\bar{\jmath}_{n}, \bar{g}_{n}\right) \geq \int \mathbf{f}_{U}^{*}(j, g) d P(j, g), \quad \text { where } \quad \mathbf{f}_{U}^{*}(j, g)=\lim _{R \rightarrow+\infty} \int_{\mathbf{U}_{R}} \int \chi(x-\lambda) d g(x) d \lambda,
$$

for any family of open sets $\left\{\mathbf{U}_{R}\right\}_{R>0}$ satisfying (1.4). We claim that if $(j, g) \in \operatorname{Supp}(P)$ and $\mathbf{f}_{U}^{*}(j, g) \leq+\infty$, then

$$
j \in \mathcal{A}_{1} \text { and } \mathbf{f}_{U}^{*}(j, g)=W_{U}(j) .
$$

Assuming this, and choosing $(j, g) \in \operatorname{Supp}(P)$ such that $\mathbf{f}_{U}^{*}(j, g) \leq \liminf _{n} \mathbf{F}_{n}\left(\bar{\jmath}_{n}, \bar{g}_{n}\right)$ we obtain, using (4.26) and (4.28),

$$
\liminf _{n} W_{V}\left(\bar{\jmath}_{n}\right) \geq \liminf _{n} \mathbf{F}_{n}\left(\bar{\jmath}_{n}, \bar{g}_{n}\right) \geq W_{U}(j) .
$$

Choosing $V=U$ shows that $\inf _{\mathcal{A}_{1}} W_{U}$ is achieved. Taking for $\bar{\jmath}_{n}$ a minimizing sequence for $W_{V}$, it follows from (4.31) that $\min _{\mathcal{A}_{1}} W_{V} \geq \min _{\mathcal{A}_{1}} W_{U}$, hence the value of $\min _{\mathcal{A}_{1}} W_{U}$ is independent of $U$.

We prove the claim (4.30). Since $\mathbf{f}_{U}^{*}(j, g) \leq+\infty$, we have $g\left(\mathbf{U}_{R}\right)<C\left|\mathbf{U}_{R}\right| \leq C R^{2}$ and thus $\forall R>1$ there exists $N_{R} \in \mathbb{N}$ such that $n \geq N_{R}$ implies $g_{n}\left(\mathbf{U}_{R}\right) \leq C R^{2}$. Using (4.13) this in turn implies that if $n \geq N_{R}$ then $\nu_{n}\left(\mathbf{U}_{R}\right) \leq C R^{2}$ and then, passing to the limit $n \rightarrow \infty$, that $\nu\left(\mathbf{U}_{R}\right) \leq C R^{2}$, so that in particular $j \in \mathcal{A}_{1}$.

Moreover, still if $n>N_{R}$, from $g_{n}\left(\mathbf{U}_{R}\right), \nu_{n}\left(\mathbf{U}_{R}\right) \leq C R^{2}$ and using (4.12) we deduce that $W\left(j_{n}, \chi_{\mathbf{U}_{R}}\right) \leq C R^{2} \log R$ and then, as in the proof of Corollary 4.12, that

$$
\left|W\left(j_{n}, \chi_{\mathbf{U}_{R}}\right)-\int \chi_{\mathbf{U}_{R}} d g_{n}\right| \leq o\left(R^{2}\right),
$$

for some $\theta<2$. Passing to the liminf $n \rightarrow \infty$ we obtain in view of Lemma 4.8 the same relation for $j, g$. Dividing by $\left|\mathbf{U}_{R}\right|$ - which is bounded below by $c R^{2}$ for some $c>0$ - and letting $R \rightarrow+\infty$ we find that $W_{U}(j)=\mathbf{f}_{U}^{*}(j, g)$, which finishes the proof of (4.30). $\square$

Independence w.r.t. the shape. We have just seen that if $U$ and $V$ refer to two families of sets, the infimum of $W_{V}$ and $W_{U}$ are both achieved and are equal. There remains to show that minimizers are also the same.

Consider $j_{V}$ a minimizer of $W_{V}$. By Corollary 4.12 we have for any $\left\{\mathbf{U}_{R}\right\}_{R}$ satisfying (1.5),

$$
\lim _{R \rightarrow \infty} \frac{W\left(j_{V}, \chi_{\mathbf{U}_{R}}\right)}{\left|\mathbf{U}_{R}\right|}-\int_{\mathbf{U}_{R}} \chi_{\mathbf{U}_{R}} d g_{\mathbf{U}_{R}}=0
$$

where $g_{\mathbf{U}_{R}}$ is the result of applying Proposition 4.9 in $\mathbf{U}_{R}$. We deduce that

$$
\begin{aligned}
W_{U}\left(j_{V}\right)=\limsup _{R \rightarrow \infty} \int_{\mathbf{U}_{R}} \chi_{\mathbf{U}_{R}} d g_{\mathbf{U}_{R}} & =\limsup _{R \rightarrow \infty} \int \mathbf{f}(j, g) d P_{\mathbf{U}_{R}}(j, g) \geq \\
& \liminf _{R \rightarrow \infty} \int \mathbf{f}(j, g) d P_{\mathbf{U}_{R}}(j, g) \geq \int \mathbf{f}(j, g) d P_{U}(j, g),
\end{aligned}
$$

where $\mathbf{f}(j, g)=\int \chi d g, \chi_{\mathbf{U}_{R}}=\mathbf{1}_{\mathbf{U}_{R-C}} * \chi$, and where $P_{\mathbf{U}_{R}}$ is the image of the normalized Lebesgue measure on $\mathbf{U}_{R-C}$ by $\lambda \mapsto \theta_{\lambda}\left(j_{V}, g_{\mathbf{U}_{R}}\right)$. Moreover we have chosen a subsequence $\{R\}$ such that $\left\{P_{\mathbf{U}_{R}}\right\}_{R}$ converges to a probability measure $P_{U}$.

Since $P_{U}$ is $\theta$-invariant and using the ergodic theorem and (4.30) we get

$$
\int \mathbf{f}(j, g) d P_{U}(j, g)=\int \mathbf{f}_{U}^{*}(j, g) d P_{U}(j, g)=\int W_{U}(j) d P_{U}(j, g) \geq \min _{\mathcal{A}_{1}} W
$$

where $W$ can be defined using any family of sets satisfying (1.4), (1.5), not necessarily the family $U$. Together with (4.33) we get

$$
W_{U}\left(j_{V}\right)=\limsup _{R \rightarrow \infty} \int \mathbf{f}(j, g) d P_{\mathbf{U}_{R}}(j, g) \geq \int \mathbf{f}(j, g) d P_{U}(j, g)=\int W_{U}(j) d P_{U}(j, g)
$$

and this is bounded below by $\min _{\mathcal{A}_{1}} W$. From the minimality of $j_{V}$ and since $\min W_{U}=$ min $W_{V}$, applying (4.34) to $\left\{\mathbf{U}_{R}\right\}_{R}=\left\{\mathbf{V}_{R}\right\}_{R}$ implies that there is equality everywhere and therefore

$$
\text { (i) } \limsup _{R} \int \mathbf{f} d P_{\mathbf{V}_{R}}=\int \mathbf{f} d P_{V} \text {, (ii) } P_{V} \text {-almost every } j \text { minimizes } W \text {. }
$$

Since $\mathbf{f}$ is continuous and bounded below on the support of $P_{\mathbf{V}_{R}}$ independently of $R$,

$$
\limsup _{R} \int \mathbf{f} d P_{\mathbf{v}_{R}}=\int \mathbf{f} d P_{V} \Longleftrightarrow \sup _{R} \int_{\{\mathbf{f}>M\}} \mathbf{f} d P_{\mathbf{v}_{R}} \xrightarrow{M \rightarrow+\infty} 0
$$

Now choose $c>0$ such that $\mathbf{U}_{c R} \subset \mathbf{V}_{R-C}$ for every $R \geq 1$ and let $P_{\mathbf{V}_{R}}^{\prime}$ be the image of the normalized Lebesgue measure on $\mathbf{U}_{c R}$ by $\lambda \mapsto \theta_{\lambda}\left(j_{V}, g_{\mathbf{V}_{R}}\right)$. Then

$$
P_{\mathbf{v}_{R}} \geq \frac{\left|\mathbf{U}_{c R}\right|}{\left|\mathbf{V}_{R-C}\right|} P_{\mathbf{V}_{R}}^{\prime} \geq \delta P_{\mathbf{V}_{R}}^{\prime},
$$

for some $\delta>0$ independent of $R$ (this follows from (1.5)). It follows that

$$
\sup _{R} \int_{\{\mathbf{f}>M\}} \mathbf{f} d P_{\mathbf{V}_{R}}^{\prime} \xrightarrow{M \rightarrow+\infty} 0
$$

and then that, choosing a subsequence $\{R\}$ such that $P_{\mathbf{V}_{R}}^{\prime} \rightarrow P_{V}^{\prime}$, that $\limsup _{R} \int \mathbf{f} d P_{\mathbf{V}_{R}}^{\prime}=$ $\int \mathbf{f} d P_{V}^{\prime}$ (cf. \[Bi, Du\]).

Now we claim that the support of $P_{V}^{\prime}$ is included in the support of $P_{V}$. Indeed if $\varphi \geq 0$ is continuous with compact support in (Supp $P_{V}$ ) ${ }^{c}$, then $\int \varphi d P_{\mathbf{V}_{R}} \rightarrow \int \varphi d P_{V}=0$ hence from (4.35)

$$
\delta \int \varphi d P_{\mathbf{V}_{R}}^{\prime} \xrightarrow{R \rightarrow \infty} 0
$$

and thus $\int \varphi d P_{V}^{\prime}=\lim _{R} \int \varphi d P_{\mathbf{V}_{R}}^{\prime}=0$. It follows that $P_{V}^{\prime}$-almost every $j$ minimizes $W_{U}$ and that

$$
\int \mathbf{f} d P_{\mathbf{V}_{R}}^{\prime} \xrightarrow{R \rightarrow \infty} \min W_{U} .
$$

But $\int \mathbf{f} d P_{\mathbf{V}_{R}}^{\prime}=f_{\mathbf{U}_{c R}} \chi \mathbf{U}_{c R} d g_{\mathbf{V}_{R}}$ by definition of f and $P_{\mathbf{V}_{R}}^{\prime}$ and using Corollary 4.12, we have that $f_{\mathbf{U}_{c R}} \chi_{\mathbf{U}_{c R}} d\left(g_{\mathbf{V}_{R}}-g_{\mathbf{U}_{c R}}\right)$ tends to 0 as $R \rightarrow+\infty$. Therefore $\int \mathbf{f} d\left(P_{\mathbf{V}_{R}}^{\prime}-P_{\mathbf{U}_{c R}}\right)$ tends to 0 as well, which together with (4.36) and (4.34) yields

$$
W_{U}\left(j_{V}\right)=\limsup _{R \rightarrow+\infty} \int \mathbf{f} d P_{\mathbf{U}_{c R}}=\min _{\mathcal{A}_{1}} W_{U} .
$$

It follows that $j_{V}$ minimizes $W_{U}$. $\square$

### 4.3 Proof of Proposition 4.2 and Corollaries 4.4, 4.5

The first lemma (whose proof is postponed to the end of the subsection) serves to extract a good boundary. We denote by $W_{K}$ the renormalized energy relative to the family $\left\{K_{R}=\right.$ $\left.[-R, R]^{2}\right\}_{R}$.

**Lemma 4.14**. Let $G$ satisfy the assumptions of Proposition 4.2. Then for any $\gamma \in(0,1)$, any $R$ large enough depending on $\gamma$, and any $p \in[1,2$ ) there exists, for any $j \in G$, some $t \in\left[R-2 R^{\gamma}, R-R^{\gamma}\right]$ such that

$$
\int_{\partial K_{t}}|j|^{p} \leq C_{p} R^{2-\gamma}
$$

$$
\lim _{R \rightarrow \infty} \frac{W\left(j, \mathbf{1}_{K_{t}}\right)}{\left|K_{t}\right|}=W_{K}(j), \quad\left|\nu\left(K_{t}\right)-\left|K_{t}\right|\right| \leq C R^{2-\gamma},
$$

where $C, C_{p}$ do not depend on $j \in G$, and where the convergence in (4.38) is uniform with respect to $j \in G$.

The next steps consist in modifying $j$ in $K_{R} \backslash K_{t}$ so that $j \cdot \tau=0$ on $\partial K_{R}$, and so that the ensuing modification of $W\left(j, \mathbf{1}_{K_{R}}\right)$ is negligible compared to $R^{2}$ as $R \rightarrow+\infty$. This relies on the following two lemmas.

**Lemma 4.15**. Let $\mathcal{R}$ be a rectangle with sidelengths in $\left[\frac{L}{2}, \frac{3 L}{2}\right]$. Let $p \in(1,2)$. Let $g \in L^{p}(\partial \mathcal{R})$ be a function which is 0 except on one side of the rectangle $\mathcal{R}$. Let $m$ be a constant such that $(m-1)|\mathcal{R}|=-\int_{\partial \mathcal{R}} g$. Then the mean zero solution to

$$
\begin{cases}-\Delta u=m-1 & \text { in } \mathcal{R} \\ \frac{\partial u}{\partial \nu}=g & \text { on } \partial \mathcal{R}\end{cases}
$$

satisfies for every $q \in[1,2 p]$

$$
\int_{\mathcal{R}}|\nabla u|^{q} \leq C_{p, q} L^{2-\frac{q}{p}}\|g\|_{L^{p}(\partial \mathcal{R})}^{q} .
$$

> [!proof]- Proof
> We write the solution $u$ of (4.39) as $u=u_{1}+u_{2}$ where
>
> $$
> \begin{cases}-\Delta u_{1}=m-1 & \text { in } \mathcal{R} \\ \frac{\partial u_{1}}{\partial \nu}=\bar{g} & \text { on } \partial \mathcal{R}\end{cases}
> $$
>
> where $\bar{g}$ is equal to the average of $g$ on the side where $g$ is supported and is 0 on the other sides; and
>
> $$
> \begin{cases}-\Delta u_{2}=0 & \text { in } \mathcal{R} \\ \frac{\partial u_{2}}{\partial \nu}=g-\bar{g} & \text { on } \partial \mathcal{R} .\end{cases}
> $$
>
> Assume that $\mathcal{R}=\left[0, \ell_{1}\right] \times\left[0, \ell_{2}\right]$, with $\ell_{i} \in\left[\frac{L}{2}, \frac{3 L}{2}\right]$, and that $\bar{g}$ is supported on the side $x_{2}=0$. Then, up a constant, the solution of (4.41) is $u_{1}\left(x_{1}, x_{2}\right)=\frac{m-1}{2}\left(x_{2}-\ell_{2}\right)^{2}$. Therefore
>
> $$
> \int_{\mathcal{R}}\left|\nabla u_{1}\right|^{q}=(m-1)^{q} \ell_{1} \int_{0}^{\ell_{2}}\left(x_{2}-\ell_{2}\right)^{q} d x_{2}=(m-1)^{q} \ell_{1} \frac{\ell_{2}^{q+1}}{q+1} \leq C(m-1)^{q} L^{2+q}
> $$
>
> Then, $m-1=-\frac{1}{\ell_{1} \ell_{2}} \int_{\partial \mathcal{R}} g$ and using Hölder’s inequality $|m-1| \leq C L^{-2}\|g\|_{L^{p}(\partial \mathcal{R})} L^{1-\frac{1}{p}}$. Inserting above we are led to
>
> $$
> \int_{\mathcal{R}}\left|\nabla u_{1}\right|^{q} \leq C_{p, q} L^{2-\frac{q}{p}}\|g\|_{L^{p}(\partial \mathcal{R})}^{q} .
> $$
>
> For $u_{2}$, note that the conjugate harmonic function $u_{2}^{*}$ has trace $\varphi$ which satisfies $\partial_{\tau} \varphi=$ $g-\bar{g}$, hence $\|\nabla \varphi\|_{L^{p}(\partial \mathcal{R})} \leq\|g-\bar{g}\|_{L^{p}(\partial \mathcal{R})}$. Then from the Sobolev imbedding $W^{1, p}(\partial \mathcal{R}) \hookrightarrow$ $W^{1-\frac{1}{2 p}, 2 p}(\partial \mathcal{R})$, which is the trace space of $W^{1,2 p}(\mathcal{R})$, and elliptic regularity it follows that
>
> $$
> \left\|\nabla u_{2}\right\|_{L^{2 p}(\mathcal{R})}=\left\|\nabla u_{2}^{*}\right\|_{L^{2 p}(\mathcal{R})} \leq C_{\mathcal{R}}\|g-\bar{g}\|_{L^{p}(\partial \mathcal{R})},
> $$
>
> and it is easy to check that the constant $C_{\mathcal{R}}$ may be chosen to depend only on $p, L$ and not on $\ell_{i}$, as long as $\ell_{i} \in\left[\frac{L}{2}, \frac{3 L}{2}\right]$. Scaling arguments then show that for some $C_{p, q}$ independent of $L$ we have
>
> $$
> \int_{\mathcal{R}}\left|\nabla u_{2}\right|^{q} \leq C_{p, q} L^{2-\frac{q}{p}}\|g\|_{L^{p}(\partial \mathcal{R})}^{q}
> $$
>
> Combining (4.42) and (4.43), we obtain the result (4.40). $\square$



**Lemma 4.16**. Let $\mathcal{R}$ be a rectangle of barycenter 0, and sidelengths $\in \sqrt{2 \pi}\left[\frac{1}{2}, \frac{3}{2}\right]$, and let $m$ be a constant such that $m|\mathcal{R}|=2 \pi$. Then the solution to

$$
\begin{cases}-\Delta f=2 \pi \delta_{0}-m & \text { in } \mathcal{R} \\ \frac{\partial f}{\partial \nu}=0 & \text { on } \partial \mathcal{R}\end{cases}
$$

satisfies

$$
\left.\lim _{\eta \rightarrow 0}\left|\int_{\mathcal{R} \backslash B(0, \eta)}\right| \nabla f\right|^{2}+2 \pi \log \eta \mid \leq C
$$

where $C$ is universal, and for every $1 \leq q<2$

$$
\int_{\mathcal{R}}|\nabla f|^{q} \leq C_{q},
$$

where $C_{q}$ depends only on $q$.

> [!proof]- Proof
> This is a standard computation, of the type of \[BBH\], Chap. 1, observing that $f=$ $-\log |x|+S(x)$ where $S$ is a $C^{1}$ function. $\square$



### 4.3.1 Proof of Proposition 4.2

Let $j \in G$. Apply Lemma 4.14 with $p \in\left(\frac{3}{2}, 2\right)$ and $\gamma=\frac{3}{4}$. For any $R$ large enough it provides us with a square $K_{t}$, where $t$ depends on $j \in G$ but satisfies

$$
R^{\frac{3}{4}} \leq R-t \leq 2 R^{\frac{3}{4}} .
$$

We wish to extend $j$ in $K_{R} \backslash K_{t}$, keeping $j$ and $\Lambda$ unchanged in $K_{R} \backslash K_{t}$, to obtain a $j_{R}$ satisfying $j_{R} \cdot \tau=0$ on $\partial K_{R}$ and $\operatorname{curl} j_{R}=2 \pi \sum_{p \in \Lambda_{R}} \delta_{p}-1$ - while the extension’s contribution to the renormalized energy remains negligible compared to $R^{2}$, uniformly with respect to $j \in G$.

Below, the notations $o(\cdot), \sim$ and $O(\cdot)$ are understood with respect to $R \rightarrow+\infty$, and uniform with respect to $j \in G$.

We divide each side of $K_{t}$ into $[\sqrt{R}]$ intervals, so that there are a total of $4[\sqrt{R}]$ intervals, which we label $\left\{I_{i}\right\}_{i}$, of length $\frac{2 t}{[\sqrt{R}]}$, which is equivalent to $2 \sqrt{R}$ as $R \rightarrow+\infty$, uniformly with respect to $t$ satisfying (4.46). For each $i$ we consider the square $K_{i} \subset K_{R} \backslash K_{t}$ with one side equal to $I_{i}$. By perturbing the length of the other side of an amount which is $O(1 / \sqrt{R})$ as $R \rightarrow \infty$ we may obtain a rectangle $\mathcal{R}_{i}$ whose aspect ratio tends to 1 . and such that

$$
\left|\mathcal{R}_{i}\right|-\int_{I_{i}} j \cdot \tau \in 2 \pi \mathbb{N} .
$$

We let $g_{i}$ denote the restriction of $j \cdot \tau$ to $I_{i}$ (and extend it by 0 on the rest of $\partial \mathcal{R}_{i}$ ), and let $m_{i}=1-\frac{\int_{\partial \mathcal{R}_{i}} g_{i}}{\left|\mathcal{R}_{i}\right|}$. Using Hölder’s inequality, we have

$$
\left|m_{i}-1\right| \leq \frac{C}{\left|\mathcal{R}_{i}\right|}\left(\int_{I_{i}}|j \cdot \tau|^{p}\right)^{\frac{1}{p}} R^{\frac{1}{2}\left(1-\frac{1}{p}\right)} \leq C R^{\frac{1}{2}\left(-1-\frac{1}{p}\right)}\left(\int_{\partial K_{t}}|j|^{p}\right)^{\frac{1}{p}} .
$$

In view of (4.37), we deduce

$$
\left|m_{i}-1\right|=O\left(R^{-\frac{1}{2}-\frac{1}{2 p}+\frac{2}{p}-\frac{\gamma}{p}}\right)=o(1),
$$

since $\gamma=\frac{3}{4}$ and $p>\frac{3}{2}$. By (4.47) and by choice of $m_{i}$ we also have $m_{i}\left|\mathcal{R}_{i}\right| \in 2 \pi \mathbb{N}$. We may thus tile $\mathcal{R}_{i}$ by an integer number of rectangles $\mathcal{R}_{i k}$, whose sidelengths are in $\sqrt{2 \pi}\left[\frac{1}{2}, \frac{3}{2}\right]$ and such that for each $i, k$, we have $m_{i}\left|\mathcal{R}_{i k}\right|=2 \pi$. Since $m_{i} \sim 1$, the number of rectangles inside each $\mathcal{R}_{i}$ is equivalent to $\left|\mathcal{R}_{i}\right| / 2 \pi \sim R / 2 \pi$ as $R \rightarrow+\infty$.

On each of these rectangles, we may apply Lemma 4.16, which yields a function $f_{i k}$ satisfying (4.44)-(4.45). We then define the vector field $j_{1}$ in $\cup_{i} \mathcal{R}_{i}$ by $j_{1}=-\nabla f_{i k}$ in each $\mathcal{R}_{i k}$. We can check that $j_{1}$ satisfies

$$
\begin{cases}\operatorname{curl} j_{1}=2 \pi \sum_{p \in \Gamma} \delta_{p}-\sum_{i} m_{i} \mathbf{1}_{\mathcal{R}_{i}} & \text { in } \cup_{i} \mathcal{R}_{i} \\ j_{1} \cdot \tau=0 & \text { on } \partial\left(\cup_{i} \mathcal{R}_{i}\right)\end{cases}
$$

where $\Gamma$ is the union over $i, k$, of the centers of the rectangles $\mathcal{R}_{i k}$. Indeed since $\frac{\partial f_{i j}}{\partial \nu}=0$ no curl is created at the interfaces between the $\mathcal{R}_{i k}$ ’s, and no curl is created either at the interfaces between the $\mathcal{R}_{i}$ ’s.

Moreover, by (4.44)-(4.45), since the number of $\mathcal{R}_{i k}$ for each $i$ is of order $\left|\mathcal{R}_{i}\right|$, and since the number of $\mathcal{R}_{i}$ ’s is $O(\sqrt{R}), j_{1}$ satisfies

$$
\left.\lim _{\eta \rightarrow 0}\left|\int_{\cup_{i} \mathcal{R}_{i} \backslash \cup B(p, \eta)}\right| j_{1}\right|^{2}+\pi \# \Gamma \log \eta \left\lvert\, \leq C R^{\frac{3}{2}}\right.
$$

and for $q<2$

$$
\int_{\cup_{i} \mathcal{R}_{i}}\left|j_{1}\right|^{q} \leq C_{q} R^{\frac{3}{2}} .
$$

Since $\left(m_{i}-1\right)\left|\mathcal{R}_{i}\right|=-\int_{\partial \mathcal{R}_{i}} g_{i}$, we may also apply Lemma 4.15 in each $\mathcal{R}_{i}$ with $g=g_{i}$ for boundary data. It yields a function $u_{i}$ satisfying (4.40). We then define the vector field $j_{2}$ as $-\nabla^{\perp} u_{i}$ in each $\mathcal{R}_{i}$. It satisfies

$$
\begin{cases}\operatorname{curl} j_{2}=\sum_{i} m_{i} \mathbf{1}_{\mathcal{R}_{i}}-1 & \text { in } \cup_{i} \mathcal{R}_{i} \\ j_{2} \cdot \tau=g & \text { on } \partial \cup_{i} \mathcal{R}_{i}\end{cases}
$$

where $g=j \cdot \tau$ on $\partial K_{t}$ and 0 on the rest of $\partial\left(\cup_{i} \mathcal{R}_{i}\right)$. Indeed, $g_{i}$ is only supported on the $I_{i}$ i.e. on the sides of the $\mathcal{R}_{i}$ which are in $\partial K_{t}$, so $j_{2} \cdot \tau=0$ on all the boundaries of the $\mathcal{R}_{i}$ which intersect, therefore again no curl is created there. For every $1 \leq q \leq 2 p$ we have, since $\left|I_{i}\right| \sim \sqrt{R}$,

$$
\int_{\mathcal{R}_{i}}\left|j_{2}\right|^{q} \leq C_{p, q} R^{1-\frac{q}{2 p}}\left\|g_{i}\right\|_{L^{p}\left(\partial \mathcal{R}_{i}\right)}^{q} .
$$

Adding these relations, we obtain

$$
\int_{\cup_{i} \mathcal{R}_{i}}\left|j_{2}\right|^{q} \leq C_{p, q} R^{1-\frac{q}{2 p}} \sum_{i}\left(\int_{\partial \mathcal{R}_{i}}\left|g_{i}\right|^{p}\right)^{\frac{q}{p}} .
$$

But when $q / p>1$ we have $\sum_{i} x_{i}^{q / p} \leq\left(\sum_{i} \max \left(1, x_{i}\right)\right)^{q / p}$ and number of $\mathcal{R}_{i}$ ’s is $O(\sqrt{R})$ hence,

$$
\int_{\cup_{i} \mathcal{R}_{i}}\left|j_{2}\right|^{q} \leq C_{p, q} R^{1-\frac{q}{2 p}}\left(\int_{\partial K_{t}}|g|^{p}+\sqrt{R}\right)^{\frac{q}{p}} .
$$

Using (4.37), we deduce, for all $1 \leq q \leq 2 p$

$$
\int_{\cup_{i} \mathcal{R}_{i}}\left|j_{2}\right|^{q} \leq C_{p, q} R^{1-\frac{q}{2 p}+\frac{q}{p}\left(2-\frac{3}{4}\right)} \leq C_{p, q} R^{1+\frac{3 q}{4 p}} .
$$

From now on we choose $p \in\left(\frac{3}{2}, 2\right)$ and we have for every $q<\frac{4 p}{3}$,

$$
\int_{\cup_{i} \mathcal{R}_{i}}\left|j_{2}\right|^{q} \leq C_{q} R^{\sigma}, \quad \text { for some } \sigma<2 .
$$

We can now define $j_{R}$ more precisely. In $\cup_{i} \mathcal{R}_{i}$ we let $j_{R}=j_{1}+j_{2}$ and $\nu_{R}=2 \pi \sum_{p \in \Gamma} \delta_{p}$. By summing (4.48) and (4.51) we have

$$
\begin{cases}\operatorname{curl} j_{R}=2 \pi \sum_{p \in \Gamma} \delta_{p}-1 & \text { in } \cup_{i} \mathcal{R}_{i} \\ j_{R} \cdot \tau=g & \text { on } \partial\left(\cup_{i} \mathcal{R}_{i}\right),\end{cases}
$$

where $g=j \cdot \tau$ on $\partial\left(\cup_{i} \mathcal{R}_{i}\right) \cap \partial K_{t}$ and $g=0$ elsewhere. Also,

$$
\int_{\cup_{i} \mathcal{R}_{i} \backslash \cup B(p, \eta)}\left|j_{R}\right|^{2}=\int_{\cup_{i} \mathcal{R}_{i} \backslash \cup B(p, \eta)}\left|j_{1}\right|^{2}+\left|j_{2}\right|^{2}+2 j_{1} \cdot j_{2} .
$$

We have

$$
\left|\int_{\cup_{i} \mathcal{R}_{i} \backslash \cup B(p, \eta)} j_{1} \cdot j_{2}\right| \leq\left(\int_{\cup_{i} \mathcal{R}_{i}}\left|j_{1}\right|^{q^{\prime}}\right)^{1 / q^{\prime}}\left(\int_{\cup_{i} \mathcal{R}_{i}}\left|j_{2}\right|^{q}\right)^{1 / q}
$$

where $q>2$ and $\frac{1}{q^{\prime}}=1-\frac{1}{q}$. Using (4.50) and (4.53) where we can choose $q>2$ since $p>\frac{3}{2}$, we find

$$
\left|\int_{\cup_{i} \mathcal{R}_{i} \backslash \cup B(p, \eta)} j_{1} \cdot j_{2}\right| \leq C R^{\frac{3}{2 q^{\prime}}+\frac{\sigma}{q}}=o\left(R^{2}\right),
$$

since $\sigma<2$ and $\frac{1}{q^{\prime}}+\frac{1}{q}=1$. Inserting into (4.54) and combining with (4.49) and (4.52) we obtain

$$
\left.\lim _{\eta \rightarrow 0}\left|\int_{\cup_{i} \mathcal{R}_{i} \backslash \cup B(p, \eta)}\right| j_{R}\right|^{2}+\pi \# \Gamma \log \eta \left\lvert\,=O\left(R^{\frac{3}{2}}\right)+o\left(R^{2}\right)=o\left(R^{2}\right) .\right.
$$

There remains to define $j_{R}$ in $A:=K_{R} \backslash\left(K_{t} \cup_{i} \mathcal{R}_{i}\right)$. First we note that $|A| \in 2 \pi \mathbb{N}$. Indeed, from $\operatorname{curl} j=\nu-1$ and (4.47), we have

$$
2 \pi \#\left(\Lambda \cap K_{t}\right)-\left|K_{t}\right|=\int_{\partial K_{t}} j \cdot \tau=\sum_{i}\left|\mathcal{R}_{i}\right|(\bmod 2 \pi),
$$

thus $|A|=\left|K_{R}\right|-\sum_{i}\left|\mathcal{R}_{i}\right|-\left|K_{t}\right|$ is in $2 \pi \mathbb{N}$ if $\left|K_{R}\right| \in 2 \pi \mathbb{N}$. The set $A$ can be described as follows: It is the union of four squares of sidelength $R-t$ positioned at the corners of $K_{R}$, and a union $\cup_{i} \mathcal{R}_{i}^{\prime}$, where $\mathcal{R}_{i}^{\prime}$ is a rectangle having a side of length $\left|I_{i}\right|$ in common with $\mathcal{R}_{i}$, and such that their union is isometric to $I_{i} \times[0, R-t]$. Since both dimensions of these rectangles as well as those of the four squares tend to $+\infty$ as $R \rightarrow+\infty$, and since $|A| \in 2 \pi \mathbb{N}$, it is possible to tile $A$ by rectangles of area $2 \pi$ and aspect ratio close to 1 . Applying Lemma 4.16 in each of them yields a current $j_{A}$ which satisfies $\operatorname{curl} j_{A}=2 \pi \sum_{p \in \Gamma^{\prime}} \delta_{p}-1$ in $A$ and $j_{A} \cdot \tau=0$ on $\partial A$ - where $\Gamma^{\prime}$ is the set of centers of the rectangles tiling $A$.

The cardinal of $\Gamma^{\prime}$ is $|A| / 2 \pi$, which is $O\left(R^{1+\frac{3}{4}}\right)$, and therefore from (4.44) we deduce

$$
\left.\lim _{\eta \rightarrow 0}\left|\int_{K_{R} \backslash\left(K_{t} \cup_{i} \mathcal{R}_{i}\right)}\right| j_{A}\right|^{2}+\pi \# \Gamma^{\prime} \log \eta \left\lvert\,=O\left(R^{\frac{7}{4}}\right)\right.,
$$

and from (4.45), for all $1 \leq q<2$,

$$
\int_{K_{R} \backslash\left(K_{t} \cup_{i} \mathcal{R}_{i}\right)}\left|j_{A}\right|^{q} \leq C_{q} R^{\frac{7}{4}} .
$$

Letting $j_{R}=j_{A}$ in $A$ and

$$
\Lambda_{R}=\left(\Lambda \cap K_{t}\right) \cup \Gamma \cup \Gamma^{\prime}, \quad \nu_{R}=2 \pi \sum_{p \in \Lambda_{R}} \delta_{p}
$$

we have $j=j_{R}$ in $K_{t}, \nu_{R}=\nu$ in $K_{t}, \operatorname{curl} j_{R}=\nu_{R}-1$ in $K_{R}, j_{R} \cdot \tau=0$ on $\partial K_{R}$, and combining (4.55), (4.54) and (4.38) we get

$$
\frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|}=W_{K}(j)+o(1) \quad \text { as } R \rightarrow+\infty,
$$

where the $o(1)$ is uniform with respect to $j \in G$. This completes the proof of Proposition 4.2. We also note that from (4.50), (4.53) and (4.56), for every $1 \leq q<2$, we have

$$
\int_{K_{R} \backslash K_{t}}\left|j_{R}\right|^{q} \leq R^{\sigma} \quad \text { for some } \sigma<2 .
$$

### 4.3.2 Proof of Lemma 4.14

Let $G$ satisfy the assumptions of Proposition 4.2, and $R>2$ with $\left|K_{R}\right| \in 2 \pi \mathbb{N}, 0<\gamma<1$ be given. Assume $j \in G$. In this proofs the constants and limits as $R \rightarrow+\infty$ are understood to be uniform with respect to $j \in G$.

Step 1: Denote by $g_{R}$ the result of applying Proposition 4.9 in $K_{R}$ to $(j, \nu)$. We apply (4.12) to functions of the form $\chi(x)=\rho\left(\|x\|_{\infty}\right)$, i.e. whose level sets are squares, with the additional assumption that $\rho^{\prime}(t)=0$ outside $[R-2, R-1]$ and $\rho=0$ on $[R-1,+\infty]$. Since for any Radon measure $\mu$ on $K_{R}$ we have

$$
\int \chi d \mu=-\int_{0}^{R-1} \rho^{\prime}(t) \mu\left(K_{t}\right) d t
$$

we deduce that

$$
\int_{R-2}^{R-1}\left(W\left(j, \mathbf{1}_{K_{t}}\right)-g_{R}\left(K_{t}\right)\right) \rho^{\prime}(t) d t=-W(j, \chi)+\int \chi d g_{R} \leq C n(\log n+1)\left\|\rho^{\prime}\right\|_{\infty}
$$

where the last inequality is (4.12), and $n=\#\{p \in \Lambda, B(p, C) \cap \operatorname{Supp} \nabla \chi \neq \varnothing\}$, so that $2 \pi n \leq \nu\left(K_{R+C}\right)-\nu\left(K_{R-C}\right)$. Here $C$ denotes a universal constant, hence independant of $j \in G$. We deduce by duality that for some universal $C>0$ we have

$$
\int_{R-2}^{R-1}\left|W\left(j, \mathbf{1}_{K_{t}}\right)-g_{R}\left(K_{t}\right)\right| d t \leq C n(\log n+1)
$$

On the other hand, Lemma 4.7 yields that for any $p \in[1,2)$ and $R>0$,

$$
\|j\|_{L^{p}\left(K_{R}\right)} \leq C R^{2 / p} \log ^{1 / 2} R,
$$

where $C$ depends only on $p$ and on the constants in (4.3) and (4.4). Arguing as in the proof of Lemma 4.11 this implies that

$$
n \leq \frac{1}{2 \pi}\left|\nu\left(K_{R+C}\right)-\nu\left(K_{R}\right)\right| \leq C R^{\theta\left(1-\frac{1}{p}\right)}\|j\|_{L^{p}\left(K_{R+2 C}\right)} \leq C R^{\theta\left(1-\frac{1}{p}\right)+\frac{2}{p}} \log ^{\frac{1}{2}} R \leq C R^{\beta}
$$

for some $\beta<2$, where we have chosen $p<2$ close enough to 2 and used $\theta<2$ in (1.5). It then follows from (4.60), (4.61) that

$$
\frac{1}{R^{2}} \int_{R-2}^{R-1}\left|W\left(j, \mathbf{1}_{K_{t}}\right)-g_{R}\left(K_{t}\right)\right| d t \leq C R^{\beta-2} \log R
$$

Now denote by $\left\{\chi_{R}\right\}_{R}$ a family of functions satisfying (1.3) relative to the family $\left\{K_{R}\right\}_{R}$. We also assume $\chi_{R} \leq 1$. Since $g_{R} \geq-C$ and since $\chi_{R}=1$ on $K_{R-1}$ we have for any $t \in[R-2, R-1]$ the inequalities

$$
\int \chi_{R-2} d g_{R}-C\left|K_{R-1} \backslash K_{R-3}\right| \leq g_{R}\left(K_{t}\right) \leq \int \chi_{R} d g_{R}+C\left|K_{R} \backslash K_{R-2}\right| \leq \int \chi_{R} d g_{R}+C R .
$$

and thus

$$
\int \chi_{R-2} d g_{R}-C R \leq g_{R}\left(K_{t}\right) \leq \int \chi_{R} d g_{R}+C R .
$$

Step 2: For any integer $k \geq 1$ let $\xi_{k}=\chi_{k+1}-\chi_{k}$, and let $\xi_{0}=\chi_{1}$. Then $\xi_{k} \geq 0$, since $\chi_{k+1}=1$ on $K_{k}$ and since $\chi_{k} \leq 1$ and is supported in $K_{k}$. Moreover $\xi_{k}$ is supported in $\mathcal{C}_{k}:=K_{k+1} \backslash K_{k-1}$. Since (4.3) holds, the number of integers $k$ in $\left[R-2 R^{\gamma}+1, R-R^{\gamma}\right]$ such that $\nu\left(K_{k+2} \backslash K_{k-2}\right) \leq C R^{2-\gamma}$ is greater than $R^{\gamma} / 2$ if $C$ is chosen large enough. Similarly,

$$
\sum_{k=\left[R-2 R^{\gamma}\right]}^{\left[R-R^{\gamma}\right]} \int \xi_{k} d g_{R}=\int\left(\chi_{\left[R-R^{\gamma}\right]+1}-\chi_{\left[R-2 R^{\gamma}\right]}\right) d g_{R} \leq C R^{2}
$$

where we use Corollary 4.12, Remark 4.13 and (4.4). Since $g_{R} \geq-C$ we have $\int \xi_{k} d g_{R} \geq-C R$ and therefore the number of integer $k$ ’s between $\left[R-2 R^{\gamma}\right]+1$ and $\left[R-R^{\gamma}\right]$ such that $\int \xi_{k} d g_{R} \leq C R^{2-\gamma}$ is larger than $R^{\gamma} / 2$ if $C$ and $R$ are chosen large enough, and thus such a $k$ satisfying

$$
\nu\left(K_{k+2} \backslash K_{k-2}\right) \leq C R^{2-\gamma}, \quad \int \xi_{k} d g_{R} \leq C R^{2-\gamma}
$$

for some $C$ uniform with respect to $j \in G$. Applying Proposition 4.9 in $\mathcal{C}_{k}$ to $\xi_{k}$, we have

$$
\left|W\left(j, \xi_{k}\right)-\int \xi_{k} d g_{R}\right| \leq C R^{2-\gamma} \log R
$$

hence $W\left(j, \xi_{k}\right) \leq C R^{2-\gamma} \log R$ and applying Lemma 4.7 we find that for $p<2$,

$$
\int_{C_{k}}\left|\xi_{k}\right|^{\frac{p}{2}}|j|^{p} \leq C R^{1-\frac{p}{2}}\left(R^{2-\gamma} \log R\right)^{\frac{p}{2}} \leq C R^{2-\gamma} .
$$

But $\xi_{k}(x)=1$ if $\|x\|_{\infty}=k$ and thus from the gradient bound $\xi_{k} \geq 1 / 2$ if $k-1 / C \leq\|x\|_{\infty} \leq$ $k+1 / C$. Therefore

$$
\int_{K_{k-\frac{1}{C}} \backslash K_{k+\frac{1}{C}}}|j|^{p} \leq C R^{2-\gamma} .
$$

By a mean value argument on this integral as well as on (4.62) (applied with $R=k+1$ ), we deduce the existence $t \in[k-1, k]$ - hence $t \in\left[R-2 R^{\gamma}, R-R^{\gamma}\right]$ - such that, one the one hand

$$
\int_{\partial K_{t}}|j|^{p} \leq C R^{2-\gamma},
$$

proving (4.37) since $C$ is uniform with respect to $j \in G$ - and on the other hand

$$
g_{R}\left(K_{t}\right)-W\left(j, \mathbf{1}_{K_{t}}\right) \leq C R^{\beta} \log R .
$$

Now, from (4.63) applied to $R=k+1$ and using (4.12) in Proposition 4.9 together with (4.61) we obtain

$$
W\left(j, \chi_{R-2}\right)-C R^{\beta} \log R \leq g_{R}\left(K_{t}\right) \leq W\left(j, \chi_{R}\right)+C R^{\beta} \log R,
$$

Which together with (4.64) and in view of (4.4) yields (4.38). Finally,

$$
\left|\nu\left(K_{t}\right)-\left|K_{t}\right|\right|=\left|\int_{\partial K_{t}} j \cdot \tau\right| \leq\|j\|_{L^{p}\left(\partial K_{t}\right)}\left|\partial K_{t}\right|^{1-\frac{1}{p}} \leq C R^{2-\gamma},
$$

using (4.37). Lemma 4.14 is proved.

### 4.3.3 Proof of Corollary 4.4

Let $j \in \mathcal{A}_{1}$ be such that $W_{K}(j)<+\infty$. Let $R$ be such that $R^{2} \in 8 \pi \mathbb{N}$, and $j_{R}$ be obtained by applying Proposition 4.2 over $K=[0, R] \times[0, R]$. We let $\tilde{\jmath}_{R}=j_{R}-\nabla \zeta$, where $\Delta \zeta=\operatorname{div} j_{R}$ on $K$ and $\zeta=0$ on $\partial K$. Then $\tilde{\jmath}_{R}=-\nabla^{\perp} H_{R}$ in $K$ since $\operatorname{div} \tilde{\jmath}_{R}=0$ there, and we have $\partial_{\nu} H_{R}=0$ on $\partial K$ since $\tilde{\jmath}_{R} \cdot \tau=j_{R} \cdot \tau=0$ there. Thus defining $H_{R}$ on $K_{R}=[-R, R] \times[-R, R]$ by letting $H_{R}( \pm x, \pm y)=H_{R}(x, y)$ we have $-\Delta H_{R}=\sum_{p \in \Lambda_{R}} \delta_{p}-1$, where $\Lambda_{R}$ is obtained from the restriction of curl $j+1$ to $K$ by reflections across the coordinate axis. Moreover $H_{R}(-R, y)=H_{R}(R, y)$ and $H_{R}(x,-R)=H_{R}(x, R)$ so that we may periodize $H_{R}$ to have it defined on $\mathbb{R}^{2}$. Then $j_{R}:=-\nabla^{\perp} H_{R}$ belongs to $\mathcal{A}_{1}$ and since everything is periodic $W$ can be computed through the results of Section 3.1;

$$
W_{K}\left(j_{R}\right)=\frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq W_{K}(j)+o(1) \quad \text { as } R \rightarrow \infty .
$$

The last assertion of the Corollary follows by taking $j$ to minimize $W_{K}$ over $\mathcal{A}_{1}$ (a minimizer exists by Proposition 4.1), and remembering that the minimum does not depend on the choice of shapes used.

### 4.3.4 Proof of Corollary 4.5

The proof of Corollary 4.5 consists in constructing a sequence from a Young measure on micropatterns, to use the terminology of \[AM\], while retaining an energy control. We thus assume $P$ is a probability measure on $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ which is invariant under the action of translations and concentrated in $\mathcal{A}_{1}$.

First we choose distances which metrize the topologies of $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ and $\mathcal{B}\left(L_{\text {loc }}^{p}\right)$, the set of finite Borel measures on $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$. For $j_{1}, j_{2} \in L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ we let

$$
d_{p}\left(j_{1}, j_{2}\right)=\sum_{k=1}^{\infty} 2^{-k} \frac{\left\|j_{1}-j_{2}\right\|_{L^{p}(B(0, k))}}{1+\left\|j_{1}-j_{2}\right\|_{L^{p}(B(0, k))}} .
$$

On $\mathcal{B}\left(L_{\text {loc }}^{p}\right)$ we define a distance by choosing a sequence of bounded continuous functions $\left\{\varphi_{k}\right\}_{k}$ which is dense in $C_{b}\left(L_{\text {loc }}^{p}\right)$ and we let, for any $\mu_{1}, \mu_{2} \in \mathcal{B}\left(L_{\text {loc }}^{p}\right)$,

$$
d_{\mathcal{B}}\left(\mu_{1}, \mu_{2}\right)=\sum_{k=1}^{\infty} 2^{-k} \frac{\left|\left\langle\varphi_{k}, \mu_{1}-\mu_{2}\right\rangle\right|}{1+\left|\left\langle\varphi_{k}, \mu_{1}-\mu_{2}\right\rangle\right|},
$$

where we have used the notation $\langle\varphi, \mu\rangle=\int \varphi d \mu$. We have the following general facts.

**Lemma 4.17**. For any $\varepsilon>0$ there exists $\eta_{0}>0$ such that if $P, Q \in \mathcal{B}\left(L_{\text {loc }}^{p}\right)$ and $\|P-Q\|<\eta_{0}$, then $d(P, Q)<\varepsilon$. Here $\|P-Q\|$ denotes the total variation of the signed measure $P-Q$, i.e. the supremum of $\langle\varphi, P-Q\rangle$ over measurable functions $\varphi$ such that $|\varphi| \leq 1$.

In particular, if $P=\sum_{i=1}^{\infty} \alpha_{i} \delta_{x_{i}}$ and $Q=\sum_{i=1}^{\infty} \beta_{i} \delta_{x_{i}}$ with $\sum_{i}\left|\alpha_{i}-\beta_{i}\right|<\eta_{0}$, then $d_{\mathcal{B}}(P, Q)<\varepsilon$.

**Lemma 4.18**. Let $K \subset L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ be compact. For any $\varepsilon>0$ there exists $\eta_{1}>0$ such that if $x \in K, y \in L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ and $d_{p}(x, y)<\eta_{1}$ then $d_{\mathcal{B}}\left(\delta_{x}, \delta_{y}\right)<\varepsilon$.

**Lemma 4.19**. Let $0<\varepsilon<1$. If $\mu$ is a probability measure on a set $A$ and $f, g: A \rightarrow$ $L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ are measurable and such that $d_{\mathcal{B}}\left(\delta_{f(x)}, \delta_{g(x)}\right)<\varepsilon$ for every $x \in A$, then

$$
d_{\mathcal{B}}\left(f^{\#} \mu, g^{\#} \mu\right)<C \varepsilon(|\log \varepsilon|+1) .
$$

> [!proof]- Proof
> Take any bounded continuous function $\varphi_{k}$ defining the distance on $\mathcal{B}\left(L_{\text {loc }}^{p}\right)$. Then if $d_{\mathcal{B}}\left(\delta_{f(x)}, \delta_{g(x)}\right)<\varepsilon$ for any $x \in L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ we have in particular
>
> $$
> \frac{\left|\varphi_{k}(f(x))-\varphi_{k}(g(x))\right|}{1+\left|\varphi_{k}(f(x))-\varphi_{k}(g(x))\right|} \leq 2^{k} \varepsilon .
> $$
>
> It follows that
>
> $$
> d_{\mathcal{B}}\left(f^{\#} \mu, g^{\#} \mu\right) \leq \sum_{k} 2^{-k} \min \left(\varepsilon 2^{k}, 1\right) \leq \varepsilon\left(\left[\log _{2} \varepsilon\right]+1\right)+\sum_{k=\left[\log _{2} \varepsilon\right]+1}^{\infty} 2^{-k} \leq C \varepsilon(|\log \varepsilon|+1) .
> $$
>
> $\square$



Selection of a good subset of $L_{\text {loc }}^{p}$. We must restrict to a compact subset of $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ in a suitable way. This is not surprising when constructing an approximation: note that the set of micropatterns in \[AM\] is assumed to be compact, and we need to reduce to this case. This is the aim of the following Lemma.

**Lemma 4.20**. Given $P$ as above and $\varepsilon, R>0$ there exist subsets $H_{\varepsilon} \subset G_{\varepsilon}$ in $L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ with $G_{\varepsilon}$ compact and such that:

- i)  $\eta_{0}$ being given by Lemma 4.17 we have

  

$$
P\left(G_{\varepsilon}{ }^{c}\right)<\min \left(\eta_{0}{ }^{2}, \eta_{0} \varepsilon\right), \quad P\left(H_{\varepsilon}^{c}\right)<\min \left(\eta_{0}, \varepsilon\right) .
$$

- ii)  For every $j \in H_{\varepsilon}$ there is a subset $\Gamma(j) \subset K_{R}$ such that

  

$$
|\Gamma(j)|<C R^{2} \eta_{0} \text { and } \lambda \notin \Gamma(j) \Longrightarrow \theta_{\lambda} j \in G_{\varepsilon} .
$$

- iii) 

  

$$
W_{K}(j) \text { and } \frac{\nu\left(K_{t}\right)}{t^{2}} \text { are bounded uniformly with respect to } j \in G_{\varepsilon} \text { and } t>1 \text {, }
$$

  where $\operatorname{curl} j=\nu-1$, and the convergence in the definition of $W_{K}(j)$ is uniform.

- iv)  We have

  

$$
d_{\mathcal{B}}\left(P, P^{\prime \prime}\right)<C \varepsilon(|\log \varepsilon|+1), \quad \text { where } \quad P^{\prime \prime}=\int_{H_{\varepsilon}} \frac{1}{\left|K_{R}\right|} \int_{K_{R} \backslash \Gamma(j)} \delta_{\theta_{\lambda} j} d \lambda d P(j)
$$

Moreover, there exists a partition $H_{\varepsilon}=\cup_{i=1}^{N_{\varepsilon}} H_{\varepsilon}^{i}$ such that $\operatorname{diam}\left(H_{\varepsilon}^{i}\right)<\eta_{3}$, where $\eta_{3}$ is such that

$$
j \in H_{\varepsilon}, d_{p}\left(j, j^{\prime}\right)<\eta_{3}, \lambda \in K_{R} \backslash \Gamma(j) \Longrightarrow d_{\mathcal{B}}\left(\delta_{\theta_{\lambda} j}, \delta_{\theta_{\lambda} j^{\prime}}\right)<\varepsilon ;
$$

and for all $1 \leq i \leq N_{\varepsilon}$ there exists $J_{i} \in H_{\varepsilon}^{i}$ such that

$$
W_{K}\left(J_{i}\right)<\inf _{H_{\varepsilon}^{i}} W_{K}+\varepsilon .
$$

> [!proof]- Proof
> Choice of $G_{\varepsilon}$. Since $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ is Polish we can always find a compact set $G_{\varepsilon}$ satisfying (4.65) and $P\left(G_{\varepsilon}{ }^{c}\right)<\eta_{0}$. Then from Lemma 4.17, $P\left\llcorner G_{\varepsilon}\right.$ (the restriction of $P$ to $G_{\varepsilon}$ ) satisfies $d_{\mathcal{B}}\left(P, P\left\llcorner G_{\varepsilon}\right)<\varepsilon\right.$.
>
> From the translation-invariance of $P$, we have for any $\lambda$ that $P\left(\theta_{\lambda} G_{\varepsilon}\right)>1-\eta_{0}$ and therefore that $d_{\mathcal{B}}\left(P, P\left\llcorner\theta_{\lambda} G_{\varepsilon}\right)<\varepsilon\right.$. It follows that for any $\lambda \in \mathbb{R}^{2}$ we have $\left\|P-P_{\lambda}\right\|<\eta_{0}$ and then $d_{\mathcal{B}}\left(P, P_{\lambda}\right)<\varepsilon$, where
>
> $$
> P_{\lambda}=\int_{\theta_{\lambda} G_{\varepsilon}} \delta_{j} d P(j)=\int_{G_{\varepsilon}} \delta_{\theta_{\lambda} j} d P(j)
> $$
>
> Then using Lemma 4.19 we deduce that if $A \subset \mathbb{R}^{2}$ is any measurable set of positive measure, then
>
> $$
> d_{\mathcal{B}}\left(P, P^{\prime}\right)<C \varepsilon(|\log \varepsilon|+1), \quad \text { where } \quad P^{\prime}=\int_{G_{\varepsilon}} f_{A} \delta_{\theta_{\lambda} j} d \lambda d P(j)
> $$
>
> Moreover, since $P$ is invariant, choosing $\chi$ to be a smooth positive function with integral 1 supported in $B(0,1)$, the ergodic theorem (as in \[Be\]) ensures that for $P$-almost every $j$ the limit
>
> $$
> \lim _{t \rightarrow+\infty} \frac{1}{\left|K_{t}\right|} \int_{K_{t}} W(j(\lambda+\cdot), \chi(\lambda+\cdot)) d \lambda
> $$
>
> exists. Then $\mathbf{1}_{K_{t}} * \chi$ is a family of functions which satisfies (1.3) with respect to the family of squares $\left\{K_{t}\right\}_{t}$, and from the definition of the renormalized energy relative to $\left\{K_{t}\right\}_{t}$ we may rewrite the limit above as
>
> $$
> W_{K}(j)=\lim _{t \rightarrow+\infty} \frac{1}{\left|K_{t}\right|} W\left(j, \mathbf{1}_{K_{t}} * \chi\right) .
> $$
>
> By Egoroff’s theorem we may choose the compact set $G_{\varepsilon}$ above to be such that, in addition to (4.71), the convergence in (4.72) is uniform on $G_{\varepsilon}$. In fact, since $W_{K}(j)<+\infty$ and $\limsup _{t} \nu\left(K_{t}\right) / t^{2}<+\infty$ for $P$-a.e. $j$, where $\operatorname{curl} j=\nu-1$, we may choose $G_{\varepsilon}$ such that (4.67) holds.
>
> The difficulty we have to face next is that $\theta_{\lambda} j$ need not belong to $G_{\varepsilon}$ if $j$ does. Choice of $H_{\varepsilon}$. For $j \in G_{\varepsilon}$, let $\Gamma(j)$ be the set of $\lambda$ ’s in $K_{R}$ such that $\theta_{\lambda} j \notin G_{\varepsilon}$. Since, from (4.65) and the translation-invariance of $P$, for any $\lambda \in \mathbb{R}^{2}$ we have $P\left(\theta_{\lambda}\left(G_{\varepsilon}\right)^{c}\right)<\eta_{0}{ }^{2}$, it follows from Fubini’s theorem that
>
> $$
> \int_{G_{\varepsilon}}|\Gamma(j)| d P(j)=\int_{K_{R}} P\left(\left(\theta_{\lambda} G_{\varepsilon}\right)^{c}\right) d \lambda<4 R^{2} \min \left(\eta_{0}^{2}, \eta_{0} \varepsilon\right) .
> $$
>
> Therefore, letting
>
> $$
> H_{\varepsilon}=\left\{j \in G_{\varepsilon}:|\Gamma(j)|<4 R^{2} \eta_{0}\right\},
> $$
>
> we have that (4.65) holds. Combining (4.65) and (4.73) with Lemma 4.17, we deduce from (4.71) that (4.68) holds.
>
> Then we use the fact that $G_{\varepsilon}$ is compact and Lemma 4.18 to find that there exists $\eta_{4}>0$ such that
>
> $$
> \forall j \in G_{\varepsilon}, \forall j^{\prime} \in L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right), \quad d_{p}\left(j, j^{\prime}\right)<\eta_{4} \Longrightarrow d_{\mathcal{B}}\left(\delta_{j}, \delta_{j^{\prime}}\right)<\varepsilon .
> $$
>
> Moreover, from the continuity of $(\lambda, j) \mapsto \theta_{\lambda} j$, there exists $\eta_{3}>0$ such that
>
> $$
> \forall j \in G_{\varepsilon}, \forall \lambda \in K_{R}, \quad d_{p}\left(j, j^{\prime}\right)<\eta_{3} \Longrightarrow d_{p}\left(\theta_{\lambda} j, \theta_{\lambda} j^{\prime}\right)<\eta_{4} .
> $$
>
> Now if $j \in H_{\varepsilon}$ and $\lambda \in K_{R}$ this implies that if $d_{p}\left(j, j^{\prime}\right)<\eta_{3}$ then $d_{p}\left(\theta_{\lambda} j, \theta_{\lambda} j^{\prime}\right)<\eta_{4}$. But if $\lambda \notin \backslash \Gamma(j)$ we have $\theta_{\lambda} j \in G_{\varepsilon}$ hence applying (4.74) to $\theta_{\lambda} j, \theta_{\lambda} j^{\prime}$, we get (4.69).
>
> Choice of $J_{1}, \ldots, J_{N_{\varepsilon}}$. Now we cover the relatively compact $H_{\varepsilon}$ by a finite number of balls $B_{1}, \ldots, B_{N_{\varepsilon}}$ of radius $\eta_{3} / 2$ and derive from it a partition of $H_{\varepsilon}$ by sets with diameter less than $\eta_{3}$ by letting $H_{\varepsilon}^{1}=B_{1} \cap H_{\varepsilon}$ and
>
> $$
> H_{\varepsilon}^{i+1}=B_{i+1} \cap H_{\varepsilon} \backslash\left(B_{1} \cup \cdots \cup B_{i}\right) .
> $$
>
> We then have
>
> $$
> H_{\varepsilon}=\bigcup_{i=1}^{N_{\varepsilon}} H_{\varepsilon}^{i}, \quad \operatorname{diam}\left(H_{\varepsilon}^{i}\right)<\eta_{3}(R),
> $$
>
> where the union is disjoint. Then we may choose $J_{i} \in H_{\varepsilon}^{i}$ such that (4.70) holds. $\square$



Completion of the construction. First we apply Proposition 4.2 with $G=G_{\varepsilon}$. The proposition yields $R_{0}>1$ such that for any $j \in G_{\varepsilon}$ and any $R>R_{0}$ such that $\left|K_{R}\right| \in 2 \pi \mathbb{N}$ there exists $j_{R}$ defined in $K_{R}$ such that (4.5) is satisfied and such that, if $x \in K_{R-2 R^{3 / 4}}$, then $j_{R}(x)=j(x)$. Moreover,

$$
\frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq W_{K}(j)+\varepsilon .
$$

We choose $R_{\varepsilon}>R_{0}$ such that $\left|K_{R_{\varepsilon}}\right| \in 2 \pi \mathbb{N}$ and large enough so that

$$
K_{R_{\varepsilon}\left(1-\eta_{0}\right)} \subset\left\{x: d\left(x, K_{R_{\varepsilon}}{ }^{c}\right)>R_{\varepsilon}{ }^{\frac{3}{4}}\right\} .
$$

where $\eta_{0}$ is the constant in Lemma 4.17. If $\lambda \in K_{R_{\varepsilon}\left(1-\eta_{0}\right)}$ and since $j(x)=j_{R_{\varepsilon}}(x)$ if $d\left(x, K_{R_{\varepsilon}}{ }^{c}\right)>R_{\varepsilon}{ }^{\frac{3}{4}}$, we deduce from (4.77) that $\theta_{\lambda} j_{R_{\varepsilon}}=\theta_{\lambda} j$ in $B\left(0, R_{\varepsilon}{ }^{\frac{3}{4}}\right)$ as soon as $\eta_{0} R_{\varepsilon}>2 R_{\varepsilon}{ }^{\frac{3}{4}}$, so that from the definition of $d_{p}$, taking $R_{\varepsilon}$ larger if necessary,

$$
\forall j^{\prime} \in L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right), \forall \lambda \in K_{R_{\varepsilon}\left(1-\eta_{0}\right)}, \quad j^{\prime}=j_{R_{\varepsilon}} \text { on } K_{R_{\varepsilon}} \Longrightarrow d_{p}\left(\theta_{\lambda} j, \theta_{\lambda} j^{\prime}\right)<\eta_{1},
$$

where $\eta_{1}$ comes from Lemma 4.18 applied on $G_{\varepsilon}$, i.e. is such that

$$
j \in G_{\varepsilon}, j^{\prime} \in L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right) \text { and } d_{p}\left(j, j^{\prime}\right)<\eta_{1} \Longrightarrow d_{\mathcal{B}}\left(\delta_{j}, \delta_{j^{\prime}}\right)<\varepsilon .
$$

Having chosen $R_{\varepsilon}$, we get from Lemma 4.20 a set $H_{\varepsilon}$ and a partition $H_{\varepsilon}=\cup_{i=1}^{N_{\varepsilon}} H_{\varepsilon}^{i}$ and in each $H_{\varepsilon}^{i}$ a current $J_{i}$ satisfying (4.70). We also choose an arbitrary $J_{0} \in \mathcal{A}_{1}$ such that $W_{K}\left(J_{0}\right)<+\infty$.

Second we choose an integer $q_{\varepsilon}$ large enough so that

$$
\frac{N_{\varepsilon}}{q_{\varepsilon}^{2}}<\eta_{0}, \quad \frac{N_{\varepsilon}}{q_{\varepsilon}^{2}} \times \max _{0 \leq i \leq N_{\varepsilon}} W_{K}\left(J_{i}\right)<\varepsilon .
$$

Now if $j \in H_{\varepsilon}^{i}$ then $d_{p}\left(j, J_{i}\right)<\eta_{3}$ and we deduce from (4.69) that for every $\lambda \in K_{R_{\varepsilon}} \backslash \Gamma(j)$ we have

$$
d_{\mathcal{B}}\left(\delta_{\theta_{\lambda} j}, \delta_{\theta_{\lambda} J_{i}}\right)<\varepsilon .
$$

Using (4.81) together with Lemmas 4.18, 4.17, and the bound (4.66), we deduce from (4.68) that $d_{\mathcal{B}}\left(P, P^{\prime \prime \prime}\right)<C \varepsilon(|\log \varepsilon|+1)$, where

$$
P^{\prime \prime \prime}=\sum_{1 \leq i \leq N_{\varepsilon}} p_{i} f_{K_{R_{\varepsilon}}} \delta_{\theta_{\lambda} J_{i}} d \lambda, \quad \text { where } \quad p_{i}=P\left(H_{\varepsilon}^{i}\right)
$$

We now replace $p_{i}$ in the definition (4.82) by

$$
\frac{n_{i}}{q_{\varepsilon}{ }^{2}}, \quad \text { where } \quad n_{i}=\left[q_{\varepsilon}{ }^{2} p_{i}\right] .
$$

Then $\sum_{i=1}^{N_{\varepsilon}} n_{i} \leq q_{\varepsilon}{ }^{2}$ and

$$
\sum_{1 \leq i \leq N_{\varepsilon}}\left|\frac{n_{i}}{q_{\varepsilon}^{2}}-p_{i}\right|<\frac{N_{\varepsilon}}{q_{\varepsilon}^{2}}<\eta_{0} .
$$

Then Lemma 4.17 implies that $d_{\mathcal{B}}\left(P, P^{(4)}\right)<C \varepsilon(|\log \varepsilon|+1)$ where

$$
P^{(4)}=\sum_{1 \leq i \leq N_{\varepsilon}} \frac{n_{i}}{q_{\varepsilon}^{2}} \int_{K_{R_{\varepsilon}}} \delta_{\theta_{\lambda} J_{i}} d \lambda .
$$

Now we let $K_{\varepsilon}=\left[-q_{\varepsilon} R_{\varepsilon}, q_{\varepsilon} R_{\varepsilon}\right]^{2}$, and $n_{0}:=q_{\varepsilon}{ }^{2}-\sum_{i=1}^{N_{\varepsilon}} n_{i}$, so that $\sum_{i=0}^{N_{\varepsilon}} n_{i}=q_{\varepsilon}{ }^{2}$. Then we divide $K_{\varepsilon}$ in a collection $\mathcal{L}_{\varepsilon}$ of $q_{\varepsilon}{ }^{2}$ identical subrectangles which are translates of $K_{R_{\varepsilon}}$, and for each $0 \leq i \leq N_{\varepsilon}$ we choose $n_{i}$ subrectangles in an arbitrary way and call the collection of these subrectangles $\mathcal{L}_{\varepsilon, i}$, so that $\left\{\mathcal{L}_{\varepsilon, i}\right\}_{0 \leq i \leq N_{\varepsilon}}$ is a partition of $\mathcal{L}_{\varepsilon}$.

Let us call $J_{i, R_{\varepsilon}}$ the currents obtained from $J_{i}$ using Proposition 4.2. They satisfy (4.76) and (4.78). We claim that, as a consequence of the latter, we have for any $L \in \mathcal{L}_{\varepsilon, i}$ that

$$
j^{\prime}=J_{i, R_{\varepsilon}} \text { on } K_{R_{\varepsilon}} \Longrightarrow d_{\mathcal{B}}\left(\int_{K_{R_{\varepsilon}}} \delta_{\theta_{\lambda} J_{i}} d \lambda, \int_{K_{R_{\varepsilon}}} \delta_{\theta_{\lambda} j^{\prime}} d \lambda\right)<C \varepsilon(|\log \varepsilon|+1)
$$

This goes as follows: (i) Using (4.66) and Lemma 4.17, integrating on $\left.K_{\left(1-\eta_{0}\right) R_{\varepsilon}} \backslash \Gamma_{( } J_{i}\right)$ instead of $K_{R_{\varepsilon}}$ induces an error of $C \varepsilon$. (ii) From (4.78), and (4.79) applied to $\theta_{\lambda} J_{i}$ by $\theta_{\lambda} j^{\prime}$ we have $d_{\mathcal{B}}\left(\delta_{\theta_{\lambda} J_{i}}, \delta_{\theta_{\lambda} j^{\prime}}\right)<\varepsilon$ and thus in view of Lemma 4.19 we may replace $\theta_{\lambda} J_{i}$ by $\theta_{\lambda} j^{\prime}$ in the integral with an error of $C \varepsilon|\log \varepsilon|$ at most. (iii) Using (4.66) and Lemma 4.17 again, we may integrate back on $K_{R_{\varepsilon}}$ rather than on $\left.K_{\left(1-\eta_{0}\right) R_{\varepsilon}} \backslash \Gamma_{( } J_{i}\right)$, with an additional error of $C \varepsilon$. this proves (4.86).

Then combining (4.86) with (4.85) and $d_{\mathcal{B}}\left(P, P^{(4)}\right)<C \varepsilon(|\log \varepsilon|+1$ ), using Lemma 4.19 we find $d_{\mathcal{B}}\left(P, P^{(5)}\right)<C \varepsilon(|\log \varepsilon|+1)$, where

$$
P^{(5)}=\sum_{1 \leq i \leq N_{\varepsilon}} \frac{n_{i}}{q_{\varepsilon}^{2}} \int_{K_{R_{\varepsilon}}} \delta_{\theta_{\lambda} \tilde{J}_{i, R_{\varepsilon}}} d \lambda
$$

and $\tilde{J}_{i, R_{\varepsilon}}$ is an arbitrary field in $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ such that $\tilde{J}_{i, R_{\varepsilon}}=J_{i, R_{\varepsilon}}$ on $K_{R_{\varepsilon}}$, the constant $C$ being independent of the choice of $\tilde{J}_{i, R_{\varepsilon}}$.

We chose above an arbitrary $J_{0}$ in $\mathcal{A}_{1}$ such that $W_{K}\left(J_{0}\right)<+\infty$. Let the sum in (4.87) range over $0 \leq i \leq N_{\varepsilon}$ instead of $1 \leq i \leq N_{\varepsilon}$, this defines a measure $P^{(6)}$ such that, by (4.80),

$$
\left\|P^{(5)}-P^{(6)}\right\| \leq \frac{n_{0}}{q_{\varepsilon}{ }^{2}} \leq \eta_{0},
$$

where we have used (4.84) and the fact that $1-\sum_{i} p_{i}=P\left(H_{\varepsilon}{ }^{c}\right)<\eta_{0}$, from (4.82), (4.65). Hence using Lemma 4.17 we have $d_{\mathcal{B}}\left(P^{(5)}, P^{(6)}\right)<\varepsilon$ and then $d_{\mathcal{B}}\left(P, P^{(6)}\right)<C \varepsilon(|\log \varepsilon|+1)$.

We now define the vector field $j_{\varepsilon}: \mathbb{R}^{2} \rightarrow \mathbb{R}^{2}$ by letting $j_{\varepsilon}(x)=J_{i, R_{\varepsilon}}\left(x-x_{L}\right)$ on every $L \in \mathcal{L}_{\varepsilon, i}, 0 \leq i \leq N_{\varepsilon}$ - where $x_{L}$ is the center of $L$ and thus $L=x_{L}+K_{R_{\varepsilon}}$ - and by requiring $j_{\varepsilon}$ to be $K_{\varepsilon}$-periodic. For every $L \in \mathcal{L}_{\varepsilon, i}$ we have $j_{\varepsilon}\left(x_{L}+\cdot\right)=J_{i, R_{\varepsilon}}$ on $K_{R_{\varepsilon}}$, therefore we may choose $\tilde{J}_{i, R_{\varepsilon}}=j_{\varepsilon}\left(x_{L}+\cdot\right)$ in (4.87) and then

$$
\int_{K_{\varepsilon}} \delta_{\theta_{\lambda} j_{\varepsilon}} d \lambda=\sum_{\substack{0 \leq i \leq N_{\varepsilon} \\ L \in \mathcal{L}_{\varepsilon, i}}} \int_{L} \delta_{\theta_{\lambda} j_{\varepsilon}} d \lambda=\sum_{\substack{0 \leq i \leq N_{\varepsilon} \\ L \in \overline{\mathcal{L}}_{\varepsilon, i}}} \int_{K_{R_{\varepsilon}}} \delta_{\theta_{\lambda} j_{\varepsilon}\left(x_{L}+\cdot\right)} d \lambda=\sum_{0 \leq i \leq N_{\varepsilon}} n_{i} \int_{K_{R_{\varepsilon}}} \delta_{\theta_{\lambda} \tilde{J}_{i, R_{\varepsilon}}} d \lambda .
$$

Therefore we may summarize the discussion concerning $P^{(5)}, P^{(6)}$ by writing

$$
d_{\mathcal{B}}\left(P, P^{(6)}\right)<C \varepsilon(|\log \varepsilon|+1), \quad P^{(6)}=\int_{K_{\varepsilon}} \delta_{\theta_{\lambda} j_{\varepsilon}} d \lambda .
$$

Note that since $J_{i, R_{\varepsilon}}=0$ outside $K_{R_{\varepsilon}}$, and $J_{i, R_{\varepsilon}} \cdot \tau=0$ on $\partial K_{R_{\varepsilon}}$ we have, in $K_{\varepsilon}$,

$$
j_{\varepsilon}=\sum_{\substack{1 \leq i \leq N_{\varepsilon} \\ L \in \mathcal{L}_{\varepsilon, i}}} J_{i, R_{\varepsilon}}\left(\cdot-x_{L}\right), \quad \operatorname{curl} j_{\varepsilon}=2 \pi \sum_{p \in \Lambda_{\varepsilon}} \delta_{p}-1, \quad j_{\varepsilon} \cdot \tau=0 \text { on } \partial K_{\varepsilon} .
$$

where $\Lambda_{\varepsilon}$ is a finite subset of the interior of $K_{\varepsilon}$. This completes the construction of $j_{\varepsilon}$. Estimate of the energy. We have

$$
W\left(j_{\varepsilon}, \mathbf{1}_{K_{\varepsilon}}\right)=\sum_{\substack{0 \leq i \leq N_{\varepsilon} \\ L \in \mathcal{L}_{\varepsilon, i}}} W\left(J_{i, R_{\varepsilon}}\left(\cdot-x_{L}\right), \mathbf{1}_{L}\right)=\sum_{\substack{0 \leq i \leq N_{\varepsilon} \\ L \in \mathcal{L}_{\varepsilon, i}}} W\left(J_{i, R_{\varepsilon}}, \mathbf{1}_{K_{R_{\varepsilon}}}\right) .
$$

From (4.76) applied to the $J_{i}$ ’s we deduce that

$$
W\left(j_{\varepsilon}, \mathbf{1}_{K_{\varepsilon}}\right) \leq\left|K_{R_{\varepsilon}}\right| \sum_{i=0}^{N_{\varepsilon}} n_{i}\left(W_{K}\left(J_{i}\right)+C \varepsilon\right) .
$$

Now from (4.84) and the fact that $1-\sum_{i} p_{i}=P\left(H_{\varepsilon}{ }^{c}\right)<\varepsilon$ we deduce that $n_{0} \leq N_{\varepsilon}+q_{\varepsilon}{ }^{2} \varepsilon$, and then from (4.80) that $n_{0} \leq C \varepsilon q_{\varepsilon}{ }^{2}$, where we have included $W_{K}\left(J_{0}\right)$ in the constant. This and (4.91), together with the estimates (4.84), (4.80) and the definition of $p_{i}$ in (4.82), implies that

$$
W\left(j_{\varepsilon}, \mathbf{1}_{K_{\varepsilon}}\right) \leq q_{\varepsilon}^{2}\left|K_{R_{\varepsilon}}\right|\left(\sum_{i=1}^{N_{\varepsilon}} P\left(H_{\varepsilon}^{i}\right) W_{K}\left(J_{i}\right)+C \varepsilon\right),
$$

and then from (4.70), and since $\left|K_{\varepsilon}\right|=q_{\varepsilon}{ }^{2}\left|K_{R_{\varepsilon}}\right|$, that

$$
W\left(j_{\varepsilon}, \mathbf{1}_{K_{\varepsilon}}\right) \leq\left|K_{\varepsilon}\right|\left(\int_{H_{\varepsilon}} W_{K}(j) d P(j)+C \varepsilon\right) \leq\left|K_{\varepsilon}\right|\left(\int W_{K}(j) d P(j)+C \varepsilon\right),
$$

using (4.65) and the fact from Proposition 4.1 that $W_{K}$ is bounded below. Choosing a sequence $\{\varepsilon\} \rightarrow 0$ we thus obtain a sequence $\{R\}$ tending to $+\infty$, where $R=q_{\varepsilon} R_{\varepsilon}$ and a sequence of currents $\left\{j_{R}\right\}$, where $j_{R}=j_{\varepsilon}$ such that (4.7) is satisfied - this is (4.90) - and $\limsup _{R \rightarrow \infty} \frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq \int W_{K}(j) d P(j)$ - this is (4.92). Moreover from (4.89) we have $P_{R} \rightarrow P$, using the notations of Corollary 4.5. Thus Corollary 4.5 is proved.

## Part II From Ginzburg-Landau to the renormalized energy

## 5 The energy-splitting formula and the blow up

In this section, we return to the Ginzburg-Landau energy and prove an algebraic splitting formula on it already discussed in Section 1.8, as well as results on the splitting function. We recall that if $\lim _{\varepsilon \rightarrow 0} h_{\mathrm{ex}} /|\log \varepsilon|>\lambda_{\Omega}$, then $h_{0, \varepsilon}$ may be used as the splitting function. Only when the limit is equal to $\lambda_{\Omega}$ does one need to use $h_{\varepsilon, N}$ with $N \neq N_{0}$ instead.

We recall $h_{0, \varepsilon}$ is the minimizer of (1.35) and $h_{\varepsilon, N}$ is given by (1.40). We also introduce the notation of the appendix: for $m \in(-\infty, 1], H_{m}$ denotes the minimizer of

$$
\min _{h-1 \in H_{0}^{1}(\Omega)}(1-m) \int_{\Omega}|-\Delta H+H|+\frac{1}{2} \int_{\Omega}|\nabla H|^{2}+|H-1|^{2} .
$$

$H_{m}$ is the solution of an obstacle problem and its properties are studied in the appendix. In particular $H_{m} \geq m$ and $-\Delta H_{m}+H_{m}=m \mathbf{1}_{\omega_{m}}$, where $\omega_{m}=\left\{H_{m}=m\right\}$ is the so-called coincidence set. We have

**Lemma 5.1**. For any $0 \leq N \leq \frac{|\Omega| h_{\mathrm{ex}}}{2 \pi}$ there exists a unique $m \in\left[1-\frac{1}{2 \lambda_{\Omega}}, 1\right]$ (and conversely) such that $h_{\varepsilon, N}=h_{\mathrm{ex}} H_{m}$, and $m$ and $N$ are related by $2 \pi N=h_{\mathrm{ex}} m\left|\omega_{m}\right|$. Moreover $m$ and $\left|\omega_{m}\right|$ are continuous increasing functions of $N$.

> [!proof]- Proof
> The minimization problem (1.40) has a unique minimizer $h_{\varepsilon, N}$ by convexity. On the other hand, by the theory of Lagrange multipliers, $h_{\varepsilon, N}$ is the minimizer of
>
> $$
> \min _{h-h_{\mathrm{ex}} \in H_{0}^{1}(\Omega)} \frac{1}{2} \int_{\Omega}|\nabla h|^{2}+\left|h-h_{\mathrm{ex}}\right|^{2}+\lambda \int_{\Omega}|-\Delta h+h|
> $$
>
> for some number $\lambda$ characterized by the fact that the unique minimizer satisfies $\int_{\Omega}|-\Delta h+h|=2 \pi N$. But this minimizer is precisely $h_{\mathrm{ex}} H_{m}$ with $m$ such that $2 \pi N=$ $h_{\mathrm{ex}} m\left|\omega_{m}\right|$ hence $h_{\varepsilon, N}=h_{\mathrm{ex}} H_{m}$. From Proposition A.1, $m \mapsto\left|\omega_{m}\right|$ is continuous increasing and one to one from $I=\left[1-\frac{1}{2 \lambda_{\Omega}}, 1\right]$ to $[0,|\Omega|]$, hence if $2 \pi N$ is between 0 and $h_{\mathrm{ex}}|\Omega|$, then there exists a unique $m \in I$ such that $h_{\varepsilon, N}=h_{\mathrm{ex}} H_{m}$, and $m$ is a continuous increasing function of $2 \pi N / h_{\mathrm{ex}}$ - hence of $N$ - characterized by $m\left|\omega_{m}\right|=2 \pi N h_{\mathrm{ex}}$, and obviously $\left|\omega_{m}\right|$ is too. $\square$



We will denote by $m_{\varepsilon, N}$ the $m$ corresponding to $h_{\varepsilon, N}$, and note that

$$
0<1-\frac{1}{2 \lambda_{\Omega}} \leq m_{\varepsilon, N} \leq 1 .
$$

It follows from Lemma 5.1 that $h_{\varepsilon, N}$ is also the solution to an obstacle problem, hence $h_{\varepsilon, N} \in C^{1,1}$ (see \[Fr\]) and satisfies $h_{\mathrm{ex}} m_{\varepsilon, N} \leq h_{\varepsilon, N} \leq h_{\mathrm{ex}}$ and

$$
\mu_{\varepsilon, N}:=-\Delta h_{\varepsilon, N}+h_{\varepsilon, N}=m_{\varepsilon, N} h_{\mathrm{ex}} \mathbf{1}_{\omega_{\varepsilon, N}}, \quad \text { where } \quad \omega_{\varepsilon, N}=\left\{h_{\varepsilon, N}=h_{\mathrm{ex}} m_{\varepsilon, N}\right\} .
$$

Note that $\mu_{\varepsilon, N}(\Omega)=2 \pi N$. We will also let

$$
c_{\varepsilon, N}:=h_{\mathrm{ex}}\left(m_{\varepsilon, N}-m_{0, \varepsilon}\right)=h_{\mathrm{ex}} m_{\varepsilon, N}-h_{\mathrm{ex}}+\frac{1}{2}\left|\log \varepsilon^{\prime}\right| .
$$

It is immediate from (1.48), (5.2) that

$$
c_{\varepsilon, N}=O\left(h_{\mathrm{ex}}\right) .
$$

The minimizer $h_{0, \varepsilon}$ of (1.35) is equal to $h_{\varepsilon, N_{0}}$, where $N_{0}$ is given by (1.38). Moreover, we recall (see (1.36)) that $h_{0, \varepsilon}=h_{\mathrm{ex}}-\frac{1}{2}\left|\log \varepsilon^{\prime}\right|$ on its coincidence set, hence $h_{\mathrm{ex}} m_{\varepsilon, N_{0}}=h_{\mathrm{ex}}-\frac{1}{2}\left|\log \varepsilon^{\prime}\right|$ and $c_{\varepsilon, N_{0}}=0$.

On the other hand $H_{m}$ is increasing with respect to $m$, see Proposition A.1, hence if $m_{1} \leq m_{2}$ then $H_{m_{1}} \leq H_{m_{2}}$ (see Proposition A. 1 in the appendix) so

$$
c_{\varepsilon, N} \geq 0 \quad \text { if } N \geq N_{0} \quad c_{\varepsilon, N} \leq 0 \quad \text { if } N \leq N_{0} .
$$

We will be most interested in the cases where $N$ is one of the two integers closest to $N_{0}$.

### 5.1 Energy-splitting

Let $h_{\mu}$, a "splitting function", be any function such that $\mu:=-\Delta h_{\mu}+h_{\mu} \in L^{2}(\Omega)$ and $h_{\mu}=h_{\mathrm{ex}}$ on $\partial \Omega$. Let

$$
A_{1}=A-\nabla^{\perp} h_{\mu} .
$$

Then,

**Lemma 5.2**. For any $(u, A)$ and $h_{\mu}$ as above we have

$$
\begin{aligned}
& G_{\varepsilon}(u, A)=\frac{1}{2}\left\|h_{\mu}-h_{\mathrm{ex}}\right\|_{H^{1}(\Omega)}^{2}+\frac{1}{2} \int_{\Omega}\left(|u|^{2}-1\right)\left|\nabla h_{\mu}\right|^{2}+ \\
& \quad+\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1}} u\right|^{2}+\left(\operatorname{curl} A_{1}-\mu\right)^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}+\int_{\Omega}\left(h_{\mu}-h_{\mathrm{ex}}\right)\left(\mu\left(u, A_{1}\right)-\mu\right)
\end{aligned}
$$

> [!proof]- Proof
> From (5.5), we have
>
> $$
> \left|\nabla_{A} u\right|^{2}=\left|\nabla_{A_{1}} u\right|^{2}-2 \nabla^{\perp} h_{\mu} \cdot j\left(u, A_{1}\right)+|u|^{2}\left|\nabla h_{\mu}\right|^{2},
> $$
>
> where we have used the notation $j(u, A)=\left(i u, \nabla_{A} u\right)$. Also, since $\operatorname{curl} A=\operatorname{curl} A_{1}+\Delta h_{\mu}=$ $\operatorname{curl} A_{1}-\mu+h_{\mu}$, we may write
>
> $$
> \left(\operatorname{curl} A-h_{\mathrm{ex}}\right)^{2}=\left(h_{\mu}-h_{\mathrm{ex}}\right)^{2}+2\left(\operatorname{curl} A_{1}-\mu\right)\left(h_{\mu}-h_{\mathrm{ex}}\right)+\left(\operatorname{curl} A_{1}-\mu\right)^{2} .
> $$
>
> Replacing in (1.22) and integrating by parts the term $\nabla^{\perp} h_{\mu} \cdot j\left(u, A_{1}\right)$, using the fact that $h_{\mu}=h_{\mathrm{ex}}$ on $\partial \Omega$, we find
>
> $$
> \begin{aligned}
> & \quad G_{\varepsilon}(u, A)=\frac{1}{2}\left\|h_{\mu}-h_{\mathrm{ex}}\right\|_{H^{1}(\Omega)}^{2}+\frac{1}{2} \int_{\Omega}\left(|u|^{2}-1\right)\left|\nabla h_{\mu}\right|^{2}+ \\
> & +\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1}} u\right|^{2}+\left(\operatorname{curl} A_{1}-\mu\right)^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}+\int_{\Omega}\left(h_{\mu}-h_{\mathrm{ex}}\right)\left(\operatorname{curl} j\left(u, A_{1}\right)+\operatorname{curl} A_{1}-\mu\right) .
> \end{aligned}
> $$
>
> This yields (5.6), using the fact that $\mu\left(u, A_{1}\right)=\operatorname{curl} j\left(u, A_{1}\right)+\operatorname{curl} A_{1}$. $\square$



Using the particular choice of splitting function $h_{\mu}=h_{\varepsilon, N}$ in Lemma 5.2, we obtain the following result:

**Proposition 5.3**. Let $0 \leq N \leq \frac{h_{\mathrm{ex}}|\Omega|}{2 \pi}$ and let $h_{\varepsilon, N}$ be the corresponding minimizer of (1.40), then for any $(u, A)$, denoting $A_{1, \varepsilon}=A-\nabla^{\perp} h_{\varepsilon, N}$, and using the notation (1.41) we have

$$
G_{\varepsilon}(u, A)=G_{\varepsilon}^{N}+F_{\varepsilon}\left(u, A_{1, \varepsilon}\right)-\frac{1}{2} \int_{\Omega}\left(1-|u|^{2}\right)\left|\nabla h_{\varepsilon, N}\right|^{2},
$$

where

$$
\begin{aligned}
F_{\varepsilon}(u, A)=\frac{1}{2} \int_{\Omega}\left|\nabla_{A} u\right|^{2}+ & \left(\operatorname{curl} A-\mu_{\varepsilon, N}\right)^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \\
& +\int_{\Omega}\left(h_{\varepsilon, N}-h_{\mathrm{ex}}-c_{\varepsilon, N}\right) \mu(u, A)+c_{\varepsilon, N} \int_{\Omega}\left(\mu(u, A)-\mu_{\varepsilon, N}\right)
\end{aligned}
$$

> [!proof]- Proof
> In (5.6), we replace $\int_{\Omega}\left(h_{\varepsilon, N}-h_{\mathrm{ex}}\right)\left(\mu\left(u, A_{1, \varepsilon}\right)-\mu_{\varepsilon, N}\right)$ by using the fact that by definition of $h_{\varepsilon, N}$, on the support of $\mu_{\varepsilon, N}, h_{\varepsilon, N}-h_{\mathrm{ex}}=h_{\mathrm{ex}} m_{\varepsilon, N}-h_{\mathrm{ex}}=-\frac{1}{2}\left|\log \varepsilon^{\prime}\right|+c_{\varepsilon, N}$ and $\int_{\Omega} \mu_{\varepsilon, N}=2 \pi N$. $\square$



Note that the functional $F_{\varepsilon}$ depends on $N$ but for simplicity we will not denote that dependence.

### 5.2 Dependence on $N$

We have the following

**Lemma 5.4**. For $N \in\left[0, \frac{|\Omega| h_{\mathrm{ex}}}{2 \pi}\right]$ we have

$$
\frac{d G_{\varepsilon}^{N}}{d N}=2 \pi h_{\mathrm{ex}}\left(m-m_{0, \varepsilon}\right)
$$

where $m$ is the one-to-one function of $N$ given by Lemma 5.1. Moreover, $G_{\varepsilon}^{N}$ is minimized uniquely at $N_{0}$ and minimized among integers at $N_{0}^{-}$or $N_{0}^{+}$(or both) where $N_{0}^{-}$is the largest integer below $N_{0}$ and $N_{0}^{+}$the smallest integer above.

> [!proof]- Proof
> From (1.41) and Lemma 5.1 we have
>
> $$
> G_{\varepsilon}^{N}=\pi N\left|\log \varepsilon^{\prime}\right|+\frac{1}{2} h_{\mathrm{ex}}{ }^{2}\left\|H_{m}-1\right\|_{H^{1}(\Omega)}^{2}
> $$
>
> where $m$ and $N$ are related by $2 \pi N=h_{\mathrm{ex}} m\left|\omega_{m}\right|$. On the other hand, since $H_{m}$ minimizes (5.1) we have
>
> $$
> (1-m) \frac{2 \pi N}{h_{\mathrm{ex}}}+\frac{1}{2}\left\|H_{m}-1\right\|_{H^{1}(\Omega)}^{2} \leq(1-m) \frac{2 \pi N^{\prime}}{h_{\mathrm{ex}}}+\frac{1}{2}\left\|H_{m^{\prime}}-1\right\|_{H^{1}(\Omega)}^{2}
> $$
>
> where $2 \pi N^{\prime}=h_{\mathrm{ex}} m^{\prime}\left|\omega_{m^{\prime}}\right|$. Reversing the roles of $m$ and $m^{\prime}$ and taking $m^{\prime}=m+\delta$ with $\delta \rightarrow 0$, we obtain
>
> $$
> \frac{d}{d m}\left\|H_{m}-1\right\|_{H^{1}(\Omega)}^{2}=\frac{4 \pi}{h_{\mathrm{ex}}}(m-1) \frac{d N}{d m}
> $$
>
> (in the sense of $B V$ derivatives). Inserting into (5.10) we deduce
>
> $$
> \frac{d G_{\varepsilon}^{N}}{d N}=\pi\left|\log \varepsilon^{\prime}\right|+2 \pi h_{\mathrm{ex}}(m-1)=2 \pi h_{\mathrm{ex}}\left(m-1+\frac{\left|\log \varepsilon^{\prime}\right|}{2 h_{\mathrm{ex}}}\right)
> $$
>
> hence the result (5.9) in view of (1.36). But $m_{0, \varepsilon}$ is the $m$ that corresponds to $N_{0}$. It immediately follows with the monotonicity of $N \mapsto m$ that $G_{\varepsilon}^{N}$ is decreasing in \[0, $N_{0}$ \], increasing in $\left[N_{0}, \frac{|\Omega| h_{\mathrm{ex}}}{2 \pi}\right]$, hence minimized at $N_{0}$, and minimized among integers at $N_{0}^{-}$or $N_{0}^{+}$. $\square$



For the rest of Section 5 and Section 6, $N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}$. Since $2 \pi N_{0}=\int_{\Omega} \mu_{0, \varepsilon} \leq$ $|\Omega|\left(h_{\mathrm{ex}}-\frac{1}{2}\left|\log \varepsilon^{\prime}\right|\right)$, see (1.37), it is clear that $N_{0}^{-} \leq N_{0}^{+}<\frac{|\Omega| h_{\mathrm{ex}}}{2 \pi}$ so Lemma 5.1 applies and the corresponding $h_{\varepsilon, N}$ are well-defined. We also record the following

**Lemma 5.5**. If $N_{0} \gg 1$ and $N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}$then

$$
\lim _{\varepsilon \rightarrow 0} \frac{c_{\varepsilon, N}}{\left|\log \varepsilon^{\prime}\right|}=0 \quad \lim _{\varepsilon \rightarrow 0} m_{\varepsilon, N}=m_{\lambda},
$$

where $\lambda=\lim _{\varepsilon \rightarrow 0} \frac{h_{\mathrm{ex}}}{|\log \varepsilon|}$ and $m_{\lambda}=1-\frac{1}{2 \lambda}$.

> [!proof]- Proof
> First we recall that $m_{0, \varepsilon}=1-\frac{\left|\log \varepsilon^{\prime}\right|}{2 h_{\mathrm{ex}}}$, hence by definition of $\lambda$, we have $\lim _{\varepsilon \rightarrow 0} m_{0, \varepsilon}=$ $m_{\lambda}$.
>
> Assume that $N=N_{0}^{+}$. We use the fact, seen in Lemma 5.1, that $m$ and $\left|\omega_{m}\right|$ are increasing functions of $N$. Thus, since $N_{0} \leq N \leq N_{0}+1$, we have $\left|\omega_{\varepsilon, N}\right| \geq\left|\omega_{0, \varepsilon}\right|$ and, using
>
> $$
> 0 \leq m_{\varepsilon, N}-m_{0, \varepsilon}=\frac{2 \pi N_{0}^{+}}{h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|}-\frac{2 \pi N_{0}}{h_{\mathrm{ex}}\left|\omega_{0, \varepsilon}\right|} \leq \frac{2 \pi N_{0}^{+}}{h_{\mathrm{ex}}\left|\omega_{0, \varepsilon}\right|}-\frac{2 \pi N_{0}}{\leq\left|\omega_{0, \varepsilon}\right|} \leq \frac{2 \pi}{h_{\mathrm{ex}}\left|\omega_{0, \varepsilon}\right|}=\frac{m_{0, \varepsilon}}{N_{0}} \leq \frac{1}{N_{0}},
> $$
>
> because we always have $m \leq 1$. Since we are in the regime $N_{0} \gg 1$, we find that $m_{\varepsilon, N}$ and $m_{0, \varepsilon}$ have the same limit, that is $m_{\lambda}$. The case $N=N_{0}^{-}$is treated analogously, and we deduce in both cases
>
> $$
> \left|m_{\varepsilon, N}-m_{0, \varepsilon}\right| \leq O\left(\frac{1}{N_{0}}\right) .
> $$
>
> Assume then that $h_{\mathrm{ex}} \leq O(|\log \varepsilon|)$, from (5.3) and (5.13), we deduce $c_{\varepsilon, N}=o\left(h_{\mathrm{ex}}\right)$, which proves (5.12). If $h_{\mathrm{ex}} \gg|\log \varepsilon|$, then $m_{0, \varepsilon} \sim 1$ and $2 \pi N_{0} \sim h_{\mathrm{ex}}|\Omega|$ hence combining with (5.3) and (5.13), we find $c_{\varepsilon, N}=O(1)$ which also implies the result in this case. $\square$



### 5.3 Blow-up procedure

We write for simplicity $\omega_{\varepsilon}$ instead $\omega_{\varepsilon, N}$ and $m_{\varepsilon}$ instead of $m_{\varepsilon, N}$, when the precise value of $N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}$does not need to appear explicitly.

Assume (1.48) holds. Let

$$
\ell_{\varepsilon}=\frac{1}{\sqrt{h_{\mathrm{ex}}}},
$$

and, assuming $0 \in \omega_{\varepsilon} \subset \Omega$, write $x=\ell_{\varepsilon} x^{\prime}$. Under this change of coordinates the domain $\Omega$ becomes $\Omega_{\varepsilon}^{\prime}$ and the subdomain $\omega_{\varepsilon}$ becomes $\omega_{\varepsilon}^{\prime}$, both becoming infinitely large as $\varepsilon \rightarrow 0$ - this is obvious for $\Omega_{\varepsilon}^{\prime}$ and for $\omega_{\varepsilon}^{\prime}$, it is proven to be a consequence of (1.48) in Proposition 5.6 below. We call $F_{\varepsilon}^{\prime}$ the expression of $F_{\varepsilon}\left(u, A_{1, \varepsilon}\right)$ (see (5.8)) in terms of the rescaled unknowns $u^{\prime}\left(x^{\prime}\right)=u(x)$ and $A^{\prime}\left(x^{\prime}\right)=\ell_{\varepsilon} A_{1, \varepsilon}(x)$. It is given by

$$
\begin{aligned}
\left.F_{\varepsilon}^{\prime}\left(u^{\prime}, A^{\prime}\right)=\frac{1}{2} \int_{\Omega_{\varepsilon}^{\prime}}\left|\nabla_{A^{\prime}} u^{\prime}\right|^{2}+\frac{1}{\ell_{\varepsilon}^{2}} \right\rvert\, & \operatorname{curl} A^{\prime}-\left.m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right|^{2}+\frac{\left(1-\left|u^{\prime}\right|^{2}\right)^{2}}{2\left(\varepsilon^{\prime}\right)^{2}} \\
& -\int_{\Omega_{\varepsilon}^{\prime}} \zeta_{\varepsilon}^{\prime} \mu\left(u^{\prime}, A^{\prime}\right)+c_{\varepsilon, N} \int_{\Omega_{\varepsilon}^{\prime}}\left(\mu\left(u^{\prime}, A^{\prime}\right)-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right),
\end{aligned}
$$

where $\varepsilon^{\prime}, \zeta_{\varepsilon}{ }^{\prime}$ are given by

$$
\varepsilon^{\prime}=\frac{\varepsilon}{\ell_{\varepsilon}}, \quad \zeta_{\varepsilon}^{\prime}\left(x^{\prime}\right)=h_{\mathrm{ex}}-h_{\varepsilon, N}(x)+c_{\varepsilon, N} .
$$

We also define the blown-up current in $\Omega_{\varepsilon}^{\prime}$

$$
j_{\varepsilon}^{\prime}=\operatorname{curl}\left(i u^{\prime}, \nabla_{A^{\prime}} u^{\prime}\right)
$$

and the blow-up measure $\mu_{\varepsilon}^{\prime}=\mu\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)$ and extend them by 0 outside $\Omega_{\varepsilon}^{\prime}$. Note that $j_{\varepsilon}^{\prime}\left(x^{\prime}\right)=\ell_{\varepsilon} j_{1, \varepsilon}\left(\ell_{\varepsilon} x^{\prime}\right)$ if $j_{1, \varepsilon}$ denotes the current $\left(i u_{\varepsilon}, \nabla_{A_{1, \varepsilon}} u_{\varepsilon}\right)$ in the original variables.

The function $h_{\varepsilon, N}$ is in $C^{1,1}(\Omega)$ and equal to $h_{\mathrm{ex}}$ on $\partial \Omega$. It attains its minimum $h_{\mathrm{ex}} m_{\varepsilon, N}$ on $\omega_{\varepsilon, N}$. From (5.3), (5.15)

$$
c_{\varepsilon, N}=\min _{\Omega}\left(h_{\varepsilon, N}-h_{\mathrm{ex}}\right)+\frac{1}{2}\left|\log \varepsilon^{\prime}\right|, \quad \zeta_{\varepsilon}^{\prime}\left(x^{\prime}\right)=\frac{1}{2}\left|\log \varepsilon^{\prime}\right|-h_{\varepsilon, N}(x)+\min _{\Omega} h_{\varepsilon, N},
$$

thus $\zeta_{\varepsilon}{ }^{\prime} \in C^{1,1}\left(\Omega_{\varepsilon}^{\prime}\right), \zeta_{\varepsilon}{ }^{\prime}=c_{\varepsilon, N}$ on $\partial \Omega_{\varepsilon}^{\prime}$ and $\zeta_{\varepsilon}{ }^{\prime}$ attains its maximum on $\omega_{\varepsilon}^{\prime}$. Moreover

$$
\max _{\Omega_{\varepsilon}^{\prime}} \zeta_{\varepsilon}^{\prime}=\frac{1}{2}\left|\log \varepsilon^{\prime}\right|, \quad\left\|\nabla \zeta_{\varepsilon}^{\prime}\right\|_{\infty} \leq C \sqrt{\left|\log \varepsilon^{\prime}\right|},
$$

this last assertion following from (5.20) in Proposition 5.6 below.

### 5.4 Additional results on the splitting function

In this subsection, we adapt some results from the appendix that we will need below. In the appendix we introduce an ellipse $E_{Q}$ of measure 1 and a function $U_{Q} \geq 0$ defined in $\mathbb{R}^{2}$ such that

$$
\Delta U_{Q}=\frac{\Delta Q}{2} \mathbf{1}_{\mathbb{R}^{2} \backslash E_{Q}}, \quad\left\{U_{Q}=0\right\}=E_{Q},
$$

where $Q$ is the quadratic form $D^{2} h_{0}\left(x_{0}\right)$ as introduced in (1.31). The following proposition can be applied to $N \in\left\{N_{0}, N_{0}^{-}, N_{0}^{+}\right\}$. In either case we denote by $\omega_{\varepsilon}$ the associated coincidence set, and by $\omega_{\varepsilon}^{\prime}$ its blow-up.

**Proposition 5.6**. Assume (1.48) holds. Let $h_{\varepsilon, N}$ be as above with $\left|N-N_{0}\right| \leq 1$.

- 1.  We have $N_{0} \gg 1$, and if $h_{\mathrm{ex}}-H_{c_{1}} \ll|\log \varepsilon|$ then $N_{0} \ll h_{\mathrm{ex}}$ and

  

$$
h_{\mathrm{ex}}-H_{c_{1}} \sim \lambda_{\Omega} N_{0} \log \frac{h_{\mathrm{ex}}}{N_{0}} .
$$

- 2.  For every $x \in \Omega$

  

$$
d\left(x, \omega_{\varepsilon}\right) \leq C \sqrt{\frac{\left|\log \varepsilon^{\prime}\right|}{h_{\mathrm{ex}}}}, \quad\left|\Omega \backslash \omega_{\varepsilon}\right| \leq C \sqrt{\frac{\left|\log \varepsilon^{\prime}\right|}{h_{\mathrm{ex}}}} .
$$

  Moreover

  

$$
\left\|\nabla h_{\varepsilon, N}\right\|_{L^{\infty}(\Omega)} \leq C \sqrt{h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|} .
$$

- 3.  If $K$ is any compact subset of $\left(\lambda_{\Omega},+\infty\right)$,

  

$$
\lim _{\delta \rightarrow 0} \frac{\left|\left\{x \mid d\left(x, \partial \omega_{\varepsilon}\right)<\delta\right\}\right|}{\left|\omega_{\varepsilon}\right|}=0, \quad \lim _{\delta \rightarrow 0} \frac{\left|\left\{h_{\mathrm{ex}} m_{\varepsilon, N}<h_{\varepsilon, N}<h_{\mathrm{ex}} m_{\varepsilon, N}+\delta h_{\mathrm{ex}}\right\}\right|}{\left|\omega_{\varepsilon}\right|}=0
$$

  uniformly with respect to $\varepsilon$ such that $\frac{h_{\mathrm{ex}}}{|\log \varepsilon|} \in K$.

- 4.  If $h_{\mathrm{ex}} /|\log \varepsilon| \rightarrow \lambda_{\Omega}$ then there exists $\left\{L_{\varepsilon}\right\}_{\varepsilon}$ such that for any $\delta, M>0$ and if $\varepsilon$ is small enough

  

$$
\begin{aligned}
\left\{\frac{h_{\varepsilon, N}-\min _{\Omega} h_{\varepsilon, N}}{h_{\mathrm{ex}} L_{\varepsilon}^{2}}\right. & \geq M\} \subset x_{0}+L_{\varepsilon}\left\{U_{Q} \geq M-\delta\right\}, \\
\left\{\frac{h_{\varepsilon, N}-\min _{\Omega} h_{\varepsilon, N}}{h_{\mathrm{ex}} L_{\varepsilon}^{2}} \leq M\right\} & \subset x_{0}+L_{\varepsilon}\left\{U_{Q} \leq M+\delta\right\}, \\
\left\{d\left(x, \omega_{Q}{ }^{c}\right)>\delta L_{\varepsilon}\right\} & \subset \omega_{\varepsilon} \subset\left\{d\left(x, \omega_{Q}\right)<\delta L_{\varepsilon}\right\},
\end{aligned}
$$

  where $\omega_{Q}=x_{0}+L_{\varepsilon} E_{Q}$ and $x_{0}$ is defined in (1.31). Moreover there is a constant $C_{\Omega}$ depending only on $\Omega$ such that

  

$$
L_{\varepsilon}^{2}\left|\log L_{\varepsilon}\right| \sim C_{\Omega} \frac{h_{\mathrm{ex}}-\lambda_{\Omega}|\log \varepsilon|}{h_{\mathrm{ex}}} .
$$

  In particular $\frac{\log |\log \varepsilon|}{|\log \varepsilon|} \ll L_{\varepsilon}^{2}\left|\log L_{\varepsilon}\right|$ and $\ell_{\varepsilon} \ll L_{\varepsilon}$, and from (5.22)

  

$$
L_{\varepsilon}^{2}\left|\omega_{Q}\right| \sim\left|\omega_{\varepsilon}\right|, \quad\left\{x \mid d\left(x, \partial \omega_{\varepsilon}\right) \leq \delta \ell_{\varepsilon}\right\} \ll\left|\omega_{\varepsilon}\right| .
$$

- 5.  For any $R>0$,

  

$$
\left|\left\{x \mid d\left(x,\left(\omega_{\varepsilon}^{\prime}\right)^{c}\right)>R\right\}\right| \sim\left|\omega_{\varepsilon}^{\prime}\right|
$$

  as $\varepsilon \rightarrow 0$, i.e. $\omega_{\varepsilon}^{\prime}$ satisfies (1.14).

6\. We have

$$
G_{\varepsilon}^{N}=G_{\varepsilon}^{N_{0}}+O\left(\frac{h_{\mathrm{ex}}}{N_{0}}\right) \leq C h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right| .
$$

If $|\log \varepsilon|^{4} \ll h_{\mathrm{ex}} \ll \frac{1}{\varepsilon^{2}}$,

$$
G_{\varepsilon}^{N}=\frac{1}{2} h_{\mathrm{ex}}|\Omega|\left|\log \varepsilon^{\prime}\right|+o\left(h_{\mathrm{ex}}\right) .
$$

> [!proof]- Proof
> Proof of item 1: We apply Proposition A. 1 to $m_{0, \varepsilon}=1-\frac{\left|\log \varepsilon^{\prime}\right|}{2 h_{\mathrm{ex}}}$. We denote by $L_{\varepsilon}$ the $L_{m}$ corresponding to $m_{0, \varepsilon}$ given by Proposition A.1. In particular we have $\left|\omega_{0, \varepsilon}\right| \sim L_{\varepsilon}^{2}$. In that proposition $\underline{h}_{0}$ denotes min $h_{0}$ and is equal to $1-\frac{1}{2 \lambda_{\Omega}}$. Moreover $h_{\mathrm{ex}}-\lambda_{\Omega}|\log \varepsilon| \gg \log |\log \varepsilon|$ is equivalent to $\frac{1}{2\left(1-m_{0, \varepsilon}\right)}-\frac{1}{2\left(1-\underline{h}_{0}\right)} \gg \frac{\log |\log \varepsilon|}{|\log \varepsilon|}$ which in turn is equivalent to $m_{0, \varepsilon}-\underline{h}_{0} \gg$ $\frac{\log |\log \varepsilon|}{|\log \varepsilon|}$. From (A.7)
>
> $$
> L_{\varepsilon}^{2}\left|\log L_{\varepsilon}\right| \sim 2 \pi\left(m_{0, \varepsilon}-\underline{h}_{0}\right) / \underline{h}_{0}=\frac{2 \pi}{\underline{h}_{0}}\left(\frac{1}{2 \lambda_{\Omega}}-\frac{\left|\log \varepsilon^{\prime}\right|}{2 h_{\mathrm{ex}}}\right) .
> $$
>
> Then, since $\left|\omega_{0, \varepsilon}\right| \sim L_{\varepsilon}^{2}$ and $N_{0}=h_{\mathrm{ex}} m_{0, \varepsilon}\left|\omega_{0, \varepsilon}\right|$ we have $L_{\varepsilon}^{2}\left|\log L_{\varepsilon}\right| \sim \frac{1}{2}\left|\omega_{0, \varepsilon}\right||\log | \omega_{0, \varepsilon}| | \sim$ $\frac{1}{2} \frac{N_{0}}{m_{0, \varepsilon} h_{\mathrm{ex}}}\left|\log \frac{N_{0}}{m_{0, \varepsilon} h_{\mathrm{ex}}}\right|$ and inserting into (5.27) we find
>
> $$
> \frac{1}{2} \frac{N_{0}}{m_{0, \varepsilon} h_{\mathrm{ex}}}\left|\log \frac{N_{0}}{m_{0, \varepsilon} h_{\mathrm{ex}}}\right| \sim \frac{2 \pi}{\underline{h}_{0}}\left(\frac{1}{2 \lambda_{\Omega}}-\frac{\left|\log \varepsilon^{\prime}\right|}{2 h_{\mathrm{ex}}}\right)=\frac{\pi}{\lambda_{\Omega} \underline{h}_{0} h_{\mathrm{ex}}}\left(h_{\mathrm{ex}}-\lambda_{\Omega}|\log \varepsilon|+\frac{1}{2} \log h_{\mathrm{ex}}\right) .
> $$
>
> It follows, since $m_{0, \varepsilon} \geq \underline{h}_{0}>0$, that if (1.48) holds, we must have $N_{0} \gg 1$, for otherwise the left-hand side is $O(\log |\log \varepsilon|)$ while the right-hand side is $\gg \log |\log \varepsilon|$. Moreover, if $h_{\mathrm{ex}}-H_{c_{1}} \ll|\log \varepsilon|$ then $m_{0, \varepsilon} \sim 1-\frac{1}{2 \lambda_{\Omega}}=\underline{h}_{0}$ and inserting into (5.28) and rearranging terms, we obtain $N_{0} \ll h_{\mathrm{ex}}$ and (5.18).
>
> Proof of item 2. From (1.36), $m_{0, \varepsilon}=1-\frac{\left|\log \varepsilon^{\prime}\right|}{2 h_{\mathrm{ex}}}$ hence using Proposition A. 1 we have $\left\|\nabla h_{0, \varepsilon}\right\|_{\infty}=h_{\mathrm{ex}}\left\|\nabla H_{m_{0, \varepsilon}}\right\|_{\infty} \leq C \sqrt{h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|}$. If $\left|N-N_{0}\right| \leq 1$ then from (5.12) we have $\left|m_{0, \varepsilon}-m_{\varepsilon, N}\right| \ll\left|\log \varepsilon^{\prime}\right| / h_{\mathrm{ex}}$ and therefore $m_{\varepsilon, N} \leq 1-\frac{\left|\log \varepsilon^{\prime}\right|}{h_{\mathrm{ex}}}$ for $\varepsilon$ small enough. Proposition A. 1 applied to $m_{\varepsilon, N}$ yields the same bound for $\nabla h_{\varepsilon, N}$, and (5.19) follows similarly from Proposition A. 1 using $m_{\varepsilon, N} \leq 1-\frac{\left|\log \varepsilon^{\prime}\right|}{h_{\mathrm{ex}}}$.
>
> Proof of item 3. First note that if $h_{\mathrm{ex}} /|\log \varepsilon|$ is bounded above as $\varepsilon \rightarrow 0$ then $|\log \varepsilon| \sim$ $\left|\log \varepsilon^{\prime}\right|$ hence $h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right|$ is bounded as well. Moreover, since $\left|\log \varepsilon^{\prime}\right| \leq|\log \varepsilon|$, if $h_{\mathrm{ex}} /|\log \varepsilon| \geq$ $\alpha>\lambda_{\Omega}$ then $h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right| \geq \alpha$ hence if $h_{\mathrm{ex}} /|\log \varepsilon|$ belongs to a compact subset $K$ of $\left(\lambda_{\Omega},+\infty\right)$, then $h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right|$ belong to a (different) compact subset $K^{\prime}$ of $\left(\lambda_{\Omega},+\infty\right)$. But, from (1.36), if this is the case then $m_{0, \varepsilon}$ belongs to a compact subset $\tilde{K}$ of $\left(\underline{h}_{0}, 1\right)$. Then from (5.12) and if $\varepsilon$ is small enough the same is true of $m_{\varepsilon, N}$, and the result follows from Proposition A. 1 applied to $m_{\varepsilon, N}$.
>
> Proof of items 4,5. This is again Proposition A.1. Indeed $h_{\mathrm{ex}} /|\log \varepsilon| \rightarrow \lambda_{\Omega}$ implies that $m_{0, \varepsilon} \rightarrow \underline{h}_{0}=1-\frac{1}{2 \lambda_{\Omega}}$ hence $\lim _{\varepsilon \rightarrow 0} m_{\varepsilon, N}=\underline{h}_{0}$ and (A.7) holds, and for any $\delta, M>0$, (A.8) also if $\varepsilon$ is small enough. It is easy to check using (5.12), (1.36) and (A.3) that (A.7) implies (5.23), and (5.22) is (A.8) since $h_{\varepsilon, N}-\min _{\Omega} h_{\varepsilon, N}=h_{\mathrm{ex}}\left(H_{m_{\varepsilon, N}}-m_{\varepsilon, N}\right)$.
>
> To prove (5.24) we distinguish the case $m_{\varepsilon, N} \rightarrow \underline{h}_{0}$ from the case where $m_{\varepsilon, N}$ is bounded away from $\underline{h}_{0}$. In the latter and using Proposition A.1, $\left|\omega_{\varepsilon, N}\right|$ is bounded away from 0 and
>
> $$
> \frac{\left|\left\{x \mid d\left(x,\left(\omega_{\varepsilon}^{\prime}\right)^{c}\right)>R\right\}\right|}{\left|\omega_{\varepsilon}^{\prime}\right|}=\frac{\left|\omega_{R}\right|}{\left|\omega_{\varepsilon}\right|}, \quad \text { where } \omega_{R}=\left\{x \mid d\left(x, \omega_{\varepsilon}^{c}\right)>R \ell_{\varepsilon}\right\} .
> $$
>
> Since $R \ell_{\varepsilon} \rightarrow 0$ we have $\left|\omega_{R}\right|-\left|\omega_{\varepsilon}\right| \rightarrow 0$, proving (5.24) in this case. If $m_{\varepsilon, N} \rightarrow \underline{h}_{0}$ then $m_{0, \varepsilon} \rightarrow \underline{h}_{0}$, i.e. $h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right| \rightarrow \lambda_{\Omega}$, or equivalently $h_{\mathrm{ex}} /|\log \varepsilon| \rightarrow \lambda_{\Omega}$. Then $L_{\varepsilon} \gg \ell_{\varepsilon}$ and therefore, using (5.22),
>
> $$
> \left\{d\left(x, \omega_{Q}{ }^{c}\right)>\delta L_{\varepsilon}\right\} \subset \omega_{R} \subset\left\{d\left(x, \omega_{Q}\right)<\delta L_{\varepsilon}\right\}
> $$
>
> holds for any $R, \delta>0$ if $\varepsilon$ is small enough. It follows, since $\left|\omega_{Q}\right|=L_{\varepsilon}^{2}$, that
>
> $$
> \left|\omega_{R}\right| \sim\left|\omega_{Q}\right|
> $$
>
> as $\varepsilon \rightarrow 0$ for any $R>0$, which implies in particular (5.24).
>
> Proof of item 6. Combining (5.9) with (5.13) it follows that
>
> $$
> \left|G_{\varepsilon}^{N}-G_{\varepsilon}^{N_{0}}\right|=\left|\int_{N_{0}}^{N} 2 \pi h_{\mathrm{ex}}\left(m-m_{0, \varepsilon}\right)\right| \leq \frac{2 \pi h_{\mathrm{ex}}}{N_{0}}
> $$
>
> where we have used the fact that $N \mapsto m$ is increasing and $\left|N-N_{0}\right| \leq 1$. The upper bound part of (5.26) follows from (5.25) by noting that
>
> $$
> \left|\log \varepsilon^{\prime}\right| \int \mu_{0, \varepsilon}+\left\|h_{0, \varepsilon}-h_{\mathrm{ex}}\right\|_{H^{1}}^{2} \leq|\Omega|\left|\log \varepsilon^{\prime}\right|,
> $$
>
> which follows from the minimality of $H_{m_{0, \varepsilon}}$ in (5.1), using 1 as a test function. Finally, for the lower bound part of (5.26) we note that from (5.19)
>
> $$
> \begin{aligned}
> \left|\log \varepsilon^{\prime}\right| \int \mu_{0, \varepsilon}+\left\|h_{0, \varepsilon}-h_{\mathrm{ex}}\right\|_{H^{1}}^{2} & \geq\left|\log \varepsilon^{\prime}\right|\left|\omega_{0, \varepsilon}\right| m_{0, \varepsilon} \\
> & \geq\left|\log \varepsilon^{\prime}\right|\left(|\Omega|-C \sqrt{\frac{\left|\log \varepsilon^{\prime}\right|}{h_{\mathrm{ex}}}}\right)\left(1-\frac{\left|\log \varepsilon^{\prime}\right|}{2 h_{\mathrm{ex}}}\right) \\
> & \geq\left|\log \varepsilon^{\prime}\right||\Omega|+o\left(h_{\mathrm{ex}}\right),
> \end{aligned}
> $$
>
> if $h_{\mathrm{ex}} \gg|\log \varepsilon|^{4}$. $\square$



**Remark 5.7**. In (5.18), we have recovered the formula (9.88) from \[SS4\].

### 5.5 A priori bounds

**Lemma 5.8**. If ( $u_{\varepsilon}, A_{\varepsilon}$ ) minimizes $G_{\varepsilon}$ then

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq C h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right| .
$$

Moreover, for any $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ satisfying (5.29) we have, if $N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}$,

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)=G_{\varepsilon}^{N}+F_{\varepsilon}\left(u_{\varepsilon}, A_{1, \varepsilon}\right)+o(N),
$$

where $F_{\varepsilon}$ is defined in (5.8).

> [!proof]- Proof
> The a priori bound (5.29) is a consequence of the upper bound in Theorem 7, see Corollary 7.1. For the other relation we observe that, since $\nabla h_{\varepsilon, N}$ is supported in $\Omega \backslash \omega_{\varepsilon}$, it follows from (5.20)-(5.19) that
>
> $$
> \int_{\Omega}\left|\nabla h_{\varepsilon, N}\right|^{4} \leq C h_{\mathrm{ex}}{ }^{3 / 2}\left|\log \varepsilon^{\prime}\right|^{5 / 2} .
> $$
>
> We then claim that
>
> $$
> \int_{\Omega}\left(1-|u|^{2}\right)\left|\nabla h_{\varepsilon, N}\right|^{2}=o\left(h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|\right) .
> $$
>
> Indeed we have $\int_{\Omega}\left(1-|u|^{2}\right)^{2} \leq \varepsilon^{2} G_{\varepsilon}(u, A) \leq C \varepsilon^{2} h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|$. Applying the Cauchy-Schwarz inequality, it follows from (5.31) that
>
> $$
> \int_{\Omega}\left(1-|u|^{2}\right)\left|\nabla h_{\varepsilon, N}\right|^{2} \leq C \varepsilon \sqrt{h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|\left\|\nabla h_{\varepsilon, N}\right\|_{L^{4}}^{2} \leq C \varepsilon h_{\mathrm{ex}}{ }^{5 / 4}\left|\log \varepsilon^{\prime}\right|^{7 / 4}} .
> $$
>
> If $h_{\mathrm{ex}} \leq C|\log \varepsilon|$ this is $o(1)$ hence $o(N)$. If $|\log \varepsilon| \ll h_{\mathrm{ex}} \ll 1 / \varepsilon^{2}$ then $h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right| \sim h_{\mathrm{ex}}|\Omega|$ and this is also $o\left(h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|\right)$. (5.32) is proven, since we recall that $2 \pi N=m_{\varepsilon, N} h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|$ with (5.2). Then (5.30) follows from (5.7). $\square$



We also note some consequences of the second Ginzburg-Landau equation (1.47).

**Lemma 5.9**. Assume that ( $u_{\varepsilon}, A_{\varepsilon}$ ) satisfies (1.47). Then, letting $A_{1, \varepsilon}=A_{\varepsilon}-\nabla^{\perp} h_{\varepsilon, N}$ and $j_{1, \varepsilon}=j\left(u_{\varepsilon}, A_{1, \varepsilon}\right)$, we have

$$
\begin{gathered}
\left\|\operatorname{div} j_{1, \varepsilon}\right\|_{H^{-1}(\Omega)}=o(N) \\
\left\|\operatorname{curl} j_{1, \varepsilon}-\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)+\operatorname{curl} A_{1, \varepsilon}\right\|_{H^{-1}(\Omega)}=o(N) .
\end{gathered}
$$

> [!proof]- Proof
> By definition of $j_{1, \varepsilon}$ and $A_{1, \varepsilon}$ we have $j_{1, \varepsilon}=\left(i u_{\varepsilon}, \nabla_{A_{\varepsilon}} u_{\varepsilon}\right)-\left|u_{\varepsilon}\right|^{2} \nabla^{\perp} h_{\varepsilon, N}$. It follows that $\operatorname{div} j_{1, \varepsilon}=\operatorname{div}\left(i u_{\varepsilon}, \nabla_{A_{\varepsilon}} u_{\varepsilon}\right)+\operatorname{div}\left(\left(1-\left|u_{\varepsilon}\right|^{2}\right) \nabla^{\perp} h_{\varepsilon, N}\right)$. If (1.47) is satisfied then $\operatorname{div}\left(i u_{\varepsilon}, \nabla_{A_{\varepsilon}} u_{\varepsilon}\right)=0$ and $\operatorname{div} j_{1, \varepsilon}=\operatorname{div}\left(\left(1-\left|u_{\varepsilon}\right|^{2}\right) \nabla^{\perp} h_{\varepsilon, N}\right)$. On the other hand, combining (5.32) with $\left|u_{\varepsilon}\right| \leq 1$ we find
>
> $$
> \int_{\Omega}\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}\left|\nabla h_{\varepsilon, N}\right|^{2}=o(N) .
> $$
>
> It follows that
>
> $$
> \left\|\operatorname{div} j_{1, \varepsilon}\right\|_{H^{-1}(\Omega)}=o(\sqrt{N}) .
> $$
>
> By direct calculation we have $\mu\left(u_{\varepsilon}, A_{1, \varepsilon}\right)-\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)=\operatorname{curl}\left(\left(\left|u_{\varepsilon}\right|^{2}-1\right) \nabla^{\perp} h_{\varepsilon, N}\right)$ and since $\mu\left(u, A_{1, \varepsilon}\right)=\operatorname{curl} j_{1, \varepsilon}+\operatorname{curl} A_{1, \varepsilon}$, (5.33) follows again from (5.34). $\square$



## 6 Proof of Theorem 4, lower bound

In this section we state the key result from \[SS3\] which we need in order to apply the framework of Section 2 to the minimization of the Ginzburg-Landau functional as explained in Section 1.8. In paragraphs 2 (resp. paragraph 3) we use it to derive the lower bound part of Theorems 4, 5 in the case of moderate (resp. high) applied fields. In paragraph 4 we prove Theorems 4 and 5 assuming the upper bound of Theorem 7, proven in Section 7.

### 6.1 Mass displacement

There are two problems which arise when trying to apply the abstract scheme described in Section 2 to the Ginzburg-Landau energy. The first, and less problematic one, is that $F_{\varepsilon}$ is not translation invariant. Indeed $\mathbf{1}_{\omega_{\varepsilon}^{\prime}}$ and $\zeta_{\varepsilon}^{\prime}$ are constant only in the subdomain $\omega_{\varepsilon}^{\prime}$. Therefore we need to reduce to integrating on $\omega_{\varepsilon}^{\prime}$ rather than $\Omega_{\varepsilon}^{\prime}$.

The second, more delicate problem, is that the integrand in $F_{\varepsilon}$ is not positive, and not even expected to be bounded below uniformly as $\varepsilon \rightarrow 0$ : Each vortex creates in $F_{\varepsilon}$ two terms which get infinitely large as $\varepsilon \rightarrow 0$ and which balance each other. To capture the difference in the limit we need to absorb the negative part in the positive part to obtain an essentially positive integrand (this will by the way solve in essence the first issue). Note that the cancellation is not a pointwise cancellation of the different terms: While the negative contribution is very concentrated near each vortex, the positive one is more spread out.

The method, introduced in \[SS3\] is the same that we used in Proposition 4.9 in a simpler setting, so the reader can refer to that section for an idea of it.

Let us denote the free energy functional

$$
G_{\varepsilon}^{0}(u, A)=\int_{\Omega_{\varepsilon}} e_{\varepsilon}, \quad e_{\varepsilon}=\frac{1}{2}\left|\nabla_{A} u\right|^{2}+\frac{1}{2}(\operatorname{curl} A)^{2}+\frac{1}{4 \varepsilon^{2}}\left(1-|u|^{2}\right)^{2},
$$

where $\Omega_{\varepsilon}$ is a smooth domain depending on $\varepsilon$ and large as $\varepsilon \rightarrow 0$. We now state the result of \[SS3\] for the sake of completeness. It contains (in a slightly different form) Theorems 1 and 2, as well as Corollary 1.1 of \[SS3\].

First, $f_{+}$and $f_{-}$will denote the positive and negative parts of a function or measure, both being positive functions or measures. If $f$ and $g$ are two measures, we will write $f \leq g$ in the sense of measures to mean that $g-f$ is a positive measure.

For any set $E$ in the plane, $\widehat{E}$ will denote the 1-tubular neighborhood of $E$ in $\Omega_{\varepsilon}$ i.e.

$$
\widehat{E}=\left\{x \in \Omega_{\varepsilon}, \operatorname{dist}(x, E) \leq 1\right\} .
$$

This way

$$
\widehat{\partial \Omega_{\varepsilon}}=\left\{x \in \Omega_{\varepsilon}, \operatorname{dist}\left(x, \partial \Omega_{\varepsilon}\right) \leq 1\right\} .
$$

For any function $v$ on $\Omega_{\varepsilon}$ we denote (notice the absolute value)

$$
\widehat{v}(x)=\sup _{y \in B(x, 1) \cap \Omega_{\varepsilon}}|v(y)| .
$$

Note that here the choice of the number 1 is arbitrary.

Theorem 6 (\[SS3\]). Let $\left\{\Omega_{\varepsilon}\right\}_{\varepsilon>0}$ be a family of bounded open sets in $\mathbb{R}^{2}$. Assume that $\left\{\left(u_{\varepsilon}, A_{\varepsilon}\right)\right\}_{\varepsilon}$, where $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ is defined over $\Omega_{\varepsilon}$, satisfies for some $0<\beta<1$ small enough

$$
G_{\varepsilon}^{0}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq \varepsilon^{-\beta} .
$$

Then for any small enough $\varepsilon$, there exists a measure $g_{\varepsilon}$ defined over $\Omega_{\varepsilon}$ and a measure $\nu_{\varepsilon}$ depending only on $u_{\varepsilon}$ of the form $2 \pi \sum_{i} d_{i} \delta_{a_{i}}$ for some points $a_{i} \in \Omega_{\varepsilon}$ and some integers $d_{i}$ such that, $C$ denoting a generic constant independent of $\varepsilon$ : 1. We have

$$
\left\|\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)-\nu_{\varepsilon}\right\|_{\left(C_{0}^{0,1}\left(\Omega_{\varepsilon}\right)\right)^{*}} \leq C \sqrt{\varepsilon} G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right),
$$

- 2.  The following inequality holds

  

$$
-C \leq g_{\varepsilon} \leq e_{\varepsilon}+\frac{1}{2}|\log \varepsilon|\left(\nu_{\varepsilon}\right)_{-} .
$$

- 3.  For any measurable set $E \subset \Omega_{\varepsilon}$,

  

$$
\left(g_{\varepsilon}\right)_{-}(E) \leq C \frac{e_{\varepsilon}(\widehat{E})}{|\log \varepsilon|}, \quad\left(g_{\varepsilon}\right)_{+}(E) \leq C e_{\varepsilon}(\widehat{E}) .
$$

- 4.  Letting

  

$$
f_{\varepsilon}=e_{\varepsilon}-\frac{1}{2}|\log \varepsilon| \nu_{\varepsilon},
$$

  for every Lipschitz function $\xi$ vanishing on $\partial \Omega_{\varepsilon}$ and every $0<\eta \leq 1$ we have

  

$$
\int_{\Omega_{\varepsilon}} \xi d\left(f_{\varepsilon}-g_{\varepsilon}\right) \leq C \int_{\Omega_{\varepsilon}} \widehat{\nabla} \xi\left[d\left|\nu_{\varepsilon}\right|+(\beta+\eta) d\left(g_{\varepsilon}\right)_{+}+\frac{|\log \eta|^{2}}{\eta} d x\right]+C \int_{\widehat{\partial \Omega_{\varepsilon}}} \widehat{\xi} e_{\varepsilon} .
$$

- 5.  For any measurable set $E \subset \Omega_{\varepsilon}$ and every $0<\eta \leq 1$ we have

  

$$
\left|\nu_{\varepsilon}\right|(E) \leq C\left(\eta\left(g_{\varepsilon}\right)_{+}(\widehat{E})+\frac{1}{\eta}|\widehat{E}|+\frac{e_{\varepsilon}\left(\widehat{E} \cap \widehat{\partial \Omega_{\varepsilon}}\right)}{|\log \varepsilon|}\right), \quad\left|\nu_{\varepsilon}\right|(E) \leq C \frac{e_{\varepsilon}(\widehat{E})}{|\log \varepsilon|} .
$$

- 6.  Assuming $\left|u_{\varepsilon}\right| \leq 1$ in $\Omega_{\varepsilon}$, then for every ball $B_{R}$ of radius $R$ such that $B_{R+C} \subset \Omega_{\varepsilon}$ and every $p<2$,

  

$$
\int_{B_{R}}\left|j_{\varepsilon}\right|^{p} \leq C_{p}\left(\left(g_{\varepsilon}\right)_{+}\left(B_{R+C}\right)+R^{2}\right) .
$$

- 7.  Assume $\left|u_{\varepsilon}\right| \leq 1$, that dist $\left(0, \partial \Omega_{\varepsilon}\right) \rightarrow+\infty$ as $\varepsilon \rightarrow 0$ and that for any $R>0$

  

$$
\limsup _{\varepsilon \rightarrow 0} g_{\varepsilon}\left(\mathbf{U}_{R}\right)<+\infty,
$$

  where $\mathbf{U}_{R}$ is any family satisfying (1.4)-(1.5). Then, up to extraction of a subsequence and for any $p<2$, the vorticities $\left\{\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)\right\}_{\varepsilon}$ converge in $W_{\text {loc }}^{-1, p}\left(\mathbb{R}^{2}\right)$ to a measure $\nu$ of the form $2 \pi \sum_{p \in \Lambda} \delta_{p}$, where $\Lambda$ is a discrete subset of $\mathbb{R}^{2}$, the currents $\left\{j\left(u_{\varepsilon}, A_{\varepsilon}\right)\right\}_{\varepsilon}$ converge weakly in $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ to $j$, and the induced fields $\left\{\operatorname{curl} A_{\varepsilon}\right\}_{\varepsilon}$ converge weakly in $L_{\text {loc }}^{2}\left(\mathbb{R}^{2}\right)$ to $h$ which are such that

  

$$
\operatorname{curl} j=\nu-h, \quad \text { in } \mathbb{R}^{2} .
$$

- 8.  If we replace the assumption (6.13) by the stronger assumption

  

$$
\limsup _{\varepsilon \rightarrow 0} g_{\varepsilon}\left(\mathbf{U}_{R}\right)<C R^{2},
$$

  where $C$ is independent of $R$, then the limit $j$ of the currents satisfies, for any $p<2$,

  

$$
\limsup _{R \rightarrow+\infty} f_{\mathbf{U}_{R}}|j|^{p} d x<+\infty .
$$

  Moreover for every family $\chi_{\mathbf{U}_{R}}$ satisfying (1.3) we have

  

$$
\liminf _{\varepsilon \rightarrow 0} \int_{\mathbb{R}^{2}} \frac{\chi \mathbf{U}_{R}}{\left|\mathbf{U}_{R}\right|} d g_{\varepsilon} \geq\left(\frac{W\left(j, \chi_{\mathbf{U}_{R}}\right)}{\left|\mathbf{U}_{R}\right|}+\frac{1}{2} \int_{\mathbf{U}_{R}} h^{2}+\frac{\gamma}{2 \pi} f_{\mathbf{U}_{R}} h\right)+o_{R}(1),
$$

  where $\gamma$ is the constant in (1.52) and $o_{R}(1)$ is a function tending to 0 as $R \rightarrow+\infty$.

The main point is that $g_{\varepsilon}$ is a modification of $f_{\varepsilon}=e_{\varepsilon}-\frac{1}{2}|\log \varepsilon| \nu_{\varepsilon}$ with a small error (measured by (6.5)) which, contrarily to $f_{\varepsilon}$, is bounded below according to item 2.

Now, using the notation of Section 5, we blow up at the scale $\ell_{\varepsilon}=\sqrt{h_{\mathrm{ex}}}$, letting $x^{\prime}=\ell_{\varepsilon} x$, $\varepsilon^{\prime}=\varepsilon / \ell_{\varepsilon}$, and

$$
u_{\varepsilon}^{\prime}\left(x^{\prime}\right)=u_{\varepsilon}(x), \quad A_{\varepsilon}^{\prime}\left(x^{\prime}\right)=\ell_{\varepsilon}\left(A_{\varepsilon}(x)-\nabla^{\perp} h_{\varepsilon, N}(x)\right) .
$$

Then we deduce from Theorem 6 applied in $\left\{\Omega_{\varepsilon}^{\prime}\right\}_{\varepsilon}$ to $\left\{\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)\right\}_{\varepsilon}$

**Proposition 6.1**. Assume that as $\varepsilon \rightarrow 0$

$$
\frac{h_{\mathrm{ex}}}{|\log \varepsilon|} \rightarrow \lambda \in\left[\lambda_{\Omega},+\infty\right], \quad \log |\log \varepsilon| \ll h_{\mathrm{ex}}-\lambda_{\Omega}|\log \varepsilon| \quad \text { and } \quad h_{\mathrm{ex}} \leq \frac{1}{\varepsilon^{\beta}},
$$

where $\beta$ is small enough, and that $G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq C h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|$. We also assume that (1.47) holds. Then there exists $N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}$such that there exist measures $\left\{g_{\varepsilon}^{\prime}\right\}_{\varepsilon}$ defined on $\Omega_{\varepsilon}^{\prime}$ satisfying the following four properties, for any family $\left\{\mathbf{U}_{R}\right\}_{R}$ of sets satisfying (1.4), (1.5) and any family of functions $\left\{\chi_{\mathbf{U}_{R}}\right\}_{R}$ satisfying (1.3).

- 1.  $g_{\varepsilon}^{\prime}$ is bounded below by a - not necessarily positive - constant $C$ independent of $\varepsilon$.

- 2.  Defining $F_{\varepsilon}^{\prime}$ as in (5.14) we have, writing $\omega_{\varepsilon}^{\prime}$ for $\omega_{\varepsilon, N}^{\prime}$ and letting $\tilde{\omega}_{\varepsilon}^{\prime}=\left\{x \mid d\left(x, \omega_{\varepsilon}^{\prime c}\right) \geq\right.$ $2\}$,

  

$$
\liminf _{\varepsilon \rightarrow 0} \frac{F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)-g_{\varepsilon}^{\prime}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)}{\left|\omega_{\varepsilon}^{\prime}\right|} \geq 0 .
$$

  and for any $1 \leq p<2$,

  

$$
\int_{\Omega_{\varepsilon}^{\prime}}\left|j_{\varepsilon}^{\prime}\right|^{p} \leq C_{p}\left(F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)+\left|\omega_{\varepsilon}^{\prime}\right|\right), \frac{1}{\ell_{\varepsilon}^{2}} \int_{\Omega_{\varepsilon}^{\prime}}\left|\operatorname{curl} A_{\varepsilon}^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right|^{2} \leq C\left(F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)+\left|\omega_{\varepsilon}^{\prime}\right|\right),
$$

  where $j_{\varepsilon}^{\prime}:=\left(i u_{\varepsilon}^{\prime}, \nabla_{A_{\varepsilon}^{\prime}} u_{\varepsilon}^{\prime}\right)$.

- 3.  If $\left\{x_{\varepsilon}^{\prime}\right\}_{\varepsilon}$ satisfies dist $\left(x_{\varepsilon}^{\prime},\left(\omega_{\varepsilon}^{\prime}\right)^{c}\right) \rightarrow+\infty$ and

  

$$
\forall R>0, \limsup _{\varepsilon \rightarrow 0} g_{\varepsilon}^{\prime}\left(x_{\varepsilon}^{\prime}+\mathbf{U}_{R}\right)<+\infty,
$$

  then, up to extraction of a subsequence, the translated vorticities $\left\{\mu_{\varepsilon}^{\prime}\left(x_{\varepsilon}^{\prime}+\cdot\right)\right\}_{\varepsilon}$ - where $\mu_{\varepsilon}^{\prime}:=\mu\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)$ - converge in $W_{\text {loc }}^{-1, p}\left(\mathbb{R}^{2}\right)$ to a measure $\nu$ of the form $2 \pi \sum_{p \in \Lambda} \delta_{p}$, where $\Lambda$ is a discrete subset of $\mathbb{R}^{2}$, and the translated currents $\left\{j_{\varepsilon}^{\prime}\left(x_{\varepsilon}^{\prime}+\cdot\right)\right\}_{\varepsilon}$ converge in $L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ for any $p<2$ to $j$ such that $\operatorname{div} j=0$ and $\operatorname{curl} j=\nu-m_{\lambda}$.

- 4.  If, in addition, we assume that there exists $C>0$ such that for any $R>0$

  

$$
\limsup _{\varepsilon \rightarrow 0} \frac{g_{\varepsilon}^{\prime}\left(x_{\varepsilon}^{\prime}+\mathbf{U}_{R}\right)}{\left|\mathbf{U}_{R}\right|}<C,
$$

  then $j \in \mathcal{A}_{m_{\lambda}}$ ( $\mathcal{A}_{m_{\lambda}}$ is defined in Definition 1.1) and

  

$$
\limsup _{R \rightarrow+\infty} f_{\mathbf{U}_{R}}|j|^{p} d x<+\infty,
$$

  and

  

$$
\liminf _{R \rightarrow \infty} \liminf _{\varepsilon \rightarrow 0} \frac{1}{\left|\mathbf{U}_{R}\right|} \int \chi \mathbf{U}_{R}\left(x-x_{\varepsilon}^{\prime}\right) d g_{\varepsilon}^{\prime}(x) \geq \limsup _{R \rightarrow \infty} \frac{W\left(j, \chi_{\mathbf{U}_{R}}\right)}{\left|\mathbf{U}_{R}\right|}+\frac{\gamma}{2 \pi} m_{\lambda} .
$$

> [!proof]- Proof of Proposition 6
> 1. We apply Theorem 6 to $\left\{\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)\right\}$ on $\Omega_{\varepsilon}^{\prime}$. First, we check that (6.2) holds. Since $A_{\varepsilon}^{\prime}\left(x^{\prime}\right)=\ell_{\varepsilon}\left(A_{\varepsilon}-\nabla^{\perp} h_{\varepsilon, N}\right)(x)$,
>
> $$
> \begin{aligned}
> G_{\varepsilon^{\prime}}^{0}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)=\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{\varepsilon}-\nabla^{\perp} h_{\varepsilon, N}} u_{\varepsilon}\right|^{2} & +\ell_{\varepsilon}^{2}\left(\operatorname{curl} A_{\varepsilon}-\Delta h_{\varepsilon, N}\right)^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}} \\
> & \leq 2 G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)+\int_{\Omega}\left|\nabla h_{\varepsilon, N}\right|^{2}+\frac{1}{h_{\mathrm{ex}}}\left|h_{\mathrm{ex}}+\mu_{\varepsilon, N}-h_{\varepsilon, N}\right|^{2},
> \end{aligned}
> $$
>
> using the fact that $-\Delta h_{\varepsilon, N}=\mu_{\varepsilon, N}-h_{\varepsilon, N}$. If $N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}$, then (5.25) implies that $\left\|h_{\mathrm{ex}}-h_{\varepsilon, N}\right\|_{H^{1}}^{2} \leq C h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|$, while
>
> $$
> \int_{\Omega} \frac{\mu_{\varepsilon, N}^{2}}{h_{\mathrm{ex}}}=\int_{\Omega} h_{\mathrm{ex}} m_{\varepsilon}^{2} \leq C h_{\mathrm{ex}} .
> $$
>
> Therefore, if $h_{\mathrm{ex}} \leq \varepsilon^{-\beta}$ and $G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq C h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|$, then $G_{\varepsilon^{\prime}}^{0}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \leq C \varepsilon^{-2 \beta}$ if $\varepsilon$ is small enough. We conclude by noting that if $h_{\mathrm{ex}} \leq \varepsilon^{-\frac{1}{2}}$ then $\varepsilon^{\prime} \leq \varepsilon^{3 / 4}$ hence if $\beta$ is small enough, Theorem 6 applies.
>
> It gives us a spread out density $\left(g_{\varepsilon}^{\prime}\right)_{0}$ of $e_{\varepsilon}^{\prime}$ and a measure $\nu_{\varepsilon}^{\prime}=2 \pi \sum_{i} d_{i} \delta_{a_{i}}$ depending only on $u_{\varepsilon}^{\prime}$, hence on $u_{\varepsilon}$, but not on our choice of $N$. Noting that $\frac{1}{2 \pi} \nu_{\varepsilon}^{\prime}\left(\Omega_{\varepsilon}^{\prime}\right)$ is an integer, we let
>
> $$
> \begin{cases}N=N_{0}^{+} & \text {if } \frac{1}{2 \pi} \nu_{\varepsilon}^{\prime}\left(\Omega_{\varepsilon}^{\prime}\right) \geq N_{0}^{+} \\ N=N_{0}^{-} & \text {if } \frac{1}{2 \pi} \nu_{\varepsilon}^{\prime}\left(\Omega_{\varepsilon}^{\prime}\right) \leq N_{0}^{-}\end{cases}
> $$
>
> and this is the choice of $N$ we make from now on. Testing $\mu\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)-\nu_{\varepsilon}^{\prime}$ against $\zeta_{\varepsilon}^{\prime}-c_{\varepsilon, N}$ which is in $C_{0}^{0,1}\left(\Omega_{\varepsilon}^{\prime}\right)$, we find, in view of (5.14)
>
> $$
> \begin{aligned}
> \left.F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)=\frac{1}{2} \int_{\Omega_{\varepsilon}^{\prime}}\left|\nabla_{A_{\varepsilon}^{\prime}} u_{\varepsilon}^{\prime}\right|^{2}+\frac{1}{\ell_{\varepsilon}^{2}} \right\rvert\, \operatorname{curl} & A_{\varepsilon}^{\prime}-\left.m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right|^{2}+\frac{\left(1-\left|u_{\varepsilon}^{\prime}\right|^{2}\right)^{2}}{2\left(\varepsilon^{\prime}\right)^{2}} \\
> & -\int_{\Omega_{\varepsilon}^{\prime}} \zeta_{\varepsilon}{ }^{\prime} d \nu_{\varepsilon}^{\prime}+c_{\varepsilon, N} \int_{\Omega_{\varepsilon}^{\prime}}\left(d \nu_{\varepsilon}^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right)+o(1)
> \end{aligned}
> $$
>
> Note that $m_{\varepsilon}\left|\omega_{\varepsilon}^{\prime}\right|=\mu_{\varepsilon, N}\left(\omega_{\varepsilon, N}\right)=2 \pi N$. But, from the choice (6.17), if $\frac{1}{2 \pi} \nu_{\varepsilon}^{\prime}\left(\Omega_{\varepsilon}^{\prime}\right) \geq N_{0}^{+}$then we have $N=N_{0}^{+} \geq N_{0}$ and thus $c_{\varepsilon, N} \geq 0$ by (5.4), hence
>
> $$
> c_{\varepsilon, N} \int_{\Omega_{\varepsilon}^{\prime}}\left(d \nu_{\varepsilon}^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right) \geq 2 \pi c_{\varepsilon, N}\left(N_{0}^{+}-N\right)=0 .
> $$
>
> If on the other hand $\frac{1}{2 \pi} \nu_{\varepsilon}^{\prime}\left(\Omega_{\varepsilon}^{\prime}\right) \leq N_{0}^{-}$then by (5.4) we have $c_{\varepsilon, N} \leq 0$ hence
>
> $$
> c_{\varepsilon, N} \int_{\Omega_{\varepsilon}^{\prime}}\left(d \nu_{\varepsilon}^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right) \geq 2 \pi c_{\varepsilon, N}\left(N_{0}^{-}-N\right)=0
> $$
>
> So in both cases, the last term in (6.18) is nonnegative and we are led to
>
> $$
> F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq \frac{1}{2} \int_{\Omega_{\varepsilon}^{\prime}}\left|\nabla_{A_{\varepsilon}^{\prime}} u_{\varepsilon}^{\prime}\right|^{2}+\frac{1}{\ell_{\varepsilon}^{2}}\left|\operatorname{curl} A_{\varepsilon}^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right|^{2}+\frac{\left(1-\left|u_{\varepsilon}^{\prime}\right|^{2}\right)^{2}}{2\left(\varepsilon^{\prime}\right)^{2}}-\int_{\Omega_{\varepsilon}^{\prime}} \zeta_{\varepsilon}^{\prime} d \nu_{\varepsilon}^{\prime}+o(1) .
> $$
>
> To the spread out density $\left(g_{\varepsilon}^{\prime}\right)_{0}$ we add
>
> $$
> \left(g_{\varepsilon}^{\prime}\right)_{1}=\frac{1}{\ell_{\varepsilon}^{2}}\left(\operatorname{curl} A_{\varepsilon}^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right)^{2}-\frac{1}{2}\left(\operatorname{curl} A_{\varepsilon}^{\prime}\right)^{2}
> $$
>
> and call the result $g_{\varepsilon}^{\prime}$. Using the notation (6.1) we may rewrite (6.19) as
>
> $$
> F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq \int_{\Omega_{\varepsilon}^{\prime}} e_{\varepsilon}^{\prime}+\left(g_{\varepsilon}^{\prime}\right)_{1}-\int_{\Omega_{\varepsilon}^{\prime}} \zeta_{\varepsilon}^{\prime} d \nu_{\varepsilon}^{\prime}+o(1) .
> $$
>
> We now check that $g_{\varepsilon}^{\prime}$ satisfies the required properties. Since $m_{\varepsilon} \in(0,1]$ we have that $\left(g_{\varepsilon}^{\prime}\right)_{1}$ is bounded below by a universal constant if, for instance, $\ell_{\varepsilon}<1 / 2$, which is true for small $\varepsilon$ since $\lim _{\varepsilon \rightarrow 0} \ell_{\varepsilon}=0$.
>
> - 1.  Since $\left(g_{\varepsilon}^{\prime}\right)_{0}$ and $\left(g_{\varepsilon}^{\prime}\right)_{1}$ are both bounded below by a constant independent of $\varepsilon^{\prime}$, so is $g_{\varepsilon}^{\prime}$.
>
> - 2.  Item 2 will be proven in full below. We prove here the case $\lambda_{\Omega}<\lambda<+\infty$, which is technically simpler. Using $f_{\varepsilon}^{\prime}=e_{\varepsilon}^{\prime}-\frac{1}{2}\left|\log \varepsilon^{\prime}\right| \nu_{\varepsilon}^{\prime}$, rewrite (6.20) as
>
>   
>
> $$
> F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq \int_{\Omega_{\varepsilon}^{\prime}} \xi d f_{\varepsilon}^{\prime}+\int_{\Omega_{\varepsilon}^{\prime}}(1-\xi) e_{\varepsilon}^{\prime}+\int_{\Omega_{\varepsilon}^{\prime}}\left(g_{\varepsilon}^{\prime}\right)_{1}+o(1),
> $$
>
>   where $\xi=2 \zeta_{\varepsilon}{ }^{\prime} /\left|\log \varepsilon^{\prime}\right|$. Then, from (6.5) applied to $-\xi$ and since from (5.17), we have $\xi=1$ on $\omega_{\varepsilon}^{\prime}$, it follows that
>
>   
>
> $$
> \int_{\Omega_{\varepsilon}^{\prime}} \xi d f_{\varepsilon}^{\prime} \geq \int_{\Omega_{\varepsilon}^{\prime}} \xi d\left(g_{\varepsilon}^{\prime}\right)_{0}-\|\nabla \xi\|_{\infty} \int_{\widehat{\Omega_{\varepsilon}^{\prime} \mid \omega_{\varepsilon}^{\prime}}} d\left(\left|\nu_{\varepsilon}^{\prime}\right|+\left(g_{\varepsilon}^{\prime}\right)_{0}^{+}\right)
> $$
>
>   Since again $\xi=1$ on $\omega_{\varepsilon}^{\prime}$, we may write
>
>   
>
> $$
> \int \xi d\left(g_{\varepsilon}^{\prime}\right)_{0}=\left(g_{\varepsilon}^{\prime}\right)_{0}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)+\int_{\Omega_{\varepsilon}^{\prime} \backslash \tilde{\omega}_{\varepsilon}^{\prime}} \xi d\left(g_{\varepsilon}^{\prime}\right)_{0}^{+}-\int_{\Omega_{\varepsilon}^{\prime} \backslash \tilde{\omega}_{\varepsilon}} \xi d\left(g_{\varepsilon}^{\prime}\right)_{0}^{-}
> $$
>
>   Let $A=\widehat{\Omega_{\varepsilon}^{\prime} \backslash \omega_{\varepsilon}^{\prime}} \cap\{\xi>1 / 2\}$. Since, from (5.17), $\|\nabla \xi\|_{\infty} \leq C \ell_{\varepsilon}$, we have $\widehat{A} \subset \tilde{A}:=$ $\{\xi>1 / 4\} \backslash \tilde{\omega}_{\varepsilon}^{\prime}$ if $\varepsilon$ is small enough. Using (6.6) with $\eta=1$ we deduce that
>
>   
>
> $$
> \left|\nu_{\varepsilon}^{\prime}\right|\left(\widehat{\Omega_{\varepsilon}^{\prime} \backslash \omega_{\varepsilon}^{\prime}} \cap\{\xi>1 / 2\}\right) \leq C\left(g_{\varepsilon}^{\prime}\right)_{0}^{+}(\tilde{A})+C\left|\Omega_{\varepsilon}^{\prime}\right| \leq C \int_{\Omega_{\varepsilon}^{\prime} \tilde{\omega}_{\varepsilon}^{\prime}} \xi d\left(g_{\varepsilon}^{\prime}\right)_{0}^{+}+C h_{\mathrm{ex}} .
> $$
>
>   The same bound is trivially true for $\left(g_{\varepsilon}^{\prime}\right)_{0}^{+}\left(\widehat{\Omega_{\varepsilon}^{\prime} \backslash \omega_{\varepsilon}^{\prime}} \cap\{\xi>1 / 2\}\right)$. On the other hand, letting $B=\widehat{\Omega_{\varepsilon}^{\prime} \backslash \omega_{\varepsilon}^{\prime}} \cap\{\xi \leq 1 / 2\}$, we have $\xi<2 / 3$ on $\widehat{B}$ if $\varepsilon$ is small enough, therefore using (6.6) we find that
>
>   
>
> $$
> \left|\nu_{\varepsilon}^{\prime}\right|\left(\widehat{\Omega_{\varepsilon}^{\prime} \backslash \omega_{\varepsilon}^{\prime}} \cap\{\xi \leq 1 / 2\}\right) \leq C e_{\varepsilon}(\{\xi<2 / 3\}) \leq C \int(1-\xi) e_{\varepsilon}^{\prime},
> $$
>
> > [!note]- Source note
> > ${ }^{1}$ At this point we could also choose $N$ to be $\frac{1}{2 \pi} \nu_{\varepsilon}^{\prime}\left(\Omega_{\varepsilon}^{\prime}\right)$ i.e. the total degree of $u_{\varepsilon}$. Then the term in factor of $c_{\varepsilon, N}$ in (6.18) is 0, and we still have (6.19). We may then proceed with an unchanged proof of the lower bound with that $N$. Alternatively, we may analyse further the positive term $c_{\varepsilon, N} \int_{\Omega_{\varepsilon}^{\prime}}\left(d \nu_{\varepsilon}^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right)$ that has been discarded.
>
> and the same bound is true for $\left(g_{\varepsilon}^{\prime}\right)_{0}^{+}\left(\widehat{\Omega_{\varepsilon}^{\prime} \backslash \omega_{\varepsilon}^{\prime}} \cap\{\xi>1 / 2\}\right)$, using (6.4). We have thus obtained that the negative terms in the right-hand side of (6.22) can be absorbed (since $\|\nabla \xi\|_{\infty} \leq C \ell_{\varepsilon}=o(1)$ ) in the positive terms of (6.21) and (6.23). There remains to absorb the negative term of the right-hand side of (6.23). Moreover for any $n>0$ and letting $A_{n}=\{\xi>1-1 / n\}$ we have if $\varepsilon$ is small enough that $\widehat{A_{n}^{c}} \subset A_{2 n}^{c}$ and $C /|\log \varepsilon|<1 / 4 n$. Thus, splitting into $A_{n}$ and $A_{n}^{c}$, and using the fact that $\left(g_{\varepsilon}^{\prime}\right)_{0}^{-} \leq C$ and (6.4) we have
>
> $$
> \int_{\Omega_{\varepsilon}^{\prime} \backslash \tilde{\omega}_{\varepsilon}} \xi d\left(g_{\varepsilon}^{\prime}\right)_{0}^{-} \leq \frac{C}{|\log \varepsilon|} e_{\varepsilon}^{\prime}\left(A_{2 n}^{c}\right)+\left(g_{\varepsilon}^{\prime}\right)_{0}^{-}\left(A_{n} \backslash \tilde{\omega}_{\varepsilon}\right) \leq \frac{1}{2} \int(1-\xi) e_{\varepsilon}^{\prime}+C\left|A_{n} \backslash \tilde{\omega}_{\varepsilon}\right| .
> $$
>
> Using the fact that $\|\nabla \xi\|_{\infty}=o(1)$, and the fact that $\left(g_{\varepsilon}^{\prime}\right)_{1} \geq 0$ outside $\omega_{\varepsilon}^{\prime}$ and is bounded below by $-C$ in $\omega_{\varepsilon}^{\prime} \backslash \tilde{\omega}_{\varepsilon}^{\prime}$ we deduce from (6.21)-(6.26) that for any $n>0$
>
> $$
> F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq\left(g_{\varepsilon}^{\prime}\right)_{0}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)+\left(g_{\varepsilon}^{\prime}\right)_{1}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)-C\left|A_{n} \backslash \tilde{\omega}_{\varepsilon}\right|+o(|\log \varepsilon|) .
> $$
>
> Then (6.11) follows by dividing by $\left|\omega_{\varepsilon}^{\prime}\right|$ and taking the limit first as $\varepsilon \rightarrow 0$ and then as $n \rightarrow+\infty$, noting that from (5.15), (5.3), (1.36), we have
>
> $$
> A_{n} \backslash \tilde{\omega}_{\varepsilon}=\left\{x \in \omega_{\varepsilon}^{\prime} \mid d\left(x, \omega_{\varepsilon}^{\prime c}\right)<2\right\} \cup\left\{x \in \omega_{\varepsilon}^{\prime} \left\lvert\, m_{\varepsilon, N}<\frac{h_{\varepsilon, N}\left(\ell_{\varepsilon} x\right)}{h_{\mathrm{ex}}}<m_{\varepsilon, N}+\frac{\left|\log \varepsilon^{\prime}\right|}{2 n}\right.\right\}
> $$
>
> and thus - using Lemma 5.6, (5.21) - that $\limsup _{\varepsilon \rightarrow 0} \frac{\left|A_{n}\right| \tilde{\omega}_{\varepsilon} \mid}{|\log \varepsilon|}$ tends to 0 as $n \rightarrow+\infty$. 3. For notational simplicity, we assume $x_{\varepsilon}^{\prime}=0$. Since $\left(g_{\varepsilon}^{\prime}\right)_{1}$ is bounded below, $\int_{\mathbf{U}_{R}} g_{\varepsilon}^{\prime}$ being bounded above independently of $\varepsilon$ for any $R>0$ implies that the same is true for $\int_{\mathbf{U}_{R}}\left(g_{\varepsilon}^{\prime}\right)_{0}$ hence (6.7) is satisfied and from item 7 in Theorem 6 we deduce the convergence of the currents (locally weak $L^{p}$ ), vorticities $\left(W_{\text {loc }}^{-1, p}\right)$ and fields (weak $L_{\text {loc }}^{2}$ ) to $j, \nu$ and $h$ satisfying curl $j=\nu-h$. Since we assume (1.47) we have $\operatorname{div} j\left(u_{\varepsilon}, A_{\varepsilon}\right)=0$. But a direct computation (see Lemma 5.9) gives $\operatorname{div} j_{1, \varepsilon}=\operatorname{div} j\left(u_{\varepsilon}, A_{\varepsilon}\right)+\operatorname{div}((1-$ $\left.\left.\left|u_{\varepsilon}\right|^{2}\right) \nabla^{\perp} h_{\varepsilon, N}\right)=0$ in $\omega_{\varepsilon, N}$ since $\nabla h_{\varepsilon, N}=0$ in $\omega_{\varepsilon, N}$. At the blown-up scale this means that when $d\left(0,\left(\omega_{\varepsilon}^{\prime}\right)^{c}\right) \rightarrow+\infty$, we have for any $R>0$ and $\varepsilon$ small enough div $j_{\varepsilon}^{\prime}=0$ in $B_{R}$. We deduce that div $j_{\varepsilon}^{\prime} \rightarrow 0$ strongly in $W_{\text {loc }}^{-1, p}\left(\mathbb{R}^{2}\right)$ and thus div $j=0$. Since $\operatorname{curl} j_{\varepsilon}^{\prime}=\mu_{\varepsilon}^{\prime}+\operatorname{curl} A_{\varepsilon}^{\prime}$ we also have that $\operatorname{curl} j_{\varepsilon}^{\prime}$ is compact in $W_{\operatorname{loc}}^{-1, p}\left(\mathbb{R}^{2}\right)$ for $p<2$. It follows that $j_{\varepsilon}^{\prime}$ is compact in $L_{\text {loc }}^{p}$ and the convergence of $j_{\varepsilon}^{\prime}$ is strong. Moreover we have
>
> $$
> \limsup _{\varepsilon \rightarrow 0} f_{\mathbf{U}_{R}}\left(\frac{1}{\ell_{\varepsilon}^{2}}\left(\operatorname{curl} A_{\varepsilon}^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right)^{2}-\frac{1}{2}\left(\operatorname{curl} A_{\varepsilon}^{\prime}\right)^{2}\right)<+\infty
> $$
>
> for every $R>0$, from which we easily deduce that the limit $h$ of {curl $\left.A_{\varepsilon}^{\prime}\right\}_{\varepsilon}$ is equal to $m_{\lambda}$, where $\lambda \in\left[\lambda_{\Omega},+\infty\right]$ is the limit of $h_{\mathrm{ex}} /|\log \varepsilon|$. Indeed under the hypothesis $d\left(0,\left(\omega_{\varepsilon}^{\prime}\right)^{c}\right) \rightarrow+\infty$, we have $m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\left(x_{\varepsilon}^{\prime}+\cdot\right) \rightarrow m_{\lambda}$ locally from (5.12). We thus have $\operatorname{curl} j=\nu-m_{\lambda}$. 4. Again we assume $x_{\varepsilon}^{\prime}=0$. The hypothesis that $\limsup _{\varepsilon \rightarrow 0} f_{\mathbf{U}_{R}} g_{\varepsilon}^{\prime}$ is bounded above independently of $R$ implies as above that the same is true for $\lim \sup _{\varepsilon \rightarrow 0} f_{\mathbf{U}_{R}}\left(g_{\varepsilon}^{\prime}\right)_{0}$.
>
> Then item 8 of Theorem 6 applies and we obtain (6.8), hence (6.15), and from (6.9) we get
>
> $$
> \liminf _{\varepsilon \rightarrow 0} \int \frac{\chi_{\mathbf{U}_{R}}}{\left|\mathbf{U}_{R}\right|} d\left(g_{\varepsilon}^{\prime}\right)_{0} \geq \frac{W\left(j, \chi_{\mathbf{U}_{R}}\right)}{\left|\mathbf{U}_{R}\right|}+\frac{1}{2} \int_{\mathbf{U}_{R}} m_{\lambda}^{2}+\frac{\gamma}{2 \pi} \int_{\mathbf{U}_{R}} m_{\lambda}+o_{R}(1),
> $$
>
> where $\lim _{R \rightarrow+\infty} o_{R}(1)=0$. On the other hand (6.27) implies that curl $A_{\varepsilon}^{\prime} \rightarrow m_{\lambda}$ locally strongly in $L^{2}$, hence
>
> $$
> \liminf _{\varepsilon \rightarrow 0} \int \frac{\chi \mathbf{U}_{R}}{\left|\mathbf{U}_{R}\right|} d\left(g_{\varepsilon}^{\prime}\right)_{1} \geq-\frac{1}{2} m_{\lambda}^{2}
> $$
>
> Together with (6.28), this proves (6.16). To prove that $j \in \mathcal{A}_{m_{\lambda}}$ we integrate $\operatorname{curl} j=\nu-m_{\lambda}$ over $B_{R+t}$ and $B_{R-t}$ to obtain
>
> $$
> \pi m_{\lambda}(R-t)^{2}+\int_{\partial B_{R-t}} j \cdot \tau=\nu\left(B_{R-t}\right) \leq \nu\left(B_{R}\right) \leq \nu\left(B_{R+t}\right)=\pi m_{\lambda}(R+t)^{2}+\int_{\partial B_{R+t}} j \cdot \tau .
> $$
>
> Then, a mean-value argument and (6.15), with $p=1$, allow to deduce the existence of $t \in[0, \sqrt{R}]$ such that
>
> $$
> \int_{\partial B_{R-t} \cup \partial B_{R-t}}|j| \leq C R^{3 / 2}
> $$
>
> and we deduce that $\nu\left(B_{R}\right) \sim \pi m_{\lambda} R^{2}$ as $R \rightarrow+\infty$, and so $j \in \mathcal{A}_{m_{\lambda}}$. $\square$



It remains to prove item 2 in all generality using Theorem 6.

Proof of item 2 in Proposition 6.1 in the general case. Recall that from its definition (5.15), $\zeta_{\varepsilon}^{\prime}$ achieves its maximum $\frac{1}{2}\left|\log \varepsilon^{\prime}\right|$ on $\omega_{\varepsilon}^{\prime}$, and is equal to $c_{\varepsilon, N}$ on $\partial \Omega_{\varepsilon}^{\prime}$. Thus

$$
\xi=2 \frac{\zeta_{\varepsilon}^{\prime}}{\left|\log \varepsilon^{\prime}\right|}
$$

achieves its maximum 1 on $\omega_{\varepsilon}^{\prime}$ and its minimum $c_{\varepsilon, N} /\left|\log \varepsilon^{\prime}\right|$, which from (5.12) is $o(1)$, on $\partial \Omega_{\varepsilon}^{\prime}$.

We let

$$
E_{1}=\left\{x \in \Omega_{\varepsilon}^{\prime}, \xi>1-\delta\right\}, \quad E_{2}=\left\{x \in \Omega_{\varepsilon}^{\prime}, \xi>1-2 \delta\right\},
$$

and recall that

$$
\tilde{\omega}_{\varepsilon}^{\prime}=\left\{x \in \omega_{\varepsilon}^{\prime}, \operatorname{dist}\left(x,\left(\omega_{\varepsilon}^{\prime}\right)^{c}\right) \geq 2\right\} .
$$

We will need the following lemma.

**Lemma 6.2**. For any $M>0$ and $\varepsilon$ small enough there exist $\delta>0$ such that

$$
\delta>\frac{M}{\left|\log \varepsilon^{\prime}\right|}, \quad \widehat{E}_{1} \subset E_{2}, \quad\left|\tilde{\omega}_{\varepsilon}^{\prime}\right|>M\left|\widehat{E}_{2} \backslash \tilde{\omega}_{\varepsilon}^{\prime}\right| .
$$

> [!proof]- Proof
> First we treat the case where $h_{\mathrm{ex}} /|\log \varepsilon| \rightarrow \lambda \in\left(\lambda_{\Omega},+\infty\right]$. In this case, using (5.21) in Proposition 5.6 we find
>
> $$
> \lim _{\delta \rightarrow 0} \frac{\left|\left\{1-2 \delta h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right|<\xi<1\right\}\right|}{\left|\omega_{\varepsilon}^{\prime}\right|}=0,
> $$
>
> uniformly with respect to $\varepsilon \leq \varepsilon_{0}$, if $\varepsilon_{0}$ is small enough. Since $h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right|$ has the same limit as $h_{\mathrm{ex}} /|\log \varepsilon|$, it is bounded away from 0 as $\varepsilon \rightarrow 0$. We deduce easily that $\delta$ may be chosen small enough so that
>
> $$
> \frac{\left|\left\{1-3 \delta h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right|<\xi<1\right\}\right|}{\left|\omega_{\varepsilon}^{\prime}\right|} \leq \frac{2}{M},
> $$
>
> for any $\varepsilon \leq \varepsilon_{0}$. Then we note, since from (5.15) we have $|\nabla \xi| \leq\left|\log \varepsilon^{\prime}\right|^{-\frac{1}{2}}$, that $\widehat{E}_{1} \subset E_{2}$ holds for $\varepsilon$ small enough, as well as $\widehat{E}_{2} \subset\left\{1-3 \delta h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right|<\xi\right\}$. It follows, in view of (6.30) and since $\omega_{\varepsilon}^{\prime}=\{\xi=1\}$, that for $\varepsilon$ small enough
>
> $$
> \frac{\left|\widehat{E}_{2} \backslash \omega_{\varepsilon}^{\prime}\right|}{\left|\omega_{\varepsilon}^{\prime}\right|} \leq \frac{2}{M} .
> $$
>
> To conclude we note that $\left|\omega_{\varepsilon}^{\prime}\right| \tilde{\omega}_{\varepsilon}^{\prime}\left|\leq\left|\left\{d\left(x, \partial \omega_{\varepsilon}^{\prime}\right) \leq 2 \ell_{\varepsilon}\right\}\right|=o\left(\left|\omega_{\varepsilon}^{\prime}\right|\right)\right.$, where we have used (5.21) and scaled. Thus if $\varepsilon$ is small enough and using (6.31) we find $\left|\tilde{\omega}_{\varepsilon}^{\prime}\right|>M\left|\widehat{E}_{2} \backslash \tilde{\omega}_{\varepsilon}^{\prime}\right|$.
>
> If $h_{\mathrm{ex}} /|\log \varepsilon| \rightarrow+\infty$ then we choose $\delta=1 / 2$. As above, $\|\nabla \xi\|_{\infty} \rightarrow 0$ implies that $\widehat{E}_{1} \subset E_{2}$ for $\varepsilon$ small enough, and of course $\delta>M /\left|\log \varepsilon^{\prime}\right|$ is satisfied for $\varepsilon$ small enough depending on $M$. Moreover (5.19) implies that $d\left(\omega_{\varepsilon}, \Omega^{c}\right) \rightarrow 0$ as $\varepsilon \rightarrow 0$, and $d\left(\tilde{\omega}_{\varepsilon},\left(\omega_{\varepsilon}\right)^{c}\right)=2 \ell_{\varepsilon} \rightarrow 0$ as well. Therefore $\left|\Omega \backslash \tilde{\omega}_{\varepsilon}\right|=o\left(\left|\tilde{\omega}_{\varepsilon}\right|\right)$ and after scaling $\left|\Omega_{\varepsilon}^{\prime} \backslash \tilde{\omega}_{\varepsilon}^{\prime}\right|=o\left(\left|\tilde{\omega}_{\varepsilon}^{\prime}\right|\right)$, and in particular $\left|\widehat{E}_{2}\right| \tilde{\omega}_{\varepsilon}^{\prime} \mid=o\left(\left|\tilde{\omega}_{\varepsilon}^{\prime}\right|\right)$.
>
> If $h_{\mathrm{ex}} /|\log \varepsilon| \rightarrow \lambda_{\Omega}$, we choose $\delta=c L_{\varepsilon}^{2}$ with $c>0$ independent of $\varepsilon$ to be chosen small enough depending on $M$. From (5.22) applied with $M=\frac{c}{2 \lambda_{\Omega}}$ and $\delta=\frac{\eta}{2 \lambda_{\Omega}}$, and rewritten in terms of
>
> $$
> \xi(x)=1-2 \frac{h_{\varepsilon, N}\left(\ell_{\varepsilon} x\right)-\min _{\Omega} h_{\varepsilon, N}}{\left|\log \varepsilon^{\prime}\right|}
> $$
>
> we deduce that
>
> $$
> 1-\xi(x) \leq c L_{\varepsilon}^{2} \frac{h_{\mathrm{ex}}}{\lambda_{\Omega}\left|\log \varepsilon^{\prime}\right|} \Longrightarrow U_{Q}\left(\frac{\ell_{\varepsilon} x-x_{0}}{L_{\varepsilon}}\right) \leq \frac{c+\eta}{2 \lambda_{\Omega}} .
> $$
>
> Therefore, since $\delta=c L_{\varepsilon}^{2}$ and $\lambda_{\Omega}=\lim _{\varepsilon} h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right|$, for any $\eta>0$ and if $\varepsilon$ is small enough then
>
> $$
> 1-\xi(x) \leq 2 \delta \Longrightarrow U_{Q}\left(\frac{\ell_{\varepsilon} x-x_{0}}{L_{\varepsilon}}\right) \leq \frac{c+\eta}{2 \lambda_{\Omega}} .
> $$
>
> Since $\ell_{\varepsilon} / L_{\varepsilon} \rightarrow 0$ from Proposition 5.6 this in turn implies that if $\varepsilon$ is small enough and $|y|<1$ then
>
> $$
> U_{Q}\left(\frac{\ell_{\varepsilon} x-x_{0}}{L_{\varepsilon}}+\frac{\ell_{\varepsilon}}{L_{\varepsilon}} y\right)<\frac{c+2 \eta}{2 \lambda_{\Omega}} .
> $$
>
> Using (5.22) again, this implies that $\xi(x+y)>1-2(c+3 \eta) L_{\varepsilon}^{2}$. Choosing $\eta=c / 6$ we have proven that $\widehat{E_{2}} \subset\{\xi>1-3 \delta\}$ if $\varepsilon$ is small enough. Similarly, we may prove that $\widehat{E_{2}^{c}} \subset\{\xi<1-\delta\}=E_{1}^{c}$. We further deduce that, as $\varepsilon \rightarrow 0$,
>
> $$
> \left|\widehat{E_{2}}\right|<\left(\frac{L_{\varepsilon}}{\ell_{\varepsilon}}\right)^{2}\left|\left\{U_{Q}<\frac{c}{2 \lambda_{\Omega}}\right\}\right|+o\left(\frac{L_{m}}{\ell_{\varepsilon}}\right)^{2} .
> $$
>
> Moreover from item 4 in Proposition 5.6 we have $|\tilde{\omega}| \sim\left(\frac{L_{m}}{\ell_{\varepsilon}}\right)^{2}$. With (6.32), and since $\left|\left\{U_{Q}<\frac{2 c}{\lambda_{\Omega}}\right\}\right| \rightarrow\left|E_{Q}\right|=1$ as $c \rightarrow 0$, and $\tilde{\omega} \subset \widehat{E_{2}}$, we deduce that $\left|\widehat{E_{2}}\right| \tilde{\omega}|/|\tilde{\omega}|$ can be made arbitrarily small by choosing $c$, and then $\varepsilon$, small enough. This proves (6.29) and the lemma. $\square$



Returning to our proof, we start from (6.20), and we bound from below

$$
\int_{\Omega_{\varepsilon}^{\prime}} e_{\varepsilon}^{\prime}-\zeta_{\varepsilon}^{\prime} d \nu_{\varepsilon}^{\prime}
$$

Let $C_{0}$ be the constant in (6.6) i.e. such that for any set $E \subset \Omega_{\varepsilon}^{\prime}$

$$
\left|\nu_{\varepsilon}\right|(E) \leq \frac{C_{0}}{|\log \varepsilon|} e_{\varepsilon}(\widehat{E})
$$

and assume that $C_{0}>2$. For notational simplicity we now write $\Omega, e, \nu, g, \Omega, \tilde{\omega}_{\varepsilon}, \zeta$ instead of $\Omega_{\varepsilon}^{\prime}, e_{\varepsilon}^{\prime}, \nu_{\varepsilon}^{\prime},\left(g_{\varepsilon}^{\prime}\right)_{0}, \omega_{\varepsilon}^{\prime}$, $\tilde{\omega}_{\varepsilon}^{\prime}, \zeta_{\varepsilon}^{\prime}$ and we let $f=e-\frac{1}{2}\left|\log \varepsilon^{\prime}\right| \nu$. Since $\xi=o(1)$ on $\partial \Omega$ and $\|\nabla \xi\|_{\infty}=o(1)$ (recall (5.12), (5.17)), for any $\eta>0$ and $\varepsilon$ small enough there exists a smooth positive cut-off function $\chi \leq 1$ such that $|\nabla \chi| \leq \eta$, such that $\chi=0$ on $\left\{\xi(x) \leq \frac{1}{8 C_{0}}\right\}$ and such that $\chi=1$ on $\left\{\xi(x) \geq \frac{1}{4 C_{0}}\right\}$. Moreover, $\{x \mid d(x, \partial \Omega) \leq 2\} \subset\left\{\xi \leq \frac{1}{8 C_{0}}\right\}$.

We then note that since $f=e-\frac{1}{2}\left|\log \varepsilon^{\prime}\right| \nu$ and $\zeta=\frac{1}{2}\left|\log \varepsilon^{\prime}\right| \xi$, we may write

$$
e-\zeta \nu=(1-\chi)\left(e-\frac{1}{2} \xi\left|\log \varepsilon^{\prime}\right| \nu\right)+\chi(\xi(f-g)+\xi g+(1-\xi) e) .
$$

Step 1: We first study

$$
\begin{aligned}
& \int_{\Omega} \chi(\xi d(f-g)+\xi d g+(1-\xi) e) \\
& \quad=\int_{\tilde{\omega}} \chi \xi d g+\left(\int_{(\tilde{\omega})^{c}} \chi \xi d g_{+}+\int_{\Omega} \chi(1-\xi) e\right)+\left(\int_{\Omega} \chi \xi d(f-g)-\int_{(\tilde{\omega})^{c}} \chi \xi d g_{-}\right) .
\end{aligned}
$$

The first parenthesis on the right-hand side contains positive terms, while the second one contains negative terms. We use (6.4), (6.6) to bound from below the negative terms, and use the positive terms to balance them. From (6.35) and (6.5) (applied with $\eta=1$ ), and since $\chi=\xi=1$ on $\tilde{\omega}$ by construction and $\chi=0$ on {dist $(x, \partial \Omega) \geq 2\}$, we have

$$
\int_{\Omega} \chi(\xi d(f-g)+\xi d g+(1-\xi) e) \geq \int_{\tilde{\omega}} d g+\frac{3}{4} \int_{\Omega} \chi(1-\xi) e+\frac{1}{2} \int_{(\tilde{\omega})^{c}} \chi \xi d g_{+}+I_{1}+I_{2},
$$

where

$$
\begin{aligned}
I_{1} & =-C \int_{\Omega} \widehat{\nabla(\chi \xi)} d g_{+}+\frac{1}{4} \int_{(\tilde{\omega})^{c}} \chi \xi d g_{+}+\frac{1}{8} \int_{\Omega} \chi(1-\xi) e \\
I_{2} & =-C \int_{\Omega} \widehat{\nabla(\chi \xi)} d|\nu|-\int_{(\tilde{\omega})^{c}} \chi \xi d g_{-}+\frac{1}{4} \int_{(\tilde{\omega})^{c}} \chi \xi d g_{+}+\frac{1}{8} \int_{\Omega} \chi(1-\xi) e
\end{aligned}
$$

We first study $I_{1}$. Since $\nabla(\chi \xi)=0$ in $\omega$, we have $\{\widehat{\nabla(\chi \xi)} \neq 0\} \subset(\tilde{\omega})^{c}$. In addition $|\nabla(\chi \xi)| \leq \eta$ if $\varepsilon$ is small enough since $|\chi| \leq 1,|\xi| \leq 1,|\nabla \chi| \leq \eta$ and $|\nabla \xi|=o(1)$. Thus, noting that $\chi=1$ on $\left\{\xi \geq \frac{1}{2}\right\}$,

$$
\begin{aligned}
2 \int_{\Omega} \widehat{\nabla(\chi \xi)} d g_{+} \leq \eta \int_{(\tilde{\omega})^{c} \cap\left\{\xi \geq \frac{1}{2}\right\}} d g_{+}+\eta \int_{(\tilde{\omega})^{c} \cap\left\{\xi \leq \frac{1}{2}\right\}} & d g_{+} \\
& \leq \eta \int_{(\tilde{\omega})^{c} \cap\left\{\xi \geq \frac{1}{2}\right\}} \xi \chi d g_{+}+C \eta \int_{\Omega}(1-\xi) e
\end{aligned}
$$

where we have used (6.4). We thus obtain, choosing $\eta$ small enough,

$$
I_{1} \geq-\frac{1}{8} \int_{\Omega}(1-\chi)(1-\xi) e .
$$

We turn to $I_{2}$ and split the negative contributions over $E_{2}$ and $E_{2}^{c}$. Using Lemma 6.2, choosing $M$ large enough and using (6.4), (6.6) and the above, we have

$$
\int_{E_{2}^{c}}\left(\widehat{\nabla(\chi \xi)} d|\nu|+\chi \xi d g_{-}\right) \leq \frac{C e\left(\widehat{E_{2}^{c}}\right)}{\left|\log \varepsilon^{\prime}\right|} \leq \frac{1}{8} \int_{\widehat{E_{2}^{c}}}(1-\xi) e
$$

since $\widehat{E_{2}^{c}} \subset E_{1}^{c}$ and $\delta>M /\left|\log \varepsilon^{\prime}\right|$. On the other hand, using (6.6) with $\eta=1$ and the fact that $\nabla(\xi \chi)=0$ in $\tilde{\omega}$ and $|\nabla(\chi \xi)| \leq \eta+o(1)$ we have, since $\widehat{E_{2} \backslash \omega} \subset \widehat{E}_{2} \backslash \tilde{\omega}$ and by choosing $\eta$ small enough,

$$
\int_{E_{2}} \widehat{\nabla(\chi \xi)} d|\nu| \leq C \eta \int_{\widehat{E_{2}} \backslash \tilde{\omega}}\left(d g_{+}+1\right) \leq \frac{1}{4} \int_{\tilde{\omega}^{c}} \chi \xi d g_{+}+C \eta\left|\widehat{E_{2}} \backslash \tilde{\omega}\right|,
$$

while using the fact that $g$ is bounded below (hence $g_{-} \leq C$ ), we have

$$
\int_{\tilde{\omega}^{c} \cap E_{2}} \chi \xi d g_{-} \leq C\left|E_{2} \backslash \tilde{\omega}\right| .
$$

Combining all the above, we deduce that choosing $\eta$ small enough we have, if $\varepsilon$ is small, that

$$
I_{2} \geq-\frac{1}{8} \int_{\Omega}(1-\chi)(1-\xi) e-C\left|\widehat{E}_{2} \backslash \tilde{\omega}\right| .
$$

From Lemma 6.2, it follows that $\forall M>0$ and $\varepsilon$ small enough, $I_{2} \geq-\frac{C}{M}|\tilde{\omega}|-\frac{1}{8} \int_{\Omega}(1-\chi)(1-\xi) e$. Inserting the bounds for $I_{1}$ and $I_{2}$ into (6.36) we find

$$
\begin{aligned}
\int_{\Omega} \chi(\xi d(f-g)+\xi d g+(1-\xi) e) \geq g(\tilde{\omega})+\frac{3}{4} \int_{\Omega} \chi & (1-\xi) e+\frac{1}{2} \int_{(\tilde{\omega})^{c}} \chi \xi d g_{+} \\
& -\frac{1}{4} \int_{\Omega}(1-\chi)(1-\xi) e-\frac{C}{M}|\tilde{\omega}|
\end{aligned}
$$

Step 2: We examine $\int_{\Omega}(1-\chi)\left(e-\frac{1}{2} \xi\left|\log \varepsilon^{\prime}\right| d \nu\right)$. Since $|\xi| \leq \frac{1}{4 C_{0}}$ on the support of $1-\chi$ we have there

$$
e-\frac{1}{2} \xi\left|\log \varepsilon^{\prime}\right| \nu \geq e-\frac{1}{8 C_{0}}\left|\log \varepsilon^{\prime}\right||\nu| .
$$

On the other hand, from item 2 of Theorem 6 we have $g_{+} \leq e+\frac{1}{2}\left|\log \varepsilon^{\prime}\right||\nu|$ hence on the support of $1-\chi$ we have

$$
e-\frac{1}{2} \xi\left|\log \varepsilon^{\prime}\right| \nu \geq\left(1-\frac{1}{4 C_{0}}\right) e+\frac{g_{+}}{4 C_{0}}-\frac{2}{8 C_{0}}\left|\log \varepsilon^{\prime}\right||\nu|
$$

and thus

$$
\int_{\Omega}(1-\chi)\left(e-\frac{1}{2} \xi\left|\log \varepsilon^{\prime}\right| d \nu\right) \geq\left(1-\frac{1}{4 C_{0}}\right) \int_{\Omega}(1-\chi) e+\frac{1}{4 C_{0}}\left(\int_{\Omega}(1-\chi)\left(d g_{+}-\left|\log \varepsilon^{\prime}\right| d|\nu|\right)\right) .
$$

Step 3: Inserting the above and (6.37) in (6.34) we obtain

$$
\begin{aligned}
\int_{\Omega} e-\zeta d \nu \geq g(\tilde{\omega})+\frac{3}{4} \int_{\Omega} \chi(1-\xi) e & +\frac{1}{2} \int_{(\tilde{\omega})^{c}} \chi \xi d g_{+} \\
-\frac{1}{4} \int_{\Omega}(1-\chi)(1-\xi) e- & \frac{C}{M}|\tilde{\omega}|+\left(1-\frac{1}{4 C_{0}}\right) \int_{\Omega}(1-\chi) e \\
& +\frac{1}{4 C_{0}} \int_{\Omega}(1-\chi) d g_{+}-\frac{\left|\log \varepsilon^{\prime}\right|}{4 C_{0}} \int_{\Omega}(1-\chi) d|\nu|
\end{aligned}
$$

Since $0 \leq 1-\xi \leq 1+c_{\varepsilon, N} /\left|\log \varepsilon^{\prime}\right|=1+o(1)$, and $C_{0}>2$ we have

$$
\begin{aligned}
& -\frac{1}{4} \int_{\Omega}(1-\chi)(1-\xi) e+\frac{3}{4} \int_{\Omega} \chi(1-\xi) e+\left(1-\frac{1}{4 C_{0}}\right) \int_{\Omega}(1-\chi) e \\
& \quad \geq\left((1+o(1))\left(1-\frac{1}{4 C_{0}}\right)-\frac{1}{4}\right) \int_{\Omega}(1-\chi)(1-\xi) e+\frac{3}{4} \int_{\Omega} \chi(1-\xi) e \geq \frac{1}{2} \int_{\Omega}(1-\xi) e .
\end{aligned}
$$

On the other hand, by (6.33) and choice of $\chi$ we have

$$
\frac{\left|\log \varepsilon^{\prime}\right|}{4 C_{0}} \int_{\Omega}(1-\chi) d|\nu| \leq \frac{1}{4} \int_{\left\{\widehat{\left.\xi<\frac{1}{4 C_{0}}\right\}}\right.} e
$$

Since $|\nabla \xi|=o(1)$ we know that $\left\{\widehat{\xi<\frac{1}{4 C_{0}}}\right\} \subset\left\{\xi<\frac{1}{4}\right\}$ for $\varepsilon$ small enough and thus

$$
\frac{\left|\log \varepsilon^{\prime}\right|}{4 C_{0}} \int_{\Omega}(1-\chi) d|\nu| \leq \frac{1}{3} \int_{\Omega}(1-\xi) e .
$$

We have obtained

$$
\begin{array}{r}
-\frac{1}{4} \int_{\Omega}(1-\chi)(1-\xi) e+\frac{3}{4} \int_{\Omega} \chi(1-\xi) e+\left(1-\frac{1}{4 C_{0}}\right) \int_{\Omega}(1-\chi) e-\frac{\left|\log \varepsilon^{\prime}\right|}{4 C_{0}} \int_{\Omega}(1-\chi) d|\nu| \\
\geq \frac{1}{6} \int_{\Omega}(1-\xi) e \geq 0
\end{array}
$$

For the terms in (6.38) involving $g, g_{+}$, we use the fact that $\xi>\frac{1}{8 C_{0}}$ on the support of $\chi$ :

$$
g(\tilde{\omega})+\frac{1}{4 C_{0}} \int_{\Omega}(1-\chi) d g_{+}+\frac{1}{2} \int_{(\tilde{\omega})^{c}} \chi \xi d g_{+} \geq \frac{1}{16 C_{0}} g_{+}(\Omega)-g_{-}(\tilde{\omega})
$$

We may also bound this term below by $g(\tilde{\omega})$. Combining with (6.39) and (6.38) we are led either to

$$
\int_{\Omega} e-\zeta d \nu \geq g(\tilde{\omega})-\frac{C}{M}|\tilde{\omega}|,
$$

where $M$ can be arbitrarily large, or, using $g_{-} \leq C$ and keeping $\frac{1}{6} \int(1-\xi) e$, to

$$
\int_{\Omega} e-\zeta d \nu \geq \frac{1}{16 C_{0}} g_{+}(\Omega)-C|\tilde{\omega}|+\frac{1}{6} \int_{\Omega}(1-\xi) e
$$

Step 4: Conclusion. We return to (6.20) and recall that the letter $g$ stood for $\left(g_{\varepsilon}^{\prime}\right)_{0}$. We deduce from (6.40)

$$
F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq\left(g_{\varepsilon}^{\prime}\right)_{0}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)+\left(g_{\varepsilon}^{\prime}\right)_{1}\left(\Omega_{\varepsilon}^{\prime}\right)-\frac{C}{M}\left|\tilde{\omega}_{\varepsilon}^{\prime}\right|+o(1) .
$$

Since $\left(g_{\varepsilon}^{\prime}\right)_{1} \geq 0$ on $\Omega_{\varepsilon}^{\prime} \backslash \omega_{\varepsilon}^{\prime}$, since $\left(g_{\varepsilon}^{\prime}\right)_{1} \geq-C$ on $\omega_{\varepsilon}^{\prime}$ and since $\left|\omega_{\varepsilon}^{\prime} \backslash \tilde{\omega}_{\varepsilon}^{\prime}\right|=o\left(\left|\omega_{\varepsilon}^{\prime}\right|\right)$, we have $\left(g_{\varepsilon}^{\prime}\right)_{1}\left(\Omega_{\varepsilon}^{\prime}\right) \geq\left(g_{\varepsilon}^{\prime}\right)_{1}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)+o\left(\omega_{\varepsilon}^{\prime}\right)$. Then we deduce from (6.40), letting $\varepsilon \rightarrow 0$ and then $M \rightarrow+\infty$, that

$$
F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq g_{\varepsilon}^{\prime}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)+o\left(\left|\omega_{\varepsilon}^{\prime}\right|\right),
$$

proving (6.11). To prove (6.12) we combine (6.41) with item 6 in Theorem 6 to obtain

$$
F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq \frac{1}{C_{p}} \int_{\left\{d\left(x,\left(\Omega_{\varepsilon}^{\prime}\right)^{c}\right) \geq C\right\}}\left|j_{\varepsilon}^{\prime}\right|^{p}-C\left|\tilde{\omega}_{\varepsilon}^{\prime}\right|+\frac{1}{6} \int_{\Omega_{\varepsilon}^{\prime}}(1-\xi) e_{\varepsilon}^{\prime} .
$$

This proves the first inequality in (6.12), noting that $(1-\xi) \geq 1 / 2$ on $\left\{d\left(x,\left(\Omega_{\varepsilon}^{\prime}\right)^{c}\right) \geq C\right\}$ if $\varepsilon$ is small enough and that $e_{\varepsilon}^{\prime} \geq \frac{1}{2}\left|j_{\varepsilon}^{\prime}\right|^{2}$. Finally, from (6.40),

$$
F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq\left(g_{\varepsilon}^{\prime}\right)_{0}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)+\left(g_{\varepsilon}^{\prime}\right)_{1}\left(\Omega_{\varepsilon}^{\prime}\right)+o\left(\left|\omega_{\varepsilon}^{\prime}\right|\right),
$$

and it is straightforward to check that

$$
\left(g_{\varepsilon}^{\prime}\right)_{1} \geq \begin{cases}\frac{1}{2 \ell_{\varepsilon}{ }^{2}}\left(\operatorname{curl} A_{\varepsilon}^{\prime}-m_{\varepsilon}\right)^{2} & \text { on } \omega_{\varepsilon}^{\prime} \\ \frac{1}{2 \ell_{\varepsilon}{ }^{2}}\left(\operatorname{curl} A_{\varepsilon}^{\prime}\right)^{2} & \text { on } \Omega_{\varepsilon}^{\prime} \backslash \omega_{\varepsilon}^{\prime} .\end{cases}
$$

Therefore

$$
\left(g_{\varepsilon}^{\prime}\right)_{1}\left(\Omega_{\varepsilon}^{\prime}\right) \geq \int_{\Omega_{\varepsilon}^{\prime}} \frac{\left(\operatorname{curl} A_{\varepsilon}^{\prime}-m_{\varepsilon}\right)^{2}}{2 \ell_{\varepsilon}^{2}}-C\left|\omega_{\varepsilon}^{\prime}\right|,
$$

which together with (6.42) finishes the proof of (6.12). $\square$

### 6.2 The case of small applied field

Here, by small applied field we mean fields $h_{\mathrm{ex}}$ that satisfy the assumptions of Proposition 6.1. We are ready to define the appropriate space and $\Gamma$-converging functions to apply the scheme described in Section 2. We choose $X=L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right) \times \mathcal{M}_{0}$, where $\mathcal{M}_{0}$ denotes the set of measures $\mu$ such that $\mu+C$ is a positive locally bounded measure on $\mathbb{R}^{2},-C$ being the constant bounding from below $g_{\varepsilon}$ in item 1 of Proposition 6.1. We consider on $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ the strong topology and on $\mathcal{M}_{0}$ that of weak convergence. The space of positive measures equipped with the weak convergence is metrizable hence the space $X$ is a Polish space. We will typically denote by x an element of $X$.

There is a natural action $\theta$ of $\mathbb{R}^{2}$ on $X$ by translations:

$$
\theta_{\lambda}(j(\cdot), g(\cdot))=(j(\lambda+\cdot), g(\lambda+\cdot))
$$

which is clearly continuous with respect to the couple $(j, g)$ as well as with respect to $\lambda$. Denoting as above $\omega_{\varepsilon}^{\prime}$ the rescaled coincidence set, we know from Lemma 5.6 that it satisfies (1.14). Now consider $\left\{\left(u_{\varepsilon}, A_{\varepsilon}\right)\right\}_{\varepsilon}$ satisfying the hypothesis of Proposition 6.1, then the proposition provides us with measures $g_{\varepsilon}^{\prime}$ defined on $\Omega_{\varepsilon}^{\prime}$. We also have the rescaled current $j_{\varepsilon}^{\prime}=\operatorname{curl}\left(i u_{\varepsilon}^{\prime}, \nabla_{A_{\varepsilon}^{\prime}} u_{\varepsilon}^{\prime}\right)$ where $\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)$ are as in Proposition 6.1. We define functions $\left\{\mathbf{f}_{\varepsilon}\right\}_{\varepsilon}$ on $X$ as follows.

Having chosen a smooth positive function $\chi: \mathbb{R}^{2} \rightarrow \mathbb{R}$ with support in the unit ball and integral equal to 1 , we let

$$
\mathbf{f}_{\varepsilon}(\mathbf{x})= \begin{cases}\int \chi(y-x) d g_{\varepsilon}^{\prime}(y) & \text { if } \exists x \in \omega_{\varepsilon}^{\prime} \text { s.t. } \mathbf{x}=\left(j_{\varepsilon}^{\prime}(x+\cdot), g_{\varepsilon}^{\prime}(x+\cdot)\right) \\ +\infty & \text { otherwise. }\end{cases}
$$

Note that since $j_{\varepsilon}^{\prime}$ and $g_{\varepsilon}^{\prime}$ vanish outside a compact set, there is at most one $x$ such that $\mathbf{x}=\left(j_{\varepsilon}^{\prime}(x+\cdot), g_{\varepsilon}^{\prime}(x+\cdot)\right)$ unless $\mathbf{x}=0$, in which case we let $\mathbf{f}_{\varepsilon}(\mathbf{x})=+\infty$.

The third statement of Proposition 6.1 implies that $\left\{\mathbf{f}_{\varepsilon}\right\}_{\varepsilon}$ satisfies the requirement of coercivity (1.15). Indeed assume that $\left\{\mathbf{x}_{\varepsilon}\right\}_{\varepsilon}$ is a sequence in $X$ such that

$$
\limsup _{\varepsilon \rightarrow 0} \int_{B_{R}} \mathbf{f}_{\varepsilon}\left(\theta_{\lambda} \mathbf{x}_{\varepsilon}\right) d \lambda<+\infty
$$

for every $R>0$, then in particular this integral is finite if $\varepsilon$ is small enough, which implies that $\mathbf{f}_{\varepsilon}\left(\theta_{\lambda} \mathbf{x}_{\varepsilon}\right)<+\infty$ for almost every $\lambda \in B_{R}$. Thus there exists $\left\{x_{\varepsilon}\right\}_{\varepsilon}$ such that $\mathbf{x}_{\varepsilon}=$ $\left(j_{\varepsilon}^{\prime}\left(x_{\varepsilon}+\cdot\right), g_{\varepsilon}^{\prime}\left(x_{\varepsilon}+\cdot\right)\right)$ and $\lambda+x_{\varepsilon} \in \omega_{\varepsilon}^{\prime}$ for almost every $\lambda \in B_{R}$, when $\varepsilon$ is small enough. In particular the distance of $x_{\varepsilon}$ to $\mathbb{R}^{2} \backslash \omega_{\varepsilon}^{\prime}$ is larger than $R$ for $\varepsilon$ small enough, and (6.43) reads

$$
\forall R>0, \quad \limsup _{\varepsilon \rightarrow 0} \int_{B_{R}} \int \chi\left(y-\lambda-x_{\varepsilon}\right) d g_{\varepsilon}^{\prime}(y) d \lambda<+\infty .
$$

Integrating first w.r.t. $\lambda$ we find

$$
\limsup _{\varepsilon \rightarrow 0} \int \chi_{R}\left(y-x_{\varepsilon}\right) d g_{\varepsilon}^{\prime}(y)<+\infty,
$$

where $\chi_{R}=\chi * \mathbf{1}_{B_{R}}$. Since $g_{\varepsilon}^{\prime}$ is bounded from below independently of $\varepsilon$, and since $\chi_{R}$ is a positive function equal to 1 on $B_{R-1}$, this implies that the second part of (6.13) is satisfied. Thus, up to a subsequence, the currents $j_{\varepsilon}^{\prime}\left(x_{\varepsilon}+\cdot\right)$ converge in $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$. Going to a further subsequence, $\left\{g_{\varepsilon}^{\prime}\left(x_{\varepsilon}+\cdot\right)\right\}_{\varepsilon}$ converges in $\mathcal{M}$.

Finally, $\chi$ was chosen smooth, it is clear that the $\Gamma$-liminf requirement (1.16) is satisfied if we define the function $\mathbf{f}$ on $X$ by

$$
\mathbf{f}(j, g)=\int \chi d g .
$$

Now Theorem 3 applies and combined with Proposition 6.1 gives:

**Proposition 6.3**. Assume that $\left\{\left(u_{\varepsilon}, A_{\varepsilon}\right)\right\}_{\varepsilon}$ satisfy (1.47) and

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq \min _{N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}} G_{\varepsilon}^{N}+C N_{0}
$$

for some constant $C$, and assume $h_{\mathrm{ex}}$ satisfy the hypothesis of Proposition 6.1 and (5.29). Let $\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)$ and $N$ be as in Proposition 6.1. Using the notation above, and letting $P_{\varepsilon}$ be the probability measure on $L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ which is the push-forward of the normalized uniform measure on $\omega_{\varepsilon}^{\prime}$ by the map $x \mapsto j_{\varepsilon}^{\prime}(x+\cdot)$, we have the following.

- 1.  A subsequence of $\left\{P_{\varepsilon}\right\}_{\varepsilon}$ weakly converges to a translation-invariant probability measure $P$ on $L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ such that $P$-a.e. $j \in \mathcal{A}_{m_{\lambda}}$.

- 2.  For any family $\left\{\mathbf{U}_{R}\right\}_{R>0}$ satisfying (1.4), (1.5), we have

  

$$
\liminf _{\varepsilon \rightarrow 0} \frac{F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)}{\left|\omega_{\varepsilon}^{\prime}\right|} \geq \int W_{U}(j) d P(j)+m_{\lambda} \frac{\gamma}{2 \pi}
$$

  and

  

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \geq G_{\varepsilon}^{N}+N\left(\frac{2 \pi}{m_{\lambda}} \int W_{U}(j) d P(j)+\gamma+o(1)\right) .
$$

**Remark 6.4**. We claim that under the hypothesis of this proposition, the limit of $P_{\varepsilon}$ which is the image of the normalized Lebesgue measure on $\omega_{\varepsilon}^{\prime}$ by the map

$$
\varphi: x \mapsto j_{\varepsilon}^{\prime}(\cdot-x)
$$

is unchanged if, in the definition of $\varphi$, we replace $A_{\varepsilon}^{\prime}(y)=\ell_{\varepsilon}\left(A_{\varepsilon}\left(x+\ell_{\varepsilon} y\right)-\nabla^{\perp} h_{\varepsilon, N}\left(x+\ell_{\varepsilon} y\right)\right)$ by $\ell_{\varepsilon} A_{\varepsilon}\left(x+\ell_{\varepsilon} y\right)$, i.e. define $P_{\varepsilon}$ as in Theorem 5.

Indeed, denote by $\psi$ the corresponding modification of $\varphi$ and by $Q_{\varepsilon}$ the ensuing modification of $P_{\varepsilon}$. From (1.14), there exists $\tilde{\omega}_{\varepsilon}^{\prime}$ such that $\tilde{\omega}_{\varepsilon}^{\prime}+B_{R} \subset \omega_{\varepsilon}^{\prime}$ for any $R>0$ if $\varepsilon$ is small enough, and such that $\left|\tilde{\omega}_{\varepsilon}^{\prime}\right| \sim\left|\omega_{\varepsilon}^{\prime}\right|$. Since $\tilde{\omega}_{\varepsilon}^{\prime} \subset \omega_{\varepsilon}^{\prime}$ and $\left|\tilde{\omega}_{\varepsilon}^{\prime}\right| \sim\left|\omega_{\varepsilon}^{\prime}\right|$, replacing $\omega_{\varepsilon}^{\prime}$ by $\tilde{\omega}_{\varepsilon}^{\prime}$ in the definition of either $P_{\varepsilon}$ or $Q_{\varepsilon}$ does not change their limit. Then, since $\nabla^{\perp} h_{\varepsilon, N}\left(x+\ell_{\varepsilon} y\right)=0$ for any $x \in \tilde{\omega}_{\varepsilon}^{\prime}$ and $y \in B_{R}$ and if $\varepsilon$ is small enough, we find that $P_{\varepsilon}$ and $Q_{\varepsilon}$, seen as measures on $L^{p}\left(B_{R}\right)$, coincide if $\varepsilon$ is small enough depending on $R$. It follows that their limits in $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ are equal, proving the claim.

> [!proof]- Proof of Proposition 6
> 3. It is immediate that $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ satisfies the hypotheses of Proposition 6.1. Let $N$ be given by Proposition 6.1. By Lemma 5.8, we have, for that $N, G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)=$ $G_{\varepsilon}^{N}+F_{\varepsilon}\left(u_{\varepsilon}, A_{1, \varepsilon}\right)+o(N)$. But from the upper bound assumption, $G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq G_{\varepsilon}^{N}+C N_{0}$ so we deduce
>
> $$
> F_{\varepsilon}\left(u_{\varepsilon}, A_{1, \varepsilon}\right) \leq C N_{0} \simeq C N=O\left(h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|\right) .
> $$
>
> In blown-up coordinates, this means $F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \leq C\left|\tilde{\omega}_{\varepsilon}^{\prime}\right|$. On the other hand, from (6.11) in Proposition 6.1, we have
>
> $$
> F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq g_{\varepsilon}^{\prime}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)-o\left(\left|\tilde{\omega}_{\varepsilon}^{\prime}\right|\right),
> $$
>
> where we recall $\tilde{\omega}_{\varepsilon}^{\prime}=\left\{d\left(x,\left(\omega_{\varepsilon}^{\prime}\right)^{c}\right) \geq 2\right\}$. Also, since $\int \chi=1$, since $\chi$ has support in $B_{1}$ and since $g_{\varepsilon}^{\prime}$ is bounded below,
>
> $$
> g_{\varepsilon}^{\prime}\left(\omega_{\varepsilon}^{\prime}\right) \geq \int_{\bar{\omega}_{\varepsilon}^{\prime}} \mathbf{f}_{\varepsilon}\left(\theta_{\lambda} j_{\varepsilon}^{\prime}, \theta_{\lambda} g_{\varepsilon}^{\prime}\right) d \lambda-o\left(\left|\omega_{\varepsilon}^{\prime}\right|\right)
> $$
>
> where $\bar{\omega}_{\varepsilon}^{\prime}=\left\{d\left(x,\left(\omega_{\varepsilon}^{\prime}\right)^{c}\right) \geq 3\right\}$. Combining these facts, we have
>
> $$
> F_{\varepsilon}\left(j_{\varepsilon}^{\prime}, g_{\varepsilon}^{\prime}\right):=\int_{\bar{\omega}_{\varepsilon}^{\prime}} \mathbf{f}_{\varepsilon}\left(\theta_{\lambda} j_{\varepsilon}^{\prime}, \theta_{\lambda} g_{\varepsilon}^{\prime}\right) d \lambda \leq C
> $$
>
> and we now apply Theorem 3 to these functionals. We deduce that the measures $\left\{Q_{\varepsilon}\right\}_{\varepsilon}$, where $Q_{\varepsilon}$ is the image under
>
> $$
> x \mapsto\left(j_{\varepsilon}^{\prime}(x+\cdot), g_{\varepsilon}^{\prime}(x+\cdot)\right)
> $$
>
> of the uniform normalized probability measure on $\bar{\omega}_{\varepsilon}^{\prime}$, converge to a translation invariant probability measure $Q$ on $X$ and
>
> $$
> \liminf _{\varepsilon \rightarrow 0} \frac{F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)}{\left|\bar{\omega}_{\varepsilon}^{\prime}\right|} \geq \int_{X}\left(\lim _{R \rightarrow+\infty} f_{\mathbf{U}_{R}} \mathbf{f}\left(\theta_{\lambda} \mathbf{x}\right)\right) d Q(\mathbf{x}) .
> $$
>
> Moreover, since from (1.14) we have $\left|\omega_{\varepsilon}^{\prime}\right| \sim\left|\bar{\omega}_{\varepsilon}^{\prime}\right|$, we may replace $\bar{\omega}_{\varepsilon}^{\prime}$ with $\omega_{\varepsilon}^{\prime}$ in the definition of $Q_{\varepsilon}$ and obtain the same limit. But, writing as above $\chi_{\mathbf{U}_{R}}=\chi * \mathbf{1}_{\mathbf{U}_{R}}$, we have as above from (6.44)
>
> $$
> \lim _{R \rightarrow+\infty} \int_{\mathbf{U}_{R}} \mathbf{f}\left(\theta_{\lambda} \mathbf{x}\right) d \lambda=\lim _{R \rightarrow+\infty} \frac{1}{\left|\mathbf{U}_{R}\right|} \int \chi_{\mathbf{U}_{R}}(x) d g(x),
> $$
>
> where $\mathbf{x}=(j, g)$. Now, if $\mathbf{f}(\mathbf{x})$ is finite and x is in the support of $Q$, then there exists (see Remark 1.6) a sequence $\left\{x_{\varepsilon}\right\}_{\varepsilon}$ such that $\left(j_{\varepsilon}^{\prime}\left(x_{\varepsilon}+\cdot\right), g_{\varepsilon}^{\prime}\left(x_{\varepsilon}+\cdot\right)\right)$ converges to $\mathbf{x}$ in $X$, with (6.14) satisfied with $\mathbf{U}_{R}$. It follows from Proposition 6.1 that $j \in \mathcal{A}_{m_{\lambda}}$ and that (6.16) is satisfied, thus
>
> $$
> \begin{aligned}
> \lim _{R \rightarrow+\infty} \frac{1}{\left|\mathbf{U}_{R}\right|} \int \chi \mathbf{U}_{R}(x) d g(x)=\lim _{R \rightarrow+\infty} & \lim _{\varepsilon \rightarrow 0} \frac{1}{\left|\mathbf{U}_{R}\right|} \int \chi \mathbf{U}_{R}\left(x-x_{\varepsilon}\right) d g_{\varepsilon}^{\prime}(x) \\
> & \geq \limsup _{R \rightarrow \infty} \frac{W\left(j, \chi \mathbf{U}_{R}\right)}{\left|\mathbf{U}_{R}\right|}+m_{\lambda} \frac{\gamma}{2 \pi}=W_{U}(j)+m_{\lambda} \frac{\gamma}{2 \pi} .
> \end{aligned}
> $$
>
> Letting $P_{\varepsilon}(j)$ and $P(j)$ denote the marginals of the measures $Q_{\varepsilon}$ and $Q$ with respect to the first variable, we immediately deduce that $P_{\varepsilon} \rightarrow P$ and that (6.45) is satisfied. Replacing (6.45) in (5.30) we find (6.46), since $\left|\omega_{\varepsilon}^{\prime}\right|=h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|=\frac{2 \pi N}{m_{\varepsilon, N}}=\frac{2 \pi N}{m_{\lambda}}+o(N)$. $\square$



**Remark 6.5**. As in Remark 2.3 we can also obtain a result of equipartition of energy of $F_{\varepsilon}^{\prime}$ on $\omega_{\varepsilon}^{\prime}$.

### 6.3 The case of larger applied field

We prove that the conclusions of Proposition 6.3 hold for larger fields as well, that is fields which do not satisfy the assumptions of Proposition 6.1. The technical difficulty is that the applied field is too large to have the energy upper bound that is needed to apply the result of Theorem 6, so we use the strategy of \[SS4\] Chapter 8: average over smaller balls where most of the time the local energy is small enough to apply Theorem 6 and the result for small applied fields. Note that in this regime, by item 6 in Proposition 5.6 we have for $N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}$, $G_{\varepsilon}^{N}=G_{\varepsilon}^{N_{0}}+o\left(h_{\mathrm{ex}}\right)=\frac{1}{2}|\Omega| h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|+o\left(h_{\mathrm{ex}}\right)$.

**Proposition 6.6**. Assume that

$$
|\log \varepsilon|^{4} \ll h_{\mathrm{ex}} \ll 1 / \varepsilon^{2}
$$

and that $G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq \frac{h_{\mathrm{ex}}}{2}|\Omega|\left|\log \varepsilon^{\prime}\right|+C h_{\mathrm{ex}}$. We also assume that $\left|u_{\varepsilon}\right| \leq 1$ and that $A_{\varepsilon}$ is a critical point of $G_{\varepsilon}\left(u_{\varepsilon}, \cdot\right)$. Then, using the same notation as in Propositions 6.1 and 6.3, we have, for any $U$

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \geq \frac{1}{2}|\Omega| h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|+|\Omega| h_{\mathrm{ex}}\left(\int W_{U}(j) d P(j)+\frac{\gamma}{2 \pi}+o(1)\right),
$$

and $P$-a.e. $j \in \mathcal{A}_{1}$. Step 1: Blow-up. The proof follows the ideas in Chapter 8 of \[SS4, SS5\]. We recall the rescaling formula from there. Define $\tilde{x}=x / \sigma$ and

$$
\tilde{u}_{\varepsilon}(\tilde{x})=u_{\varepsilon}(x), \quad \tilde{A}_{\varepsilon}(\tilde{x})=\sigma A_{\varepsilon}(x), \quad \tilde{\Omega}=\frac{\Omega}{\sigma}, \quad \tilde{\varepsilon}=\frac{\varepsilon}{\sigma}, \quad \tilde{h}_{\mathrm{ex}}=\sigma^{2} h_{\mathrm{ex}} .
$$

Then, denoting $B_{x}^{\sigma}=B(x, \sigma)$, we have up to translation $G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}, B_{x}^{\sigma}\right)=\tilde{G}_{\varepsilon}\left(\tilde{u}_{\varepsilon}, \tilde{A}_{\varepsilon}, B_{\tilde{x}}^{1}\right)$, where $G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}, B_{x}^{\sigma}\right)$ denotes the Ginzburg-Landau energy restricted to $B_{x}^{\sigma}$, and

$$
\tilde{G}_{\varepsilon}\left(\tilde{u}_{\varepsilon}, \tilde{A}_{\varepsilon}, B_{1}\right)=\frac{1}{2} \int_{B_{1}}\left|\nabla_{\tilde{A}_{\varepsilon}} \tilde{u}_{\varepsilon}\right|^{2}+\frac{1}{\sigma^{2}}\left(\operatorname{curl} \tilde{A}_{\varepsilon}-\tilde{h}_{\mathrm{ex}}\right)^{2}+\frac{\left(1-\left|\tilde{u}_{\varepsilon}\right|^{2}\right)^{2}}{2 \tilde{\varepsilon}^{2}} .
$$

As in \[SS4\], Chap 8, if $|\log \varepsilon|^{4} \ll h_{\mathrm{ex}} \ll 1 / \varepsilon^{2}$ we may choose $\sigma \ll 1$ such that

$$
\tilde{h}_{\mathrm{ex}}=(\log \tilde{\varepsilon})^{4} \quad|\log \tilde{\varepsilon}| \sim\left|\log \varepsilon^{\prime}\right|,
$$

so that $\sigma^{2} \log ^{4} \frac{1}{\sigma}=\varepsilon^{2} h_{\mathrm{ex}}$. $\square$

Step 2: Fubini. We give a formulation of the energy which follows from Fubini’s theorem:

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}, \Omega\right)=\int_{x \in \mathbb{R}^{2}} \frac{G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}, B_{x}^{\sigma} \cap \Omega\right)}{\left|B_{x}^{\sigma}\right|} .
$$

Note that if we restrict the integration to the set $\Omega_{\sigma}$ of those $x$ ’s such that $B_{x}^{\sigma} \subset \Omega$, then we have an inequality.

For $x \in \Omega_{\sigma}$ we define $P_{\varepsilon}^{x}$ to be the push-forward of the normalized Lebesgue measure on $B_{x}^{\sigma}$ by the map $x \mapsto j_{\varepsilon}^{\prime}\left(\frac{x}{\ell_{\varepsilon}}+\cdot\right)$, where again $j_{\varepsilon}^{\prime}=\left(i u_{\varepsilon}^{\prime}, \nabla_{A_{\varepsilon}^{\prime}} u_{\varepsilon}^{\prime}\right)$, and $u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}$ are as in (6.10). It is an element of $\mathcal{P}$, the set of probability measures on $X=L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$. On $\mathcal{P}$ we define the function

$$
\mathbf{f}_{\varepsilon}(P)= \begin{cases}\frac{G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}, B_{x}^{\sigma}\right)}{\left|B_{x}^{\sigma}\right|}-\frac{h_{\mathrm{ex}}}{2}\left|\log \varepsilon^{\prime}\right| & \text { if } \exists x \in \Omega_{\sigma} \text { s.t. } P=P_{\varepsilon}^{x} \\ +\infty & \text { otherwise } .\end{cases}
$$

We also define $Q_{\varepsilon}$ to be the push-forward under $x \mapsto P_{\varepsilon}^{x}$ of the normalized Lebesgue measure on $\Omega_{\sigma}$. It is a probability measure on $\mathcal{P}$. Now (6.49) becomes, after subtracting $\frac{h_{\mathrm{ex}}}{2}\left|\Omega_{\sigma}\right|\left|\log \varepsilon^{\prime}\right|$,

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}, \Omega\right)-\frac{h_{\mathrm{ex}}}{2}\left|\Omega_{\sigma}\right|\left|\log \varepsilon^{\prime}\right|=\left|\Omega_{\sigma}\right| \int_{\mathcal{P}} \mathbf{f}_{\varepsilon}(P) d Q_{\varepsilon}(P) .
$$

Note that since $\left|\Omega \backslash \Omega_{\sigma}\right|=O(\sigma)$, and since $\sigma\left|\log \varepsilon^{\prime}\right|=o(1)$ - this easily follows from (6.48) - we deduce from the above that

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}, \Omega\right)-\frac{h_{\mathrm{ex}}}{2}|\Omega|\left|\log \varepsilon^{\prime}\right|=o\left(h_{\mathrm{ex}}\right)+\left|\Omega_{\sigma}\right| \int_{\mathcal{P}} \mathbf{f}_{\varepsilon}(P) d Q_{\varepsilon}(P) .
$$

$\square$

Step 3: $\Gamma$-convergence of $\frac{1}{h_{\mathrm{ex}}} \mathbf{f}_{\varepsilon}$. Assume that $P_{\varepsilon}$ is a probability measure such that $\mathbf{f}_{\varepsilon}\left(P_{\varepsilon}\right) \leq$ $C h_{\mathrm{ex}}$ and that $P_{\varepsilon} \in \mathcal{P}$ converges to $P$. Then since $\mathbf{f}_{\varepsilon}\left(P_{\varepsilon}\right)<\infty$, there exists for each $\varepsilon$ some $x_{\varepsilon} \in \Omega_{\sigma}$ such that $P_{\varepsilon}=P_{\varepsilon}^{x_{\varepsilon}}$ and

$$
\begin{aligned}
\mathbf{f}_{\varepsilon}\left(P_{\varepsilon}\right) & =\frac{G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}, B_{x_{\varepsilon}}^{\sigma}\right)}{\left|B^{\sigma}\right|}-\frac{h_{\mathrm{ex}}}{2}\left|\log \varepsilon^{\prime}\right| \\
& =\frac{1}{\sigma^{2}}\left(\frac{\tilde{G}_{\varepsilon}\left(\tilde{u}_{\varepsilon}, \tilde{A}_{\varepsilon}, B_{\tilde{x}_{\varepsilon}}^{1}\right)}{\left|B_{1}\right|}-\frac{\sigma^{2} h_{\mathrm{ex}}}{2}\left|\log \varepsilon^{\prime}\right|\right) \\
& =\frac{1}{\sigma^{2}}\left(\frac{\tilde{G}_{\varepsilon}\left(\tilde{u}_{\varepsilon}, \tilde{A}_{\varepsilon}, B_{\tilde{x}_{\varepsilon}}^{1}\right)}{\left|B_{1}\right|}-\frac{\tilde{h}_{\mathrm{ex}}}{2}\left|\log \varepsilon^{\prime}\right|\right) .
\end{aligned}
$$

Since $\mathbf{f}_{\varepsilon}\left(P_{\varepsilon}\right) \leq C h_{\mathrm{ex}}$ we get $\tilde{G}_{\varepsilon}\left(\tilde{u}_{\varepsilon}, \tilde{A}_{\varepsilon}, B_{\tilde{x}_{\varepsilon}}^{1}\right) \leq C\left(h_{\mathrm{ex}} \sigma^{2}+h_{\mathrm{ex}} \sigma^{2}\left|\log \varepsilon^{\prime}\right|\right)=C \tilde{h}_{\mathrm{ex}}\left(1+\left|\log \varepsilon^{\prime}\right|\right)$ and in view of (6.48), note that $\varepsilon^{\prime}=\varepsilon \sqrt{h_{\mathrm{ex}}}=\tilde{\varepsilon} \sqrt{\tilde{h}_{\mathrm{ex}}}$, we may apply Proposition 6.3 with $\varepsilon$ replaced by $\tilde{\varepsilon}, h_{\mathrm{ex}}$ by $\tilde{h}_{\mathrm{ex}}$, etc. This way we find that, $\tilde{N}$ being given by Proposition 6.3, $\tilde{P}$ is concentrated on $\mathcal{A}_{1}$ and that

$$
\begin{aligned}
\tilde{G}_{\varepsilon}\left(\tilde{u}_{\varepsilon}, \tilde{A}_{\varepsilon}, B_{\tilde{x}_{\varepsilon}}^{1}\right) \geq \frac{1}{2}\left\|h_{\tilde{\varepsilon}, \tilde{N}}-\tilde{h}_{\mathrm{ex}}\right\|_{H^{1}\left(B_{\tilde{x}_{\varepsilon}}^{1}\right)}^{2} & +\pi \tilde{N}\left|\log \varepsilon^{\prime}\right| \\
& +\tilde{h}_{\mathrm{ex}}\left|\omega_{\tilde{\varepsilon}}\right|\left(\int W_{U}(j) d \tilde{P}(j)+\frac{\gamma}{2 \pi}+o(1),\right)
\end{aligned}
$$

where $h_{\tilde{\varepsilon}, \tilde{N}}$ is the solution of the obstacle problem (1.35), replacing $\Omega$ with $B_{\tilde{x}_{\varepsilon}}^{1}, h_{\mathrm{ex}}$ with $\tilde{h}_{\mathrm{ex}}$ and $\varepsilon$ with $\tilde{\varepsilon}$; and $\mu_{\tilde{\varepsilon}, \tilde{N}}=-\Delta h_{\tilde{\varepsilon}, \tilde{N}}+h_{\tilde{\varepsilon}, \tilde{N}}, \omega_{\tilde{\varepsilon}}=\operatorname{Supp}\left(\mu_{\tilde{\varepsilon}, \tilde{N}}\right)$. We can further check, since $\tilde{h}_{\mathrm{ex}}=|\log \tilde{\varepsilon}|^{4}$, that from (5.19), (5.26) in Proposition 5.6, we have, as $\tilde{\varepsilon} \rightarrow 0$,

$$
\left|\omega_{\tilde{\varepsilon}}\right|=\left|B_{1}\right|+o(1) \quad\left\|h_{\tilde{\varepsilon}, \tilde{N}}-\tilde{h}_{\mathrm{ex}}\right\|_{H^{1}}^{2}+\pi \tilde{N}\left|\log \varepsilon^{\prime}\right|=\frac{1}{2} \tilde{h}_{\mathrm{ex}}\left|B_{1}\right|\left|\log \varepsilon^{\prime}\right|+o\left(\tilde{h}_{\mathrm{ex}}\right) .
$$

In (6.52), $\tilde{P}$ is such that $\tilde{P}$-a.e. $j \in \mathcal{A}_{1}$, and is the limit of the probability measures $\left\{P_{\tilde{\varepsilon}}\right\}_{\varepsilon}$. Using Remark 6.4, the measure $\tilde{P}$ is the limit of the image of the normalized Lebesgue measure on $\omega_{\tilde{\varepsilon}}$ by $\varphi: x \mapsto j\left(u_{x}, A_{x}\right)$, where

$$
u_{x}(y)=\tilde{u}_{\varepsilon}\left(x+\ell_{\varepsilon} y\right)=u_{\varepsilon}\left(\sigma x+\ell_{\varepsilon} y\right), \quad A_{x}(y)=\ell_{\varepsilon} \tilde{A}_{\varepsilon}\left(x+\ell_{\varepsilon} y\right)=\ell_{\varepsilon} u_{\varepsilon}\left(\sigma x+\ell_{\varepsilon} y\right),
$$

while $P_{\varepsilon}$ is the image of the normalized Lebesgue measure on $B_{\tilde{x}_{\varepsilon}}^{\sigma}$ by the usual blow-up map $x \mapsto j_{\varepsilon}^{\prime}(x+\cdot)$ which, changing the variable to $\tilde{x}$, is equal to the image of the normalized Lebesgue measure on $B_{\tilde{x}_{\varepsilon}}^{1}$ by $\varphi$. From $\left|\omega_{\tilde{\varepsilon}}\right| \sim\left|B_{1}\right|$ and $\omega_{\tilde{\varepsilon}} \subset B_{\tilde{x}_{\varepsilon}}^{1}$, we then deduce that $\left\{P_{\varepsilon}\right\}_{\varepsilon}$ and $\left\{P_{\tilde{\varepsilon}}\right\}_{\varepsilon}$ have the same limit, i.e. that $\tilde{P}=P$. Then (6.52), (6.53) yield

$$
\tilde{G}_{\varepsilon}\left(\tilde{u}_{\varepsilon}, \tilde{A}_{\varepsilon}, B_{1}^{\tilde{x}_{\varepsilon}}\right) \geq \frac{1}{2} \tilde{h}_{\mathrm{ex}}\left|B_{1}\right| \log \frac{1}{\tilde{\varepsilon} \sqrt{\tilde{h}_{\mathrm{ex}}}}+\tilde{h}_{\mathrm{ex}}\left|B_{1}\right|\left(\int W_{U}(j) d P(j)+\frac{\gamma}{2 \pi}\right)+o\left(\tilde{h}_{\mathrm{ex}}\right),
$$

where $P=\lim _{\varepsilon} P_{\varepsilon}$ is concentrated on $\mathcal{A}_{1}$. Then, from (6.51),

$$
\liminf _{\varepsilon \rightarrow 0} \frac{1}{h_{\mathrm{ex}}} \mathbf{f}_{\varepsilon}\left(P_{\varepsilon}\right) \geq \int W_{U}(j) d P(j)+\frac{\gamma}{2 \pi} .
$$

$\square$

Step 4: $\left\{Q_{\varepsilon}\right\}_{\varepsilon}$ is tight. A consequence of (6.54) and Proposition 4.1 below is that the function $\mathbf{f}_{\varepsilon}$ is bounded below independently of $\varepsilon$, thus the results of Section 2 apply. The measures $Q_{\varepsilon}$ are regular from their definition hence given $\delta>0$ there exists compact sets $K_{\varepsilon}$ in $\mathcal{P}$ such that $Q_{\varepsilon}\left(K_{\varepsilon}\right)>1-\delta$, and since $h_{\mathrm{ex}}{ }^{-1} \int \mathbf{f}_{\varepsilon}(P) d Q_{\varepsilon}(P)<C$ from (6.50) and the energy upper bound, we can also require that $h_{\mathrm{ex}}{ }^{-1} \mathbf{f}_{\varepsilon}<1 / \delta$ on $K_{\varepsilon}$.

Now assume $P_{\varepsilon} \in K_{\varepsilon}$ for each $\varepsilon>0$. Then $\mathbf{f}_{\varepsilon}\left(P_{\varepsilon}\right) / h_{\mathrm{ex}}$ is bounded independently of $\varepsilon$ and therefore from the previous step and after taking a subsequence, $P_{\varepsilon} \rightarrow P$. This shows that the hypotheses of Lemma 2.1 are satisfied and thus that any subsequence of $\left\{Q_{\varepsilon}\right\}_{\varepsilon}$ has a convergent subsequence. In addition, we deduce that $Q$-almost every $P$ satisfies that $P$-almost every $j \in \mathcal{A}_{1}$. $\square$

Step 5: Conclusion. Combining the convergence of $\left\{Q_{\varepsilon}\right\}_{\varepsilon}$ and (6.54), we deduce with the help of Lemma 2.2 that

$$
\liminf _{\varepsilon \rightarrow 0} \frac{1}{h_{\mathrm{ex}}} \int \mathbf{f}_{\varepsilon}(P) d Q_{\varepsilon}(P) \geq \int\left(\int W_{U}(j) d P(j)\right) d Q(P)+\frac{\gamma}{2 \pi} .
$$

It remains to show that

$$
\int\left(\int W_{U}(j) d P(j)\right) d Q(P)=\int W_{U}(j) d \bar{P}(j)
$$

where $\bar{P}=\lim _{\varepsilon} P_{\varepsilon}$ and $P_{\varepsilon}$ is the push-forward of the normalized uniform measure on $\omega_{\varepsilon}^{\prime}$ by the map $x \mapsto j_{\varepsilon}^{\prime}(x+\cdot)$ where $j_{\varepsilon}^{\prime}$ is the current defined from (6.10).

But, if $\varphi$ is a continuous and bounded function on $X$, by definition of $Q_{\varepsilon}$ we have

$$
\int \varphi d P_{\varepsilon}=\int\left(\int \varphi d P\right) d Q_{\varepsilon}(P)+o(1)
$$

since $\left|\omega_{\varepsilon}^{\prime}\right| \sim \Omega_{\sigma}$. Hence, passing to the limit, we find

$$
\int \varphi d \bar{P}=\int\left(\int \varphi d P\right) d Q(P)
$$

It is straightforward to check that this equality extends to positive measurable functions, and in particular to $W$, which was proven to be measurable in Proposition 4.1. This proves (6.56). In addition since $Q$ almost every $P$ satisfies $j \in \mathcal{A}_{1}$, and since $\bar{P}=\int P d Q(P)$, we also have that $\bar{P}$ almost every $j \in \mathcal{A}_{1}$. Renaming $\bar{P}$ by $P$, and since $\left|\Omega_{\sigma}\right| \sim|\Omega|$ as $\varepsilon \rightarrow 0$, combining (6.50), (6.55) and (6.56) proves (6.47). $\square$

### 6.4 Proof of Theorem 5

We may now combine the results of Propositions 6.3, 6.6, Lemma 5.8 and the upper bound of Theorem 7 below to prove Theorem 5.

Assertion 2 of the Theorem is part of Theorem 7 below. For Assertion 1, in view of Remark 6.4, propositions 6.3 and 6.6 imply, for a suitable choice of $N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}$, the convergence of $P_{\varepsilon}$ to a translation invariant measure $P$ on $L_{\text {loc }}^{p}$ such that (1.49) holds.

We next prove (1.50). We have seen in the subsections just above that the upper bound condition implies $F_{\varepsilon}\left(u_{\varepsilon}, A_{1, \varepsilon}\right) \leq C h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|$ or, blowing-up, $F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \leq C\left|\omega_{\varepsilon}^{\prime}\right|$. We may write $\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)-\mu_{\varepsilon, N}=\operatorname{curl} j_{1, \varepsilon}+\alpha+\beta$, where

$$
\alpha=\operatorname{curl} A_{1, \varepsilon}-\mu_{\varepsilon, N}, \quad \beta=\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)-\operatorname{curl} A_{1, \varepsilon}-\operatorname{curl} j_{1, \varepsilon} .
$$

From (6.12) we have $\|\alpha\|_{L^{2}}^{2} \leq C\left(F_{\varepsilon}{ }^{\prime}+\left|\omega_{\varepsilon}^{\prime}\right|\right) \leq C h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|$, hence $\|\alpha\|_{W^{-1, p}} \leq C \sqrt{N}$. The same bound holds for $\beta$ from (5.33). Finally, from (6.12), we have $\int\left|j^{\prime}\right|^{p} \leq C\left(F_{\varepsilon}^{\prime}+\left|\omega_{\varepsilon}^{\prime}\right|\right) \leq C N$. Rescaling this relation, we get

$$
\|j\|_{L^{p}(\Omega)} \leq h_{\mathrm{ex}}{ }^{\frac{1}{2}-\frac{1}{p}}\left\|j^{\prime}\right\|_{L^{p}\left(\Omega_{\varepsilon}^{\prime}\right)} \leq C h_{\mathrm{ex}}{ }^{\frac{1}{2}-\frac{1}{p}} N^{\frac{1}{p}} \leq C N^{\frac{1}{2}}
$$

where we have used the fact that $N \leq \frac{h_{\mathrm{ex}}|\Omega|}{2 \pi} \leq C h_{\mathrm{ex}}$. Therefore $\left\|\operatorname{curl} j_{1, \varepsilon}\right\|_{W^{-1, p}} \leq C \sqrt{N}$, which concludes the proof of (1.50).

It remains to prove the statement concerning minimizers $\left\{\left(u_{\varepsilon}, A_{\varepsilon}\right)\right\}_{\varepsilon}$ of $G_{\varepsilon}$. In the case of small applied fields $h_{\mathrm{ex}} \leq \varepsilon^{-\beta}$, Corollary 7.1 gives $G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq \min _{N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}} G_{\varepsilon}^{N}+C N_{0}$ hence Proposition 6.3 applies. Comparing the lower bound (6.46) to the upper bound (7.2) in Theorem 7, we deduce that $N$ minimizes the right-hand side and that

$$
\int W_{U}(j) d P(j) \leq \min _{\mathcal{A}_{m_{\lambda}}} W .
$$

Since $P$ is supported on $\mathcal{A}_{m_{\lambda}}$, we obtain that $P$-a.e. $j$ minimizes $W_{U}$ over $\mathcal{A}_{m_{\lambda}}$. Since minimizers of $W_{U}$ are independent of $U$, we have the result.

In the case of large applied fields $|\log \varepsilon|^{4} \ll \frac{1}{\varepsilon^{2}}$, Corollary 7.2 yields

$$
\min G_{\varepsilon} \leq \frac{h_{\mathrm{ex}}}{2}|\Omega|\left|\log \varepsilon^{\prime}\right|+|\Omega| h_{\mathrm{ex}}\left(\min _{\mathcal{A}_{1}} W+\frac{\gamma}{2 \pi}+o(1)\right),
$$

thus Proposition 6.6 applies and comparing the above to (6.47), we deduce that there is equality and that

$$
\int W_{U}(j) d P(j) \leq \min _{\mathcal{A}_{1}} W .
$$

We again deduce that $P$-almost every $j$ minimizes $W$ over $\mathcal{A}_{1}$. From (5.26) in Proposition 5.6, we get that (1.49) holds.

Note that Theorem 5 implies Theorem 4 since, from (5.25) in Proposition 5.6, if $h_{\mathrm{ex}}=$ $\lambda|\log \varepsilon|$ with $\lambda>\lambda_{\Omega}$ then $G_{\varepsilon}^{N}-G_{\varepsilon}^{N_{0}}=O(1)$ as $\varepsilon \rightarrow 0$.

**Remark 6.7**. If we had chosen from the beginning $N=\bar{N}=\frac{1}{2 \pi} \nu_{\varepsilon}\left(\Omega_{\varepsilon}^{\prime}\right)$ as indicated in footnote in the proof of Proposition 6.1, the we would obtain the lower bound (1.49) with that $\bar{N}$. Combining with the upper bound of Theorem 7 we may deduce that $G_{\varepsilon}^{\bar{N}}=\min _{N \in \mathbb{N}} G_{\varepsilon}^{N}+$ $o(\bar{N})+o\left(N_{0}\right)$. A careful examination of the variation of $G_{\varepsilon}^{N}$ with $N$, based on Lemma 5.4 should then allow to obtain that $\bar{N}=N_{0}^{-}$or $N_{0}^{+}$up to an error which is quantified by the examination of the growth of $G_{\varepsilon}^{N}=G_{\varepsilon}^{N_{0}}$ (this is quite delicate, though). We expect this error to be 0 for small enough applied fields, in particular for $h_{\mathrm{ex}}<H_{c_{1}}+O(\sqrt{|\log \varepsilon|})$.

## 7 Upper bound

In this section, we use the notation of Section 5, in particular the definitions of $h_{\varepsilon, N}, \omega_{\varepsilon, N} \ldots$ can be found there. We make here, and here only, the assumption that $\Omega$ is convex. This guarantees the smoothness of the solutions to the obstacle problem (A.1), see below. We do not believe this is a serious restriction, but the possible presence of cusps in the coincidence set would certainly add technical difficulties to our construction.

We prove the upper bound matching the lower bound of Theorem 5 (recall the definition of $G_{\varepsilon}^{N}$ in (1.41)):

**Theorem 7**. Assume that $\Omega$ is convex and that (1.48) holds. Then for any family of integers $\{N\}$ depending on $\varepsilon$ and satisfying

$$
1 \ll N \leq \frac{|\Omega| h_{\mathrm{ex}}}{2 \pi}, \quad \text { as } \varepsilon \rightarrow 0
$$

the following holds:

- 1.  There exists $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ such that, as $\varepsilon \rightarrow 0$,

  

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq G_{\varepsilon}^{N}+N\left(\frac{2 \pi}{m_{\lambda}} \min _{\mathcal{A}_{m_{\lambda}}} W+\gamma+o(1)\right),
$$

  where $\lambda \in\left[\lambda_{\Omega},+\infty\right]$ is the limit of $h_{\mathrm{ex}} /|\log \varepsilon|$ as $\varepsilon \rightarrow 0$, where $\mathcal{A}_{m_{\lambda}}$ is as in Definition 1.1, and where $\varepsilon^{\prime}=\varepsilon \sqrt{h_{\mathrm{ex}}}$.

- 2.  Let $1<p<2$ be given. For any probability $P$ on $L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ which is invariant under the action of translations and concentrated on $\mathcal{A}_{m_{\lambda}}$, there exists $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ such that, letting $P_{\varepsilon}$ be the push-forward of the normalized Lebesgue measure on $\omega_{\varepsilon, N}$ by the map $x \mapsto \frac{1}{\sqrt{h_{\mathrm{ex}}}} j\left(u_{\varepsilon}, A_{\varepsilon}\right)\left(x+\frac{}{\sqrt{h_{\mathrm{ex}}}}\right)$, we have as $\varepsilon \rightarrow 0, P_{\varepsilon} \rightarrow P$ weakly and

  

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq G_{\varepsilon}^{N}+N\left(\frac{2 \pi}{m_{\lambda}} \int W_{K}(j) d P(j)+\gamma+o(1)\right) .
$$

**Corollary 7.1**. Under the same assumptions, we have

$$
\min G_{\varepsilon} \leq \min _{N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}} G_{\varepsilon}^{N}+C N_{0} \leq C h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right| .
$$

> [!proof]- Proof
> To obtain an upper bound, we apply the result above with $N=N_{0}^{-}$and $N=N_{0}^{+}$ (recall that $N_{0}$ is not necessarily an integer) and use (5.25) in Proposition 5.6. $\square$



**Corollary 7.2**. Under the same assumptions, if $|\log \varepsilon|^{4} \ll h_{\mathrm{ex}} \ll \frac{1}{\varepsilon^{2}}$, we have

$$
\min G_{\varepsilon} \leq \frac{1}{2}|\Omega| h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|+h_{\mathrm{ex}}|\Omega|\left(\min _{\mathcal{A}_{1}} W+\frac{\gamma}{2 \pi}+o(1)\right) .
$$

> [!proof]- Proof
> This follows from (7.2) applied with $N=N_{0}^{-}$, (5.26) in Proposition 5.6, $\left|\omega_{\varepsilon, N}\right| \leq|\Omega|$ and $\lambda=+\infty$. $\square$



We now prove Theorem 7.

### 7.1 Properties of $\omega_{\varepsilon, N}$

The convexity of $\Omega$ guarantees that the coincidence sets $\left\{\omega_{m}\right\}_{m}$ for the minimizers of (A.1) are convex (Friedman-Phillips, \[FP\], see also \[Ka\], \[DM\]). Then the density criterion of Caffarelli \[Caf\] and regularity improvement of Kinderlehrer-Nirenberg \[KN\] and Isakov \[Is\] imply that it is in fact analytic for any $m$. We state a density estimate which is uniform with respect to $m \in\left(\underline{h}_{0}, 1\right]$. This is the only place where we use the assumption that $\Omega$ is convex.

**Lemma 7.3**. Assume $\Omega$ is convex (so that (1.31) is satisfied), and let $L_{m}$ be as in Proposition A.1. Then there exists $\alpha>0$ and $r_{0}>0$ such that for any $m \in\left(\underline{h}_{0}, 1\right]$, any $r<r_{0}$, and any $x \in \omega_{m}$

$$
\frac{\left|\omega_{m} \cap B\left(x, L_{m} r\right)\right|}{\left|B\left(x, L_{m} r\right)\right|} \geq \alpha .
$$

> [!proof]- Proof
> We call $d(r)$ the density ratio above. Since $\omega_{m}$ is convex, $r \mapsto d(r)$ is decreasing. But from Proposition A.1, the diameter of $\omega_{m}$ is bounded by $C L_{m}$ and $\left|\omega_{m}\right| \geq c L_{m}^{2}$, where $c, C>0$ are independent of $m \in\left(\underline{h}_{0}, 1\right]$. Therefore $d(C) \geq c / C^{2}$. Letting $\alpha=c / C^{2}$ and $r_{0}=C$ proves the lemma. $\square$



Now assume the hypothesis of Theorem 7 are satisfied. Then Lemma 5.1 applies and $\mu_{\varepsilon, N}:=-\Delta h_{\varepsilon, N}+h_{\varepsilon, N}=m_{\varepsilon, N} h_{\mathrm{ex}} \mathbf{1}_{\omega_{\varepsilon, N}}$ where $m_{\varepsilon, N}$ satisfies (5.2) and $m_{\varepsilon, N} h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|=2 \pi N$. Let

$$
\ell_{\varepsilon}^{\prime}=\frac{1}{\sqrt{m_{\varepsilon, N} h_{\mathrm{ex}}}} .
$$

We have $\left(\ell_{\varepsilon}^{\prime}\right)^{-2}\left|\omega_{\varepsilon, N}\right| \in 2 \pi \mathbb{N}$. Rescaling the previous lemma we find

**Corollary 7.4**. There exists $\alpha>0$ such that for any $R>0$, any $\varepsilon$ small enough depending on $R$, and $x \in \omega_{\varepsilon, N}$ we have $\left|\omega_{\varepsilon, N} \cap B\left(x, R \ell_{\varepsilon}^{\prime}\right)\right| \geq \alpha\left|B\left(x, R \ell_{\varepsilon}^{\prime}\right)\right|$.

> [!proof]- Proof
> From Proposition 5.6 we have $\ell_{\varepsilon}^{\prime} \ll L_{\varepsilon}$, where $L_{\varepsilon}$ is the value of $L_{m}$ corresponding to $m=m_{\varepsilon, N}$. Thus, if $\varepsilon$ is small enough, we have $R \ell_{\varepsilon}^{\prime} \leq r_{0} L_{\varepsilon}$, and the previous lemma applies. $\square$



### 7.2 Definition of the test current

The construction follows similar lines as \[SS4\], Chapters 7 and 10, but the estimates must be more precise as only an error of $o(1)$ per vortex is allowed. From now on we assume (1.31), (1.48) and (7.1). We write for simplicity $\omega_{\varepsilon}$ instead of $\omega_{\varepsilon, N}$ and $m_{\varepsilon}$ instead of $m_{\varepsilon, N}$.

Let $R \in 4 \pi \mathbb{N}$ be given. We tile $\mathbb{R}^{2}$ in the obvious way by a collection $\left\{\mathcal{K}_{i}\right\}_{i}$ of squares of sidelength $2 R \ell_{\varepsilon}^{\prime}$. We let

$$
I=\left\{i, \mathcal{K}_{i} \subset \omega_{\varepsilon}, \operatorname{dist}\left(\mathcal{K}_{i}, \partial \omega_{\varepsilon}\right) \geq \ell_{\varepsilon}^{\prime}\right\}, \quad \tilde{\omega}_{\varepsilon}=\cup_{i \in I} \mathcal{K}_{i} \quad \hat{\omega}_{\varepsilon}=\omega_{\varepsilon} \backslash \tilde{\omega}_{\varepsilon} .
$$

To prove the first item of the theorem, we apply Corollary 4.4 to a minimizer of $W$ to find $j_{R}$ in $K_{R}$ such that $j_{R} \cdot \tau$ on $\partial K_{R}$ where $K_{R}=[-R, R]^{2}$. To prove the second item, let $P$ concentrated on $\mathcal{A}_{m_{\lambda}}$ be given, and let us define $\bar{P}$ to be the push-forward of $P$ under the rescaling $j \mapsto \frac{1}{\sqrt{m_{\lambda}}} j\left(\frac{\cdot}{\sqrt{m_{\lambda}}}\right)$. Then $\bar{P}$ is concentrated on $\mathcal{A}_{1}$ and from (1.9), we have

$$
\int W_{K}(j) d \bar{P}(j)=\frac{1}{m_{\lambda}} \int W_{K}(j) d P(j)+\frac{1}{4} \log m_{\lambda}
$$

We then apply Corollary 4.5 to the probability $\bar{P}$, it gives again a $j_{R}$ in $K_{R}$ such that $j_{R} \cdot \tau=0$ on $\partial K_{R}$. We continue the construction in the same way in either of these two cases.

We next extend $j_{R}$ by periodicity to $\mathbb{R}^{2}$ and, denoting by $c_{0}$ the center of $\mathcal{K}_{i_{0}}$, where $i_{0} \in I$ is arbitrary, we let

$$
\tilde{\jmath}_{\varepsilon}(x)= \begin{cases}\frac{1}{\ell_{\varepsilon}^{\prime}} j_{R}\left(\frac{x-c_{0}}{\ell_{\varepsilon}^{\prime}}\right) & \text { in } \tilde{\omega}_{\varepsilon} \\ 0 & \text { in } \mathbb{R}^{2} \backslash \tilde{\omega}_{\varepsilon} .\end{cases}
$$

In particular, letting $\widetilde{\Lambda}=\left(c_{0}+\ell_{\varepsilon}^{\prime} \Lambda_{R}\right) \cap \tilde{\omega}_{\varepsilon}$, where $\Lambda_{R}$ denotes the support of $\nu_{R}$, and since $\tilde{\jmath}_{\varepsilon} \cdot \tau=0$ on $\partial \tilde{\omega}_{\varepsilon}$, we have

$$
\operatorname{curl} \tilde{\jmath}_{\varepsilon}=2 \pi \sum_{p \in \widetilde{\Lambda}} \delta_{p}-m_{\varepsilon} h_{\mathrm{ex}} \mathbf{1}_{\tilde{\omega}_{\varepsilon}}, \quad \text { in } \mathbb{R}^{2}
$$

We define a current $\hat{\jmath}_{\varepsilon}$ as follows. First we note that since $\left|\mathcal{K}_{i}\right|,\left|\omega_{\varepsilon}\right| \in 2 \pi \ell_{\varepsilon}^{\prime 2} \mathbb{N}$, we have $\left|\hat{\omega}_{\varepsilon}\right| \in 2 \pi \ell_{\varepsilon}^{\prime 2} \mathbb{N}$. Then, using Corollary 7.4 we may - we omit the cumbersome details - find disjoint measurable sets $\mathcal{C}_{1}, \ldots, \mathcal{C}_{n}$ and $y_{i} \in \mathcal{C}_{i}$ such that, for some $c, C>0$ independent of $R, \varepsilon$,

$$
\mathbf{1}_{\hat{\omega}_{\varepsilon}}=\sum_{i} \mathbf{1}_{\mathcal{C}_{i}}, \quad\left|\mathcal{C}_{i}\right|=2 \pi \ell_{\varepsilon}^{\prime 2}, \quad B\left(y_{i}, c \ell_{\varepsilon}^{\prime}\right) \subset \mathcal{C}_{i} \subset B\left(y_{i}, C \ell_{\varepsilon}^{\prime}\right) .
$$

We let $j_{i}=-\nabla^{\perp} f_{i}$, where

$$
\begin{cases}-\Delta f_{i}=2 \pi \delta_{y_{i}}-m_{\varepsilon} h_{\mathrm{ex}} \mathbf{1}_{C_{i}} & \text { in } B\left(y_{i}, C \ell_{\varepsilon}^{\prime}\right) \\ \partial_{\nu} f_{i}=0 & \text { on } \partial B\left(y_{i}, C \ell_{\varepsilon}^{\prime}\right),\end{cases}
$$

and then, letting $j_{i}=0$ on $\mathbb{R}^{2} \backslash B\left(y_{i}, C \ell_{\varepsilon}^{\prime}\right)$, we let $\hat{\jmath}_{\varepsilon}=\sum_{i=1}^{n} j_{i}$. We have, letting $\widehat{\Lambda}=$ $\left\{y_{1}, \ldots, y_{n}\right\}$,

$$
\operatorname{curl} \hat{\jmath}_{\varepsilon}=2 \pi \sum_{p \in \widehat{\Lambda}} \delta_{p}-m_{\varepsilon} h_{\mathrm{ex}} \mathbf{1}_{\hat{\omega}_{\varepsilon}} .
$$

Finally we let $j_{\varepsilon}=\tilde{\jmath}_{\varepsilon}+\hat{\jmath}_{\varepsilon}, \Lambda=\widetilde{\Lambda} \cup \widehat{\Lambda}$. We have

**Proposition 7.5**. The current $j_{\varepsilon}$ satisfies

$$
\begin{cases}\operatorname{curl} j_{\varepsilon}=2 \pi \sum_{p \in \Lambda} \delta_{p}-h_{\mathrm{ex}} m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}} & \text { in } \mathbb{R}^{2} \\ j_{\varepsilon}=0 & \text { on } \mathbb{R}^{2} \backslash \Omega .\end{cases}
$$

Moreover

$$
\limsup _{\eta \rightarrow 0} \frac{1}{m_{\varepsilon} h_{\mathrm{ex}}\left|\omega_{\varepsilon}\right|}\left(\frac{1}{2} \int_{\Omega \backslash \cup_{p \in \Lambda} B\left(p, \eta \ell_{\varepsilon}^{\prime}\right)}\left|j_{\varepsilon}\right|^{2}+\pi \# \Lambda \log \eta\right) \leq \frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{R^{2}}+o_{\varepsilon}(1),
$$

where $\lim _{\varepsilon \rightarrow 0} o_{\varepsilon}(1)=0$. Finally, there exists $\eta_{0}>0$ such that for any $\varepsilon$ small enough, any $p \in \Lambda$ and any $q \in$ $[1,+\infty)$ we have

$$
\left\|j_{\varepsilon}-\nabla^{\perp} \log |\cdot-p|\right\|_{L^{q}\left(B\left(p, \eta_{0} \ell_{\varepsilon}^{\prime}\right)\right)} \leq C_{q} \ell_{\varepsilon}^{\prime \frac{2}{q}-1} .
$$

> [!proof]- Proof
> The fact that $\operatorname{curl} j_{\varepsilon}=2 \pi \sum_{p \in \Lambda} \delta_{p}-h_{\mathrm{ex}} m_{\varepsilon}$ is obvious, and $j_{\varepsilon}=0$ on $\Omega^{c}$ follows from the definition of $j_{\varepsilon}$ and the fact that $d\left(\omega_{\varepsilon}, \Omega^{c}\right) \geq C \ell_{\varepsilon}^{\prime}$ if $\varepsilon$ is small enough. This is a consequence of the fact that on $\omega_{\varepsilon}$ we have $h_{\varepsilon, N}=m_{\varepsilon, N} h_{\mathrm{ex}}$ while on $\partial \Omega$ we have $h_{\varepsilon, N}=h_{\mathrm{ex}}$. The difference is
>
> $$
> \Delta=h_{\mathrm{ex}}\left(m_{0, \varepsilon}-m_{\varepsilon, N}+1-m_{0, \varepsilon}\right)=c_{\varepsilon, N}+\frac{1}{2}\left|\log \varepsilon^{\prime}\right| \approx \frac{1}{2}\left|\log \varepsilon^{\prime}\right|,
> $$
>
> using (5.12). It follows using (5.20) that $d\left(\omega_{\varepsilon}, \Omega^{c}\right) \geq \sqrt{\left|\log \varepsilon^{\prime}\right| / h_{\mathrm{ex}}} \gg \ell_{\varepsilon}^{\prime}$. We estimate $\hat{\jmath}_{\varepsilon}$. From (7.6), $f_{i}(y)=-\log \left|y-y_{i}\right|+g_{i}\left(\left(y-y_{i}\right) / \ell_{\varepsilon}^{\prime}\right)$, where $g_{i}$ solves $\Delta g_{i}(x)=\mathbf{1}_{\mathcal{C}_{i}}\left(y_{i}+\ell_{\varepsilon}^{\prime} x\right)$ in $B(0, C)$ and $\partial_{\nu} g_{i}=0$ on $\partial B(0, C)$. Since $\mathbf{1}_{\mathcal{C}_{i}} \in L^{\infty}$, elliptic regularity implies that $\left\|\nabla g_{i}\right\|_{L^{q}} \leq C_{q}$ for every $q \in[1,+\infty)$. We easily deduce that
>
> $$
> \left\|j_{i}-\nabla^{\perp} \log \left|\cdot-y_{i}\right|\right\|_{L^{q}\left(B\left(y_{i}, C \ell_{\varepsilon}^{\prime}\right)\right)} \leq C_{q} \ell_{\varepsilon}^{\prime^{\frac{2}{q}}-1} .
> $$
>
> Since $j_{i}=0$ outside $B\left(y_{i}, C \ell_{\varepsilon}^{\prime}\right)$ we deduce
>
> $$
> \left\|j_{i}\right\|_{L^{q}\left(\mathbb{R}^{2} \backslash B\left(y_{i}, c \ell_{\varepsilon}^{\prime}\right)\right)} \leq C_{q} \ell_{\varepsilon}^{\prime \frac{2}{q}-1}\left(1+c^{2-q}\right),
> $$
>
> $$
> \left\|j_{i}\right\|_{L^{2}\left(\mathbb{R}^{2} \backslash B\left(y_{i}, c \ell_{\varepsilon}^{\prime}\right)\right)} \leq C\left(1+\log \frac{1}{c}\right) .
> $$
>
> Then we compute estimates for $\tilde{\jmath}_{\varepsilon}$. Since $j_{R}$ is defined independently of $\varepsilon$, there exists $\eta_{0}>0$ (depending on $R$ ) which bounds from below the distances between the points in $\Lambda_{R}$ and between $\Lambda_{R}$ and $\partial K_{R}$. Since $\operatorname{div} j_{R}=0$ in $K_{R}$ we have that $\left\|j_{R}-\nabla^{\perp} \log |\cdot-y|\right\|_{L^{q}\left(B\left(y, \eta_{0}\right)\right)} \leq C_{q}$ for any $y \in \Lambda_{R}$ and moreover $j_{R} \in C_{\text {loc }}^{\infty}\left(K_{R} \backslash \Lambda_{R}\right)$. It follows that $\forall y \in \widetilde{\Lambda}$ and $\forall q \in[1,+\infty)$ we have
>
> $$
> \left\|\tilde{\jmath}_{\varepsilon}-\nabla^{\perp} \log \mid \cdot-y\right\|_{L^{q}\left(B\left(y, \eta_{0} \ell_{\varepsilon}^{\prime}\right)\right)} \leq C_{q} \ell_{\varepsilon}^{\prime \frac{2}{q}-1} .
> $$
>
> Moreover, since $j_{R}$ is uniformly locally bounded in $L^{q^{\prime}}$, for every $q^{\prime} \in[1,2)$, we have for every $x \in \mathbb{R}^{2}$ and every $M>0$
>
> $$
> \left\|\tilde{\jmath}_{\varepsilon}\right\|_{L^{q^{\prime}}\left(B\left(x, M \ell_{\varepsilon}^{\prime}\right)\right)} \leq C_{q^{\prime}} M^{\frac{2}{q^{\prime}}} \ell_{\varepsilon}^{\prime \frac{2}{q^{\prime}}-1} .
> $$
>
> We are ready to derive estimates for $j_{\varepsilon}=\tilde{\jmath}_{\varepsilon}+\sum_{i=1}^{n} j_{i}$. First we note that from (7.5) we have that $\left|y_{i}-y_{j}\right|$ and $d\left(y_{i}, \tilde{\omega}_{\varepsilon}\right)$ are bounded below by $c \ell_{\varepsilon}^{\prime}$, if $i \neq j$, therefore since $\operatorname{Supp} j_{i} \subset B\left(y_{i}, C \ell_{\varepsilon}^{\prime}\right)$ and $\operatorname{Supp} \tilde{\jmath}_{\varepsilon} \subset \tilde{\omega}_{\varepsilon}$ the overlap number of the supports of $\tilde{\jmath}_{\varepsilon}$ and the $j_{i}$ ’s is bounded by a constant $C$ independent of $R, \varepsilon$. Moreover $\tilde{\omega}_{\varepsilon}$ is included in the complement of $\cup_{i} B\left(y_{i}, c \ell_{\varepsilon}^{\prime}\right)$.
>
> We have $\int_{\mathbb{R}^{2}} \hat{\jmath}_{\varepsilon} \cdot \tilde{\jmath}_{\varepsilon}=\sum_{i} \int_{\mathbb{R}^{2}} j_{i} \cdot \tilde{\jmath}_{\varepsilon}$, but the number of $i$ ’s for which the integrals above are nonzero is bounded by $C \frac{\left|\operatorname{Supp} \tilde{\jmath}_{\varepsilon} \cap \operatorname{Supp} \hat{\jmath}_{\varepsilon}\right|}{\ell_{\varepsilon}^{\prime 2}}$ since $\operatorname{Supp} \tilde{\jmath}_{\varepsilon} \cap \operatorname{Supp} \hat{\jmath}_{\varepsilon} \subset\left\{d\left(x, \omega_{\varepsilon}^{c}\right) \leq C \ell_{\varepsilon}^{\prime}\right\}$ and using Proposition 5.6, item 4. Applying Hölder’s inequality to each of these nonzero integrals, and using (7.11), (7.14), we deduce
>
> $$
> \int_{\mathbb{R}^{2}} \hat{\jmath}_{\varepsilon} \cdot \tilde{\jmath}_{\varepsilon} \leq C \frac{\left|\operatorname{Supp} \tilde{\jmath}_{\varepsilon} \cap \operatorname{Supp} \hat{\jmath}_{\varepsilon}\right|}{\ell_{\varepsilon}^{\prime 2}} \times C_{q} \ell_{\varepsilon}^{\prime \frac{2}{q}-1} \times C_{q^{\prime}} \ell_{\varepsilon}^{\prime \frac{2}{q^{\prime}}-1} \leq C m_{\varepsilon} h_{\mathrm{ex}} o_{\varepsilon}(1),
> $$
>
> Note that still from Proposition 5.6, item 4, $\left|\hat{\omega}_{\varepsilon}\right|=o_{\varepsilon}(1)\left|\omega_{\varepsilon}\right|$ and, since $\# \widehat{\Lambda}=\ell_{\varepsilon}^{\prime-2}(2 \pi)^{-1}\left|\hat{\omega}_{\varepsilon}\right|$ and from (7.10) applied with $q=2$ and (7.12), we deduce
>
> $$
> \left.\left.\left|\frac{1}{2} \int_{\mathbb{R}^{2} \backslash \cup_{p \in \widehat{\Lambda}} B\left(p, \eta \ell_{\varepsilon}^{\prime}\right)}\right| \widehat{\jmath}_{\varepsilon}\right|^{2}+\pi \# \widehat{\Lambda} \log \eta\left|\leq C \# \widehat{\Lambda} \leq C m_{\varepsilon} h_{\mathrm{ex}}\right| \hat{\omega}_{\varepsilon}\left|=o_{\varepsilon}(1) h_{\mathrm{ex}}\right| \omega_{\varepsilon} \right\rvert\, .
> $$
>
> Also, since by definition
>
> $$
> W\left(j_{R}, \mathbf{1}_{K_{R}}\right)=\lim _{\eta \rightarrow 0}\left(\frac{1}{2} \int_{K_{R} \backslash \cup_{p \in \Lambda_{R}} B(p, \eta)}\left|j_{R}\right|^{2}+\pi \#\left(\Lambda_{R} \cap K_{R}\right) \log \eta\right),
> $$
>
> we have, multiplying by the number of squares in $\tilde{\omega}_{\varepsilon}$, which is $\left|\tilde{\omega}_{\varepsilon}\right| \ell_{\varepsilon}^{\prime-2} / R^{2}=h_{\mathrm{ex}} m_{\varepsilon}\left|\tilde{\omega}_{\varepsilon}\right| / R^{2}$, that
>
> $$
> \lim _{\eta \rightarrow 0} \frac{1}{m_{\varepsilon} h_{\mathrm{ex}}\left|\tilde{\omega}_{\varepsilon}\right|}\left(\frac{1}{2} \int_{\mathbb{R}^{2} \backslash \cup_{p \in \widetilde{\Lambda}} B\left(p, \eta \ell_{\varepsilon}^{\prime}\right)}\left|\tilde{\jmath}_{\varepsilon}\right|^{2}+\pi \# \widetilde{\Lambda} \log \eta\right)=\frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{R^{2}},
> $$
>
> and the limit is uniform in $\varepsilon$ since, despite the notation, the left-hand side only depends on $R$. From (7.15), (7.16) and (7.17) we deduce
>
> $$
> \limsup _{\eta \rightarrow 0} \frac{1}{m_{\varepsilon} h_{\mathrm{ex}}\left|\omega_{\varepsilon}\right|}\left(\frac{1}{2} \int_{\mathbb{R}^{2} \backslash \cup_{p \in \Lambda} B\left(p, \eta \ell_{\varepsilon}^{\prime}\right)}\left|j_{\varepsilon}\right|^{2}+\pi \# \Lambda \log \eta\right) \leq\left(\frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{R^{2}} \frac{\left|\tilde{\omega}_{\varepsilon}\right|}{\left|\omega_{\varepsilon}\right|}+o_{\varepsilon}(1)\right),
> $$
>
> and this holds uniformly in $\varepsilon$. Since $\left|\hat{\omega}_{\varepsilon}\right|=o_{\varepsilon}(1)\left|\omega_{\varepsilon}\right|$, which implies that $\left|\tilde{\omega}_{\varepsilon}\right|=\left(1-o_{\varepsilon}(1)\right)\left|\omega_{\varepsilon}\right|$, we obtain (7.8). Then (7.9) follows from (7.10), (7.13). $\square$



### 7.3 Definition of the test-configuration

We next find $A_{1, \varepsilon}$ such that $\operatorname{curl} A_{1, \varepsilon}=m_{\varepsilon} h_{\mathrm{ex}} \mathbf{1}_{\omega_{\varepsilon}}=\mu_{\varepsilon, N}$, and set

$$
A_{\varepsilon}=A_{1, \varepsilon}+\nabla^{\perp} h_{\varepsilon, N} .
$$

To define $u_{\varepsilon}$, we start by defining its phase $\varphi_{\varepsilon}$ by requiring

$$
\nabla \varphi_{\varepsilon}=A_{1, \varepsilon}+j_{\varepsilon} .
$$

Indeed, denoting by $\Theta$ the phase of $\prod_{p \in \Lambda} \frac{z-p}{|z-p|}$, we have by (7.7)

$$
\operatorname{curl}\left(A_{1, \varepsilon}+j_{\varepsilon}-\nabla \Theta\right)=\mu_{\varepsilon, N}+2 \pi \sum_{p \in \Lambda} \delta_{p}-m_{\varepsilon} h_{\mathrm{ex}} \mathbf{1}_{\omega_{\varepsilon}}-2 \pi \sum_{p \in \Lambda} \delta_{p}=0,
$$

therefore $A_{1, \varepsilon}+j_{\varepsilon}-\nabla \Theta$ is the gradient of a function $\psi$, we may then let $\varphi_{\varepsilon}=\Theta+\psi$, this function is well-defined modulo $2 \pi$ in $\Omega \backslash \Lambda$ and satisfies (7.18). Hence $e^{i \varphi_{\varepsilon}}$ is well-defined in $\Omega \backslash \Lambda$ and $\nabla \varphi_{\varepsilon}=A_{1, \varepsilon}+j_{\varepsilon}$.

Fixing $M>1$, we then define

$$
\begin{gathered}
u_{\varepsilon}(x)=e^{i \varphi_{\varepsilon}(x)} \quad \text { in } \Omega \backslash \cup_{p \in \Lambda} B(p, M \varepsilon) \\
u_{\varepsilon}(x)=\frac{1}{f(M)} f\left(\frac{|x-p|}{\varepsilon}\right) e^{i \varphi(x)} \text { in } B(p, M \varepsilon),
\end{gathered}
$$

where $f$ is the modulus of the unique radial degree-one vortex $u_{0}(r, \theta)=f(r) e^{i \theta}$ (see \[BBH, Mi, HH\]). $f$ is increasing from 0 to $M$, so that in particular we deduce $\left|u_{\varepsilon}\right| \leq 1$ everywhere.

This construction is possible since, for fixed $R$, the distances between the points in $\Lambda$ are bounded below by $\eta_{0} \ell_{\varepsilon}^{\prime}$ (for some $\eta_{0}$ possibly smaller than the one used before) and $\ell_{\varepsilon}^{\prime}=\frac{1}{\sqrt{m_{\varepsilon} h_{\mathrm{ex}}}} \gg \varepsilon$ since we assume $h_{\mathrm{ex}} \ll \frac{1}{\varepsilon^{2}}$. The test-configuration ( $u_{\varepsilon}, A_{\varepsilon}$ ) is now defined and there remains to evaluate its energy and show that it satisfies (7.2), respectively (7.3).

### 7.4 Splitting of the energy of ( $u_{\varepsilon}, A_{\varepsilon}$ )

According to Proposition 5.3, we have the relation

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)=G_{\varepsilon}^{N}+F_{\varepsilon}\left(u_{\varepsilon}, A_{1, \varepsilon}\right)-\int_{\Omega}\left(1-\left|u_{\varepsilon}\right|^{2}\right)\left|\nabla h_{\varepsilon, N}\right|^{2},
$$

where

$$
\begin{aligned}
F_{\varepsilon}\left(u_{\varepsilon}, A_{1, \varepsilon}\right)=\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1, \varepsilon}} u\right|^{2} & +\left(\operatorname{curl} A_{1, \varepsilon}-\mu_{\varepsilon, N}\right)^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}} \\
& \quad+\int_{\Omega}\left(h_{\varepsilon, N}-h_{\mathrm{ex}}-c_{\varepsilon, N}\right) \mu\left(u_{\varepsilon}, A_{1, \varepsilon}\right)+c_{\varepsilon, N} \int_{\Omega}\left(\mu\left(u_{\varepsilon}, A_{1, \varepsilon}\right)-\mu_{\varepsilon, N}\right) .
\end{aligned}
$$

First we observe that $\int_{\Omega}\left(1-\left|u_{\varepsilon}\right|^{2}\right)\left|\nabla h_{\varepsilon, N}\right|^{2}=0$ since $\nabla h_{\varepsilon, N}=0$ in $\omega_{\varepsilon}$ and $\left|u_{\varepsilon}\right|=1$ outside $\cup_{p \in \Lambda} B(p, M \varepsilon)$, which is included in $\omega_{\varepsilon}$ if $\varepsilon$ is small enough. Thus $G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)=$ $G_{\varepsilon}^{N}+F_{\varepsilon}\left(u_{\varepsilon}, A_{1, \varepsilon}\right)$. There remains to evaluate $F_{\varepsilon}\left(u_{\varepsilon}, A_{1, \varepsilon}\right)$. By definition

$$
\begin{aligned}
\mu\left(u_{\varepsilon}, A_{1, \varepsilon}\right)=\operatorname{curl}\left(i u_{\varepsilon}, \nabla_{A_{1, \varepsilon}} u_{\varepsilon}\right)+\operatorname{curl} A_{1, \varepsilon}=\operatorname{curl}\left(\left|u_{\varepsilon}\right|^{2}\left(\nabla \varphi_{\varepsilon}-A_{1, \varepsilon}\right)\right) & +\mu_{\varepsilon, N} \\
& =\operatorname{curl}\left(\left|u_{\varepsilon}\right|^{2} j_{\varepsilon}\right)+\mu_{\varepsilon, N} .
\end{aligned}
$$

Since $j_{\varepsilon}=0$ on $\Omega^{c}$, we have $\int_{\Omega} \mu\left(u_{\varepsilon}, A_{1, \varepsilon}\right)=\int_{\Omega} \mu_{\varepsilon, N}=2 \pi N$. Moreover, a direct computation shows that $\mu(u, A)=0$ where $|u| \equiv 1$ so $\mu\left(u_{\varepsilon}, A_{1, \varepsilon}\right)$ is supported in $\omega_{\varepsilon}$, where $h_{\varepsilon, N}-h_{\mathrm{ex}}-c_{\varepsilon, N}=$ $-\frac{1}{2}\left|\log \varepsilon^{\prime}\right|$ (see (5.3)), so we deduce

$$
\int_{\Omega}\left(h_{\varepsilon, N}-h_{\mathrm{ex}}-c_{\varepsilon, N}\right) \mu\left(u_{\varepsilon}, A_{1, \varepsilon}\right)+c_{\varepsilon, N} \int_{\Omega}\left(\mu\left(u_{\varepsilon}, A_{1, \varepsilon}\right)-\mu_{\varepsilon, N}\right)=-\pi N\left|\log \varepsilon^{\prime}\right| .
$$

On the other hand, by choice of $\varphi_{\varepsilon}$,

$$
\int_{\Omega}\left|\nabla_{A_{1, \varepsilon}} u_{\varepsilon}\right|^{2}=\int_{\Omega}|\nabla| u_{\varepsilon}| |^{2}+\int_{\Omega}\left|u_{\varepsilon}\right|^{2}\left|\nabla \varphi_{\varepsilon}-A_{1, \varepsilon}\right|^{2}=\int_{\Omega}|\nabla| u_{\varepsilon}| |^{2}+\int_{\Omega}\left|u_{\varepsilon}\right|^{2}\left|j_{\varepsilon}\right|^{2} .
$$

Recalling that $\operatorname{curl} A_{1, \varepsilon}-\mu_{\varepsilon, N}=0$, we are thus led to

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)=G_{\varepsilon}^{N}-\pi N\left|\log \varepsilon^{\prime}\right|+\frac{1}{2} \int_{\Omega}\left|u_{\varepsilon}\right|^{2}\left|j_{\varepsilon}\right|^{2}+|\nabla| u_{\varepsilon}| |^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}} .
$$

It remains to estimate the terms on the right-hand side.

**Lemma 7.6** (Energy in $B(p, M \varepsilon)$ ). For every $p \in \Lambda$, we have

$$
\frac{1}{2} \int_{B(p, M \varepsilon)}\left|u_{\varepsilon}\right|^{2}\left|j_{\varepsilon}\right|^{2}+|\nabla| u_{\varepsilon}| |^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}}=\pi \log M+\gamma+o_{M}(1)+o_{\varepsilon}(1)
$$

where $o_{M}(1) \rightarrow 0$ as $M \rightarrow \infty$ and $o_{\varepsilon}(1) \rightarrow 0$ as $\varepsilon \rightarrow 0$, and $\gamma$ is the constant of (1.52).

> [!proof]- Proof
> From (1.52), and since $u_{0}(r, \theta)=f(r) e^{i \theta}$, we have
>
> $$
> \gamma=\lim _{M \rightarrow+\infty}\left(\frac{1}{2} \int_{0}^{M}\left(f^{\prime 2}+\frac{f^{2}}{r^{2}}+\frac{\left(1-f^{2}\right)^{2}}{2}\right) 2 \pi r d r-\pi \log M\right) .
> $$
>
> On the other hand, from (7.9) in Proposition 7.5 and since $\left|u_{\varepsilon}\right| \leq 1$, we have for any $p \in \Lambda$, by Hölder’s inequality
>
> $$
> \begin{aligned}
> & \int_{B(p, M \varepsilon)}\left|u_{\varepsilon}\right|^{2}\left|j_{\varepsilon}-\nabla^{\perp} \log \right| \cdot-p| |^{2} \leq \\
> & \qquad|B(p, M \varepsilon)|^{1-\frac{2}{q}}\left\|j_{\varepsilon}-\nabla^{\perp} \log \mid \cdot-p\right\|_{L^{q}(B(p, M \varepsilon))}^{2} \leq\left(\frac{M \varepsilon}{\ell_{\varepsilon}^{\prime}}\right)^{2-\frac{4}{q}}=o_{\varepsilon}(1),
> \end{aligned}
> $$
>
> choosing $q>2$ and since $\ell_{\varepsilon}^{\prime} \gg \varepsilon$. Moreover, choosing $q>2$ and $\frac{1}{q}+\frac{1}{q^{\prime}}=1$, we have by Hölder again
>
> $$
> \begin{aligned}
> & \left.\left|\int_{B(p, M \varepsilon)}\right| u_{\varepsilon}\right|^{2} \nabla^{\perp} \log |\cdot-p| \cdot\left(j_{\varepsilon}-\nabla^{\perp} \log |\cdot-p|\right) \mid \leq \\
> & \quad\left\|j_{\varepsilon}-\nabla^{\perp} \log |\cdot-p|\right\|_{L^{q}(B(p, M \varepsilon))}\left\|\frac{1}{|x|}\right\|_{L^{q^{\prime}}(B(0, \varepsilon))} \leq C\left(\ell_{\varepsilon}^{\prime}\right)^{\frac{2}{q}-1} \varepsilon^{\frac{2}{q^{\prime}}-1}=o_{\varepsilon}(1)
> \end{aligned}
> $$
>
> where we used (7.9) and the fact that $\ell_{\varepsilon}^{\prime} \gg \varepsilon$ by (1.48). Finally, since
>
> $$
> \int_{B(p, M \varepsilon)}\left|u_{\varepsilon}\right|^{2}\left|\nabla^{\perp} \log \right| \cdot-p| |^{2}=\int_{B(p, M \varepsilon)} \frac{f^{2}(|x| / \varepsilon)}{|x|^{2}} d x
> $$
>
> we deduce that for each $p \in \Lambda$,
>
> $$
> \int_{B(p, M \varepsilon)}\left|u_{\varepsilon}\right|^{2}\left|j_{\varepsilon}\right|^{2}=\int_{B(0, M \varepsilon)} \frac{f^{2}(|x| / \varepsilon)}{|x|^{2}}+o_{\varepsilon}(1) .
> $$
>
> Following \[SS4\] p. 210, we deduce that (7.20) holds. $\square$



Next, we consider the energy in the annuli $B\left(p, \ell_{\varepsilon}^{\prime} \eta\right) \backslash B(p, M \varepsilon)$, which are disjoint when $\eta<\eta_{0}$.

**Lemma 7.7** (Energy in the annuli). For every $p \in \Lambda$, we have

$$
\frac{1}{2} \int_{B\left(p, \ell_{\varepsilon}^{\prime} \eta\right) \backslash B(p, M \varepsilon)}\left|u_{\varepsilon}\right|^{2}\left|j_{\varepsilon}\right|^{2}+|\nabla| u_{\varepsilon}| |^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}} \leq \pi \log \frac{\eta \ell_{\varepsilon}^{\prime}}{M \varepsilon}+C \eta .
$$

> [!proof]- Proof
> Since $\left|u_{\varepsilon}\right|=1$ on the annulus $A=B\left(p, \ell_{\varepsilon}^{\prime} \eta\right) \backslash B(p, M \varepsilon)$ only the first term in (7.21) needs to be bounded. Using (7.9) in Proposition 7.5 we have for $q>2$
>
> $$
> \left.\int_{A}\left|j_{\varepsilon}-\nabla^{\perp} \log \right| \cdot-p\left\|^{2} \leq|A|^{1-\frac{2}{q}}\right\| j_{\varepsilon}-\nabla^{\perp} \log \right\rvert\, \cdot-p \|_{L^{q}(A)}^{2} \leq C_{q} \eta^{2-\frac{4}{q}} .
> $$
>
> A similar argument yields, for any $q^{\prime} \in[1,2)$,
>
> $$
> \left|\int_{A}\left(j_{\varepsilon}-\nabla^{\perp} \log |\cdot-p|\right) \cdot \nabla^{\perp} \log \right| \cdot-p| | \leq C_{q^{\prime}} \eta^{\frac{2}{q^{\prime}}-1} .
> $$
>
> We deduce, choosing for instance $q=4, q^{\prime}=1$ above,
>
> $$
> \frac{1}{2} \int_{A}\left|j_{\varepsilon}\right|^{2} \leq \frac{1}{2} \int_{A}\left|\nabla^{\perp} \log \right| \cdot-p \|^{2}+C \eta=\pi \log \frac{\eta \ell_{\varepsilon}^{\prime}}{M \varepsilon}+C \eta,
> $$
>
> proving (7.21). $\square$



From (7.19), (7.8), (7.20), (7.21), and letting $M \rightarrow+\infty, \eta \rightarrow 0$, we deduce, since $m_{\varepsilon} \rightarrow m_{\lambda}$ as $\varepsilon \rightarrow 0$ and since $2 \pi N=m_{\varepsilon} h_{\mathrm{ex}}\left|\omega_{\varepsilon}\right|$ and $\frac{\ell_{\varepsilon}^{\prime}}{\varepsilon}=\frac{1}{\sqrt{m_{\varepsilon} \varepsilon^{\prime}}}$ that for any $R>0$

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq G_{\varepsilon}^{N}+N\left(\pi \log \frac{1}{\sqrt{m_{\lambda}}}+\gamma\right)+2 \pi N \frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|}+o_{\varepsilon}(N) .
$$

We recall our choice of $j_{R}$. To prove item 1 of the theorem $j_{R}$ was the result of applying Corollary 4.4 to a minimizer of $W$, hence from (4.6) was such that

$$
\limsup _{R \rightarrow \infty} \frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq \min _{\mathcal{A}_{1}} W,
$$

so that letting $R \rightarrow \infty$ in (7.22) we find

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq G_{\varepsilon}^{N}+N\left(2 \pi\left(\min _{\mathcal{A}_{1}} W-\frac{1}{4} \log m_{\lambda}\right)+\gamma+o(1)\right) .
$$

In view of (1.12), this proves (7.2). To prove item 2 of the theorem, we chose $j_{R}$ given by Corollary 4.5 applied to $\bar{P}$, so that, using (7.4),

$$
\limsup _{R \rightarrow \infty} \frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq \int W_{K}(j) d \bar{P}(j)=\frac{1}{m_{\lambda}} \int W_{K}(j) d P(j)+\frac{1}{4} \log m_{\lambda} .
$$

By letting $R \rightarrow \infty$ in (7.22), the result (7.3) follows. To conclude the proof of the theorem, it remains to show that $P_{\varepsilon} \rightarrow P$, where $P_{\varepsilon}$ is the push-forward of the normalized Lebesgue measure on $\omega_{\varepsilon, N}$ by $x \mapsto \frac{1}{\sqrt{h_{\mathrm{ex}}}} j\left(u_{\varepsilon}, A_{\varepsilon}\right)\left(x+\frac{\cdot}{\sqrt{h_{\mathrm{ex}}}}\right)$. Equivalently it suffices to show that $\bar{P}_{\varepsilon} \rightarrow \bar{P}$ where $\bar{P}_{\varepsilon}$ is the push-forward of the normalized Lebesgue measure on $\omega_{\varepsilon, N}$ by $x \mapsto \frac{1}{\sqrt{m_{\lambda} h_{\mathrm{ex}}}} j\left(u_{\varepsilon}, A_{\varepsilon}\right)\left(x+\frac{}{\sqrt{m_{\lambda} h_{\mathrm{ex}}}}\right)$. Let $\Phi$ be a continuous function on $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$. By definition

$$
\int \Phi(j) d \bar{P}_{\varepsilon}(j)=\int_{\omega_{\varepsilon, N}} \Phi\left(\frac{1}{\sqrt{m_{\lambda} h_{\mathrm{ex}}}} j\left(u_{\varepsilon}, A_{\varepsilon}\right)\left(x+\frac{\cdot}{\sqrt{m_{\lambda} h_{\mathrm{ex}}}}\right)\right) d x .
$$

For any $\eta>0$, we also have

$$
\int \Phi(j) d \bar{P}_{\varepsilon}(j)=\int_{\left\{\text {dist }\left(x, \partial \tilde{\omega}_{\varepsilon} \geq \eta\right)\right\}} \Phi\left(\frac{1}{\sqrt{m_{\lambda} h_{\mathrm{ex}}}} j\left(u_{\varepsilon}, A_{\varepsilon}\right)\left(x+\frac{\cdot}{\sqrt{m_{\lambda} h_{\mathrm{ex}}}}\right)\right) d x+o_{\eta}(1)
$$

where $o_{\eta}(1) \rightarrow 0$ as $\eta \rightarrow 0$. On the other hand by definition of $\left(u_{\varepsilon}, A_{\varepsilon}\right), j\left(u_{\varepsilon}, A_{\varepsilon}\right)=j_{\varepsilon}+$ $\left(\left|u_{\varepsilon}\right|^{2}-1\right) j_{\varepsilon}-\left|u_{\varepsilon}\right|^{2} \nabla^{\perp} h_{\varepsilon, N}$. But $h_{\varepsilon, N}$ is constant in $\omega_{\varepsilon, N}$, and $\left(\left|u_{\varepsilon}\right|^{2}-1\right) j_{\varepsilon} \rightarrow 0$ in $L^{p}$ so we deduce that in $\left\{\right.$ dist $\left.\left(x, \partial \tilde{\omega_{\varepsilon}}\right) \geq \eta\right\}$ we have $\frac{1}{\sqrt{m_{\lambda} h_{\mathrm{ex}}}} j\left(u_{\varepsilon}, A_{\varepsilon}\right)\left(x+\frac{}{\sqrt{m_{\lambda} h_{\mathrm{ex}}}}\right) \rightarrow j_{R}$ in $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$, as $\varepsilon \rightarrow 0$. It follows that

$$
\int \Phi(j) d \bar{P}_{\varepsilon}(j)=\int_{K_{R}} \Phi\left(j_{R}(x .)\right) d x+o_{\varepsilon}(1)+o_{\eta}(1)=\int \Phi(j) d P_{R}(j)+o_{\varepsilon}(1)+o_{\eta}(1)
$$

where we have used the periodicity of $j_{R}$, and where $P_{R}$ is as in Corollary 4.5. But $P_{R} \rightarrow \bar{P}$ as $R \rightarrow \infty$ so letting $\varepsilon \rightarrow 0, \eta \rightarrow 0$, and $R \rightarrow+\infty$, we obtain the desired result.

## A Additional results on the obstacle problem

Here we gather a few results on the obstacle problem that we need at various places in the paper. Although these results may be known to experts, we have not been able to find them in the literature, so they may be of independent interest. We focus on the particular type of obstacle problem we are concerned with, which is an obstacle problem with constant obstacle. More precisely, letting $\Omega$ be any smooth bounded domain in $\mathbb{R}^{2}$, for any $m \in(-\infty, 1]$ we denote by $H_{m}$ the minimizer of

$$
\min _{H-1 \in H_{0}^{1}(\Omega)}(1-m) \int_{\Omega}|-\Delta H+H|+\frac{1}{2} \int_{\Omega}|\nabla H|^{2}+|H-1|^{2}
$$

By convex duality and the maximum principle (cf. \[Br, BS\]) it is equivalent to the obstacle problem

$$
\min _{\substack{H-1 \in H_{0}^{1}(\Omega) \\ H \geq m}} \frac{1}{2} \int_{\Omega}|\nabla H|^{2}+H^{2}
$$

We also define the coincidence set

$$
\omega_{m}=\left\{x \in \Omega \mid H_{m}(x)=m\right\} .
$$

For general references on obstacle problems we refer for example to \[KS\]. (A.2) is a standard obstacle problem where the obstacle is constant and equal to $m$, and we are interested in the properties of the coincidence set $\omega_{m}$ as $m$ varies. It is known that

$$
-\Delta H_{m}+H_{m}=m \mathbf{1}_{\omega_{m}} .
$$

Note that the regularity of $\omega_{m}$ for fixed $m$ is well-known (see \[Caf, BK\] or the survey \[Mo\]), however this is not sufficient for our purposes, since we need estimates which are uniform in $m$. More precisely let us define $h_{0}$ to be the minimizer of the unconstrained problem, i.e. the solution of

$$
\begin{cases}-\Delta h_{0}+h_{0}=0 & \text { in } \Omega \\ h_{0}=1 & \text { on } \partial \Omega,\end{cases}
$$

and set

$$
\underline{h}_{0}=\min _{\Omega} h_{0} .
$$

Then the situation is as follows:

- 1.  If $m<\underline{h}_{0}$ then $\omega_{m}=\varnothing$ and $H_{m}=h_{0}$. Thus

  

$$
\underline{h}_{0}=1-\frac{1}{2 \lambda_{\Omega}}
$$

  where $\lambda_{\Omega}$ is as in Section 1.6.

- 2.  If $\underline{h}_{0}<m \leq 1$ then $\omega_{m} \neq \varnothing$. Moreover, as $m \nearrow 1, \omega_{m} \rightarrow \Omega$, and as $m \searrow \underline{h}_{0}, \omega_{m}$ reduces to the set of points where $h_{0}$ achieves its minimum $\underline{h}_{0}$. If we assume in addition that $\underline{h}_{0}$ is achieved at a unique point $x_{0}$ then as $m \searrow \underline{h}_{0}, \omega_{m}$ is expected to shrink down to $x_{0}$ in an ellipse shape.

Our task here is to establish more precisely this behaviour, in particular obtain some uniform estimates of convergence of $\omega_{m}$ (after blow-up at a suitable scale) to an ellipse. We recall that we make the assumption (1.31). It is standard (see \[ST\]) that there exists an ellipse $E_{Q}$ of measure 1 and a nonnegative function $U_{Q}$ defined in $\mathbb{R}^{2}$ such that

$$
\Delta U_{Q}=\frac{\Delta Q}{2} \mathbf{1}_{\mathbb{R}^{2} \backslash E_{Q}}, \quad\left\{U_{Q}=0\right\}=E_{Q} .
$$

One may check that this $U_{Q}$ is unique and that

$$
U_{Q}=\mathrm{Cst}+\frac{Q}{2}-\frac{\Delta Q}{4 \pi} \log * \mathbf{1}_{E_{Q}} .
$$

This ellipse will be shown to be the limit of the coincidence sets $\omega_{m}$ as $m \searrow \underline{h}_{0}$, rescaled at a scale $L_{m}$ which is not completely obvious to guess since it contains a logarithmic factor, more precisely

$$
L_{m} \sim \sqrt{\frac{\pi\left(m-\underline{h}_{0}\right)}{\underline{h}_{0}\left|\log \left(m-\underline{h}_{0}\right)\right|}} \quad \text { as } m \searrow \underline{h}_{0} .
$$

Our main result is the following.

Proposition A.1. Let $H_{m}$ be as above the minimizer of (A.2). The following holds.

- 1.  The coincidence set $\omega_{m}$ is empty if $m<\underline{h}_{0}$ and has positive measure if $m>\underline{h}_{0} . H_{m}$ is increasing with $m$, the coincidence set $\omega_{m}$ as well, and $m \mapsto m\left|\omega_{m}\right|$ is a continuous, strictly increasing bijection from $\left[\underline{h}_{0}, 1\right]$ to $[0,|\Omega|]$.

- 2.  If $K$ is any compact subset of $\left(\underline{h}_{0}, 1\right)$ then, uniformly with respect to $m \in K$,

  

$$
\lim _{\delta \rightarrow 0} \frac{\left|\left\{x \mid d\left(x, \partial \omega_{m}\right)<\delta\right\}\right|}{\left|\omega_{m}\right|}=0, \quad \lim _{\delta \rightarrow 0} \frac{\left|\left\{m<H_{m}<m+\delta\right\}\right|}{\left|\omega_{m}\right|}=0 .
$$

- 3.  For any $\delta>0$, if $1-m$ is small enough then $x \in \Omega \backslash \omega_{m}$ implies that $d(x, \partial \Omega)^{2}<$ $(1-m)(2+\delta)$. In particular there exists a constant $C$ depending only on $\Omega$ such that

  

$$
\left|\Omega \backslash \omega_{m}\right| \leq C \sqrt{1-m} \quad\left\|\nabla H_{m}\right\|_{L^{\infty}(\Omega)} \leq C \sqrt{1-m} .
$$

- 4.  Assuming (1.31), there is a length $L_{m}$ such that

  

$$
L_{m}{ }^{2}\left|\log L_{m}\right| \sim 2 \pi\left(m-\underline{h}_{0}\right) / \underline{h}_{0} \quad \text { as } m \rightarrow \underline{h}_{0}
$$

  and such that for any $M, \delta>0$, if $m$ is sufficiently close to $\underline{h}_{0}$ then

  

$$
\begin{gathered}
\left\{d\left(x, \omega_{Q}{ }^{c}\right)>\delta L_{m}\right\} \subset \omega_{m} \subset\left\{d\left(x, \omega_{Q}\right)<\delta L_{m}\right\}, \\
\left\{\frac{H_{m}-m}{L_{m}{ }^{2}} \leq M\right\} \subset x_{0}+L_{m}\left\{U_{Q} \leq M+\delta\right\}, \\
\left\{\frac{H_{m}-m}{L_{m}{ }^{2}} \geq M\right\} \subset x_{0}+L_{m}\left\{U_{Q} \geq M-\delta\right\} .
\end{gathered}
$$

  where $\omega_{Q}=x_{0}+L_{m} E_{Q}$. In particular $\left|\omega_{m}\right| \sim L_{m}{ }^{2}$ as $m \rightarrow \underline{h}_{0}$.

The main technique is the construction of barriers:

Lemma A.2. Let $H_{m}$ be as above. Let $h$ be a continuous function. Interior barrier. If $h \geq H_{m}$ on $\partial \Omega$, if $h \geq m$ in $\Omega$ and if $-\Delta h+h \geq 0$ in $\Omega$, then

$$
h \geq H_{m} \text { in } \Omega \text {, in particular }\{h=m\} \subset \omega_{m} \text {. }
$$

Exterior barrier. If $h \leq H_{m}$ on $\partial \Omega$, if $h \geq m$ in $\Omega$ and if $-\Delta h+h \leq m \mathbf{1}_{\{h=m\}}$ in $\Omega$, then

$$
h \leq H_{m} \text { in } \Omega \text {, in particular } \omega_{m} \subset\{h=m\} \text {. }
$$

Both assertions are easy and standard applications of the maximum principle. We now turn to the proof of the proposition. First recall that from a well known result of J. Frehse (\[Fr\]), $H_{m}$ is $C^{1,1}$ and, as a consequence, $-\Delta H_{m}+H_{m}=m \mathbf{1}_{\omega_{m}}$.

> [!proof]- Proof of 1)
> If $m<\beta$, then $H_{m}+(\beta-m)$ is an interior barrier for $h_{\beta}$, thus $\omega_{m} \subset \omega_{\beta}$ (hence $\omega_{m}$ is increasing in $m$ ). If $m<\underline{h}_{0}$ then $h_{0}$ is an exterior barrier for $H_{m}$ hence $\omega_{m}=\varnothing$. If $m>\underline{h}_{0}$ and $\omega_{m}$ is negligible, then $-\Delta H_{m}+H_{m}=m \mathbf{1}_{\omega_{m}}=0$ in $\Omega$ and $H_{m}=1$ on $\partial \Omega$ hence $H_{m}=h_{0}$, which is impossible. By Lemma A. 2 too, for $m \leq m^{\prime}$ we have $H_{m} \leq H_{m^{\prime}} \leq H_{m}+\left(m^{\prime}-m\right)$, so $H_{m}$ is increasing in $m$, and also $H_{m^{\prime}} \rightarrow H_{m}$ uniformly in $\Omega$ as $m^{\prime}$ tends to $m$ from above, and then in the distributions sense too. Hence, using $-\Delta\left(H_{m^{\prime}}-H_{m}\right)+\left(H_{m^{\prime}}-H_{m}\right) \geq m \mathbf{1}_{\omega_{m^{\prime}} \backslash \omega_{m}}$, we find that $\left|\omega_{m^{\prime}} \backslash \omega_{m}\right|$ tends to zero as $m^{\prime} \rightarrow m$. It follows that $m \mapsto m\left|\omega_{m}\right|$ is a continuous strictly increasing function of $m$. For $m=\underline{h}_{0}$ it is equal to 0, while for $m=1$, it is immediate that $H_{m}=1$ and $\omega_{m}=\Omega$, so $m \mapsto m\left|\omega_{m}\right| \operatorname{maps}\left[\underline{h}_{0}, 1\right]$ to $[0,|\Omega|]$ bijectively. $\square$



> [!proof]- Proof of 2)
> Let $\omega_{m, \delta}=\left\{x \mid d\left(x, \partial \omega_{m}\right)<\delta\right\}$. Then it is true that $\lim _{\delta \rightarrow 0}\left|\omega_{m, \delta}\right|=0$, indeed $\cap_{\delta>0} \omega_{m, \delta}=\partial \omega_{m}$ and $\left|\partial \omega_{m}\right|=0$, see \[BK\]. From the previous step $\lim _{\delta \rightarrow 0}\left|\omega_{m+\delta} \backslash \omega_{m-\delta}\right|=0$. Thus for any $\varepsilon>0$ and any $m \in K$ there exists $\beta>m$ such that $\left|\omega_{\beta} \backslash \omega_{m}\right|<\varepsilon$ and then there exists $\delta>0$ such that $\left|\omega_{\beta, \delta}\right|<\varepsilon$ and $\left|\omega_{m, \delta}\right|<\varepsilon$. Then for any $m^{\prime} \in[m, \beta]$, it holds that
>
> $$
> \omega_{m^{\prime}, \delta} \subset \omega_{m, \delta} \cup\left(\omega_{\beta} \backslash \omega_{m}\right) \cup \omega_{\beta, \delta}
> $$
>
> hence $\left|\omega_{m^{\prime}, \delta}\right|<3 \varepsilon$. Then by the compactness of $K, \lim _{\delta \rightarrow 0}\left|\omega_{m, \delta}\right|=0$ uniformly in $m \in K$, which is what we want since from 1) we have that $\inf _{m \in K}\left|\omega_{m}\right|>0$.
>
> Similarly, we have $\cap_{\delta>0}\left\{m<H_{m}<m+\delta\right\}=\varnothing$ and, since $m^{\prime} \geq m$ implies $H_{m} \leq H_{m^{\prime}} \leq$ $H_{m}+\left(m^{\prime}-m\right)$, we have
>
> $$
> \left\{m^{\prime}<H_{m^{\prime}}<m^{\prime}+\delta\right\} \subset\left\{m<H_{m}<m^{\prime}+\delta\right\} .
> $$
>
> Thus for any $m \in K$ and $\varepsilon>0$, taking $\delta$ such that $\left|\left\{m<H_{m}<m+2 \delta\right\}\right|<\varepsilon$ we find $\left|\left\{m^{\prime}<H_{m^{\prime}}<m^{\prime}+\delta\right\}\right|<\varepsilon$ for any $m^{\prime} \in[m, m+\delta]$ and it follows as above that $\lim _{\delta \rightarrow 0} \mid\{m<$ $\left.H_{m}<m+\delta\right\} \mid=0$ uniformly in $m \in K$. $\square$



> [!proof]- Proof of 3)
> We let $d(x)=d(x, \partial \Omega)$ and
>
> $$
> h(x)= \begin{cases}(1-m) \frac{(d-\eta)^{2}}{\eta^{2}}+m & \text { if } d(x) \leq \eta \\ m & \text { if } d(x)>\eta .\end{cases}
> $$
>
> We claim that if $\eta$ is well-chosen and $1-m$ is small enough, the function $h$ is an interior barrier for $H_{m}$. Indeed $h(x)=f \circ d$ hence $\Delta h=f^{\prime \prime}(d)|\nabla d|^{2}+f^{\prime}(d) \Delta d$ with
>
> $$
> f^{\prime}(d)=\frac{2(1-m)}{\eta^{2}}(d-\eta) \mathbf{1}_{d \leq \eta}, \quad f^{\prime \prime}(d)=\frac{2(1-m)}{\eta^{2}} \mathbf{1}_{d \leq \eta} .
> $$
>
> In addition we have $|\nabla d|=1$ and $|\Delta d| \leq \kappa_{\Omega}$, where $\kappa_{\Omega}$ is the maximum of the curvature on $\partial \Omega$. Thus $-\Delta h+h$ is trivially positive on $\{d \geq \eta\}$ while on the set $\{d<\eta\}$ we have
>
> $$
> -\Delta h+h \geq-2 \frac{1-m}{\eta^{2}}-2 \frac{1-m}{\eta} \kappa_{\Omega}+m .
> $$
>
> Letting $\eta^{2}=(2+\delta)(1-m)$, the right-hand side is positive for $m$ close enough to 1 (depending on $\delta$ ). Then $h$ is an interior barrier for $H_{m}$ and we deduce that $\left\{d^{2}>(2+\delta)(1-m)\right\} \subset \omega_{m}$. The first result in (A.6), i.e. $|\Omega| \omega_{m} \mid \leq C \sqrt{1-m}$, follows immediately, for some appropriate $C$ depending on $\Omega$. The second assertion is a consequence of the first one, together with the estimate
>
> $$
> \left\|H_{m}\right\|_{C^{1,1}(\Omega)} \leq C,
> $$
>
> with $C$ independent of $m$ (see \[BK\]). Indeed, either $x \in \omega_{m}$ and then $\nabla H_{m}(x)=0$, or $x \notin \omega_{m}$ and since there exists $y \in \omega_{m}$ such that $|x-y| \leq C \sqrt{1-m}$, the $C^{1,1}$ estimate implies that
>
> $$
> \left|\nabla H_{m}(x)\right| \leq\left|\nabla H_{m}(y)\right|+C \sqrt{1-m}=C \sqrt{1-m} .
> $$
>
> $\square$



> [!proof]- Proof of 4)
> Let $\omega_{Q}=x_{0}+L_{m} E_{Q}$, for some $L_{m}$ to be specified below, and define $h$ to be the solution of $-\Delta h+h=m \mathbf{1}_{\omega_{Q}}$ in $\Omega$ and $h=1$ on $\partial \Omega$. Then we may express $h$ as
>
> $$
> h(x)=m \int G_{\Omega}(x, y) \mathbf{1}_{\omega_{Q}}(y) d y+h_{0}(x)
> $$
>
> where $G_{\Omega}(\cdot, y)$ is the solution of $-\Delta G_{\Omega}+G_{\Omega}=\delta_{y}$ in $\Omega$ and $G_{\Omega}=0$ on $\partial \Omega$. We further split $G_{\Omega}$ as
>
> $$
> G_{\Omega}(x, y)=-\frac{1}{2 \pi} \log |x-y|+S_{\Omega}(x, y),
> $$
>
> where $S_{\Omega}(\cdot, y)$ solves $-\Delta S_{\Omega}+S_{\Omega}=(2 \pi)^{-1} \log |\cdot-y|$ in $\Omega$, thus is $C^{1}$ locally in $\Omega$. Replacing accordingly in the expression of $h$ and writing $x=x_{0}+L_{m} x^{\prime}$, we obtain (using the fact that the volume of $E_{Q}$ is 1)
>
> $$
> h(x)=\underline{h}_{0}-\frac{m}{2 \pi} L_{m}{ }^{2} \log L_{m}+L_{m}{ }^{2} m S_{\Omega}\left(x_{0}, x_{0}\right)+L_{m}{ }^{2}\left(\frac{1}{2} Q\left(x^{\prime}\right)-\frac{m}{2 \pi} \log * \mathbf{1}_{E_{Q}}\left(x^{\prime}\right)\right)+R(x),
> $$
>
> where
>
> $$
> R(x)=\left(h_{0}(x)-\underline{h}_{0}-\frac{1}{2} L_{m}{ }^{2} Q\left(x^{\prime}\right)\right)+m \int\left(S_{\Omega}(x, y)-S_{\Omega}\left(x_{0}, x_{0}\right)\right) \mathbf{1}_{\omega_{Q}}(y) d y .
> $$
>
> The first term in $R(x)$ is the remainder of the Taylor expansion of order 2 of $h_{0}$ at $x_{0}$. It is therefore $O\left(\left|x-x_{0}\right|^{3}\right)$ and its derivatives are $O\left(\left|x-x_{0}\right|^{2}\right)$ since $h_{0}$ is analytic. Since $\left|\omega_{Q}\right|=L_{m}{ }^{2}$ and since $y \in \omega_{Q} \Longrightarrow\left|y-x_{0}\right| \leq C L_{m}$, the second term in $R(x)$ is clearly $O\left(L_{m}{ }^{2}\left|x-x_{0}\right|\right)$ and, since $S_{\Omega}$ is $C^{1}$, differentiating under the integral sign shows its derivatives are $O\left(L_{m}{ }^{2}\right)$.
>
> Differentiating twice allows to bound its second derivatives by $\left\|D^{2} S_{\Omega}\right\|_{L^{q}}\left\|\mathbf{1}_{\omega_{Q}}\right\|_{L^{q^{\prime}}}$ and using the equation satisfied by $S_{\Omega}$ we have that $\left\|D^{2} S_{\Omega}\right\|_{L^{q}}$ for every $q<+\infty$, while $\left\|\mathbf{1}_{\omega_{Q}}\right\|_{L^{q^{\prime}}}=$ $L_{m}{ }^{\frac{2}{q^{\prime}}}$. Thus the second derivatives of the second term are bounded by $C_{p} L_{m}{ }^{p}$, for every $p<2$. To sum up, for any $p<2$ we have
>
> $$
> R(x)=O\left(L_{m}^{3}+\left|x-x_{0}\right|^{3}\right), \nabla R(x)=O\left(L_{m}^{2}+\left|x-x_{0}\right|^{2}\right), \nabla^{2} R(x)=O\left(L_{m}^{p}+\left|x-x_{0}\right|\right) .
> $$
>
> Then we note that $\frac{1}{2} Q-\frac{h_{0}}{2 \pi} \log * \mathbf{1}_{E_{Q}}$ is equal to $U_{Q}+C_{\Omega, Q}$ where $C_{\Omega, Q}$ is a constant. Indeed, note that since $Q=D^{2} h_{0}\left(x_{0}\right)$ and $-\Delta h_{0}+h_{0}=0$ we have $\frac{1}{2} \Delta Q=\Delta h_{0}\left(x_{0}\right)=h_{0}\left(x_{0}\right)=\underline{h}_{0}$, and the claim follows from (A.4). Thus, if we choose for $L_{m}$ a solution of the following equation
>
> $$
> m-\underline{h}_{0}=-\frac{\underline{h}_{0}}{2 \pi} L_{m}^{2} \log L_{m}+L_{m}^{2}\left(\underline{h}_{0} S_{\Omega}\left(x_{0}, x_{0}\right)+C_{\Omega, Q}\right),
> $$
>
> we have
>
> $$
> h(x)=m+L_{m}{ }^{2} U_{Q}\left(x^{\prime}\right)+R^{\prime}(x),
> $$
>
> where
>
> $$
> R^{\prime}(x)=R(x)+L_{m}{ }^{2}\left(\underline{h}_{0}-m\right)\left(\frac{1}{2 \pi} \log * \mathbf{1}_{E_{Q}}\left(x^{\prime}\right)+\frac{1}{2 \pi} \log L_{m}-S_{\Omega}\left(x_{0}, x_{0}\right)\right) .
> $$
>
> Since $\left|\underline{h}_{0}-m\right| \leq C L_{m}{ }^{2} \log L_{m}$, we easily deduce that $R^{\prime}$ satisfies the same properties as $R$, i.e. (A.9). Returning to (A.10), since the term $L_{m}{ }^{2} \log L_{m}$ dominates, we deduce that $L_{m}{ }^{2}\left|\log L_{m}\right| \sim 2 \pi\left(m-\underline{h}_{0}\right) / \underline{h}_{0}$ as $m \rightarrow \underline{h}_{0}$ and that (A.7) and (A.5) holds. From (A.11) and (A.9) for $R^{\prime}$, we deduce that for any $M, \delta>0$ and if $m-\underline{h}_{0}$ is small enough, then
>
> $$
> \left\{U_{Q}<M-\delta\right\} \subset\left\{x^{\prime} \left\lvert\, \frac{h\left(x_{0}+L_{m} x^{\prime}\right)-m}{L_{m}{ }^{2}}<M\right.\right\} \subset\left\{U_{Q}<M+\delta\right\} .
> $$
>
> Indeed (A.9), (A.11) imply local uniform convergence of $\frac{h\left(x_{0}+L_{m} x^{\prime}\right)-m}{L_{m}{ }^{2}}$ to $U_{Q}$ as $m-\underline{h}_{0}$ decreases to 0 , which implies that $L_{m}$ decreases to 0 by (A.5). Thus it suffices to check that $h\left(x_{0}+L_{m} x^{\prime}\right) \leq m+M L_{m}{ }^{2}$ implies a uniform bound for $x^{\prime}$. This is the case because the equation satisfied by $h$ implies that $\left\|h-h_{0}\right\|_{\infty} \rightarrow 0$ as $m \searrow \underline{h}_{0}$. Thus $h(x) \leq m+M L_{m}{ }^{2}$ implies that $x-x_{0}$ is small as $m \searrow \underline{h}_{0}$. Then, $\left|x-x_{0}\right|^{3}=o\left(\left|x-x_{0}\right|^{2}\right)=o\left(L_{m}{ }^{2}+L_{m}{ }^{2} U_{Q}\left(x^{\prime}\right)\right)$ since $U_{Q}\left(x^{\prime}\right) \sim \frac{1}{2} Q\left(x^{\prime}\right)$ as $\left|x^{\prime}\right| \rightarrow+\infty$. Therefore $R^{\prime}(x)=o\left(L_{m}{ }^{2}+L_{m}{ }^{2} U_{Q}\left(x^{\prime}\right)\right)$ and we deduce from (A.11) a bound for $U_{Q}\left(x^{\prime}\right)$, hence for $x^{\prime}$. Note in particular that the minimum of $h\left(x_{0}+L_{m} x^{\prime}\right)$ is achieved in a fixed compact set of $\mathbb{R}^{2}$, and then (A.9), (A.11) yield
>
> $$
> \underline{h}:=\min _{\Omega} h=O\left(L_{m}{ }^{3}+m\right) .
> $$
>
> Next, we use $h$ to construct an exterior and an interior barrier for $H_{m}$. The exterior barrier is defined by $h_{\text {out }}=\max \left(h-\delta L_{m}{ }^{2}, m\right)$. Where $h_{\text {out }}=m$ it is obvious that $-\Delta h_{\text {out }}+h_{\text {out }}=m$. Then by definition $h_{\text {out }}(x) \neq m$ implies that $h(x)-\delta L_{m}{ }^{2}>m$ and then from (A.11)-(A.9) if $m-\underline{h}_{0}$ is small enough, we must have $x \notin \omega_{Q}$ (recall that $U_{Q}=0$ in $E_{Q}$ ). Therefore where $h_{\text {out }}>m$ we have
>
> $$
> -\Delta h_{\text {out }}+h_{\text {out }}=-\Delta h+h-\delta L_{m}{ }^{2}=-\delta L_{m}{ }^{2} .
> $$
>
> Therefore $-\Delta h_{\text {out }}+h_{\text {out }} \leq m \mathbf{1}_{\left\{h_{\text {out }}=m\right\}}$. The other properties of exterior barriers are trivially verified by $h_{\text {out }}$ thus $h_{\text {out }} \leq H_{m}$ and then, using (A.12),
>
> $$
> \begin{gathered}
> \omega_{m} \subset\left\{h_{\text {out }}=m\right\}=\left\{h \leq m+\delta L_{m}^{2}\right\} \subset\left\{x_{0}+L_{m} y \mid U_{Q}(y) \leq 2 \delta\right\} \\
> \left\{H_{m} \leq m+M L_{m}^{2}\right\} \subset\left\{h_{\text {out }} \leq m+M L_{m}^{2}\right\} \subset\left\{h \leq m+(M+\delta) L_{m}^{2}\right\} \\
> \subset\left\{x_{0}+L_{m} y \mid U_{Q}(y) \leq M+2 \delta\right\} .
> \end{gathered}
> $$
>
> For the interior barrier, let $\chi: \mathbb{R}_{+} \rightarrow \mathbb{R}_{+}$be smooth and such that $\chi=1$ in a neighborhood of 0 and $\chi_{\mid[1,+\infty)}=0$. Then let $\underline{h}=\min \left(m, \min _{\Omega} h\right)$ and
>
> $$
> h_{\mathrm{int}}(x)=m+(h(x)-\underline{h}) \varphi(x), \quad \varphi(x)=\chi\left(\frac{d\left(x, \omega_{Q}{ }^{c}\right)}{\delta L_{m}}\right) .
> $$
>
> We have $-\Delta h_{\mathrm{int}}+h_{\mathrm{int}}=-\Delta h+m+h-\underline{h}=m-\underline{h} \geq 0$ on $\omega_{Q}{ }^{c}$ and $h_{\mathrm{int}}=1+(m-\underline{h}) \geq 1$ on $\partial \Omega$. Moreover, $h_{\text {int }} \geq m$. It remains to check that $-\Delta h_{\text {int }}+h_{\text {int }} \geq 0$ in $\omega_{Q}$.
>
> Since $U_{Q}=0$ on $E_{Q}$ and using (A.11), (A.9), we have on $\omega_{Q}$
>
> $$
> \Delta h_{\mathrm{int}}=\varphi \Delta h+2 \nabla \varphi \cdot \nabla h+(h-\underline{h}) \Delta \varphi=O\left(L_{m}+\frac{L_{m}{ }^{2}}{\delta}+\frac{L_{m}{ }^{3}}{\delta^{2}}\right) .
> $$
>
> Indeed, since $U_{Q}=0$ on $\omega_{Q}$, we have $h-\underline{h}=O\left(L_{m}{ }^{3}\right)$ and $\nabla(h-\underline{h})=O\left(L_{m}{ }^{2}\right), \Delta(h-\underline{h})=$ $O\left(L_{m}\right)$ in $\omega_{Q}$. It follows that if $m-\underline{h}_{0}$ is small enough depending on $\delta$, then $-\Delta h_{\text {int }}+h_{\text {int }} \geq$ $m / 2$ in $\omega_{Q}$, finishing the proof that $h_{\text {int }}$ is an interior barrier for $H_{m}$. Then $h_{\text {int }} \geq H_{m}$ in $\Omega$ and it follows easily using (A.12) that
>
> $$
> \begin{aligned}
> \left\{d\left(x, \omega_{Q}{ }^{c}\right)>\delta L_{m}\right\} & \subset\left\{h_{\text {int }}=m\right\} \subset \omega_{m} \\
> \left\{H_{m} \geq m+M L_{m}{ }^{2}\right\} \subset & \left\{h_{\text {int }} \geq m+M L_{m}{ }^{2}\right\}=\left\{h \geq m+M L_{m}{ }^{2}\right\} \\
> & \subset\left\{x_{0}+L_{m} y \mid U_{Q}(y) \geq M-\delta\right\} .
> \end{aligned}
> $$
>
> The relation $\left\{h_{\text {int }} \geq m+M L_{m}{ }^{2}\right\}=\left\{h \geq m+M L_{m}{ }^{2}\right\}$ follows from the fact that $h_{\text {int }}=h$ outside $\omega_{Q}$ and that if $m-\underline{h}_{0}$ is small, then both sets are disjoint from $\omega_{Q}$ : Indeed if $x \in \omega_{Q}$ then from (A.9), (A.11) we have $h(x)-m=O\left(L_{m}{ }^{3}\right)$ and $h_{\text {int }}(x)-m=O\left(L_{m}{ }^{3}\right)$ from (A.13). Then, (A.8) follows from (A.14), (A.15). The fact that $\left|\omega_{m}\right| \sim L_{m}{ }^{2}$ as $m \rightarrow \underline{h}_{0}$ is an easy consequence. $\square$



## References

- [ACO] G. Alberti, R. Choksi, F. Otto, Uniform Energy Distribution for an Isoperimetric Problem With Long-range Interactions. Journal Amer. Math. Soc. 22, no 2 (2009), 569-605.

- [AM] G. Alberti, S. Müller, A new approach to variational problems with multiple scales. Comm. Pure Appl. Math. 54, no. 7 (2001), 761-825.

- [AS] A. Aftalion, S. Serfaty, Lowest Landau level approach in superconductivity for the Abrikosov lattice close to $H_{c_{2}}$. Selecta Math 13 (2007), no. 2, 183-202.

- [Ay] H. Aydi, Doctoral Dissertation. Université Paris-12, 2004.

\[AyS\] H. Aydi, E. Sandier, Vortex analysis of the periodic Ginzburg-Landau model. Ann. Inst. H. Poincaré Anal. Non Linéaire 26 (2009), no. 4, 1223-1236. \[Be\] M. E. Becker, Multiparameter groups of measure-preserving transformations: a simple proof of Wiener’s ergodic theorem. Ann Probability 9, No 3 (1981), 504-509. \[BSS\] L. Berlyand, E. Sandier, S. Serfaty, in preparation. \[BBH\] F. Bethuel, H. Brezis, F. Hélein, Ginzburg-Landau Vortices, Birkhäuser, 1994. \[Bi\] P. Billingsley, Convergence of probability measures. Second edition. Wiley & Sons, New York, 1999. \[BoS\] A. Borodin, S. Serfaty, Renormalized Energy Concentration in Random Matrices, preprint. \[Br\] H. Brezis, Problèmes unilatéraux. J. Math. Pures Appl. (9), 51, (1972), 1-168. \[BK\] H. Brezis, D. Kinderlehrer The smoothness of Solutions to Nonlinear Variational Inequalities. Indiana Univ. Math. J. 23 (1973/74), 831-844. \[BS\] H. Brezis, S. Serfaty, A variational formulation for the two-sided obstacle problem with measure data. Commun. Contemp. Math. 4 (2002), no. 2, 357-374. \[Caf\] L. Caffarelli, The regularity of free boundaries in higher dimensions. Acta Math. 139 (1977), no. 3-4, 155-184. \[CF\] L.A. Caffarelli, A. Friedman, Convexity of solutions of semilinear elliptic equations, Duke Math. J. 52, Number 2 (1985), 431-456. \[Cas\] J. W. S. Cassels, On a problem of Rankin about the Epstein zeta-function. Proc. Glasgow Math. Assoc. 4 (1959), 73-80. \[CO\] X. Chen, Y. Oshita, An application of the modular function in nonlocal variational problems. Arch. Rat. Mech. Anal. 186 (2007) 109-132. \[Co\] D. L. Cohn, Measure Theory, Birkhaüser, 1980. \[CK\] H. Cohn, A. Kumar, Universally optimal distribution of points on spheres. J. Amer. Math. Soc. 20 (2007), no. 1, 99-148. \[DeG\] P. G. DeGennes, Superconductivity of metal and alloys. Benjamin, New York and Amsterdam, 1966. \[Di\] P. H. Diananda, Notes on two lemmas concerning the Epstein zeta-function. Proc. Glasgow Math. Assoc. 6, (1964), 202-204. \[DM\] J. Dolbeault, R. Monneau, Convexity Estimates for Nonlinear Elliptic Equations and Application to Free Boundary Problems. Ann. Inst. H. Poincaré, Analyse Non Linéaire 19, No 6, 903-926 (2002). \[Du\] R. Dudley, Real analysis and probability, Cambridge Studies in Advanced Mathematics, 74, Cambridge University Press, 2002. \[En1\] V. Ennola, A remark about the Epstein zeta function. Proc Glasg Math Assoc. 6, (1964), 198-201. \[En2\] V. Ennola, On a problem about the Epstein zeta-function. Proc. Cambridge Philos. Soc. 60 (1964), 855-875. \[FH1\] S. Fournais, B. Helffer, On the third critical field in Ginzburg-Landau theory. Comm. Math. Phys. 266, 153-196 (2006). \[FH2\] S. Fournais, B. Helffer, Spectral Methods in Surface Superconductivity, to appear in Progress in Nonlinear Differential Equations, Birkhäuser. \[Fr\] J. Frehse, On the regularity of the solution of a second order variational inequality. Boll. Un. Mat. Ital. (4) 6 (1972), 312-315. \[FP\] A. Friedman, D. Phillips, The free boundary of a semilinear elliptic equation. Trans. Amer. Math. Soc. 282 (1984), no. 1, 153-182. \[GMS1\] D. Goldman, C. Muratov, S. Serfaty, The $\Gamma$-limit of the two dimensional Ohta-Kawasaki energy. Part I: Droplet density, http://arxiv.org/abs/1201.0222. \[GMS2\] D. Goldman, C. Muratov, S. Serfaty, The $\Gamma$-limit of the two dimensional Ohta-Kawasaki energy. Part II: Derivation of the renormalized energy, in preparation. \[HH\] R. M. Hervé, M. Hervé, Étude qualitative des solutions réelles d’une équation différentielle liée à l’équation de Ginzburg-Landau. Ann. Inst. H. Poincaré Anal. Non Linéaire 11 (1994), no. 4, 427-440. \[Is\] V. M. Isakov, Inverse theorems on the smoothness of potentials. Differencial’nye Uravnenija 11 (1975), 66-74, 202. \[Je\] R. L. Jerrard, Lower bounds for generalized Ginzburg-Landau functionals. SIAM J. Math. Anal. 30 (1999), no. 4, 721-746. \[JS\] R. L. Jerrard, H. M. Soner, The Jacobian and the Ginzburg-Landau energy. Calc. Var. Partial Differential Equations 14 (2002), no. 2, 151-191. \[Ka\] B. Kawohl, When are solutions to nonlinear elliptic boundary value problems convex?, Comm. PDE 10 (1985), 1213-1225. \[KN\] D. Kinderlehrer, L. Nirenberg, Regularity in free boundary problems. Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 4 (1977), no. 2, 373-391. \[KS\] D. Kinderlehrer, G. Stampacchia, An introduction to variational inequalities and their applications, Pure and Applied Mathematics, 88. Academic Press, 1980. \[KL\] N. Korevaar, J.L. Lewis, Convex solutions of certain elliptic equations have constant rank Hessians. Arch. Rational Mech. Anal. 97 (1987), No. 1, 19-32. \[La1\] S. Lang, Elliptic functions, Springer-Verlag, New York, 1987. \[La2\] S. Lang, Introduction to Arakelov theory, Springer-Verlag, New York, 1988. \[Mi\] P. Mironescu, Les minimiseurs locaux pour l’équation de Ginzburg-Landau sont à symétrie radiale. C. R. Acad. Sci. Paris Sér. I Math. 323 (1996), no. 6, 593-598. \[Mo\] R. Monneau, A brief overview on the obstacle problem. European Congress of Mathematics, Vol. II , 303-312, Progr. Math., 202, Birkhäuser, Basel, 2001 \[Mont\] H. L. Montgomery, Minimal Theta functions. Glasgow Math J. 30, (1988), No. 1, 75-85, (1988). \[Mu\] C. Muratov, Droplet phases in non-local Ginzburg-Landau models with Coulomb repulsion in two dimensions, to appear in Comm. Math. Phys. \[Rad\] C. Radin, The ground state for soft disks. J. Stat. Phys. 26 (2), (1981), 367-372. \[Ran\] R. A. Rankin, A minimum problem for the Epstein zeta function,. Proc. Glasgow Math. Assoc, 1 (1953), 149-158. \[Ri\] N. M. Rivière, Singular integrals and multiplier operators. Ark. Mat. 9, 243-278. (1971). \[ST\] E. Saff, V. Totik, Logarithmic potentials with external fields, Springer-Verlag, Berlin, 1997. \[SST\] D. Saint-James, G. Sarma, E. J. Thomas, Type-II superconductivity. Pergamon Press, Oxford, 1969. \[Sa\] E. Sandier, Lower bounds for the energy of unit vector fields and applications. J. Funct. Anal. 152 (1998), No. 2, 379-403. \[SS1\] E. Sandier, S. Serfaty, Global Minimizers for the Ginzburg-Landau Functional below the First critical Magnetic Field. Annales Inst. H. Poincaré, Anal. non linéaire 17, (2000), No 1, 119-145. \[SS2\] E. Sandier, S. Serfaty, The decrease of bulk-superconductivity close to the second critical field in the Ginzburg-Landau model. SIAM J. Math. Anal. 34 (2003), No. 4, 939-956. \[SS3\] E. Sandier, S. Serfaty, Improved Lower Bounds for Ginzburg-Landau Energies via Mass Displacement, to appear in Analysis and PDE, http://arxiv.org/abs/1011.4616. \[SS4\] E. Sandier, S. Serfaty, Vortices in the Magnetic Ginzburg-Landau Model, Birkhäuser, 2007. \[SS5\] Erratum to the above, available at www.ann.jussieu.fr/ serfaty/publis.html \[SS6\] E. Sandier, S. Serfaty, 2D Coulomb Gases and the Renormalized Energy, preprint. \[SS7\] E. Sandier, S. Serfaty, 1D Log Gases and the Renormalized Energy, in preparation. \[ST\] S. Serfaty, I. Tice, Lorentz Space Estimates for the Coulombian Renormalized Energy, to appear in Comm. Contemp. Math. \[St\] M. Struwe, On the asymptotic behavior of minimizers of the Ginzburg-Landau model in 2 dimensions. Diff. and Int. Equations 7 (1994). No 5-6, 1613-1624. \[Th\] F. Theil, A proof of crystallization in two dimensions. Comm. Math. Phys. 262 (2006), No. 1, 209-236. \[Ti\] M. Tinkham, Introduction to superconductivity. Second edition. McGraw-Hill, New York, 1996.

Etienne Sandier Université Paris-Est, LAMA - CNRS UMR 8050, 61, Avenue du Général de Gaulle, 94010 Créteil. France & Institut Universitaire de France sandier@u-pec.fr Sylvia Serfaty UPMC Univ Paris 06, UMR 7598 Laboratoire Jacques-Louis Lions, Paris, F-75005 France ; CNRS, UMR 7598 LJLL, Paris, F-75005 France & Courant Institute, New York University 251 Mercer st, NY NY 10012, USA serfaty@ann.jussieu.fr
