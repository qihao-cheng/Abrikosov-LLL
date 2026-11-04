---
title: "The sphere packing problem in dimension 8"
author: ["Maryna Viazovska"]
---

Maryna Viazovska

[原版 PDF](source.pdf) · [全部论文](../../../library.md)

> [!abstract] Abstract
> In this paper we prove that no packing of unit balls in Euclidean space $\mathbb{R}^{8}$ has density greater than that of the $E_{8}$-lattice packing.

April 5, 2017

Keywords: Sphere packing, Modular forms, Fourier analysis AMS subject classification: 52C17, 11F03, 11F30

## 1 Introduction

The sphere packing constant measures which portion of $d$-dimensional Euclidean space can be covered by non-overlapping unit balls. More precisely, let $\mathbb{R}^{d}$ be the Euclidean vector space equipped with distance $\|\cdot\|$ and Lebesgue measure $\operatorname{Vol}(\cdot)$. For $x \in \mathbb{R}^{d}$ and $r \in \mathbb{R}_{>0}$ we denote by $B_{d}(x, r)$ the open ball in $\mathbb{R}^{d}$ with center $x$ and radius $r$. Let $X \subset \mathbb{R}^{d}$ be a discrete set of points such that $\|x-y\| \geq 2$ for any distinct $x, y \in X$. Then the union

$$
\mathcal{P}=\bigcup_{x \in X} B_{d}(x, 1)
$$

is a sphere packing. If $X$ is a lattice in $\mathbb{R}^{d}$ then we say that $\mathcal{P}$ is a lattice sphere packing. The finite density of a packing $\mathcal{P}$ is defined as

$$
\Delta_{\mathcal{P}}(r):=\frac{\operatorname{Vol}\left(\mathcal{P} \cap B_{d}(0, r)\right)}{\operatorname{Vol}\left(B_{d}(0, r)\right)}, \quad r>0 .
$$

We define the density of a packing $\mathcal{P}$ as the limit superior

$$
\Delta_{\mathcal{P}}:=\limsup _{r \rightarrow \infty} \Delta_{\mathcal{P}}(r) .
$$

The number be want to know is the supremum over all possible packing densities

$$
\Delta_{d}:=\sup _{\substack{\mathcal{P} \subset \mathbb{R}^{d} \\ \text { sphere packing }}} \Delta_{\mathcal{P}},
$$

called the sphere packing constant. For which dimensions do we know the exact value of $\Delta_{d}$ ? Trivially, in dimension 1 we have $\Delta_{1}=1$. It has long been known that a best packing in dimension 2 is the familiar hexagonal lattice packing, in which each disk is touching six others. The first proof of this result was given by A. Thue at the beginning ot twentieth century \[18\]. However, his proof was considered by some experts incomplete. A rigorous proof was given by L. Fejes Tóth in 1940s \[10\]. The density of the hexagonal lattice packing is $\frac{\pi}{\sqrt{12}}$, therefore $\Delta_{2}=\frac{\pi}{\sqrt{12}} \approx 0.90690$. The packing problem in dimension 3 turned out to be more difficult. Johannes Kepler conjectured in his essay "On the six-cornered snowflake" (1611) that no arrangement of equally sized spheres filling space has density greater than $\frac{\pi}{\sqrt{18}}$. This density is attained by the face-centered cubic packing and also by uncountably many non-lattice packings. The Kepler conjecture was famously proven by T. Hales in 1998 \[11\] and therefore we know that $\Delta_{3}=\frac{\pi}{\sqrt{18}} \approx 0.74048$. In 2015 Hales and his 21 coauthors published a complete formal proof of the Kepler conjecture that can be verified by automated proof checking software. Before now, the exact values of the sphere packing constants in all dimensions greater than 3 have been unknown. A list of conjectural best packings in dimensions less than 10 can be found in \[6\]. Upper bounds for the sphere packing constants $\Delta_{d}$ as $d \leq 36$ are given in \[4\]. Surprisingly enough, these upper bounds and known lower bounds on $\Delta_{d}$ are extremely close in dimensions $d=8$ and $d=24$.

The main result of this paper is the proof that

$$
\Delta_{8}=\frac{\pi^{4}}{384} \approx 0.25367 .
$$

This is the density of the $E_{8}$-lattice sphere packing. Recall that the $E_{8}$-lattice $\Lambda_{8} \subset \mathbb{R}^{8}$ is given by

$$
\Lambda_{8}=\left\{\left.\left(x_{i}\right) \in \mathbb{Z}^{8} \cup\left(\mathbb{Z}+\frac{1}{2}\right)^{8} \right\rvert\, \sum_{i=1}^{8} x_{i} \equiv 0(\bmod 2)\right\} .
$$

$\Lambda_{8}$ is the unique up to isometry positive-definite, even, unimodular lattice of rank 8. The name derives from the fact that it is the root lattice of the $E_{8}$ root system. The minimal distance between two points in $\Lambda_{8}$ is $\sqrt{2}$. The $E_{8}$-lattice sphere packing is the packing of unit balls with centers at $\frac{1}{\sqrt{2}} \Lambda_{8}$. Our main result is

**Theorem 1**. No packing of unit balls in Euclidean space $\mathbb{R}^{8}$ has density greater than that of the $E_{8}$-lattice packing.

Furthermore, our proof of Theorem 1 combined with arguments given in \[4, Section 8\] implies that the $E_{8}$-lattice sphere packing is the unique periodic packing of maximal density.

The paper is organized as follows. In Section 2 we explain the idea of the proof of Theorem 1 and describe the methods we use. In Section 3 we give a brief overview of the theory of modular forms. In Section 4 we construct supplementary radial functions $a$, $b: \mathbb{R}^{8} \rightarrow i \mathbb{R}$, which are eigenfunctions of the Fourier transform and have double zeroes at almost all points of $\Lambda_{8}$. This construction is crucial for our proof of Theorem 1. Finally, in Section 5 we complete the proof.

## 2 Linear programming bounds

Our proof of Theorem 1 is based on linear programming bounds. This technique was successfully applied to obtain upper bounds in a wide range of discrete optimization problems such as error-correcting codes \[7\], equal weight quadrature formulas \[8\], and spherical codes \[13, 16\]. In exceptional cases linear programming bounds are optimal \[5\]. However, in general linear programming bounds are not sharp and it is an open question how big the errors of such bounds can be. It is known \[2\] that the linear programming bounds for the minimal number of points in an equal weight quadrature formula on the sphere $S^{d}$ are asymptotically optimal up to a constant depending on $d$. Linear programming bounds can also be applied to the sphere packing problem. Kabatiansky and Levenshtein \[13\] deduced upper bounds for sphere packing from their results on spherical codes.

In 2003 Cohn and Elkies \[4\] developed linear programming bounds that apply directly to sphere packings. Using their new method they improved the previously known upper bounds for the sphere packing constant in dimensions from 4 to 36 . The most striking results obtained by this technique are upper bounds for dimensions 8 and 24. For example, their upper bound for $\Delta_{8}$ was only 1.000001 times greater than the lower bound, which is given by the density of the $E_{8}$ sphere packing. This bound can be improved even further by more extensive computer computations.

We explain the Cohn-Elkies linear programming bounds in more detail. To this end we recall a few definitions from Fourier analysis. The Fourier transform of an $L^{1}$ function $f: \mathbb{R}^{d} \rightarrow \mathbb{C}$ is defined as

$$
\mathcal{F}(f)(y)=\widehat{f}(y):=\int_{\mathbb{R}^{d}} f(x) e^{-2 \pi i x \cdot y} d x, \quad y \in \mathbb{R}^{d}
$$

where $x \cdot y=\frac{1}{2}\|x\|^{2}+\frac{1}{2}\|y\|^{2}-\frac{1}{2}\|x-y\|^{2}$ is the standard scalar product in $\mathbb{R}^{d}$. A $C^{\infty}$ function $f: \mathbb{R}^{d} \rightarrow \mathbb{C}$ is called a Schwartz function if it tends to zero as $\|x\| \rightarrow \infty$ faster then any inverse power of $\|x\|$, and the same holds for all partial derivatives of $f$. The set of all Schwartz functions is called the Schwartz space. The Fourier transform is an automorphism of this space. We will also need the following wider class of functions. We say that a function $f: \mathbb{R}^{d} \rightarrow \mathbb{C}$ is admissible if there is a constant $\delta>0$ such that $|f(x)|$ and $|\widehat{f}(x)|$ are bounded above by a constant times $(1+|x|)^{-d-\delta}$. The following theorem is the key result of \[4\]:

**Theorem 2**. (Cohn, Elkies \[4\]) Suppose that $f: \mathbb{R}^{d} \rightarrow \mathbb{R}$ is an admissible function, is not identically zero, and satisfies:

$$
f(x) \leq 0 \text { for }\|x\| \geq 1
$$

and

$$
\widehat{f}(x) \geq 0 \text { for all } x \in \mathbb{R}^{d} .
$$

Then the density of $d$-dimensional sphere packings is bounded above by

$$
\frac{f(0)}{\widehat{f}(0)} \cdot \frac{\pi^{\frac{d}{2}}}{2^{d} \Gamma\left(\frac{d}{2}+1\right)}=\frac{f(0)}{\widehat{f}(0)} \cdot \operatorname{Vol} B_{d}\left(0, \frac{1}{2}\right) .
$$

Without loss of generality we can assume that a function $f$ in Theorem 2 is radial, i. e. its value at each point depends only on the distance between the point and the origin \[4, p. 695\]. For a radial function $f_{0}: \mathbb{R}^{d} \rightarrow \mathbb{R}$ we will denote by $f_{0}(r)$ the common value of $f_{0}$ on vectors of length $r$. Henceforth we assume $d=8$. The Poisson summation formula implies

$$
\sum_{\ell \in \frac{1}{\sqrt{2}} \Lambda_{8}} f(\ell)=2^{4} \sum_{\ell \in \sqrt{2} \Lambda_{8}} \widehat{f}(\ell) .
$$

Hence, if a function $f$ satisfies conditions (1) and (2) then

$$
\frac{f(0)}{\widehat{f}(0)} \geq 2^{4} .
$$

We say that an admissible function $f: \mathbb{R}^{8} \rightarrow \mathbb{R}$ is optimal if it satisfies (1), (2) and $f(0) / \widehat{f}(0)=2^{4}$.

The main step in our proof of Theorem 1 is the explicit construction of an optimal function. It will be convenient for us to scale this function by $\sqrt{2}$.

**Theorem 3**. There exists a radial Schwartz function $g: \mathbb{R}^{8} \rightarrow \mathbb{R}$ which satisfies:

$$
\begin{aligned}
& g(x) \leq 0 \text { for }\|x\| \geq \sqrt{2}, \\
& \widehat{g}(x) \geq 0 \text { for all } x \in \mathbb{R}^{8}, \\
& g(0)=\widehat{g}(0)=1 .
\end{aligned}
$$

Moreover, the values $g(x)$ and $\widehat{g}(x)$ do not vanish for all vectors $x$ with $\|x\|^{2} \notin 2 \mathbb{Z}_{>0}$.

Theorem 2 applied to the optimal function $f(x)=g(\sqrt{2} x)$ immediately implies Theorem 1. Additionally, the function $g$ satisfies the conclusions of \[4, Conjecture 8.1\]. This implies the uniqueness of the densest periodic sphere packing in $\mathbb{R}^{8}$.

Let us briefly explain our strategy for the proof of Theorem 3. First, we observe that conditions (3)-(5) imply additional properties of the function $g$. Suppose that there exists a Schwartz function $g$ such that the conditions (3)-(5) hold. The Poisson summation formula states

$$
\sum_{\ell \in \Lambda_{8}} g(\ell)=\sum_{\ell \in \Lambda_{8}} \widehat{g}(\ell) .
$$

Since $\|\ell\| \geq \sqrt{2}$ for all $\ell \in \Lambda_{8} \backslash\{0\}$, conditions (3) and (5) imply

$$
\sum_{\ell \in \Lambda_{8}} g(\ell) \leq g(0)=1 .
$$

On the other hand, conditions (4) and (5) imply

$$
\sum_{\ell \in \Lambda_{8}} \widehat{g}(\ell) \geq \widehat{g}(0)=1
$$

Therefore, we deduce that $g(\ell)=\widehat{g}(\ell)=0$ for all $\ell \in \Lambda_{8} \backslash\{0\}$. Moreover, the first derivatives $\frac{d}{d r} g(r)$ and $\frac{d}{d r} \widehat{g}(r)$ also vanish at all $\Lambda_{8}$-lattice points of length bigger than $\sqrt{2}$. We will say that $g$ and $\widehat{g}$ have double zeroes at these points. This property gives us a hint on constructing the function $g$ explicitly.

In Section 5 a function $g$ satisfying (3)-(5) is given in a closed form. Namely, it is defined as an integral transform (Laplace transform) of a modular form of a certain kind. The next section is a brief introduction to the theory of modular forms.

## 3 Modular forms

Let $\mathbb{H}$ be the upper half-plane $\{z \in \mathbb{C} \mid \operatorname{Im}(z)>0\}$. The modular group $\Gamma(1):=\operatorname{PSL}_{2}(\mathbb{Z})$ acts on $\mathbb{H}$ by linear fractional transformations

$$
\left(\begin{array}{ll}
a & b \\
c & d
\end{array}\right) z:=\frac{a z+b}{c z+d} .
$$

Let $N$ be a positive integer. The level $N$ principal congruence subgroup of $\Gamma(1)$ is

$$
\Gamma(N):=\left\{\left(\begin{array}{ll}
a & b \\
c & d
\end{array}\right) \in \Gamma(1) \left\lvert\,\left(\begin{array}{ll}
a & b \\
c & d
\end{array}\right) \equiv\left(\begin{array}{ll}
1 & 0 \\
0 & 1
\end{array}\right) \bmod N\right.\right\} .
$$

A subgroup $\Gamma \subset \Gamma(1)$ is called a congruence subgroup if $\Gamma(N) \subset \Gamma$ for some $N \in \mathbb{N}$. An important example of a congruence subgroup is

$$
\Gamma_{0}(N):=\left\{\left.\left(\begin{array}{ll}
a & b \\
c & d
\end{array}\right) \in \Gamma(1) \right\rvert\, c \equiv 0 \bmod N\right\} .
$$

Let $z \in \mathbb{H}, k \in \mathbb{Z}$, and $\left(\begin{array}{cc}a & b \\ c & d\end{array}\right) \in \operatorname{SL}_{2}(\mathbb{Z})$. The automorphy factor of weight $k$ is defined as

$$
j_{k}\left(z,\left(\begin{array}{ll}
a & b \\
c & d
\end{array}\right)\right):=(c z+d)^{-k} .
$$

The automorphy factor satisfies the chain rule

$$
j_{k}\left(z, \gamma_{1} \gamma_{2}\right)=j_{k}\left(z, \gamma_{2}\right) j_{k}\left(\gamma_{2} z, \gamma_{1}\right) .
$$

Let $F$ be a function on $\mathbb{H}$ and $\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})$. Then the slash operator acts on $F$ by

$$
\left(\left.F\right|_{k} \gamma\right)(z):=j_{k}(z, \gamma) F(\gamma z) .
$$

The chain rule implies

$$
\left.F\right|_{k} \gamma_{1} \gamma_{2}=\left.\left(\left.F\right|_{k} \gamma_{1}\right)\right|_{k} \gamma_{2} .
$$

A (holomorphic) modular form of integer weight $k$ and congruence subgroup $\Gamma$ is a holomorphic function $f: \mathbb{H} \rightarrow \mathbb{C}$ such that:

- 1.  $\left.f\right|_{k} \gamma=f$ for all $\gamma \in \Gamma$ and

- 2.  for each $\alpha \in \Gamma(1)$ the function $\left.f\right|_{k} \alpha$ has Fourier expansion

  

$$
\left.f\right|_{k} \alpha(z)=\sum_{n=0}^{\infty} c_{f}\left(\alpha, \frac{n}{n_{\alpha}}\right) e^{2 \pi i \frac{n}{n_{\alpha}} z}
$$

  for some $n_{\alpha} \in \mathbb{N}$ and Fourier coefficients $c_{f}(\alpha, m) \in \mathbb{C}$.

Let $M_{k}(\Gamma)$ be the space of modular forms of weight $k$ for the congruence subgroup $\Gamma$. A key fact in the theory of modular forms is that the spaces $M_{k}(\Gamma)$ are finite dimensional.

We consider several examples of modular forms. For an even integer $k \geq 4$ we define the weight $k$ Eisenstein series as

$$
E_{k}(z):=\frac{1}{2 \zeta(k)} \sum_{(c, d) \in \mathbb{Z}^{2} \backslash(0,0)}(c z+d)^{-k} .
$$

Since the sum converges absolutely, it is easy to see that $E_{k} \in M_{k}(\Gamma(1))$. The Eisenstein series possesses the Fourier expansion

$$
E_{k}(z)=1+\frac{2}{\zeta(1-k)} \sum_{n=1}^{\infty} \sigma_{k-1}(n) e^{2 \pi i n z},
$$

where $\sigma_{k-1}(n)=\sum_{d \mid n} d^{k-1}$. In particular, we have

$$
\begin{aligned}
& E_{4}(z)=1+240 \sum_{n=1}^{\infty} \sigma_{3}(n) e^{2 \pi i n z}, \\
& E_{6}(z)=1-504 \sum_{n=1}^{\infty} \sigma_{5}(n) e^{2 \pi i n z} .
\end{aligned}
$$

The infinite sum (9) does not converge absolutely for $k=2$. On the other hand, the expression (10) converges to a holomorphic function on the upper half-plane and therefore we set

$$
E_{2}(z):=1-24 \sum_{n=1}^{\infty} \sigma_{1}(n) e^{2 \pi i n z} .
$$

This function is not modular, but it satisfies

$$
z^{-2} E_{2}\left(\frac{-1}{z}\right)=E_{2}(z)-\frac{6 i}{\pi} \frac{1}{z} .
$$

The proof of this identity can be found in \[20, Section 2.3\]. The weight two Eisenstein series $E_{2}$ is an example of a quasimodular form \[20, Section 5.1\].

Another example of modular forms we consider are theta functions \[20, Section 3.1\]. We define three theta functions (so-called "Thetanullwerte") as

$$
\begin{aligned}
& \theta_{00}(z)=\sum_{n \in \mathbb{Z}} e^{\pi i n^{2} z}, \\
& \theta_{01}(z)=\sum_{n \in \mathbb{Z}}(-1)^{n} e^{\pi i n^{2} z}, \\
& \theta_{10}(z)=\sum_{n \in \mathbb{Z}} e^{\pi i\left(n+\frac{1}{2}\right)^{2} z} .
\end{aligned}
$$

The group $\Gamma(1)$ is generated by the elements $T=\left(\begin{array}{ll}1 & 1 \\ 0 & 1\end{array}\right)$ and $S=\left(\begin{array}{cc}0 & 1 \\ -1 & 0\end{array}\right)$. These elements act on the fourth powers of the theta functions in the following way

$$
\begin{aligned}
& z^{-2} \theta_{00}^{4}\left(\frac{-1}{z}\right)=-\theta_{00}^{4}(z), \\
& z^{-2} \theta_{01}^{4}\left(\frac{-1}{z}\right)=-\theta_{10}^{4}(z), \\
& z^{-2} \theta_{10}^{4}\left(\frac{-1}{z}\right)=-\theta_{01}^{4}(z),
\end{aligned}
$$

and

$$
\begin{aligned}
\theta_{00}^{4}(z+1) & =\theta_{01}^{4}(z), \\
\theta_{01}^{4}(z+1) & =\theta_{00}^{4}(z), \\
\theta_{10}^{4}(z+1) & =-\theta_{10}^{4}(z) .
\end{aligned}
$$

Moreover, these three theta functions satisfy the Jacobi identity

$$
\theta_{01}^{4}+\theta_{10}^{4}=\theta_{00}^{4} .
$$

The theta functions $\theta_{00}^{4}, \theta_{01}^{4}$, and $\theta_{10}^{4}$ belong to $M_{2}(\Gamma(2))$. A weakly-holomorphic modular form of integer weight $k$ and congruence subgroup $\Gamma$ is a holomorphic function $f: \mathbb{H} \rightarrow \mathbb{C}$ such that:

- 1.  $\left.f\right|_{k} \gamma=f$ for all $\gamma \in \Gamma$,

- 2.  for each $\alpha \in \Gamma(1)$ the function $\left.f\right|_{k} \alpha$ has Fourier expansion

  

$$
\left.f\right|_{k} \alpha(z)=\sum_{n=n_{0}}^{\infty} c_{f}\left(\alpha, \frac{n}{n_{\alpha}}\right) e^{2 \pi i \frac{n}{n_{\alpha}} z}
$$

  for some $n_{0} \in \mathbb{Z}$ and $n_{\alpha} \in \mathbb{N}$.

For an $m$-periodic holomorphic function $f$ and $n \in \frac{1}{m} \mathbb{Z}$ we will denote the $n$-th Fourier coefficient of $f$ by $c_{f}(n)$ so that

$$
f(z)=\sum_{n \in \frac{1}{m} \mathbb{Z}} c_{f}(n) e^{2 \pi i n z} .
$$

We denote the space of weakly-holomorphic modular forms of weight $k$ and group $\Gamma$ by $M_{k}^{!}(\Gamma)$. The spaces $M_{k}^{!}(\Gamma)$ are infinite dimensional. Probably the most famous weakly-holomorphic modular form is the elliptic j-invariant

$$
j:=\frac{1728 E_{4}^{3}}{E_{4}^{3}-E_{6}^{2}} .
$$

This function belongs to $M_{0}^{!}(\Gamma(1))$ and has the Fourier expansion

$$
j(z)=q^{-1}+744+196884 q+21493760 q^{2}+864299970 q^{3}+20245856256 q^{4}+O\left(q^{5}\right)
$$

where $q=e^{2 \pi i z}$. Using a simple computer algebra system such as PARI GP or Mathematica one can compute the first hundred terms of this Fourier expansion within a few seconds. An important question is to find an asymptotic formula for $c_{j}(n)$, the $n$-th Fourier coefficient of $j$. Using the Hardy-Ramanujan circle method \[17, p. 460-461\] or the non-holomorphic Poincaré series \[15\] one can show that

$$
c_{j}(n)=\frac{2 \pi}{\sqrt{n}} \sum_{k=1}^{\infty} \frac{A_{k}(n)}{k} I_{1}\left(\frac{4 \pi \sqrt{n}}{k}\right) \quad n \in \mathbb{Z}_{>0}
$$

where

$$
A_{k}(n)=\sum_{\substack{h \bmod k \\(h, k)=1}} e^{\frac{-2 \pi i}{k}\left(n h+h^{\prime}\right)}, \quad h h^{\prime} \equiv-1(\bmod k),
$$

and $I_{\alpha}(x)$ denotes the modified Bessel function of the first kind defined as in \[1, Section 9.6\]. A similar convergent asymptotic expansion holds for the Fourier coefficients of any weakly holomorphic modular form \[12, p.660-662\], \[3, Propositions 1.10 and 1.12\]. Such a convergent expansion implies effective estimates for the Fourier coefficients.

For a comprehensive introduction to the theory of modular forms we refer the reader to \[20\] and \[9\].

## 4 Fourier eigenfunctions with double zeroes at lattice points

In this section we construct two radial Schwartz functions $a, b: \mathbb{R}^{8} \rightarrow i \mathbb{R}$ such that

$$
\begin{aligned}
& \mathcal{F}(a)=a \\
& \mathcal{F}(b)=-b
\end{aligned}
$$

which double zeroes at all $\Lambda_{8}$-vectors of length greater than $\sqrt{2}$. Recall that each vector of $\Lambda_{8}$ has length $\sqrt{2 n}$ for some $n \in \mathbb{N}_{\geq 0}$. We define $a$ and $b$ so that their values are purely imaginary because this simplifies some of our computations. We will show in Section 5 that an appropriate linear combination of functions $a$ and $b$ satisfies conditions (3)-(5).

First, we will define the function $a$. To this end we consider the following weakly holomorphic modular forms:

$$
\begin{aligned}
\varphi_{-2} & :=\frac{-1728 E_{4} E_{6}}{E_{4}^{3}-E_{6}^{2}}, \\
\varphi_{-4} & :=\frac{1728 E_{4}^{2}}{E_{4}^{3}-E_{6}^{2}} .
\end{aligned}
$$

The modular form $E_{4}^{3}-E_{6}^{2}$ does not vanish in the upper half-plain, hence $\varphi_{-2}$ and $\varphi_{-4}$ have no poles in $\mathbb{H}$. Analogously to (20), the Fourier coefficients of $\varphi_{-2}$ and $\varphi_{-4}$ satisfy

$$
c_{\varphi_{\kappa}}(n)=2 \pi n^{\frac{\kappa-1}{2}} \sum_{k=1}^{\infty} \frac{A_{k}(n)}{k} I_{1-\kappa}\left(\frac{4 \pi \sqrt{n}}{k}\right) \quad n \in \mathbb{Z}_{>0}, \kappa=-2,-4 .
$$

We define

$$
\begin{aligned}
\phi_{-4} & :=\varphi_{-4}, \\
\phi_{-2} & :=\varphi_{-4} E_{2}+\varphi_{-2}, \\
\phi_{0} & :=\varphi_{-4} E_{2}^{2}+2 \varphi_{-2} E_{2}+j-1728 .
\end{aligned}
$$

The function $\phi_{0}(z)$ is not modular; however the identity (12) implies the following transformation rule:

$$
\phi_{0}\left(\frac{-1}{z}\right)=\phi_{0}(z)-\frac{12 i}{\pi} \frac{1}{z} \phi_{-2}(z)-\frac{36}{\pi^{2}} \frac{1}{z^{2}} \phi_{-4}(z) .
$$

Moreover, we have

$$
\begin{aligned}
\phi_{-2} & =-3 D\left(\varphi_{-4}\right)+3 \varphi_{-2}, \\
\phi_{0} & =12 D^{2}\left(\varphi_{-4}\right)-36 D\left(\varphi_{-2}\right)+24 j-17856,
\end{aligned}
$$

where $D f(z)=\frac{1}{2 \pi i} \frac{d}{d z} f(z)$. These identities combined with (20) and (25) give the asymptotic formula for the Fourier coefficients $c_{\phi_{-4}}(n), c_{\phi_{-2}}(n)$, and $c_{\phi_{0}}(n)$. The first several terms of the corresponding Fourier expansions are

$$
\begin{aligned}
\phi_{-4}(z) & =q^{-1}+504+73764 q+2695040 q^{2}+54755730 q^{3}+O\left(q^{4}\right), \\
\phi_{-2}(z) & =720+203040 q+9417600 q^{2}+223473600 q^{3}+3566782080 q^{4}+O\left(q^{5}\right), \\
\phi_{0}(z) & =518400 q+31104000 q^{2}+870912000 q^{3}+15697152000 q^{4}+O\left(q^{5}\right),
\end{aligned}
$$

where $q=e^{2 \pi i z}$. For $x \in \mathbb{R}^{8}$ we define

$$
\begin{aligned}
a(x) & :=\int_{-1}^{i} \phi_{0}\left(\frac{-1}{z+1}\right)(z+1)^{2} e^{\pi i\|x\|^{2} z} d z+\int_{1}^{i} \phi_{0}\left(\frac{-1}{z-1}\right)(z-1)^{2} e^{\pi i\|x\|^{2} z} d z \\
& -2 \int_{0}^{i} \phi_{0}\left(\frac{-1}{z}\right) z^{2} e^{\pi i\|x\|^{2} z} d z+2 \int_{i}^{i \infty} \phi_{0}(z) e^{\pi i\|x\|^{2} z} d z
\end{aligned}
$$

We observe that the contour integrals in (35) converge absolutely and uniformly for $x \in \mathbb{R}^{8}$. Indeed, $\phi_{0}(z)=O\left(e^{-2 \pi i z}\right)$ as $\operatorname{Im}(z) \rightarrow \infty$. Therefore, $a(x)$ is well defined. Now we prove that $a$ satisfies condition (21).

**Proposition 1**. The function a defined by (35) belongs to the Schwartz space and satisfies

$$
\widehat{a}(x)=a(x) .
$$

> [!proof]- Proof
> First, we prove that $a$ is a Schwartz function. From (20), (25), and (31) we deduce that the Fourier coefficients of $\phi_{0}$ satisfy
>
> $$
> \left|c_{\phi_{0}}(n)\right| \leq 2 e^{4 \pi \sqrt{n}} \quad n \in \mathbb{Z}_{>0} .
> $$
>
> Thus, there exists a positive constant $C$ such that
>
> $$
> \left|\phi_{0}(z)\right| \leq C e^{-2 \pi \operatorname{Im} z} \quad \text { for } \operatorname{Im} z>\frac{1}{2} .
> $$
>
> We estimate the first summand in the right-hand side of (35). For $r \in \mathbb{R}_{\geq 0}$ we have
>
> $$
> \begin{aligned}
> & \left|\int_{-1}^{i} \phi_{0}\left(\frac{-1}{z+1}\right)(z+1)^{2} e^{\pi i r^{2} z} d z\right|=\left|\int_{i \infty}^{-1 /(i+1)} \phi_{0}(z) z^{-4} e^{\pi i r^{2}(-1 / z-1)} d z\right| \leq \\
> & C_{1} \int_{1 / 2}^{\infty} e^{-2 \pi t} e^{-\pi r^{2} / t} d t \leq C_{1} \int_{0}^{\infty} e^{-2 \pi t} e^{-\pi r^{2} / t} d t=C_{2} r K_{1}(2 \sqrt{2} \pi r)
> \end{aligned}
> $$
>
> where $C_{1}$ and $C_{2}$ are some positive constants and $K_{\alpha}(x)$ is the modified Bessel function of the second kind defined as in \[1, Section 9.6\]. This estimate also holds for the second and third summand in (35). For the last summand we have
>
> $$
> \left|\int_{i}^{i \infty} \phi_{0}(z) e^{\pi i r^{2} z} d z\right| \leq C \int_{1}^{\infty} e^{-2 \pi t} e^{-\pi r^{2} t} d t=C_{3} \frac{e^{\pi\left(r^{2}+2\right)}}{r^{2}+2} .
> $$
>
> Therefore, we arrive at
>
> $$
> |a(r)| \leq 4 C_{2} r K_{1}(2 \sqrt{2} \pi r)+2 C_{3} \frac{e^{-\pi\left(r^{2}+2\right)}}{r^{2}+2} .
> $$
>
> It is easy to see that the left hand side of this inequality decays faster then any inverse power of $r$. Analogous estimates can be obtained for all derivatives $\frac{d^{k}}{d r^{k}} a(r)$.
>
> Now we show that $a$ is an eigenfunction of the Fourier transform. We recall that the Fourier transform of a Gaussian function is
>
> $$
> \mathcal{F}\left(e^{\pi i\|x\|^{2} z}\right)(y)=z^{-4} e^{\pi i\|y\|^{2}\left(\frac{-1}{z}\right)} .
> $$
>
> Next, we exchange the contour integration with respect to $z$ variable and Fourier transform with respect to $x$ variable in (35). This can be done, since the corresponding double integral converges absolutely. In this way we obtain
>
> $$
> \begin{aligned}
> \widehat{a}(y) & =\int_{-1}^{i} \phi_{0}\left(\frac{-1}{z+1}\right)(z+1)^{2} z^{-4} e^{\pi i\|y\|^{2}\left(\frac{-1}{z}\right)} d z+\int_{1}^{i} \phi_{0}\left(\frac{-1}{z-1}\right)(z-1)^{2} z^{-4} e^{\pi i\|y\|^{2}\left(\frac{-1}{z}\right)} d z \\
> & -2 \int_{0}^{i} \phi_{0}\left(\frac{-1}{z}\right) z^{2} z^{-4} e^{\pi i\|y\|^{2}\left(\frac{-1}{z}\right)} d z+2 \int_{i}^{i \infty} \phi_{0}(z) z^{-4} e^{\pi i\|y\|^{2}\left(\frac{-1}{z}\right)} d z .
> \end{aligned}
> $$
>
> Now we make a change of variables $w=\frac{-1}{z}$. We obtain
>
> $$
> \begin{aligned}
> \widehat{a}(y) & =\int_{1}^{i} \phi_{0}\left(1-\frac{1}{w-1}\right)\left(\frac{-1}{w}+1\right)^{2} w^{2} e^{\pi i\|y\|^{2} w} d w \\
> & +\int_{-1}^{i} \phi_{0}\left(1-\frac{1}{w+1}\right)\left(\frac{-1}{w}-1\right)^{2} w^{2} e^{\pi i\|y\|^{2} w} d w \\
> & -2 \int_{i \infty}^{i} \phi_{0}(w) e^{\pi i\|y\|^{2} w} d w+2 \int_{i}^{0} \phi_{0}\left(\frac{-1}{w}\right) w^{2} e^{\pi i\|y\|^{2} w} d w
> \end{aligned}
> $$
>
> Since $\phi_{0}$ is 1-periodic we have
>
> $$
> \begin{aligned}
> \widehat{a}(y) & =\int_{1}^{i} \phi_{0}\left(\frac{-1}{z-1}\right)(z-1)^{2} e^{\pi i\|y\|^{2} z} d z+\int_{-1}^{i} \phi_{0}\left(\frac{-1}{z+1}\right)(z+1)^{2} e^{\pi i\|y\|^{2} z} d z \\
> & +2 \int_{i}^{i \infty} \phi_{0}(z) e^{\pi i\|y\|^{2} z} d z-2 \int_{0}^{i} \phi_{0}\left(\frac{-1}{z}\right) z^{2} e^{\pi i\|y\|^{2} z} d z \\
> & =a(y)
> \end{aligned}
> $$
>
> This finishes the proof of the proposition. $\square$



Next, we check that $a$ has double zeroes at all $\Lambda_{8}$-lattice points of length greater then $\sqrt{2}$.

**Proposition 2**. For $r>\sqrt{2}$ we can express a(r) in the following form

$$
a(r)=-4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{i \infty} \phi_{0}\left(\frac{-1}{z}\right) z^{2} e^{\pi i r^{2} z} d z
$$

> [!proof]- Proof
> We denote the right hand side of (37) by $d(r)$. It is easy to see that $d(r)$ is well-defined. Indeed, from the transformation formula (29) and the expansions (34)-(32) we obtain
>
> $$
> \begin{aligned}
> & \phi_{0}\left(\frac{-1}{i t}\right)=O\left(e^{-2 \pi / t}\right) \quad \text { as } t \rightarrow 0 \\
> & \phi_{0}\left(\frac{-1}{i t}\right)=O\left(t^{-2} e^{2 \pi t}\right) \quad \text { as } t \rightarrow \infty
> \end{aligned}
> $$
>
> Hence, the integral (37) converges absolutely for $r>\sqrt{2}$. We can write
>
> $$
> \begin{aligned}
> d(r) & =\int_{-1}^{i \infty-1} \phi_{0}\left(\frac{-1}{z+1}\right)(z+1)^{2} e^{\pi i r^{2} z} d z-2 \int_{0}^{i \infty} \phi_{0}\left(\frac{-1}{z}\right) z^{2} e^{\pi i r^{2} z} d z \\
> & +\int_{1}^{i \infty+1} \phi_{0}\left(\frac{-1}{z-1}\right)(z-1)^{2} e^{\pi i r^{2} z} d z .
> \end{aligned}
> $$
>
> From (29) we deduce that if $r>\sqrt{2}$ then $\phi_{0}\left(\frac{-1}{z}\right) z^{2} e^{\pi i r^{2} z} \rightarrow 0$ as $\operatorname{Im}(z) \rightarrow \infty$. Therefore, we can deform the paths of integration and rewrite
>
> $$
> \begin{aligned}
> d(r) & =\int_{-1}^{i} \phi_{0}\left(\frac{-1}{z+1}\right)(z+1)^{2} e^{\pi i r^{2} z} d z+\int_{i}^{i \infty} \phi_{0}\left(\frac{-1}{z+1}\right)(z+1)^{2} e^{\pi i r^{2} z} d z \\
> & -2 \int_{0}^{i} \phi_{0}\left(\frac{-1}{z}\right) z^{2} e^{\pi i r^{2} z} d z-2 \int_{i}^{i \infty} \phi_{0}\left(\frac{-1}{z}\right) z^{2} e^{\pi i r^{2} z} d z \\
> & +\int_{1}^{i} \phi_{0}\left(\frac{-1}{z-1}\right)(z-1)^{2} e^{\pi i r^{2} z} d z+\int_{i}^{i \infty} \phi_{0}\left(\frac{-1}{z-1}\right)(z-1)^{2} e^{\pi i r^{2} z} d z
> \end{aligned}
> $$
>
> Now from (29) we find
>
> $$
> \begin{aligned}
> & \phi_{0}\left(\frac{-1}{z+1}\right)(z+1)^{2}-2 \phi_{0}\left(\frac{-1}{z}\right) z^{2}+\phi_{0}\left(\frac{-1}{z-1}\right)(z-1)^{2}= \\
> & \phi_{0}(z+1)(z+1)^{2}-2 \phi_{0}(z) z^{2}+\phi_{0}(z-1)(z-1)^{2} \\
> & -\frac{12 i}{\pi}\left(\phi_{-2}(z+1)(z+1)-2 \phi_{-2}(z) z+\phi_{-2}(z-1)(z-1)\right) \\
> & -\frac{36}{\pi^{2}}\left(\phi_{-4}(z+1)-2 \phi_{-4}(z)+\phi_{-4}(z-1)\right)= \\
> & 2 \phi_{0}(z) .
> \end{aligned}
> $$
>
> Thus, we obtain
>
> $$
> \begin{aligned}
> d(r) & =\int_{-1}^{i} \phi_{0}\left(\frac{-1}{z+1}\right)(z+1)^{2} e^{\pi i r^{2} z} d z-2 \int_{0}^{i} \phi_{0}\left(\frac{-1}{z}\right) z^{2} e^{\pi i r^{2} z} d z \\
> & +\int_{1}^{i} \phi_{0}\left(\frac{-1}{z-1}\right)(z-1)^{2} e^{\pi i r^{2} z} d z+2 \int_{i}^{i \infty} \phi_{0}(z) e^{\pi i r^{2} z} d z=a(r)
> \end{aligned}
> $$
>
> This finishes the proof. $\square$



Finally, we find another convenient integral representation for $a$ and compute values of $a(r)$ at $r=0$ and $r=\sqrt{2}$.

**Proposition 3**. For $r \geq 0$ we have

$$
\begin{aligned}
a(r) & =4 i \sin \left(\pi r^{2} / 2\right)^{2}\left(\frac{36}{\pi^{3}\left(r^{2}-2\right)}-\frac{8640}{\pi^{3} r^{4}}+\frac{18144}{\pi^{3} r^{2}}\right. \\
& \left.+\int_{0}^{\infty}\left(t^{2} \phi_{0}\left(\frac{i}{t}\right)-\frac{36}{\pi^{2}} e^{2 \pi t}+\frac{8640}{\pi} t-\frac{18144}{\pi^{2}}\right) e^{-\pi r^{2} t} d t\right) .
\end{aligned}
$$

The integral converges absolutely for all $r \in \mathbb{R}_{\geq 0}$.

> [!proof]- Proof
> Suppose that $r>\sqrt{2}$. Then by Proposition 2
>
> $$
> a(r)=4 i \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \phi_{0}(i / t) t^{2} e^{-\pi r^{2} t} d t
> $$
>
> From (34)-(29) we obtain
>
> $$
> \phi_{0}(i / t) t^{2}=\frac{36}{\pi^{2}} e^{2 \pi t}-\frac{8640}{\pi} t+\frac{18144}{\pi^{2}}+O\left(t^{2} e^{-2 \pi t}\right) \quad \text { as } t \rightarrow \infty .
> $$
>
> For $r>\sqrt{2}$ we have
>
> $$
> \int_{0}^{\infty}\left(\frac{36}{\pi^{2}} e^{2 \pi t}+\frac{8640}{\pi} t+\frac{18144}{\pi^{2}}\right) e^{-\pi r^{2} t} d t=\frac{36}{\pi^{3}\left(r^{2}-2\right)}-\frac{8640}{\pi^{3} r^{4}}+\frac{18144}{\pi^{3} r^{2}}
> $$
>
> Therefore, the identity (38) holds for $r>\sqrt{2}$. On the other hand, from the definition (35) we see that $a(r)$ is analytic in some neighborhood of $[0, \infty)$. The asymptotic expansion (39) implies that the right hand side of (38) is also analytic in some neighborhood of $[0, \infty)$. Hence, the identity (38) holds on the whole interval $[0, \infty)$. This finishes the proof of the proposition. $\square$



From the identity (38) we see that the values $a(r)$ are in $i \mathbb{R}$ for all $r \in \mathbb{R}_{\geq 0}$. In particular, we have

**Proposition 4**. We have

$$
a(0)=\frac{-i 8640}{\pi} \quad a(\sqrt{2})=0 \quad a^{\prime}(\sqrt{2})=\frac{i 72 \sqrt{2}}{\pi} .
$$

> [!proof]- Proof
> These identities follow immediately from the previous proposition. $\square$



Now we construct function $b$. To this end we consider the modular form

$$
h:=128 \frac{\theta_{00}^{4}+\theta_{01}^{4}}{\theta_{10}^{8}} .
$$

It is easy to see that $h \in M_{-2}^{!}\left(\Gamma_{0}(2)\right)$. Indeed, first we check that $\left.h\right|_{-2} \gamma=h$ for all $\gamma \in \Gamma_{0}(2)$. Since the group $\Gamma_{0}(2)$ is generated by elements $\left(\begin{array}{ll}1 & 0 \\ 2 & 1\end{array}\right)$ and $\left(\begin{array}{ll}1 & 1 \\ 0 & 1\end{array}\right)$ it suffices to check that $h$ is invariant under their action. This follows immediately from (13)-(18) and (42). Next we analyze the poles of $h$. It is known \[14, Chapter I Lemma 4.1\] that $\theta_{10}$ has no zeros in the upper-half plane and hence $h$ has poles only at the cusps. At the cusp $i \infty$ this modular form has the Fourier expansion

$$
h(z)=q^{-1}+16-132 q+640 q^{2}-2550 q^{3}+O\left(q^{4}\right) .
$$

Let $I=\left(\begin{array}{ll}1 & 0 \\ 0 & 1\end{array}\right), T=\left(\begin{array}{ll}1 & 1 \\ 0 & 1\end{array}\right)$, and $S=\left(\begin{array}{cc}0 & -1 \\ 1 & 0\end{array}\right)$ be elements of $\Gamma(1)$. We define the following three functions

$$
\begin{aligned}
\psi_{I} & :=h-\left.h\right|_{-2} S T, \\
\psi_{T} & :=\left.\psi_{I}\right|_{-2} T, \\
\psi_{S} & :=\left.\psi_{I}\right|_{-2} S .
\end{aligned}
$$

More explicitly, we have

$$
\begin{aligned}
& \psi_{I}=128 \frac{\theta_{00}^{4}+\theta_{01}^{4}}{\theta_{10}^{8}}+128 \frac{\theta_{01}^{4}-\theta_{10}^{4}}{\theta_{00}^{8}}, \\
& \psi_{T}=128 \frac{\theta_{00}^{4}+\theta_{01}^{4}}{\theta_{10}^{8}}+128 \frac{\theta_{00}^{4}+\theta_{10}^{4}}{\theta_{01}^{8}}, \\
& \psi_{S}=-128 \frac{\theta_{00}^{4}+\theta_{10}^{4}}{\theta_{01}^{8}}-128 \frac{\theta_{10}^{4}-\theta_{01}^{4}}{\theta_{00}^{8}} .
\end{aligned}
$$

The Fourier expansions of these functions are

$$
\begin{aligned}
& \psi_{I}(z)=q^{-1}+144-5120 q^{1 / 2}+70524 q-626688 q^{3 / 2}+4265600 q^{2}+O\left(q^{5 / 2}\right), \\
& \psi_{T}(z)=q^{-1}+144+5120 q^{1 / 2}+70524 q+626688 q^{3 / 2}+4265600 q^{2}+O\left(q^{5 / 2}\right), \\
& \psi_{S}(z)=-10240 q^{1 / 2}-1253376 q^{3 / 2}-48328704 q^{5 / 2}-1059078144 q^{7 / 2}+O\left(q^{9 / 2}\right) .
\end{aligned}
$$

For $x \in \mathbb{R}^{8}$ define

$$
\begin{aligned}
b(x): & =\int_{-1}^{i} \psi_{T}(z) e^{\pi i\|x\|^{2} z} d z+\int_{1}^{i} \psi_{T}(z) e^{\pi i\|x\|^{2} z} d z \\
& -2 \int_{0}^{i} \psi_{I}(z) e^{\pi i\|x\|^{2} z} d z-2 \int_{i}^{i \infty} \psi_{S}(z) e^{\pi i\|x\|^{2} z} d z
\end{aligned}
$$

Now we prove that $b$ satisfies condition (22).

**Proposition 5**. The function $b$ defined by (52) belongs to the Schwartz space and satisfies

$$
\widehat{b}(x)=-b(x) .
$$

> [!proof]- Proof
> Here, we repeat the arguments used in the proof of Proposition 1. First we show that $b$ is a Schwartz function. We have
>
> $$
> \begin{aligned}
> & \int_{-1}^{i} \psi_{T}(z) e^{\pi i r^{2} z} d z=\int_{0}^{i+1} \psi_{I}(z) e^{\pi i r^{2}(z-1)} d z= \\
> & \int_{i \infty}^{-1 /(i+1)} \psi_{I}\left(\frac{-1}{z}\right) e^{\pi i r^{2}(-1 / z-1)} z^{-2} d z=\int_{i \infty}^{-1 /(i+1)} \psi_{S}(z) z^{-4} e^{\pi i r^{2}(-1 / z-1)} d z .
> \end{aligned}
> $$
>
> There exists a positive constant $C$ such that
>
> $$
> \left|\psi_{S}(z)\right| \leq C e^{-\pi \operatorname{Im} z} \quad \text { for } \quad \operatorname{Im} z>\frac{1}{2} .
> $$
>
> Thus, as in the proof of Proposition 1 we estimate the first summand in the left-hand side of (52)
>
> $$
> \left|\int_{-1}^{i} \psi_{T}(z) e^{\pi i r^{2} z} d z\right| \leq C_{1} r K_{1}(2 \pi r) .
> $$
>
> We combine this inequality with analogous estimates for the other three summands and obtain
>
> $$
> |b(r)| \leq C_{2} r K_{1}(2 \pi r)+C_{3} \frac{e^{-\pi\left(r^{2}+1\right)}}{r^{2}+1} .
> $$
>
> Here $C_{1}, C_{2}$, and $C_{3}$ are some positive constants. Similar estimates hold for all derivatives $\frac{d^{k}}{d^{k} r} b(r)$.
>
> Now we prove that $b$ is an eigenfunction of the Fourier transform. We use identity (36) and interchange contour integration in $z$ and Fourier transform in $x$. Thus we obtain
>
> $$
> \begin{aligned}
> \mathcal{F}(b)(x) & =\int_{-1}^{i} \psi_{T}(z) z^{-4} e^{\pi i\|x\|^{2}\left(\frac{-1}{z}\right)} d z+\int_{1}^{i} \psi_{T}(z) z^{-4} e^{\pi i\|x\|^{2}\left(\frac{-1}{z}\right)} d z \\
> & -2 \int_{0}^{i} \psi_{I}(z) z^{-4} e^{\pi i\|x\|^{2}\left(\frac{-1}{z}\right)} d z-2 \int_{i}^{i \infty} \psi_{S}(z) z^{-4} e^{\pi i\|x\|^{2}\left(\frac{-1}{z}\right)} d z
> \end{aligned}
> $$
>
> We make the change of variables $w=\frac{-1}{z}$ and arrive at
>
> $$
> \begin{aligned}
> \mathcal{F}(b)(x) & =\int_{1}^{i} \psi_{T}\left(\frac{-1}{w}\right) w^{2} e^{\pi i\|x\|^{2} w} d w+\int_{-1}^{i} \psi_{T}\left(\frac{-1}{w}\right) w^{2} e^{\pi i\|x\|^{2} w} d w \\
> & -2 \int_{i \infty}^{i} \psi_{I}\left(\frac{-1}{w}\right) w^{2} e^{\pi i\|x\|^{2} w} d w-2 \int_{i}^{0} \psi_{S}\left(\frac{-1}{w}\right) w^{2} e^{\pi i\|x\|^{2} w} d w .
> \end{aligned}
> $$
>
> Now we observe that the definitions (43)-(45) imply
>
> $$
> \begin{aligned}
> \psi_{T} \mid-2 S & =-\psi_{T}, \\
> \psi_{I} \mid-2 S & =\psi_{S}, \\
> \psi_{S} \mid-2 S & =\psi_{I} .
> \end{aligned}
> $$
>
> Therefore, we arrive at
>
> $$
> \begin{aligned}
> \mathcal{F}(b)(x) & =\int_{1}^{i}-\psi_{T}(z) e^{\pi i\|x\|^{2} z} d z+\int_{-1}^{i}-\psi_{T}(z) e^{\pi i\|x\|^{2} z} d z \\
> & +2 \int_{i}^{i \infty} \psi_{S}(z) e^{\pi i\|x\|^{2} z} d z+2 \int_{0}^{i} \psi_{I}(z) e^{\pi i\|x\|^{2} w} d w
> \end{aligned}
> $$
>
> Now from (52) we see that
>
> $$
> \mathcal{F}(b)(x)=-b(x) .
> $$
>
> $\square$



Now we regard the radial function $b$ as a function on $\mathbb{R}_{\geq 0}$. We check that $b$ has double roots at $\Lambda_{8}$-points.

**Proposition 6**. For $r>\sqrt{2}$ function b( $r$ ) can be expressed as

$$
b(r)=-4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{i \infty} \psi_{I}(z) e^{\pi i r^{2} z} d z
$$

> [!proof]- Proof
> We denote the right hand side of (53) by $c(r)$. First, we check that $c(r)$ is well-defined. We have
>
> $$
> \begin{gathered}
> \psi_{I}(i t)=O\left(t^{2} e^{-\pi / t}\right) \quad \text { as } t \rightarrow 0, \\
> \psi_{I}(i t)=O\left(e^{2 \pi t}\right) \quad \text { as } t \rightarrow \infty .
> \end{gathered}
> $$
>
> Therefore, the integral (53) converges for $r>\sqrt{2}$. Then we rewrite it in the following way:
>
> $$
> c(r)=\int_{-1}^{i \infty-1} \psi_{I}(z+1) e^{\pi i r^{2} z} d z-2 \int_{0}^{i \infty} \psi_{I}(z) e^{\pi i r^{2} z} d z+\int_{1}^{i \infty+1} \psi_{I}(z-1) e^{\pi i r^{2} z} d z
> $$
>
> From the Fourier expansion (49) we know that $\psi_{I}(z)=e^{-2 \pi i z}+O(1)$ as $\operatorname{Im}(z) \rightarrow \infty$. By assumption $r^{2}>2$, hence we can deform the path of integration and write
>
> $$
> \begin{aligned}
> & \int_{-1}^{i \infty-1} \psi_{I}(z+1) e^{\pi i r^{2} z} d z=\int_{-1}^{i} \psi_{T}(z) e^{\pi i r^{2} z} d z+\int_{i}^{i \infty} \psi_{T}(z) e^{\pi i r^{2} z} d z \\
> & \int_{1}^{i \infty+1} \psi_{I}(z-1) e^{\pi i r^{2} z} d z=\int_{-1}^{i} \psi_{T}(z) e^{\pi i r^{2} z} d z+\int_{i}^{i \infty} \psi_{T}(z) e^{\pi i r^{2} z} d z .
> \end{aligned}
> $$
>
> We have
>
> $$
> \begin{aligned}
> c(r)= & \int_{-1}^{i} \psi_{T}(z) e^{\pi i r^{2} z} d z+\int_{1}^{i} \psi_{T}(z) e^{\pi i r^{2} z} d z-2 \int_{0}^{i} \psi_{I}(z) e^{\pi i r^{2} z} d z \\
> & +2 \int_{i}^{i \infty}\left(\psi_{T}(z)-\psi_{I}(z)\right) e^{\pi i r^{2} z} d z
> \end{aligned}
> $$
>
> Next, we check that the functions $\psi_{I}, \psi_{T}$, and $\psi_{S}$ satisfy the following identity:
>
> $$
> \psi_{T}+\psi_{S}=\psi_{I} .
> $$
>
> Indeed, from definitions (43)-(45) we get
>
> $$
> \begin{aligned}
> \psi_{T}+\psi_{S} & =\left.\left(h-\left.h\right|_{-2} S T\right)\right|_{-2} T+\left.\left(h-\left.h\right|_{-2} S T\right)\right|_{-2} S \\
> & =\left.h\right|_{-2} T-\left.h\right|_{-2} S T^{2}+\left.h\right|_{-2} S-\left.h\right|_{-2} S T S .
> \end{aligned}
> $$
>
> Note that $S T^{2} S$ belongs to $\Gamma_{0}(2)$. Thus, since $h \in M_{-2}^{!} \Gamma_{0}(2)$ we get
>
> $$
> \psi_{T}+\psi_{S}=\left.h\right|_{-2} T-\left.h\right|_{-2} S T S .
> $$
>
> Now we observe that $T$ and $S T S(S T)^{-1}$ are also in $\Gamma_{0}(2)$. Therefore,
>
> $$
> \psi_{T}+\psi_{S}=\left.h\right|_{-2} T-\left.h\right|_{-2} S T S=h-\left.h\right|_{-2} S T=\psi_{I} .
> $$
>
> Combining (56) and (57) we find
>
> $$
> \begin{aligned}
> c(r)= & \int_{-1}^{i} \psi_{T}(z) e^{\pi i r^{2} z} d z+\int_{1}^{i} \psi_{T}(z) e^{\pi i r^{2} z} d z-2 \int_{0}^{i} \psi_{I}(z) e^{\pi i r^{2} z} d z \\
> & -2 \int_{i}^{i \infty} \psi_{S}(z) e^{\pi i r^{2} z} d z \\
> = & b(r)
> \end{aligned}
> $$
>
> $\square$



At the end of this section we find another integral representation of $b(r)$ for $r \in \mathbb{R}_{\geq 0}$ and compute special values of $b$.

**Proposition 7**. For $r \geq 0$ we have

$$
b(r)=4 i \sin \left(\pi r^{2} / 2\right)^{2}\left(\frac{144}{\pi r^{2}}+\frac{1}{\pi\left(r^{2}-2\right)}+\int_{0}^{\infty}\left(\psi_{I}(i t)-144-e^{2 \pi t}\right) e^{-\pi r^{2} t} d t\right)
$$

The integral converges absolutely for all $r \in \mathbb{R}_{\geq 0}$.

> [!proof]- Proof
> The proof is analogous to the proof of Proposition 3. First, suppose that $r>\sqrt{2}$. Then by Proposition 6
>
> $$
> b(r)=4 i \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \psi_{I}(i t) e^{-\pi r^{2} t} d t
> $$
>
> From (49) we obtain
>
> $$
> \psi_{I}(i t)=e^{2 \pi t}+144+O\left(e^{-\pi t}\right) \quad \text { as } t \rightarrow \infty .
> $$
>
> For $r>\sqrt{2}$ we have
>
> $$
> \int_{0}^{\infty}\left(e^{2 \pi t}+144\right) e^{-\pi r^{2} t} d t=\frac{1}{\pi\left(r^{2}-2\right)}+\frac{144}{\pi r^{2}}
> $$
>
> Therefore, the identity (38) holds for $r>\sqrt{2}$. On the other hand, from the definition (52) we see that $b(r)$ is analytic in some neighborhood of $[0, \infty)$. The asymptotic expansion (59) implies that the right hand side of (58) is also analytic in some neighborhood of $[0, \infty)$. Hence, the identity (58) holds on the whole interval $[0, \infty)$. This finishes the proof of the proposition. $\square$



We see from (58) that $b(r) \in i \mathbb{R}$ far all $r \in \mathbb{R}_{\geq 0}$. Another immediate corollary of this proposition is

**Proposition 8**. We have

$$
b(0)=0 \quad b(\sqrt{2})=0 \quad b^{\prime}(\sqrt{2})=2 \sqrt{2} \pi i .
$$

## 5 Proof of Theorem 3

Finally, we are ready to prove Theorem 3.

**Theorem 4**. The function

$$
g(x):=\frac{\pi i}{8640} a(x)+\frac{i}{240 \pi} b(x)
$$

satisfies conditions (3) -(5). Moreover, the values $g(x)$ and $\widehat{g}(x)$ do not vanish for all vectors $x$ with $\|x\|^{2} \notin 2 \mathbb{Z}_{>0}$.

> [!proof]- Proof
> First, we prove that (3) holds. By Propositions 2 and 6 we know that for $r>\sqrt{2}$
>
> $$
> g(r)=\frac{\pi}{2160} \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} A(t) e^{-\pi r^{2} t} d t
> $$
>
> where
>
> $$
> A(t)=-t^{2} \phi_{0}(i / t)-\frac{36}{\pi^{2}} \psi_{I}(i t) .
> $$
>
> Our goal is to show that $A(t)<0$ for $t \in(0, \infty)$. The function $A(t)$ is plotted in Figure 1.
>
> ![Figure 1](<https://cdn.mathpix.com/cropped/b793c6e6-6ef4-42fc-bf48-49aba224375a-19.jpg?height=593&width=1049&top_left_y=1381&top_left_x=509>)
>
> Figure 1: Plot of the functions $A(t), A_{0}^{(2)}(t)=-\frac{368640}{\pi^{2}} t^{2} e^{-\pi / t}$, and $A_{\infty}^{(1)}(t)=-\frac{72}{\pi^{2}} e^{2 \pi t}+$ $\frac{8640}{\pi} t-\frac{23328}{\pi^{2}}$.
>
> We observe that we can compute the values of $A(t)$ for $t \in(0, \infty)$ with any given precision. Indeed, from identities (29) and (45) we obtain the following two presentations for $A(t)$
>
> $$
> \begin{aligned}
> & A(t)=-t^{2} \phi_{0}(i / t)+\frac{36}{\pi^{2}} t^{2} \psi_{S}(i / t), \\
> & A(t)=-t^{2} \phi_{0}(i t)+\frac{12}{\pi} t \phi_{-2}(i t)-\frac{36}{\pi^{2}} \phi_{-4}(i t)-\frac{36}{\pi^{2}} \psi_{I}(i t) .
> \end{aligned}
> $$
>
> For an integer $n \geq 0$ let $A_{0}^{(n)}$ and $A_{\infty}^{(n)}$ be the functions such that
>
> $$
> \begin{aligned}
> & A(t)=A_{0}^{(n)}(t)+O\left(t^{2} e^{-\pi n / t}\right) \quad \text { as } t \rightarrow 0, \\
> & A(t)=A_{\infty}^{(n)}(t)+O\left(t^{2} e^{-\pi n t}\right) \quad \text { as } t \rightarrow \infty .
> \end{aligned}
> $$
>
> For each $n \geq 0$ we can compute these functions from the Fourier expansions (34)-(32), (49), and (51). For example, from (32)-(34) and (49) we compute
>
> $$
> \begin{aligned}
> A_{\infty}^{(6)}(t)= & -\frac{72}{\pi^{2}} e^{2 \pi t}-\frac{23328}{\pi^{2}}+\frac{184320}{\pi^{2}} e^{-\pi t}-\frac{5194368}{\pi^{2}} e^{-2 \pi t}+\frac{22560768}{\pi^{2}} e^{-3 \pi t}-\frac{250583040}{\pi^{2}} e^{-4 \pi t}+\frac{869916672}{\pi^{2}} e^{-5 \pi t} \\
> & +t\left(\frac{8640}{\pi}+\frac{2436480}{\pi} e^{-2 \pi t}+\frac{113011200}{\pi} e^{-4 \pi t}\right)-t^{2}\left(518400 e^{-2 \pi t}+31104000 e^{-4 \pi t}\right) .
> \end{aligned}
> $$
>
> From (32)-(34) and (51) we compute
>
> $$
> A_{0}^{(6)}(t)=t^{2}\left(-\frac{368640}{\pi^{2}} e^{-\pi / t}-518400 e^{-2 \pi / t}-\frac{45121536}{\pi^{2}} e^{-3 \pi / t}-31104000 e^{-4 \pi / t}-\frac{1739833344}{\pi^{2}} e^{-5 \pi / t}\right) .
> $$
>
> Moreover, from the convergent asymptotic expansion for the Fourier coefficients of a weakly holomorphic modular form \[3, Proposition 1.12\] we find that the $n$-th Fourier coefficient $c_{\psi_{I}}(n)$ of $\psi_{I}$ satisfies
>
> $$
> \left|c_{\psi_{I}}(n)\right| \leq e^{4 \pi \sqrt{n}} \quad n \in \frac{1}{2} \mathbb{Z}_{>0} .
> $$
>
> Similar inequalities hold for the Fourier coefficients of $\psi_{S}, \phi_{0}, \phi_{-2}$, and $\phi_{-4}$ :
>
> $$
> \begin{array}{ll}
> \left|c_{\psi_{S}}(n)\right| \leq 2 e^{4 \pi \sqrt{n}} & n \in \frac{1}{2} \mathbb{Z}_{>0}, \\
> \left|c_{\phi_{0}}(n)\right| \leq 2 e^{4 \pi \sqrt{n}} & n \in \mathbb{Z}_{>0}, \\
> \left|c_{\phi_{-2}}(n)\right| \leq e^{4 \pi \sqrt{n}} & n \in \mathbb{Z}_{>0}, \\
> \left|c_{\phi_{-4}}(n)\right| \leq e^{4 \pi \sqrt{n}} & n \in \mathbb{Z}_{>0} .
> \end{array}
> $$
>
> Therefore, we can estimate the error terms in the asymptotic expansions (63) and (64) of $A(t)$
>
> $$
> \begin{aligned}
> & \left|A(t)-A_{0}^{(m)}(t)\right| \leq\left(t^{2}+\frac{36}{\pi^{2}}\right) \sum_{n=m}^{\infty} 2 e^{2 \sqrt{2} \pi \sqrt{n}} e^{-\pi n / t}, \\
> & \left|A(t)-A_{\infty}^{(m)}(t)\right| \leq\left(t^{2}+\frac{12}{\pi} t+\frac{36}{\pi^{2}}\right) \sum_{n=m}^{\infty} 2 e^{2 \sqrt{2} \pi \sqrt{n}} e^{-\pi n t} .
> \end{aligned}
> $$
>
> For an integer $m \geq 0$ we set
>
> $$
> \begin{aligned}
> & R_{0}^{(m)}:=\left(t^{2}+\frac{36}{\pi^{2}}\right) \sum_{n=m}^{\infty} 2 e^{2 \sqrt{2} \pi \sqrt{n}} e^{-\pi n / t}, \\
> & R_{\infty}^{(m)}:=\left(t^{2}+\frac{12}{\pi} t+\frac{36}{\pi^{2}}\right) \sum_{n=m}^{\infty} 2 e^{2 \sqrt{2} \pi \sqrt{n}} e^{-\pi n t} .
> \end{aligned}
> $$
>
> Using interval arithmetic we check that
>
> $$
> \begin{aligned}
> & \left|R_{0}^{(6)}(t)\right| \leq\left|A_{0}^{(6)}(t)\right| \quad \text { for } t \in(0,1], \\
> & \left|R_{\infty}^{(6)}(t)\right| \leq\left|A_{\infty}^{(6)}(t)\right| \quad \text { for } t \in[1, \infty), \\
> & A_{0}^{(6)}(t)<0 \quad \text { for } t \in(0,1], \\
> & A_{\infty}^{(6)}(t)<0 \quad \text { for } t \in[1, \infty) .
> \end{aligned}
> $$
>
> Thus, we see that $A(t)<0$ for $t \in(0, \infty)$. Then identity (62) implies (3). Next, we prove (4). By Propositions 3 and 7 we know that for $r>0$
>
> $$
> \widehat{g}(r)=\frac{\pi}{2160} \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} B(t) e^{-\pi r^{2} t} d t
> $$
>
> where
>
> $$
> B(t)=-t^{2} \phi_{0}(i / t)+\frac{36}{\pi^{2}} \psi_{I}(i t) .
> $$
>
> This function can also be written as
>
> $$
> \begin{aligned}
> & B(t)=-t^{2} \phi_{0}(i / t)-\frac{36}{\pi^{2}} t^{2} \psi_{S}(i / t), \\
> & B(t)=-t^{2} \phi_{0}(i t)+\frac{12}{\pi} t \phi_{-2}(i t)-\frac{36}{\pi^{2}} \phi_{-4}(i t)+\frac{36}{\pi^{2}} \psi_{I}(i t) .
> \end{aligned}
> $$
>
> Our aim is to prove that $B(t)>0$ for $t \in(0, \infty)$. A plot of $B(t)$ is given in Figure 2.
>
> ![Figure 1](<https://cdn.mathpix.com/cropped/b793c6e6-6ef4-42fc-bf48-49aba224375a-21.jpg?height=619&width=1051&top_left_y=1500&top_left_x=507>)
>
> Figure 2: Plot of the functions $B(t), B_{0}^{(2)}(t)=\frac{368640}{\pi^{2}} t^{2} e^{-\pi / t}$, and $B_{\infty}^{(1)}(t)=\frac{8640}{\pi} t-\frac{23328}{\pi^{2}}$.
>
> For $n \geq 0$ let $B_{0}^{(n)}$ and $B_{\infty}^{(n)}$ be the functions such that
>
> $$
> \begin{aligned}
> & B(t)=B_{0}^{(n)}(t)+O\left(t^{2} e^{-\pi n / t}\right) \quad \text { as } t \rightarrow 0, \\
> & B(t)=B_{\infty}^{(n)}(t)+O\left(t^{2} e^{-\pi n t}\right) \quad \text { as } t \rightarrow \infty .
> \end{aligned}
> $$
>
> We find
>
> $$
> \begin{aligned}
> B_{\infty}^{(6)}(t)= & -\frac{12960}{\pi^{2}}-\frac{184320}{\pi^{2}} e^{-\pi t}-\frac{116640}{\pi^{2}} e^{-2 \pi t}-\frac{22560768}{\pi^{2}} e^{-3 \pi t}+\frac{56540160}{\pi^{2}} e^{-4 \pi t}-\frac{869916672}{\pi^{2}} e^{-5 \pi t} \\
> & +t\left(\frac{8640}{\pi}+\frac{2436480}{\pi} e^{-2 \pi t}+\frac{113011200}{\pi} e^{-4 \pi t}\right)-t^{2}\left(518400 e^{-2 \pi t}+31104000 e^{-4 \pi t}\right)
> \end{aligned}
> $$
>
> and
>
> $$
> B_{0}^{(6)}(t)=t^{2}\left(\frac{368640}{\pi^{2}} e^{-\pi / t}-518400 e^{-2 \pi / t}+\frac{45121536}{\pi^{2}} e^{-3 \pi / t}-31104000 e^{-4 \pi / t}+\frac{1739833344}{\pi^{2}} e^{-5 \pi / t}\right) .
> $$
>
> The estimates (65)-(69) imply that
>
> $$
> \left|B(t)-B_{0}^{(6)}(t)\right| \leq R_{0}^{(6)}(t) \quad \text { for } t \in(0,1]
> $$
>
> and
>
> $$
> \left|B(t)-B_{\infty}^{(6)}(t)\right| \leq R_{\infty}^{(6)}(t) \quad \text { for } t \in[1, \infty) .
> $$
>
> Using interval arithmetic we verify that
>
> $$
> \begin{aligned}
> & \left|R_{0}^{(6)}(t)\right| \leq\left|B_{0}^{(6)}(t)\right| \quad \text { for } t \in(0,1], \\
> & \left|R_{\infty}^{(6)}(t)\right| \leq\left|B_{\infty}^{(6)}(t)\right| \quad \text { for } t \in[1, \infty), \\
> & B_{0}^{(6)}(t)>0 \quad \text { for } t \in(0,1], \\
> & B_{\infty}^{(6)}(t)>0 \quad \text { for } t \in[1, \infty) .
> \end{aligned}
> $$
>
> Now identity (70) implies (4). Finally, the property (5) readily follows from Proposition 4 and Proposition 8. This finishes the proof of Theorems 4 and 3. $\square$



## Acknowledgments

I thank Andriy Bondarenko for sharing his ideas, for fruitful discussions, and for his support. Also I am grateful to Danilo Radchenko for his valuable ideas and his help with numerical computations. I am most grateful to J. Kramer, J. M. Sullivan, G. M. Ziegler , and anonymous referees for their valuable comments and suggestions on the manuscript.

## References

- [1] M. Abramowitz, I. Stegun, Handbook of Mathematical Functions with Formulas, Graphs, and Mathematical Tables, Applied Mathematics Series 55 (10th ed.), New York, USA: United States Department of Commerce, National Bureau of Standards; Dover Publications, 1964.

- [2] A. Bondarenko, D. Radchenko, M. Viazovska, On optimal asymptotic bounds for spherical designs, Annals of Math. 178 (2)(2013), pp. 443-452.

<!-- -->

- [3] J. Bruinier, Borcherds products on $O(2, l)$ and Chern classes of Heegner divisors, Springer Lecture Notes in Mathematics 1780 (2002).

- [4] H. Cohn, N. Elkies, New upper bounds on sphere packings I, Annals of Math. 157 (2003) pp. 689-714.

- [5] H. Cohn, A. Kumar, Universally optimal distribution of points on spheres, J. Amer. Math. Soc. 20 (1) (2007), pp. 99-148.

- [6] J. H. Conway and N. J. A. Sloane, What Are All the Best Sphere Packings in Low Dimensions?, Discrete Comput. Geom. (László Fejes Tóth Festschrift), 13 (1995), pp. 383-403.

- [7] P. Delsarte, Bounds for unrestricted codes, by linear programming, Philips Res. Rep. 27 (1972), pp. 272-289.

- [8] P. Delsarte, J. M. Goethals, and J. J. Seidel, Spherical codes and designs, Geom. Dedicata, 6 (1977), pp. 363-388.

- [9] F. Diamond, J. Shurman, A First Course in Modular Forms, Springer New York, 2005.

- [10] L. Fejes Tóth, Über die dichteste Kugellagerung, Math. Z. 48 (1943), pp. 676-684.

- [11] T. Hales, A proof of the Kepler conjecture, Annals of Math. 162 (3) (2005), pp. 1065-1185.

- [12] D. Hejhal, The Selberg trace formula for $\operatorname{PSL}(2, \mathbb{R})$, Vol. 2, Springer Lecture Notes in Mathematics 1001 (1983).

- [13] G. A. Kabatiansky and V. I. Levenshtein, Bounds for packings on a sphere and in space, Problems of Information Transmission 14 (1978), pp. 1-17.

- [14] D. Mumford, Tata Lectures on Theta I, Birkhäuser, 1983.

- [15] H. Petersson, Ueber die Entwicklungskoeffizienten der automorphen Formen, Acta Mathematica, Bd. 58 (1932), pp. 169-215.

- [16] F. Pfender, G. M. Ziegler, Kissing numbers, sphere packings, and some unexpected proofs, Notices of the AMS 51 (8) (2004) pp. 873-883.

- [17] H. Rademacher and H. S. Zuckerman, On the Fourier coefficients of certain modular forms of positive dimension, Annals of Math. (2) 39 (1938), pp. 433-462.

- [18] A. Thue, Über die dichteste Zusammenstellung von kongruenten Kreisen in einer Ebene, Norske Vid. Selsk. Skr. No. 1 (1910), pp. 1-9.

- [19] V. A. Yudin, Lower bounds for spherical designs, Izv. Ross. Akad. Nauk Ser. Mat. 61 (1997), pp. 211-233. English transl., Izv. Math. 6 (1997), pp. 673-683.

<!-- -->

- [20] D. Zagier, Elliptic Modular Forms and Their Applications, In: The 1-2-3 of Modular Forms, (K. Ranestad, ed.) Norway, Springer Universitext, 2008.

Berlin Mathematical School Str. des 17. Juni 136 10623 Berlin and Humboldt University of Berlin Rudower Chaussee 25 12489 Berlin Email address: viazovska@gmail.com
