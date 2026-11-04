---
title: "The hexagonal lattice is universally locally optimal"
author: ["Thomas Leblé"]
---

Thomas Leblé

[原版 PDF](source.pdf) · [全部论文](../../../library.md)

> [!abstract] Abstract
> We prove that the hexagonal lattice is a local minimizer, among all point configurations, of the interaction energy per unit volume for pair potentials that are completely monotonic functions of the square distance. This includes Gaussian interactions and power laws.

November 6, 2025

Dedicated to Sylvia Serfaty on the occasion of her $50^{\text {th }}$ birthday.

## 1. Introduction

When $f:(0,+\infty) \rightarrow \mathbb{R}$ is a function, and $\mathrm{X} \subset \mathbb{R}^{2}$ is a locally finite collection of points, define the $f$-energy

$$
\mathrm{E}_{f}(\mathrm{X}):=\liminf _{r \rightarrow \infty} \frac{1}{\left|\mathrm{X} \cap \mathrm{~B}_{r}\right|} \sum_{x, y \in \mathrm{X}^{\prime} \cap \mathrm{B}_{r}, x \neq y} f(|x-y|),
$$

where $\mathrm{B}_{r}$ is the disk of center 0 and radius $r$, while $\left|\mathrm{X} \cap \mathrm{B}_{r}\right|$ is the number of points in $\mathrm{B}_{r}$. The goal of this paper is to prove that if $f$ is of the form $f: r \mapsto e^{-\pi \alpha r^{2}}$, or $f: r \mapsto r^{-s}$, then the hexagonal lattice $\mathrm{A}_{2}$ is a local minimizer of $\mathrm{E}_{f}$ among point configurations. Our result extends to all completely monotonic functions of the square distance, see Section 1.2.

An important conjecture states that $\mathrm{A}_{2}$ is in fact the global minimizer of those energies at fixed density. However, we are not aware of any local minimality result.

### 1.1. The hexagonal lattice

We denote by $\mathrm{A}_{2}$ the hexagonal lattice $\mathrm{A}_{2}:=\sigma \mathbb{Z}+\tau \mathbb{Z}$, seen as a collection of points in $\mathbb{R}^{2}$, where:

$$
\sigma:=r_{\star} \times(1,0), \quad \tau:=r_{\star} \times\left(\frac{1}{2}, \frac{\sqrt{3}}{2}\right), \quad r_{\star}:=\sqrt{\frac{2}{\sqrt{3}}} .
$$

The quantity $r_{\star}$ is the minimal distance between lattice points. A fundamental domain $\mathcal{H}$ of $\mathrm{A}_{2}$ is given by the Voronoi cell of the origin, i.e. the set of points which are closer to the origin than to any other lattice point, see Figure 1. With our choice of $r_{\star}$, the area of $\mathcal{H}$ (the "covolume") is equal to 1.

![Figure 1](<https://cdn.mathpix.com/cropped/160d7437-9055-405e-aec6-db8456b73df4-01.jpg?height=244&width=403&top_left_y=2010&top_left_x=832>)

Figure 1: The hexagonal lattice $\mathrm{A}_{2}$, its basis $(\sigma, \tau)$, and the fundamental domain $\mathcal{H}$.

> [!note]- Source note
> \*Université de Paris-Cité, CNRS, MAP5 UMR 8145, F-75006 Paris, France thomas.leble@math.cnrs.fr

In this paper, "local" is understood with respect to small, bounded perturbations of the lattice: take $\mathbf{p}: \mathrm{A}_{2} \rightarrow \mathbb{R}^{2}$, and consider the perturbed lattice obtained by shifting each lattice point $x$ by $\mathbf{p}(x)$ :

$$
\mathrm{A}_{2}+\mathbf{p}:=\left\{x+\mathbf{p}(x), x \in \mathrm{~A}_{2}\right\} .
$$

We define the size of a perturbation $\mathbf{p}$ as

$$
\|\mathbf{p}\|:=\sup _{x \in \mathrm{~A}_{2}}|\mathbf{p}(x)| .
$$

Whenever $\|\mathbf{p}\|$ is finite, the resulting point configuration $\mathrm{A}_{2}+\mathbf{p}$ has density 1, in the sense that

$$
\lim _{r \rightarrow \infty} \frac{1}{\left|\mathrm{~B}_{r}\right|}\left|\left(\mathrm{A}_{2}+\mathbf{p}\right) \cap \mathrm{B}_{r}\right|=1 .
$$

In order to ensure that $\mathrm{A}_{2}+\mathbf{p}$ remains simple, and to shorten some computations, we assume that:

$$
\|\mathbf{p}\| \leq \frac{1}{20} r_{\star} .
$$

Since we are aiming at local results, this is not restrictive. We often write $\mathbf{p}_{x}$ instead of $\mathbf{p}(x)$.

### 1.2. Main results

For $\alpha>0$, denote by $\Phi_{\alpha}$ the Gaussian interaction potential $\Phi_{\alpha}: r \mapsto e^{-\pi \alpha r^{2}}$. Our first result is:

**Theorem 1**. For all $\alpha>0$, there exists $\varepsilon$ (depending on $\alpha$ ) such that:

$$
\text { If }\|\mathbf{p}\| \leq \varepsilon \text {, then } \mathrm{E}_{\Phi_{\alpha}}\left(\mathrm{A}_{2}+\mathbf{p}\right) \geq \mathrm{E}_{\Phi_{\alpha}}\left(\mathrm{A}_{2}\right) \text {. }
$$

The value of $\varepsilon$ can be chosen uniformly for $\alpha$ in compact subsets of $(0,+\infty)$. Following \[CK07\], there is a strong interest in considering more general interaction potentials $f$ that are completely monotonic functions of square distance (we call them here "c.m.s.d"). Recall that a smooth function $g$ is completely monotonic when $(-1)^{k} g^{(k)} \geq 0$ for all $k \geq 0$. A c.m.s.d function is then defined as being of the form $f(r)=g\left(r^{2}\right)$, where $g$ is completely monotonic. It follows from a theorem of Bernstein that every c.m.s.d function $f$ can be written as a mixture of Gaussians, i.e. there exists a certain positive measure $\mathrm{W}_{f}$ on $[0,+\infty)$ such that for all $r>0$, the following integral is finite and:

$$
\int_{0}^{+\infty} \Phi_{\alpha}(r) \mathrm{dW}_{f}(\alpha)=f(r)
$$

**Theorem 2**. Let $f$ be a c.m.s.d function. There exists $\varepsilon>0$ (depending on $f$ ) such that:

$$
\text { If }\|\mathbf{p}\| \leq \varepsilon \text {, then } \mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right) \geq \mathrm{E}_{f}\left(\mathrm{~A}_{2}\right) .
$$

More generally, let $\mathcal{F}$ be a family of c.m.s.d. functions, and assume that the following condition is satisfied:

$$
\lim _{\alpha_{0} \rightarrow 0, \alpha_{1} \rightarrow \infty} \frac{\int_{\alpha_{1}}^{+\infty} e^{-\frac{\pi \alpha}{2} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)+\int_{0}^{\alpha_{0}} \alpha^{-1} \mathrm{dW}_{f}(\alpha)}{\int_{1}^{+\infty} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)+\int_{0}^{1} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)}=0 \text { uniformly for } f \in \mathcal{F} .
$$

Then $\mathrm{A}_{2}$ is uniformly locally optimal for $f \in \mathcal{F}$, namely there exists $\varepsilon>0$ such that:

$$
\text { If }\|\mathbf{p}\| \leq \varepsilon \text {, then } \mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right) \geq \mathrm{E}_{f}\left(\mathrm{~A}_{2}\right) \text { for all } f \in \mathcal{F} \text {. }
$$

**Remark 1.1**. When writing (1.4), we implicitly assume $\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right)<+\infty$, which, for a c.m.s.d function $f$, is equivalent to $r \mapsto r f(r)$ being integrable at infinity, or to $\alpha \mapsto \alpha^{-1}$ being $\mathrm{W}_{f}$-integrable at 0, see (3.39). Otherwise, it is easy to see that both sides of (1.4) are $+\infty$.

The power-law (or Riesz) potentials $f_{s}: r \rightarrow r^{-s}$ are c.m.s.d functions whose measure $\mathrm{W}_{s}$ has density:

$$
\frac{\mathrm{dW}_{s}}{\mathrm{~d} \alpha}=\frac{\pi^{\frac{s}{2}} \alpha^{\frac{s}{2}-1}}{\Gamma\left(\frac{s}{2}\right)} .
$$

As a direct application of Theorem 2, we obtain that $\mathrm{A}_{2}$ is locally optimal for every $f_{s}$, and that $\varepsilon$ can be chosen uniformly for $s$ in compact subsets of $(2,+\infty)$ (when $s \leq 2$, the interaction energies are infinite).

### 1.3. Connection with the literature and the "universal optimality" conjecture

The lattice $\mathrm{A}_{2}$ is famously optimal with respect to circle packing. It is moreover known, or expected, to solve many other optimization problems, see \[Gru00\]. This is an instance of "crystallization", namely the observation that, in various settings, optimal point configurations exhibit a regular structure, see \[BL15\].

In that regard, a major open problem consists in proving that $\mathrm{A}_{2}$ is "universally optimal" for energy minimization, i.e. is a global minimizer, among point configurations of density 1 in the sense of (1.2), of every Gaussian interaction energy, see \[CK07, Conjecture 9.4\] - such interactions are sometimes referred to as the Gaussian core model in the physics literature \[Sti76\]. By Bernstein’s theorem, this would imply global minimality for every c.m.s.d interaction potential. Partial results are few:

- -  In \[Mon88\], Montgomery proved that $\mathrm{A}_{2}$ minimizes all those energies among lattices. This result has later been generalized in many directions, see e.g. \[SS12, Theorem 2\] for an extension to the Coulomb energy, or \[BF23\] and references therein for variations on the topic of minimization among lattices.

- -  Some recent results have gone slightly beyond the lattice case, for instance \[HT25\] shows universal optimality of $\mathrm{A}_{2}$ among point configurations with a period of 4 or 6 points.

- -  A proof of local optimality among all periodic configurations - with an implicit dependency on the period - had been given in \[CS12\], but a flaw was unfortunately later found by the authors \[CS22\].

- -  As put in \[FSZ24\] "the status of universal optimality of the hexagonal lattice has been set back to the result of Montgomery from 1988".

In this paper, we prove local minimality of $\mathrm{A}_{2}$ for all c.m.s.d functions, together with a quantitative understanding, in terms of $f$, of:

- 1.  The size $\varepsilon$ of the neighborhood around $\mathrm{A}_{2}$ on which we guarantee local minimality of $\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right)$.

- 2.  A lower bound, in terms of $\mathbf{p}$, on $\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)-\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right)$ when $\|\mathbf{p}\| \leq \varepsilon$.

Moreover, we obtain a form of "local universal optimality", as we show that $\varepsilon$ can be chosen uniformly for reasonable families of c.m.s.d functions, see Theorem 2. To the best of our knowledge, these are the first results of this kind. However, it is fair to say that:

- -  We remain far from the full conjecture, both qualitatively and quantitatively (our $\varepsilon$ ’s are very small).

- -  The techniques are local by nature and cannot possibly yield a global result.

**Remark 1.2**. In dimension 8 and 24, both sphere packing and universal optimality were recently solved thanks to major breakthroughs by Viazovska et al. We refer to \[CKM ${ }^{+}$22, Sec. 1\] for an introduction to such problems and a survey of what is known, or expected, in other dimensions.

### 1.4. Plan of the paper

Since c.m.s.d functions are mixtures of the $\Phi_{\alpha}$ ’s, most of the work is devoted to proving, in a quantitative way, that $\mathrm{A}_{2}$ is locally optimal with respect to Gaussian interactions.

- -  In Section 2, we introduce some important tools and lemmas. In particular:

  - -  We show that it is enough to consider periodic perturbations (Lemma 2.1).

  - -  We present a "periodic" version of the 2-design property for regular hexagons (Proposition 2.9).

  - -  We state a key minimality result for a certain lattice sum (Proposition 2.12).

- -  In Section 3, we prove a quantitative version of Theorem 1, then use it to deduce Theorem 2.

- -  An appendix is devoted to the proof of auxiliary results. In particular, Appendix C, which takes up a significant portion of the paper, consists in proving the minimality result of Proposition 2.12.

Acknowledgements. We thank Sylvia Serfaty for introducing us to such topics quite some time ago. We thank Martin Huesmann for initial discussions, and Antoine Tilloy for his help with positivity questions.

## 2. Preliminaries

We denote the inner product of two vectors $x, y$ of $\mathbb{R}^{2}$ by $x \cdot y$.

### 2.1. Convention for Fourier analysis on $\mathbb{R}^{2}$

Fourier transforms. We define the Fourier transform $\hat{\varphi}$ of a Schwartz function $\varphi$ as:

$$
\hat{\varphi}: k \mapsto \hat{\varphi}(k):=\int_{\mathbb{R}^{2}} \varphi(x) e^{-2 i \pi x \cdot k} \mathrm{~d} x .
$$

With this convention, the Gaussian ${ }^{1}$ family $\mathrm{G}_{\alpha}: x \mapsto e^{-\pi \alpha|x|^{2}}$ on $\mathbb{R}^{2}$ satisfies

$$
\widehat{\mathbf{G}_{\alpha}}=\alpha^{-1} \mathbf{G}_{\alpha^{-1}} \text { for } \alpha>0 .
$$

Reciprocal lattice and Pontryagin dual. We denote by $\widehat{\mathrm{A}}_{2}$ the reciprocal lattice of $\mathrm{A}_{2}$, defined as:

$$
\widehat{\mathrm{A}}_{2}:=\left\{k \in \mathbb{R}^{2}, k \cdot x \in \mathbb{Z} \text { for all } x \in \mathrm{~A}_{2}\right\} .
$$

In practice $\widehat{\mathrm{A}}_{2}$ corresponds to applying a rotation of angle $\frac{\pi}{2}$ to $\mathrm{A}_{2}$. We denote by $\Omega$ the fundamental domain of $\widehat{\mathrm{A}}_{2}$ obtained by applying the same rotation to $\mathcal{H}$.

The Pontryagin dual of $\mathrm{A}_{2}$ is the torus $\mathbb{R}^{2} / \widehat{\mathrm{A}}_{2}$, which can be identified with $\Omega$. Poisson summation formula. If $\varphi: \mathbb{R}^{2} \rightarrow \mathbb{R}$ is a Schwartz function and $u \in \mathbb{R}^{2}$, we have:

$$
\sum_{x \in \mathrm{~A}_{2}} \varphi(x+u)=\sum_{k \in \widehat{\mathrm{~A}}_{2}} \hat{\varphi}(k) e^{2 i \pi k \cdot u} .
$$

### 2.2 Periodic functions and Fourier transforms.

We will use sub-lattices of the form $N \mathrm{~A}_{2}:=N \sigma \mathbb{Z}+N \tau \mathbb{Z}$ for some integer $N \geq 1$, where $\sigma, \tau$ are the basis vectors of $\mathrm{A}_{2}$. The reciprocal lattice of $N \mathrm{~A}_{2}$ is given by

$$
\widehat{N \mathrm{~A}_{2}}=\frac{1}{N} \widehat{\mathrm{~A}}_{2} .
$$

We say that a function $g$ defined on $\mathrm{A}_{2}$ is $N \mathrm{~A}_{2}$-periodic if

$$
g(x+y)=g(x) \text { for all } x \in \mathrm{~A}_{2} \text { and all } y \in N \mathrm{~A}_{2} .
$$

Equivalently ${ }^{2}, g$ can be seen as function on the discrete torus $\mathrm{A}_{2} / N \mathrm{~A}_{2}$. When $g$ is $N \mathrm{~A}_{2}$-periodic, we define its Fourier transform as the following function, defined for "frequencies" $k$ in $\frac{1}{N} \widehat{\mathrm{~A}}_{2} / \mathrm{A}_{2}^{\star}$ :

$$
\hat{g}:=k \mapsto \frac{1}{N^{2}} \sum_{x^{\prime} \in \mathrm{A}_{2} / N \mathrm{~A}_{2}} g\left(x^{\prime}\right) e^{-2 i \pi k \cdot x^{\prime}} .
$$

Then the Plancherel identity holds:

$$
\frac{1}{N^{2}} \sum_{x^{\prime} \in \mathrm{A}_{2} / N \mathrm{~A}_{2}}\left|g\left(x^{\prime}\right)\right|^{2}=\sum_{k \in \frac{1}{N} \widehat{\mathrm{~A}}_{2} / \widehat{\mathrm{A}}_{2}}|\hat{g}(k)|^{2} .
$$

We refer e.g. to the lecture notes \[Tao07\] for a pedagogical presentation of this topic.

> [!note]- Source note
> ${ }^{1} \mathrm{G}_{\alpha}$ is a function $\mathbb{R}^{2} \rightarrow \mathbb{R}$ whereas in Section 1.2, the function $\Phi_{\alpha}$ is $[0,+\infty) \rightarrow \mathbb{R}$. We have $\mathrm{G}_{\alpha}(x)=\Phi_{\alpha}(|x|)$. ${ }^{2}$ We will abuse notation and not distinguish between $g$ and the corresponding map on the quotient space.

### 2.3. Reduction to periodic perturbations

**Lemma 2.1**. Let $f$ be a c.m.s.d function. Let $\mathbf{p}$ be a perturbation such that $\|\mathbf{p}\|<+\infty$, and let $\delta>0$. There exists $N \geq 1$ and a perturbation $\mathbf{p}_{\text {per }}$ which is $N \mathrm{~A}_{2}$-periodic in the sense of (2.2), such that:

- 1.  The size of perturbations does not increase: $\left\|\mathbf{p}_{\text {per }}\right\| \leq\|\mathbf{p}\|$.

- 2.  The corresponding $f$-energy increases by at most $\delta$ :

  

$$
\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}_{\mathrm{per}}\right) \leq \mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)+\delta .
$$

The proof of Lemma 2.1 is elementary, we postpone it to Section A. In order to prove local minimality results, it is thus enough to study periodic perturbations - provided that our analysis does not depend on the size of the period.

### 2.4. Properties of periodic perturbations

Let L be a sub-lattice of $\mathrm{A}_{2}$, let $\mathrm{A}_{2} / \mathrm{L}$ be the quotient set, which is finite, and let p be a L-periodic perturbation. For $x \in \mathrm{~A}_{2}$, we define $\mathrm{Q}_{x}$ as the following probability measure on $\mathbb{R}^{2}$ :

$$
\mathrm{Q}_{x}:=\frac{1}{\left|\mathrm{~A}_{2} / \mathrm{L}\right|} \sum_{x^{\prime} \in \mathrm{A}_{2} / \mathrm{L}} \delta_{\mathbf{p}_{x^{\prime}+x}-\mathbf{p}_{x^{\prime}}} .
$$

This object is crucial for us. It encodes the distribution of "relative displacements" in the direction $x$.

**Remark 2.2**. Since $x^{\prime} \mapsto x^{\prime}+x \bmod \mathrm{~L}$ is a permutation of $\mathrm{A}_{2} / \mathrm{L}$, the measure $\mathrm{Q}_{x}$ is always centered:

$$
\sum_{x^{\prime} \in \mathrm{A}_{2} / \mathbf{L}} \mathbf{p}_{x^{\prime}+x}-\mathbf{p}_{x^{\prime}}=0 .
$$

Energy of $\mathrm{A}_{2}$ plus periodic perturbations. For $\alpha>0$, denote by $\mathrm{E}_{\alpha}(\mathrm{X})$ the $\Phi_{\alpha}$-energy of a point configuration X in the sense of (1.1).

**Lemma 2.3**. If $\mathbf{p}$ is a periodic perturbation, we have:

$$
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)=\sum_{x \in \mathrm{~A}_{2}, x \neq 0} \int_{\mathbb{R}^{2}} \Phi_{\alpha}(|x+u|) \mathrm{dQ}_{x}(u) .
$$

In particular,

$$
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)=\sum_{x \in \mathrm{~A}_{2}, x \neq 0} \Phi_{\alpha}(|x|) .
$$

> [!proof]- Proof
> This is essentially \[CK07, Lemma 9.1\], which states ${ }^{3}$ :
>
> $$
> \mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)=\frac{1}{\left|\mathrm{~A}_{2} / \mathrm{L}\right|} \sum_{x^{\prime}, x^{\prime \prime} \in \mathrm{A}_{2} / \mathrm{L}} \sum_{x \in \mathrm{~L}, x+x^{\prime}-x^{\prime \prime} \neq 0} \Phi_{\alpha}\left(\left|x+x^{\prime}+\mathbf{p}_{x^{\prime}}-x^{\prime \prime}-\mathbf{p}_{x^{\prime \prime}}\right|\right) .
> $$
>
> Since $\mathbf{p}$ is L -periodic we may replace $\mathbf{p}_{x^{\prime}}$ by $\mathbf{p}_{x^{\prime}+x}$. Moreover, when $x^{\prime}$ varies in $\mathrm{A}_{2} / \mathrm{L}$ and $x$ varies in L , then $x^{\prime \prime \prime}:=x+x^{\prime}$ varies in $\mathrm{A}_{2}$. We thus have:
>
> $$
> \mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)=\frac{1}{\left|\mathrm{~A}_{2} / \mathrm{L}\right|} \sum_{x^{\prime \prime \prime} \in \mathrm{A}_{2}} \sum_{x^{\prime \prime} \in \mathrm{A}_{2} / \mathrm{L}, x^{\prime \prime \prime}-x^{\prime \prime} \neq 0} \Phi_{\alpha}\left(\left|x^{\prime \prime \prime}-x^{\prime \prime}+\mathbf{p}_{x^{\prime \prime \prime}}-\mathbf{p}_{x^{\prime \prime}}\right|\right) .
> $$
>
> For $x^{\prime \prime}$ in $\mathrm{A}_{2} / \mathrm{L}$, when $x^{\prime \prime \prime}$ varies in $\mathrm{A}_{2} \backslash\left\{x^{\prime \prime}\right\}$, then $y:=x^{\prime \prime \prime}-x^{\prime \prime}$ varies in $\mathrm{A}_{2} \backslash\{0\}$. We may thus write:
>
> $$
> \mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)=\sum_{y \in \mathrm{~A}_{2}, y \neq 0}\left(\frac{1}{\left|\mathrm{~A}_{2} / \mathrm{L}\right|} \sum_{x^{\prime \prime} \in \mathrm{A}_{2} / \mathrm{L}} \Phi_{\alpha}\left(\left|y+\mathbf{p}_{y+x^{\prime \prime}}-\mathbf{p}_{x^{\prime \prime}}\right|\right)\right),
> $$
>
> and by definition of $\mathrm{Q}_{x}$, the right-hand side coincides with the right-hand side of (2.6). $\square$



> [!note]- Source note
> ${ }^{3}$ Their $\Lambda$ is our L, their $N$ is our $\left|\mathrm{A}_{2} / \mathrm{L}\right|$, and their points $v$ corresponds to our perturbed lattice points $x+\mathbf{p}_{x}$. Their sum runs over $x \in \mathrm{~L}$ such that $x+x^{\prime}-x^{\prime \prime}+\mathbf{p}_{x^{\prime}}-\mathbf{p}_{x^{\prime \prime}} \neq 0$. Since we work under the assumption (1.3), and $\mathbf{p}$ is L -periodic, we have $x+x^{\prime}-x^{\prime \prime}+\mathbf{p}_{x^{\prime}}-\mathbf{p}_{x^{\prime \prime}}=0$ iff $x+x^{\prime}-x^{\prime \prime}=0$

## Probabilistic formulation.

If $\mathbf{p}$ is L -periodic for some sub-lattice L , let $\mathbf{p}^{\bullet}$ be the random family of vectors defined by:

$$
\mathbf{p}^{\bullet}:=\left(\mathbf{p}_{x+x^{\bullet}}\right)_{x \in \mathrm{~A}_{2}},
$$

where $x^{\bullet}$ is chosen uniformly at random in the period $\mathrm{A}_{2} / \mathrm{L}$. It is $\mathrm{A}_{2}$-stationary in the sense that: For all $z \in \mathrm{~A}_{2},\left(\mathbf{p}_{x}^{\bullet}\right)_{x \in \mathrm{~A}_{2}}$ and $\left(\mathbf{p}_{x+z}^{\bullet}\right)_{x \in \mathrm{~A}_{2}}$ have the same finite-dimensional distributions.

With this point of view, the measure $\mathrm{Q}_{x}$ defined in (2.5) represents the law of $\mathbf{p}_{x}^{\bullet}-\mathbf{p}_{0}^{\bullet}$. In particular:

$$
\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)=\mathbb{E}\left[\left|\mathbf{p}_{x}^{\cdot}-\mathbf{p}_{0}^{\cdot}\right|^{2}\right] .
$$

### 2.5. The autocorrelation function

Let $\mathbf{p}^{\bullet}$ be a random, $\mathrm{A}_{2}$-stationary perturbation in the sense of (2.8). For $x \in \mathrm{~A}_{2}$, let $\mathbf{p}_{x}^{\bullet(1)}, \mathbf{p}_{x}^{\bullet(2)}$ be the coordinates of $\mathbf{p}_{x}^{\cdot}$ in the canonical basis. Assume that $\mathbb{E}\left[\left|\mathbf{p}_{0}^{\cdot}\right|^{2}\right]$ is finite.

- -  We define $\mathrm{C}: \mathrm{A}_{2} \rightarrow \mathcal{M}_{2}(\mathbb{R})$ as:

  

$$
\mathrm{C}: x \mapsto\left(\begin{array}{cc}
\mathbb{E}\left[\left(\mathbf{p}_{x}^{\bullet(1)}-\mathbf{p}_{0}^{\bullet(1)}\right)^{2}\right] & \mathbb{E}\left[\left(\mathbf{p}_{x}^{\bullet(1)}-\mathbf{p}_{0}^{\bullet(1)}\right)\left(\mathbf{p}_{x}^{\bullet(2)}-\mathbf{p}_{0}^{\bullet(2)}\right)\right] \\
\mathbb{E}\left[\left(\mathbf{p}_{x}^{\bullet(1)}-\mathbf{p}_{0}^{\bullet(1)}\right)\left(\mathbf{p}_{x}^{\bullet(2)}-\mathbf{p}_{0}^{\bullet(2)}\right)\right] & \mathbb{E}\left[\left(\mathbf{p}_{x}^{\bullet(2)}-\mathbf{p}_{0}^{\bullet(2)}\right)^{2}\right]
\end{array}\right) .
$$

We write $\mathrm{C}_{x}$ for the value of the matrix at $x \in \mathrm{~A}_{2}$ and denote by $\mathrm{C}_{x}^{a b}(a, b \in\{1,2\})$ its coefficients.

- -  We define the autocorrelation $\mathrm{R}: \mathrm{A}_{2} \rightarrow \mathcal{M}_{2}(\mathbb{R})$

  

$$
\mathrm{R}: x \mapsto\left(\begin{array}{cc}
\mathbb{E}\left[\mathbf{p}_{x}^{\bullet(1)} \mathbf{p}_{0}^{\bullet(1)}\right] & \mathbb{E}\left[\frac{1}{2}\left(\mathbf{p}_{x}^{\bullet(1)} \mathbf{p}_{0}^{\bullet(2)}+\mathbf{p}_{x}^{\bullet(2)} \mathbf{p}_{0}^{\bullet(1)}\right)\right] \\
\mathbb{E}\left[\frac{1}{2}\left(\mathbf{p}_{x}^{\bullet(1)} \mathbf{p}_{0}^{\bullet(2)}+\mathbf{p}_{x}^{\bullet(2)} \mathbf{p}_{0}^{\bullet(1)}\right)\right] & \mathbb{E}\left[\mathbf{p}_{x}^{\bullet(2)} \mathbf{p}_{0}^{\bullet(2)}\right]
\end{array}\right),
$$

We write similarly $\mathrm{R}_{x}$ and $\mathrm{R}_{x}^{a b}$ for $a, b \in\{1,2\}$. Denote by ${ }^{T}$ the transpose of a matrix. We have, for all $x \in \mathrm{~A}_{2}$ :

$$
\mathrm{C}_{x}=\mathbb{E}\left[\left(\mathbf{p}_{x}^{\cdot}-\mathbf{p}_{0}^{\cdot}\right)\left(\mathbf{p}_{x}^{\cdot}-\mathbf{p}_{0}^{\cdot}\right)^{T}\right], \quad \mathrm{R}_{x}=\frac{1}{2} \mathbb{E}\left[\mathbf{p}_{x}^{\cdot}\left(\mathbf{p}_{0}^{\cdot}\right)^{T}+\mathbf{p}_{0}^{\cdot}\left(\mathbf{p}_{x}^{\cdot}\right)^{T}\right] .
$$

Using stationarity, a direct computation gives:

$$
\mathrm{C}_{x}=2\left(\mathrm{R}_{0}-\mathrm{R}_{x}\right), \quad \mathbb{E}\left[\left(\mathbf{p}_{x}^{\cdot}-\mathbf{p}_{0}^{\cdot}\right)^{2}\right]=\operatorname{tr} \mathrm{C}_{x}=2 \operatorname{tr}\left(\mathrm{R}_{0}-\mathrm{R}_{x}\right) .
$$

Observe that R is a positive semidefinite matrix-valued function in the following sense: for all maps $h: \mathrm{A}_{2} \rightarrow \mathbb{C}$ with finite support, the matrix

$$
\sum_{x, y \in \mathrm{~A}_{2}} h(x) \overline{h(y)} \mathrm{R}_{x-y}=\frac{1}{2} \sum_{x, y \in \mathrm{~A}_{2}} h(x) \overline{h(y)} \mathbb{E}\left[\mathbf{p}_{x}^{\cdot}\left(\mathbf{p}_{y}^{\cdot}\right)^{T}+\mathbf{p}_{y}^{\cdot}\left(\mathbf{p}_{x}^{\cdot}\right)^{T}\right]
$$

is positive semi-definite. This has important "spectral" consequences, as we present next.

### 2.6. Spectral measure(s)

Denote by $\mathrm{S}_{2}^{+}$the cone of symmetric positive $2 \times 2$ matrices with real coefficients. A $\mathrm{S}_{2}^{+}$-valued measure is a map defined on the Borel $\sigma$-algebra of $\mathbb{R}^{2}$, with values in $\mathrm{S}_{2}^{+}$, satisfying the natural requirements ( $\sigma$-additivity etc.) for being a measure, see \[Kim11, Sec. 1.2 & 1.3\].

## Existence of the spectral measure.

The following result generalizes Bochner’s theorem on Fourier transforms of positive-definite functions.

**Lemma 2.4** (\[Fal69\]). There exists a $\mathrm{S}_{2}^{+}$-valued measure $\widehat{\mathrm{R}}$, defined on the Pontryagin dual $\Omega$, such that:

$$
\mathrm{R}_{x}=\int_{\Omega} \cos (2 \pi x \cdot \omega) \mathrm{d} \widehat{\mathrm{R}}(\omega) \text { for all } x \in \mathrm{~A}_{2} .
$$

The measure $\widehat{\mathrm{R}}$ is called the spectral measure of the perturbations. For a pedagogical presentation, building on the classical theorem of Bochner, we refer to \[Kim11, Thm. 2.2.3\]. We sketch the argument:

> [!proof]- Proof
> Both $x \mapsto \mathrm{R}_{x}^{11}$ and $x \mapsto \mathrm{R}_{x}^{22}$ are positive-definite (real-valued) functions in the usual sense, so by Bochner’s theorem their Fourier transform is a finite positive measure on the Pontryagin dual $\Omega$. As for $x \mapsto \mathrm{R}_{x}^{12}=\mathrm{R}_{x}^{21}$, it is not positive-definite in general, but can easily be written as the difference of two positive-definite functions, thus its Fourier transform is a (signed) measure on $\Omega$, with finite total mass. It remains to check that those four measures put together define a $\mathrm{S}_{2}^{+}$-valued measure $\widehat{\mathrm{R}}$. $\square$



**Remark 2.5**. The general result is stated in the Hermitian case, however here R is real-symmetric, and $\mathrm{R}_{x}=\mathrm{R}_{-x}$ by stationarity, thus $\mathrm{R}_{x}^{a b}=\int_{\Omega} \cos (2 \pi x \cdot \omega) \mathrm{d} \widehat{\mathrm{R}}^{a b}(\omega)$ and $\mathrm{R}_{x}=\int_{\Omega} \cos (2 \pi x \cdot \omega) \mathrm{d} \widehat{\mathrm{R}}(\omega)$.

## The trace measure and trace derivative.

Let $\widehat{\mathrm{R}}^{a b}(a, b \in\{1,2\})$ be the components of $\widehat{\mathrm{R}}$, which are (real-valued) finite measures on $\Omega$, corresponding to the Fourier transform of the components of R. Define the (real-valued) "trace" measure $\tau \widehat{\mathrm{R}}$ as:

$$
\tau \widehat{\mathrm{R}}:=\widehat{\mathrm{R}}^{11}+\widehat{\mathrm{R}}^{22},
$$

which is positive and finite, because so are $\widehat{\mathrm{R}}^{11}$ and $\widehat{\mathrm{R}}^{22}$. Since $\widehat{\mathrm{R}}$ takes values in $\mathrm{S}_{2}^{+}$, we know that for all $a, b \in\{1,2\}$, the measure $\widehat{\mathrm{R}}^{a b}$ is absolutely continuous with respect to $\tau \widehat{\mathrm{R}}$. Define the "trace derivative" $\widehat{\mathrm{R}}^{\prime}$ as the matrix-valued measurable map $\omega \mapsto \widehat{\mathrm{R}}^{\prime}(\omega)$, defined on $\Omega$, such that:

$$
\widehat{\mathrm{R}}^{\prime}:=\frac{\mathrm{d} \widehat{\mathrm{R}}}{\mathrm{~d} \tau \widehat{\mathrm{R}}} \text { in the sense that }\left(\widehat{\mathrm{R}}^{\prime}\right)^{a b}=\frac{\mathrm{d} \widehat{\mathrm{R}}^{a b}}{\mathrm{~d} \tau \widehat{\mathrm{R}}} \text { for } a, b \in\{1,2\} \text {. }
$$

It follows from \[Ros64\] that for $\tau \widehat{\mathrm{R}}$-a.e. $\omega$ in $\Omega$, the matrix $\widehat{\mathrm{R}}^{\prime}(\omega)$ is in $\mathrm{S}_{2}^{+}$and can be diagonalized ${ }^{4}$ in some orthonormal basis $\left(v_{1}(\omega), v_{2}(\omega)\right)$, with eigenvalues $\lambda_{1}(\omega), \lambda_{2}(\omega)$ such that

$$
\lambda_{1}(\omega)+\lambda_{2}(\omega)=1 .
$$

If $f=\left(f_{1}, f_{2}\right): \Omega \rightarrow \mathbb{R}^{2}$ is bounded, we can write:

$$
\sum_{a, b \in\{1,2\}} \int_{\Omega} f_{a} f_{b} \mathrm{~d} \widehat{\mathrm{R}}^{a b}=\int_{\Omega}\left(f \cdot \widehat{\mathrm{R}}^{\prime} f\right) \mathrm{d} \tau \widehat{\mathrm{R}}=\int_{\Omega}\left(\lambda_{1}\left(f \cdot v_{1}\right)^{2}+\lambda_{2}\left(f \cdot v_{2}\right)^{2}\right) \mathrm{d} \tau \widehat{\mathrm{R}} .
$$

**Lemma 2.6**. We have for all $x \in \mathrm{~A}_{2}$ :

$$
\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u) \leq 8 \pi^{2}|x|^{2} \operatorname{tr}\left(\int_{\Omega}|\omega|^{2} \mathrm{~d} \widehat{\mathrm{R}}(\omega)\right) .
$$

> [!proof]- Proof
> Using the definition of $\widehat{\mathrm{R}}$ and the elementary inequality $1-\cos (\theta) \leq \theta^{2}$, we have:
>
> $$
> \mathrm{R}_{0}-\mathrm{R}_{x}=\int_{\Omega}(1-\cos (2 \pi x \cdot \omega)) \mathrm{d} \widehat{\mathrm{R}}(\omega) \leq 4 \pi^{2} \int_{\Omega}|x \cdot \omega|^{2} \mathrm{~d} \widehat{\mathrm{R}}(\omega) \leq 4 \pi^{2}|x|^{2} \int_{\Omega}|\omega|^{2} \mathrm{~d} \widehat{\mathrm{R}}(\omega) .
> $$
>
> In particular, since taking $2 \operatorname{tr}\left(\mathrm{R}_{0}-\mathrm{R}_{x}\right)$ yields the second moment of $\mathrm{Q}_{x}$ (see (2.11) and (2.9)), we get:
>
> $$
> \int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)=2 \operatorname{tr}\left(\mathrm{R}_{0}-\mathrm{R}_{x}\right) \leq 8 \pi^{2}|x|^{2} \operatorname{tr}\left(\int_{\Omega}|\omega|^{2} \mathrm{~d} \widehat{\mathrm{R}}(\omega)\right) .
> $$
>
> $\square$



> [!note]- Source note
> ${ }^{4}$ The choice of $v_{1}, v_{2}, \lambda_{1}, \lambda_{2}$ can be made in a measurable fashion \[Wil72\].

### 2.7. A "periodic 2-design" inequality

Regular hexagons are 2-designs. Each non-zero lattice point is part of a "shell" of six distinct lattice points, obtained by applying a rotation of angle $\frac{k \pi}{3}(k=0, \ldots, 5)$, which form the vertices of a regular hexagon. Regular hexagons enjoy a certain geometric property known as being a 2-design.

**Definition 2.7**. \[CS12, Lemma 4.3\] Let $S$ be a finite set of points on the circle of radius $r>0$, assume that $S$ is symmetric around the origin. It is said to be a spherical 2-design when for all $u \in \mathbb{R}^{2}$, we have:

$$
\frac{1}{|S|} \sum_{s \in S}(s \cdot u)^{2}=\frac{1}{2} r^{2}|u|^{2} .
$$

The right-hand side of (2.16) is what one would obtain by averaging $s \mapsto(s \cdot u)^{2}$ over the circle $r \mathbb{S}^{1}$ of radius $r$, in other words we have the equality:

$$
\frac{1}{|S|} \sum_{s \in S}(s \cdot u)^{2}=\frac{1}{2 \pi r} \int_{s \in r \mathbb{S}^{1}}(s \cdot u)^{2} \mathrm{~d} s .
$$

**Remark 2.8** (Regular hexagons are 5-designs). For a regular hexagon of sidelength $r$, one can in fact replace the power 2 in (2.17) by any power up to 5. Equivalently (see \[CS12, Definition 4.2 & Lemma $4.3]$ ), for any polynomial $\mathrm{P}: \mathbb{R}^{2} \rightarrow \mathbb{R}$ of total degree up to 5 , we have:

$$
\frac{1}{|S|} \sum_{s \in S} \mathrm{P}(s)=\frac{1}{2 \pi r} \int_{s \in r \mathbb{S}^{1}} \mathrm{P}(s) \mathrm{d} s
$$

A periodic 2-design inequality. If $S$ is a "shell" of $\mathrm{A}_{2}$ as described above, and $\left(\mathrm{Q}_{x}\right)_{x \in \mathrm{~A}_{2}}$ are the measures associated to a periodic perturbation as in (2.5), can we ensure that, for some $\mathrm{c}>0$ :

$$
\sum_{s \in S} \int_{\mathbb{R}^{2}}(s \cdot u)^{2} \mathrm{dQ}_{s}(u) \geq \mathrm{c} \sum_{s \in S} \int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{s}(u) ?
$$

If we had $\mathrm{Q}_{s}=\mathrm{Q}$ for some Q independent on $s$, we could exchange the sum and the integral and write:

$$
\sum_{s \in S} \int_{\mathbb{R}^{2}}(s \cdot u)^{2} \mathrm{dQ}_{s}(u)=\int_{\mathbb{R}^{2}}\left(\sum_{s \in S}(s \cdot u)^{2}\right) \mathrm{dQ}(u)=\frac{1}{2} r^{2} \times|S| \times \int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}(u),
$$

using the 2-design property (2.16), which would yield (2.18). The problem ${ }^{5}$ is that $\mathrm{Q}_{s}$ does depend on $s$. The next proposition shows that, by averaging over a period, one recovers a certain inequality reminiscent of the 2-design property. For a regular hexagon, we sometimes say "radius" instead of sidelength.

**Proposition 2.9** (Periodic 2-design inequality). Let $S$ be a shell of $\mathrm{A}_{2}$ of radius $r>0$. Let $\mathbf{p}$ be a perturbation which is $N \mathrm{~A}_{2}$-periodic for some $N \geq 1$, in the sense of (2.2). We have:

$$
\sum_{s \in S} \sum_{x^{\prime} \in \mathrm{A}_{2} / N \mathrm{~A}_{2}}\left|s \cdot\left(\mathbf{p}_{s+x^{\prime}}-\mathbf{p}_{x^{\prime}}\right)\right|^{2} \geq \frac{1}{4} r^{2} \sum_{s \in S} \sum_{x^{\prime} \in \mathrm{A}_{2} / N \mathrm{~A}_{2}}\left|\mathbf{p}_{s+x^{\prime}}-\mathbf{p}_{x^{\prime}}\right|^{2} .
$$

Using our definition (2.5) of the measures $\left(\mathrm{Q}_{x}\right)_{x \in \mathrm{~A}_{2}}$, the inequality (2.19) (divided by $N^{2}$ ) yields (2.18) with $\mathrm{c}=\frac{1}{4} r^{2}$. The proof of Proposition 2.9 relies on the following geometric lemma:

**Lemma 2.10**. Let $S$ be the vertices of a regular hexagon of radius $r$, let $k$ be in $\mathbb{R}^{2}$. For $s \in S$, define:

$$
w_{s}(k):=2(1-\cos (2 \pi k \cdot s)) .
$$

The following inequality holds for all $v$ in $\mathbb{R}^{2}$ :

$$
\sum_{s \in S} w_{s}(k)(s \cdot v)^{2} \geq \frac{1}{4}\left(\sum_{s \in S} w_{s}(k)\right) r^{2}|v|^{2} .
$$

> [!note]- Source note
> ${ }^{5}$ This is, in essence, one of the breaking points in \[CS12\], see their erratum \[CS22\].

We postpone the proof of Lemma 2.10 to Appendix B, and we explain how to deduce Proposition 2.9.

> [!proof]- Proof of Proposition 2
> 9. Let $\mathbf{p}$ be a $N \mathrm{~A}_{2}$-periodic perturbation and let $\widehat{\mathbf{p}}$ be the Fourier transform of $\mathbf{p}$ as in (2.3). We first fix $s \in S$ and observe that for all frequencies $k \in \frac{1}{N} \widehat{\mathrm{~A}}_{2} / \mathrm{A}_{2}^{\star}$, we have
>
> $$
> \widehat{\mathbf{p} \cdot+s}(k)=e^{-2 i \pi s \cdot k} \widehat{\mathbf{p}}(k) .
> $$
>
> Dividing both sides of (2.19) by $N^{2}$ and applying Plancherel’s identity (2.4) yields:
>
> $$
> \frac{1}{N^{2}} \sum_{x^{\prime} \in \mathrm{A}_{2} / N \mathrm{~A}_{2}}\left|\mathbf{p}_{x^{\prime}+s}-\mathbf{p}_{x^{\prime}}\right|^{2}=\sum_{k \in \frac{1}{N} \widehat{\mathrm{~A}}_{2} / \mathrm{A}_{2}^{\star}}\left|e^{-2 i \pi s \cdot k}-1\right|^{2}|\widehat{\mathbf{p}}(k)|^{2},
> $$
>
> as well as (using the fact that $\widehat{s \cdot \mathbf{p}}(k)=s \cdot \widehat{\mathbf{p}}(k)$ because the vector $s$ is fixed):
>
> $$
> \frac{1}{N^{2}} \sum_{x^{\prime} \in \mathrm{A}_{2} / N \mathrm{~A}_{2}}\left|s \cdot\left(\mathbf{p}_{x^{\prime}+s}-\mathbf{p}_{x^{\prime}}\right)\right|^{2}=\sum_{k \in \frac{1}{N} \widehat{\mathrm{~A}}_{2} / \mathrm{A}_{2}^{\star}}\left|e^{-2 i \pi s \cdot k}-1\right|^{2}|s \cdot \widehat{\mathbf{p}}(k)|^{2} .
> $$
>
> Define, as in (2.20), $w_{s}(k):=\left|e^{-2 i \pi s \cdot k}-1\right|^{2}=2(1-\cos (2 \pi k \cdot s))$. Inserting (2.21) and (2.22) into (2.19), the desired inequality becomes:
>
> $$
> \sum_{k \in \frac{1}{N} \widehat{\mathrm{~A}}_{2} / \mathrm{A}_{2}^{\star}} \sum_{s \in S} w_{s}(k)|s \cdot \widehat{\mathbf{p}}(k)|^{2} \geq \frac{1}{4} r^{2} \sum_{k \in \frac{1}{N} \widehat{\mathrm{~A}}_{2} / \mathrm{A}_{2}^{\star}}\left(\sum_{s \in S} w_{s}(k)\right)|\widehat{\mathbf{p}}(k)|^{2} .
> $$
>
> Then (2.23), and thus (2.19), follows from applying Lemma 2.10 for each frequency $k$. $\square$



The constant $\frac{1}{4}$ appears to be asymptotically sharp as $N \rightarrow \infty$.

**Remark 2.11**. A square is also a spherical 2-design. However, the square lattice $\mathbb{Z}^{2}$ - whoses shells are squares - does not satisfy (2.18) for any $\mathrm{c}>0$.

### 2.8. An auxiliary minimality lemma

Let $v$ be a fixed unit vector in $\mathbb{R}^{2}$. For all $\alpha>0$, we consider the function $\Psi_{\alpha}: \mathbb{R}^{2} \rightarrow[0,+\infty)$ defined as:

$$
\Psi_{\alpha, v}: u \mapsto \sum_{x \in \mathrm{~A}_{2}}|(x+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|x+u|^{2}}
$$

This function is clearly $\mathrm{A}_{2}$-periodic, so it is enough to study its restriction to the fundamental hexagon $\mathcal{H}$.

**Proposition 2.12**. Let $\alpha_{\dagger}>0$ be fixed. There exists $\mathrm{c}>0$ such that for all $\alpha \in\left(0, \alpha_{\dagger}\right)$ and for all $u \in \mathcal{H}$ :

$$
\Psi_{\alpha, v}(u)-\Psi_{\alpha, v}(0) \geq \mathrm{c}|u|^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
$$

The proof of Proposition 2.12 relies on a cumbersome analysis given in Section C, including a handful of purely numerical inequalities. We emphasize that $\Psi_{\alpha, v}$ is not convex. The value of $\alpha_{\dagger}$ is irrelevant at this stage and will be chosen later, our argument works for all fixed $\alpha_{\dagger}$ and becomes more difficult for small $\alpha$ ’s.

**Remark 2.13**. In the sequel, we will encounter the function:

$$
\omega \mapsto \sum_{k \in \widehat{\mathrm{~A}}_{2}}|(k+\omega) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|k+\omega|^{2}}
$$

where $\omega$ lives in $\Omega$, the Pontryagin dual of $\mathrm{A}_{2}$. Since the reciprocal lattice $\widehat{\mathrm{A}}_{2}$ is obtained from $\mathrm{A}_{2}$ by a rotation and $\Omega$ is obtained from $\mathcal{H}$ by the same rotation, the conclusions of Proposition 2.12 apply readily.

## 3. Proof of Theorem 1

In this section, we denote by $S^{\star}$ the first shell of $\mathrm{A}_{2}$, of sidelength $r_{\star}$ (see Figure 1), and by $\mathrm{FS}(\mathbf{p})$ the "First-Shell" size of a perturbation $\mathbf{p}$, defined as (with $\mathrm{Q}_{x}$ as in (2.5), see also (2.9)):

$$
\mathrm{FS}(\mathbf{p}):=\sum_{x \in S^{\star}} \int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)
$$

We also define, with $\widehat{\mathrm{R}}$ the matrix-valued spectral measure of p as introduced in Section 2.6:

$$
\operatorname{SM}(\mathbf{p}):=\operatorname{tr}\left(\int_{\Omega}|w|^{2} \mathrm{~d} \widehat{\mathrm{R}}(\omega)\right) .
$$

By (2.15), if $\mathrm{SM}(\mathbf{p})=0$ then $\mathrm{FS}(\mathbf{p})=0$. Moreover if $\mathrm{FS}(\mathbf{p})=0$, then clearly $\mathbf{p}$ is constant. We prove the following quantitative version of Theorem 1:

**Proposition 3.1**. There exists a threshold $\alpha_{\dagger}>0$ and a constant $\mathrm{c}>0$ such that the following holds. Let p be a periodic perturbation.

- -  For $\alpha \geq \alpha_{\dagger}$, if $\|\mathbf{p}\| \leq \alpha^{-1}$, then:

  

$$
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq c e^{-\pi \alpha r_{\star}^{2}} \times \mathrm{FS}(\mathbf{p}) .
$$

- -  For $0<\alpha \leq \alpha_{\dagger}$, if $\|\mathbf{p}\| \leq \mathrm{c} e^{-\frac{2 \pi}{\alpha} r_{\star}^{2}}$, then:

  

$$
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq c e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \times \mathrm{SM}(\mathbf{p}) .
$$

We divide the proof of Proposition 3.1 in two parts: " $\alpha$ large" and " $\alpha$ small". The first case is easier, we simply use the periodic 2-design inequality of Section 2.7 to get a lower bound on the Hessian of the interaction energy. The second case is more subtle: it requires a distinction between "low" and "high" layers within $\mathrm{A}_{2}$, and the introduction of the spectral measure $\widehat{\mathrm{R}}$ after having moved to Fourier side thanks to Poisson’s summation formula. The rest of this section is devoted to proving the following two lemmas.

**Lemma 3.2** (Large $\alpha$ ). There exists a threshold $\alpha_{\dagger} \geq 1$, a small constant c and a large constant C such that the following holds for all $\alpha \geq \alpha_{\dagger}$ and all periodic perturbations $\mathbf{p}$ :

- -  If $\|\mathbf{p}\| \leq \frac{1}{\alpha}$, we have:

  

$$
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq c e^{-\pi \alpha r_{\star}^{2}} \times \mathrm{FS}(\mathbf{p}) .
$$

- -  Under our general assumption $\|\mathbf{p}\| \leq \frac{r_{\star}}{20}$, see (1.3), we have:

  

$$
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq-\mathrm{C} e^{-\frac{\pi \alpha}{2} r_{\star}^{2}} \times \mathrm{FS}(\mathbf{p}) .
$$

**Lemma 3.3** (Small $\alpha$ ). With $\alpha_{\dagger}$ as above, there exists a small constant c and a large constant C such that the following holds for all $0<\alpha \leq \alpha_{\dagger}$ and all periodic perturbations $\mathbf{p}$ :

- -  If $\|\mathbf{p}\| \leq \mathrm{c} e^{-\frac{2 \pi}{\alpha} r_{\star}^{2}}$, we have:

  

$$
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq c e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \times \mathrm{SM}(\mathbf{p}) .
$$

- -  Under our general assumption $\|\mathbf{p}\| \leq \frac{r_{\star}}{20}$, see (1.3), we have:

  

$$
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq-\mathrm{C} \alpha^{-1} \times \mathrm{SM}(\mathbf{p}) .
$$

The lower bounds (3.4) and (3.6) are not needed for Proposition 3.1 but they follow from the same analysis and will be useful later when considering mixtures of the $\Phi_{\alpha}$ ’s in the proof of Theorem 2.

The starting point for both lemmas is (2.6), namely the fact that, with $\mathrm{Q}_{x}$ as in (2.5):

$$
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)=\sum_{x \in \mathrm{~A}_{2} \backslash\{0\}} \int_{\mathbb{R}^{2}}\left(\mathrm{G}_{\alpha}(x+u)-\mathrm{G}_{\alpha}(x)\right) \mathrm{dQ}_{x}(u),
$$

where $\mathrm{G}_{\alpha}: \mathbb{R}^{2} \rightarrow \mathbb{R}$ is the Gaussian interaction potential $\mathrm{G}_{\alpha}(x)=\Phi_{\alpha}(|x|)=e^{-\pi \alpha|x|^{2}}$.

### 3.1. First case: $\alpha$ large

Without loss of generality, we can take here $\alpha \geq 1$. We start with the proof of (3.3) and assume that $\mathbf{p}$ is bounded by $\frac{1}{\alpha}$.

Step 1. Taylor expansion. In view of (3.7), for fixed $x \in \mathrm{~A}_{2}$ and $u$ in $\mathbb{R}^{2}$, we use a second-order Taylor expansion:

$$
\mathrm{G}_{\alpha}(x+u)-\mathrm{G}_{\alpha}(x)=\nabla \mathrm{G}_{\alpha}(x) \cdot u+\int_{0}^{1}(1-t) \nabla^{2} \mathrm{G}_{\alpha}(x+t u)(u, u) \mathrm{d} t,
$$

and we integrate this identity against $\mathrm{Q}_{x}$. The first-order term vanishes thanks to Remark 2.2, and thus:

$$
\int_{\mathbb{R}^{2}}\left(\mathrm{G}_{\alpha}(x+u)-\mathrm{G}_{\alpha}(x)\right) \mathrm{dQ}_{x}(u)=\int_{0}^{1}(1-t)\left(\int_{\mathbb{R}^{2}} \nabla^{2} \mathrm{G}_{\alpha}(x+t u)(u, u) \mathrm{dQ}_{x}(u)\right) \mathrm{d} t .
$$

For any $z, u$ in $\mathbb{R}^{2}$, a direct computation gives:

$$
\nabla^{2} \mathrm{G}_{\alpha}(z)(u, u)=2 \pi \alpha\left(2 \pi \alpha|z \cdot u|^{2}-|u|^{2}\right) e^{-\pi \alpha|z|^{2}} .
$$

and then for $t \in[0,1]$, applying (3.9) to $z=x+t u$ yields:

$$
\nabla^{2} \mathrm{G}_{\alpha}(x+t u)(u, u)=2 \pi \alpha\left(2 \pi \alpha|(x+t u) \cdot u|^{2}-|u|^{2}\right) e^{-\pi \alpha|x+t u|^{2}},
$$

Expanding the squares, using $t x \cdot u \geq-|x \cdot u|$, and discarding the non-negative $2 \pi \alpha t^{2}|u|^{4}$ term, we get:

$$
\begin{aligned}
& \left(2 \pi \alpha|(x+t u) \cdot u|^{2}-|u|^{2}\right) e^{-\pi \alpha|x+t u|^{2}} \\
& \quad \geq\left(2 \pi \alpha|x \cdot u|^{2}-4 \pi \alpha|x \cdot u||u|^{2}-|u|^{2}\right) e^{-\pi \alpha|x|^{2}-\pi \alpha t^{2}|u|^{2}-2 \pi t \alpha x \cdot u} .
\end{aligned}
$$

Since we assume that $\|\mathbf{p}\| \leq \frac{1}{\alpha}$, the measure $\mathrm{Q}_{x}$ is supported on the disk $\left\{u,|u| \leq \frac{2}{\alpha}\right\}$. For $|u| \leq \frac{2}{\alpha}$, we have, for some C independent of $\alpha \geq 1$ and of $x, t, u$ :

$$
4 \pi \alpha|x \cdot u||u|^{2} \leq \pi \alpha|x \cdot u|^{2}+\mathrm{C}|u|^{2}
$$

using Young’s inequality first, then our assumption on $|u|$. For the same reasons:

$$
0 \leq \pi \alpha t^{2}|u|^{2} \leq \mathrm{C}, \quad-\mathrm{C}|x| \leq 2 \pi t \alpha x \cdot u \leq \mathrm{C}|x| .
$$

Using (3.12), we get:

$$
2 \pi \alpha|x \cdot u|^{2}-4 \pi \alpha|x \cdot u||u|^{2}-|u|^{2} \geq \pi \alpha|x \cdot u|^{2}-(\mathrm{C}+1)|u|^{2},
$$

and thus, returning to (3.11) and controlling the exponent by its worst/best value using (3.13):

$$
\left(2 \pi \alpha|(x+t u) \cdot u|^{2}-|u|^{2}\right) e^{-\pi \alpha|x+t u|^{2}} \geq \pi \alpha|x \cdot u|^{2} e^{-\pi \alpha|x|^{2}-\mathrm{C}|x|-\mathrm{C}}-(\mathrm{C}+1)|u|^{2} e^{-\pi \alpha|x|^{2}+\mathrm{C}|x|} .
$$

Step 2. A lower bound for the first shell. We focus on the first shell of the lattice $S^{\star}$, of radius $r_{\star}$. Claim 3.4. There exists $\mathrm{c}>0$ such that, if $\alpha$ is large enough:

$$
\sum_{x \in S^{\star}} \int_{\mathbb{R}^{2}}\left(\pi \alpha|x \cdot u|^{2} e^{-\pi \alpha|x|^{2}-\mathrm{C}|x|-\mathrm{C}}-(\mathrm{C}+1)|u|^{2} e^{-\pi \alpha|x|^{2}+\mathrm{C}|x|}\right) \mathrm{dQ}_{x}(u) \geq \mathrm{c} \alpha e^{-\pi \alpha r_{\star}^{2}} \mathrm{FS}(\mathbf{p}) .
$$

> [!proof]- Proof
> Using first Proposition 2.9, then the definition (3.1) of FS, we have:
>
> $$
> \begin{aligned}
> \sum_{x \in S^{\star}} \int_{\mathbb{R}^{2}} \pi \alpha|x \cdot u|^{2} e^{-\pi \alpha|x|^{2}-\mathrm{C}|x|-\mathrm{C}} \mathrm{dQ}_{x}(u) & =\pi \alpha e^{-\pi \alpha r_{\star}^{2}-\mathrm{C} r_{\star}-\mathrm{C}} \times\left(\sum_{x \in S^{\star}} \int_{\mathbb{R}^{2}}|x \cdot u|^{2} \mathrm{dQ}_{x}(u)\right) \\
> & \geq \pi \alpha e^{-\pi \alpha r_{\star}^{2}-\mathrm{C} r_{\star}-\mathrm{C}} \times \frac{1}{4}\left(\sum_{x \in S^{\star}} \int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)\right)=\left(\frac{\pi}{4} e^{-\mathrm{C} r_{\star}-\mathrm{C}}\right) \alpha e^{-\pi \alpha r_{\star}^{2}} \mathrm{FS}(\mathbf{p}) .
> \end{aligned}
> $$
>
> Write $\left(\frac{\pi}{4} e^{-\mathrm{Cr} r_{\star}-\mathrm{C}}\right)$ as some positive constant c. The left-hand side of (3.15) is thus bounded below by:
>
> $$
> \left(\mathrm{c} \alpha-(\mathrm{C}+1) e^{\mathrm{C} r_{\star}}\right) e^{-\pi \alpha r_{\star}^{2}} \mathrm{FS}(\mathbf{p}) .
> $$
>
> For $\alpha$ large enough, we have $\mathrm{c} \alpha-(\mathrm{C}+1) e^{\mathrm{C} r_{\star}} \geq \frac{1}{2} \mathrm{c} \alpha$, which concludes the proof of Claim 3.4. $\square$



This last step only works for a fixed radius of the shell. For "higher" shells, we use a rough lower bound.

## Step 3. A lower bound for higher shells.

Claim 3.5. If $x \in \mathrm{~A}_{2} \backslash\{0\}, t \in[0,1]$, and $\mathrm{Q}_{x}$ is supported on $\{u,|u| \leq \varepsilon\}$ for some $\varepsilon>0$, we have:

$$
\int_{\mathbb{R}^{2}}\left(2 \pi \alpha|(x+t u) \cdot u|^{2}-|u|^{2}\right) e^{-\pi \alpha|x+t u|^{2}} \mathrm{dQ}_{x}(u) \geq-e^{-\pi \alpha|x|^{2}+2 \pi \alpha|x| \varepsilon}\left(\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)\right) .
$$

> [!proof]- Proof
> We simply discard the positive contribution, and write: $e^{-\pi \alpha|x+t u|^{2}} \leq e^{-\pi \alpha|x|^{2}+2 \pi \alpha|x| \varepsilon}$. $\square$



Since we assume here that $\|\mathbf{p}\|$ is smaller than $\frac{1}{\alpha}$, we can take $\varepsilon=\frac{2}{\alpha}$ in (3.16) and get:

$$
\int_{\mathbb{R}^{2}}\left(2 \pi \alpha|(x+t u) \cdot u|^{2}-|u|^{2}\right) e^{-\pi \alpha|x+t u|^{2}} \mathrm{dQ}_{x}(u) \geq-e^{-\pi \alpha|x|^{2}+4 \pi|x|}\left(\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)\right) .
$$

Combining (3.7), (3.8), (3.10), (3.14), (3.15) and (3.17), and integrating over $t$, we find that, for some small constant $\mathrm{c}>0$, provided $\alpha$ is large enough, the quantity $\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)$ is bounded below by:

$$
2 \pi \alpha\left(\mathbf{c} \alpha e^{-\pi \alpha r_{\star}^{2}} \mathrm{FS}(\mathbf{p})-\sum_{x \in \mathrm{~A}_{2},|x|>r_{\star}} e^{-\pi \alpha|x|^{2}+4 \pi|x|}\left(\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)\right)\right) .
$$

We want to argue that, for $\alpha$ large enough, the second sum in (3.18) is dominated by the first one because of the quickly decreasing Gaussian weight. However, we also need to compare the values of $\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)$ for $x$ in the first shell, which contribute to $\mathrm{FS}(\mathbf{p})$ (see (3.1)), and its values in "higher" shells.

## Step 4. Comparing relative displacements far and close to the origin.

Claim 3.6. For $x \in \mathrm{~A}_{2}$, with $|x|>r_{\star}$, we have:

$$
\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u) \leq\left(\frac{|x|}{r_{\star}}\right)^{2} \mathrm{FS}(\mathbf{p}) .
$$

> [!proof]- Proof
> This is easy to see with the probabilistic formulation, for which (see (2.9)):
>
> $$
> \int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)=\mathbb{E}\left[\left|\mathbf{p}_{x}^{\cdot}-\mathbf{p}_{0}^{\cdot}\right|^{2}\right],
> $$
>
> where $\mathbf{p}^{\bullet}$ is the $\mathrm{A}_{2}$-stationary random perturbation defined in (2.7). Pick a lattice point $x \in \mathrm{~A}_{2}$, there exists $n \leq \frac{|x|}{r_{\star}}$ and a path $0=x_{1}, \ldots, x_{n}=x$ within $\mathrm{A}_{2}$ such that $x_{i+1}-x_{i}$ belongs to the first shell $S^{\star}$ for all $i=0, \ldots, n-1$. We have, using Cauchy-Schwarz, the stationarity of $\mathbf{p}^{\bullet}$, and a rough upper bound:
>
> $$
> \begin{aligned}
> & \mathbb{E}\left[\left|\mathbf{p}_{x}^{\cdot}-\mathbf{p}_{0}^{\cdot}\right|^{2}\right]=\mathbb{E}\left[\left|\sum_{i=0}^{n-1} \mathbf{p}_{x_{i+1}}^{\cdot}-\mathbf{p}_{x_{i}}^{\cdot}\right|^{2}\right] \leq n \sum_{i=0}^{n-1} \mathbb{E}\left[\left|\mathbf{p}_{x_{i+1}}^{\cdot}-\mathbf{p}_{x_{i}}^{\cdot}\right|^{2}\right] \\
> &=n \sum_{i=0}^{n-1} \mathbb{E}\left[\left|\mathbf{p}_{x_{i+1}-x_{i}}^{\cdot}-\mathbf{p}_{0}^{\cdot}\right|^{2}\right] \leq n^{2} \sum_{x \in S^{\star}} \mathbb{E}\left[\left|\mathbf{p}_{x}^{\cdot}-\mathbf{p}_{0}^{\cdot}\right|^{2}\right] .
> \end{aligned}
> $$
>
> $\square$



Step 5. Proof of (3.3). Inserting (3.19) into (3.18), we find:

$$
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq 2 \pi \alpha\left(\mathrm{c} \alpha e^{-\pi \alpha r_{\star}^{2}}-\frac{1}{r_{\star}^{2}} \sum_{x \in \mathrm{~A}_{2},|x|>r_{\star}}|x|^{2} e^{-\pi \alpha|x|^{2}+4 \pi|x|}\right) \mathrm{FS}(\mathbf{p}) .
$$

As $\alpha \rightarrow \infty$, we have $\sum_{x \in \mathrm{~A}_{2},|x|>r_{\star}}|x|^{2} e^{-\pi \alpha|x|^{2}+4 \pi|x|}=o\left(e^{-\pi \alpha r_{\star}^{2}}\right)$ which concludes the proof of (3.3) with an extra factor $\alpha^{2}$, which we discard for clarity (here $\alpha$ is bounded below by 1).

This yields local optimality of $\mathrm{A}_{2}$ with respect to Gaussian potentials that are "very peaked", and are thus essentially nearest-neighbor interactions. The main ingredient is our "periodic 2-design inequality", which basically leverages the lattice symmetry to ensure that some Hessian is positive.

We conclude the proof of Lemma 3.2 by proving (3.4). We now only assume that $\|\mathbf{p}\|$ satisfies (1.3). Step 6. A general lower bound. We proceed as above: for each $x \in \mathrm{~A}_{2} \backslash\{0\}$, use the Taylor expansion (3.8) and insert the expression (3.10) for the second derivative. Then, discard the positive contribution and simply use the rough lower bound (3.16) with $\varepsilon=2\|\mathbf{p}\| \leq \frac{r_{\star}}{10}$. We get:

$$
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq-\mathrm{C} \alpha \sum_{x \in \mathrm{~A}_{2}, x \neq 0} e^{-\pi \alpha|x|^{2}+\frac{1}{5} \pi \alpha|x| r_{\star}}\left(\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)\right) .
$$

Inserting (3.19), we can actually write this lower bound in terms of $\mathrm{FS}(\mathbf{p})$ :

$$
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq-\mathrm{C} \alpha\left(\sum_{x \in \mathrm{~A}_{2}, x \neq 0}|x|^{2} e^{-\pi \alpha|x|^{2}+\frac{1}{5} \pi \alpha|x| r_{\star}}\right) \mathrm{FS}(\mathbf{p}) .
$$

For $\alpha$ large enough, the sum is dominated by the contribution of the first shell, which yields

$$
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq-\mathrm{C} \alpha e^{-\pi \alpha r_{\star}^{2}+\frac{1}{5} \pi \alpha r_{\star}^{2}} \times \mathrm{FS}(\mathbf{p}),
$$

and since $\alpha e^{-\pi \alpha r_{\star}^{2}+\frac{1}{5} \pi \alpha r_{\star}^{2}}=o\left(e^{-\frac{\pi \alpha}{2} r_{\star}^{2}}\right)$ as $\alpha \rightarrow \infty$, we get (3.4). In conclusion, we can choose $\alpha_{\dagger} \geq 1$ large enough such that (3.3) and (3.4) hold for $\alpha \geq \alpha_{\dagger}$.

### 3.2. Second case: $\alpha$ small.

We now assume that $\alpha \in\left(0, \alpha_{\dagger}\right)$, where $\alpha_{\dagger}$ is the threshold fixed above. We start with the proof of (3.5). Step 0. Decomposition into low and high layers. Let $R \geq 0$ to be chosen later. We return to (3.7) and split the lattice sum into "low" and "high" layers, namely we write $\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)=$ Low + High:

$$
\text { Low }:=\sum_{x \in \mathrm{~A}_{2},|x| \leq R} \int_{\mathbb{R}^{2}}\left(\mathrm{G}_{\alpha}(x+u)-\mathrm{G}_{\alpha}(x)\right) \mathrm{dQ}_{x}(u), \quad \text { High }:=\sum_{x \in \mathrm{~A}_{2},|x|>R} \int_{\mathbb{R}^{2}}\left(\mathrm{G}_{\alpha}(x+u)-\mathrm{G}_{\alpha}(x)\right) \mathrm{dQ}_{x}(u) .
$$

We start with the Low term (we can include $x=0$ in the sum, as its contribution is zero since $\mathrm{Q}_{0}=\delta_{0}$ ). Step 1: Taylor expansion to third order. For all $x, u$ we can write:

$$
\mathrm{G}_{\alpha}(x+u)=\mathrm{G}_{\alpha}(x)+\nabla \mathrm{G}_{\alpha}(x) \cdot u+\frac{1}{2} \nabla^{2} \mathrm{G}_{\alpha}(x)(u, u)+\mathcal{O}\left(|u|^{3}\right)\left\|\nabla^{3} \mathrm{G}_{\alpha}\right\|_{\infty} .
$$

By scaling, we have $\left\|\nabla^{3} \mathrm{G}_{\alpha}\right\|_{\infty}=\mathrm{C} \alpha^{\frac{3}{2}}$. Integrating this expansion against $\mathrm{Q}_{x}$ yields, for some $\mathrm{C}>0$ :

$$
\int_{\mathbb{R}^{2}} \mathrm{G}_{\alpha}(x+u) \mathrm{dQ}_{x}(u) \geq \mathrm{G}_{\alpha}(x)+\frac{1}{2} \int_{\mathbb{R}^{2}} \nabla^{2} \mathrm{G}_{\alpha}(x)(u, u) \mathrm{dQ}_{x}(u)-\mathrm{C}\|\mathbf{p}\| \alpha^{\frac{3}{2}} \int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)
$$

where we used the fact that $\mathrm{Q}_{x}$ is centered, and supported on a disk of radius $2\|\mathbf{p}\|$. We may thus write:

$$
\text { Low }=\frac{1}{2} \sum_{x \in \mathrm{~A}_{2},|x| \leq R} \int_{\mathbb{R}^{2}} \nabla^{2} \mathrm{G}_{\alpha}(x)(u, u) \mathrm{dQ}_{x}(u)+\text { ErrorLow }_{1},
$$

with an error term satisfying:

$$
\text { ErrorLow }_{1} \geq-\mathrm{C}\|\mathbf{p}\| \alpha^{\frac{3}{2}} \sum_{x \in \mathrm{~A}_{2},|x| \leq R} \int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u) .
$$

Step 2: Re-introducing the missing layers. Using (3.9), we know that for all $x, u$ we have:

$$
\nabla^{2} \mathrm{G}_{\alpha}(x)(u, u)=2 \pi \alpha\left(2 \pi \alpha|x \cdot u|^{2}-|u|^{2}\right) e^{-\pi \alpha|x|^{2}} \leq 4 \pi^{2} \alpha^{2}|x|^{2}|u|^{2} e^{-\pi \alpha|x|^{2}} .
$$

We now simply re-introduce the missing layers in the sum over $x$ in (3.21) and write:

$$
\begin{gathered}
\sum_{x \in \mathrm{~A}_{2},|x| \leq R} \int_{\mathbb{R}^{2}} \nabla^{2} \mathrm{G}_{\alpha}(x)(u, u) \mathrm{dQ}_{x}(u)=\sum_{x \in \mathrm{~A}_{2}} \int_{\mathbb{R}^{2}} \nabla^{2} \mathrm{G}_{\alpha}(x)(u, u) \mathrm{dQ}_{x}(u)-\sum_{x \in \mathrm{~A}_{2},|x|>R} \int_{\mathbb{R}^{2}} \nabla^{2} \mathrm{G}_{\alpha}(x)(u, u) \mathrm{dQ}_{x}(u) \\
\geq \sum_{x \in \mathrm{~A}_{2}} \int_{\mathbb{R}^{2}} \nabla^{2} \mathrm{G}_{\alpha}(x)(u, u) \mathrm{dQ}_{x}(u)-4 \pi^{2} \alpha^{2} \sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{2} e^{-\pi \alpha|x|^{2}}\left(\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)\right) .
\end{gathered}
$$

Combining this with (3.21), (3.22), we write:

$$
\text { Low }=\text { MainLow }+ \text { ErrorLow }_{2},
$$

where MainLow is the full lattice sum

$$
\text { MainLow }:=\frac{1}{2} \sum_{x \in \mathrm{~A}_{2}} \int_{\mathbb{R}^{2}} \nabla^{2} \mathrm{G}_{\alpha}(x)(u, u) \mathrm{dQ}_{x}(u),
$$

and the error term is now such that:

$$
\operatorname{ErrorLow}_{2} \geq-\mathrm{C}\|\mathbf{p}\| \sum_{x \in \mathrm{~A}_{2},|x| \leq R} \int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)-\mathrm{C} \sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{2} e^{-\pi \alpha|x|^{2}}\left(\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)\right) .
$$

**Remark 3.7**. In (3.24) we discarded some powers of $\alpha$ ( $\alpha^{\frac{3}{2}}$ in front of the first sum and $\alpha^{2}$ in front of the second one), and blended them into the multiplicative constant, which is valid because $\alpha \leq \alpha_{\dagger}$. Those prefactors would only have a minor effect, as ultimately the main barrier to overcome is exponential in $\frac{1}{\alpha}$, so we prefer to not keep track of them.

In the next step, we focus on MainLow and move to Fourier side using Poisson summation’s formula. Step 3: Introducing the autocorrelation and the spectral measure(s). For all $x, u$, write $u=\left(u_{1}, u_{2}\right)$ and $\nabla^{2} \mathrm{G}_{\alpha}(x)(u, u)$ as:

$$
\nabla^{2} \mathrm{G}_{\alpha}(x)(u, u)=\sum_{a, b \in\{1,2\}} \partial_{a b}^{2} \mathrm{G}_{\alpha}(x) u_{a} u_{b},
$$

and observe that, with the notation introduced in (2.10), (2.11), we have:

$$
\int_{\mathbb{R}^{2}} u_{a} u_{b} \mathrm{dQ}_{x}(u)=\mathrm{C}^{a b}=2\left[\mathrm{R}_{0}^{a b}-\mathrm{R}_{x}^{a b}\right],
$$

where R is the "autocorrelation" of p. Combining (3.25), (3.26) and (3.23), we may thus write:

$$
\text { MainLow }=\sum_{a, b \in\{1,2\}} \sum_{x \in \mathrm{~A}_{2}} \partial_{a b}^{2} \mathrm{G}_{\alpha}(x)\left[\mathrm{R}_{0}^{a b}-\mathrm{R}_{x}^{a b}\right] .
$$

Since $\mathrm{G}_{\alpha}$ is a Schwartz function, so are its derivatives. Moreover the autocorrelation is bounded, so we may apply Poisson’s summation formula, which gives, for each $a, b \in\{1,2\}$ :

$$
\sum_{x \in \mathrm{~A}_{2}} \partial_{a b}^{2} \mathrm{G}_{\alpha}(x)\left[\mathrm{R}_{0}^{a b}-\mathrm{R}_{x}^{a b}\right]=\sum_{k \in \widehat{\mathrm{~A}}_{2}} \widehat{\partial_{a b}^{2} \mathrm{G}_{\alpha}}(k) \times \mathrm{R}_{0}^{a b}-\widehat{\partial_{a b}^{2} \mathrm{G}_{\alpha}} \star \widehat{\mathrm{R}}^{a b}(k)
$$

using the spectral measures $\widehat{\mathrm{R}}^{a b}$ introduced in Section 2.6. An elementary computation shows that:

$$
\widehat{\partial_{a b}^{2} \mathrm{G}_{\alpha}}(k)=-4 \pi^{2} \widehat{\mathrm{G}_{\alpha}}(k) k_{a} k_{b}
$$

for all $k$ and $a, b \in\{1,2\}$. Since $\widehat{\mathrm{R}}^{a b}$ is a measure on $\Omega$, we can write the convolution $\widehat{\partial_{a b}^{2} \mathrm{G}_{\alpha}} \star \widehat{\mathrm{R}}^{a b}$ as:

$$
\widehat{\partial_{a b}^{2} \mathrm{G}_{\alpha}} \star \widehat{\mathrm{R}}^{a b}(k)=-4 \pi^{2} \int_{\Omega} \widehat{\mathrm{G}_{\alpha}}(k+\omega)(k+\omega)_{a}(k+\omega)_{b} \mathrm{~d} \widehat{\mathrm{R}}^{a b}(\omega),
$$

and we obtain, after summing over $a, b \in\{1,2\}$ and over $k \in \widehat{\mathrm{~A}}_{2}$ :

$$
\text { MainLow }=4 \pi^{2} \sum_{k \in \widehat{A}_{2}} \sum_{a, b \in\{1,2\}}\left(\int_{\Omega} \widehat{\mathrm{G}_{\alpha}}(k+\omega)(k+\omega)_{a}(k+\omega)_{b} \mathrm{~d} \widehat{\mathrm{R}}^{a b}(\omega)-\mathrm{R}_{0}^{a b} \widehat{\mathrm{G}_{\alpha}}(k) k_{a} k_{b}\right) .
$$

We now combine the four coefficients $\widehat{\mathrm{R}}^{a b}$ of the matrix-valued spectral measure $\widehat{\mathrm{R}}$, introduce the trace measure $\tau \widehat{\mathrm{R}}$ as in (2.13), and use the identity (2.14) to write

$$
\begin{aligned}
\sum_{k \in \widehat{A}_{2}} \sum_{a, b \in\{1,2\}} \int_{\Omega} \widehat{G_{\alpha}} & (k+\omega)(k+\omega)_{a}(k+\omega)_{b} \mathrm{~d} \widehat{\mathrm{R}}^{a b}(\omega) \\
& =\sum_{k \in \widehat{\mathrm{~A}_{2}}} \int_{\Omega} \widehat{\mathrm{G}_{\alpha}}(k+\omega)\left(\lambda_{1}(\omega)\left((k+\omega) \cdot v_{1}(\omega)\right)^{2}+\lambda_{2}(\omega)\left((k+\omega) \cdot v_{2}(\omega)\right)^{2}\right) \mathrm{d} \tau \widehat{\mathrm{R}}(\omega),
\end{aligned}
$$

where $\lambda_{1}, \lambda_{2}$ are the $\omega$-dependent eigenvalues of the "trace derivative" $\widehat{\mathrm{R}}^{\prime}(\omega)$, and $v_{1}, v_{2}$ its eigenvectors, forming an orthonormal basis. On the other hand, using the fact that $\mathrm{R}_{0}=\int_{\Omega} \mathrm{d} \widehat{\mathrm{R}}$ by (2.12), and applying (2.14) again, we can write:

$$
\begin{aligned}
\sum_{k \in \widehat{A}_{2}} \sum_{a, b \in\{1,2\}} \mathrm{R}_{0}^{a b} \widehat{\mathrm{G}_{\alpha}}(k) k_{a} k_{b}=\sum_{k \in \widehat{\mathrm{~A}}_{2}} & \sum_{a, b \in\{1,2\}} \int_{\Omega} \widehat{\mathrm{G}_{\alpha}}(k) k_{a} k_{b} \mathrm{~d} \widehat{\mathrm{R}}^{a b}(\omega) \\
& =\int_{\Omega} \sum_{k \in \widehat{\mathrm{~A}_{2}}} \widehat{\mathrm{G}_{\alpha}}(k)\left(\lambda_{1}(\omega)\left(k \cdot v_{1}(\omega)\right)^{2}+\lambda_{2}(\omega)\left(k \cdot v_{2}(\omega)\right)^{2}\right) \mathrm{d} \tau \widehat{\mathrm{R}}(\omega)
\end{aligned}
$$

Finally, recall that $\widehat{\mathrm{G}_{\alpha}}(k)=\alpha^{-1} e^{-\frac{\pi}{\alpha}|k|^{2}}$ (see (2.1)) and introduce, as in (2.24), the function:

$$
\Psi_{\alpha, v}: \omega \mapsto \sum_{k \in \widehat{\mathrm{~A}}_{2}}|(k+\omega) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|k+\omega|^{2}} .
$$

We obtain the following expression, where $\lambda_{1}, \lambda_{2}, v_{1}, v_{2}$ are functions of $\omega$ :

$$
\text { MainLow }=4 \pi^{2} \alpha^{-1}\left(\int_{\Omega}\left(\lambda_{1}\left(\Psi_{\alpha, v_{1}}(\omega)-\Psi_{\alpha, v_{1}}(0)\right)+\lambda_{2}\left(\Psi_{\alpha, v_{2}}(\omega)-\Psi_{\alpha, v_{2}}(0)\right)\right) \mathrm{d} \tau \widehat{\mathrm{R}}(\omega)\right) .
$$

Step 4: Coercivity of MainLow. By Proposition 2.12, we know that there exists $\mathrm{c}>0$ such that, for all $\alpha \in\left(0, \alpha_{\dagger}\right)$, for all choices of $v$ such that $|v|=1$, and all $\omega \in \Omega$ :

$$
\Psi_{\alpha, v}(\omega)-\Psi_{\alpha, v}(0) \geq \mathrm{c}|\omega|^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
$$

We may thus write (recall that $\lambda_{1}+\lambda_{2}=1$ almost everywhere, see Section 2.6):

$$
\int_{\Omega}\left(\lambda_{1}\left(\Psi_{\alpha, v_{1}}(\omega)-\Psi_{\alpha, v_{1}}(0)\right)+\lambda_{2}\left(\Psi_{\alpha, v_{2}}(\omega)-\Psi_{\alpha, v_{2}}(0)\right)\right) \mathrm{d} \tau \widehat{\mathrm{R}}(\omega) \geq \mathrm{c} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \operatorname{tr}\left(\int_{\Omega}|w|^{2} \mathrm{~d} \widehat{\mathrm{R}}(\omega)\right) .
$$

Inserting this into (3.27), and using our notation $\mathrm{SM}(\mathbf{p})$ (see (3.2)), we obtain the following lower bound:

$$
\text { MainLow } \geq \mathrm{c} e^{-\frac{\pi}{\alpha} r_{*}^{2} \mathrm{SM}(\mathbf{p}),}
$$

where we discarded the $\alpha^{-1}$ factor for simplicity (here $\alpha \leq \alpha_{\dagger}$ ). For all $x \in \mathrm{~A}_{2}$, using Lemma 2.6 we get:

$$
\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u) \leq \mathrm{C}|x|^{2} \times \mathrm{SM}(\mathbf{p}) .
$$

Inserting (3.29) into the expression (3.24) of ErrorLow $_{2}$, this yields:

$$
\operatorname{ErrorLow}_{2} \geq-\mathrm{C}\left(\|\mathbf{p}\| \sum_{x \in \mathrm{~A}_{2},|x| \leq R}|x|^{2}+\sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{4} e^{-\pi \alpha|x|^{2}}\right) \operatorname{SM}(\mathbf{p}) .
$$

In conclusion, we have obtained Low = MainLow + ErrorLow $_{2}$, with MainLow as in (3.27), bounded below in terms of $\mathrm{SM}(\mathbf{p})$, while ErrorLow $_{2}$ is also bounded in terms of SM(p), see (3.28) and (3.30).

Next, we turn to the "high" layers, for which we use a simple, rough lower bound. Step 5. A lower bound on the high layers. Intuitively, if $R$ is large enough compared to $\alpha$, the high layers $(|x|>R)$ should not play an important role due to the decaying Gaussian weight. We use a rough lower bound on their contributions:

Claim 3.8. We have

$$
\operatorname{High} \geq-\mathrm{C} \alpha\left(\sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{2} e^{-\frac{\pi \alpha}{2}|x|^{2}}\right) \times \operatorname{SM}(\mathbf{p}) .
$$

> [!proof]- Proof
> We return to the Taylor expansion used in (3.8), and to the expression (3.10) for $\nabla^{2} \mathrm{G}_{\alpha}$, we discard the positive contribution in $\nabla^{2} \mathrm{G}_{\alpha}(x+t u)(u, u)$ and write, for all $t \in[0,1]$ (cf. the proof of (3.20)):
>
> $$
> \nabla^{2} \mathrm{G}_{\alpha}(x+t u)(u, u) \geq-2 \pi \alpha|u|^{2} e^{-\pi \alpha|x|^{2}+4 \pi \alpha|x|\|\mathbf{p}\|} .
> $$
>
> We thus have, using (3.29) in the second inequality:
>
> $$
> \begin{aligned}
> \int_{\mathbb{R}^{2}}\left(\mathrm{G}_{\alpha}(x+u)-\mathrm{G}_{\alpha}(x)\right) \mathrm{dQ}_{x}(u) & \geq-\mathrm{C} \alpha\left(\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)\right) e^{-\pi \alpha|x|^{2}+4 \pi \alpha|x|\|\mathbf{p}\|} \\
> & \geq-\mathrm{C} \alpha|x|^{2} e^{-\pi \alpha|x|^{2}+4 \pi \alpha|x|\|\mathbf{p}\|} \times \mathrm{SM}(\mathbf{p})
> \end{aligned}
> $$
>
> We now use again the fact that $e^{-\pi \alpha|x|^{2}+4 \pi \alpha|x|\|\mathbf{p}\|} \leq e^{-\frac{\pi \alpha}{2}|x|^{2}}$. Summing over $|x|>R$ yields (3.31). $\square$



Step 6. Combining low and high layers In summary, we have obtained:

$$
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)=\text { Low }+ \text { High }, \quad \text { Low } \geq \text { MainLow }+ \text { ErrorLow }_{2},
$$

where MainLow, ErrorLow ${ }_{2}$ and High are all bounded in terms of SM(p), see (3.28), (3.30) and (3.31). In those last two bounds, there is a lattice sum over the "high layers" $|x|>R$ :

$$
\sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{4} e^{-\pi \alpha|x|^{2}} \text { in (3.30) , } \quad \sum_{x \in \mathrm{~A}_{2},|x|>R} \alpha|x|^{2} e^{-\frac{\pi \alpha}{2}|x|^{2}} \text { in (3.31) . }
$$

For simplicity, we bound combine them into a common bound:

$$
\sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{4} e^{-\pi \alpha|x|^{2}}+\sum_{x \in \mathrm{~A}_{2},|x|>R} \alpha|x|^{2} e^{-\frac{\pi \alpha}{2}|x|^{2}} \leq \mathrm{C} \sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{4} e^{-\frac{\pi \alpha}{2}|x|^{2}} .
$$

(recall that $\alpha \leq \alpha_{\dagger}$, and that $|x|^{2} \leq \mathrm{C}|x|^{4}$ because even if $R=0$, we have $|x| \geq r_{\star}$ ). We then get:

$$
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq \mathrm{c}\left(e^{-\frac{\pi}{\alpha} r_{\star}^{2}}-\mathrm{C}_{1}\|\mathbf{p}\| \sum_{x \in \mathrm{~A}_{2},|x| \leq R}|x|^{2}-\mathrm{C}_{1} \sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{4} e^{-\frac{\pi \alpha}{2}|x|^{2}}\right) \times \mathrm{SM}(\mathbf{p}),
$$

for some constant $\mathrm{C}_{1}$ independent on $\alpha \in\left(0, \alpha_{\dagger}\right)$. The positive term in the parenthesis comes from MainLow, see (3.28), and the two negative ones from the lower bounds on ErrorLow ${ }_{2}$ and High.

Step 7. Choosing $R$. We now take $R$ of the form $\frac{M}{\alpha}$, with $M$ "large". By comparing the lattice sum to a Gaussian integral, we see that there exists $\mathrm{C}_{0}>0$ such that, for all $\alpha \leq \alpha_{\dagger}$ and all $R \geq \frac{\mathrm{C}_{0}}{\alpha}$ :

$$
\sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{4} e^{-\frac{\pi \alpha}{2}|x|^{2}} \leq \mathrm{C} R^{4} e^{-\frac{\pi \alpha}{2} R^{2}} .
$$

We thus see that, uniformly for $M \geq \mathrm{C}_{0}$ and for $\alpha \in\left(0, \alpha_{\dagger}\right)$ :

$$
\sum_{x \in \mathrm{~A}_{2},|x|>\frac{M}{\alpha}}|x|^{4} e^{-\frac{\pi \alpha}{2}|x|^{2}} \leq \mathrm{C} \alpha^{-4} M^{4} e^{-\frac{\pi M^{2}}{2 \alpha}} \leq \mathrm{C}^{\prime} M^{4} e^{-\frac{\pi M^{2}}{4 \alpha}} .
$$

Choosing $M$ large enough, we can then ensure, for all $\alpha \leq \alpha_{\dagger}$ :

$$
\mathrm{C}_{1} \sum_{x \in \mathrm{~A}_{2},|x|>\frac{M}{\alpha}}|x|^{4} e^{-\frac{\pi \alpha}{2}|x|^{2}} \leq \mathrm{C}_{1} \mathrm{C}^{\prime} M^{4} e^{-\frac{\pi M^{2}}{4 \alpha}} \leq \frac{1}{4} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
$$

Moreover, we our choice $R=\frac{M}{\alpha}$, we have the upper bound:

$$
\|\mathbf{p}\| \sum_{x \in \mathrm{~A}_{2},|x| \leq \frac{M}{\alpha}}|x|^{2} \leq \mathrm{C}^{\prime \prime}\|\mathbf{p}\| M^{4} \alpha^{-4} .
$$

Our condition $\|\mathbf{p}\| \leq \mathrm{c} e^{-\frac{2 \pi}{\alpha} r_{\star}^{2}}$ with c small enough ensures that, for $\alpha \in\left(0, \alpha_{\dagger}\right)$ :

$$
\mathbf{C}_{1}\|\mathbf{p}\| \sum_{x \in \mathbf{A}_{2},|x| \leq R}|x|^{2} \leq \mathrm{cC}_{1} \mathrm{C}^{\prime \prime} M^{4} \alpha^{-4} e^{-\frac{2 \pi}{\alpha} r_{\star}^{2}} \leq \frac{1}{4} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
$$

Inserting the controls (3.33) and (3.34) into (3.32), we obtain (3.5) We conclude the proof of Lemma 3.3 by proving (3.6). We now only assume that $\|\mathbf{p}\|$ satisfies (1.3). Step 8. Proof of (3.6) We choose $R=0$, so there are only "high" layers, and we use (3.31), which gives:

$$
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq-\mathrm{C} \alpha\left(\sum_{x \in \mathrm{~A}_{2}}|x|^{2} e^{-\frac{\pi \alpha}{2}|x|^{2}}\right) \times \mathrm{SM}(\mathbf{p}) .
$$

For $\alpha \in\left(0, \alpha_{\dagger}\right)$, the sum is bounded by $\mathrm{C} \alpha^{-2}$ (this can be seen e.g. by applying Poisson’s summation formula, or by comparing to a Gaussian integral), which yields (3.6).

### 3.3. Local optimality for c.m.s.d. functions: proof of Theorem 2

Let $f$ be a c.m.s.d function and let $\mathrm{W}_{f}$ be the associated measure on $[0,+\infty)$, such that

$$
f=\int_{0}^{+\infty} \Phi_{\alpha} \mathrm{dW}_{f}(\alpha)
$$

In this section, we find conditions on $\mathrm{W}_{f}$ ensuring the existence of $\varepsilon>0$ such that for all periodic perturbations p:

$$
\text { If }\|\mathbf{p}\| \leq \varepsilon \text { then } \mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right) \geq \mathrm{E}_{f}\left(\mathrm{~A}_{2}\right) .
$$

Moreover, we observe that the choice of $\varepsilon$ can be done uniformly on certain families of functions $f$, as stated in Theorem 2. The starting point is to write:

$$
\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)-\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right)=\int_{0}^{+\infty}\left(\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)\right) \mathrm{dW}_{f}(\alpha),
$$

which should be quickly justified: if $f$ is a c.m.s.d function such that $x \mapsto f(|x|)$ is integrable at infinity (otherwise $\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right)$ and $\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)$ are infinite, see Remark 1.1) then the lim inf’s defining $\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right), \mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)$ in (1.1) are limits, and we simply write:

$$
\begin{aligned}
\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)=\lim _{r \rightarrow \infty} \frac{1}{\left|\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \mathrm{B}_{r}\right|} & \sum_{x, y \in\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \mathrm{B}_{r}, x \neq y} \int_{0}^{+\infty} \Phi_{\alpha}(|x-y|) \mathrm{dW}_{f}(\alpha) \\
& =\int_{0}^{+\infty}\left(\lim _{r \rightarrow \infty} \frac{1}{\left|\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \mathrm{B}_{r}\right|} \sum_{x, y \in\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \mathrm{B}_{r}, x \neq y} \Phi_{\alpha}(|x-y|)\right) \mathrm{dW}_{f}(\alpha) .
\end{aligned}
$$

## Step 1. Selecting $\varepsilon$ for the large $\alpha$ ’s

Let $\alpha_{\dagger}$ be the threshold given by Lemma 3.2. We first focus on the contributions coming from $\alpha \geq \alpha_{\dagger}$. Claim 3.9 (Large $\alpha$ ’s). Let $\alpha_{1} \geq \alpha_{\dagger}$ to be chosen later, and assume that $\|\mathbf{p}\| \leq \frac{1}{\alpha_{1}}$. We have:

$$
\begin{aligned}
\int_{\alpha_{\dagger}}^{+\infty}\left(\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)\right) \mathrm{dW}_{f} & (\alpha) \\
& \geq\left(\mathrm{c} \int_{\alpha_{\dagger}}^{+\infty} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)-\mathrm{C} \int_{\alpha_{1}}^{+\infty} e^{-\frac{\pi \alpha}{2} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)\right) \mathrm{FS}(\mathbf{p})
\end{aligned}
$$

> [!proof]- Proof
> We split the integral into two parts:
>
> - -  For $\alpha$ between $\alpha_{\dagger}$ and $\alpha_{1}$, since we assume that $\|\mathbf{p}\| \leq \frac{1}{\alpha_{1}} \leq \frac{1}{\alpha}$ we can use our quantitative local minimality statement (3.3) and integrate it over $\alpha$, which yields:
>
>   
>
> $$
> \int_{\alpha_{\dagger}}^{\alpha_{1}}\left(\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)\right) \mathrm{dW}_{f}(\alpha) \geq \mathrm{c} \int_{\alpha_{\dagger}}^{\alpha_{1}} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha) \times \mathrm{FS}(\mathbf{p}) .
> $$
>
> - -  If $\alpha \geq \alpha_{1}$, we use instead the rough lower bound (3.4), which gives:
>
>   
>
> $$
> \int_{\alpha_{1}}^{+\infty}\left(\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)\right) \mathrm{dW}_{f}(\alpha) \geq-\mathrm{C} \int_{\alpha_{1}}^{+\infty} e^{-\frac{\pi \alpha}{2} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha) \times \mathrm{FS}(\mathbf{p}) .
> $$
>
> We also write, for simplicity:
>
> $$
> \begin{aligned}
> \int_{\alpha_{\dagger}}^{\alpha_{1}} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)=\int_{\alpha_{\dagger}}^{+\infty} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)-\int_{\alpha_{1}}^{+\infty} & e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha) \\
> & \geq \int_{\alpha_{\dagger}}^{+\infty} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)-\int_{\alpha_{1}}^{+\infty} e^{-\frac{\pi \alpha}{2} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha) .
> \end{aligned}
> $$
>
> We obtain (3.35). $\square$



Next, we focus on the contributions to $\mathrm{E}_{f}$ coming from $\alpha \leq \alpha_{\dagger}$.

## Step 2. Selecting $\varepsilon$ for the small $\alpha$ ’s

Claim 3.10. Let $0<\alpha_{0} \leq \alpha_{\dagger}$ to be chosen later, and assume that $\|\mathbf{p}\| \leq \mathrm{c}_{1} e^{-\frac{2 \pi}{\alpha_{0}} r_{\star}^{2}}$ with $\mathrm{c}_{1}$ the constant appearing in Lemma 3.3. We have:

$$
\int_{0}^{\alpha_{\dagger}}\left(\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)\right) \mathrm{dW}_{f}(\alpha) \geq\left(\mathrm{c}_{1} \int_{0}^{\alpha_{\dagger}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)-\mathrm{C} \int_{0}^{\alpha_{0}} e^{-\frac{\pi}{2 \alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)\right) \times \mathrm{SM}(\mathbf{p}) .
$$

> [!proof]- Proof
> We split again the integral into two parts:
>
> - -  If $\alpha$ is between $\alpha_{0}$ and $\alpha_{\dagger}$, since we assume that $\|\mathbf{p}\| \leq \mathrm{c}_{1} e^{-\frac{2 \pi}{\alpha_{0}} r_{\star}^{2}} \leq \mathrm{c}_{1} e^{-\frac{2 \pi}{\alpha} r_{\star}^{2}}$, we can use our quantitative local minimality bound (3.5), which yields:
>
>   
>
> $$
> \int_{\alpha_{0}}^{\alpha_{\dagger}}\left(\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)\right) \mathrm{dW}_{f}(\alpha) \geq \mathrm{c}_{1} \int_{\alpha_{0}}^{\alpha_{\dagger}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha) \times \mathrm{FS}(\mathbf{p}) .
> $$
>
> - -  If $\alpha$ is smaller than $\alpha_{0}$, we use instead the rough lower bound (3.6), which gives:
>
>   
>
> $$
> \int_{0}^{\alpha_{0}}\left(\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)\right) \mathrm{dW}_{f}(\alpha) \geq-\mathrm{C} \int_{0}^{\alpha_{0}} \alpha^{-1} \mathrm{dW}_{f}(\alpha) \times \mathrm{FS}(\mathbf{p}) .
> $$
>
> Again, for simplicity, we write:
>
> $$
> \begin{aligned}
> \int_{\alpha_{0}}^{\alpha_{\dagger}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f} & (\alpha)=\int_{0}^{\alpha_{\dagger}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)-\int_{0}^{\alpha_{0}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha) \\
> & \geq \int_{0}^{\alpha_{\dagger}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)-\int_{0}^{\alpha_{0}} e^{-\frac{\pi}{2 \alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha) \geq \int_{0}^{\alpha_{\dagger}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)-\int_{0}^{\alpha_{0}} \alpha^{-1} \mathrm{dW}_{f}(\alpha),
> \end{aligned}
> $$
>
> and we obtain (3.36). $\square$



## Step 3. Conclusion

In summary, for all $\alpha_{0} \leq \alpha_{\dagger} \leq \alpha_{1}$, assuming that

$$
\|\mathbf{p}\| \leq \min \left(\frac{1}{\alpha_{1}}, \mathrm{c}_{1} e^{-\frac{2 \pi}{\alpha_{0}} r_{\star}^{2}}\right),
$$

we obtain the following lower bound on $\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)-\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right)$ (recall that SM(p) controls FS(p) by (2.15)):

$$
\begin{aligned}
\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)-\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right) \geq\left(\mathrm { c } \left(\int_{\alpha_{\dagger}}^{+\infty}\right.\right. & \left.e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)+\int_{0}^{\alpha_{\dagger}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)\right) \\
& \left.-\mathrm{c}\left(\int_{\alpha_{1}}^{+\infty} e^{-\frac{\pi \alpha}{2} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)+\int_{0}^{\alpha_{0}} \alpha^{-1} \mathrm{dW}_{f}(\alpha)\right)\right) \times \mathrm{FS}(\mathbf{p}) .
\end{aligned}
$$

We make two observations:

- 1.  By definition, for all $r>0$, the integral $\int_{0}^{+\infty} e^{-\pi \alpha r^{2}} \mathrm{dW}_{f}(\alpha)=f(r)$ is finite, so in particular $\alpha \mapsto e^{-\frac{\pi \alpha}{2} r_{\star}^{2}}$ is $\mathrm{W}_{f}$-integrable at infinity.

- 2.  The condition $\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right)<+\infty$ is equivalent to $r \mapsto r f(r)$ being integrable at infinity, see Remark 1.1. A direct computation shows that:

  

$$
\int_{1}^{+\infty} r f(r) \mathrm{d} r=\int_{0}^{+\infty} \int_{1}^{+\infty} r e^{-\pi \alpha r^{2}} \mathrm{~d} r \mathrm{dW}_{f}(\alpha)=\int_{0}^{+\infty} \alpha^{-1} \int_{\sqrt{\alpha}}^{+\infty} e^{-\pi u^{2}} \mathrm{~d} u \mathrm{dW}_{f}(\alpha),
$$

  and thus this finiteness condition implies that $\alpha \mapsto \alpha^{-1}$ must be $\mathrm{W}_{f}$-integrable near 0.

As a consequence, by choosing $\alpha_{1}$ large enough and $\alpha_{0}$ small enough (depending on $f$ ), we can ensure that the parenthesis in (3.38) is positive. Taking $\varepsilon$ as the right-hand side of (3.37), and imposing $\|\mathbf{p}\| \leq \varepsilon$, we deduce that $\mathrm{A}_{2}$ is locally optimal for $\mathrm{E}_{f}$. This proves the first statement in Theorem 2.

Moreover, we see that $\alpha_{0}, \alpha_{1}$ can be chosen uniformly over families $\mathcal{F}$ of c.m.s.d functions $f$ such that:

$$
\lim _{\alpha_{0} \rightarrow 0, \alpha_{1} \rightarrow \infty} \frac{\int_{\alpha_{1}}^{+\infty} e^{-\frac{\pi \alpha}{2} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)+\int_{0}^{\alpha_{0}} \alpha^{-1} \mathrm{dW}_{f}(\alpha)}{\int_{\alpha_{\dagger}}^{+\infty} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)+\int_{0}^{\alpha_{\dagger}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)}=0 \text { uniformly for } f \in \mathcal{F} \text {. }
$$

Here $\alpha_{\dagger} \geq 1$ is the threshold from Lemma 3.2, for which we never searched an explicit value. For simplicity, we replace it by 1 in the integral bounds, which is valid because:

$$
\int_{1}^{+\infty} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)+\int_{0}^{1} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha) \leq \mathrm{C}\left(\int_{\alpha_{\dagger}}^{+\infty} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)+\int_{0}^{\alpha_{\dagger}} \alpha^{-1} \mathrm{dW}_{f}(\alpha)\right),
$$

indeed, $e^{-\pi \alpha r_{\star}^{2}}, e^{-\frac{\pi}{\alpha} r_{\star}^{2}}$ are comparable for $\alpha \in\left[1, \alpha_{\dagger}\right]$. This concludes the proof of Theorem 2.

## A. Reduction to periodic perturbations: proof of Lemma 2.1

Let $f$ be a c.m.s.d function - in particular, $f$ is smooth and decreasing. Without loss of generality, we can assume that $x \mapsto f(|x|)$ (or equivalently $r \mapsto r f(r)$ ) is integrable at $\infty$, otherwise both $\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right)$ and $\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)$ are infinite and there is nothing to prove.

For $N \geq 1$, let $\mathrm{L}_{N}$ be the sub-lattice of $\mathrm{A}_{2}$ generated by the vectors $2 N \sigma$ and $2 N \tau$, and let $\Lambda_{N}$ be a fundamental domain (here a parallelogram) for $\mathrm{L}_{N}$ given by $\Lambda_{N}:=\left\{s N \sigma+t N \tau,(s, t) \in[-1,1]^{2}\right\}$.

The sequence of shapes $\left(\Lambda_{N}\right)_{N \geq 1}$ converges to $\mathbb{R}^{2}$ in the sense of Van Hove, see \[FV17, Sec. 3.2.1\]. It is folklore that the following limit exists (see e.g. \[BL15, Sec. 2.4\]):

$$
\lim _{r \rightarrow \infty} \frac{1}{\left|\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \mathrm{B}_{r}\right|} \sum_{x, y \in\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \mathrm{B}_{r}, x \neq y} f(|x-y|),
$$

cf. (1.1), and coincides with the same limit taken along the sequence $\left(\Lambda_{N}\right)_{N \geq 1}$, thus we have:

$$
\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)=\lim _{N \rightarrow \infty} \frac{1}{\left|\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \Lambda_{N}\right|} \sum_{x, y \in\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \Lambda_{N}, x \neq y} f(|x-y|) .
$$

In particular, we can take $N$ large enough such that:

$$
\frac{1}{\left|\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \Lambda_{N}\right|} \sum_{x, y \in\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \Lambda_{N}, x \neq y} f(|x-y|) \leq \mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)+\delta .
$$

We restrict $\mathbf{p}$ to the parallelogram $\Lambda_{N}$, and define $\mathbf{p}_{\text {per }}$ as the $\mathrm{L}_{N}$-periodic extension of $\mathbf{p}$ to $\mathrm{A}_{2}$. Of course, we have $\left\|\mathbf{p}_{\text {per }}\right\| \leq\|\mathbf{p}\|$. It remains to prove that $\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}_{\text {per }}\right)$ is not much larger than $\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)$.

Consider the sub-sequence of shapes $\left(\Lambda_{k N}\right)_{k \geq 1}$. For the same reason as above, we have:

$$
\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}_{\text {per }}\right)=\lim _{k \rightarrow \infty} \frac{1}{\left|\left(\mathrm{~A}_{2}+\mathbf{p}_{\text {per }}\right) \cap \Lambda_{k N}\right|} \sum_{x, y \in\left(\mathrm{~A}_{2}+\mathbf{p}_{\text {per }}\right) \cap \Lambda_{k N}, x \neq y} f(|x-y|) .
$$

Notice that $\Lambda_{k N}$ is the disjoint union of $k^{2}$ disjoint copies of $\Lambda_{N}$. Since $\mathbf{p}_{\text {per }}$ is periodic by construction, and coincides with $\mathbf{p}$ on $\Lambda_{N}$, we have:

$$
\left|\left(\mathrm{A}_{2}+\mathbf{p}_{\text {per }}\right) \cap \Lambda_{k N}\right|=k^{2}\left|\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \Lambda_{N}\right| .
$$

Moreover, the energy within $\Lambda_{k N}$ is given by $k^{2}$ times the energy within $\Lambda_{N}$, plus the interactions between each copy of $\Lambda_{N}$ and the rest of the configuration. Since $f$ is decreasing and $x \mapsto f(|x|)$ is integrable at infinity, we have, for $x \in \Lambda_{N}$

$$
\sum_{y \in\left(\mathbf{A}_{2}+\mathbf{p}_{\text {per }}\right) \backslash \Lambda_{N}}|f(x-y)|=o_{\operatorname{dist}\left(x, \partial \Lambda_{N}\right) \rightarrow \infty}(1),
$$

and thus we can bound the interaction between each copy and the rest of the configuration by:

$$
\sum_{x \in\left(\mathrm{~A}_{2}+\mathbf{p}_{\mathrm{per}}\right) \cap \Lambda_{N}, y \in\left(\mathrm{~A}_{2}+\mathbf{p}_{\mathrm{per}}\right) \backslash \Lambda_{N}}|f(|x-y|)|=o\left(\left|\Lambda_{N}\right|\right),
$$

using the fact that boundary contributions are negligible with respect to the volume. In particular, choosing $N$ large enough, we have:

$$
\frac{1}{\left|\Lambda_{N}\right|} \sum_{x \in\left(\mathrm{~A}_{2}+\mathbf{p}_{\text {per }}\right) \cap \Lambda_{N}, y \in\left(\mathrm{~A}_{2}+\mathbf{p}_{\text {per }}\right) \backslash \Lambda_{N}}|f(x-y)| \leq \delta,
$$

which in particular implies for all $k \geq 1$ :

$$
\sum_{x, y \in\left(\mathrm{~A}_{2}+\mathbf{p}_{\text {per }}\right) \cap \Lambda_{k N}, x \neq y} f(|x-y|) \leq k^{2} \times \sum_{x, y \in\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \Lambda_{N}, x \neq y} f(|x-y|)+k^{2} \delta .
$$

Dividing by $\left|\left(\mathrm{A}_{2}+\mathbf{p}_{\text {per }}\right) \cap \Lambda_{k N}\right|=k^{2}\left|\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \Lambda_{N}\right|$, inserting (A.1), and sending $k \rightarrow \infty$ (see (A.2)) yields the result.

## B. Proof of the "geometric" Lemma 2.10

Without loss of generality, we assume that $S$ has sidelength $r=1$. For $k, v$ fixed, we want to prove:

$$
\sum_{s \in S} w_{s}(k)|s \cdot v|^{2} \geq \frac{1}{4}\left(\sum_{s \in S} w_{s}(k)\right)|v|^{2}, \quad \text { with } w_{s}(k):=2(1-\cos (2 \pi k \cdot s)) .
$$

This can be rewritten in "linear algebraic" terms as:

$$
\mathrm{M} v \cdot v \geq \frac{1}{4}|v|^{2}, \quad \text { where } \mathrm{M}:=\frac{1}{\sum_{s \in S} w_{s}(u)} \sum_{s \in S} w_{s}(k) s s^{T} .
$$

The matrix M is positive symmetric as a mixture of orthogonal projections. We can write it down explicitly using the fact that the vertices of $S$ are given by:

$$
s_{1}:=(1,0), \quad s_{2}:=\left(\frac{1}{2}, \frac{\sqrt{3}}{2}\right), \quad s_{3}=s_{2}-s_{1}=\left(-\frac{1}{2}, \frac{\sqrt{3}}{2}\right),
$$

together with their opposites, which yield the same contributions. We obtain:

$$
\mathrm{M}=\frac{1}{w_{1}+w_{2}+w_{3}}\left(\begin{array}{ll}
w_{1}+\frac{w_{2}+w_{3}}{4} & \frac{\sqrt{3}}{4}\left(w_{2}-w_{3}\right) \\
\frac{\sqrt{3}}{4}\left(w_{2}-w_{3}\right) & \frac{3}{4}\left(w_{2}+w_{3}\right)
\end{array}\right)
$$

where we write $w_{1}, w_{2}, w_{3}$ instead of $w_{s_{1}}(k), w_{s_{2}}(k), w_{s_{3}}(k)$. Clearly, trM = 1, and det M is given by

$$
\operatorname{det} \mathrm{M}=\frac{3}{4} \frac{w_{1} w_{2}+w_{2} w_{3}+w_{1} w_{3}}{\left(w_{1}+w_{2}+w_{3}\right)^{2}} .
$$

An elementary computation shows that the smallest eigenvalue $\lambda_{\text {min }}$ of M is then equal to

$$
\lambda_{\min }=\frac{1-\sqrt{1-4 \operatorname{det} \mathrm{M}}}{2} .
$$

Proving that $\lambda_{\text {min }} \geq \frac{1}{4}$ will imply (B.1). By our expression (B.2) for $\operatorname{det} \mathrm{M}$, this is equivalent to having:

$$
\frac{w_{1} w_{2}+w_{2} w_{3}+w_{1} w_{3}}{\left(w_{1}+w_{2}+w_{3}\right)^{2}} \geq \frac{1}{4} .
$$

Such an inequality is of course false if $w_{1}, w_{2}, w_{3}$ are arbitrary positive numbers, because one of them could be much larger than the other two, making the ratio very small. We now claim that since $s_{3}=s_{2}-s_{1}$, there cannot be one term among $w_{1}, w_{2}, w_{3}$ which is much larger than the other two.

Claim B.1. We have:

$$
w_{1} w_{2}+w_{2} w_{3}+w_{1} w_{3} \geq \frac{1}{4}\left(w_{1}+w_{2}+w_{3}\right)^{2} .
$$

> [!proof]- Proof
> For $j \in\{1,2,3\}$ let $\theta_{j}:=2 \pi s_{j} \cdot k$ and let $c_{j}:=\cos \theta_{j}$. We have by definition:
>
> $$
> w_{j}=2\left(1-c_{j}\right)=4 \sin ^{2}\left(\frac{\theta_{j}}{2}\right) .
> $$
>
> The inequality (B.3) can then be re-written, after some algebra, as:
>
> $$
> 4\left(c_{1} c_{2}+c_{2} c_{3}+c_{3} c_{1}\right)-\left(c_{1}+c_{2}+c_{3}\right)^{2}-2\left(c_{1}+c_{2}+c_{3}\right)+3 \geq 0 .
> $$
>
> Introduce the auxiliary variable $t:=\sin \left(\theta_{1}\right) \sin \left(\theta_{2}\right)$. Since $s_{3}=s_{2}-s_{1}$ as vectors, we have:
>
> $$
> c_{3}=\cos \left(\theta_{3}\right)=\cos \left(2 \pi s_{3} \cdot k\right)=\cos \left(2 \pi\left(s_{2}-s_{1}\right) \cdot k\right)=\cos \left(\theta_{2}-\theta_{1}\right)=c_{1} c_{2}+\sin \left(\theta_{1}\right) \sin \left(\theta_{2}\right)=c_{1} c_{2}+t .
> $$
>
> Injecting this, and noticing that $t^{2}=\left(1-c_{1}^{2}\right)\left(1-c_{2}^{2}\right)$, we can re-write the left-hand side of (B.4) as:
>
> $$
> \begin{aligned}
> 4\left(c_{1} c_{2}+c_{2} c_{3}+c_{3} c_{1}\right)-\left(c_{1}+c_{2}+c_{3}\right)^{2}-2\left(c_{1}+c_{2}\right. & \left.+c_{3}\right)+3 \\
> & =4\left(1-c_{1}\right)\left(1-c_{2}\right)-\left(t+\left(1-c_{1}\right)\left(1-c_{2}\right)\right)^{2}
> \end{aligned}
> $$
>
> Finally, some elementary trigonometry yields:
>
> $$
> \left(1-c_{1}\right)\left(1-c_{2}\right)=4 \sin ^{2}\left(\frac{\theta_{1}}{2}\right) \sin ^{2}\left(\frac{\theta_{2}}{2}\right), \quad t+\left(1-c_{1}\right)\left(1-c_{2}\right)=4 \sin \left(\frac{\theta_{1}}{2}\right) \sin \left(\frac{\theta_{2}}{2}\right) \cos \left(\frac{\theta_{1}-\theta_{2}}{2}\right) .
> $$
>
> The inequality (B.4) expresses that the right-hand side of (B.5) is non-negative, and is thus equivalent to:
>
> $$
> 16 \sin ^{2}\left(\frac{\theta_{1}}{2}\right) \sin ^{2}\left(\frac{\theta_{2}}{2}\right)-16 \sin ^{2}\left(\frac{\theta_{1}}{2}\right) \sin ^{2}\left(\frac{\theta_{2}}{2}\right) \cos ^{2}\left(\frac{\theta_{1}-\theta_{2}}{2}\right) \geq 0,
> $$
>
> which is true, and concludes the proof of the claim. $\square$



Now, the inequality (B.3) being satisfied, we get (B.1), which yields the result.

## C. Proof of Proposition 2.12

Recall that $v$ is a fixed unit vector and that $\Psi_{\alpha, v}$ is defined on the fundamental domain $\mathcal{H}$ of $\mathrm{A}_{2}$ by:

$$
\Psi_{\alpha, v}: u \mapsto \sum_{x \in \mathrm{~A}_{2}}|(x+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|x+u|^{2}} .
$$

We want to show that $\Psi_{\alpha}$ is minimal at 0 , with a lower bound of the form $\Psi_{\alpha, v}(u)-\Psi_{\alpha, v}(0) \geq \mathrm{c} e^{-\frac{\pi}{\alpha} r_{\star}^{2}}|u|^{2}$.

![Figure 1](<https://cdn.mathpix.com/cropped/160d7437-9055-405e-aec6-db8456b73df4-23.jpg?height=256&width=295&top_left_y=1418&top_left_x=886>)

Figure 2: A close-up of the fundamental hexagon $\mathcal{H}$, surrounded by the first "shell" of the lattice.

We will use the following numerical constants:

$$
r_{\star}=\sqrt{\frac{2}{\sqrt{3}}} \approx 1.0746, \quad \bar{\alpha}:=0.552 .
$$

We distinguish between two ranges for $\alpha$ : "large" (between $\bar{\alpha}$ and $\alpha_{\dagger}$ ) and "small" (between 0 and $\bar{\alpha}$ ).

## C.1. First case: $\alpha$ large.

Lemma C.1. Let $\alpha_{\dagger}$ be fixed. There exists $\mathrm{c}>0$ such that for all $\alpha \in\left(\bar{\alpha}, \alpha_{\dagger}\right)$, for all unit vector $v$, and all $u$ in $\mathcal{H}$, we have:

$$
\Psi_{\alpha, v}(u)-\Psi_{\alpha, v}(0) \geq c e^{-\frac{\pi}{\alpha} r_{\star}^{2}}|u|^{2} .
$$

Proof. Assume that $\alpha \in\left(\bar{\alpha}, \alpha_{\dagger}\right)$ and fix a unit vector $v$.

Step 1. Moving to Fourier side. Taking the Fourier transform of $x \mapsto|(x+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|x+u|^{2}}$ in $\mathbb{R}^{2}$, for $u \in \mathbb{R}^{2}$ fixed and $|v|=1$ yields:

$$
k \mapsto \frac{\alpha^{2}}{2 \pi}\left(1-2 \pi \alpha|k \cdot v|^{2}\right) e^{-\pi \alpha|k|^{2}} e^{2 i \pi u \cdot k},
$$

and thus, applying Poisson’s summation formula, for all $u \in \mathcal{H}$ we have the identity:

$$
\Psi_{\alpha}(u)=\frac{\alpha^{2}}{2 \pi}\left(1+\sum_{k \in \widehat{\mathrm{~A}}_{2}, k \neq 0}\left(1-2 \pi \alpha|k \cdot v|^{2}\right) e^{-\pi \alpha|k|^{2}} \cos (2 \pi u \cdot k)\right),
$$

and thus in particular, we can write the difference $\Psi_{\alpha}(u)-\Psi_{\alpha}(0)$ as:

$$
\Psi_{\alpha}(u)-\Psi_{\alpha}(0)=\frac{\alpha^{2}}{2 \pi} \sum_{k \in \widehat{\mathrm{~A}}_{2}, k \neq 0}\left(2 \pi \alpha|k \cdot v|^{2}-1\right) e^{-\pi \alpha|k|^{2}}(1-\cos (2 \pi u \cdot k)) .
$$

Step 2. Using the periodic 2-design property. Fix a shell $S$ of radius $r>0$ within $\widehat{\mathrm{A}}_{2}$ and write:

$$
\sum_{s \in S}\left(2 \pi \alpha|s \cdot v|^{2}-1\right) e^{-\pi \alpha|s|^{2}}(1-\cos (2 \pi u \cdot s))=\left(\pi \alpha \sum_{s \in S} w_{s}(u)|s \cdot v|^{2}-\frac{1}{2} \sum_{s \in S} w_{s}(u)\right) e^{-\pi \alpha r^{2}},
$$

with non-negative weights $w_{s}(u)=2(1-\cos (2 \pi u \cdot s))$ as in (2.20). Applying Lemma 2.10 we get:

$$
\pi \alpha \sum_{s \in S} w_{s}(u)|s \cdot v|^{2}-\frac{1}{2} \sum_{s \in S} w_{s}(u) \geq\left(\frac{1}{4} \pi \alpha r^{2}-\frac{1}{2}\right) \sum_{s \in S} w_{s}(u)=\frac{1}{4} \pi r^{2}\left(\alpha-\frac{2}{\pi r^{2}}\right) \sum_{s \in S} w_{s}(u) .
$$

Since $r \geq r_{\star}$, since we assume $\alpha \geq \bar{\alpha}$, and since the following numerical inequality is true:

$$
\bar{\alpha}>\frac{2}{\pi r_{\star}^{2}}=\frac{\sqrt{3}}{\pi} \quad(0.552>0.55132 . .)
$$

the right-hand side of (C.5) is non-negative, thus so is (C.4). Step 3. Quadratic lower bound. All the shells have a positive contribution, we focus on the first one. Claim C.2. For all $u \in \mathcal{H}$, we have, $S^{\star}$ being the first shell of the lattice $\widehat{\mathrm{A}}_{2}$ :

$$
\sum_{s \in S^{\star}} w_{s}(u) \geq 48 r_{\star}^{2}|u|^{2} .
$$

> [!proof]- Proof
> By the choice of the fundamental cell $\mathcal{H}$, we have $|u \cdot s| \leq \frac{1}{2}$ for all $s \in S^{\star}$ and $u \in \mathcal{H}$. Using the lower bound $1-\cos x \geq \frac{2}{\pi^{2}} x^{2}$ valid for $|x| \leq \pi$, we get:
>
> $$
> w_{s}(u)=2(1-\cos (2 \pi u \cdot s)) \geq 16|u \cdot s|^{2} .
> $$
>
> Summing over the six vertices of $S^{\star}$ and using the 2-design property (2.16), we get (C.6). $\square$



Combining (C.4), (C.5) and (C.6) we obtain:

$$
\sum_{s \in S^{\star}}\left(2 \pi \alpha|s \cdot v|^{2}-1\right) e^{-\pi \alpha|s|^{2}}(1-\cos (2 \pi u \cdot s)) \geq 12 \pi r_{\star}^{4}\left(\alpha-\frac{2}{\pi r_{\star}^{2}}\right)|u|^{2} .
$$

Returning to (C.3) and keeping only the first shell as a lower bound, we thus get:

$$
\Psi_{\alpha, v}(u)-\Psi_{\alpha, v}(0) \geq 6 \alpha^{2} r_{\star}^{4}\left(\alpha-\frac{2}{\pi r_{\star}^{2}}\right) e^{-\pi \alpha r_{\star}^{2}}|u|^{2} .
$$

For $\alpha \geq \bar{\alpha}>\frac{2}{\pi r_{\star}^{2}}$, we can write, for some small universal constant c

$$
6 r_{\star}^{4}\left(\alpha-\frac{2}{\pi r_{\star}^{2}}\right) \geq \mathrm{c} \alpha .
$$

We have thus obtained

$$
\Psi_{\alpha, v}(u)-\Psi_{\alpha, v}(0) \geq \mathrm{c} \alpha^{3} e^{-\pi \alpha r_{\star}^{2}}|u|^{2} .
$$

It is more convenient for us to re-write this as in (C.2). This is valid because, for $\alpha$ between $\bar{\alpha}$ and $\alpha_{\dagger}$ :

$$
\alpha^{3} e^{-\pi \alpha r_{\star}^{2}} \geq c e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
$$

$\square$

## C.2. Second case: $\alpha$ small.

Returning to the original expression (C.1) for $\Psi_{\alpha, v}$, we write for $u \in \mathcal{H}$ :

$$
\Psi_{\alpha, v}(u)=|u \cdot v|^{2} e^{-\frac{\pi}{\alpha}|u|^{2}}+\sum_{x \in \mathrm{~A}_{2} \backslash\{0\}}|(x+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|x+u|^{2}}, \quad \Psi_{\alpha, v}(0)=\sum_{x \in \mathrm{~A}_{2} \backslash\{0\}}|x \cdot v|^{2} e^{-\frac{\pi}{\alpha}|x|^{2}} .
$$

Until the end of the proof, we assume that $\alpha$ is "small" in the sense:

$$
\alpha \leq \bar{\alpha}:=0.552
$$

and our goal is to prove, for some constant $\mathrm{c}>0$ independent of $\alpha, u$ :

$$
\Psi_{\alpha, v}(u)-\Psi_{\alpha, v}(0) \geq c e^{-\frac{\pi}{\alpha} r_{\star}^{2}}|u|^{2} .
$$

The proof uses only elementary tools but is a bit intricate. We treat the first shell (and the origin) and the higher shells separately, and then distinguish several regimes in each case.

## C.3. The first shell and the origin

Let $S^{\star}$ be the first shell of $\mathrm{A}_{2}$. We denote by $\Psi_{\alpha, v}^{\star}$ the contribution coming from $S^{\star} \cup\{0\}$ :

$$
\Psi_{\alpha, v}^{\star}: u \mapsto|u \cdot v|^{2} e^{-\frac{\pi}{\alpha}|u|^{2}}+\sum_{s \in S^{\star}}|(s+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|s+u|^{2}} .
$$

Using the 2 -design property (2.16), for every shell $S$ of radius $r$ we have

$$
\sum_{s \in S}|s \cdot v|^{2} e^{-\frac{\pi}{\alpha}|s|^{2}}=3 r^{2} e^{-\frac{\pi}{\alpha} r^{2}}
$$

so we are interested in finding a lower bound of the form:

$$
\Psi_{\alpha, v}^{\star}(u)-\Psi_{\alpha, v}^{\star}(0)=|u \cdot v|^{2} e^{-\frac{\pi}{\alpha}|u|^{2}}+\sum_{s \in S^{\star}}|(s+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|s+u|^{2}}-3 r_{\star}^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \geq \mathrm{c}|u|^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
$$

We will consider three cases:

- 1.  If $|u \cdot v|$ is "large", a direct computation suffices.

- 2.  If $|u \cdot v|$ is "small" and $|u|$ is "small", we use a Taylor expansion.

- 3.  If $|u \cdot v|$ is "small" and $|u|$ is "large", direct or perturbative computations fail. We identify a "good vertex" within the first shell and show that its contribution is always big enough for (C.7) to hold. This relies on a tedious identification of the "worst case scenario" among all possible parameters.

Some of the arguments below rely on purely numerical inequalities between certain explicit quantities. A Python notebook that checks those inequalities is available here.

## C.4. First situation: $|u \cdot v|$ is large.

This first part deals only with the contribution of the origin. We make a simple observation: Claim C. 3 (If $|u \cdot v|$ is "large".). There exists a constant $\mathrm{c}>0$ such that the following holds. Assume that $u, \alpha, v$ are such that:

$$
|u \cdot v| \geq \sqrt{3.01} r_{\star} e^{\frac{\pi}{2 \alpha}\left(|u|^{2}-r_{\star}^{2}\right)},
$$

then we have:

$$
\Psi_{\alpha, v}^{\star}(u)-\Psi_{\alpha, v}^{\star}(0) \geq \mathrm{c}|u|^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
$$

> [!proof]- Proof
> Discarding the contribution from the first shell and keeping only the one from 0 in (C.8), we get:
>
> $$
> \Psi_{\alpha, v}^{\star}(u)-\Psi_{\alpha, v}^{\star}(0) \geq|u \cdot v|^{2} e^{-\frac{\pi}{\alpha}|u|^{2}}-3 r_{\star}^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}}=\left(|u \cdot v|^{2} e^{\frac{\pi}{\alpha}\left(r_{\star}^{2}-|u|^{2}\right)}-3 r_{\star}^{2}\right) e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
> $$
>
> Our assumption (C.9) ensures that
>
> $$
> |u \cdot v|^{2} e^{\frac{\pi}{\alpha}\left(r_{\star}^{2}-|u|^{2}\right)} \geq 3.01 r_{\star}^{2},
> $$
>
> so in particular, for some small constant $\mathrm{c}>0$ we can guarantee that, as stated in (C.10):
>
> $$
> \Psi_{\alpha, v}^{\star}(u)-\Psi_{\alpha, v}^{\star}(0) \geq c r_{\star}^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \geq c|u|^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
> $$
>
> $\square$



In the sequel, when considering $\Psi_{\alpha, v}^{\star}$, we may thus assume that $|u \cdot v|$ is not "large" as in (C.9).

## C.5. Second situation: $|u \cdot v|$ is small and $|u|$ is small.

We now turn to the case where $|u|$ is small compared to $\alpha$, in the sense that $\frac{\pi}{\alpha}|u| \leq \mu_{\star}$, for a certain threshold $\mu_{\star}$.

Lemma C.4. There exists $\mathrm{c}>0$ such that the following holds. Assume that $u, v, \alpha$ are such that:

$$
\alpha \leq \bar{\alpha}, \quad|u \cdot v| \leq \sqrt{3.01} r_{\star} e^{\frac{\pi}{2 \alpha}}\left(|u|^{2}-r_{\star}^{2}\right), \quad \frac{\pi}{\alpha}|u| \leq \mu_{\star}=2.73 .
$$

Then we have:

$$
\Psi_{\alpha, v}^{\star}(u)-\Psi_{\alpha, v}^{\star}(0) \geq \mathrm{c}|u|^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
$$

Proof. We will prove that

$$
\sum_{s \in S^{\star}}|(s+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|s+u|^{2}}-3 r_{\star}^{2} \geq 0.01|u|^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}}
$$

which clearly implies (C.12). Expand the squares in the summands of (C.13) and write, for $s \in S^{\star}$ :

$$
((s+u) \cdot v)^{2} e^{-\frac{\pi}{\alpha}|s+u|^{2}}=\left((s \cdot v)^{2}+2(s \cdot v)(u \cdot v)+(u \cdot v)^{2}\right) e^{-\frac{2 \pi}{\alpha} s \cdot u} e^{-\frac{\pi}{\alpha}|u|^{2}-\frac{\pi}{\alpha} r_{\star}^{2}} .
$$

We focus first on the $s$-dependent part of the sum, namely:

$$
\text { Sum }:=\sum_{s \in S^{\star}}\left((s \cdot v)^{2}+2(s \cdot v)(u \cdot v)+(u \cdot v)^{2}\right) e^{-\frac{2 \pi}{\alpha} s \cdot u} \text {. }
$$

## Step 1. A Taylor expansion to third order.

Using the following elementary lower bound:

$$
e^{-\frac{2 \pi}{\alpha} s \cdot u} \geq \sum_{k=0}^{3} \frac{1}{k!}\left(-\frac{2 \pi}{\alpha} s \cdot u\right)^{k},
$$

we see that $\operatorname{Sum} \geq \mathrm{F}_{3}$, where $\mathrm{F}_{3}$ is the "third order Taylor Expansion" of Sum, namely

$$
\mathrm{F}_{3}:=\sum_{k=0}^{3} \frac{1}{k!} \sum_{s \in S^{\star}}\left((s \cdot v)^{2}+2(s \cdot v)(u \cdot v)+|u \cdot v|^{2}\right)\left(-\frac{2 \pi}{\alpha} s \cdot u\right)^{k} .
$$

By symmetry of $S^{\star}$ with respect to $s \mapsto-s$, the sums with an odd total power in $s$ vanish. Moreover, we can use the following identities due to the symmetries of a regular hexagon:

- -  By the 2-design property (2.16), we have:

  

$$
\sum_{s \in S^{\star}}(s \cdot v)^{2}=3 r_{\star}^{2}, \quad \sum_{s \in S^{\star}}(s \cdot u)^{2}=3 r_{\star}^{2}|u|^{2}, \quad \sum_{s \in S^{\star}}(s \cdot v)(s \cdot u)=3 r_{\star}^{2}(u \cdot v)
$$

- -  By the 4-design property stated in Remark 2.8, we have

  

$$
\sum_{s \in S^{\star}}(s \cdot v)^{2}(s \cdot u)^{2}=\frac{3}{4} r_{\star}^{4}|u|^{2}+\frac{3}{2} r_{\star}^{4}(u \cdot v)^{2}, \quad, \quad \sum_{s \in S^{\star}}(s \cdot v)(s \cdot u)^{3}=\frac{9}{4} r_{\star}^{4}(u \cdot v)|u|^{2}, \quad \sum_{s \in S^{\star}}(s \cdot u)^{4}=\frac{9}{4} r_{\star}^{4}|u|^{4} .
$$

In the sequel, we use

$$
\mathrm{K}:=\frac{\pi}{\alpha}
$$

Expanding the right-hand side of (C.16), and using the identities above, we get:

$$
\mathrm{F}_{3}=3 r_{\star}^{2}+\frac{3}{2} \mathrm{~K}^{2} r_{\star}^{4}|u|^{2}+(u \cdot v)^{2}\left(6+3 \mathrm{~K}^{2} r_{\star}^{4}\left(1-2 \mathrm{~K}|u|^{2}\right)+6 \mathrm{~K} r_{\star}^{2}\left(\mathrm{~K}|u|^{2}-2\right)\right) .
$$

The following term might give a negative contribution:

$$
\Gamma:=6+3 \mathrm{~K}^{2} r_{\star}^{4}\left(1-2 \mathrm{~K}|u|^{2}\right)+6 \mathrm{~K} r_{\star}^{2}\left(\mathrm{~K}|u|^{2}-2\right) .
$$

Step 2. Preliminaries Using the first and third constraints in (C.11) and our notation, we have:

$$
\mathrm{K} \geq \mathrm{K}_{0}:=\frac{\pi}{\bar{\alpha}} \approx 5.691, \quad|u| \leq \frac{\mu_{\star}}{\mathrm{K}} .
$$

Moreover, from the second condition in (C.11) we know that:

$$
(u \cdot v)^{2} \leq 3.01 r_{\star}^{2} e^{\mathrm{K}\left(|u|^{2}-r_{\star}^{2}\right)}
$$

Using the variable $y:=|u|^{2}$, we thus have:

$$
\mathrm{F}_{3} \geq 3 r_{\star}^{2}+\frac{3}{2} \mathrm{~K}^{2} r_{\star}^{4} y+A(\mathrm{~K}, y) \min (0, \Gamma(\mathrm{~K}, y)),
$$

where

$$
y \leq y_{\text {max }}(\mathrm{K}):=\frac{\mu_{\star}^{2}}{\mathrm{~K}^{2}}, \quad A(\mathrm{~K}, y):=3.01 r_{\star}^{2} e^{\mathrm{K}\left(y-r_{\star}^{2}\right)}, \quad \Gamma(\mathrm{K}, y):=\left(6+3 \mathrm{~K}^{2} r_{\star}^{4}(1-2 \mathrm{~K} y)+6 \mathrm{~K} r_{\star}^{2}(\mathrm{~K} y-2)\right) .
$$

Observe that:

- -  $\partial_{y} \Gamma$ is always negative, because $\mathrm{K} r_{\star}^{2} \geq \mathrm{K}_{0} r_{\star}^{2}>1$, and $\partial_{y y}^{2} \Gamma=0$.

- -  $\Gamma(\mathrm{K}, 0)=3\left(2+\mathrm{K}^{2} r_{\star}^{4}-4 \mathrm{~K} r_{\star}^{2}\right)$ is positive because $\mathrm{K} \geq \mathrm{K}_{0} \geq \frac{(2+\sqrt{2})}{r_{\star}^{2}}$, which is the largest root.

- -  $\partial_{y} A=\mathrm{K} A$ and $\partial_{y y}^{2} A=\mathrm{K}^{2} A$

Step 3. Concavity Consider the function

$$
\Phi(\mathrm{K}, y):=3 r_{\star}^{2}+\frac{3}{2} \mathrm{~K}^{2} r_{\star}^{4} y+A(\mathrm{~K}, y) \min (0, \Gamma(\mathrm{~K}, y))-3 r_{\star}^{2} e^{\mathrm{K} y}-0.01 y e^{\mathrm{K} y} .
$$

We want to prove that $\Phi \geq 0$ for all admissible values of K, $y$. Clearly, we have $\Phi(\mathrm{K}, 0)=0$ for all K. We claim that $\Phi$ is concave with respect to the second variable. Indeed:

- -  On $\{\Gamma \geq 0\}$, we have:

  

$$
\partial_{y y}^{2} \Phi=-3 r_{\star}^{2} \mathrm{~K}^{2} e^{\mathrm{K} y}-0.01\left(2 \mathrm{~K} e^{\mathrm{K} y}+\mathrm{K}^{2} y e^{\mathrm{K} y}\right) \leq 0 .
$$

- -  On $\{\Gamma \leq 0\}$, we have:

  

$$
\partial_{y y}^{2} \Phi=\partial_{y y}^{2} A \Gamma+2 \partial_{y} A \partial_{y} \Gamma-0.01\left(2 \mathrm{~K} e^{\mathrm{K} y}+\mathrm{K}^{2} e^{\mathrm{K} y}\right)=\mathrm{K} A\left(\mathrm{~K} \Gamma+2 \partial_{y} \Gamma\right)-0.01\left(2 \mathrm{~K} e^{\mathrm{K} y}+\mathrm{K}^{2} y e^{\mathrm{K} y}\right) .
$$

Here $\Gamma \leq 0$, and we know that $\partial_{y} \Gamma \leq 0$, so clearly $\partial_{y y}^{2} \Phi \leq 0$. Since $\Phi(\mathrm{K}, \cdot)$ is concave on $\left[0, y_{\text {max }}(\mathrm{K})\right]$, it is enough to prove that $\Phi\left(\mathrm{K}, y_{\text {max }}(\mathrm{K})\right) \geq 0$. Step 4. Study at $y=y_{\text {max }}$. Plugging $y=y_{\text {max }}=\frac{\mu_{x}^{2}}{\mathrm{~K}^{2}}$ into the expression of $\Phi$, we are left to show that:

$$
3 r_{\star}^{2}+\frac{3}{2} r_{\star}^{4} \mu_{\star}^{2}+3.01 r_{\star}^{2} e^{\frac{\mu_{\star}^{2}}{\mathrm{~K}}-\mathrm{K} r_{\star}^{2}} \min \left(0, \Gamma\left(\mathrm{~K}, y_{\max }\right)\right)-3 r_{\star}^{2} e^{\frac{\mu_{\star}^{2}}{\mathrm{~K}}}-0.01 \frac{\mu_{\star}^{2}}{\mathrm{~K}^{2}} e^{\frac{\mu_{\star}^{2}}{\mathrm{~K}}} \geq 0 .
$$

with $\Gamma\left(\mathrm{K}, y_{\text {max }}\right)$ given by:

$$
\Gamma\left(\mathrm{K}, y_{\text {max }}\right)=6+3 \mathrm{~K}^{2} r_{\star}^{4}-6 \mathrm{~K} \mu_{\star}^{2} r_{\star}^{4}+6 r_{\star}^{2} \mu_{\star}^{2}-12 \mathrm{~K} r_{\star}^{2} .
$$

Observe that:

- -  The quantity $e^{\frac{\mu_{*}^{2}}{\mathrm{~K}}-\mathrm{K} r_{*}^{2}}$ is decreasing on $\left[\mathrm{K}_{0},+\infty\right)$

- -  The quantity $3 r_{\star}^{2} e^{\frac{\mu_{\star}^{2}}{\mathrm{~K}}}+0.01 \frac{\mu_{\star}^{2}}{\mathrm{~K}^{2}} e^{\frac{\mu_{\star}^{2}}{\mathrm{~K}}}$ is decreasing on $\left[\mathrm{K}_{0},+\infty\right)$

- -  The map $\mathrm{K} \mapsto 6+3 \mathrm{~K}^{2} r_{\star}^{4}-6 \mathrm{~K} \mu_{\star}^{2} r_{\star}^{4}+6 r_{\star}^{2} \mu_{\star}^{2}-12 \mathrm{~K} r_{\star}^{2}$ is bounded below by $-3\left(2+2 r_{\star}^{2} \mu_{\star}^{2}+r_{\star}^{4} \mu_{\star}^{4}\right)$.

It is thus enough to check that:

$$
3 r_{\star}^{2}+\frac{3}{2} r_{\star}^{4} \mu_{\star}^{2}-3.01 r_{\star}^{2} e^{\frac{\mu_{\star}^{2}}{\mathrm{~K}_{0}}-\mathrm{K}_{0} r_{\star}^{2}} \times 3\left(2+2 r_{\star}^{2} \mu_{\star}^{2}+r_{\star}^{4} \mu_{\star}^{4}\right)-3 r_{\star}^{2} e^{\frac{\mu_{\star}^{2}}{\mathrm{~K}_{0}}}-0.01 \frac{\mu_{\star}^{2}}{\mathrm{~K}_{0}^{2}} e^{\frac{\mu_{\star}^{2}}{\mathrm{~K}_{0}}} \geq 0 .
$$

This is a purely numerical inequality which is true with our choices $\bar{\alpha}=0.552\left(\right.$ and $\left.\mathrm{K}_{0}=\frac{\pi}{\bar{\alpha}}\right), \mu_{\star}=2.73$. $\square$

## C.6. Third situation: $|u|$ is "large", and $|u \cdot v|$ is "small".

This last regime is the most difficult one to study. The following lemma, whose proof occupies the next few pages, deals with the first shell.

Lemma C.5. There exists a constant $\mathrm{c}>0$ such that the following holds. Assume that $u, \alpha, v$ are such that:

$$
|u \cdot v| \leq \sqrt{3.01} r_{\star} e^{\frac{\pi}{2 \alpha}\left(|u|^{2}-r_{\star}^{2}\right)}, \quad \frac{\pi}{\alpha}|u| \geq \mu_{\star}=2.73 .
$$

Then we have:

$$
\Psi_{\alpha, v}^{\star}(u)-\Psi_{\alpha, v}^{\star}(0) \geq \mathrm{c}|u|^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
$$

Proof. From (C.8), we know that:

$$
\Psi_{\alpha, v}^{\star}(u)-\Psi_{\alpha, v}^{\star}(0) \geq \sum_{s \in S^{\star}}|(s+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|s+u|^{2}}-3 r_{\star}^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
$$

Studying the full sum over the six vertices is challenging, but fortunately we can show that the contribution of a single "good" vertex of $S^{\star}$ is sufficient to beat the negative term.

![Figure 1](<https://cdn.mathpix.com/cropped/160d7437-9055-405e-aec6-db8456b73df4-29.jpg?height=420&width=507&top_left_y=229&top_left_x=772>)

Figure 3: Without loss of generality, we assume that $\theta \in\left[0, \frac{\pi}{6}\right]$.

Choice of the good vertex. Denote the vertex of $S^{\star}$ in the direction of $(1,0)$ by $s_{1}$ and label the other vertices as shown on the picture below. Without loss of generality, we can assume that the angle $\theta$ between $s_{1}$ and the vector $u$ is in $\left[0, \frac{\pi}{6}\right]$, in which case we select $s_{5}$ as our "good vertex".

Focus on the contribution of $s_{5}$, expand the squares in the exponent, and write

$$
\left|\left(s_{5}+u\right) \cdot v\right|^{2} e^{-\frac{\pi}{\alpha}\left|s_{5}+u\right|^{2}}=\left|\left(s_{5}+u\right) \cdot v\right|^{2} e^{-\frac{2 \pi}{\alpha} s_{5} \cdot u-\frac{\pi}{\alpha}|u|^{2}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
$$

We want this to beat $3 r_{\star}^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}}$. In that regard, the vertex $s_{5}$ has two interesting features:

- -  It is "opposite" to $u$, so the term $-\frac{2 \pi}{\alpha} s_{5} \cdot u$ in the exponent should be "very positive" ( $\alpha$ being "small").

- -  It is not aligned with $u$, so that $\left(s_{5}+u\right) \cdot v$ should not be too small. Indeed, the first condition in (C.18) tells us that $|u \cdot v|$ is "small", thus $u$ and $v$ are "almost orthogonal". If we chose the vertex $s_{4}$, which is "even more opposite" to $u$, there would be a risk to have $\left(s_{4}+u\right) \cdot v \approx 0$.

The rest of the proof of Lemma C. 5 consists in showing that, with our conditions (C.18), we always have

$$
\left|\left(s_{5}+u\right) \cdot v\right|^{2} e^{-\frac{2 \pi}{\alpha} s_{5} \cdot u-\frac{\pi}{\alpha}|u|^{2}} \geq 3 r_{\star}^{2}+\mathrm{c}|u|^{2} .
$$

## Step 0. Admissible parameters.

- -  Write $u$ as $u=(\rho \cos \theta, \rho \sin \theta)$. We have the following constraints:

  

$$
\left.\rho \leq \frac{r_{\star}}{\sqrt{3}} \text { (because } u \in \mathcal{H}\right), \quad \theta \in\left[0, \frac{\pi}{6}\right] .
$$

- -  We recall that $\alpha$ is such that

  

$$
\alpha \leq \min \left(\bar{\alpha}, \frac{\pi \rho}{\mu_{\star}}\right) .
$$

- -  The vector $v$ has norm 1 and must satisfy the condition

  

$$
|u \cdot v| \leq b(\alpha):=\sqrt{3.01} r_{\star} e^{\frac{\pi}{2 \alpha}\left(|u|^{2}-r_{\star}^{2}\right)} .
$$

  This condition is "increasing" in $\alpha$ in the sense that for a fixed $u$, there are more admissible $v$ ’s when $\alpha$ increases.

We consider the following function of $u, \alpha, v$ :

$$
\mathrm{F}(u, \alpha, v):=\left|\left(s_{5}+u\right) \cdot v\right|^{2} e^{-\frac{2 \pi}{\alpha} s_{5} \cdot u-\frac{\pi}{\alpha}|u|^{2}} .
$$

Our goal is to prove that, for all admissible values of $u, \alpha, v$, we have:

$$
\mathrm{F}(u, \alpha, v) \geq 3 r_{\star}^{2}+\mathrm{c}|u|^{2} .
$$

Step 1. Worst case for $v$. We start by minimizing the prefactor $\left|\left(s_{5}+u\right) \cdot v\right|^{2}$ over $v$ (there is no $v$-dependency in the exponential term). Claim C.6. Let $u \in \mathbb{R}^{2}$ be a nonzero vector, let $a \in \mathbb{R}^{2}$, and $\kappa \in[0,1]$. Let $z_{1}:=\frac{u}{|u|}$ and choose $z_{2}$ such $\left(z_{1}, z_{2}\right)$ is an orthonormal basis of $\mathbb{R}^{2}$. Let $a_{1}, a_{2}$ be the coordinates of a in this basis. We have:

$$
\min _{|v|=1,|u \cdot v| \leq \kappa|u|}|a \cdot v|=\max \left(0,\left|a_{2}\right| \sqrt{1-\kappa^{2}}-\left|a_{1}\right| \kappa\right) .
$$

> [!proof]- Proof
> Write $v$ in the basis $\left(z_{1}, z_{2}\right)$ as $v=(\cos \varphi, \sin \varphi)$ for some $\varphi$. We must then minimize the quantity $|a \cdot v|=\left|a_{1} \cos \varphi+a_{2} \sin \varphi\right|$ under the constraint $|u \cdot v| \leq \kappa|u|$, which is equivalent to $|\cos \varphi| \leq \kappa$.
>
> For a fixed value of $t:=|\cos \varphi| \in[0, \kappa]$, the quantity $\left|a_{1} \cos \varphi+a_{2} \sin \varphi\right|$ is minimal when the two summands have opposite signs (so they subtract), in which case it is equal to $\left|\left|a_{2}\right| \sqrt{1-t^{2}}-\left|a_{1}\right| t\right|$. Therefore:
>
> $$
> \min _{|v|=1,|u \cdot v| \leq \kappa|u|}|a \cdot v|=\min _{t \in[0, \kappa]} h(t), \quad h(t):=\left|\left|a_{2}\right| \sqrt{1-t^{2}}-\left|a_{1}\right| t\right| .
> $$
>
> The function $g:=t \mapsto\left|a_{2}\right| \sqrt{1-t^{2}}-\left|a_{1}\right| t$ is strictly decreasing on $[0,1]$, with $g(0)=\left|a_{2}\right| \geq 0$, and $g(\kappa)=\left|a_{2}\right| \sqrt{1-\kappa^{2}}-\left|a_{1}\right| \kappa$. There are two cases:
>
> - -  If $g(\kappa) \geq 0$. Then $g(t) \geq 0$ for all $t \in[0, \kappa]$, and $h(t)=g(t) \geq g(\kappa)$ on $[0, \kappa]$.
>
> - -  If $g(\kappa) \leq 0$. Since $g(0) \geq 0$ and $g$ is continuous and strictly decreasing, there exists $t_{*} \in[0, \kappa]$ with $g\left(t_{*}\right)=0$. Then $h\left(t_{*}\right)=\left|g\left(t_{*}\right)\right|=0$, and thus $\min _{t \in[0, \kappa]} h(t)=0$.
>
> Combining both cases yields the result. $\square$



In particular, choosing $a=s_{5}+u$, so that:

$$
\begin{aligned}
a_{1}=\left(s_{5}+u\right) \cdot \frac{u}{|u|}=r_{\star} \cos \left(\pi+\frac{\pi}{3}-\theta\right)+\rho=\rho-r_{\star} \cos & \left(\frac{\pi}{3}-\theta\right), \\
& \left|a_{2}\right|=r_{\star}\left|\sin \left(\pi+\frac{\pi}{3}-\theta\right)\right|=r_{\star} \sin \left(\frac{\pi}{3}-\theta\right)
\end{aligned}
$$

and letting $\kappa=\kappa(\alpha, \rho)$, where

$$
\kappa(\alpha, \rho):=\frac{b(\alpha)}{\rho}, \text { with } b(\alpha)=\sqrt{3.01} r_{\star} e^{\frac{\pi}{2 \alpha}\left(|u|^{2}-r_{\star}^{2}\right)} \text { as in (C.21), }
$$

applying (C.23) yields:

$$
\begin{aligned}
\mathrm{M}(u, \alpha):= & \min _{|v|=1,|u \cdot v| \leq b(\alpha)}\left|\left(s_{5}+u\right) \cdot v\right| \\
& \quad=\max \left(0, r_{\star} \sin \left(\frac{\pi}{3}-\theta\right) \sqrt{1-(\kappa(\alpha, \rho))^{2}}-\left|\rho-r_{\star} \cos \left(\frac{\pi}{3}-\theta\right)\right| \kappa(\alpha, \rho)\right),
\end{aligned}
$$

and in particular we can write for all admissible $u, \alpha, v$ :

$$
\mathrm{F}(u, \alpha, v) \geq \mathrm{G}(u, \alpha):=\mathrm{M}(u, \alpha)^{2} e^{-\frac{2 \pi}{\alpha} s_{5} \cdot u-\frac{\pi}{\alpha}|u|^{2}} .
$$

Step 2. Worst case for $\alpha$. Claim C.7. For all admissible $u, \alpha$, we have:

$$
\mathrm{G}(u, \alpha) \geq \mathrm{G}\left(u, \alpha_{m}(\rho)\right), \quad \alpha_{m}(\rho):=\min \left(\bar{\alpha}, \frac{\pi \rho}{\mu_{\star}}\right) .
$$

> [!proof]- Proof
> It follows from the fact that the map $\alpha \mapsto \mathrm{G}(u, \alpha)$ is decreasing. Indeed:
>
> - -  Write $s_{5} \cdot u$ as $-r_{\star} \rho \cos \left(\frac{\pi}{3}-\theta\right)$. Since $\theta \in[0, \pi / 6]$, we have $\cos \left(\frac{\pi}{3}-\theta\right) \geq \frac{1}{2}$, hence
>
>   
>
> $$
> 2 r_{\star} \rho \cos \left(\frac{\pi}{3}-\theta\right)-\rho^{2} \geq r_{\star} \rho-\rho^{2} \geq 0
> $$
>
>   because $\rho \leq \frac{1}{\sqrt{3}} r_{\star}$, thus the exponential term is decreasing in $\alpha$.
>
> - -  The quantity $b(\alpha)$ defined in (C.21) is increasing in $\alpha$, hence the constraint $|u \cdot v| \leq b(\alpha)$ weakens as $\alpha$ increases, and thus, for fixed $u$, the quantity $\mathrm{M}(u, \alpha)$, defined as a minimum, is decreasing in $\alpha$.
>
> The maximal admissible $\alpha$ must satisfy both $\alpha \leq \bar{\alpha}$ and $\alpha \leq \frac{\pi \rho}{\mu_{k}}$, hence the expression (C.25) for $\alpha_{m}$. $\square$



For $u=(\rho \cos \theta, \rho \sin \theta)$, the quantity G $\left(u, \alpha_{m}(\rho)\right)$ is given, with M $\left(u, \alpha_{m}(\rho)\right)$ as in (C.24), by:

$$
\mathrm{G}\left(u, \alpha_{m}(\rho)\right)=\mathrm{M}\left(u, \alpha_{m}(\rho)\right)^{2} e^{\frac{2 \pi}{\alpha_{m}(\rho)}\left(2 r_{\star} \rho \cos \left(\frac{\pi}{3}-\theta\right)-\rho^{2}\right)} .
$$

In the following, we will denote by $\kappa(\rho)$ the quantity appearing in $\mathrm{M}\left(u, \alpha_{m}(\rho)\right)$ :

$$
\kappa(\rho):=\kappa\left(\alpha_{m}(\rho), \rho\right):=\frac{b\left(\alpha_{m}(\rho)\right)}{\rho}:=\sqrt{3.01} \frac{r_{\star}}{\rho} e^{\frac{\pi}{2 \alpha_{m}(\rho)}\left(\rho^{2}-r_{\star}^{2}\right)}, \text { with } \alpha_{m}(\rho):=\min \left(\bar{\alpha}, \frac{\pi \rho}{\mu_{\star}}\right) .
$$

Step 3. A quick study of $\kappa$. With our choice for $\mu_{\star}$, the following holds. Claim C.8. The map $\rho \mapsto \kappa(\rho)$ is increasing over $\left[0, \frac{r_{\star}}{\sqrt{3}}\right]$, and we have:

$$
\max _{\rho \in\left[0, \frac{r_{\star}}{\sqrt{3}}\right]} \kappa(\rho)=\kappa\left(\frac{r_{\star}}{\sqrt{3}}\right)=\sqrt{3.01} \times \sqrt{3} e^{-\frac{\pi}{3 \alpha} r_{\star}^{2}} \leq 0.337<\frac{1}{2} .
$$

> [!proof]- Proof
> In view of our expression for $\alpha_{m}(\rho)$, define the threshold $\rho_{0}$ as:
>
> $$
> \rho_{0}:=\frac{\mu_{\star} \bar{\alpha}}{\pi},
> $$
>
> so that if $\rho \leq \rho_{0}$, then $\alpha_{m}(\rho)=\frac{\pi \rho}{\mu_{\star}}$ and if $\rho \geq \rho_{0}$, then $\alpha_{m}(\rho)=\bar{\alpha}$.
>
> - -  If $\rho \leq \rho_{0}$, the expression for $\kappa(\rho)$ (see (C.27)) is $\sqrt{3.01} \frac{r_{\star}}{\rho} e^{\frac{\mu_{\star}}{2}}\left(\rho-\frac{r_{\star}^{2}}{\rho}\right)$. Positivity of its derivative is equivalent to $\frac{\mu_{\star}}{2} \rho^{2}-\rho+\frac{\mu_{\star}}{2} r_{\star}^{2} \geq 0$, which is true because the discriminant is negative, indeed:
>
>   
>
> $$
> \mu_{\star} \geq 1 \geq \frac{1}{r_{\star}} .
> $$
>
> - -  If $\rho \geq \rho_{0}$, the expression for $\kappa(\rho)$ is $\sqrt{3.01} \frac{r_{\star}}{\rho} e^{\frac{\pi}{2 \bar{\alpha}}}\left(\rho^{2}-r_{\star}^{2}\right)$. This is increasing if $\rho \geq \sqrt{\frac{\bar{\alpha}}{\pi}}$, but here $\rho \geq \rho_{0}=\frac{\mu_{\star} \bar{\alpha}}{\pi}$ and we do have $\mu_{\star} \geq \sqrt{\frac{\pi}{\bar{\alpha}}}$.
>
> This shows that $\rho \mapsto \kappa(\rho)$ is increasing. Finally, we simply compute
>
> $$
> \kappa\left(\frac{r_{\star}}{\sqrt{3}}\right)=\sqrt{3.01} \times \sqrt{3} e^{-\frac{\pi}{3 \alpha} r_{\star}^{2}} \leq 0.337<\frac{1}{2} .
> $$
>
> $\square$



It will be relevant in the sequel to notice that, with our choice for $\mu_{\star}$, we have:

$$
\rho_{0}=\frac{\mu_{\star} \bar{\alpha}}{\pi} \leq \frac{r_{\star}}{2} .
$$

## Step 4. Checking the positivity of the prefactor.

Claim C.9. The quantity $r_{\star} \sin \left(\frac{\pi}{3}-\theta\right) \sqrt{1-(\kappa(\rho))^{2}}-\left|\rho-r_{\star} \cos \left(\frac{\pi}{3}-\theta\right)\right| \kappa(\rho)$ is always positive.

> [!proof]- Proof
> Since $\theta \in[0, \pi / 6]$, we have $\sin \left(\frac{\pi}{3}-\theta\right) \geq \frac{1}{2}$, as well as $0 \leq \cos \left(\frac{\pi}{3}-\theta\right) \leq \frac{\sqrt{3}}{2}$, which implies:
>
> $$
> \left|\rho-r_{\star} \cos \left(\frac{\pi}{3}-\theta\right)\right| \leq \max \left(\rho, r_{\star} \cos \left(\frac{\pi}{3}-\theta\right)\right) \leq \max \left(\frac{r_{\star}}{\sqrt{3}}, \frac{\sqrt{3}}{2} r_{\star}\right)=\frac{\sqrt{3}}{2} r_{\star} .
> $$
>
> It is thus enough to show that $\left(\sqrt{1-\kappa(\rho)^{2}}-\sqrt{3} \kappa(\rho)\right) \geq 0$ for all admissible $\rho$. This is equivalent to having $\kappa(\rho) \leq \frac{1}{2}$, which we know is true. $\square$



As a consequence, the prefactor $\mathrm{M}\left(u, \alpha_{m}(\rho)\right)$ in (C.26) is always given, cf. (C.24), by

$$
\mathrm{M}\left(u, \alpha_{m}(\rho)\right)=r_{\star} \sin \left(\frac{\pi}{3}-\theta\right) \sqrt{1-(\kappa(\rho))^{2}}-\left|\rho-r_{\star} \cos \left(\frac{\pi}{3}-\theta\right)\right| \kappa(\rho) .
$$

Step 5. Re-expressing $\mathrm{G}\left(u, \alpha_{m}(\rho)\right)$ Introduce the following additional variables:

$$
\phi:=\frac{\pi}{3}-\theta \in\left[\frac{\pi}{6}, \frac{\pi}{3}\right], \quad \delta(\rho):=\arcsin (\kappa(\rho))
$$

In view of (C.28) we can write, using the variable $\phi$ :

$$
\mathrm{N}(\rho, \phi):=\mathrm{M}\left(u, \alpha_{m}(\rho)\right)=r_{\star} \sin (\phi) \sqrt{1-(\kappa(\rho))^{2}}-\left|\rho-r_{\star} \cos (\phi)\right| \kappa(\rho),
$$

the only ambiguity being the sign of $\rho-r_{\star} \cos (\phi)$. There are several cases:

- -  If $\rho \leq \frac{r_{\star}}{2}$, then for all $\phi \in\left[\frac{\pi}{6}, \frac{\pi}{3}\right]$ we have

  

$$
\mathrm{N}(\rho, \phi)=r_{\star} \sin (\phi) \sqrt{1-(\kappa(\rho))^{2}}-r_{\star} \cos (\phi) \kappa(\rho)+\rho \kappa(\rho)=r_{\star} \sin (\phi-\delta(\rho))+\rho \kappa(\rho) .
$$

- -  If $\rho \geq \frac{r_{\star}}{2}$ and $\frac{\pi}{6} \leq \phi \leq \arccos \left(\frac{\rho}{r_{\star}}\right)$, we have again:

  

$$
\mathrm{N}(\rho, \phi)=r_{\star} \sin (\phi-\delta(\rho))+\rho \kappa(\rho) .
$$

- -  If $\rho \geq \frac{r_{\star}}{2}$ and $\arccos \left(\frac{\rho}{r_{\star}}\right) \leq \phi \leq \frac{\pi}{3}$, we have instead:

  

$$
\mathrm{N}(\rho, \phi)=r_{\star} \sin (\phi) \sqrt{1-(\kappa(\rho))^{2}}+r_{\star} \cos (\phi) \kappa(\rho)-\rho \kappa(\rho)=r_{\star} \sin (\phi+\delta(\rho))-\rho \kappa(\rho) .
$$

We are left to study the following map over $\left[0, \frac{r_{\star}}{\sqrt{3}}\right] \times\left[\frac{\pi}{6}, \frac{\pi}{3}\right]$, cf. (C.26)

$$
\mathrm{H}:(\rho, \phi) \mapsto \mathrm{N}(\rho, \phi)^{2} \exp \left(\frac{\pi}{\alpha_{m}(\rho)}\left(2 r_{\star} \rho \cos \phi-\rho^{2}\right)\right) .
$$

Step 5. Worst case for $\phi$. Claim C.10. For all admissible $\rho$, the quantity $\mathrm{H}(\rho, \phi)$ is minimal at $\phi=\frac{\pi}{3}$.

> [!proof]- Proof
> The proof goes in two steps: first, we show that the minimum is always at $\frac{\pi}{3}$ or $\frac{\pi}{6}$, then we compare the two values directly and find that the smaller one is always at $\frac{\pi}{3}$.
>
> - 1.  The minimum is at the endpoints. It suffices to show that $\partial_{\phi} \mathrm{H}(\rho, \cdot)$ is decreasing for fixed $\rho$. Write:
>
>   
>
> $$
> \partial_{\phi} \mathrm{H}(\rho, \phi)=\left(2 \mathrm{~N}(\rho, \phi) \partial_{\phi} \mathrm{N}(\rho, \phi)-\frac{2 \pi r_{\star} \rho}{\alpha_{m}(\rho)} \mathrm{N}(\rho, \phi)^{2} \sin \phi\right) \exp \left(\frac{\pi}{\alpha_{m}(\rho)}\left(2 r_{\star} \rho \cos \phi-\rho^{2}\right)\right),
> $$
>
> and recall that $\mathrm{N}(\rho, \phi)$ is always positive, thus the sign of $\partial_{\phi} \mathrm{H}(\rho, \phi)$ is the same as the sign of
>
> $$
> \mathrm{T}(\rho, \phi):=\partial_{\phi} \mathrm{N}(\rho, \phi)-\frac{\pi r_{\star} \rho}{\alpha_{m}(\rho)} \mathrm{N}(\rho, \phi) \sin \phi .
> $$
>
> We split the discussion into several cases.
>
> - -  If $\rho \leq \frac{r_{\star}}{2}$, we know from (C.30) that
>
>   
>
> $$
> \mathrm{N}(\rho, \phi)=r_{\star} \sin (\phi-\delta)+\rho \kappa(\rho), \text { and thus } \partial_{\phi} \mathrm{N}(\rho, \phi)=r_{\star} \cos (\phi-\delta),
> $$
>
>   in which case we obtain the following expression for $\mathrm{T}(\rho, \phi)$ :
>
>   
>
> $$
> \mathrm{T}(\rho, \phi)=r_{\star} \cos (\phi-\delta)-\frac{\pi r_{\star} \rho}{\alpha_{m}(\rho)}\left(r_{\star} \sin (\phi-\delta)+\rho \kappa(\rho)\right) \sin \phi .
> $$
>
>   Since $0 \leq \delta \leq \frac{\pi}{6}$, this is strictly decreasing for $\phi \in\left[\frac{\pi}{6}, \frac{\pi}{3}\right]$.
>
> - -  If $\rho \geq \frac{r_{\star}}{2}$, the expression for $\mathrm{N}(\rho, \phi)$ changes when $\phi$ reaches $\arccos \left(\frac{\rho}{r_{\star}}\right)$, so we distinguish two intervals:
>
>   - -  On $\left[\frac{\pi}{6}, \arccos \left(\frac{\rho}{r_{\star}}\right)\right]$, the expression for $\mathrm{T}(\rho, \phi)$ is as above, and still strictly decreasing in $\phi$.
>
>   - -  On $\left[\arccos \left(\frac{\rho}{r_{\star}}\right), \frac{\pi}{3}\right]$, we have instead:
>
>     
>
> $$
> \mathrm{N}(\rho, \phi)=r_{\star} \sin (\phi+\delta)-\rho \kappa(\rho), \text { and thus } \partial_{\phi} \mathrm{N}(\rho, \phi)=r_{\star} \cos (\phi+\delta),
> $$
>
>     which yields the following expression for $\mathrm{T}(\rho, \phi)$
>
>     
>
> $$
> \mathrm{T}(\rho, \phi)=r_{\star} \cos (\phi+\delta)-\frac{\pi r_{\star} \rho}{\alpha_{m}(\rho)}\left(r_{\star} \sin (\phi+\delta)-\rho \kappa(\rho)\right) \sin \phi,
> $$
>
>     which is again strictly decreasing in $\phi$.
>
> 2\. The minimum is at $\frac{\pi}{3}$. We now compare the values of $\mathrm{H}\left(\rho, \frac{\pi}{6}\right)$ and $\mathrm{H}\left(\rho, \frac{\pi}{3}\right)$ in different regimes, and show that:
>
> $$
> \frac{\mathrm{H}\left(\rho, \frac{\pi}{6}\right)}{\mathrm{H}\left(\rho, \frac{\pi}{3}\right)}=\left(\frac{\mathrm{N}\left(\rho, \frac{\pi}{6}\right)}{\mathrm{N}\left(\rho, \frac{\pi}{3}\right)}\right)^{2} \exp \left(\frac{\pi}{\alpha_{m}(\rho)} r_{\star} \rho(\sqrt{3}-1)\right) \geq 1 .
> $$
>
> First, observe that since we assume $\frac{\pi}{\alpha} \rho \geq \mu_{\star}$, we have:
>
> $$
> \exp \left(\frac{\pi}{\alpha_{m}(\rho)} r_{\star} \rho(\sqrt{3}-1)\right) \geq \exp \left(\mu_{\star} r_{\star}(\sqrt{3}-1)\right) \approx 8.56
> $$
>
> and we are left to prove that the ratio $\frac{\mathrm{N}\left(\rho, \frac{\pi}{6}\right)}{\mathrm{N}\left(\rho, \frac{\pi}{3}\right)}$ cannot be too small, so that:
>
> $$
> \left(\frac{\mathrm{N}\left(\rho, \frac{\pi}{6}\right)}{\mathrm{N}\left(\rho, \frac{\pi}{3}\right)}\right)^{2} \exp \left(\mu_{\star} r_{\star}(\sqrt{3}-1)\right) \geq 1 .
> $$
>
> - -  If $0 \leq \rho \leq \frac{9 r_{\star}}{20}$. Then of course $\rho \leq \frac{1}{2} r_{\star}$. According to the expressions for N given in (C.29), we have:
>
>   
>
> $$
> \mathrm{N}\left(\rho, \frac{\pi}{6}\right)=\frac{1}{2} r_{\star} \sqrt{1-(\kappa(\rho))^{2}}-\left(\frac{\sqrt{3}}{2} r_{\star}-\rho\right) \kappa(\rho), \quad \mathrm{N}\left(\rho, \frac{\pi}{3}\right)=\frac{\sqrt{3}}{2} r_{\star} \sqrt{1-(\kappa(\rho))^{2}}-\left(\frac{1}{2} r_{\star}-\rho\right) \kappa(\rho) .
> $$
>
>   For $\bar{\kappa}=\kappa(\rho)$ fixed, a quick computation shows that the map
>
>   
>
> $$
> \tilde{\rho} \mapsto \frac{\frac{1}{2} r_{\star} \sqrt{1-\bar{\kappa}^{2}}-\left(\frac{\sqrt{3}}{2} r_{\star}-\tilde{\rho}\right) \bar{\kappa}}{\frac{\sqrt{3}}{2} r_{\star} \sqrt{1-\bar{\kappa}^{2}}-\left(\frac{1}{2} r_{\star}-\tilde{\rho}\right) \bar{\kappa}}=\frac{\left(\frac{1}{2} r_{\star} \sqrt{1-\bar{\kappa}^{2}}-\frac{\sqrt{3}}{2} r_{\star} \bar{\kappa}\right)+\tilde{\rho} \bar{\kappa}}{\left(\frac{\sqrt{3}}{2} r_{\star} \sqrt{1-\bar{\kappa}^{2}}-\frac{1}{2} r_{\star} \bar{\kappa}\right)+\tilde{\rho} \bar{\kappa}}
> $$
>
> is increasing, and thus minimal at 0. We obtain:
>
> $$
> \frac{\mathrm{N}\left(\rho, \frac{\pi}{6}\right)}{\mathrm{N}\left(\rho, \frac{\pi}{3}\right)} \geq \frac{\sqrt{1-\bar{\kappa}^{2}}-\sqrt{3} \bar{\kappa}}{\sqrt{3} \sqrt{1-\bar{\kappa}^{2}}-\bar{\kappa}},
> $$
>
> and this quantity is decreasing in $\bar{\kappa}$. Since $\rho \mapsto \kappa(\rho)$ is increasing, we have $\bar{\kappa} \leq \kappa\left(\frac{9 r_{\star}}{20}\right)$, and thus:
>
> $$
> \frac{\mathrm{N}\left(\rho, \frac{\pi}{6}\right)}{\mathrm{N}\left(\rho, \frac{\pi}{3}\right)} \geq \frac{\sqrt{1-\kappa\left(\frac{9 r_{\star}}{20}\right)^{2}}-\sqrt{3} \kappa\left(\frac{9 r_{\star}}{20}\right)}{\sqrt{3} \sqrt{1-\kappa\left(\frac{9 r_{\star}}{20}\right)^{2}}-\kappa\left(\frac{9 r_{\star}}{20}\right)} .
> $$
>
> To prove (C.31), it remains to check the purely numerical inequality:
>
> $$
> \left(\frac{\sqrt{1-\kappa\left(\frac{9 r_{\star}}{20}\right)^{2}}-\sqrt{3} \kappa\left(\frac{9 r_{\star}}{20}\right)}{\sqrt{3} \sqrt{1-\kappa\left(\frac{9 r_{\star}}{20}\right)^{2}}-\kappa\left(\frac{9 r_{\star}}{20}\right)}\right)^{2} \exp \left(\mu_{\star} r_{\star}(\sqrt{3}-1)\right) \geq 1 .
> $$
>
> - -  If $\frac{9 r_{\star}}{20} \leq \rho \leq \frac{1}{\sqrt{3}} r_{\star}$. Now, we write:
>
>   
>
> $$
> \mathrm{N}\left(\rho, \frac{\pi}{6}\right) \geq \frac{1}{2} r_{\star} \sqrt{1-(\kappa(\rho))^{2}}-\left(\frac{\sqrt{3}}{2}-\frac{9}{20}\right) r_{\star} \kappa(\rho),
> $$
>
>   and observe that even if the expression of $\mathrm{N}\left(\rho, \frac{\pi}{3}\right)$ changes at $\rho=\frac{1}{2} r_{\star}$, we always have:
>
>   
>
> $$
> \mathrm{N}\left(\rho, \frac{\pi}{3}\right) \leq \frac{\sqrt{3}}{2} r_{\star} \sqrt{1-(\kappa(\rho))^{2}} .
> $$
>
>   Dividing each term by $\frac{1}{2} r_{\star}$ gives the lower bound:
>
>   
>
> $$
> \frac{\mathrm{N}\left(\rho, \frac{\pi}{6}\right)}{\mathrm{N}\left(\rho, \frac{\pi}{3}\right)} \geq \frac{\sqrt{1-\kappa^{2}}-\left(\sqrt{3}-\frac{9}{10}\right) \kappa}{\sqrt{3} \sqrt{1-\kappa^{2}}} .
> $$
>
>   This quantity is decreasing in $\kappa$ and thus (since $\kappa$ is increasing with $\rho$ )
>
>   
>
> $$
> \frac{\mathrm{N}\left(\rho, \frac{\pi}{6}\right)}{\mathrm{N}\left(\rho, \frac{\pi}{3}\right)} \geq \frac{\sqrt{1-\kappa\left(\frac{1}{\sqrt{3}} r_{\star}\right)^{2}}-\left(\sqrt{3}-\frac{9}{10}\right) \kappa\left(\frac{1}{\sqrt{3}} r_{\star}\right)}{\sqrt{3} \sqrt{1-\kappa\left(\frac{1}{\sqrt{3}} r_{\star}\right)^{2}}} .
> $$
>
>   To prove (C.31), it remains to check the purely numerical inequality:
>
>   
>
> $$
> \left(\frac{\sqrt{1-\kappa\left(\frac{1}{\sqrt{3}} r_{\star}\right)^{2}}-\left(\sqrt{3}-\frac{9}{10}\right) \kappa\left(\frac{1}{\sqrt{3}} r_{\star}\right)}{\sqrt{3} \sqrt{1-\kappa\left(\frac{1}{\sqrt{3}} r_{\star}\right)^{2}}}\right)^{2} \exp \left(\mu_{\star} r_{\star}(\sqrt{3}-1)\right) \geq 1 .
> $$
>
>   $\square$

 As a consequence, for all admissible values of $\rho$, letting

  

$$
\widetilde{\mathrm{N}}(\rho):=\mathrm{N}\left(\rho, \frac{\pi}{3}\right)=\frac{\sqrt{3}}{2} r_{\star} \sqrt{1-(\kappa(\rho))^{2}}-\left|\rho-\frac{1}{2} r_{\star}\right| \kappa(\rho),
$$

we obtain the following lower bound on $\mathrm{H}(\rho, \phi)$ :

$$
\mathrm{H}(\rho, \phi) \geq \mathrm{I}(\rho):=\mathrm{H}\left(\rho, \frac{\pi}{3}\right)=\widetilde{\mathrm{N}}(\rho)^{2} \exp \left(\frac{\pi}{\alpha_{m}(\rho)}\left(r_{\star} \rho-\rho^{2}\right)\right) .
$$

Step 6. Worst case for $\rho$. Claim C.11. For all admissible $\rho$, we have $\mathrm{I}(\rho) \geq \mathrm{I}\left(\frac{r_{\star}}{\sqrt{3}}\right)$.

> [!proof]- Proof
> We consider three possibilities for $\rho$ : between 0 and $\rho_{0}$, between $\rho_{0}$ and $\frac{1}{2} r_{\star}$, between $\frac{1}{2} r_{\star}$ and $\frac{r_{\star}}{\sqrt{3}}$.
>
> - -  If $0 \leq \rho \leq \rho_{0} \leq \frac{r_{\star}}{2}$, we have:
>
>   
>
> $$
> \tilde{\mathrm{N}}(\rho)=\left(\frac{\sqrt{3}}{2} r_{\star} \sqrt{1-(\kappa(\rho))^{2}}-\left(\frac{1}{2} r_{\star}-\rho\right) \kappa(\rho)\right), \quad \exp \left(\frac{\pi}{\alpha_{m}(\rho)}\left(r_{\star} \rho-\rho^{2}\right)\right)=\exp \left(\mu_{\star}\left(r_{\star}-\rho\right)\right),
> $$
>
>   and thus the sign of $\mathrm{I}^{\prime}(\rho)$ is the same as the sign of $2 \widetilde{\mathrm{~N}}^{\prime}(\rho)-\mu_{\star} \widetilde{\mathrm{N}}(\rho)$. We claim that $\mathrm{I}^{\prime}(\rho) \leq 0$. Indeed:
>
>   - -  We know by Claim C. 8 that $\rho \mapsto \kappa(\rho)$ is increasing and thus:
>
>     
>
> $$
> \rho \mapsto \sqrt{1-(\kappa(\rho))^{2}} \text { is decreasing, } \quad-\left(\frac{1}{2} r_{\star}-\rho\right) \kappa^{\prime}(\rho) \text { is negative, }
> $$
>
>     in particular we see that $\widetilde{\mathrm{N}}^{\prime}(\rho) \leq \kappa(\rho)$.
>
>   - -  We have $\widetilde{\mathrm{N}} \geq \frac{\sqrt{3}}{2} r_{\star} \sqrt{1-(\kappa(\rho))^{2}}-\frac{1}{2} r_{\star} \kappa(\rho)$
>
> It remains to check that for all $0 \leq \kappa \leq \kappa\left(\frac{r_{\star}}{\sqrt{3}}\right)$ we have:
>
> $$
> 2 \kappa-\mu_{\star}\left(\frac{\sqrt{3}}{2} r_{\star} \sqrt{1-\kappa^{2}}-\frac{1}{2} r_{\star} \kappa\right) \leq 0
> $$
>
> which boils down to a quadratic inequality in $\kappa$ that can be checked by hand.
>
> - -  If $\rho_{0} \leq \rho \leq \frac{r_{\star}}{2}$, the expression of $\widetilde{\mathrm{N}}(\rho)$ does not change but $\exp \left(\frac{\pi}{\alpha_{m}(\rho)}\left(r_{\star} \rho-\rho^{2}\right)\right)=\exp \left(\frac{\pi}{\bar{\alpha}}\left(r_{\star} \rho-\rho^{2}\right)\right)$. Since $\rho \leq \frac{1}{2} r_{\star}$, this exponential term is increasing. We claim that $\widetilde{\mathrm{N}}(\rho)$ is also increasing, which will prove that $\mathrm{I}(\rho)$ is increasing on this interval. We write:
>
>   
>
> $$
> \widetilde{\mathrm{N}}^{\prime}(\rho)=\frac{\sqrt{3}}{2} r_{\star} \frac{-\kappa(\rho) \kappa^{\prime}(\rho)}{\sqrt{1-(\kappa(\rho))^{2}}}+\kappa-\left(\frac{1}{2} r_{\star}-\rho\right) \kappa^{\prime}(\rho)=\kappa(\rho)-\kappa^{\prime}(\rho)\left(\frac{1}{2} r_{\star}-\rho+\frac{\sqrt{3} r_{\star} \kappa(\rho)}{2 \sqrt{1-(\kappa(\rho))^{2}}}\right) .
> $$
>
>   Since $\rho \geq \rho_{0}$, we have $\alpha_{m}(\rho)=\bar{\alpha}$ and $\kappa(\rho)$ is given, see (C.27), by:
>
>   
>
> $$
> \kappa(\rho)=\left(\sqrt{3.01} r_{\star} e^{-\frac{\pi}{2 \bar{\alpha}} r_{\star}^{2}}\right) \times \frac{1}{\rho} e^{\frac{\pi}{2 \bar{\alpha}} \rho^{2}}, \quad \kappa^{\prime}(\rho)=\frac{1}{\rho}\left(\frac{\pi}{\bar{\alpha}} \rho^{2}-1\right) \kappa(\rho) .
> $$
>
>   After factoring out $\kappa(\rho)$, which is positive, we are left to show that:
>
>   
>
> $$
> 1-\frac{1}{\rho}\left(\frac{\pi}{\bar{\alpha}} \rho^{2}-1\right)\left(\frac{1}{2} r_{\star}-\rho+\frac{\sqrt{3} r_{\star} \kappa(\rho)}{2 \sqrt{1-(\kappa(\rho))^{2}}}\right) \geq 0
> $$
>
>   We now use some simple bounds: $\frac{1}{\rho} \leq \frac{1}{\rho_{0}}, \frac{\pi}{\bar{\alpha}} \rho^{2} \leq \frac{\pi}{\bar{\alpha}}\left(\frac{r_{\star}}{2}\right)^{2}, \frac{1}{2} r_{\star}-\rho \leq \frac{1}{2} r_{\star}-\rho_{0}, \frac{\kappa(\rho)}{\sqrt{1-(\kappa(\rho))^{2}}} \leq \frac{\kappa\left(\frac{r_{\star}}{2}\right)}{\sqrt{1-\left(\kappa\left(\frac{r_{\star}}{2}\right)\right)^{2}}}$ (because $\kappa$ is increasing), and we obtain the purely numerical inequality:
>
>   
>
> $$
> 1-\frac{1}{\rho_{0}}\left(\frac{\pi}{\bar{\alpha}}\left(\frac{r_{\star}}{2}\right)^{2}-1\right)\left(\frac{1}{2} r_{\star}-\rho_{0}+\frac{\sqrt{3} r_{\star}}{2} \frac{\kappa\left(\frac{r_{\star}}{2}\right)}{\sqrt{1-\left(\kappa\left(\frac{r_{\star}}{2}\right)\right)^{2}}}\right) \geq 0
> $$
>
>   which is true.
>
> <!-- -->
>
> - -  If $\frac{r_{\star}}{2} \leq \rho \leq \frac{r_{\star}}{\sqrt{3}}$, we have:
>
>   
>
> $$
> \widetilde{\mathrm{N}}(\rho)=\left(\frac{\sqrt{3}}{2} r_{\star} \sqrt{1-(\kappa(\rho))^{2}}-\left(\rho-\frac{1}{2} r_{\star}\right) \kappa(\rho)\right), \quad \exp \left(\frac{\pi}{\alpha_{m}(\rho)}\left(r_{\star} \rho-\rho^{2}\right)\right)=\exp \left(\frac{\pi}{\bar{\alpha}}\left(r_{\star} \rho-\rho^{2}\right)\right) .
> $$
>
>   Since $\rho \geq \frac{r_{\star}}{2}$, we have $\left(r_{\star} \rho-\rho^{2}\right)^{\prime} \leq 0$, so the exponential term is decreasing. On the other hand $\widetilde{\mathrm{N}}$ is also decreasing, because $\kappa$ increases.
>
> From this study, we get that I is decreasing on $\left[0, \rho_{0}\right]$, then increasing on $\left[\rho_{0}, \frac{1}{2} r_{\star}\right]$, and then decreasing again on $\left[\frac{1}{2} r_{\star}, \frac{r_{\star}}{\sqrt{3}}\right]$. Numerically, one finds
>
> $$
> \mathrm{I}\left(\rho_{0}\right)>\mathrm{I}\left(\frac{r_{\star}}{\sqrt{3}}\right) \approx 3.581 \text { versus } 3 r_{\star}^{2} \approx 3.464 .
> $$
>
> $\square$



## Step 7. Conclusion.

Returning to (C.22), we have found that for all admissible $u, \alpha, v$, we have:

$$
\left|\left(s_{5}+u\right) \cdot v\right|^{2} e^{-\frac{2 \pi}{\alpha} s_{5} \cdot u-\frac{\pi}{\alpha}|u|^{2}} \geq 3 r_{\star}^{2}+0.1
$$

In view of (C.19), (C.20), we can then guarantee that:

$$
\Psi_{\alpha, v}^{\star}(u)-\Psi_{\alpha, v}^{\star}(0) \geq 0.1 e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
$$

Since $u \in \mathcal{H}$ is bounded, we may write $|u|^{2} \leq \frac{1}{c} 0.1$ for c small enough, and we obtain (C.8). $\square$

## C.7. Higher shells

We conclude this section with a quick study of higher shells. We claim that if $S$ is shell of radius $r \geq r_{\star \star}:=r_{\star} \sqrt{3}$ (the second smallest non-zero distance between lattice points), we have:

$$
\sum_{s \in S}|(s+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|s+u|^{2}}-3 r^{2} e^{-\frac{\pi}{\alpha} r^{2}} \geq 0 .
$$

We also split the discussion into two cases, which are easier to treat than their "first shell" counterparts.

Lemma C. $12\left(\frac{\pi}{\alpha}|u|\right.$ small). Assume that $u, \alpha$ are such that:

$$
\alpha \leq \bar{\alpha}, \quad \frac{\pi}{\alpha}|u| \leq \hat{\mu}:=1.5 .
$$

Then (C.32) holds.

> [!proof]- Proof
> We follow the same strategy of proof as for Lemma C.4: perform a Taylor expansion to third order and use the symmetries of the hexagon. Replacing $r_{\star}$ by $r$ in (C.14), (C.15), (C.17), we obtain that (C.32) holds if:
>
> $$
> 3 r^{2}+\frac{3}{2} \mathrm{~K}^{2} r^{4}|u|^{2}+|u \cdot v|^{2}\left(6+3 \mathrm{~K}^{2} r^{4}\left(1-2 \mathrm{~K}|u|^{2}\right)+6 \mathrm{~K} r^{2}\left(\mathrm{~K}|u|^{2}-2\right)\right) \geq 3 r^{2} e^{\mathrm{K}|u|^{2}} .
> $$
>
> We still have the constraints $\mathrm{K} \geq \mathrm{K}_{0}:=\frac{\pi}{\bar{\alpha}}$, and $\mu:=\mathrm{K}|u| \leq \hat{\mu}$. The good news is that the quantity within the parenthesis is now non-negative: write it as
>
> $$
> 6+3 \mathrm{~K}^{2} r^{4}-6 \mathrm{~K} r^{4} \mu^{2}+6 \mu^{2} r^{2}-12 \mathrm{~K} r^{2} \geq 6+3 \mathrm{~K}^{2} r^{4}-6 \mathrm{~K} r^{4} \hat{\mu}^{2}+6 \hat{\mu}^{2} r^{2}-12 \mathrm{~K} r^{2}
> $$
>
> the critical point of this convex quantity $\mathrm{K}=\hat{\mu}^{2}+\frac{2}{r^{2}} \leq \mathrm{K}_{0}$, so the minimal value is at $\mathrm{K}_{0}$, furthermore:
>
> $$
> \frac{\mathrm{d}}{\mathrm{~d} r}\left(6+3 \mathrm{~K}_{0}^{2} r^{4}-6 \mathrm{~K}_{0} r^{4} \hat{\mu}^{2}+6 \hat{\mu}^{2} r^{2}-12 \mathrm{~K}_{0} r^{2}\right) \geq 0 \Longleftrightarrow r^{2} \geq \frac{2 \mathrm{~K}_{0}-\hat{\mu}^{2}}{\mathrm{~K}_{0}^{2}-2 \mathrm{~K}_{0} \hat{\mu}^{2}},
> $$
>
> which is true for $r \geq r_{\star \star}:=\sqrt{3} r_{\star}$, and we can finally check a purely numerical inequality:
>
> $$
> 6+3 \mathrm{~K}_{0}^{2} r^{4}-6 \mathrm{~K}_{0} r^{4} \hat{\mu}^{2}+6 \hat{\mu}^{2} r^{2}-12 \mathrm{~K}_{0} r^{2} \geq 6+3 \mathrm{~K}_{0}^{2} r_{\star \star}^{4}-6 \mathrm{~K}_{0} r_{\star \star}^{4} \hat{\mu}^{2}+6 \hat{\mu}^{2} r_{\star \star}^{2}-12 \mathrm{~K}_{0} r_{\star \star}^{2} \geq 0 .
> $$
>
> We are thus left to prove that, for all admissible K, u,
>
> $$
> 1+\frac{1}{2} \mathrm{~K}^{2} r^{2}|u|^{2} \geq e^{\mathrm{K}|u|^{2}}, \text { i.e. } 1+\frac{1}{2} \mu^{2} r^{2} \geq e^{\frac{\mu^{2}}{\mathrm{~K}}}
> $$
>
> which again boils down to an explicit computation: the worst case for K is at $\mathrm{K}=\mathrm{K}_{0}$, and the quantity $1+\frac{1}{2} \mu^{2} r^{2}-e^{\frac{\mu^{2}}{\mathrm{~K}_{0}}}$ is concave in $\mu^{2}$, vanishes at $\mu^{2}=0$, so it remains to check that:
>
> $$
> 1+\frac{1}{2} \hat{\mu}^{2} r^{2}-e^{\frac{\hat{\mu}^{2}}{\mathrm{~K}_{0}}} \geq 0
> $$
>
> which is true with our choices $\bar{\alpha}=0.552\left(\right.$ and $\left.\mathrm{K}_{0}=\frac{\pi}{\bar{\alpha}}\right), \hat{\mu}=1.5$. $\square$



Lemma C. $13\left(\frac{\pi}{\alpha}|u|\right.$ large $)$. Assume that $u, \alpha$ are such that:

$$
\frac{\pi}{\alpha}|u| \geq \hat{\mu}:=1.5
$$

Then (C.32) holds.

Proof. We follow a similar strategy as for the proof of Lemma C.5. Returning to the situation shown in Figure 3, we now focus on the contributions of $s_{5}$ and $s_{4}$ together. The first key observation is that, taking $\theta \in\left[0, \frac{\pi}{6}\right]$ as in Figure 3, we have both $\pi-\theta$ and $\pi+\frac{\pi}{3}-\theta$ in $\left[\pi-\frac{\pi}{3}, \pi+\frac{\pi}{3}\right]$, hence:

$$
s_{4} \cdot u \leq-\frac{1}{2} r|u|, \quad s_{5} \cdot u \leq-\frac{1}{2} r|u| .
$$

The contributions from $s_{4}$ and $s_{5}$ are thus bounded below by:

$$
\left|\left(s_{5}+u\right) \cdot v\right|^{2} e^{-\frac{\pi}{\alpha}\left|s_{5}+u\right|^{2}}+\left|\left(s_{4}+u\right) \cdot v\right|^{2} e^{-\frac{\pi}{\alpha}\left|s_{4}+u\right|^{2}} \geq\left(\left|\left(s_{5}+u\right) \cdot v\right|^{2}+\left|\left(s_{4}+u\right) \cdot v\right|^{2}\right) e^{-\frac{\pi}{\alpha} r^{2}-\frac{\pi}{\alpha}|u|^{2}+\frac{\pi}{\alpha} r|u|},
$$

and to get (C.32) it suffices to prove:

$$
\left(\left|\left(s_{5}+u\right) \cdot v\right|^{2}+\left|\left(s_{4}+u\right) \cdot v\right|^{2}\right) e^{\frac{\pi}{\alpha}\left(r|u|-|u|^{2}\right)} \geq 3 r^{2} .
$$

Claim C.14. We have

$$
\left|\left(s_{5}+u\right) \cdot v\right|^{2}+\left|\left(s_{4}+u\right) \cdot v\right|^{2} \geq r^{2}\left(\frac{1}{2}-\frac{3|u|^{2}}{r^{2}}\right)
$$

> [!proof]- Proof
> Write $v=(\cos \phi, \sin \phi)$. Expanding the squares, using that $\left(s_{5}+s_{4}\right) \cdot v=\sqrt{3} r \cos \left(\pi+\frac{\pi}{6}-\phi\right)$ (see Figure 3), and that $(u \cdot v) \geq-|u|$, we get:
>
> $$
> \begin{aligned}
> & \left|\left(s_{5}+u\right) \cdot v\right|^{2}+\left|\left(s_{4}+u\right) \cdot v\right|^{2}=r^{2}\left(\cos ^{2}(\pi-\phi)+\cos ^{2}\left(\pi+\frac{\pi}{3}-\phi\right)\right)+2\left(\left(s_{5}+s_{4}\right) \cdot v\right)(u \cdot v)+2|u \cdot v|^{2} \\
> \geq & r^{2}\left(\cos ^{2}(\phi)+\cos ^{2}\left(\phi-\frac{\pi}{3}\right)\right)-2 \sqrt{3}|u| r\left|\cos \left(\phi-\frac{\pi}{6}\right)\right|=r^{2}\left(\frac{1}{2}+\cos ^{2}\left(\phi-\frac{\pi}{6}\right)\right)-2 \sqrt{3}|u| r\left|\cos \left(\phi-\frac{\pi}{6}\right)\right| .
> \end{aligned}
> $$
>
> The minimum of $c \mapsto r^{2}\left(\frac{1}{2}+c^{2}\right)-2 \sqrt{3}|u| r c$ for $c \in[0,1]$ is $\frac{r^{2}}{2}-3|u|^{2}$. $\square$



In order to get (C.33), it remains to show that:

$$
\left(\frac{1}{2}-\frac{3|u|^{2}}{r^{2}}\right) e^{\frac{\pi}{\alpha}\left(r|u|-|u|^{2}\right)} \geq 3 .
$$

The worst possibility for $r$ is the smallest one, namely $r=r_{\star \star}:=\sqrt{3} r_{\star}$. Let

$$
\mathrm{F}(\alpha, \rho):=\left(\frac{1}{2}-\frac{\rho^{2}}{r_{\star}^{2}}\right) e^{\frac{\pi}{\alpha}\left(\sqrt{3} r_{\star} \rho-\rho^{2}\right)} .
$$

A direct computation shows that for fixed $\alpha, \log \mathrm{F}(\alpha, \cdot)$ is strictly concave in $\rho$ and thus attains its minimum at the endpoints of the admissible interval defined by the conditions $\frac{\pi}{\alpha} \rho \geq \hat{\mu}$ and $\rho \leq \frac{r_{\star}}{\sqrt{3}}$, i.e. at $\rho=\frac{\hat{\mu} \alpha}{\pi}$ or at $\rho=\frac{r_{\star}}{\sqrt{3}}$. With our choices of $\bar{\alpha}=0.552, \hat{\mu}=1.5$, we have on the one hand:

$$
\mathrm{F}\left(\alpha, \frac{r_{\star}}{\sqrt{3}}\right) \geq \mathrm{F}\left(\bar{\alpha}, \frac{r_{\star}}{\sqrt{3}}\right)=\frac{1}{6} e^{\frac{\pi}{\bar{\alpha}} \frac{4}{3 \sqrt{3}}}>3,
$$

and on the other hand:

$$
\mathrm{F}\left(\alpha, \frac{\hat{\mu} \alpha}{\pi}\right)=\left(\frac{1}{2}-\frac{\hat{\mu}^{2} \alpha^{2}}{\pi^{2} r_{\star}^{2}}\right) e^{\sqrt{3} r_{\star} \hat{\mu}-\frac{\hat{\mu}^{2} \alpha}{\pi}} \geq\left(\frac{1}{2}-\frac{\hat{\mu}^{2} \bar{\alpha}^{2}}{\pi^{2} r_{\star}^{2}}\right) e^{\sqrt{3} r_{\star} \hat{\mu}-\frac{\hat{\mu}^{2} \bar{\alpha}}{\pi}}>3 .
$$

$\square$

| $\mathrm{A}_{2}$ | The hexagonal lattice (of density 1). |
|:---|:---|
| $\mathcal{H}$ | Fundamental domain (Voronoi cell) of $\mathrm{A}_{2}$. |
| $\widehat{\mathrm{A}}_{2}$ | The reciprocal lattice of $\mathrm{A}_{2}$. |
| $\Omega$ | Fundamental domain of $\widehat{\mathrm{A}}_{2}$ (Pontryagin dual). |
| $S^{\star}$ | The first shell (6 nearest neighbors) of $\mathrm{A}_{2}$. |
| $r_{\star}$ | Minimal distance of $\mathrm{A}_{2}, \sqrt{2 / \sqrt{3}}$. |
| $r_{\star \star}$ | The second smallest non-zero distance, $r_{\star} \sqrt{3}$. |
| c.m.s.d. | Completely monotonic function of square distance. |
| $\Phi_{\alpha}$ | Gaussian potential, $r \mapsto e^{-\pi \alpha r^{2}}$. |
| $\mathrm{G}_{\alpha}(x)$ | Gaussian function on $\mathbb{R}^{2}, \mathrm{G}_{\alpha}(x)=\Phi_{\alpha}(|x|)$. |
| $\mathrm{W}_{f}$ | Bernstein measure for a c.m.s.d. function $f$. |
| $\mathrm{E}_{f}(\mathrm{X})$ | The $f$-energy per point of X. |
| $\mathrm{E}_{\alpha}(\mathrm{X})$ | The $\Phi_{\alpha}$-energy of X. |
| p | A perturbation map $\mathbf{p}: \mathrm{A}_{2} \rightarrow \mathbb{R}^{2}$. |
| $\mathrm{A}_{2}+\mathbf{p}$ | The perturbed lattice configuration. |
| $\|\mathbf{p}\|$ | Size of the perturbation, $\sup _{x}|\mathbf{p}(x)|$. |
| $\mathrm{Q}_{x}$ | Probability measure of relative displacements. |
| $\mathrm{C}_{x}$ | Covariance matrix of relative displacements. |
| $\mathrm{R}_{x}$ | Autocorrelation matrix of the perturbation field. |
| FS(p) | First-Shell size of $\mathbf{p}, \sum_{x \in S^{\star}} \int|u|^{2} d \mathrm{Q}_{x}$. |
| $\widehat{\mathrm{R}}$ | The $\mathrm{S}_{2}^{+}$-valued spectral measure of p. |
| $\tau \widehat{\mathrm{R}}$ | The trace measure $\widehat{\mathrm{R}}^{11}+\widehat{\mathrm{R}}^{22}$. |
| $\widehat{\mathrm{R}}^{\prime}$ | The trace derivative, $d \widehat{\mathrm{R}} / d \tau \widehat{\mathrm{R}}$. |
| SM(p) | Spectral Measure size of $\mathbf{p}, \operatorname{tr}\left(\int|\omega|^{2} d \widehat{\mathrm{R}}\right)$. |
| $\Psi_{\alpha, v}(u)$ | Auxiliary lattice sum $\sum|(x+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|x+u|^{2}}$. |
| $\Psi_{\alpha, v}^{\star}(u)$ | Contribution to $\Psi_{\alpha, v}(u)$ from $S^{\star} \cup\{0\}$. |
| $\alpha_{\dagger}$ | Threshold $\alpha$ separating large/small regimes. |
| $\bar{\alpha}$ | Numerical constant, 0.552. |
| $\mu_{\star}$ | Numerical constant, 2.73. |
| $\hat{\mu}$ | Numerical constant, 1.5. |

Table 1: Table of Notations and Constants

## References

- [BF23] L. Bétermin and M. Faulhuber. Maximal theta functions universal optimality of the hexagonal lattice for Madelung-like lattice energies. J. Anal. Math., 149(1):307-341, 2023.

- [BL15] X. Blanc and M. Lewin. The crystallization conjecture: a review. EMS Surv. Math. Sci., 2(2):255-306, 2015.

- [CK07] H. Cohn and A. Kumar. Universally optimal distribution of points on spheres. J. Amer. Math. Soc., 20(1):99-148, 2007.

- [CKM ${ }^{+} 22$ ] H. Cohn, A. Kumar, S. Miller, D. Radchenko, and M. Viazovska. Universal optimality of the $E_{8}$ and Leech lattices and interpolation formulas. Ann. Math., 196(3):983-1082, 2022.

- [CS12] R. Coulangeon and A. Schürmann. Energy minimization, periodic sets and spherical designs. Int. Math. Res. Not., 2012(4):829-848, 2012.

- [CS22] R. Coulangeon and A. Schürmann. Erratum: Energy minimization, periodic sets, and spherical designs. Int. Math. Res. Not., 2022(4):3198-3200, 2022.

- [Fal69] P. Falb. On a theorem of Bochner. Publ. Math. IHÉS, 36:59-67, 1969.

- [FSZ24] M. Faulhuber, I. Shafkulovska, and I. Zlotnikov. A note on energy minimization in dimension 2. Proc. Am. Math. Soc, Series B, 11(57):664-679, 2024.

- [FV17] S. Friedli and Y. Velenik. Statistical mechanics of lattice systems: a concrete mathematical introduction. Cambridge University Press, 2017.

- [Gru00] P. Gruber. In many cases optimal configurations are almost regular hexagonal. Rend. Circ. Mat. Palermo (2), 65:121-145, 2000.

- [HT25] D. Hardin and N. Tenpas. Universally optimal periodic configurations in the plane. Discrete Analysis, 22, 2025.

- [Kim11] D. P. Kimsey. Matrix-valued moment problems. PhD thesis, Drexel University, 2011.

- [Mon88] H. L. Montgomery. Minimal theta functions. Glasg. Math. J., 30(1):75-85, 1988.

- [Ros64] Milton Rosenberg. The square-integrability of matrix-valued functions with respect to a non-negative Hermitian measure. Duke Math. J., 31(1):291-298, 1964.

- [SS12] E. Sandier and S. Serfaty. From the Ginzburg-Landau model to vortex lattice problems. Commun. Math. Phys., 313:635-743, 2012.

- [Sti76] F. H. Stillinger. Phase transitions in the Gaussian core system. The Journal of Chemical Physics, 65(10):3968-3974, 1976.

- [Tao07] T. Tao. Fourier analysis on abelian groups. https://www.math.ucla.edu/ tao/247b.1.07w/notes9.pdf, 032007.

- [Wil72] C. H. Wilcox. Measurable eigenvectors for Hermitian matrix-valued polynomials. Journal of Mathematical Analysis and Applications, 40(1):12-19, 1972.
