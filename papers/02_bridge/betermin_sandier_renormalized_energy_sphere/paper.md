---
title: "Renormalized Energy and Asymptotic Expansion of Optimal Logarithmic Energy on the Sphere"
author: ["Laurent Bétermin", "Etienne Sandier"]
---

Laurent Bétermin · Etienne Sandier

[原版 PDF](source.pdf) · [全部论文](../../../library.md)

> [!abstract] Abstract
> We study the Hamiltonian of a two-dimensional log-gas with a confining potential $V$ satisfying the weak growth assumption - $V$ is of the same order than $2 \log \|x\|$ near infinity - considered by Hardy and Kuijlaars \[J. Approx. Theory, 170(0):44-58, 2013\]. We prove an asymptotic expansion, as the number $n$ of points goes to infinity, for the minimum of this Hamiltonian using the Gamma-Convergence method of Sandier and Serfaty \[24\]. We show that the asymptotic expansion as $n \rightarrow+\infty$ of the minimal logarithmic energy of $n$ points on the unit sphere in $\mathbb{R}^{3}$ has a term of order $n$ thus proving a long standing conjecture of Rakhmanov, Saff and Zhou \[Math. Res. Letters, 1:647-662, 1994\]. Finally we prove the equivalence between the conjecture of Brauchart, Hardin and Saff \[Contemp. Math., 578:31-61,2012\] about the value of this term and the conjecture of Sandier and Serfaty \[Comm. Math. Phys., 313(3):635-743, 2012\] about the minimality of the triangular lattice for a "renormalized energy" $W$ among configurations of fixed asymptotic density.

September 24, 2018

AMS Classification: Primary 52A40, 82B05 ; Secondary 41A60, 82B21, 31C20. Keywords: Coulomb gas ; Abrikosov lattices ; Triangular lattice ; Renormalized energy ; Crystallization ; Logarithmic energy ; Number theory ; Logarithmic potential theory ; Weak confinement ; Gamma-convergence ; Ginzburg-Landau ; Vortices.

## 1 Introduction

Let $\left(x_{1}, \ldots, x_{n}\right) \in\left(\mathbb{R}^{2}\right)^{n}$ be a configuration of $n$ points interacting through a logarithmic potential and confined by an external field $V$. The Hamiltonian of this system, also known as a Coulomb gas, is defined as

$$
w_{n}\left(x_{1}, \ldots, x_{n}\right):=-\sum_{i \neq j}^{n} \log \left|x_{i}-x_{j}\right|+n \sum_{i=1}^{n} V\left(x_{i}\right)
$$

where $|\cdot|$ is the Euclidean norm in $\mathbb{R}^{2}$. The minimization of $w_{n}$ is linked to the following classical problem of logarithmic potential theory: find a probability measure $\mu_{V}$ on $\mathbb{R}^{2}$ which minimizes

$$
I_{V}(\mu):=\iint_{\mathbb{R}^{2} \times \mathbb{R}^{2}}\left(\frac{V(x)}{2}+\frac{V(y)}{2}-\log |x-y|\right) d \mu(x) d \mu(y)
$$

amongst all probability measures $\mu$ on $\mathbb{R}^{2}$. This type of problem dates back to Gauss. More recent references are the thesis of Frostman \[12\] and the monography of E.Saff and V.Totik \[22\]. The usual assumptions on $V: \mathbb{R}^{2} \rightarrow \mathbb{R} \cup\{+\infty\}$ are that it is lower semicontinuous, that it is finite on a set of nonzero capacity, and that it satisfies the growth assumption

$$
\lim _{|x| \rightarrow+\infty}\{V(x)-2 \log |x|\}=+\infty .
$$

These assumptions ensure that a unique minimizer $\mu_{V}$ of $I_{V}$ exists and that it has compact support. Recently, Hardy and Kuijlaars \[14\] (see also \[13\]) proved that if one replaces (1.2) by the socalled weak growth assumption

$$
\liminf _{|x| \rightarrow+\infty}\left\{V(x)-\log \left(1+|x|^{2}\right)\right\}>-\infty,
$$

then $I_{V}$ still admits a unique minimizer, which may no longer have compact support. Moreover Bloom, Levenberg and Wielonsky \[1\] proved that the classical Frostman type inequalities still hold in this case. These results make use of the stereographic projection, a method already used by Rakhmanov, Saff and Zhou in \[21\] to prove separation properties of optimal configurations on spheres.

Coming back to the minimum of the discrete energy $w_{n}$, its relation to the minimum of $I_{V}$ is that as $n \rightarrow+\infty$, the minimum of $w_{n}$ is equivalent to $n^{2} \min I_{V}$. The next term in the asymptotic expansion of $w_{n}$ was derived by Sandier and Serfaty \[24\] in the classical case (1.2), it reads

$$
\min w_{n}=n^{2} \min I_{V}-\frac{n}{2} \log n+\alpha_{V} n+o(n),
$$

where $\alpha_{V}$ is related to the minimum of a Coulombian renormalized energy studied in \[23\] which quantifies the discrete energy of infinitely many positive charges in the plane screened by a uniform negative background. Note that rather strict assumptions in addition to (1.2) need to be made on $V$ for this expansion to hold, but they are satisfied in particular if $V$ is smooth and strictly convex.

Here, we show that such an asymptotic formula still holds when the classical growth assumption (1.2) is replaced with the weak growth assumption (1.3). However it is no longer obvious that the minimum of $w_{n}$ is achieved in this case, as the weak growth assumption could allow one point to go to infinity.

**Theorem 1.1**. Let $V$ be an admissible potential ${ }^{1}$. Then the following asymptotic expansion holds.

$$
\inf _{\left(\mathbb{R}^{2}\right)^{n}} w_{n}=I_{V}\left(\mu_{V}\right) n^{2}-\frac{n}{2} \log n+\left(\frac{1}{\pi} \min _{\mathcal{A}_{1}} W-\frac{1}{2} \int_{\mathbb{R}^{2}} m_{V}(x) \log m_{V}(x) d x\right) n+o(n),
$$

where $\mu_{V}=m_{V}(x) d x$ is the unique minimizer of $I_{V}$ (see Section 2 for precise definitions of $W$ and $\mathcal{A}_{1}$.)

This result is proved using the methods in \[23, 24\] suitably adapted to equilibrium measures with possibly non-compact support together using the stereographic projection as in \[21\], or more recently in \[11, 14, 13, 1\], which allows also to connect the discrete energy problem for log gases in the plane with the discrete logarithmic energy problem for finitely many points on the unit sphere $\mathbb{S}^{2}$ in the Euclidean space $\mathbb{R}^{3}$.

The logarithmic energy of a configuration $\left(y_{1}, \ldots, y_{n}\right) \in\left(\mathbb{S}^{2}\right)^{n}$ is given by

$$
\mathrm{E}_{\log }\left(y_{1}, \ldots, y_{n}\right):=-\sum_{i \neq j}^{n} \log \left\|y_{i}-y_{j}\right\|,
$$

where $\|\cdot\|$ is the Euclidean norm in $\mathbb{R}^{3}$. Finding a minimizer of such an energy functional is a problem with many links and ramifications as discussed in the fundamental paper of Saff and Kuijlaars \[15\] (see also \[5\]). For instance Smale’s $7^{\text {th }}$ problem \[26\] is to find, for any $n \geq 2$, a

> [!note]- Source note
> ${ }^{1}$ See Section 3.1 for the precise definition

universal constant $c \in \mathbb{R}$ and a nearly optimal configuration $\left(y_{1}, \ldots, y_{n}\right) \in\left(\mathbb{S}^{2}\right)^{n}$ such that, letting $\mathcal{E}_{\log }(n)$ denote the minimum of $\mathrm{E}_{\text {log }}$ on $\left(\mathbb{S}^{2}\right)^{n}$,

$$
\mathrm{E}_{\log }\left(y_{1}, \ldots, y_{n}\right)-\mathcal{E}_{\log }(n) \leq c \log n .
$$

Identifying the term of order $n$ in the expansion of $\mathcal{E}_{\text {log }}(n)$ can be seen as a modest step towards a better understanding of this problem.

It was known (lower bound by Wagner \[27\] and upper bound by Kuijlaars and Saff \[16\]), that

$$
\left(\frac{1}{2}-\log 2\right) n^{2}-\frac{1}{2} n \log n+c_{1} n \leq \mathcal{E}_{\log }(n) \leq\left(\frac{1}{2}-\log 2\right) n^{2}-\frac{1}{2} n \log n+c_{2} n
$$

for some fixed constant $c_{1}$ and $c_{2}$. Thus one can naturally ask for the existence of the limit

$$
\lim _{n \rightarrow+\infty} \frac{1}{n}\left[\mathcal{E}_{\log }(n)-\left(\frac{1}{2}-\log 2\right) n^{2}+\frac{n}{2} \log n\right] .
$$

**Conjecture 1.2**. (Rakhmanov, Saff and Zhou, \[20\]) There exists a constant $C$ not depending on $n$ such that

$$
\mathcal{E}_{\log }(n)=\left(\frac{1}{2}-\log 2\right) n^{2}-\frac{n}{2} \log n+C n+o(n) \quad \text { as } n \rightarrow+\infty .
$$

**Conjecture 1.3**. (Brauchart, Hardin and Saff, \[6\]) The constant $C$ in Conjecture 1.2 is equal to $C_{B H S}$, where

$$
C_{B H S}:=2 \log 2+\frac{1}{2} \log \frac{2}{3}+3 \log \frac{\sqrt{\pi}}{\Gamma(1 / 3)} .
$$

As we will see, our results imply that the last conjecture is equivalent to one concerning the global optimizer of the renormalized energy $W$.

**Conjecture 1.4**. (Sandier and Serfaty, \[23\], or see the review by Serfaty \[25\]) The triangular lattice is a global minimizer of $W$ among discrete subsets of $\mathbb{R}^{2}$ with asymptotic density one.

The expansion (1.4) in the particular case $V(x)=\log \left(1+|x|^{2}\right)$ transported to $\mathbb{S}^{2}$ using an inverse stereographic projection and appropriate rescaling gives an expansion for $\mathcal{E}_{\text {log }}(n)$ and thus proves Conjecture 1.2. The constant $C$ in Conjecture 1.2 can moreover be expressed in terms of the minimum of the renormalized energy $W$. The value of $W$ for the triangular lattice obviously provides an upper bound for this minimum, and by using the Chowla-Selberg formula to compute the expression given in \[23\] for this quantity, we show that this upper bound is precisely $C_{B H S}$. This bound is of course sharp if and only if Conjecture 1.4 is true. Thus we deduce from (1.4) the following.

**Theorem 1.5**. There exists $C \neq 0$ independent of $n$ such that, as $n \rightarrow+\infty$,

$$
\mathcal{E}_{\log }(n)=\left(\frac{1}{2}-\log 2\right) n^{2}-\frac{n}{2} \log n+C n+o(n), \quad C=\frac{1}{\pi} \min _{\mathcal{A}_{1}} W+\frac{\log \pi}{2}+\log 2 .
$$

Moreover $C \leq C_{B H S}$ where $C_{B H S}$ is given in (1.5), and equality holds iff $\min _{\mathcal{A}_{1}} W$ is achieved for the triangular lattice of density one.

The plan of the paper is as follows. In Section 2 we recall the definition of $W$ and some of its properties from \[23\]. In Section 3 we recall results about existence, uniqueness and variational Frostman inequalities for $\mu_{V}$. Moreover, we give the precise definition of an admissible potential $V$. In Sections 4 and 5 we adapt the method of \[23\] to the case of equilibrium measures with noncompact support. The expansion (1.4) is proved in Section 6, Finally in Section 7 we prove Conjecture 1.2 about the existence of $C$, the upper bound $C \leq C_{B H S}$ and the equivalence between Conjectures 1.3 and 1.4.

## 2 Renormalized Energy

Here we recall the definition of the renormalized energy $W$ (see \[24\] for more details). For any $R>0, B_{R}$ denotes the ball centered at the origin with radius $R$.

**Definition 2.1**. Let $m$ be a nonnegative number and $E$ be a vector-field in $\mathbb{R}^{2}$. We say $E$ belongs to the admissible class $\mathcal{A}_{m}$ if

$$
\operatorname{div} E=2 \pi(\nu-m) \text { and } \operatorname{curl} E=0
$$

where $\nu$ has the form

$$
\nu=\sum_{p \in \Lambda} \delta_{p}, \text { for some discrete set } \Lambda \subset \mathbb{R}^{2},
$$

and if

$$
\frac{\nu\left(B_{R}\right)}{\left|B_{R}\right|} \text { is bounded by a constant independent of } R>1 \text {. }
$$

**Remark 2.2**. The real $m$ is the average density of the points of $\Lambda$ when $E \in \mathcal{A}_{m}$.

**Definition 2.3**. Let $m$ be a nonnegative number. For any continuous function $\chi$ and any vectorfield $E$ in $\mathbb{R}^{2}$ satisfying (2.1) where $\nu$ has the form (2.2) we let

$$
W(E, \chi)=\lim _{\eta \rightarrow 0}\left(\frac{1}{2} \int_{\mathbb{R}^{2} \backslash \cup_{p \in \Lambda} B(p, \eta)} \chi(x)|E(x)|^{2} d x+\pi \log \eta \sum_{p \in \Lambda} \chi(p)\right)
$$

We use the notation $\chi_{B_{R}}$ for positive cutoff functions satisfying, for some constant $C$ independent of $R$

$$
\left|\nabla \chi_{B_{R}}\right| \leq C, \quad \operatorname{Supp}\left(\chi_{B_{R}}\right) \subset B_{R}, \quad \chi_{B_{R}}(x)=1 \text { if } d\left(x, B_{R}^{c}\right) \geq 1 .
$$

where $d(x, A)$ is the Euclidean distance between $x$ and set $A$.

**Definition 2.4**. The renormalized energy $W$ is defined, for $E \in \mathcal{A}_{m}$ and $\left\{\chi_{B_{R}}\right\}_{R}$ satisfying (2.3), by

$$
W(E)=\limsup _{R \rightarrow+\infty} \frac{W\left(E, \chi_{B_{R}}\right)}{\left|B_{R}\right|} .
$$

**Remark 2.5**. It is shown in \[23, Theorem 1\] that the value of $W$ does not depend on the choice of cutoff functions satisfying (2.3), and that $W$ is bounded below and admits a minimizer over $\mathcal{A}_{1}$.

Moreover (see \[23, Eq. (1.9),(1.12)\]), if $E \in \mathcal{A}_{m}, m>0$, then

$$
E^{\prime}=\frac{1}{\sqrt{m}} E(. / \sqrt{m}) \in \mathcal{A}_{1} \quad \text { and } \quad W(E)=m\left(W\left(E^{\prime}\right)-\frac{\pi}{2} \log m\right) .
$$

In particular

$$
\min _{\mathcal{A}_{m}} W=m\left(\min _{\mathcal{A}_{1}} W-\frac{\pi}{2} \log m\right),
$$

and $E$ is a minimizer of $W$ over $\mathcal{A}_{m}$ if and only if $E^{\prime}$ minimizes $W$ over $\mathcal{A}_{1}$. In the periodic case, the following result \[23, Theorem 2\], which supports Conjecture 1.4 above: Given a Bravais lattice ${ }^{2} \Lambda$ of density $m$, there is a unique (modulo constants) $\Lambda$-periodic solution $H_{\Lambda}$ to the equation $-\Delta H=2 \pi\left(\sum_{p \in \Lambda} \delta_{p}-m\right)$ and we may define

$$
W(\Lambda)=W\left(\nabla H_{\Lambda}\right) .
$$

Then we have

> [!note]- Source note
> ${ }^{2}$ A Bravais lattice of $\mathbb{R}^{2}$, also called "simple lattice" is $L=\mathbb{Z} \vec{u} \oplus \mathbb{Z} \vec{v}$ where ( $\vec{u}, \vec{v}$ ) is a basis of $\mathbb{R}^{2}$.

**Theorem 2.6**. The unique minimizer, up to rotation, of $W$ over Bravais lattices of fixed density $m$ is the triangular lattice

$$
\Lambda_{m}=\sqrt{\frac{2}{m \sqrt{3}}}\left(\mathbb{Z}(1,0) \oplus \mathbb{Z}\left(\frac{1}{2}, \frac{\sqrt{3}}{2}\right)\right) .
$$

This is proved in \[23\] using the result of Montgomery on minimal theta function \[18\], we provide an alternative proof below.

> [!proof]- Proof
> Osgood, Phillips and Sarnak \[19, Section 4, page 205\] proved, for $\Lambda=\mathbb{Z} \oplus \tau \mathbb{Z}, \tau=a+i b$, that the height of the flat torus $\mathbb{C} / \Lambda$ (see \[19, 7, 10\] for more details) is
>
> $$
> h(\Lambda)=-\log \left(b|\eta(\tau)|^{4}\right)+C, \quad C \in \mathbb{R},
> $$
>
> where $\eta$ is the Dedekind eta function ${ }^{3}$. But from \[23\] we have
>
> $$
> W(\Lambda)=-\frac{1}{2} \log \left(\sqrt{2 \pi b}|\eta(\tau)|^{2}\right)+C,
> $$
>
> therefore $W(\Lambda)=\alpha h(\Lambda)+\beta$ where $\alpha>0, \beta \in \mathbb{R}$ are independent of $\Lambda$. Then from \[19, Corollary 1(b)\], the triangular lattice minimizes $h$ among Bravais lattices with fixed density, hence the same is true for $W$. $\square$



## 3 Equilibrium Problem in the Whole Plane

In this section we recall results on existence, uniqueness and characterization of the equilibrium measure $\mu_{V}$ and we give the definition of the admissible potentials.

### 3.1 Equilibrium measure, Frostman inequalities and differentiation of $U^{\mu_{V}}$

**Definition 3.1**. (\[1\]) Let $K \subset \mathbb{R}^{2}$ be a compact set and let $\mathcal{M}_{1}(K)$ be the family of probability measures supported on $K$. Then the logarithmic potential and the logarithmic energy of $\mu \in \mathcal{M}_{1}(K)$ are defined as

$$
U^{\mu}(x):=-\int_{K} \log |x-y| d \mu(y) \quad \text { and } \quad I_{0}(\mu):=-\iint_{K \times K} \log |x-y| d \mu(x) d \mu(y) .
$$

We say that $K$ is log-polar if $I_{0}(\mu)=+\infty$ for any $\mu \in \mathcal{M}_{1}(K)$ and we say that a Borel set $E$ is log-polar if every compact subset of $E$ is log-polar. Moreover, we say that an assertion holds quasi-everywhere (q.e.) on $A \subset \mathbb{R}^{2}$ if it holds on $A \backslash P$ where $P$ is log-polar.

**Remark 3.2**. We recall that the Lebesgue measure of a log-polar set is zero. Now we recall results about the existence, the uniqueness and the characterization of the equilibrium measure $\mu_{V}$ proved in \[12, 22\] for the classical growth assumption (1.2), and by Hardy and Kuijlaars \[13, 14\] (for existence and uniqueness) and Bloom, Levenberg and Wielonsky \[1\] (for Frostman type variational inequalities) for weak growth assumption (1.3).

**Theorem 3.3**. (\[12, 22, 13, 14, 1\]) Let $V$ be a lower semicontinuous function on $\mathbb{R}^{2}$ such that $\left\{x \in \mathbb{R}^{2} ; V(x)<+\infty\right\}$ is a non log-polar subset of $\mathbb{R}^{2}$ satisfying

$$
\liminf _{|x| \rightarrow+\infty}\left\{V(x)-\log \left(1+|x|^{2}\right)\right\}>-\infty .
$$

Then we have:

> [!note]- Source note
> ${ }^{3}$ See Section 7.3

- 1.  $\inf _{\mu \in \mathcal{M}_{1}\left(\mathbb{R}^{2}\right)} I_{V}(\mu)$ is finite, where $I_{V}$ is given by (1.1).

- 2.  There exists a unique equilibrium measure $\mu_{V} \in \mathcal{M}_{1}\left(\mathbb{R}^{2}\right)$ with

  

$$
I_{V}\left(\mu_{V}\right)=\inf _{\mu \in \mathcal{M}_{1}\left(\mathbb{R}^{2}\right)} I_{V}(\mu)
$$

  and the logarithmic energy $I_{0}\left(\mu_{V}\right)$ is finite.

- 3.  The support $\Sigma_{V}$ of $\mu_{V}$ is contained in $\left\{x \in \mathbb{R}^{2} ; V(x)<+\infty\right\}$ and $\Sigma_{V}$ is not log-polar.

- 4.  Let

  

$$
c_{V}:=I_{V}\left(\mu_{V}\right)-\int_{\mathbb{R}^{2}} \frac{V(x)}{2} d \mu_{V}(x)
$$

  denote the Robin constant. Then we have the following Frostman variational inequalities (for the fact that $U^{\mu_{V}}$ is well defined, see for instance \[1\]):

  

$$
\begin{array}{ll}
U^{\mu_{V}}(x)+\frac{V(x)}{2} \geq c_{V} & \text { q.e. on } \mathbb{R}^{2}, \\
U^{\mu_{V}}(x)+\frac{V(x)}{2} \leq c_{V} & \text { for all } x \in \Sigma_{V} .
\end{array}
$$

**Remark 3.4**. In particular we have $U^{\mu_{V}}(x)+\frac{V(x)}{2}=c_{V}$ q.e. on $\Sigma_{V}$. As in \[21\], \[11\], or more recently in \[13\], the hypothesis of Theorem 3.3 are usefully transported to the sphere $\mathcal{S}$ in $\mathbb{R}^{3}$ centred at (0, 0, 1/2) with radius 1/2, by the inverse stereographic projection $T: \mathbb{R}^{2} \rightarrow \mathcal{S}$ defined by

$$
T\left(x_{1}, x_{2}\right)=\left(\frac{x_{1}}{1+|x|^{2}}, \frac{x_{2}}{1+|x|^{2}}, \frac{|x|^{2}}{1+|x|^{2}}\right), \text { for any } x=\left(x_{1}, x_{2}\right) \in \mathbb{R}^{2} .
$$

We know that $T$ is a conformal homeomorphism from $\mathbb{R}^{2}$ to $\mathcal{S} \backslash\{N\}$ where $N:=(0,0,1)$ is the North pole of $\mathcal{S}$.

The procedure is as follows: Given $V: \mathbb{R}^{2} \rightarrow \mathbb{R}$, we may define (see \[13\]) $\mathcal{V}: \mathcal{S} \rightarrow \mathbb{R}$ by letting

$$
\mathcal{V}(T(x))=V(x)-\log \left(1+|x|^{2}\right), \quad \mathcal{V}(N)=\liminf _{|x| \rightarrow+\infty}\left\{V(x)-\log \left(1+|x|^{2}\right)\right\} .
$$

Then $V$ satisfies the hypothesis of Theorem 3.3 if and only if $\mathcal{V}$ is a lower semicontinuous function on $\mathcal{S}$ which is finite on a nonpolar set. Therefore, in this case, the minimum of

$$
I_{\mathcal{V}}(\mu):=\iint_{\mathcal{S} \times \mathcal{S}}\left(-\log \|x-y\|+\frac{\mathcal{V}(x)}{2}+\frac{\mathcal{V}(y)}{2}\right) d \mu(x) d \mu(y)
$$

among probability measures on $\mathcal{S}$ is achieved. Here $\|x-y\|$ denotes the euclidean norm in $\mathbb{R}^{3}$. Moreover, see \[13\], the minimizer $\mu_{\mathcal{V}}$ is related to $\mu_{V}$ by the following relation

$$
\mu_{\mathcal{V}}=T \# \mu_{V},
$$

where $T \# \mu$ denotes the push-forward of the measure $\mu$ by the map $T$.

**Definition 3.5**. We say that $V: \mathbb{R}^{2} \rightarrow \mathbb{R}$ is admissible if it is of class $C^{3}$ and if, defining $\mathcal{V}$ as above,

- 1.  (H1): The set $\left\{x \in \mathbb{R}^{2} ; V(x)<+\infty\right\}$ is not log-polar and $\liminf _{|x| \rightarrow+\infty}\left\{V(x)-\log \left(1+|x|^{2}\right)\right\}>-\infty$.

<!-- -->

- 2.  (H2): The equilibrium measure $\mu_{\mathcal{V}}$ is of the form $m_{\mathcal{V}}(x) \mathbf{1}_{\Sigma_{\mathcal{V}}}(x) d x$, where $m_{\mathcal{V}}$ is a $C^{1}$ function on $\mathcal{S}$ and $d x$ denotes the surface element on $\mathcal{S}$, where the function $m_{\mathcal{V}}$ is bounded above and below by positive constants $\bar{m}$ and $\underline{m}$, and where $\Sigma_{\mathcal{V}}$ is a compact subset of $\mathcal{S}$ with $C^{1}$ boundary.

**Remark 3.6**. Using (H2) and (3.5), we find that

$$
d \mu_{V}(x)=m_{V}(x) \mathbf{1}_{\Sigma_{V}} d x,
$$

where $\Sigma_{V}=T^{-1}\left(\Sigma_{\mathcal{V}}\right)$ and

$$
m_{V}(x)=\frac{m_{\mathcal{V}}(T(x))}{\left(1+|x|^{2}\right)^{2}} .
$$

Note that $\left(1+|x|^{2}\right)^{-2}$ is the Jacobian of the transformation $T$.

## 4 Splitting Formula

Assume $V$ is admissible. We define as in \[24\] the blown-up quantities:

$$
x^{\prime}=\sqrt{n} x, \quad m_{V}^{\prime}\left(x^{\prime}\right)=m_{V}(x), \quad d \mu_{V}^{\prime}\left(x^{\prime}\right)=m_{V}^{\prime}\left(x^{\prime}\right) d x^{\prime}
$$

and we define

$$
\zeta(x):=U^{\mu_{V}}(x)+\frac{V(x)}{2}-c_{V},
$$

where $c_{V}$ is the Robin constant given in (3.1). Then by (3.2) and (3.3), $\zeta(x)=0$ q.e. in $\Sigma_{V}$ and $\zeta(x) \geq 0$ q.e. in $\mathbb{R}^{2} \backslash \Sigma_{V}$. To any $n$-tuple of points $\left(x_{1}, \ldots, x_{n}\right) \in\left(\mathbb{R}^{2}\right)^{n}$, we will now associate several quantities. First the probability measure

$$
\nu_{n}=\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}},
$$

then the potential

$$
H_{n}:=-2 \pi n \Delta^{-1}\left(\nu_{n}-\mu_{V}\right)=-n \int_{\mathbb{R}^{2}} \log |.-y| d\left(\nu_{n}-\mu_{V}\right)(y)=-\sum_{i=1}^{n} \log \left|.-x_{i}\right|-n U^{\mu_{V}}
$$

where $\Delta^{-1}$ is the convolution operator with $\frac{1}{2 \pi} \log |\cdot|$, hence such that $\Delta \circ \Delta^{-1}=\mathrm{Id}$ where $\Delta$ denotes the usual Laplacian. We also define the rescaled measure (which is not a probability measure since it has mass $n$ )

$$
\nu_{n}^{\prime}=\sum_{i=1}^{n} \delta_{x_{i}^{\prime}},
$$

and the rescaled potential

$$
H_{n}^{\prime}:=-2 \pi \Delta^{-1}\left(\nu_{n}^{\prime}-\mu_{V}^{\prime}\right) .
$$

Finally we will use the following notation for the associated electric field in rescaled coordinates

$$
E_{\nu_{n}}:=-2 \pi \Delta^{-1}\left(\nu_{n}^{\prime}-\mu_{V}^{\prime}\right) .
$$

Note that even though $E_{\nu_{n}}$ is defined in rescaled variables, we do not use a prime in the notation to lighten notation.

**Lemma 4.1**. Let $V$ be an admissible potential. Then we have

$$
\lim _{R \rightarrow+\infty} \int_{B_{R}} H_{n}^{\prime}(x) d \mu_{V}^{\prime}(x)=\int_{\mathbb{R}^{2}} H_{n}^{\prime}(x) d \mu_{V}^{\prime}(x), \quad \lim _{R \rightarrow+\infty} W\left(\nabla H_{n}^{\prime}, \mathbf{1}_{B_{R}}\right)=W\left(\nabla H_{n}^{\prime}, \mathbf{1}_{\mathbb{R}^{2}}\right)
$$

> [!proof]- Proof
> From Definition 3.1 and (4.3) we have, letting $r=|x|$,
>
> $$
> \begin{aligned}
> H_{n}(x)=\sum_{i=1}^{n} & \int_{\mathbb{R}^{2}} \log \left(\frac{|x-y|}{\left|x-x_{i}\right|}\right) d \mu_{V}(y)= \\
> & =\frac{n}{2} \int_{\mathbb{R}^{2}} \log \left(1-2 \frac{x}{r} \cdot \frac{y}{r}+\frac{|y|^{2}}{r^{2}}\right) d \mu_{V}(y)-\frac{1}{2} \sum_{i=1}^{n} \log \left(1-2 \frac{x}{r} \cdot \frac{x_{i}}{r}+\frac{\left|x_{i}\right|^{2}}{r^{2}}\right) .
> \end{aligned}
> $$
>
> From (3.6) we know that $d \mu_{V}(y)=m_{V}(y) d y$ where $\left|m_{V}(y)\right|<C /\left(1+|y|^{2}\right)^{2}$. By replacing in (4.8) and in the expression for $\nabla H_{n}(x)$ deduced frome (4.8) by differentiating, we easily deduce that if $|x|>R_{0}:=2 \max _{i}\left|x_{i}\right|$ then
>
> $$
> \left|H_{n}(x)\right| \leq \frac{C}{|x|}, \quad\left|\nabla H_{n}(x)\right| \leq \frac{C}{|x|^{2}} .
> $$
>
> Using (3.6) again this implies that $H_{n} \in L^{1}\left(\mu_{V}\right)$, hence the first equality in (4.7). This also implies that $\left|\nabla H_{n}\right|^{2}$ in in $L^{1}\left(\mathbb{R}^{2} \backslash B_{R_{0}}\right)$. Then, since
>
> $$
> W\left(\nabla H_{n}, \mathbf{1}_{\mathbb{R}^{2}}\right)=W\left(\nabla H_{n}, \mathbf{1}_{B_{R_{0}}}\right)+\frac{1}{2} \int_{\mathbb{R}^{2} \backslash B_{R_{0}}}\left|\nabla H_{n}\right|^{2},
> $$
>
> the second equality in(4.7) follows. $\square$



**Lemma 4.2**. Let $V$ be admissible. Then, for every configuration $\left(x_{1}, \ldots x_{n}\right) \in\left(\mathbb{R}^{2}\right)^{n}, n \geq 2$, we have

$$
w_{n}\left(x_{1}, \ldots, x_{n}\right)=n^{2} I_{V}\left(\mu_{V}\right)-\frac{n}{2} \log n+\frac{1}{\pi} W\left(E_{\nu_{n}}, \mathbf{1}_{\mathbb{R}^{2}}\right)+2 n \sum_{i=1}^{n} \zeta\left(x_{i}\right) .
$$

> [!proof]- Proof
> We may proceed as in the proof of \[24, Lemma 3.1\] and make use of the Frostman type inequalities (3.2) and (3.3) and Lemma 4.1. The important point is that, as shown in the proof of the previous lemma, we have $H_{n}(x)=O\left(|x|^{-1}\right)$ and $\nabla H_{n}(x)=O\left(|x|^{-2}\right)$ as $|x| \rightarrow+\infty$ which implies, exactly like in the case of compact support, that
>
> $$
> \lim _{R \rightarrow+\infty} \int_{\partial B_{R}} H_{n}(x) \nabla H_{n}(x) \cdot \vec{\nu}(x) d x=0
> $$
>
> where $\vec{\nu}(x)$ is the outer unit normal vector at $x \in \partial B_{R}$. $\square$



## 5 Lower bound

Here we follow the strategy of \[24\], pointing out the required modifications in the noncompact case.

### 5.1 Mass spreading result and modified density $g$

We have the following result from \[24, Proposition 3.4\]:

**Lemma 5.1**. Let $V$ be admissible and assume $(\nu, E)$ are such that $\nu=\sum_{p \in \Lambda} \delta_{p}$ for some finite subset $\Lambda \subset \mathbb{R}^{2}$ and $\operatorname{div} E=2 \pi\left(\nu-m_{V}\right), \operatorname{curl} E=0$ in $\mathbb{R}^{2}$. Then, given any $\rho>0$ there exists a signed measure $g$ supported on $\mathbb{R}^{2}$ and such that:

- -  There exists a family $\mathcal{B}_{\rho}$ of disjoint closed balls covering $\operatorname{Supp}(\nu)=\Lambda$ such that the sum of the radii of the balls intersecting any ball of radius 1 is bounded by $\rho$; furthermore,

  

$$
g(A) \geq-C\left(\left\|m_{V}\right\|_{\infty}+1\right)+\frac{1}{4} \int_{A}|E(x)|^{2} \mathbf{1}_{\Omega \backslash \mathcal{B}_{\rho}}(x) d x, \quad \text { for any } A \subset \mathbb{R}^{2},
$$

  where $C$ depends only on $\rho$;

<!-- -->

- -  we have

  

$$
d g(x)=\frac{1}{2}|E(x)|^{2} d x \quad \text { outside } \bigcup_{p \in \Lambda} B(p, \lambda)
$$

  where $\lambda$ depends only on $\rho$;

- -  there exists $\lambda, C>0$ depending only on $\rho$ such that for any function $\chi$ compactly supported in $\mathbb{R}^{2}$ we have

  

$$
\left|W(E, \chi)-\int \chi d g\right| \leq C N\left(\log N+\left\|m_{V}\right\|_{\infty}\right)\|\nabla \chi\|_{\infty}
$$

  where $N=\#\{p \in \Lambda ; B(p, \lambda) \cap \operatorname{Supp}(\nabla \chi) \neq \emptyset\}$;

- -  for any $U \subset \Omega$

  

$$
\#(\Lambda \cap U) \leq C\left(1+\left\|m_{V}\right\|_{\infty}^{2}|\hat{U}|+g(\hat{U})\right)
$$

  where $\hat{U}:=\left\{x \in \mathbb{R}^{2} ; d(x, U)<1\right\}$.

**Definition 5.2**. Assume $\nu_{n}=\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}$. Defining $\nu_{n}^{\prime}$ and $E_{\nu_{n}}$ as in (4.4) and (4.6), we denote by $g_{\nu_{n}}$ the result of applying the previous Lemma to $\left(\nu_{n}^{\prime}, E_{\nu_{n}}\right)$.

The following result \[24, Lemma 3.7\] connects $g$ and the renormalized energy.

**Lemma 5.3**. (\[24\]) For any $\nu_{n}=\sum_{i=1}^{n} \delta_{x_{i}}$, we have

$$
W\left(E_{\nu_{n}}, \mathbf{1}_{\mathbb{R}^{2}}\right)=\int_{\mathbb{R}^{2}} d g_{\nu_{n}} .
$$

### 5.2 Ergodic Theorem

We adapt the abstract setting in \[24, Section 4.1\]. We are given a Polish space $X$, which is a space of functions, on which $\mathbb{R}^{2}$ acts continuously. We denote this action $(\lambda, u) \rightarrow \theta_{\lambda} u:=u(.+\lambda)$, for any $\lambda \in \mathbb{R}^{2}$ and $u \in X$. We assume it is continuous with respect to both $\lambda$ and $u$.

We also define $T_{\lambda}^{\varepsilon}$ and $T_{\lambda}$ acting on $\mathbb{R}^{2} \times X$, by $T_{\lambda}^{\varepsilon}(x, u):=\left(x+\varepsilon \lambda, \theta_{\lambda} u\right)$ and $T_{\lambda}(x, u):=\left(x, \theta_{\lambda} u\right)$. For a probability measure $P$ on $\mathbb{R}^{2} \times X$ we say that $P$ is $T$-invariant if for every $\lambda \in \mathbb{R}^{2}$, it is invariant under the mapping $(x, u) \mapsto\left(x, \theta_{\lambda} u\right)$.

We let $\left\{f_{\varepsilon}\right\}_{\varepsilon}$, and $f$ be measurable functions defined on $\mathbb{R}^{2} \times X$ which satisfy the following properties. For any sequence $\left\{x_{\varepsilon}, u_{\varepsilon}\right\}_{\varepsilon}$ such that $x_{\varepsilon} \rightarrow x$ as $\varepsilon \rightarrow 0$ and such that for any $R>0$,

$$
\limsup _{\varepsilon \rightarrow 0} \int_{B_{R}} f_{\varepsilon}\left(x_{\varepsilon}+\varepsilon \lambda, \theta_{\lambda} u_{\varepsilon}\right) d \lambda<+\infty,
$$

we have

- 1.  (Coercivity) $\left\{u_{\varepsilon}\right\}_{\varepsilon}$ has a convergent subsequence;

- 2.  ( $\Gamma$-liminf) If $\left\{u_{\varepsilon}\right\}_{\varepsilon}$ converges to $u$, then $\liminf _{\varepsilon \rightarrow 0} f_{\varepsilon}\left(x_{\varepsilon}, u_{\varepsilon}\right) \geq f(x, u)$.

**Remark 5.4**. In contrast with the compact case, not every sequence $\left\{x_{\varepsilon}\right\}$ has a convergent subsequence, hence convergence needs to be assumed.

Now let $V$ be an admissible potential on $\mathbb{R}^{2}$ and $\mu_{V}$ its associated equilibrium measure. We have

**Theorem 5.5**. Let $V, X,\left(f_{\varepsilon}\right)_{\varepsilon}$ and $f$ be as above. We define

$$
F_{\varepsilon}(u):=\int_{\mathbb{R}^{2}} f_{\varepsilon}\left(x, \theta_{\frac{x}{\varepsilon}} u\right) d \mu_{V}(x)
$$

Assume $\left(u_{\varepsilon}\right)_{\varepsilon} \in X$ is a sequence such that $F_{\varepsilon}\left(u_{\varepsilon}\right) \leq C$ for any $\varepsilon>0$. Let $P_{\varepsilon}$ be the image of $\mu_{V}$ by $x \mapsto\left(x, \theta_{\frac{x}{\varepsilon}} u_{\varepsilon}\right)$, then:

- 1.  $\left(P_{\varepsilon}\right)_{\varepsilon}$ admits a convergent subsequence to a probability measure $P$,

- 2.  the first marginal of $P$ is $\mu_{V}$,

- 3.  $P$ is $T$-invariant,

- 4.  for $P-a . e .(x, u),(x, u)$ is of the form $\lim _{\varepsilon \rightarrow 0}\left(x_{\varepsilon}, \theta_{\frac{x_{\varepsilon}}{\varepsilon}} u_{\varepsilon}\right)$,

- 5.  $\liminf _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) \geq \int_{\mathbb{R}^{2} \times X} f(x, u) d P(x, u)$.

- 6.  Moreover we have

  

$$
\int_{\mathbb{R}^{2} \times X} f(x, u) d P(x, u)=\int_{\mathbb{R}^{2} \times X}\left(\lim _{R \rightarrow+\infty} f_{B_{R}} f\left(x, \theta_{\lambda} u\right) d \lambda\right) d P(x, u) .
$$

  where $f_{B_{R}}$ denote the integral average over $B_{R}$.

> [!proof]- Proof
> The proof follows \[23, 24\] but with $\mu_{V}$ replacing the normalized Lebesgue measure on a compact set $\Sigma_{V}$. We sketch it and detail the parts where modifications are needed. For any $R>0$ we let $\mu_{V}^{R}$ denote the restriction of $\mu_{V}$ to $B_{R}$, and $P_{\varepsilon}^{R}$ denote the image of $\mu_{V}^{R}$ by the map $x \mapsto\left(x, \theta_{\frac{x}{\varepsilon}} u_{\varepsilon}\right)$. Step 1: Convergence of a subsequence of $\left(P_{\varepsilon}\right)$ to a probability measure $P$. It suffices to prove that the sequence $\left\{P_{\varepsilon}\right\}_{\varepsilon}$ is tight. From \[23, 24\], which deals with the compact case, $\left\{P_{\varepsilon}^{R}\right\}_{\varepsilon}$ is tight, for any $R>0$.
>
> Now take any $\delta>0$, we need to prove that there exists a compact subset $K_{\delta}$ of $\mathbb{R}^{2} \times X$ such that $P_{\varepsilon}\left(K_{\delta}\right)>1-\delta$ for any $\varepsilon>0$. For this we first choose $R>0$ large enough so that $\left(\mu_{V}-\mu_{V}^{R}\right)\left(\mathbb{R}^{2}\right)<\delta / 2$. This implies that $P_{\varepsilon}^{R}$ has total measure at least $1-\delta / 2$ and then we may use the tightness of $\left\{P_{\varepsilon}^{R}\right\}_{\varepsilon}$ to find that there exists a compact set $K_{\delta}$ such that $P_{\varepsilon}^{R}\left(K_{\delta}\right)>1-\delta$. It follows that $P_{\varepsilon}\left(K_{\delta}\right)>1-\delta$, and then that $\left\{P_{\varepsilon}\right\}_{\varepsilon}$ is tight.
>
> Step 2: $P$ is $T$-invariant. Let $\lambda \in \mathbb{R}^{2}$, let $\Phi$ be a bounded continuous function on $\mathbb{R}^{2} \times X$ and let $P_{\lambda}$ be the image of $P$ by $(x, u) \mapsto\left(x, \theta_{\lambda} u\right)$. By the change of variables $y=\varepsilon \lambda+x=\left(\varepsilon \lambda+I_{2}\right)(x)$ and for a subsequence $\varepsilon \rightarrow 0$ along which $P_{\varepsilon} \rightarrow P$, we obtain,
>
> $$
> \begin{aligned}
> \int_{\mathbb{R}^{2} \times X} \Phi(x, u) d P_{\lambda}(x, u) & =\int_{\mathbb{R}^{2} \times X} \Phi\left(x, \theta_{\lambda} u\right) d P(x, u) \\
> & =\lim _{\varepsilon \rightarrow 0} \int_{\mathbb{R}^{2} \times X} \Phi\left(x, \theta_{\lambda} u\right) d P_{\varepsilon}(x, u) \\
> & =\lim _{\varepsilon \rightarrow 0} \int_{\mathbb{R}^{2}} \Phi\left(x, \theta_{\lambda+\frac{x}{\varepsilon}} u_{\varepsilon}\right) d \mu_{V}(x) \\
> & =\lim _{\varepsilon \rightarrow 0} \int_{\mathbb{R}^{2}} \Phi\left(x, \theta_{\frac{\varepsilon \lambda+x}{\varepsilon}} u_{\varepsilon}\right) d \mu_{V}(x) \\
> & =\lim _{\varepsilon \rightarrow 0} \int_{\mathbb{R}^{2}} \Phi\left(y-\lambda \varepsilon, \theta_{\frac{y}{\varepsilon}} u_{\varepsilon}\right) m_{V}(y-\lambda \varepsilon) d y .
> \end{aligned}
> $$
>
> From the boundedness of $\Phi$ and the decay properties of $m_{V}$ (see(3.6)) it is straight forward to check that, along the same subsequence $\varepsilon \rightarrow 0$,
>
> $$
> \begin{aligned}
> \lim _{\varepsilon \rightarrow 0} \int_{\mathbb{R}^{2}} \Phi\left(y-\lambda \varepsilon, \theta_{\frac{y}{\varepsilon}} u_{\varepsilon}\right) m_{V}(y-\lambda \varepsilon) d y & =\lim _{\varepsilon \rightarrow 0} \int_{\mathbb{R}^{2}} \Phi\left(y-\lambda \varepsilon, \theta_{\frac{y}{\varepsilon}} u_{\varepsilon}\right) m_{V}(y) d y \\
> & =\lim _{\varepsilon \rightarrow 0} \int_{\mathbb{R}^{2} \times X} \Phi(y-\lambda \varepsilon, u) d P_{\varepsilon}(y, u)
> \end{aligned}
> $$
>
> Then, arguing as in \[24\] using the tightness of $\left(P_{\varepsilon}\right)_{\varepsilon}$ we obtain
>
> $$
> \begin{aligned}
> \lim _{\varepsilon \rightarrow 0} \int_{\mathbb{R}^{2} \times X} \Phi(y-\lambda \varepsilon, u) d P_{\varepsilon}(y, u) & =\lim _{\varepsilon \rightarrow 0} \int_{\mathbb{R}^{2} \times X} \Phi(y, u) d P_{\varepsilon}(y, u) \\
> & =\int_{\mathbb{R}^{2} \times X} \Phi(x, u) d P(x, u),
> \end{aligned}
> $$
>
> which concludes the proof that $\int_{\mathbb{R}^{2} \times X} \Phi(x, u) d P_{\lambda}(x, u)=\int_{\mathbb{R}^{2} \times X} \Phi(x, u) d P(x, u)$, i.e. that $P$ is $T$-invariant.
>
> Items 2 and 4 in the theorem are obvious consequences of the definition of $P$ and items 5 and 6. require no modification from \[24\]. We have proved above items 1 and 3. $\square$



## 6 Asymptotic Expansion of the Hamiltonian

We define

$$
\alpha_{V}:=\frac{1}{\pi} \int_{\mathbb{R}^{2}} \min _{\left.\mathcal{A}_{m^{( }} x\right)} W d x=\frac{1}{\pi} \min _{\mathcal{A}_{1}} W-\frac{1}{2} \int_{\mathbb{R}^{2}} m_{V}(x) \log m_{V}(x) d x,
$$

where the equality is a consequence of (2.4). The fact that $\alpha_{V}$ is finite follows from (3.6), which ensures that the integral converges.

Recalling the notations (4.1)-(4.6), we define

$$
F_{n}(\nu)= \begin{cases}\frac{1}{n}\left(\frac{1}{\pi} W\left(E_{n}, \mathbf{1}_{\mathbb{R}^{2}}\right)+2 n \int \zeta d \nu\right) & \text { if } \nu \text { is of the form } \frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}, \\ +\infty & \text { otherwise } .\end{cases}
$$

and set, for any measure $\nu_{n}$ of the form (4.2),

$$
P_{\nu_{n}}:=\int_{\mathbb{R}^{2}} \delta_{\left(x, E_{\nu_{n}}(x \sqrt{n}+.)\right)} d \mu_{V}(x) .
$$

The following result extends \[24, Theorem 2\] to a class of equilibrium measures with possibly unbounded support, which requires a restatement which makes it slightly different from its counterpart in \[24\]. It is essentially a Gamma-Convergence (see \[2\]) statement, consisting of a lower bound and an upper bound, the two implying the convergence of $\frac{1}{n}\left[w_{n}\left(x_{1}, \ldots, x_{n}\right)-n^{2} I_{V}\left(\mu_{V}\right)+\frac{n}{2} \log n\right]$ to $\alpha_{V}$ for a minimizer $\left(x_{1}, \ldots, x_{n}\right)$ of $w_{n}$.

### 6.1 Main result

**Theorem 6.1**. Let $1<p<2$ and $X=\mathbb{R}^{2} \times L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$. Let $V$ be an admissible function. A. Lower bound: Let $\left(\nu_{n}\right)_{n}$ such that $F_{n}\left(\nu_{n}\right) \leq C$, so that in particular $\nu_{n}$ is of the form (4.2) for every $n$. Then:

- 1.  $P_{\nu_{n}}$ is a probability measure on $X$ and $\left(P_{\nu_{n}}\right)_{n}$ admits a subsequence which converges to a probability measure $P$ on $X$,

- 2.  the first marginal of $P$ is $\mu_{V}$,

- 3.  $P$ is $T$-invariant,

- 4.  $E \in \mathcal{A}_{m_{V}(x)}$ for $P$-a.e. $(x, E)$,

- 5.  we have the lower bound

  

$$
\liminf _{n \rightarrow+\infty} \frac{1}{n \pi} W\left(E_{\nu_{n}}, \mathbf{1}_{\mathbb{R}^{2}}\right) \geq \frac{1}{\pi} \int_{\mathbb{R}^{2}} \frac{W(E)}{m_{V}(x)} d P(x, E) \geq \alpha_{V} .
$$

B. Upper bound. Conversely, assume $P$ is a $T$-invariant probability measure on $X$ whose first marginal is $\mu_{V}$ and such that for $P$-almost every $(x, E)$ we have $E \in \mathcal{A}_{m_{V}(x)}$. Then there exist a sequence $\left\{\nu_{n}=\sum_{i=1}^{n} \delta_{x_{i}}\right\}_{n}$ of measures on $\mathbb{R}^{2}$ and a sequence $\left\{E_{n}\right\}_{n}$ in $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ such that $\operatorname{div} E_{n}=2 \pi\left(\nu_{n}^{\prime}-m_{V}^{\prime}\right)$ and such that, defining $P_{n}=\int_{\mathbb{R}^{2}} \delta_{\left(x, E_{n}(x \sqrt{n}+.)\right)} d \mu_{V}(x)$, we have $P_{n} \rightarrow P$ as $n \rightarrow+\infty$ and

$$
\limsup _{n \rightarrow+\infty} F_{n}\left(\nu_{n}\right) \leq \frac{1}{\pi} \int_{\mathbb{R}^{2}} \frac{W(E)}{m_{V}(x)} d P(x, E)
$$

C. Consequences for minimizers. Let for any $n,\left(x_{1}, \ldots, x_{n}\right)$ denote a minimizer of $w_{n}$ and let $\nu_{n}=\sum_{i=1}^{n} \delta_{x_{i}}$. Then, for any weak subsequential limit $P$ of $\left(P_{\nu_{n}}\right)_{n}$ we have:

- 1.  for $P$-almost every $(x, E), E$ minimizes $W$ over $\mathcal{A}_{m_{V}(x)}$;

- 2.  we have

  

$$
\lim _{n \rightarrow+\infty} F_{n}\left(\nu_{n}\right)=\lim _{n \rightarrow+\infty} \frac{1}{n \pi} W\left(E_{\nu_{n}}, \mathbf{1}_{\mathbb{R}^{2}}\right)=\frac{1}{\pi} \int_{\mathbb{R}^{2}} \frac{W(E)}{m_{V}(x)} d P(x, E)=\alpha_{V},
$$

  hence we obtain the following asymptotic expansion, as $n \rightarrow+\infty$ :

  

$$
\min _{\left(\mathbb{R}^{2}\right)^{n}} w_{n}=I_{V}\left(\mu_{V}\right) n^{2}-\frac{n}{2} \log n+\alpha_{V} n+o(n) .
$$

### 6.2 Proof of the lower bound

We follow the same lines as in \[24, Section 4.2\]. Because $F_{n}\left(\nu_{n}\right) \leq C$ and (4.9), we have that

$$
\frac{1}{n^{2}} w_{n}\left(x_{1}, \ldots x_{n}\right) \rightarrow I_{V}\left(\mu_{V}\right),
$$

therefore $\nu_{n}$ converges to $\mu_{V}$ (this follows from the results in \[13\]). We let $\nu_{n}^{\prime}=\sum_{i} \delta_{x_{i}^{\prime}}$, and $E_{\nu_{n}}, H_{n}^{\prime}, g_{n}$ be as in Definition 5.2. Let $\chi$ be a $C^{\infty}$ cutoff function supported on the unit ball $B_{1}$ and with integral equal to 1. We define

$$
\mathbf{f}_{n}(x, \nu, E, g):= \begin{cases}\frac{1}{\pi} \int_{\mathbb{R}^{2}} \frac{\chi(y)}{m_{V}(x)} d g(y) & \text { if }(\nu, E, g)=\theta_{\sqrt{n} x}\left(\nu_{n}^{\prime}, E_{\nu_{n}}, g_{n}\right), \\ +\infty & \text { otherwise. }\end{cases}
$$

As in \[24, Section 4.2, Step 1\], if we let

$$
\mathbf{F}_{n}(\nu, E, g):=\int_{\mathbb{R}^{2}} \mathbf{f}_{n}\left(x, \theta_{x \sqrt{n}}(\nu, E, g)\right) d \mu_{V}(x)
$$

then

$$
\begin{aligned}
\mathbf{F}_{n}\left(\nu_{n}^{\prime}, E_{\nu_{n}}, g_{n}\right)=\int_{\mathbb{R}^{2}} \frac{1}{\pi} \int_{\mathbb{R}^{2}} \frac{\chi(y)}{m_{V}(x)} d\left(\theta_{x \sqrt{n}} \# g\right) d \mu_{V}(x) & =\frac{1}{\pi} \int_{\mathbb{R}^{2}} \int_{\mathbb{R}^{2}} \chi(y-x \sqrt{n}) d x d g_{n}(y) \\
& \leq \frac{1}{n \pi} W\left(E_{\nu_{n}}, \mathbf{1}_{\mathbb{R}^{2}}\right)+\frac{g_{n}^{-}\left(U^{c}\right)}{n \pi},
\end{aligned}
$$

by (5.1), where $U=\left\{x^{\prime}: d\left(x^{\prime}, \mathbb{R}^{2} \backslash \Sigma\right) \geq 1\right\}$. As in \[24\], we have $g_{n}^{-}\left(U^{c}\right)=o(n)$. Hence, if $(\nu, E, g)=\left(\nu_{n}^{\prime}, E_{\nu_{n}}, g_{n}\right)$, as $n \rightarrow+\infty$ :

$$
\mathbf{F}_{n}(\nu, E, g) \leq \frac{1}{n \pi} W\left(E_{\nu_{n}}, \mathbf{1}_{\mathbb{R}^{2}}\right)+o(1),
$$

and $\mathbf{F}_{n}(\nu, E, g)=+\infty$ otherwise. Now, as in \[24\], we want to use Theorem 5.5 with $\varepsilon=\frac{1}{\sqrt{n}}$ and $X=\mathcal{M}_{+} \times L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right) \times \mathcal{M}$ where $p \in] 1,2\left[, \mathcal{M}_{+}\right.$is the set of nonnegative Radon measures on $\mathbb{R}^{2}$ and $\mathcal{M}$ the set of Radon measures bounded below by $-C_{V}:=-C\left(\left\|m_{V}\right\|_{\infty}^{2}+1\right)$. Let $Q_{n}$ be the image of $\mu_{V}$ by $x \mapsto$ $\left(x, \theta_{x \sqrt{n}}\left(\bar{\nu}_{n}^{\prime}, E_{\nu_{n}}, g_{n}\right)\right)$. We have: 1) The fact that $\mathbf{f}_{n}$ is coercive is proved as in \[24, Lemma 4.4\]. Indeed, if $\left(x_{n}, \nu(n), E(n), g(n)\right)_{n}$ is such that $x_{n} \rightarrow x$ and, for any $R>0$,

$$
\limsup _{n \rightarrow+\infty} \int_{B_{R}} \mathbf{f}_{n}\left(x_{n}+\frac{\lambda}{\sqrt{n}}, \theta_{\lambda}(\nu(n), E(n), g(n))\right) d \lambda<+\infty,
$$

then the integrand is bounded for a.e. $\lambda$. By assumption on $\mathbf{f}_{n}$, for any $n$,

$$
\theta_{\lambda}(\nu(n), E(n), g(n))=\theta_{x_{n} \sqrt{n}+\lambda}\left(\nu_{n}^{\prime}, E_{\nu_{n}}, g_{n}\right),
$$

hence it follows that

$$
(\nu(n), E(n), g(n))=\theta_{x_{n} \sqrt{n}}\left(\nu_{n}^{\prime}, E_{\nu_{n}}, g_{n}\right) .
$$

For any $R>0$, there exists $C_{R}>0$ such that for any $n>0$,

$$
\begin{aligned}
\int_{B_{R}} \mathbf{f}_{n}\left(x_{n}+\frac{\lambda}{\sqrt{n}}, \theta_{\lambda}\left(\nu_{n}, E_{\nu_{n}}, g_{n}\right)\right) d \lambda & =\int_{B_{R}} \frac{1}{\pi} \int_{\mathbb{R}^{2}} \frac{\chi(y)}{m_{V}\left(x_{n}+\frac{\lambda}{\sqrt{n}}\right)} d\left(\theta_{\lambda+x_{n} \sqrt{n}} \# g_{n}(y)\right) d \lambda \\
& =\frac{1}{\pi} \int_{B_{R}} \int_{\mathbb{R}^{2}} \frac{\chi\left(y-x_{n} \sqrt{n}-\lambda\right)}{m_{V}\left(x_{n}+\frac{\lambda}{\sqrt{n}}\right)} d g_{n}(y) d \lambda \\
& =\frac{1}{\pi} \int_{\mathbb{R}^{2}} \chi *\left(\mathbf{1}_{B_{R}\left(x_{n} \sqrt{n}\right)} \frac{1}{m_{V}(\cdot / \sqrt{n})}\right)(y) d g_{n}(y)<C_{R} .
\end{aligned}
$$

This, inequalities (3.6) and the fact that $g_{n}$ is bounded below imply that $g_{n}\left(B_{R}\left(x_{n} \sqrt{n}\right)\right)$ is bounded independently of $n$. Hence by the same argument as in \[24, Lemma 4.4\], we have the convergence of a subsequence of $(\nu(n), E(n), g(n))$. 2) We have the $\Gamma$-liminf property: if $(x(n), \nu(n), E(n), g(n)) \rightarrow(x, \nu, E, g)$ as $n \rightarrow+\infty$, then, by Fatou’s Lemma,

$$
\liminf _{n \rightarrow+\infty} \mathbf{f}_{n}(x(n), \nu(n), E(n), g(n)) \geq \mathbf{f}(x, \nu, E, g):=\frac{1}{\pi} \int \frac{\chi(y)}{m_{V}(x)} d g(y),
$$

obviously if the left-hand side is finite. Therefore, Theorem 5.5 applies and implies that:

- 1.  The sequence of measures $\left(Q_{n}\right)_{n}$ admits a subsequence which converges to a measure $Q$ which has $\mu_{V}$ as first marginal.

- 2.  It holds that $Q$-almost every $(x, \nu, E, g)$ is of the form $\lim _{n \rightarrow+\infty}\left(x_{n}, \theta_{x_{n} \sqrt{n}}\left(\nu_{n}^{\prime}, E_{\nu_{n}}, g_{n}\right)\right)$.

- 3.  The measure $Q$ is $T$-invariant.

- 4.  We have $\liminf _{n \rightarrow+\infty} \mathbf{F}_{n}\left(\nu_{n}^{\prime}, E_{\nu_{n}}, g_{n}\right) \geq \frac{1}{\pi} \int_{\mathbb{R}^{2}}\left(\int_{\mathbb{R}^{2}} \frac{\chi(y)}{m_{V}(x)} d g(y)\right) d Q(x, \nu, E, g)$.

- 5.  $\frac{1}{\pi} \iint \frac{\chi(y)}{m_{V}(x)} d g(y) d Q(x, \nu, E, g)=\int\left(\lim _{R \rightarrow+\infty} f_{B_{R}} \int \frac{\chi(y-\lambda)}{m_{V}(x)} d g(y) d \lambda\right) d Q(x, \nu, E, g)$.

Now we can follow exactly \[24, 24, Section 4.2, Step 3\]. We notice that $P_{n}$ is the marginal of $Q_{n}$ corresponding to the variables $(x, E)$, and deduce from 4) that

$$
\begin{aligned}
\liminf _{n \rightarrow+\infty} \frac{1}{n \pi} W\left(E_{\nu_{n}}, \mathbf{1}_{\mathbb{R}^{2}}\right) & \geq \int\left(\int \chi d g\right) \frac{d Q(x, \nu, E, g)}{m_{V}(x)} \\
& =\int \lim _{R \rightarrow+\infty}\left(\frac{1}{\pi R^{2}} \int \chi * \mathbf{1}_{B_{R}} d g\right) \frac{d Q(x, \nu, E, g)}{m_{V}(x)} \\
& \geq \frac{1}{\pi} \int W(E) \frac{d Q(x, \nu, E, g)}{m_{V}(x)}=\frac{1}{\pi} \int \frac{W(E)}{m_{V}(x)} d P(x, E) .
\end{aligned}
$$

Thus the lower bound (6.1) is proved. The fact that the right-hand side is larger than $\alpha_{V}$ is obvious because the first marginal of $\frac{d P}{m_{V}}$ is the Lebesgue measure.

### 6.3 Proof of the upper bound, the case $\operatorname{Supp}\left(\mu_{V}\right) \neq \mathbb{R}^{2}$

The discussion following Theorem 3.3 permits to reduce the case of $V$ ’s such that $\operatorname{Supp}\left(\mu_{V}\right) \neq \mathbb{R}^{2}$ to the case of a compact support. We now explain how this is done.

Since $\operatorname{Supp}\left(\mu_{V}\right) \neq \mathbb{R}^{2}$, there exists $y \in \mathcal{S}$ which does not belong to the support of $\mu_{\mathcal{V}}$. Let $R$ be a rotation such that $R(N)=y$, then the minimum of $I_{\mathcal{V} \circ R}$ is $\mu_{\mathcal{V} \circ R}=R^{-1} \# \mu_{\mathcal{V}}$ hence $N$ does not belong to its support.

Letting $\varphi=T^{-1} R T$, we have that $\varphi$ is of the form $z \rightarrow \frac{a z+b}{c z+d}$ with $a d-b c=1$, and applying (3.4), (3.5) to $\mathcal{V} \circ R$ we have that

$$
\mu_{V_{\varphi}}=T^{-1} \# \mu_{\mathcal{V} \circ R},
$$

where

$$
\mathcal{V} \circ R(T(x))=V_{\varphi}(x)-\log \left(1+|x|^{2}\right) .
$$

This implies that $\mu_{V_{\varphi}}$ has compact support since $N$ does not belong to the support of $\mu_{\mathcal{V} \circ R}$. Moreover, using (3.4) again to evaluate $\mathcal{V}(R T(x))$ we find for any $x$ such that $R T(x) \neq N$, i.e. $x \neq-d / c$,

$$
\begin{aligned}
& V_{\varphi}(x)=V\left(T^{-1} R T(x)\right)-\log \left(1+\left|T^{-1} R T(x)\right|^{2}\right)+\log \left(1+|x|^{2}\right), \\
& V_{\varphi}(-d / c)=\mathcal{V}(N)+\log \left(1+|d / c|^{2}\right)=\log \left(1+|d / c|^{2}\right)+\liminf _{|x| \rightarrow+\infty}\left\{V(x)-\log \left(1+|x|^{2}\right)\right\} .
\end{aligned}
$$

Finally we find that

$$
V_{\varphi}(x)=V(\varphi(x))-\log \left(1+|\varphi(x)|^{2}\right)+\log \left(1+|x|^{2}\right), \quad V_{\varphi}(-d / c)=\liminf _{y \rightarrow-d / c} V_{\varphi}(y) .
$$

Now we rewrite the discrete energy by changing variables, to find that, writing $w_{n, V}$ instead of $w_{n}$ to clarify the dependence on $V$,

$$
w_{n, V}\left(x_{1}, \ldots, x_{n}\right)=-\sum_{i \neq j}^{n} \log \left|\varphi\left(y_{i}\right)-\varphi\left(y_{j}\right)\right|+n \sum_{i=1}^{n} V\left(\varphi\left(y_{i}\right)\right),
$$

where $x_{i}=\varphi\left(y_{i}\right)$. Now we use the identity (see \[21\], \[13\])

$$
\|T(x)-T(y)\|=\frac{|x-y|}{\sqrt{1+|x|^{2}} \sqrt{1+|y|^{2}}}
$$

applied to $\varphi(x), \varphi(y)$ together with the fact that $\varphi=T^{-1} R T$ and that $R$ is a rotation to get

$$
\|T(x)-T(y)\|=\frac{|\varphi(x)-\varphi(y)|}{\sqrt{1+|\varphi(x)|^{2}} \sqrt{1+|\varphi(y)|^{2}}} .
$$

The two together imply that

$$
\log |\varphi(x)-\varphi(y)|=\log |x-y|+\frac{1}{2} \log \left(1+|\varphi(x)|^{2}\right)+\frac{1}{2} \log \left(1+|\varphi(y)|^{2}\right)-\frac{1}{2} \log \left(1+|x|^{2}\right)-\frac{1}{2} \log \left(1+|y|^{2}\right) .
$$

Replacing in (6.4) shows that

$$
w_{n, V}\left(x_{1}, \ldots, x_{n}\right)=w_{n, V_{\varphi}}\left(y_{1}, \ldots, y_{n}\right)+\sum_{i} \log \left(1+\left|\varphi\left(y_{i}\right)\right|^{2}\right)-\sum_{i} \log \left(1+\left|y_{i}\right|^{2}\right), \quad x_{i}=\varphi\left(y_{i}\right) .
$$

It follows from (6.5) that an upper bound for $\min w_{n, V}$ can be computed by using a minimizer for $w_{n, V_{\varphi}}$ as a test function. But now we recall that $\mu_{V_{\varphi}}$ has compact support, hence the results of \[24\] apply and we find, using the fact that for such a minimizer $\frac{1}{n} \sum_{i} \delta_{y_{i}}$ converges to $\mu_{V_{\varphi}}$,

$$
\min w_{n, V} \leq n^{2} I_{V_{\varphi}}\left(\mu_{V_{\varphi}}\right)-\frac{1}{2} n \log n+\left(\alpha_{V_{\varphi}}+\int \log \left(\frac{1+|\varphi(x)|^{2}}{1+|x|^{2}}\right) d \mu_{V_{\varphi}}(x)\right) n+o(n),
$$

where

$$
\alpha_{V_{\varphi}}=\frac{\alpha_{1}}{\pi}-\frac{1}{2} \int_{\Sigma_{V_{\varphi}}} m_{V_{\varphi}}(x) \log m_{V_{\varphi}}(x) d x, \quad \alpha_{1}:=\min _{\mathcal{A}_{1}} W .
$$

We remark that $I_{V_{\varphi}}\left(\mu_{V_{\varphi}}\right)=I_{V}\left(\mu_{V}\right)$ because $\mu_{V_{\varphi}}=\varphi^{-1} \# \mu_{V}$. Moreover, it follows from (3.6) that

$$
m_{V_{\varphi}}(x)=m_{V}(\varphi(x))\left(\frac{1+|\varphi(x)|^{2}}{1+|x|^{2}}\right)^{2},
$$

which plugged in the expression for $\alpha_{V_{\varphi}}$ and then in (6.6) yields,

$$
\min w_{n, V} \leq n^{2} I_{V}\left(\mu_{V}\right)-\frac{1}{2} n \log n+\alpha_{V} n+o(n),
$$

which matches the lower-bound we already obtained and thus proves Theorem 1.1 in the case where the support of $\mu_{V}$ is not the full plane.

### 6.4 Proof of the upper bound by compactification and conclusion

Here we assume that $\Sigma_{V}=\mathbb{R}^{2}$. Let

$$
\varphi(z):=-\frac{1}{z}=\varphi^{-1}(z) .
$$

Then, using the notations of the previous section, we deduce from (6.3) that

$$
V_{\varphi}(z)=V(\varphi(z))+2 \log |z| .
$$

To simplify exposition and notation, we assume that $\mu_{V}\left(B_{1}\right)=\mu_{V}\left(B_{1}^{c}\right)=1 / 2$, otherwise there would exist $R$ such that $\mu_{V}\left(B_{R}\right)=\mu_{V}\left(B_{R}^{c}\right)=1 / 2$ and we should use the transformation $\varphi_{R}(z)=$ $\varphi_{R}^{-1}(z)=-R z^{-1}$ instead.

Our idea is to cut $\Sigma_{V}=\mathbb{R}^{2}$ into two parts in order to construct a sequence of $2 n$ points associated to a sequence of vector-fields. We will only construct test configurations with an even number of points, again to simplify exposition and avoid unessential technicalities.

Step 1: Reminder of the compact case and notations. We reproduce below \[24, Corollary 4.6\] when $K$ is a compact set of $\mathbb{R}^{2}$. Note that we have replaced there the hypothesis of $T_{\lambda(x)}$ -invariance (which is part of the definition of an admissible $P$ ) by the usual translation invariance. We give in the appendix a direct proof that the two notions are in fact equivalent, it would follow also from the fact that the translation invariance implies that the disintingration measures are themselves invariant (see \[17, Remark 2.4\]).

**Theorem 6.2**. (\[24\]) Let $P$ be a $T$-invariant probability measure on $X=K \times L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$, where $K$ is a compact subset of $\mathbb{R}^{2}$ with $C^{1}$ boundary.

We assume that $P$ has first marginal $d x_{\mid K} /|K|$ and that for $P$-almost every $(x, E)$ we have $E \in \mathcal{A}_{m(x)}$, where $m$ is a smooth function on $K$ bounded above and below by positive constants. Then there exists a sequence $\left\{\nu_{n}=\sum_{i=1}^{n} \delta_{x_{i}}\right\}_{n}$ of empirical measures on $K$ and a sequence $\left\{E_{n}\right\}_{n}$ in $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ such that $\operatorname{div} E_{n}=2 \pi\left(\nu_{n}^{\prime}-m^{\prime}\right)$, such that $E_{n}=0$ outside $K$ and such that $P_{n}:=$ $f_{K} \delta_{\left(x, E_{n}(\sqrt{n} x+.)\right)} d x \rightarrow P$ as $n \rightarrow+\infty$. Moreover

$$
\limsup _{n \rightarrow+\infty} \frac{1}{n \pi} W\left(E_{n}, \mathbf{1}_{\mathbb{R}^{2}}\right) \leq \frac{|K|}{\pi} \int W(E) d P(x, E) .
$$

We write $\mu_{V}=\mu_{V}^{(1)}+\mu_{V}^{(2)}$ where $\mu_{V}^{(1)}:=\mu_{V \mid B_{1}}$ and $\mu_{V}^{(2)}:=\mu_{V \mid \bar{B}_{1}^{c}}$, where $\bar{A}$ denotes the closure of set $A$ in $\mathbb{R}^{2}$. Let $\tilde{\mu}_{V}^{(2)}:=\varphi \# \mu_{V}^{(2)}$, then we have

$$
d \mu_{V}^{(1)}(x)=m_{V}(x) \mathbf{1}_{B_{1}}(x) d x=: m_{V}^{(1)}(x) d x \quad \text { and } \quad d \tilde{\mu}_{V}^{(2)}(x)=m_{V_{\varphi}}(x) \mathbf{1}_{B_{1}}(x) d x=: m_{V_{\varphi}}^{(2)}(x) d x,
$$

where $m_{V_{\varphi}}(x)=m_{V}\left(\varphi^{-1}(x)\right)\left|\operatorname{det}\left(D \varphi_{x}^{-1}\right)\right|$. Note that, by assumption (H2) and (3.6) we have that there exists positive constants $\bar{m}$ and $\underline{m}$ such that, for any $x \in B_{1}$,

$$
0<\underline{m} \leq m_{V}(x) \leq \bar{m} \quad \text { and } \quad 0<\underline{m} \leq m_{V_{\varphi}}(x) \leq \bar{m} .
$$

Moreover the boundary $\partial B_{1}$ is $C^{1}$. Now let $P$ be a $T$-invariant probability measure on $X$ whose first marginal is $\mu_{V}$ and be such that for $P$-almost very $(x, E)$, we have $E \in \mathcal{A}_{m_{V}(x)}$. We can write

$$
P=P^{(1)}+P^{(2)},
$$

where $P^{(1)}$ is the restriction of $P$ to $B_{1} \times L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ with first marginal $\mu_{V}^{(1)}$, and $P^{(2)}$ is the restriction of $P$ to $B_{1}^{c} \times L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ with first marginal $\mu_{V}^{(2)}$. We define $\tilde{P}^{(1)}$ by the relation

$$
d P^{(1)}(x, u)=m_{V}(x)\left|B_{1}\right| d \tilde{P}^{(1)}(x, u),
$$

and then $\tilde{P}^{(1)}$ is a $T$-invariant probability measure on $B_{1} \times L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ with first marginal $d x_{\mid B_{1}} /\left|B_{1}\right|$ and such that, for $\tilde{P}^{(1)}$-a.e. $(x, E), E \in \mathcal{A}_{m_{V}^{(1)}(x)}$. We denote by $\varphi \# P^{(2)}$ the pushforward of $P^{(2)}$ by

$$
(x, E) \mapsto(y, \tilde{E}), \quad \text { where } \quad y:=\varphi(x) \text { and } \tilde{E}:=\left(D \varphi_{y}\right)^{T} E\left(D \varphi_{y} \cdot\right),
$$

where $D \varphi_{x}$ is the differential of $\varphi$ at point $x$. Then if $\operatorname{div} E=2 \pi\left(\nu-m_{V}(x) d x\right)$ we have $\operatorname{div} \tilde{E}=$ $2 \pi\left(\varphi \# \nu-\left|\partial_{z} \varphi(y)\right|^{2} m_{V}(\varphi(y))\right)$ so that for $\varphi \# P^{(2)}$-a.e. $(y, \tilde{E})$ the vector field $\tilde{E}$ belongs to $\mathcal{A}_{m_{V_{\varphi}}(y)}$, since

$$
m_{V_{\varphi}}(y) d y=m_{V}(\varphi(y)) d(\varphi(y))=m_{V}(\varphi(y))\left|\partial_{z} \varphi(y)\right|^{2} d y .
$$

We define $\tilde{P}^{(2)}$ by the relation

$$
d\left(\varphi \# P^{(2)}\right)(y, \tilde{E})=m_{V_{\varphi}}(y)\left|B_{1}\right| d \tilde{P}^{(2)}(y, \tilde{E}),
$$

and then $\tilde{P}^{(2)}$ is a $T$-invariant probability measure on $B_{1} \times L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ with first marginal $d y_{\mid B_{1}} /\left|B_{1}\right|$ and such that, for $\tilde{P}^{(2)}$ a.e. $(y, \tilde{E}), \tilde{E} \in \mathcal{A}_{m_{V_{\varphi}}(y)}$. Step 2: Application of Theorem 6.2. We may now apply Theorem 6.2 to $\tilde{P}^{(1)}$ and $\tilde{P}^{(2)}$. We thus construct a sequence $\left\{\nu_{n}^{(1)}:=\sum_{i=1}^{n} \delta_{x_{i}^{(1)}}\right\}$ of empirical measures on $B_{1}$ and a sequence $\left\{E_{n}^{(1)}\right\}_{n}$ in $L_{\text {loc }}^{p}\left(B_{1}, \mathbb{R}^{2}\right)$ such that

$$
\operatorname{div} E_{n}^{(1)}=2 \pi\left(\left(\nu_{n}^{(1)}\right)^{\prime}-\left(m_{V}^{(1)}\right)^{\prime}\right) \quad \text { and } \quad \tilde{P}_{n}^{1}:=\int_{B_{1}} \delta_{\left(x, E_{n}^{(1)}(\sqrt{n} x+.)\right)} d x \rightarrow \tilde{P}^{(1)}
$$

as $n \rightarrow+\infty$. Moreover, we have

$$
\limsup _{n \rightarrow+\infty} \frac{1}{n \pi} W\left(E_{n}^{(1)}, \mathbf{1}_{\mathbb{R}^{2}}\right) \leq \frac{\left|B_{1}\right|}{\pi} \int W(E) d \tilde{P}^{(1)}(x, E) .
$$

Applying now the same Theorem to $\tilde{P}^{(2)}$, we construct a sequence $\left\{\tilde{\nu}_{n}^{(2)}:=\sum_{i=1}^{n} \delta_{\tilde{x}_{i}^{(2)}}\right\}$ of empirical measures on $B_{1}$ and a sequence $\left\{\tilde{E}_{n}^{(2)}\right\}_{n}$ in $L_{\text {loc }}^{p}\left(B_{1}, \mathbb{R}^{2}\right)$ such that

$$
\operatorname{div} \tilde{E}_{n}^{(2)}=2 \pi\left(\left(\tilde{\nu}_{n}^{(2)}\right)^{\prime}-\left(m_{V_{\varphi}}^{(2)}\right)^{\prime}\right) \quad \text { and } \tilde{P}_{n}^{(2)}:=\int_{B_{1}} \delta_{\left(x, \tilde{E}_{n}^{(2)}(\sqrt{n} x+.)\right)} d x \rightarrow \tilde{P}^{(2)},
$$

as $n \rightarrow+\infty$. Moreover, we have

$$
\limsup _{n \rightarrow+\infty} \frac{1}{n \pi} W\left(\tilde{E}_{n}^{(2)}, \mathbf{1}_{\mathbb{R}^{2}}\right) \leq \frac{\left|B_{1}\right|}{\pi} \int W(\tilde{E}) d \tilde{P}^{(2)}(y, \tilde{E}) .
$$

Step 3: Construction of sequences and conclusion. It is not difficult to see that we can assume $\tilde{x}_{j}^{(2)} \neq 0$ for any $j$ and any $n \geq 2$ (otherwise we translate the point a little bit). Now we set $x_{j}^{(2)}:=\varphi\left(\tilde{x}_{j}^{(2)}\right)$ and in view of (6.7), for each $n$ we define

$$
\nu_{n}^{(2)}:=\varphi \# \tilde{\nu}_{n}^{(2)}=\sum_{j=1}^{n} \delta_{x_{j}^{(2)}} \quad \text { and } \quad E_{n}^{(2)}(x):=\left(D \varphi_{n^{-1 / 2} x}\right)^{T} \tilde{E}_{n}^{(2)}\left(n^{1 / 2} \varphi\left(n^{-1 / 2} x\right)\right) .
$$

Hence, we have a sequence of vector-fields $E_{n}^{(2)}$ of $L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ such that

$$
\operatorname{div} E_{n}^{(2)}=2 \pi\left(\left(\nu_{n}^{(2)}\right)^{\prime}-\left(m_{V}^{(2)}\right)^{\prime}\right)
$$

where $m_{V}^{(2)}(x)=m_{V}(x) \mathbf{1}_{\overline{B_{1}^{c}}}(x)$ is the density of $\mu_{V}^{(2)}$. Below we will use the notation $\left|\partial_{z} \varphi(z)\right|$ for the modulus of the complex derivative of $\varphi$ at the point $z$.

We have, for every $i$,

$$
\begin{aligned}
& W\left(E_{n}^{(2)}, \mathbf{1}_{\mathbb{R}^{2}}\right) \\
& =\lim _{\eta \rightarrow 0}\left(\frac{1}{2} \int_{\mathbb{R}^{2} \backslash \bigcup_{i=1}^{n} B\left(x_{i}^{(2)}, \eta\right)}\left|E_{n}^{(2)}\left(x^{\prime}\right)\right|^{2} d x^{\prime}+\pi n \log \eta\right) \\
& =\lim _{\eta \rightarrow 0}\left(\frac{1}{2} \int_{\mathbb{R}^{2} \backslash \bigcup_{i=1}^{n} B\left(x_{i}^{(2)}, \eta\right)}\left|\left(D \varphi_{n^{-1 / 2} x^{\prime}}\right)^{T} \tilde{E}_{n}^{(2)}\left(n^{1 / 2} \varphi\left(n^{-1 / 2} x^{\prime}\right)\right)\right|^{2} d x^{\prime}+\pi n \log \eta\right) \\
& \left.=\left.\lim _{\eta \rightarrow 0}\left(\left.\frac{1}{2} \int_{\mathbb{R}^{2} \backslash \bigcup_{i=1}^{n} B\left(y_{i}^{(2)},\left|\partial_{z} \varphi\left(x_{i}^{(2)}\right)\right| \eta\right)} \right\rvert\, \tilde{E}_{n}^{\prime}\right)\right|^{2} d y^{\prime}+\pi n \log \eta\right) \\
& =\lim _{\eta \rightarrow 0}\left(\frac{1}{2} \int_{\mathbb{R}^{2} \backslash \bigcup_{i=1}^{n} B\left(y_{i}^{(2)},\left|\partial_{z} \varphi\left(x_{i}^{(2)}\right)\right| \eta\right)}\left|\tilde{E}_{n}^{(2)}\left(y^{\prime}\right)\right|^{2} d y^{\prime}+\pi \sum_{i=1}^{n} \log \left|\partial_{z} \varphi\left(x_{i}\right)\right| \eta-\pi \sum_{i=1}^{n} \log \left|\partial_{z} \varphi\left(x_{i}\right)\right|\right) \\
& =W\left(\tilde{E}_{n}^{(2)}, \mathbf{1}_{\mathbb{R}^{2}}\right)-\pi \sum_{i=1}^{n} \log \left|\partial_{z} \varphi\left(x_{i}\right)\right|
\end{aligned}
$$

where the change of variable is $y^{\prime}=n^{1 / 2} \varphi\left(n^{-1 / 2} x^{\prime}\right)$. Furthermore, we have

$$
\int W(\tilde{E}) d \tilde{P}^{(2)}(y, \tilde{E})=\frac{1}{\left|B_{1}\right|} \int W(\tilde{E}) \frac{d\left(\varphi \# P^{(2)}\right)(y, \tilde{E})}{m_{V_{\varphi}}(y)}=\frac{1}{\left|B_{1}\right|} \int W\left(D \varphi_{y}^{T} E\left(D \varphi_{y} \cdot\right)\right) \frac{d P^{(2)}(x, E)}{m_{V_{\varphi}}(y)}
$$

by change of variable $y=\varphi(x)$ and $\tilde{E}=D \varphi_{y}^{T} E\left(D \varphi_{y} \cdot\right)$. Now we remark that, for $\lambda>0$ and $E \in \mathcal{A}_{m}$,

$$
\begin{aligned}
W(\lambda E(\lambda .)) & =\lim _{R \rightarrow+\infty} \frac{1}{\pi R^{2}} \lim _{\eta \rightarrow 0}\left(\frac{1}{2} \int_{\mathbb{R}^{2} \backslash \bigcup_{i} B\left(y_{i}, \eta\right)} \chi_{R}(y) \lambda^{2}|E(\lambda y)|^{2} d y+\pi \sum_{i} \chi_{R}\left(y_{i}\right) \log \eta\right) \\
& =\lim _{R \rightarrow+\infty} \frac{1}{\pi R^{2}} \lim _{\eta \rightarrow 0}\left(\frac{1}{2} \int_{\mathbb{R}^{2} \backslash \bigcup_{i} B\left(x_{i}, \lambda \eta\right)} \chi_{R}(x / \lambda)|E(x)|^{2} d x+\pi \sum_{i} \chi_{R}\left(x_{i} / \lambda\right) \log \eta\right)
\end{aligned}
$$

where $x=\lambda y$. Thus, setting $R^{\prime}=R \lambda$ and $\eta^{\prime}=\eta \lambda$, we get

$$
\begin{aligned}
W(\lambda E(\lambda .)) & =\lim _{R^{\prime} \rightarrow+\infty} \frac{\lambda^{2}}{\pi R^{\prime 2}} \lim _{\eta^{\prime} \rightarrow 0}\left(\frac{1}{2} \int_{\mathbb{R}^{2} \backslash \bigcup_{i} B\left(x_{i}, \eta^{\prime}\right)} \chi_{R^{\prime}}(x)|E(x)|^{2} d x+\pi \sum_{i} \chi_{R^{\prime}}\left(x_{i}\right)\left(\log \eta^{\prime}-\log \eta\right)\right) \\
& =\lambda^{2}(W(E)-m \log \lambda)
\end{aligned}
$$

Applying this equality with $\lambda=\left|\partial_{z} \varphi(x)\right|^{-1}=\left|\partial_{z} \varphi^{-1}(y)\right|$, we obtain

$$
\begin{aligned}
& \limsup _{n \rightarrow+\infty} \frac{1}{n \pi}\left(W\left(E_{n}^{(2)}, \mathbf{1}_{\mathbb{R}^{2}}\right)+\pi \sum_{i=1}^{n} \log \left|\partial_{z} \varphi\left(x_{i}\right)\right|\right) \\
& \leq \frac{1}{\pi} \int \frac{1}{\left|\partial_{z} \varphi(x)\right|^{2}}\left(W(E)+\log \left|\partial_{z} \varphi(x)\right| m_{V}^{(2)}(x)\right) \frac{d P^{(2)}(x, E)}{m_{V_{\varphi}}(y)},
\end{aligned}
$$

that is to say, because $m_{V}^{(2)}$ is the density of points $\left\{x_{i}\right\}$ as $n \rightarrow+\infty$,

$$
\begin{aligned}
& \limsup _{n \rightarrow+\infty} \frac{1}{n \pi} W\left(E_{n}^{(2)}, \mathbf{1}_{\mathbb{R}^{2}}\right)+\int_{B_{1}^{c}} \log \left|\partial_{z} \varphi(x)\right| d \mu_{V}^{(2)}(x) \\
& \leq \frac{1}{\pi} \int W(E) \frac{d P^{(2)}(x, E)}{m_{V}(x)}+\int_{B_{1}^{c}} \log \left|\partial_{z} \varphi(x)\right| d P^{(2)}(x) .
\end{aligned}
$$

As $\int_{B_{1}^{c}} \log \left|\partial_{z} \varphi(x)\right| d P^{(2)}(x)=\int_{B_{1}^{c}} \log \left|\partial_{z} \varphi(x)\right| d \mu_{V}^{(2)}(x)$, it follows that

$$
\limsup _{n \rightarrow+\infty} \frac{1}{n \pi} W\left(E_{n}^{(2)}, \mathbf{1}_{\mathbb{R}^{2}}\right) \leq \frac{1}{\pi} \int W(E) \frac{d P^{(2)}(x, E)}{m_{V}(x)} .
$$

Finally, we set

$$
\nu_{2 n}:=\nu_{n}^{(1)}+\nu_{n}^{(2)} \quad \text { and } \quad E_{2 n}:=E_{n}^{(1)}+E_{n}^{(2)},
$$

and by (6.8) and (6.9), we have, since $E_{n}^{(1)}$ and $E_{n}^{(2)}$ have disjoint supports,

$$
\begin{aligned}
\limsup _{n \rightarrow+\infty} \frac{1}{n \pi} W\left(E_{n}, \mathbf{1}_{\mathbb{R}^{2}}\right) & \leq \frac{1}{\pi} \int \frac{W(E)}{m_{V}(x)} d P^{(1)}(x, E)+\frac{1}{\pi} \int \frac{W(E)}{m_{V}(x)} d P^{(2)}(x, E) \\
& =\frac{1}{\pi} \int \frac{W(E)}{m_{V}(x)} d P(x, E)
\end{aligned}
$$

which proves (6.2). Furthermore, by changes of variable,

$$
P_{n}^{(1)}:=\int_{B_{1}} \delta_{\left(x, E_{n}^{(1)}(x \sqrt{n}+.)\right)} d \mu_{V}(x) \rightarrow P^{(1)} \quad \text { and } \quad P_{n}^{(2)}:=\int_{B_{1}^{c}} \delta_{\left(x, E_{n}^{(2)}(x \sqrt{n}+.)\right)} d \mu_{V}(x) \rightarrow P^{(2)}
$$

in the weak sense of measure, and it follows that

$$
P_{n}=P_{n}^{(1)}+P_{n}^{(2)} \rightarrow P^{(1)}+P^{(2)}=P .
$$

Part C follows from A and B as in \[24\].

## 7 Consequence: the Logarithmic Energy on the Sphere

The asymptotic expansion of the minimum of the Hamiltonian $w_{n}$ in the case of weakly confining potential that we have - where the minimizing points are allowed to fill the whole plane instead of being confined to a fixed compact set as in the classical case - allows through the use of the inverse stereographic projection (as in \[21\], \[11\], \[13\]) to determine the asymptotic expansion of the optimal logarithmic energy on sphere.

### 7.1 Inverse stereographic projection

Here we recall properties of the inverse stereographic projection used by Hardy and Kuijlaars \[13, 14\] and by Bloom, Levenberg and Wielonsky \[1\] in order to prove Theorem 3.3. Let $\mathcal{S}$ be the sphere of $\mathbb{R}^{3}$ centred at (0, 0, 1/2) of radius $1 / 2, \Sigma$ be an unbounded closed set of $\mathbb{R}^{2}$ and $T: \mathbb{R}^{2} \rightarrow \mathcal{S}$ be the associated inverse stereographic projection defined by

$$
T\left(x_{1}, x_{2}\right)=\left(\frac{x_{1}}{1+|x|^{2}}, \frac{x_{2}}{1+|x|^{2}}, \frac{|x|^{2}}{1+|x|^{2}}\right), \quad \text { for any } x=\left(x_{1}, x_{2}\right) \in \mathbb{R}^{2},
$$

where $\mathbb{R}^{2}:=\left\{\left(x_{1}, x_{2}, 0\right) ; x_{1}, x_{2} \in \mathbb{R}\right\}$. We know that $T$ is a conformal homeomorphism from $\mathbb{C}$ to $\mathcal{S} \backslash\{N\}$ where $N:=(0,0,1)$ is the North pole of $\mathcal{S}$.

We have the following identity:

$$
\|T(x)-T(y)\|=\frac{|x-y|}{\sqrt{1+|x|^{2}} \sqrt{1+|y|^{2}}}, \text { for any } x, y \in \mathbb{R}^{2}
$$

Furthermore, if $|y| \rightarrow+\infty$, we obtain, for any $x \in \mathbb{R}^{2}$ :

$$
\|T(x)-N\|=\frac{1}{\sqrt{1+|x|^{2}}} .
$$

We note $\Sigma_{\mathcal{S}}=T(\Sigma) \cup\{N\}$ the closure of $T(\Sigma)$ in $\mathcal{S}$. Let $\mathcal{M}_{1}(\Sigma)$ be the set of probability measures on $\Sigma$. For $\mu \in \mathcal{M}_{1}(\Sigma)$, we denote by $T \# \mu$ its push-forward measure by $T$ characterized by

$$
\int_{\Sigma_{\mathcal{S}}} f(z) d T \# \mu(z)=\int_{\Sigma} f(T(x)) d \mu(x)
$$

for every Borel function $f: \Sigma_{\mathcal{S}} \rightarrow \mathbb{R}$. The following result is proved in \[13\]:

**Lemma 7.1**. The correspondance $\mu \rightarrow T \# \mu$ is a homeomorphism from the space $\mathcal{M}_{1}(\Sigma)$ to the set of $\mu \in \mathcal{M}_{1}\left(\Sigma_{S}\right)$ such that $\mu(\{N\})=0$.

### 7.2 Asymptotic expansion of the optimal logarithmic energy on the unit sphere

An important case is the equilibrium measure associated to the potential

$$
V(x)=\log \left(1+|x|^{2}\right)
$$

corresponding to the external field $\mathcal{V} \equiv 0$ on $\mathcal{S}$ and where $T \# \mu_{V}$ is the uniform probability measure on $\mathcal{S}$ (see \[13\]). Hence $V$ is an admissible potential and from (3.6) we find

$$
d \mu_{V}(x)=\frac{d x}{\pi\left(1+|x|^{2}\right)^{2}} \quad \text { and } \quad \Sigma_{V}=\mathbb{R}^{2} .
$$

We define

$$
\bar{w}_{n}\left(x_{1}, \ldots, x_{n}\right):=-\sum_{i \neq j}^{n} \log \left|x_{i}-x_{j}\right|+(n-1) \sum_{i=1}^{n} \log \left(1+\left|x_{i}\right|^{2}\right),
$$

and we recall that the logarithmic energy of a configuration $\left(y_{1}, \ldots, y_{n}\right) \in \mathcal{S}^{n}$ is given by

$$
\mathrm{E}_{\log }\left(y_{1}, \ldots, y_{n}\right):=-\sum_{i \neq j}^{n} \log \left\|y_{i}-y_{j}\right\| .
$$

Furthermore, we recall that $\mathcal{E}_{\text {log }}(n)$ denotes the minimal logarithmic energy of $n$ points on $\mathbb{S}^{2}$.

**Lemma 7.2**. For any $\left(x_{1}, \ldots, x_{n}\right) \in\left(\mathbb{R}^{2}\right)^{n}$, we have the following equalities:

$$
\bar{w}_{n}\left(x_{1}, \ldots, x_{n}\right)=\mathrm{E}_{\log }\left(T\left(x_{1}\right), \ldots, T\left(x_{n}\right)\right) \quad \text { and } \quad w_{n}\left(x_{1}, \ldots, x_{n}\right)=\mathrm{E}_{\log }\left(T\left(x_{1}\right), \ldots, T\left(x_{n}\right), N\right),
$$

which imply that

$$
\begin{aligned}
& \left(x_{1}, \ldots, x_{n}\right) \text { minimizes } \bar{w}_{n} \Longleftrightarrow\left(T\left(x_{1}\right), \ldots, T\left(x_{n}\right)\right) \text { minimizes } \mathrm{E}_{\log } \\
& \left(x_{1}, \ldots, x_{n}\right) \text { minimizes } w_{n} \Longleftrightarrow\left(T\left(x_{1}\right), \ldots, T\left(x_{n}\right), N\right) \text { minimizes } \mathrm{E}_{\log } .
\end{aligned}
$$

> [!proof]- Proof
> For any $1 \leq i \leq n$, we set $y_{i}:=T\left(x_{i}\right)$, hence we get, by (7.1),
>
> $$
> \begin{aligned}
> \mathrm{E}_{\log }\left(y_{1}, \ldots, y_{n}\right) & :=-\sum_{i \neq j}^{n} \log \left\|y_{i}-y_{j}\right\| \\
> & =-\sum_{i \neq j}^{n} \log \left\|T\left(x_{i}\right)-T\left(x_{j}\right)\right\| \\
> & =-\sum_{i \neq j}^{n} \log \left(\frac{\left|x_{i}-x_{j}\right|}{\sqrt{1+\left|x_{i}\right|^{2}} \sqrt{1+\left|x_{j}\right|^{2}}}\right) \\
> & =-\sum_{i \neq j}^{n} \log \left|x_{i}-x_{j}\right|+(n-1) \sum_{i=1}^{n} \log \left(1+\left|x_{i}\right|^{2}\right) \\
> & =\bar{w}_{n}\left(x_{1}, \ldots, x_{n}\right) .
> \end{aligned}
> $$
>
> Furthermore, by (7.1), we obtain
>
> $$
> \begin{aligned}
> w_{n}\left(x_{1}, \ldots, x_{n}\right) & =\bar{w}_{n}\left(x_{1}, \ldots, x_{n}\right)+\sum_{i=1}^{n} \log \left(1+\left|x_{i}\right|^{2}\right) \\
> & =-\sum_{i \neq j} \log \left\|y_{i}-y_{j}\right\|-2 \sum_{i=1}^{n} \log \left\|y_{i}-N\right\|=\mathrm{E}_{\log }\left(y_{1}, \ldots, y_{n}, N\right) .
> \end{aligned}
> $$
>
> $\square$



**Lemma 7.3**. If $\left(x_{1}, \ldots, x_{n}\right)$ minimizes $w_{n}$ or $\bar{w}_{n}$, then, for $\nu_{n}:=\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}$, we have

$$
\nu_{n} \rightarrow \mu_{V}, \quad \text { as } n \rightarrow+\infty,
$$

in the weak sense of measures.

> [!proof]- Proof
> Let $\left(x_{1}, \ldots, x_{n}\right)$ be a minimizer of $\bar{w}_{n}$, then $\left(T\left(x_{1}\right), \ldots, T\left(x_{n}\right)\right)$ is a minimizer of $\mathrm{E}_{\text {log }}$. Brauchart, Dragnev and Saff proved in \[4, Proposition 11\] that
>
> $$
> \frac{1}{n} \sum_{i=1}^{n} \delta_{T\left(x_{i}\right)} \rightarrow T \# \mu_{V} .
> $$
>
> As $T \# \mu_{V}(\{N\})=0$, by Lemma 7.1 we get the result. If $\left(x_{1}, \ldots, x_{n}\right)$ is a minimizer of $w_{n}$, then $\left(T\left(x_{1}\right), \ldots, T\left(x_{n}\right), N\right)$ minimizes $\mathrm{E}_{\text {log }}$ and we can use our previous argument because
>
> $$
> \frac{1}{n+1}\left(\sum_{i=1}^{n} \delta_{T\left(x_{i}\right)}+\delta_{N}\right)=\frac{1}{n} \sum_{i=1}^{n} \delta_{T\left(x_{i}\right)}\left(\frac{n}{n+1}\right)+\frac{\delta_{N}}{n+1} \rightarrow T \# \mu_{V},
> $$
>
> in the weak sense of measures, and we have the same conclusion. $\square$



**Lemma 7.4**. If $\left(x_{1}, \ldots, x_{n}\right)$ is a minimizer of $w_{n}$ and if $\nu_{n}:=\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}$ then

$$
\lim _{n \rightarrow+\infty} \int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \nu_{n}(x)=\int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \mu_{V}(x)
$$

There exists minimizers of $\bar{w}_{n}$ for which the same is true.

> [!proof]- Proof
> Let $\left(x_{1}, \ldots, x_{n}\right)$ be a minimizer of $\bar{w}_{n}$. We define $y_{i}:=T\left(x_{i}\right)$ for any $1 \leq i \leq n$ and we notice that
>
> $$
> \int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \nu_{n}(x)=-2 \int_{\mathbb{R}^{2}} \log \left(\frac{1}{\sqrt{1+|x|^{2}}}\right) d \nu_{n}(x)=-2 \int_{\mathcal{S}} \log \|y-N\| d T \# \nu_{n}(y)
> $$
>
> and by Lemma 7.2, $\left(y_{1}, \ldots, y_{n}\right)$ is a minimizer of $\mathrm{E}_{\text {log }}$ on $\mathcal{S}$. Now, denoting by $\sigma$ the normalized Haar measure on SO(3), for any point $y_{0}$ on the sphere we have that the image of $\sigma$ by the map $R \rightarrow R\left(y_{0}\right)$ is the normalized uniform measure on the sphere. Therefore
>
> $$
> -\int_{\mathrm{SO}(3)}\left(\frac{2}{n} \sum_{i} \log \left\|R y_{i}-N\right\|\right) d \sigma(R)=-2 f_{\mathcal{S}} \log \|y-N\| d y,
> $$
>
> where $f$ denotes the average with respect to the uniform measure on $\mathcal{S}$. It follows that for some $R_{1}$ the integrand of left-hand side is no greater than the right-hand side and that for some (possibly identical) $R_{2}$ the reverse is true. Then since SO(3) is connected we may connect $R_{1}$ and $R_{2}$ by a continuous path, and we may further assume that $R y_{i} \neq N$ for every $i$ when $R$ is along this path. Since the integrand of the left-hand side is continuous with respect to $R$ on the path we deduce that there exists a rotated configuration $\left(\bar{y}_{1}, \ldots, \bar{y}_{n}\right)$ such that
>
> $$
> \frac{1}{n} \sum_{i} \log \left\|\bar{y}_{i}-N\right\|=f_{\mathcal{S}} \log \|y-N\| d y .
> $$
>
> But, for any rotation $R$ of $\mathcal{S}$ the rotated configuration of points is still a minimizer. Thus, transporting back to $\mathbb{R}^{2}$ with $T^{-1}$, we obtain a minimizer $\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right)$ of $\bar{w}_{n}$ such that
>
> $$
> \frac{1}{n} \sum_{i} \log \left(1+\left|\bar{x}_{i}\right|^{2}\right)=\int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \mu_{V}(x) .
> $$
>
> If $\left(x_{1}, \ldots, x_{n}\right)$ is a minimizer of $w_{n}$ we use \[4, Theorem 15\] about the optimal point separation which yields the existence of constants $C$ and $n_{0}$ such that for any $n \geq n_{0}$ and any minimizer $\left\{y_{1}, \ldots, y_{n}\right\} \in \mathcal{S}^{n}$ of the logarithmic energy on the sphere, we have
>
> $$
> \min _{i \neq j}\left\|y_{i}-y_{j}\right\|>\frac{C}{\sqrt{n-1}} .
> $$
>
> Letting $y_{i}=T\left(x_{i}\right)$ we have that $\left(N, y_{1}, \ldots, y_{n}\right)$ is a minimizer of the logarithmic energy, hence for any $1 \leq i \leq n$,
>
> $$
> \left\|y_{i}-N\right\|>\frac{C}{\sqrt{n-1}} .
> $$
>
> For $n \geq n_{0}$ and $\delta>0$ sufficiently small, we define, for any $0<r \leq \delta$,
>
> $$
> k(r):=\#\left\{y_{i} \mid y_{i} \in B(N, r) \cap \mathcal{S}\right\},
> $$
>
> and $r_{i}=\left\|y_{i}-N\right\|$. From the separation property there exists a constant $C$ such that $k(r) \leq C r^{2} n$ for any $r$. Hence we have $k(r)=0$ if $r<1 / \sqrt{C n}$. Thus, using integration by parts, for some small enough $c>0$ we have
>
> $$
> \begin{aligned}
> -\sum_{y_{i} \in B(N, \delta)} \log r_{i} & =-\int_{c / \sqrt{n-1}}^{\delta} \log r d k(r) \\
> & =-n(\delta) \log \delta+\int_{c / \sqrt{n-1}}^{\delta} \frac{k(r)}{r} d r
> \end{aligned}
> $$
>
> $$
> \leq-C n \delta^{2} \log \delta+C n \int_{c / \sqrt{n-1}}^{\delta} r d r \leq C \delta^{2} n|\log \delta|
> $$
>
> It follows that
>
> $$
> \lim _{\delta \rightarrow 0} \limsup _{n \rightarrow+\infty}-\frac{1}{n} \int_{B(N, \delta) \cap \mathcal{S}} \log \|y-N\| d T \# \nu_{n}(y)=\lim _{\delta \rightarrow 0} \limsup _{n \rightarrow+\infty}-\frac{1}{n} \sum_{y_{i} \in B(N, \delta)} \log \left\|y_{i}-N\right\|=0 .
> $$
>
> For every integer $n$ and $R>0$ we have
>
> $$
> \int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \nu_{n}(x)=\int_{B_{R}} \log \left(1+|x|^{2}\right) d \nu_{n}(x)+\int_{B_{R}^{c}} \log \left(1+|x|^{2}\right) d \nu_{n}(x)
> $$
>
> By Lemma 7.3, $\nu_{n}$ goes weakly to the measure $\mu_{V}$ on $B_{R}$ for any $R$ hence
>
> $$
> \lim _{R \rightarrow+\infty} \lim _{n \rightarrow+\infty} \int_{B_{R}} \log \left(1+|x|^{2}\right) d \nu_{n}(x)=\lim _{R \rightarrow+\infty} \int_{B_{R}} \log \left(1+|x|^{2}\right) d \mu_{V}(x)=\int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \mu_{V}(x),
> $$
>
> and from (7.2) we have
>
> $$
> \lim _{R \rightarrow+\infty} \limsup _{n \rightarrow+\infty} \frac{1}{n} \int_{B_{R}^{c}} \log \left(1+|x|^{2}\right) d \nu_{n}(x)=0
> $$
>
> Therefore, taking the limits $n \rightarrow+\infty$ and then $R \rightarrow+\infty$ in (7.3) we find
>
> $$
> \lim _{n \rightarrow+\infty} \int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \nu_{n}(x)=\int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \mu_{V}(x)
> $$
>
> The convergence is proved. $\square$



The following result proves the existence of the constant $C$ in the Conjecture 1.2 of Rakhmanov, Saff and Zhou.

**Theorem 7.5**. We have

$$
\mathcal{E}_{\log }(n)=\left(\frac{1}{2}-\log 2\right) n^{2}-\frac{n}{2} \log n+\left(\frac{1}{\pi} \min _{\mathcal{A}_{1}} W+\frac{\log \pi}{2}+\log 2\right) n+o(n), \quad \text { as } n \rightarrow+\infty .
$$

> [!proof]- Proof
> As $\mathrm{E}_{\text {log }}$ is invariant by translation of the 2 -sphere, we work on the sphere $\tilde{\mathbb{S}}^{2}$ of radius 1 and centered at (0, 0, 1). Let $\left(y_{1}, \ldots, y_{n}\right) \in \tilde{\mathbb{S}}^{2}$ be a minimizer of $\mathrm{E}_{\text {log }}$. Without loss of generality, for any $n$, we can choose this configuration such that $y_{i} \neq N$ for any $1 \leq i \leq n$. Hence there exists $\left(x_{1}, \ldots, x_{n}\right)$ such that $\frac{y_{i}}{2}=T\left(x_{i}\right)$ for any $i$ and we get
>
> $$
> \begin{aligned}
> \mathrm{E}_{\log }\left(y_{1}, \ldots, y_{n}\right) & =-\sum_{i \neq j}^{n} \log \left\|y_{i}-y_{j}\right\| \\
> & =-\sum_{i \neq j}^{n} \log \left\|T\left(x_{i}\right)-T\left(x_{j}\right)\right\|-n(n-1) \log 2 \\
> & =\bar{w}_{n}\left(x_{1}, \ldots, x_{n}\right)-n(n-1) \log 2 .
> \end{aligned}
> $$
>
> By Lemma 7.2, $\left(y_{1}, \ldots, y_{n}\right)$ is a minimizer of $\mathrm{E}_{\text {log }}$ if and only if $\left(x_{1}, \ldots, x_{n}\right)$ is a minimizer of $\bar{w}_{n}$. By the lower bound (6.1) and the convergence of Lemma 7.4, we have, for some minimizer $\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right)$ of $\bar{w}_{n}$ :
>
> $$
> \liminf _{n \rightarrow+\infty} \frac{1}{n}\left[\bar{w}_{n}\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right)-n^{2} I_{V}\left(\mu_{V}\right)+\frac{n}{2} \log n\right]
> $$
>
> $$
> \begin{aligned}
> & =\liminf _{n \rightarrow+\infty} \frac{1}{n}\left[w_{n}\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right)-\sum_{i=1}^{n} \log \left(1+\left|\bar{x}_{i}\right|^{2}\right)-n^{2} I_{V}\left(\mu_{V}\right)+\frac{n}{2} \log n\right] \\
> & \geq \alpha_{V}-\int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \mu_{V}(x) .
> \end{aligned}
> $$
>
> The upper bound (6.2) and Lemma 7.2 yield, $\left(x_{1}, \ldots, x_{n}\right)$ being a minimizer of $w_{n}$ :
>
> $$
> \begin{aligned}
> & \limsup _{n \rightarrow+\infty} \frac{1}{n}\left[\bar{w}_{n}\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right)-n^{2} I_{V}\left(\mu_{V}\right)+\frac{n}{2} \log n\right] \\
> & \leq \limsup _{n \rightarrow+\infty} \frac{1}{n}\left[\bar{w}_{n}\left(x_{1}, \ldots, x_{n}\right)-n^{2} I_{V}\left(\mu_{V}\right)+\frac{n}{2} \log n\right] \\
> & =\limsup _{n \rightarrow+\infty} \frac{1}{n}\left[w_{n}\left(x_{1}, \ldots, x_{n}\right)-\sum_{i=1}^{n} \log \left(1+\left|x_{i}\right|^{2}\right)-n^{2} I_{V}\left(\mu_{V}\right)+\frac{n}{2} \log n\right] \\
> & =\alpha_{V}-\int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \mu_{V}(x)
> \end{aligned}
> $$
>
> Thus, we get
>
> $$
> \lim _{n \rightarrow+\infty} \frac{1}{n}\left[\bar{w}_{n}\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right)-n^{2} I_{V}\left(\mu_{V}\right)+\frac{n}{2} \log n\right]=\alpha_{V}-\int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \mu_{V}(x)
> $$
>
> Therefore, we have the following asymptotic expansion, as $n \rightarrow+\infty$, for some minimizer $\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right)$ of $\bar{w}_{n}$ :
>
> $$
> \begin{aligned}
> & \bar{w}_{n}\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right) \\
> & =n^{2} I_{V}\left(\mu_{V}\right)-\frac{n}{2} \log n+\left(\frac{1}{\pi} \min _{\mathcal{A}_{1}} W-\frac{1}{2} \int_{\mathbb{R}^{2}} m_{V}(x) \log m_{V}(x) d x-\int_{\mathbb{R}^{2}} V(x) d \mu_{V}(x)\right) n+o(n)
> \end{aligned}
> $$
>
> We know that $I_{V}\left(\mu_{V}\right)=\frac{1}{2}$ (see \[3, Eq. (2.26)\]) and
>
> $$
> \begin{aligned}
> \int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \mu_{V}(x) & =\frac{1}{\pi} \int_{\mathbb{R}^{2}} \frac{\log \left(1+|x|^{2}\right)}{\left(1+|x|^{2}\right)^{2}} d x \\
> & =2 \int_{0}^{+\infty} \frac{r \log \left(1+r^{2}\right)}{\left(1+r^{2}\right)^{2}} d r \\
> & =-\left[\frac{\log \left(1+r^{2}\right)}{1+r^{2}}\right]_{0}^{+\infty}+\int_{0}^{+\infty} \frac{2 r}{\left(1+r^{2}\right)^{2}} d r \\
> & =-\left[\frac{1}{1+r^{2}}\right]_{0}^{+\infty} \\
> & =1
> \end{aligned}
> $$
>
> Hence we obtain, as $n \rightarrow+\infty$,
>
> $$
> \begin{aligned}
> \bar{w}_{n}\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right) & =\frac{n^{2}}{2}-\frac{n}{2} \log n+\left(\frac{1}{\pi} \min _{\mathcal{A}_{1}} W+\frac{1}{2} \int \log \left(\pi\left(1+|x|^{2}\right)^{2}\right) d \mu_{V}(x)-1\right) n+o(n) \\
> & =\frac{n^{2}}{2}-\frac{n}{2} \log n+\left(\frac{1}{\pi} \min _{\mathcal{A}_{1}} W+\frac{\log \pi}{2}+\int \log \left(1+|x|^{2}\right) d \mu_{V}(x)-1\right) n+o(n) \\
> & =\frac{n^{2}}{2}-\frac{n}{2} \log n+\left(\frac{1}{\pi} \min _{\mathcal{A}_{1}} W+\frac{\log \pi}{2}\right) n+o(n),
> \end{aligned}
> $$
>
> and the asymptotic expansion of $\mathcal{E}_{\log }(n)$ is
>
> $$
> \mathcal{E}_{\log }(n)=\left(\frac{1}{2}-\log 2\right) n^{2}-\frac{n}{2} \log n+\left(\frac{1}{\pi} \min _{\mathcal{A}_{1}} W+\frac{\log \pi}{2}+\log 2\right) n+o(n) .
> $$
>
> $\square$



**Remark 7.6**. It follows from the lower bound proved by Rakhmanov, Saff and Zhou \[20, Theorem 3.1\], that

$$
\begin{aligned}
\frac{1}{\pi} \min _{\mathcal{A}_{1}} W+\frac{\log \pi}{2}+\log 2 & =\lim _{n \rightarrow+\infty} \frac{1}{n}\left[\mathrm{E}_{\log }\left(y_{1}, \ldots, y_{n}\right)-\left(\frac{1}{2}-\log 2\right) n^{2}+\frac{n}{2} \log n\right] \\
& \geq-\frac{1}{2} \log \left[\frac{\pi}{2}\left(1-e^{-a}\right)^{b}\right]
\end{aligned}
$$

where $a:=\frac{2 \sqrt{2 \pi}}{\sqrt{27}}(\sqrt{2 \pi+\sqrt{27}}+\sqrt{2 \pi})$ and $b:=\frac{\sqrt{2 \pi+\sqrt{27}}-\sqrt{2 \pi}}{\sqrt{2 \pi+\sqrt{27}}+\sqrt{2 \pi}}$, and we get

$$
\min _{\mathcal{A}_{1}} W \geq-\frac{\pi}{2} \log \left[2 \pi^{2}\left(1-e^{-a}\right)^{b}\right] \approx-4.6842707 .
$$

### 7.3 Computation of renormalized energy for the triangular lattice and upper bound for the term of order $n$

Sandier and Serfaty proved in \[23, Lemma 3.3\] that

$$
W\left(\Lambda_{1 / 2 \pi}\right)=-\frac{1}{2} \log \left(\sqrt{2 \pi b}|\eta(\tau)|^{2}\right),
$$

where $\Lambda_{1 / 2 \pi}$ is the triangular lattice corresponding to the density $m=1 / 2 \pi, \tau=a+i b=1 / 2+i \frac{\sqrt{3}}{2}$ and $\eta$ is the Dedekind eta function defined, with $q=e^{2 i \pi \tau}$, by

$$
\eta(\tau)=q^{1 / 24} \prod_{n \geq 1}\left(1-q^{n}\right) .
$$

We recall the Chowla-Selberg formula (see \[8\] or \[9, Proposition 10.5.11\] for details):

$$
4 \pi \sqrt{-D} b|\eta(\tau)|^{4}=\prod_{m=1}^{|D|} \Gamma\left(\frac{m}{|D|}\right)^{\frac{w}{2}\left(\frac{D}{m}\right)},
$$

for $\tau$ a root of the integral quadratic equation $\alpha z^{2}+\beta z+\gamma=0$ where $D=\beta^{2}-4 \alpha \gamma<0,\left(\frac{D}{m}\right)$ is the Kronecker symbol, $w$ the number of roots of unity in $\mathbb{Q}(i \sqrt{-D})$ and when the class number of $\mathbb{Q}(i \sqrt{-D})$ is equal to 1. In our case $b=\sqrt{3} / 2, w=6, \alpha=\beta=\gamma=1$ because $\tau$ is a root of unity, hence $D=-3,\left(\frac{-3}{1}\right)=1$ and $\left(\frac{-3}{2}\right)=-1$ by the Gauss Lemma. Finally we obtain

$$
|\eta(\tau)|^{4}=\frac{\Gamma(1 / 3)^{6} \sqrt{3}}{16 \pi^{4}} .
$$

Now it is possible to find the exact value of the renormalized energy of the triangular lattice $\Lambda_{1}$ of density $m=1$ :

$$
W\left(\Lambda_{1}\right)=2 \pi W\left(\Lambda_{1 / 2 \pi}\right)-\pi \frac{\log (2 \pi)}{2}
$$

$$
\begin{aligned}
& =-\pi \log \left(\sqrt{2 \pi b}|\eta(\tau)|^{2}\right)-\pi \frac{\log (2 \pi)}{2} \\
& =\pi \log \pi-\frac{\pi}{2} \log 3-3 \pi \log (\Gamma(1 / 3))+\frac{3}{2} \pi \log 2 \\
& =\pi \log \left(\frac{2 \sqrt{2} \pi}{\sqrt{3} \Gamma(1 / 3)^{3}}\right) \\
& \approx-4.1504128 .
\end{aligned}
$$

Thus, we get

$$
\begin{aligned}
& \frac{1}{\pi} W\left(\Lambda_{1}\right)+\frac{\log \pi}{2}+\log 2 \\
& =\frac{1}{\pi}\left(\pi \log \pi-\frac{\pi}{2} \log 3-3 \pi \log (\Gamma(1 / 3))+\frac{3}{2} \pi \log 2\right)+\frac{\log \pi}{2}+\log 2 \\
& =2 \log 2+\frac{1}{2} \log \frac{2}{3}+3 \log \frac{\sqrt{\pi}}{\Gamma(1 / 3)}=C_{B H S} \approx-0.0556053,
\end{aligned}
$$

and we find exactly the value $C_{B H S}$ conjectured by Brauchart, Hardin and Saff in \[6, Conjecture 4\]. Therefore Conjecture 1.3 is true if and only if the triangular lattice $\Lambda_{1}$ is a global minimizer of $W$ among vector-fields in $\mathcal{A}_{1}$, i.e.

$$
\min _{\mathcal{A}_{1}} W=W\left(\Lambda_{1}\right)=\pi \log \left(\frac{2 \sqrt{2} \pi}{\sqrt{3} \Gamma(1 / 3)^{3}}\right) .
$$

Thus we obtain the following result

**Theorem 7.7**. We have:

- 1.  It holds

  

$$
\lim _{n \rightarrow+\infty} \frac{1}{n}\left[\mathcal{E}_{\log }(n)-\left(\frac{1}{2}-\log 2\right) n^{2}+\frac{n}{2} \log n\right] \leq 2 \log 2+\frac{1}{2} \log \frac{2}{3}+3 \log \frac{\sqrt{\pi}}{\Gamma(1 / 3)} .
$$

- 2.  Conjectures 1.3 and 1.4 are equivalent, i.e. $\min _{\mathcal{A}_{1}} W=W\left(\Lambda_{1}\right) \Longleftrightarrow C=C_{B H S}$.

## Appendix

Here we prove the following

**Proposition 7.8**. Assume $X$ is a Polish space $X$, on which $\mathbb{R}^{n}$ acts continuously. We denote this action $(\lambda, u) \rightarrow \theta_{\lambda} u$ and assume it is separately continuous w.r.t both $\lambda \in \mathbb{R}^{n}$ and $u \in X$. Assume $P$ is a probability measure on $\mathbb{R}^{n} \times X$ which for every $\lambda$ is invariant under the map $(x, u) \rightarrow\left(x, \theta_{\lambda} u\right)$. Then, for any continuous function $x \rightarrow \lambda(x)$ it holds that $P$ is invariant under the map $(x, u) \rightarrow\left(x, \theta_{\lambda}(x) u\right)$.

> [!proof]- Proof
> Let $\Phi$ be any bounded continuous function on $\mathbb{R}^{n} \times X$, we need to prove that for any continuous function $x \rightarrow \lambda(x)$
>
> $$
> \int \Phi(x, u) d P(x, u)=\int \Phi\left(x, \theta_{\lambda(x)} u\right) d P(x, u)
> $$
>
> for any integer $k>0$ we let $\left\{\chi_{i, k}\right\}_{i}$ be a partition of unity on $\mathbb{R}^{n}$ subordinate to the covering of $\mathbb{R}^{n}$ by balls of radius $1 / k$, and we let $x_{i, k}$ belong to the support of $\chi_{i, k}$. Then, from the continuity of $\Phi, \lambda$ and $\theta$, it is straightforward to check that for every $(x, u) \in \mathbb{R}^{n} \times X$ we have
>
> $$
> \lim _{k \rightarrow+\infty} \sum_{i} \chi_{i, k}(x) \Phi\left(x, \theta_{\lambda\left(x_{i, k}\right)} u\right)=\Phi\left(x, \theta_{\lambda(x)} u\right) .
> $$
>
> It follows by dominated convergence that
>
> $$
> \lim _{k \rightarrow+\infty} \sum_{i} \int \chi_{i, k}(x) \Phi\left(x, \theta_{\lambda\left(x_{i, k}\right)} u\right) d P(x, u)=\int \Phi\left(x, \theta_{\lambda(x)} u\right) d P(x, u)
> $$
>
> But by the invariance of $P$ we have
>
> $$
> \int \chi_{i, k}(x) \Phi\left(x, \theta_{\lambda\left(x_{i, k}\right)} u\right) d P(x, u)=\int \chi_{i, k}(x) \Phi(x, u) d P(x, u)
> $$
>
> hence
>
> $$
> \sum_{i} \int \chi_{i, k}(x) \Phi\left(x, \theta_{\lambda\left(x_{i, k}\right)} u\right) d P(x, u)=\int \Phi(x, u) d P(x, u)
> $$
>
> Replacing (7.4) we get the desired result. $\square$



Acknowledgements: We are grateful to Adrien Hardy, Edward B. Saff and Sylvia Serfaty for their interest and helpful discussions. We are also grateful to the anonymous referees for their suggestions, remarks and patience in reading the manuscript.

## References

- [1] T. Bloom, N. Levenberg, and F. Wielonsky. Logarithmic Potential Theory and Large Deviation. Computational Methods and Function Theory, 15(4):555-594, 2015.

- [2] A. Braides. Gamma-Convergence for Beginners. Oxford University Press, 2002.

- [3] J. S. Brauchart. Optimal Logarithmic Energy Points on the Unit Sphere. Mathematics of Computation, 77:1599-1613, 2008.

- [4] J. S. Brauchart, P. D. Dragnev, and E. B. Saff. Riesz External Field Problems on the Hypersphere and Optimal Point Separation. Potential Analysis, pages 1-32, 2014.

- [5] J. S. Brauchart and P. Grabner. Distributing Many Points on Spheres: Minimal Energy and Designs. J. Complexity, 31:293-326, 2015.

- [6] J. S. Brauchart, D. P. Hardin, and E. B. Saff. The Next-Order Term for Optimal Riesz and Logarithmic Energy Asymptotics on the Sphere. Contemporary Mathematics, 578:31-61, 2012.

- [7] P. Chiu. Height of Flat Tori. Proceedings of the American Mathematical Society, 125:723-730, 1997.

- [8] S. Chowla and A. Selberg. On Epstein’s Zeta-Function. Proceedings of the National Academy of Sciences of the United States of America, 35(7):371-374, 1949.

- [9] H. Cohen. Number theory II: Analytic and Modern Methods. Springer, 2007.

- [10] R. Coulangeon and G. Lazzarini. Spherical Designs and Heights of Euclidean Lattices. Journal of Number Theory, 141:288-315, 2014.

- [11] Peter Dragnev. On the Separation of Logarithmic Points on the Sphere. Approximation Theory X: Abstract and Classical Analysis, pages 137-144, 2002.

- [12] O. Frostman. Potentiel d’équilibre et capacité des ensembles. PhD thesis, Faculté des Sciences de Lund, 1935.

<!-- -->

- [13] A. Hardy. A Note on Large Deviations for 2D Coulomb Gas with Weakly Confining Potential. Electronic Communications in Probability, 17(19):1-12, 2012.

- [14] A. Hardy and A. B. J. Kuijlaars. Weakly Admissible Vector Equilibrium Problems. Journal of Approximation Theory, 164:854-868, June 2012.

- [15] A. B. J. Kuijlaars and E. B. Saff. Distributing Many Points on a Sphere. Mathematical Intelligencer, 19:5-11, 1997.

- [16] A. B. J. Kuijlaars and E. B. Saff. Asymptotics For Minimal Discrete Energy on the Sphere. Transactions of the American Mathematical Society, 350(2):523-538, 1998.

- [17] T. Leblé. A Uniqueness Result for Minimizers of the 1D Log-gas Renormalized Energy. Journal of Functional Analysis, 268(7):1649-1677, 2015.

- [18] H. L. Montgomery. Minimal Theta Functions. Glasgow Mathematical Journal, 30, 1988.

- [19] B. Osgood, R. Phillips, and P. Sarnak. Extremals of Determinants of Laplacians. Journal of Functional Analysis, 80:148-211, 1988.

- [20] E. A. Rakhmanov, E. B. Saff, and Y. M. Zhou. Minimal Discrete Energy on the Sphere. Mathematical Research Letters, 1:647-662, 1994.

- [21] E. A. Rakhmanov, E. B. Saff, and Y. M. Zhou. Electrons on the Sphere. Computational Methods and Function Theory, pages 111-127, 1995.

- [22] E. B. Saff and V. Totik. Logarithmic Potentials with External Fields, volume 316 of Grundlehren der Mathematischen Wissenschaften \[Fundamental Principles of Mathematical Sciences\]. Springer-Verlag, Berlin, 1997.

- [23] E. Sandier and S. Serfaty. From the Ginzburg-Landau Model to Vortex Lattice Problems. Communications in Mathematical Physics, 313(3):635-743, 2012.

- [24] E. Sandier and S. Serfaty. 2d Coulomb gases and the renormalized energy. Ann. Probab., 43(4):2026-2083, 2015.

- [25] S. Serfaty. Ginzburg-Landau Vortices, Coulomb Gases, and Renormalized Energies. Journal of Statistical Physics, 154(3):660-680, 072013.

- [26] S. Smale. Mathematical Problems for the Next Century. Mathematical Intelligencer, 20:7-15, 1998.

- [27] G. Wagner. On Means of Distances on the Surface of a Sphere. II. Upper Bounds. Pacific Journal of Mathematics, 154:381-396, 1992.

LAURENT BETERMIN Institut für Angewandte Mathematik, Interdisciplinary Center for Scientific Computing (IWR), Universität Heidelberg, Im Neuenheimer Feld 205, 69120 Heidelberg. Deutschland betermin@uni-heidelberg.de ETIENNE SANDIER Université Paris-Est, LAMA - CNRS UMR 8050,

61, Avenue du Général de Gaulle, 94010 Créteil. France & Institut Universitaire de France sandier@u-pec.fr
