---
title: "A note on energy minimization in dimension 2"
author: ["Markus Faulhuber", "Irina Shafkulovska", "Ilia Zlotnikov"]
---

Markus Faulhuber · Irina Shafkulovska · Ilia Zlotnikov

[原版 PDF](source.pdf) · [全部论文](../../../library.md)

> [!abstract] Abstract
> Proving the universal optimality of the hexagonal lattice is one of the big open challenges of nowadays mathematics. We show that the hexagonal lattice outperforms certain "natural" classes of periodic configurations. Also, we rule out the option that the canonical non-lattice rival - the honeycomb - has lower energy than the hexagonal lattice at any scale.

## 1. Problems and results

### 1.1. Energy minimization and universal optimality

For a periodic set $\Gamma$ in $\mathbb{R}^{d}$ and a potential function $p: \mathbb{R}_{+} \rightarrow \mathbb{R}$ we consider the quantity

$$
E_{p}(\Gamma)=\lim _{R \rightarrow \infty} \frac{1}{\left|\Gamma \cap B_{R}^{d}(0)\right|} \sum_{\substack{\gamma, \gamma^{\prime} \in \Gamma \cap B_{R}^{d}(0) \\ \gamma \neq \gamma^{\prime}}} p\left(\left|\gamma-\gamma^{\prime}\right|\right),
$$

where $B_{R}^{d}(0)$ is the ball of radius $R$ centered at 0 in $\mathbb{R}^{d}$. The above quantity is the energy of $\Gamma$. The density of $\Gamma$ gives the average number of points per unit volume and is given by

$$
\rho(\Gamma)=\lim _{R \rightarrow \infty} \frac{\left|\Gamma \cap B_{R}^{d}(0)\right|}{\operatorname{vol}\left(B_{R}^{d}(0)\right)} .
$$

Throughout this work, we will assume that $\rho(\Gamma)$ is fixed. As we consider periodic configurations, we can write $\Gamma$ as a finite union of translates of a lattice $\Lambda \subseteq \mathbb{R}^{d}$;

$$
\Gamma=\bigcup_{j=1}^{J} \Lambda+x_{j} \quad \text { with } \quad x_{j}-x_{k} \notin \Lambda \quad \text { for all } j \neq k .
$$

A lattice is always assumed to be full-rank. The energy is invariant under shifts;

$$
E_{p}(\Gamma)=E_{p}(\Gamma+x), \quad x \in \mathbb{R}^{d} .
$$

Due to the special structure of $\Gamma$ we can re-write the energy in the following way

$$
E_{p}(\Gamma)=\frac{1}{J} \sum_{j, k=1}^{J} \sum_{\lambda \in \Lambda \backslash\left\{x_{j}-x_{k}\right\}} p\left(\left|\lambda+x_{j}-x_{k}\right|\right) .
$$

The goal is to minimize (1.1) subject to $\Gamma$ (density fixed). In accordance with Cohn and Kumar \[7\] (see also \[8\]) we introduce universal optimality in the following way.

Definition (Universal optimality). Among all periodic configurations $\Gamma \subset \mathbb{R}^{d}$ of fixed density, we say $\Gamma_{\alpha}$ is a ground state of (1.1) if for a fixed $\alpha>0$

$$
E_{\phi_{\alpha}}\left(\Gamma_{\alpha}\right) \leq E_{\phi_{\alpha}}(\Gamma), \quad \text { where } \quad \phi_{\alpha}(r)=e^{-\alpha r^{2}}, r \in \mathbb{R}_{+} .
$$

A periodic configuration $\Gamma_{0}$ is universally optimal if it is a ground state for all $\alpha>0$;

$$
E_{\phi_{\alpha}}\left(\Gamma_{0}\right) \leq E_{\phi_{\alpha}}(\Gamma), \quad \forall \alpha>0 .
$$

> [!note]- Source note
> NuHAG, Faculty of Mathematics, University of Vienna Oskar-Morgenstern-Platz 1, 1090 Vienna, Austria 2020 Mathematics Subject Classification. 52C25, 74G65. Key words and phrases. energy minimization, periodic configuration, universal optimality. This work was supported by the Austrian Science Fund (FWF) grant P33217.

### 1.2. Results

In this work, we will prove that at all scales the hexagonal lattice $\Lambda_{2}$ has lower energy than the honeycomb structure. Given the fact that we already know that no other lattice can beat $\Lambda_{2}$ \[17\], the honeycomb structure was the most natural rival. We will also exclude the class of tensor periodic structures having lower energy than $\Lambda_{2}$ by reducing the dimension of the problem and exploiting universal optimality of the scaled integers \[7\]. Also, we pose the problem of distributing 3 points in the unit square (considered periodically) so that they minimize energy.

**Theorem 1.1**. For any fixed $\alpha>0$ and fixed density 1 (and hence any fixed density) the hexagonal lattice $\Lambda_{2}$ has a smaller energy than the honeycomb structure $\Gamma_{\mathrm{O}}$;

$$
E_{\phi_{\alpha}}\left(\Lambda_{2}\right)<E_{\phi_{\alpha}}\left(\Gamma_{\circ}\right), \quad \forall \alpha>0 .
$$

**Theorem 1.2**. We denote the Cartesian tensor of 1-d periodic configurations by

$$
\Gamma_{\times}=\underset{l=1}{\stackrel{d}{\times}} \Gamma_{l}, \quad \Gamma_{l} \text { a periodic configuration in } \mathbb{R} \text {. }
$$

Denote by $\Gamma_{\otimes}$ the minimizing configuration of the energy among periodic configurations of type (1.2). Then, for any fixed $\alpha>0$, we have $E_{\phi_{\alpha}}\left(\Gamma_{\otimes}\right) \leq E_{\phi_{\alpha}}\left(\Gamma_{\times}\right)$with equality if and only if $\Gamma_{l}$ is equispaced for all $l=1, \ldots, d$. In other words, $\Gamma_{\otimes}$ is a (cuboid-shaped) lattice. Moreover, for any fixed density $\rho>0$, the cubic lattice $\rho^{-1 / d} \mathbb{Z}^{d}$ is universally optimal among all periodic configurations of type (1.2).

**Corollary 1.3**. In dimension 2, consider the set of lattices, the set of Cartesian tensor configurations and the set of unions of two shifted rectangular or hexagonal lattices. We denote these sets, respectively, by

$$
\begin{aligned}
\boldsymbol{\Lambda} & =\left\{\Lambda \subset \mathbb{R}^{2} \mid \Lambda \text { a lattice }\right\}, \quad \boldsymbol{\Gamma}_{\times}=\left\{\Gamma \subset \mathbb{R}^{2} \mid \Gamma \text { as in (1.2) }\right\} \\
\boldsymbol{\Gamma}_{x} & =\left\{\Gamma \subset \mathbb{R}^{2} \mid \Gamma=\Lambda \cup(\Lambda+x), \Lambda \in\left\{\left(a \mathbb{Z} \times a^{-1} \mathbb{Z}\right), \Lambda_{2}\right\}, a>0, x \in \mathbb{R}^{2}\right\},
\end{aligned}
$$

We denote the union of these sets by

$$
\boldsymbol{\Xi}=\boldsymbol{\Lambda} \cup \boldsymbol{\Gamma}_{\times} \cup \boldsymbol{\Gamma}_{x} .
$$

For any fixed $\alpha>0$ and for any fixed density $\rho>0$, the hexagonal lattice $\rho^{-1 / 2} \Lambda_{2}$ is the unique minimizer among periodic configurations from the set $\boldsymbol{\Xi}$;

$$
E_{\phi_{\alpha}}\left(\rho^{-1 / 2} \Lambda_{2}\right) \leq E_{\phi_{\alpha}}(\Gamma), \quad \Gamma \in \boldsymbol{\Xi} .
$$

In other words, the hexagonal lattice $\Lambda_{2}$ is universally optimal in $\boldsymbol{\Xi}$.

**Remark**. We also derive a minimality result for the hexagonal lattice in the set

$$
\begin{aligned}
\boldsymbol{\Gamma}_{x, x^{*}}=\left\{\Gamma \subset \mathbb{R}^{2} \mid \Gamma\right. & =\Lambda \cup(\Lambda+x) \cup\left(\Lambda+x^{*}\right), \\
x & \left.\in[0,1]^{2}, x^{*}=(1,1)-x, \Lambda \in\left\{\mathbb{Z}^{2}, \Lambda_{2}\right\}\right\} .
\end{aligned}
$$

For $\Lambda_{2}$ the result is not too interesting as the optimal configuration is a scaled version of $\Lambda_{2}$. For $\mathbb{Z}^{2}$, we prove that the pair $x_{0}=(1 / 3,1 / 3)$ and $x_{0}^{*}=(2 / 3,2 / 3)$ as well as the pair $\widetilde{x}_{0}=(1 / 3,2 / 3)$ and $\widetilde{x}_{0}^{*}=(2 / 3,1 / 3)$ are always critical points.

The optimality of $\Lambda_{2}$ among lattices already follows from the seminal work of Montgomery \[17\]. Corollary 1.3 provides more evidence for the widely conjectured universal optimality of the hexagonal lattice $\Lambda_{2}$. Recently, it was noted by Coulangeon and Schürmann \[12\] that their proof of the hexagonal lattice being a local minimizer within the set of periodic configurations \[11\] unfortunately contains a non-repairable flaw. There is practically no doubt on the correctness of their statement, after all the hexagonal lattice is conjectured to be the unique global minimizer among periodic configurations. However, to the best of our knowledge, the status of universal optimality of the hexagonal lattice has been set back to the result of Montgomery \[17\] from 1988. In this note, we now extend the currently known result by enlarging the set of configurations within which the hexagonal lattice is optimal.

Universal optimality is a rare property and so far it was only proved to exist in dimensions 1, 8, and 24. Moreover, it provably fails for lattices in dimensions 3, 5, 6, and 7 (cf. \[7, Sec. 9\]). The reason is quite simple to state: to be universally optimal a lattice needs to solve the sphere packing problem, which can be derived as a limiting case of energy minimization. Among lattices, the optimal sphere packing solutions in the named dimensions are known \[10, Table 1.1\]. By the Poisson summation formula, one can then prove that if a lattice is optimal for a parameter $\alpha$ (density fixed to 1), then its dual lattice is optimal for the parameter $1 / \alpha$. As none of the optimal sphere packing lattices in the named dimensions are self-dual (up to scaling), they cannot be universally optimal. For a general potential, the circumstance that at different densities different configurations are energy-minimizing is called phase transition. Now, universal optimality includes the statement that phase transition cannot happen for completely monotone potentials.

The integer lattice $\Lambda_{1}$, the hexagonal lattice $\Lambda_{2}$ ( $\mathrm{A}_{2}$-root lattice), the $\mathrm{D}_{4}$ root lattice $\Lambda_{4}$, the $\mathrm{E}_{8}$ root lattice $\Lambda_{8}$ and the Leech lattice $\Lambda_{24}$ are self-dual (up to scaling). Here, we used the $\Lambda_{d}$ notation of \[10, Table 1.2\]. It was proven by Cohn and Kumar that the (scaled) integer lattice is universally optimal in dimension 1 \[7\]. Recently, Cohn, Kumar, Miller, Radchenko, and Viazovska \[8\] proved universal optimality of $\Lambda_{8}$ and $\Lambda_{24}$. In dimension 4, numerical evidence was provided by Cohn, Kumar, and Schürmann \[9\] that $\Lambda_{4}$ may be universally optimal as well.

## 2. Notation

We are interested in the case when the potential is a Gaussian of width $\alpha$, i.e.,

$$
\phi_{\alpha}(r)=e^{-\alpha r^{2}}, \quad r \in \mathbb{R}_{+}, \alpha>0 .
$$

The Fourier transform of a (suitable) function $f$ is given by

$$
\mathcal{F} f(\omega)=\int_{\mathbb{R}^{d}} f(t) e^{-2 \pi i \omega \cdot t} d t
$$

The dot • denotes the Euclidean inner product of two vectors (always seen as column vectors). The Poisson summation formula for a lattice $\Lambda$ with dual lattice $\Lambda^{\perp}$ reads

$$
\sum_{\lambda \in \Lambda} f(\lambda+x)=\frac{1}{\operatorname{vol}\left(\mathbb{R}^{d} / \Lambda\right)} \sum_{\lambda^{\perp} \in \Lambda^{\perp}} \mathcal{F} f\left(\lambda^{\perp}\right) e^{2 \pi i \lambda^{\perp} \cdot x} .
$$

Recall that the behavior of the Gaussian under the Fourier transform is

$$
\mathcal{F} \phi_{\pi \alpha}=\alpha^{-1 / 2} \phi_{\pi / \alpha} .
$$

Since the additional factor $\pi$ is most often not relevant for our results we generally omit it. When it becomes important in a specific calculation we will explicitly write it. Moreover, fixing the density to 1 is not a restriction and we may choose any other fixed density. For brevity, we demonstrate this for a lattice $\Lambda=\rho^{-d / 2} \Lambda_{0} \subset \mathbb{R}^{d}$ of density $\rho$, where $\Lambda_{0}$ has density 1 . For all $\alpha>0$ we have

$$
E_{\phi_{\alpha}}(\Lambda)=E_{\phi_{\alpha}}\left(\rho^{-d / 2} \Lambda_{0}\right)=\sum_{\lambda \in \rho^{-d / 2} \Lambda_{0}} e^{-\alpha|\lambda|^{2}}=\sum_{\lambda \in \Lambda_{0}} e^{-\frac{\alpha}{\rho^{d}}|\lambda|^{2}}=E_{\phi_{\alpha / \rho^{d}}}\left(\Lambda_{0}\right) .
$$

As the results shall hold for all $\alpha>0$, we can choose any density we like and hide it in the exponent of the Gaussian. So, if a result holds for one fixed density and all $\alpha$, then it already holds for all densities (and all $\alpha$ ). In the sequel, we set $E(\Gamma)=E_{\phi_{\alpha}}(\Gamma)$ to simplify notation. Moreover, we will identify configurations which only differ by rotation or reflection (as they have the same energy). We write

$$
\Gamma \cong \widetilde{\Gamma} \quad \text { if there exists an orthogonal matrix } \mathcal{Q} \text { such that } \quad \Gamma=\mathcal{Q} \widetilde{\Gamma} \text {. }
$$

So, most often, explicit co-ordinates are not relevant but for some specific situations picking a certain lattice basis simplifies calculations. To this end, we note that we prefer the hexagonal lattice to be written as (recall that we use column vectors)

$$
\Lambda_{2}=\sqrt{\frac{2}{\sqrt{3}}}\left(\begin{array}{cc}
1 & \frac{1}{2} \\
0 & \frac{\sqrt{3}}{2}
\end{array}\right) \mathbb{Z}^{2} .
$$

## 3. Auxiliary results

### 3.1. Jacobi theta function

We will need a result on Jacobi theta functions in the sequel. For argument $z \in \mathbb{C}$ and parameter $\tau \in \mathbb{H}=\{z \in \mathbb{C} \mid \Im(z)>0\}$, denote the classical Jacobi theta-3 function by

$$
\vartheta_{3}(z ; \tau)=\sum_{k \in \mathbb{Z}} e^{\pi i \tau k^{2}} e^{2 \pi i k z} .
$$

It has a product representation known as the Jacobi triple product \[18\], \[19\];

$$
\begin{aligned}
\vartheta_{3}(z ; \tau) & =\prod_{k \geq 1}\left(1-e^{2 k \pi i \tau}\right)\left(1+e^{(2 k-1) \pi i \tau} e^{2 \pi i z}\right)\left(1+e^{(2 k-1) \pi i \tau} e^{-2 \pi i z}\right) \\
& =\prod_{k \geq 1}\left(1-e^{2 k \pi i \tau}\right)\left(1+2 e^{(2 k-1) \pi i \tau} \cos (2 \pi z)+e^{2(2 k-1) \pi i \tau}\right) .
\end{aligned}
$$

As we will only need the real-valued version of $\vartheta_{3}$, we set

$$
\theta_{3}(x, \alpha)=\vartheta_{3}(x, i \alpha), \quad x \in \mathbb{R}, \alpha>0 .
$$

**Lemma 3.1**. Let $\alpha>0$ be fixed. Then,

$$
\theta_{3}(0 ; \alpha) \geq \theta_{3}(x ; \alpha) \geq \theta_{3}\left(\frac{1}{2} ; \alpha\right),
$$

with equality if and only if $x \in \mathbb{Z}$ for the first and $x \in \mathbb{Z}+\frac{1}{2}$ for the second inequality.

> [!proof]- Proof
> The proof follows easily from the product representation and the fact that $\cos (2 \pi x)$ assumes its maximum for $x \in \mathbb{Z}$ and its minimum for $x \in \mathbb{Z}+\frac{1}{2}$. $\square$



This fact has already been noted and used by Janssen in his work on Gabor frame bounds \[16\]. A finer analysis of the behavior of $\theta_{3}(x ; \alpha)$ has been carried out by Montgomery \[17\].

### 3.2. The result of Cohn and Kumar

In dimension 1, the considered energy minimization problem was completely settled by Cohn and Kumar \[7\]. Their result shows that at any density the scaled integers are universally optimal in dimension 1.

**Theorem 3.2** (Cohn and Kumar, 2007). Among all periodic configurations of the form $\Gamma=$ $\bigcup_{k=1}^{N} \delta \mathbb{Z}+x_{k}$ of fixed density, with $x_{k} \in[0 ; \delta), x_{k} \neq x_{j}$ for $k \neq j$

$$
E(\Gamma)=\frac{1}{N} \sum_{j, k=1}^{N} \sum_{\ell \in \mathbb{Z}} \phi_{\alpha}\left(\left|\ell+x_{k}-x_{j}\right|\right)
$$

is minimal if and only if $x_{k}=\frac{k-1}{N}+x$ for a global shift $x \in \mathbb{R}$, i.e., $\Gamma$ is equispaced. The term universally optimal refers to the fact that the result for the Gaussian function $\phi_{\alpha}$ implies that the same holds for any completely monotone function of squared distance. A function $f: \mathbb{R}_{+} \rightarrow \mathbb{R}_{+}$is completely monotone if and only if

$$
(-1)^{k} f^{(k)}(r) \geq 0 \quad \text { for all } k \in \mathbb{N} .
$$

By the Bernstein-Widder theorem (\[2\], \[20\]) any completely monotone function can also be written as the Laplace transform of a non-negative Borel measure $\mu$.

**Theorem 3.3** (Bernstein-Widder, 1928/1941). Let $f$ be completely monotone. Then there exists a non-negative Borel measure $\mu_{f}$ such that

$$
f(r)=\int_{0}^{\infty} e^{-\alpha r} d \mu_{f}(\alpha)
$$

It follows that, for any dimension $d$, if a configuration is optimal for the Gaussian $\phi_{\alpha}$ for all $\alpha>0$, then it is also optimal for all completely monotone potential functions $p$ of squared distance:

$$
\frac{1}{N} \sum_{j, k=1}^{N} \sum_{\lambda \in \Lambda \backslash\{0\}} p\left(\left|\lambda+x_{j}-x_{k}\right|^{2}\right)=\frac{1}{N} \sum_{j, k=1}^{N} \sum_{\lambda \in \Lambda \backslash\{0\}} \int_{0}^{\infty} e^{-\alpha\left|\lambda+x_{j}-x_{k}\right|^{2}} d \mu_{p}(\alpha)
$$

$$
=\frac{1}{N} \int_{0}^{\infty}\left(\sum_{j, k=1}^{N} \sum_{\lambda \in \Lambda \backslash\{0\}} e^{-\alpha\left|\lambda+x_{j}-x_{k}\right|^{2}}\right) d \mu_{p}(\alpha)
$$

Note that, by Bernstein \[2, Thm. 9.16\], the above integral is indeed convergent and the interchange of summation and integration is justified by monotone convergence: the potential is an increasing limit of weighted sums of Gaussians (cf. \[8, Sec. 1\]).

### 3.3. The result of Montgomery

In dimension 2, the energy minimization problem is solved among lattices by the result of Montgomery \[17\]. To the best of our knowledge, this is the best available result in dimension 2 after the appearance of \[12\]. Before stating the result, we introduce the following (theta-like) function:

$$
f_{\Gamma}(x ; \alpha)=\sum_{\gamma \in \Gamma} \phi_{\alpha}(|x-\gamma|)=\sum_{\gamma \in \Gamma} e^{-\alpha|x-\gamma|^{2}}, \quad \alpha>0 .
$$

We will often write $f_{\Gamma}(x)$ instead of $f_{\Gamma}(x ; \alpha)$ if we do not need a specific $\alpha$.

**Theorem 3.4** (Montgomery, 1988). For all $\alpha>0$ and among all lattices of any fixed density, the following inequality (for lattice theta functions) holds

$$
f_{\Lambda}(0) \geq f_{\Lambda_{2}}(0), \quad \forall \alpha>0,
$$

with equality if and only if $\Lambda$ is the hexagonal lattice $\Lambda_{2}$. As the energy of a lattice $\Lambda$ can be written as $E_{\phi_{\alpha}}(\Lambda)=f_{\Lambda}(0)-1$, we see that Montgomery’s result implies energy minimization for the Gaussian. By Theorem 3.3, the same holds for completely monotone potentials of squared distance.

## 4. Proofs

### 4.1. Proof of Theorem 1.2.

> [!proof]- Proof of Theorem 1
> 2. If $\Gamma_{\times}$is as in (1.2), i.e., it is the Cartesian product of 1-dimensional periodic configurations $\Gamma_{l}, l=1, \ldots d$, then it can be described as
>
> $$
> \Gamma_{\times}=\bigcup_{l=1}^{d} \bigcup_{j_{l}=1}^{J_{l}} \delta \mathbb{Z}^{d}+\left(x_{1, j_{1}}, x_{2, j_{2}}, \ldots, x_{d, j_{d}}\right),
> $$
>
> where $\delta=\operatorname{diag}\left(\delta_{1}, \ldots, \delta_{d}\right)$ denotes the diagonal matrix with entries $\delta_{1}, \ldots, \delta_{d}$. Using the factorization properties of the exponential function, the energy (1.1) for $\Gamma_{\times}$can be written as follows:
>
> $$
> \begin{aligned}
> E\left(\Gamma_{\times}\right) & =\frac{1}{\prod_{m=1}^{d} J_{m}} \sum_{l=1}^{d} \sum_{j_{l}, k_{l}=1}^{J_{l}} \sum_{\lambda \in \mathbb{Z}^{d} \backslash\{0\}} \phi_{\alpha}\left(\left|\delta \lambda+\left(x_{1, j_{1}}-x_{1, k_{1}}, \ldots, x_{d, j_{d}}-x_{d, k_{d}}\right)\right|\right) \\
> & =\frac{1}{\prod_{m=1}^{d} J_{m}} \sum_{l=1}^{d} \sum_{j_{l}, k_{l}=1}^{J_{l}} \sum_{\lambda \in \mathbb{Z}^{d} \backslash\{0\}} \prod_{m=1}^{d} \phi_{\alpha}\left(\left|\delta_{m} \lambda_{m}+x_{m, j_{m}}-x_{m, k_{m}}\right|\right) \\
> & =\prod_{m=1}^{d}\left(\frac{1}{J_{m}} \sum_{j_{m}, k_{m}=1}^{J_{m}} \sum_{\lambda \in \mathbb{Z} \backslash\{0\}} \phi_{\alpha}\left(\left|\delta_{m} \lambda+x_{m, j_{m}}-x_{m, k_{m}}\right|\right)\right) .
> \end{aligned}
> $$
>
> This shows that the problem reduces to finding the optimal point configuration in each coordinate, i.e, we can refer to the one-dimensional solution. By the result of Cohn and Kumar \[7\] (Theorem 3.2) it follows that the optimal solutions need to be equispaced in each of the $\Gamma_{l}$, i.e., it has to be a cuboid-shaped lattice of the form
>
> $$
> \Lambda_{\beta}=\beta_{1} \mathbb{Z} \times \ldots \times \beta_{d} \mathbb{Z},
> $$
>
> with $\beta_{m}=\delta_{m} / J_{m}, m=1, \ldots, d$. For the lattice $\Lambda_{\beta}$, the energy for the Gaussian potential can be written as a product of Jacobi theta functions:
>
> $$
> E\left(\Lambda_{\beta}\right)=\prod_{j=1}^{d} \sum_{k \in \mathbb{Z}} e^{-\alpha \beta_{j}^{2} k^{2}}-1=\prod_{j=1}^{d} \theta_{3}\left(0 ; \frac{\alpha \beta_{j}^{2}}{\pi}\right)-1, \quad \alpha>0 .
> $$
>
> It was also proven by Montgomery \[17\] (see also \[6\], \[15\]) that the above product is minimal if and only if $\beta_{1}=\ldots=\beta_{d}$, when $\prod_{k=1}^{d} \beta_{k}$ is fixed. $\square$



### 4.2. The union of 2 lattices

Lattices are the simplest periodic structures. The next natural step is to consider the union of two lattices in $\mathbb{R}^{d}$;

$$
\Gamma=\Lambda \cup(\Lambda+x), \quad x \notin \Lambda .
$$

This already turns out to be tricky very quickly as, in general, it is awfully difficult to determine the shift (which depends on $\left(d^{2}+d-2\right) / 2$ lattice parameters and $\alpha$ ) of the second lattice which minimizes the energy of the configuration.

### 4.2.1. The union of two cuboid-shaped lattices

The simplest case for the union of 2 lattices is the following: let $\Lambda=\delta \mathbb{Z}^{d}$, where $\delta=\operatorname{diag}\left(\delta_{1}, \ldots, \delta_{d}\right)$. Consider the periodic configuration of the following form:

$$
\Gamma_{x}=\Lambda \cup(\Lambda+\delta x), \quad x \notin \mathbb{Z}^{d} .
$$

Then, as we will show, the energy of the system can be written as

$$
E\left(\Gamma_{x}\right)=E(\Lambda)+f_{\Lambda}(x),
$$

where $f_{\Lambda}(x)$ is defined as in (3.1). Equation (4.2) actually holds for any lattice, not only cuboid-shaped ones. For a lattice of type (4.1), it follows from the behavior of $f_{\Lambda}$ and Lemma 3.1 (cf. 17, Lemma 1\]) that

$$
E\left(\Gamma_{x}\right) \geq E(\Lambda)+f_{\Lambda}\left(\delta \frac{\mathbf{1}}{\mathbf{2}}\right), \quad \frac{\mathbf{1}}{\mathbf{2}}=\left(\frac{1}{2}, \ldots, \frac{1}{2}\right)
$$

with equality being attained if and only if $x \in \frac{\mathbf{1}}{\mathbf{2}}+\mathbb{Z}^{d}$, as we will now show.

**Proposition 4.1**. Let $\Gamma_{x}$ be defined as in (4.1). The energy of $\Gamma_{x}$ is given by (4.2) and is minimal if and only if $x \in \frac{\mathbf{1}}{\mathbf{2}}+\mathbb{Z}^{d}$. Hence, the minimizer is a lattice.

> [!proof]- Proof
> First, allow $\Lambda$ to be any lattice. Set $\Gamma_{x}=\Lambda \cup(\Lambda+x), x_{1}=0$ and $x_{2}=x \notin \Lambda$. Note that $f_{\Lambda}(x)=f_{\Lambda}(-x)$ for any lattice $\Lambda$. Then, we can write the energy as
>
> $$
> \begin{aligned}
> E\left(\Gamma_{x}\right) & =\frac{1}{2} \sum_{\gamma, \gamma^{\prime} \in \Gamma_{x}} e^{-\alpha\left|\gamma-\gamma^{\prime}\right|^{2}}-1=\frac{1}{2} \sum_{j, k=1}^{2} \sum_{\lambda \in \Lambda} e^{-\alpha\left|\lambda+x_{j}-x_{k}\right|^{2}}-1 \\
> & =\sum_{\lambda \in \Lambda} e^{-\alpha|\lambda|^{2}}-1+\sum_{\lambda \in \Lambda} e^{-\alpha|\lambda+x|^{2}}=E(\Lambda)+\sum_{\lambda \in \Lambda} e^{-\alpha|\lambda+x|^{2}} \\
> & =E(\Lambda)+f_{\Lambda}(x)
> \end{aligned}
> $$
>
> Due to the special structure of $\Lambda=\delta \mathbb{Z}^{d}$, we can write the energy as
>
> $$
> E\left(\Gamma_{x}\right)=E(\Lambda)+\prod_{k=1}^{d} \sum_{n \in \mathbb{Z}} e^{-\alpha \delta_{k}^{2}\left(n+x_{k}\right)^{2}}=E(\Lambda)+\prod_{k=1}^{d} \sqrt{\frac{\pi}{\alpha \delta_{k}^{2}}} \theta_{3}\left(x_{k} ; \frac{\pi}{\alpha \delta_{k}^{2}}\right) .
> $$
>
> For the second equality, we used the Poisson summation formula. Now, we can use Lemma 3.1 to see that $E\left(\Gamma_{x}\right)$ is minimal if and only if $x \in \frac{\mathbf{1}}{\mathbf{2}}+\mathbb{Z}^{d}$. $\square$



### 4.2.2. The union of two hexagonal lattices

As the hexagonal lattice is outstanding in the set of 2-dimensional lattices, we consider periodic configurations of the form

$$
\Gamma_{2}(x)=\Lambda_{2} \cup\left(\Lambda_{2}+x\right) .
$$

Shifting $\Lambda_{2}$ by a deep hole $x_{0}$ gives the so-called honeycomb structure (see Figure 1)

$$
\Gamma_{\circ}=\Lambda_{2} \cup\left(\Lambda_{2}+x_{0}\right) .
$$

Coordinates of a deep hole (cf. \[10, Chap. 1\]) in the hexagonal lattice are given by

![Figure 1](<https://cdn.mathpix.com/cropped/9cffe60c-90e2-4938-b287-5d3dc46ccfbf-07.jpg?height=696&width=1483&top_left_y=740&top_left_x=306>)

Figure 1. Union of two hexagonal lattices by an arbitrary shift (left) and a shift by a deep hole (right). A deep hole is the center of a fundamental triangle and we have two deep holes in a fundamental parallelogram. The resulting configuration is known as the honeycomb structure, which is not a lattice.

$$
x_{0}=\sqrt{\frac{2}{\sqrt{3}}}\left(\begin{array}{cc}
1 & \frac{1}{2} \\
0 & \frac{\sqrt{3}}{2}
\end{array}\right)\binom{k+\frac{m}{3}}{l+\frac{m}{3}}, \quad k, l \in \mathbb{Z}, m \in\{1,2\} .
$$

**Proposition 4.2**. Among all configurations $\Gamma_{2}(x)$ of the form (4.3), the honeycomb structure $\Gamma_{\circ}$ is the unique minimizer of $E\left(\Gamma_{2}(x)\right)$.

> [!proof]- Proof
> The proof requires a result of Baernstein \[1\] on the minimal temperature of the heat kernel on the hexagonal flat torus $\mathbb{R}^{2} / \Lambda_{2}$. It states that
>
> $$
> f_{\Lambda_{2}}(x)=\sum_{\lambda \in \Lambda_{2}} e^{-\alpha|\lambda+x|^{2}} \geq \sum_{\lambda \in \Lambda_{2}} e^{-\alpha\left|\lambda+x_{0}\right|^{2}}=f_{\Lambda_{2}}\left(x_{0}\right),
> $$
>
> with equality if and only if $x$ is another deep hole of $\Lambda_{2}$. The result now follows as
>
> $$
> E\left(\Gamma_{2}(x)\right)=E\left(\Lambda_{2}\right)+f_{\Lambda_{2}}(x) \geq E\left(\Lambda_{2}\right)+f_{\Lambda_{2}}\left(x_{0}\right)=E\left(\Gamma_{\bigcirc}\right) .
> $$
>
> $\square$



We remark that the hexagonal lattice cannot be written as a union of two shifted hexagonal lattices. Regarding the conjectured universal optimality of the hexagonal lattice, the honeycomb $\Gamma_{\mathrm{O}}$ is probably the most outstanding rival in the set of periodic configurations which is not a lattice. We will now prove that, scaled to unit density, the honeycomb structure cannot beat the hexagonal lattice $\Lambda_{2}$. 4.3. Proof of Theorem 1.1. We start by proving properties of two auxiliary functions. These will be used for refined convexity estimates of the energy. \![\](https://cdn.mathpix.com/cropped/9cffe60c-90e2-4938-b287-5d3dc46ccfbf-08.jpg?height=436&width=1244&top_left_y=421&top_left_x=508)

Figure 2. The auxiliary functions $g(s)$ and $h(s)$.

**Lemma 4.3**. The following estimates hold:

$$
g(s)<0 \quad \text { for } 2<s<\infty \quad \text { and } \quad h(s)<0 \quad \text { for } 6<s<\infty .
$$

> [!proof]- Proof
> We start with the inequality for $g$. Setting $t=e^{-s / 3}$, it suffices to verify
>
> $$
> -t^{6}+2 t^{3}-t^{2}<0 \quad \text { for } t \in\left(0, e^{-2 / 3}\right) .
> $$
>
> Note that for $0<t \leq e^{-2 / 3}<1$ we have
>
> $$
> -1<t^{3}+t^{2}+t-1<e^{-2}+e^{-4 / 3}+e^{-2 / 3}-1<-0.087 .
> $$
>
> Therefore, since
>
> $$
> -t^{6}+2 t^{3}-t^{2}=-t^{2}(t-1)\left(t^{3}+t^{2}+t-1\right),
> $$
>
> we get the required inequality for $g$. For the function $h$, we set $t=e^{-s / 2}$ and verify
>
> $$
> -3 t^{3}+4 t^{2}-t<0 \quad \text { for } t \in\left(0, e^{-3}\right) .
> $$
>
> Since $\left(0, e^{-3}\right) \subset(0,1 / 3)$ we obtain
>
> $$
> -3 t^{3}+4 t^{2}-t=-t(1-t)(1-3 t)<0 .
> $$
>
> $\square$



> [!proof]- Proof of Theorem 1
> 1. This time we write the energies with $\pi$ in the exponent;
>
> $$
> \begin{aligned}
> E_{\phi_{\pi \alpha}}\left(\Lambda_{2}\right) & =\sum_{k, l \in \mathbb{Z}} e^{-\frac{2}{\sqrt{3}} \pi \alpha\left(k^{2}+k l+l^{2}\right)}-1, \\
> E_{\phi_{\pi \alpha}}\left(\Gamma_{\bigcirc}\right) & =E_{\phi_{\pi \alpha}}\left(\sqrt{2} \Lambda_{2}\right)+\sum_{\lambda \in \Lambda_{2}} e^{-\pi(2 \alpha)\left|\lambda+x_{0}\right|^{2}} \\
> & =E_{\phi_{\pi \alpha}}\left(\sqrt{2} \Lambda_{2}\right)+\frac{1}{2 \alpha} \sum_{\lambda \in \Lambda_{2}} e^{-\frac{\pi}{2 \alpha}|\lambda|^{2}} e^{2 \pi i \sigma\left(\lambda, x_{0}\right)} .
> \end{aligned}
> $$
>
> For the last equality, we used the symplectic version of the Poisson summation formula. This is a nice bookkeeping trick in dimension 2 (see \[4, Sec. 1.1\], \[5, App. B\], \[14, Sec. 4.4\]) as the dual lattice is replaced by a 90 degrees rotated version called the adjoint lattice $\Lambda^{\circ}$. In particular, in dimension 2 any lattice (of density 1) is its own adjoint (up to scaling for density other than 1). This also requires a change of variables in the complex exponential. The Euclidean inner product $\lambda \cdot x$ is replaced by the skew-symmetric form $\sigma(\lambda, x)$;
>
> $$
> \sigma(\lambda, x)=\lambda \cdot J x, \quad \text { where } \quad \lambda, x \in \mathbb{R}^{2}, J=\left(\begin{array}{rr}
> 0 & -1 \\
> 1 & 0
> \end{array}\right), \quad \Lambda^{\circ}=J \Lambda^{\perp} .
> $$
>
> Now we can use the cubic AGM of Borwein and Borwein \[3\] to write the (symplectic) Fourier series in terms of the energy on scaled hexagonal lattices. For the sake of self-containment, we present necessary parts from \[3\]. For $|q|<1, \zeta_{3}^{3}=1, \zeta_{3} \neq 1$ set
>
> $$
> a(q)=\sum_{k, l \in \mathbb{Z}} q^{k^{2}+k l+l^{2}}, \quad b(q)=\sum_{k, l \in \mathbb{Z}} q^{k^{2}+k l+l^{2}} \zeta_{3}^{k-l}, \quad \text { then } \quad 3 a\left(q^{3}\right)=a(q)+2 b(q) .
> $$
>
> At this point, we also refer to \[14\] for some geometric explanations. By using the above equation, which is the arithmetic part of the cubic AGM, we get
>
> $$
> \begin{aligned}
> E_{\phi_{\pi \alpha}}\left(\Gamma_{\circ}\right) & =E_{\phi_{\pi \alpha}}\left(\sqrt{2} \Lambda_{2}\right)+\frac{1}{4 \alpha}\left(3\left(E_{\phi_{3 \pi /(2 \alpha)}}\left(\Lambda_{2}\right)+1\right)-\left(E_{\phi_{\pi /(2 \alpha)}}\left(\Lambda_{2}\right)+1\right)\right) \\
> & =E_{\phi_{\pi \alpha}}\left(\sqrt{2} \Lambda_{2}\right)+\frac{1}{2}\left(\left(E_{\phi_{(2 \alpha) \pi / 3}}\left(\Lambda_{2}\right)+1\right)-\left(E_{\phi_{(2 \alpha) \pi}}\left(\Lambda_{2}\right)+1\right)\right) \\
> & =E_{\phi_{\pi \alpha}}\left(\sqrt{2} \Lambda_{2}\right)+\frac{1}{2}\left(E_{\phi_{\alpha \pi}}\left(\sqrt{2 / 3} \Lambda_{2}\right)-E_{\phi_{\alpha \pi}}\left(\sqrt{2} \Lambda_{2}\right)\right) \\
> & =\frac{1}{2}\left(E_{\phi_{\pi \alpha}}\left(\sqrt{2} \Lambda_{2}\right)+E_{\phi_{\alpha \pi}}\left(\sqrt{2 / 3} \Lambda_{2}\right)\right),
> \end{aligned}
> $$
>
> where we used the Poisson summation formula in the second step and the "density trick" from (2.1) in the third step. We need to show that, for all $\alpha>0$, we have
>
> $$
> E_{\phi_{\alpha \pi}}\left(\Lambda_{2}\right)<\frac{1}{2}\left(E_{\phi_{\pi \alpha}}\left(\sqrt{2} \Lambda_{2}\right)+E_{\phi_{\alpha \pi}}\left(\sqrt{2 / 3} \Lambda_{2}\right)\right),
> $$
>
> which by the Poisson summation formula is equivalent to
>
> $$
> E_{\phi_{\pi / \alpha}}\left(\Lambda_{2}\right)<\frac{1}{2}\left(\frac{1}{2} E_{\phi_{\pi / \alpha}}\left(\sqrt{1 / 2} \Lambda_{2}\right)+\frac{3}{2} E_{\phi_{\pi / \alpha}}\left(\sqrt{3 / 2} \Lambda_{2}\right)\right) .
> $$
>
> So, the hexagonal lattice $\Lambda_{2}$ of density 1 has smaller energy than a weighted average of its scaled versions of density $1 / 2$ and $3 / 2$. This is almost a consequence of the convexity of the energy in $\alpha$, but not quite. Writing out the formulas, one sees that we need a kind of convexity result in $1 / \alpha$. We proceed by comparing terms where the quadratic form $k^{2}+k l+l^{2}$ is constant in inequalities (4.7) and (4.8). Observe that the inequality in (4.7) can be rewritten as
>
> $$
> \sum_{(k, l) \in \mathbb{Z}^{2} \backslash\{(0,0)\}} g\left(\frac{2 \pi \alpha}{\sqrt{3}}\left(k^{2}+k l+l^{2}\right)\right)<0,
> $$
>
> where $f$ is defined as in (4.5) and the inequality in (4.8) is equivalent to
>
> $$
> \sum_{(k, l) \in \mathbb{Z}^{2} \backslash\{(0,0)\}} h\left(\frac{2 \pi}{\sqrt{3} \alpha}\left(k^{2}+k l+l^{2}\right)\right)<0,
> $$
>
> where $g$ is defined as in (4.6). It clearly suffices to prove that each summand is negative to conclude the claim. We make two case distinctions.
>
> Case 1: $\alpha \geq \frac{\sqrt{3}}{\pi}$. In this case, for all $(k, l) \in \mathbb{Z}^{2} \backslash\{(0,0)\}$ we have
>
> $$
> \frac{2 \pi \alpha}{\sqrt{3}}\left(k^{2}+k l+l^{2}\right) \geq \frac{2 \pi}{\sqrt{3}} \cdot \frac{\sqrt{3}}{\pi}=2,
> $$
>
> so by Lemma 4.3, the inequality (4.9) holds for all $\alpha \geq \frac{\sqrt{3}}{\pi}$. Case 2: $\alpha \leq \frac{\sqrt{3}}{\pi}$. In this case,
>
> $$
> \frac{2 \pi}{\sqrt{3} \alpha}\left(k^{2}+k l+l^{2}\right) \geq \frac{2 \pi}{\sqrt{3}} \cdot \frac{\pi}{\sqrt{3}}=\frac{2 \pi^{2}}{3}>6,
> $$
>
> so by Lemma 4.3, the inequality (4.10) holds for all $\alpha \leq \frac{\sqrt{3}}{\pi}$. In combination, this means that (4.7) and (4.8) hold for all $\alpha>0$. $\square$



> [!proof]- Proof of Corollary 1
> 3. The proof is just accumulating existing and derived results. - The set $\boldsymbol{\Lambda}$ : by Theorem 3.4, $\Lambda_{2}$ is optimal in $\boldsymbol{\Lambda}$ for all $\alpha>0$. - The set $\boldsymbol{\Gamma}_{\times}$: by Theorem 1.2, which is a consequence of Theorem 3.2, we know that the optimal structure in the set $\boldsymbol{\Gamma}_{\times}$needs to be a rectangular lattice. Among these, the square lattice yields the smallest energy (\[17\], see also \[15\]) and by Theorem 3.4 the hexagonal lattice has smaller energy. - The set $\boldsymbol{\Gamma}_{2}$ : let $\Gamma_{x}$ be the union of two rectangular lattices as in (4.1). For $x_{0}=\delta \frac{\mathbf{1}}{\mathbf{2}}$, it is not hard to see that $\Gamma_{x_{0}}$ is a lattice
>
> $$
> \Gamma_{x_{0}}=\delta \mathbb{Z}^{2} \cup \delta\left(\mathbb{Z}^{2}+\frac{\mathbf{1}}{\mathbf{2}}\right)=\left(\begin{array}{cc}
> \delta_{1} & \frac{\delta_{1}}{2} \\
> 0 & \frac{\delta_{2}}{2}
> \end{array}\right) \mathbb{Z}^{2} .
> $$
>
> By Theorem 3.4 the hexagonal lattice minimizes energy among lattices and by Proposition 4.1, the minimizing configuration $\Gamma_{x}$ needs to be the lattice $\Gamma_{x_{0}}$. The hexagonal lattice can be written as a union of two rectangular lattices with $\delta_{2} / \delta_{1}=\sqrt{3}$. Now let $\Gamma_{2}(x)$ be the union of two hexagonal lattices. By Proposition 4.2, the optimal structure is the honeycomb $\Gamma_{\circ}$ and by Theorem 1.1, it has higher energy than the hexagonal lattice $\Lambda_{2}$ for all $\alpha>0$. $\square$



### 4.4. Union of 3 lattices

Analyzing the union of 3 arbitrary lattices is a too challenging endeavor for this note. So we will focus on some particular cases. Note that the union of 3 hexagonal lattices, i.e., $\Lambda_{2} \cup\left(\Lambda_{2}+x\right) \cup\left(\Lambda_{2}+y\right)$ does not produce too many interesting results: the optimal shifts are the deep holes $x=x_{0}$ and $y=-x_{0}$ defined by (4.4). This means that the optimal configuration of 3 shifted hexagonal lattices is again a hexagonal lattice (of thrice the density). Therefore, we will concentrate on the union of 3 square lattices. In this case, the problem becomes surprisingly challenging. The energy of the set

$$
\Gamma_{x, y}=\mathbb{Z}^{2} \cup\left(\mathbb{Z}^{2}+x\right) \cup\left(\mathbb{Z}^{2}+y\right)
$$

is, for $x=\left(x_{1}, x_{2}\right), y=\left(y_{1}, y_{2}\right)$ and $f(x)=f_{\mathbb{Z}}(x ; \alpha)$ ( $f_{\mathbb{Z}}$ defined by (3.1)), given by

$$
E_{\phi_{\alpha \pi}}\left(\Gamma_{x, y}\right)=f(0)^{2}+\frac{2}{3}\left(f\left(x_{1}\right) f\left(x_{2}\right)+f\left(y_{1}\right) f\left(y_{2}\right)+f\left(x_{1}-y_{1}\right) f\left(x_{2}-y_{2}\right)\right)-1 .
$$

Thus, it suffices to determine the minimizers $(x, y) \in[0,1]^{2}$ of the objective function

$$
F(x, y)=f\left(x_{1}\right) f\left(x_{2}\right)+f\left(y_{1}\right) f\left(y_{2}\right)+f\left(x_{1}-y_{1}\right) f\left(x_{2}-y_{2}\right) .
$$

The critical points of $F$ are the solutions to the system of equations

$$
\begin{aligned}
f^{\prime}\left(x_{1}\right) f\left(x_{2}\right) & =-f^{\prime}\left(x_{1}-y_{1}\right) f\left(x_{2}-y_{2}\right), & & f\left(x_{1}\right) f^{\prime}\left(x_{2}\right)=-f\left(x_{1}-y_{1}\right) f^{\prime}\left(x_{2}-y_{2}\right), \\
f^{\prime}\left(y_{1}\right) f\left(y_{2}\right) & =f^{\prime}\left(x_{1}-y_{1}\right) f\left(x_{2}-y_{2}\right), & & f\left(y_{1}\right) f^{\prime}\left(y_{2}\right)=f\left(x_{1}-y_{1}\right) f^{\prime}\left(x_{2}-y_{2}\right) .
\end{aligned}
$$

Adding the two left as well as the two right equations, we see that

$$
f^{\prime}\left(y_{1}\right) f\left(y_{2}\right)=-f^{\prime}\left(x_{1}\right) f\left(x_{2}\right) \quad \text { and } \quad f\left(y_{1}\right) f^{\prime}\left(y_{2}\right)=-f\left(x_{1}\right) f^{\prime}\left(x_{2}\right) .
$$

Since $f(x)=f(-x)$, we have $f^{\prime}(x)=-f^{\prime}(-x)$ and a trivial solution of the equations in (4.12) is clearly given by $x=-y$. This prompted us to restrict to configurations of type $\Gamma_{x,-x}$. Note that the solutions of (4.12) are periodic with respect to $\mathbb{Z}^{2}$. So we may assume $x \in[0,1]^{2}$ and to stay in the unit square, instead of $-x$, we use the solution $x^{*}=(1,1)-x$. The remaining restrictions are then given by

$$
f^{\prime}\left(x_{1}\right) f\left(x_{2}\right)+f^{\prime}\left(2 x_{1}\right) f\left(2 x_{2}\right)=0 \quad \text { and } \quad f\left(x_{1}\right) f^{\prime}\left(x_{2}\right)+f\left(2 x_{1}\right) f^{\prime}\left(2 x_{2}\right)=0 .
$$

Due to symmetry and periodicity, solutions are given by the pairs

$$
x_{0}=\left(\frac{1}{3}, \frac{1}{3}\right) \quad \text { and } \quad x_{0}^{*}=\left(\frac{2}{3}, \frac{2}{3}\right) \quad \text { or by } \quad \widetilde{x}_{0}=\left(\frac{1}{3}, \frac{2}{3}\right) \quad \text { and } \quad \widetilde{x}_{0}^{*}=\left(\frac{2}{3}, \frac{1}{3}\right) .
$$

Thus, it is worthwhile to examine the energy of

$$
\Gamma_{x_{0}, x_{0}^{*}}=\mathbb{Z}^{2} \cup\left(x_{0}+\mathbb{Z}^{2}\right) \cup\left(x_{0}^{*}+\mathbb{Z}^{2}\right) \cong \Gamma_{\widetilde{x}_{0}, \widetilde{x}_{0}^{*}} .
$$

### 4.4.1. Open problem

Is it true that (by periodicity $x, y \in[0,1]^{2}$ ) the configuration minimizing $E\left(\Gamma_{x, y}\right)$ in (4.11) shows the symmetry $y=x^{*}=(1,1)-x$ ? Assume that it indeed does. Then the pairs $x_{0}, x_{0}^{*}$, and $\widetilde{x}_{0}, \widetilde{x}_{0}^{*}$ always yield critical configurations. What are other critical configurations? Take, e.g., $\alpha=3.5, z=(1 / 4,1 / 2)$ and $z^{*}=(1,1)-z$ (note that $\Gamma_{z, z^{*}}$ is not critical). Using Mathematica \[21\] and its built-in function EllipticTheta (which can be evaluated to any precision), we get

$$
E_{\phi_{3.5 \pi}}\left(\Gamma_{z, z^{*}}\right) \approx 0.17159<0.18279 \approx E_{\phi_{3.5 \pi}}\left(\Gamma_{x_{0}, x_{0}^{*}}\right) .
$$

### 4.4.2. Asymptotic solution for small parameters

We are now assuming that $y=x^{*}$. If $\alpha$ tends to 0, then we can prove that the only solutions in $[0,1]^{2} \times[0,1]^{2}$ are indeed the pairs $\left(x_{0}, x_{0}^{*}\right)$ or $\left(\widetilde{x}_{0}, \widetilde{x}_{0}^{*}\right)$. We start with an auxiliary result for $f(x)=f_{\mathbb{Z}}(x ; \alpha)$.

**Lemma 4.4**. We define the following functions for $\alpha>0$.

$$
g(\alpha)=\left\{\begin{array}{ll}
\alpha^{-\frac{1}{2}}\left(1-\frac{22002}{11000} e^{-\frac{\pi}{\alpha}}\right) & \alpha<1, \\
2 e^{-\frac{\pi \alpha}{4}} & 1 \leq \alpha .
\end{array} \quad h(\alpha)= \begin{cases}\alpha^{-\frac{1}{2}}\left(1+\frac{22002}{11000} e^{-\frac{\pi}{\alpha}}\right) & \alpha<1, \\
1+\frac{22002}{11000} e^{-\pi \alpha} & 1 \leq \alpha .\end{cases}\right.
$$

Then, for any $x \in \mathbb{R}$ the following inequality is true: $g(\alpha) \leq f_{\mathbb{Z}}(x ; \alpha) \leq h(\alpha)$.

> [!proof]- Proof
> As we have $f_{\mathbb{Z}}(1 / 2 ; \alpha) \leq f_{\mathbb{Z}}(x ; \alpha) \leq f_{\mathbb{Z}}(0 ; \alpha)$ (Lemma 3.1), it suffices to show the estimates for $x=1 / 2$ and $x=0$, respectively. We distinguish two cases: $(\alpha \geq 1)$ : For the upper estimate, we have
>
> $$
> \begin{aligned}
> f_{\mathbb{Z}}(0 ; \alpha) & =1+2 \sum_{k \geq 1} e^{-\pi \alpha k^{2}} \leq 1+2 e^{-\pi \alpha} \sum_{k \geq 1} e^{-\pi\left(k^{2}-1\right)} \leq 1+2 e^{-\pi \alpha}\left(1+\sum_{k \geq 3} e^{-\pi k}\right) \\
> & =1+2 e^{-\pi \alpha}\left(1+\frac{e^{-3 \pi}}{1-e^{-\pi}}\right) \leq 1+2 e^{-\pi \alpha}\left(1+\frac{1}{11000}\right) .
> \end{aligned}
> $$
>
> As a lower estimate we simply use the leading term(s);
>
> $$
> f_{\mathbb{Z}}\left(\frac{1}{2} ; \alpha\right)=2 \sum_{k \geq 1} e^{-\pi \alpha(k-1 / 2)^{2}} \geq 2 e^{-\frac{\pi \alpha}{4}} .
> $$
>
> $(\alpha<1)$ : We use the Poisson summation formula and the fact from above that $\frac{e^{-3 \pi}}{1-e^{-\pi}} \leq \frac{1}{11000}$. We start with the upper estimate:
>
> $$
> \begin{aligned}
> \sqrt{\alpha} f_{\mathbb{Z}}(0 ; \alpha) & =1+2 \sum_{k \geq 1} e^{-\frac{\pi}{\alpha} k^{2}} \leq 1+2 e^{-\frac{\pi}{\alpha}} \sum_{k \geq 1} e^{-\frac{\pi}{\alpha}\left(k^{2}-1\right)} \\
> & \leq 1+2 e^{-\frac{\pi}{\alpha}}\left(1+\sum_{k \geq 3} e^{-\pi k}\right) \leq 1+\frac{22002}{11000} e^{-\frac{\pi}{\alpha}}
> \end{aligned}
> $$
>
> For the lower estimate we obtain
>
> $$
> \sqrt{\alpha} f_{\mathbb{Z}}\left(\frac{1}{2} ; \alpha\right)=1+2 \sum_{k \geq 1}(-1)^{k} e^{-\frac{\pi}{\alpha} k^{2}} 2 \geq 1-2 e^{-\frac{\pi}{\alpha}}\left(1+\sum_{k \geq 3} e^{-\pi k}\right) \geq 1-\frac{22002}{11000} e^{-\frac{\pi}{\alpha}} .
> $$
>
> $\square$



Setting (again) $f(x)=f_{\mathbb{Z}}(x ; \alpha)$, we analyze $f^{\prime}(x)$ to find solutions for (4.13). Using $\sqrt{\alpha} f(x)=$ $\theta_{3}(x ; 1 / \alpha)$, we get a triple product representation for $f$ (cf. \[17\]);

$$
\sqrt{\alpha} f(x)=\prod_{k \geq 1}\left(1-e^{-2 k \pi / \alpha}\right)\left(1+2 e^{-(2 k-1) \pi / \alpha} \cos (2 \pi x)+e^{-2(2 k-1) \pi / \alpha}\right) .
$$

For the derivative with respect to $x$ we introduce the function $Q(x ; \alpha)$ from \[17\]:

$$
\begin{aligned}
Q(x ; \alpha)=4 \pi \sum_{l \geq 1} & \left(1-e^{-2 \pi l \alpha}\right) e^{-(2 l-1) \pi \alpha} \\
& \times \prod_{\substack{k \geq 1 \\
k \neq l}}\left(1-e^{-2 \pi k \alpha}\right)\left(1+2 e^{-(2 k-1) \pi \alpha} \cos (2 \pi x)+e^{-2(2 k-1) \pi \alpha}\right) .
\end{aligned}
$$

The function $f^{\prime}(x)$ then satisfies

$$
\sqrt{\alpha} f^{\prime}(x)=-\sin (2 \pi x) Q\left(x ; \frac{1}{\alpha}\right) .
$$

The function $Q(x ; \alpha)$ was analyzed in detail by Montgomery \[17, Lem. 1\]: it is 1-periodic, even, positive, strictly decreasing on (0, 1/2) and strictly increasing on (1/2, 1). In particular, it assumes global maxima in $\mathbb{Z}$ and global minima in $\mathbb{Z}+1 / 2$. Moreover, we have the following estimates obtained by Montgomery \[17, Lem. 2\].

**Lemma 4.5**. We define the following functions for $\alpha>0$.

$$
A(\alpha)=\left\{\begin{array}{ll}
\alpha^{-3 / 2} e^{-\pi /(4 \alpha)}, & \alpha<1, \\
\left(1-\frac{1}{3000}\right) 4 \pi e^{-\pi \alpha}, & 1 \leq \alpha .
\end{array} \quad B(\alpha)= \begin{cases}\alpha^{-3 / 2}, & \alpha<1, \\
\left(1+\frac{1}{3000}\right) 4 \pi e^{-\pi \alpha}, & 1 \leq \alpha .\end{cases}\right.
$$

Then, for all $x$ the following estimates hold true: $A(\alpha) \leq Q(x ; \alpha) \leq B(\alpha)$. We use the factorization $\sqrt{\alpha} f^{\prime}(x)=-\sin (2 \pi x) Q(x ; 1 / \alpha)$ to find common points of the curves $c_{1}$ and $c_{2}$ (see Figure 3) to have solutions to (4.13):

$$
c_{1}: \frac{-f\left(x_{2}\right)}{f\left(2 x_{2}\right)}=2 \cos \left(2 \pi x_{1}\right) \frac{Q\left(2 x_{1}, \frac{1}{\alpha}\right)}{Q\left(x_{1}, \frac{1}{\alpha}\right)} \text { and } c_{2}: \frac{-f\left(x_{1}\right)}{f\left(2 x_{1}\right)}=2 \cos \left(2 \pi x_{2}\right) \frac{Q\left(2 x_{2}, \frac{1}{\alpha}\right)}{Q\left(x_{2}, \frac{1}{\alpha}\right)} .
$$

![Figure 1](<https://cdn.mathpix.com/cropped/9cffe60c-90e2-4938-b287-5d3dc46ccfbf-12.jpg?height=395&width=1444&top_left_y=796&top_left_x=317>)

Figure 3. $c_{1}$ : 一, and $c_{2}:---$, in $[0,1]^{2}$. For most $\alpha$ we find four points of intersection, except for some $\alpha$ around 3.5. Plots created with Mathematica \[21\].

( $\alpha \rightarrow 0$ ): Let us analyze the case when $\alpha$ is asymptotically 0. By Lemma 4.4 and Lemma 4.5. we conclude that for all $x \in \mathbb{R}$ we have

$$
-\frac{f(x)}{f(2 x)} \asymp-1 \quad \text { and } \quad 2 \cos (2 \pi x) \frac{Q\left(2 x, \frac{1}{\alpha}\right)}{Q\left(x, \frac{1}{\alpha}\right)} \asymp 2 \cos (2 \pi x) .
$$

as $\alpha$ tends to 0. Hence, asymptotically we get the following curves:

$$
c_{1}:-1 \asymp 2 \cos \left(2 \pi x_{1}\right), \forall x_{2} \quad \text { and } \quad c_{2}:-1 \asymp 2 \cos \left(2 \pi x_{2}\right), \forall x_{1} .
$$

This proves that indeed, as $\alpha$ tends to 0, we only have the solutions $x_{0}$ and $x_{0}^{*}$ or the solutions $\widetilde{x}_{0}$ and $\widetilde{x}_{0}^{*}$ given by (4.14). ( $\alpha \rightarrow \infty$ ): For $\alpha$ going to infinity we are not able to describe the exact shape of the limiting curves $c_{1}$ and $c_{2}$ (which are rotations of one another) in the unit square. The numerics tell us that $c_{1}$ and $c_{2}$ consist of two closed curves (seen periodically). Also, for any $\alpha$ the points $\left(\frac{1}{3}, 0\right),\left(\frac{2}{3}, 0\right)$ are on $c_{1}$ and $\left(0, \frac{1}{3}\right),\left(0, \frac{2}{3}\right)$ are part of $c_{2}$.

### 4.4.3. Comparison

Note that $\Gamma_{x_{0}, x_{0}^{*}}$ is a lattice and so by Theorem 3.4 it has lower energy than the hexagonal lattice $\Lambda_{2}$. Scaling $\Gamma_{x_{0}, x_{0}^{*}}$ to unit density, we may write

$$
\Gamma_{x_{0}, x_{0}^{*}}=\sqrt{3}\left(\begin{array}{rr}
\frac{1}{3} & -\frac{1}{3} \\
\frac{1}{3} & \frac{2}{3}
\end{array}\right) \mathbb{Z}^{2} \cong \sqrt{\frac{2}{3}}\left(\begin{array}{cc}
1 & \frac{1}{2} \\
0 & \frac{3}{2}
\end{array}\right) \mathbb{Z}^{2},
$$

where the second version is a clockwise rotation of $\Gamma_{x_{0}, x_{0}^{*}}$ by 45 degrees. A question which arises is whether the square lattice $\mathbb{Z}^{2}$ may also have lower energy than $\Gamma_{x_{0}, x_{0}^{*}}$.

**Theorem 4.6**. For all $\alpha>0, \mathbb{Z}^{2}$ has lower energy than the configuration $\Gamma_{x_{0}, x_{0}^{*}}$.

> [!proof]- Proof
> The energy of $\Gamma_{x_{0}, x_{0}^{*}}$ can be estimated from below by
>
> $$
> E_{\phi_{\pi \alpha}}\left(\Gamma_{x_{0}, x_{0}^{*}}\right)=\sum_{k, l \in \mathbb{Z}} e^{-\frac{2 \pi \alpha}{3}\left(k^{2}+k l+\frac{5}{2} l^{2}\right)}-1 \geq 2 e^{-\frac{2 \pi \alpha}{3}} .
> $$
>
> By Lemma 4.4, for $\alpha \geq 1$, it suffices to show
>
> $$
> E_{\phi_{\pi \alpha}}\left(\mathbb{Z}^{2}\right)=f_{\mathbb{Z}}(0, \alpha)^{2}-1 \leq\left(1+\frac{22002}{11000} e^{-\pi \alpha}\right)^{2}-1<2 e^{-\frac{2 \pi \alpha}{3}} .
> $$
>
> By the change of variable $x=e^{-\frac{\pi \alpha}{3}}$, this reduces to showing for all $x \in\left(0, e^{-\frac{\pi}{3}}\right]$
>
> $$
> 0>\left(1+\frac{22002}{11000} x^{3}\right)^{2}-1-2 x^{2}=\frac{22002^{2}}{11000^{2}} x^{2}\left(x^{4}+2 \cdot \frac{11000}{22002} x-2 \cdot \frac{11000^{2}}{22002^{2}}\right) .
> $$
>
> Note that the quartic function in brackets is strictly monotonically increasing on the interval $\left(0, e^{-\frac{\pi}{3}}\right] \subseteq(0,0.4)$, so that we can estimate as follows:
>
> $$
> x^{4}+2 \cdot \frac{11000}{22002} x-2 \cdot \frac{11000^{2}}{22002^{2}} \leq 0.4^{4}+2 \cdot \frac{11000}{22002} \cdot 0.4-2 \cdot \frac{11000^{2}}{22002^{2}}<0.4^{4}+0.4-0.5<0 .
> $$
>
> This proves the claim for $\alpha \geq 1$. Since all lattices of unit density in $\mathbb{R}^{2}$ are symplectic and as 2-dimensional Gaussians are eigenfunctions of the symplectic Fourier transform (cf. \[13, Sec. 2.2\]), the case $\alpha<1$ follows by the symplectic Poisson summation formula. Combining the cases then gives the full result for all $\alpha>0$. $\square$



## References

- [1] A. Baernstein II. A minimum problem for heat kernels of flat tori. In Extremal Riemann surfaces (San Francisco, CA, 1995), volume 201 of Contemporary Mathematics, page 227-243. American Mathematical Society, Providence, RI, 1997.

- [2] S. N. Bernstein. Sur les fonctions absolument monotones. Acta Mathematica, 52:1-66, 1928.

- [3] J. M. Borwein and P. B. Borwein. A Cubic Counterpart of Jacobi’s Identity and the AGM. Transactions of the American Mathematical Society, 332(2):691-701, 1991.

- [4] L. Bétermin and M. Faulhuber. Maximal theta functions - Universal optimality of the hexagonal lattice for Madelung-like lattice energies. Journal d’Analyse Mathématique, 149:307-341, 2023.

- [5] L. Bétermin, M. Faulhuber, and S. Steinerberger. A variational principle for Gaussian lattice sums. arXiv preprint, 2110.06008, 2021.

- [6] L. Bétermin and M. Petrache. Dimension reduction techniques for the minimization of theta functions on lattices. Journal of Mathematical Physics, 58:071902, 2017.

- [7] H. Cohn and A. Kumar. Universally optimal distribution of points on spheres. Journal of the American Mathematical Society, 20(1):99-148, 2007.

- [8] H. Cohn, A. Kumar, S. D. Miller, D. Radchenko, and M. S. Viazovska. Universal optimality of $E_{8}$ and Leech lattices and interpolation formulas. Annals of Mathematics, 196(3):983-1082, 2022.

- [9] H. Cohn, A. Kumar, and A. Schuermann. Ground states and formal duality relations in the Gaussian core model. Physical Review E, 80:061116, 2009.

- [10] J. H. Conway and N. J. A. Sloane. Sphere Packings, Lattices and Groups, volume 290 of Grundlehren der Mathematischen Wissenschaften \[Fundamental Principles of Mathematical Sciences\]. Springer-Verlag, New York, 3. edition, 1998.

- [11] R. Coulangeon and A. Schürmann. Energy minimization, periodic sets and spherical designs. International Mathematics Research Notices, 4:829-848, 2012.

- [12] R. Coulangeon and A. Schürmann. Erratum: Energy Minimization, Periodic Sets, and Spherical Designs. International Mathematics Research Notices, 4:3198-3200, 2022.

- [13] M. Faulhuber. A short note on the frame set of odd functions. Bulletin of the Australian Mathematical Society, 98:481-493, 2018.

- [14] M. Faulhuber, A. Gumber, and I. Shafkulovska. The AGM of Gauss, Ramanujan’s corresponding theory, and spectral bounds of self-adjoint operators. arXiv preprint, 2022.

- [15] M. Faulhuber and S. Steinerberger. Optimal Gabor frame bounds for separable lattices and estimates for Jacobi theta functions. Journal of Mathematical Analysis and Applications, 445(1):407-422, 2017.

- [16] A. J. E. M. Janssen. Some Weyl-Heisenberg frame bound calculations. Indagationes Mathematicae, 7(2): 165-183, 1996.

- [17] H. L. Montgomery. Minimal theta functions. Glasgow Mathematical Journal, 30:75-85, 1988.

- [18] E. Stein and R. Shakarchi. Complex Analysis. Princeton University Press, 2003.

- [19] E. T. Whittaker and G. N. Watson. A Course of Modern Analysis. Cambridge University Press, reprinted edition, 1969.

- [20] D. V. Widder. The Laplace Transform. Princeton University Press, 1941.

- [21] Wolfram Research, Inc., Champaign, IL. Mathematica, Version 12-13, 2019-2021.
