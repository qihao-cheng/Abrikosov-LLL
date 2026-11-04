---
title: "Crystallization for Coulomb and Riesz Interactions as a Consequence of the Cohn-Kumar Conjecture"
author: ["Mircea Petrache", "Sylvia Serfaty"]
---

Mircea Petrache · Sylvia Serfaty

[原版 PDF](source.pdf) · [全部论文](../../../library.md)

> [!abstract] Abstract
> The Cohn-Kumar conjecture states that the triangular lattice in dimension 2, the $E_{8}$ lattice in dimension 8, and the Leech lattice in dimension 24 are universally minimizing in the sense that they minimize the total pair interaction energy of infinite point configurations for all completely monotone functions of the squared distance. This conjecture was recently proved by Cohn-Kumar-Miller-Radchenko-Viazovska in dimensions 8 and 24. We explain in this note how the conjecture implies the minimality of the same lattices for the Coulomb and Riesz renormalized energies as well as jellium and periodic jellium energies, hence settling the question of their minimization in dimensions 8 and 24.

## 1. Introduction

### 1.1. The Cohn-Kumar conjecture and the main question

Define a point configuration $\mathcal{C}$ to be a nonempty, discrete, closed subset of Euclidean space $\mathbb{R}^{\mathrm{d}}$. For $p: \mathbb{R}_{+} \rightarrow \mathbb{R}$ any function, let the (lower) $p$-energy of $\mathcal{C}$ be

$$
E_{p}(\mathcal{C}):=\liminf _{R \rightarrow \infty} \frac{1}{\left|\mathcal{C} \cap B_{R}\right|} \sum_{x, y \in \mathcal{C} \cap B_{R}, x \neq y} p(|x-y|)
$$

where $B_{R}$ is the ball of center 0 and radius $R$ in $\mathbb{R}^{\mathrm{d}}$. We say that $p$ is a completely monotone function of the squared distance when $p(r)=g\left(r^{2}\right)$ with $g$ a smooth completely monotone function on $\mathbb{R}_{+}$i.e. satisfying $(-1)^{k} g^{(k)}(r) \geq 0$ for all $r \geq 0$ for every integer $k \geq 0$. This includes for instance Gaussians.

Let $\Lambda_{0}$ denote the triangular lattice $A_{2}$ in dimension 2, the $E_{8}$ lattice in dimension 8 and the Leech lattice in dimension 24, dilated so that their fundamental cell has volume 1. We do not give here the precise definitions of the $E_{8}$ and Leech lattices, but suffice to say that these are Bravais lattices which means that they have the form $\sum_{i=1}^{d} u_{i} \mathbb{Z}$ for some vectors $u_{i} \in \mathbb{R}^{\mathrm{d}}$, and that the triangular lattice in dimension 2 is the one spanned by two vectors of same norm forming an angle $\pi / 3$.

Conjecture 1 (Cohn-Kumar \[CK\]). In dimension $\mathrm{d}=2,8$, resp. 24, the lattice $\Lambda_{0}$ is universally minimizing in the sense that it minimizes $E_{p}$ among all possible point configurations of density 1 for all $p$ ’s that are completely monotone functions of the squared distance.

Coulangeon and Schürmann proved in \[CS\] a local version of this conjecture with the result that $\Lambda_{0}$ is a local minimizer of $E_{p}$. Then Conjecture 1 was recently proved in dimensions 8 and 24 - it remains open in dimension 2.

> [!note]- Source note
> Date: September 11, 2019. 2010 Mathematics Subject Classification. 52C35, 52C99, 82C05, 82C22, 11H06, 11H31. Key words and phrases. crystallization, Cohn-Kumar conjecture, Coulomb interaction, Riesz interaction, jellium, renormalized energy, Abrikosov lattice, triangular lattice, Wigner crystal.

Theorem 1 (Cohn-Kumar-Miller-Radchenko-Viazovska \[CKMRV2\]). The Cohn-Kumar conjecture is true in dimensions $\mathrm{d}=8$ and 24.

This breakthrough result was itself made possible by the seminal works of Viazovska \[Via\] and the same authors \[CKMRV1\] on the solution of the sphere packing problem in the same dimensions (see also the expository papers \[Coh, dLV\]). As one of very few proofs of crystallization in dimensions larger than one, it represents major progress on the topic. Indeed, results stating that optimal configurations for an interaction energy are periodic, much less lattices, are extremely rare (for more on this, see the review \[BLe\]): besides the solutions to sphere packing problems in dimensions 2 and 3, another famous result is that of \[Ra, Th\] for a particular short range interaction in dimension 2, perturbing off of the sphere packing problem. Note that, without the complete monotonicity assumption, the triangular lattice cannot be expected to always be the minimizer for such problems ; for instance \[BPL\] recently gave an example of a nonmonotone interaction function for which the minimizer can be proven to be square lattice instead of the triangular one.

The goal of this note is to explore consequences of this result (or, in the case of dimension 2, of the Cohn-Kumar conjecture) for particular nonsmooth interactions, more specifically Coulomb and Riesz interactions, which are of particular importance in physics and in approximation theory.

We now restrict to interactions of the form $p(r)=r^{-s}$, or $p(r)=-\log r$ in dimension 2. If $s>\mathrm{d}$ then the $p$-energy (1.1) is typically (for good configurations) well summable, and writing $r^{-s}$ as a superposition of Gaussians

$$
\frac{1}{r^{s}}=\frac{1}{\Gamma(s / 2)} \int_{0}^{\infty} e^{-t r^{2}} t^{\frac{s}{2}-1} d t
$$

it follows immediately that the Cohn-Kumar conjecture for smooth functions (or just Gaussians) implies the Cohn-Kumar conjecture for $p(r)=r^{-s}$, i.e. the optimality of $\Lambda_{0}$ for $E_{p}$.

In contrast, when $p(r)=r^{-s}$ with $s<\mathrm{d}$, the energy $E_{p}$ is always infinite because of the divergence of the series of pair interactions. This difficulty is due to the long-range nature of the interaction, and includes the very important case of Coulomb interactions, corresponding to $s=\mathrm{d}-2$ in dimension $\mathrm{d} \geq 3$ and $-\log r$ in dimension $2{ }^{1}$. It is in fact not straightforward to give a good definition of total Coulomb or Riesz interaction for general infinite point configurations, we next explore this question.

### 1.2. Coulomb and Riesz interactions: definitions and motivations. Let

$$
\mathrm{g}(x):=|x|^{-s},
$$

or $\mathrm{g}(x)=-\log |x|$ in dimension $\mathrm{d}=2$, with $\max (\mathrm{d}-2,0) \leq s<\mathrm{d}$. A definition of total g-energy was proposed first in \[SS1\] for the $\mathrm{d}=2$ logarithmic case, then in \[RoSe\] for the Coulomb case in any dimension $\mathrm{d} \geq 2$, and then in \[PS\] for the Riesz interactions with $\max (\mathrm{d}-2,0) \leq s<\mathrm{d}$ in any dimension. It consists in defining the interaction for the infinite configuration of points (say of density 1) screened or neutralized by a uniform background of charge -1, via the Coulomb or Riesz potential generated by $\sum_{x \in \mathcal{C}} \delta_{x}-1$. Because of the divergence of the Coulomb (or Riesz) potential at each point, the energy needed to be defined in a "renormalized way", hence it was called "renormalized energy", also by analogy with the work of \[BBH\]. The precise definition of this energy W is recalled in Appendix A. In physics, such a neutralized system is called a jellium and was first introduced by Wigner \[Wi\] (who was

> [!note]- Source note
> ${ }^{1}$ we take the convention $s=0$ to denote the logarithmic case

really focusing on the quantum case) who conjectured that the minimum should be achieved by a crystal, now called a "Wigner crystal", in dimensions 1, 2 and 3. More precisely, the jellium minimization problem is usually stated as the question of minimizing

$$
\mathrm{e}_{\mathrm{Jel}}:=\lim _{R \rightarrow \infty} \frac{1}{R^{\mathrm{d}}}\left(\min _{a_{1}, \ldots, a_{N} \in K_{R}} \sum_{i \neq j} \mathrm{~g}\left(a_{i}-a_{j}\right)-2 \sum_{i=1}^{N} \int_{K_{R}} \mathrm{~g}\left(a_{i}-y\right) d y+\iint_{K_{R} \times K_{R}} \mathrm{~g}(x-y) d x d y\right)
$$

with $K_{R}=\left[-\frac{R}{2}, \frac{R}{2}\right]^{\mathrm{d}}$ and $N=R^{\mathrm{d}}$, where we have chosen for instance the fundamental cell to be a cube, but any nondegenerate shape can be used. The existence of the limit in this definition was first proven in \[LN\]. In contrast with the function W of SS1, RoSe, PS\], (1.4) defines a minimization problem but not an energy for arbitrary infinite configurations of points.

Also in contrast with (1.4), in the reformulation of \[SS1, RoSe, PS\] it is crucial that the Coulomb kernel is the fundamental solution of the Laplacian. Similarly, the Riesz kernel for $\max (\mathrm{d}-2,0) \leq s<\mathrm{d}$ is the fundamental solution to the fractional Laplacian $(-\Delta)^{\alpha}$ with $\alpha=\frac{\mathrm{d}-s}{2}$, which can be turned into a local operator by the extension procedure of \[CS\]. This is the reason for the limitation to $s \geq \mathrm{d}-2$ in those works (in contrast, $s \leq \mathrm{d}-2$ does not correspond to a $(-\Delta)^{\alpha}$ but to a higher order operator).

Another possible approach is to restrict to periodic configurations - in the Coulomb case, this is also called the periodic jellium. The fact that g defined in (1.3) is the fundamental solution for the Laplacian or for a fractional Laplacian then makes it possible to use for the definition the Green’s function of a torus or the equivalent notion for the fractional Laplacian. More precisely, let $\Lambda$ be a lattice in $\mathbb{R}^{\mathrm{d}}$ of covolume 1 and $n$ an integer, $N=n^{\mathrm{d}}$, and let $G_{n \Lambda}$ solve

$$
(-\Delta)^{\alpha} G_{n \Lambda}=\delta_{0}-\frac{1}{N} \quad \text { in } \quad \mathbb{R}^{\mathrm{d}} /(n \Lambda), \quad \int_{R^{\mathrm{d}} /(n \Lambda)} G_{n \Lambda}=0
$$

with

$$
\alpha=\frac{\mathrm{d}-s}{2} .
$$

Here the fractional Laplacian can for instance be defined as corresponding to the Fourier multiplier $|\xi|^{2 \alpha}$. The Fourier series expansion of $G_{n \Lambda}$ is then

$$
G_{n \Lambda}(x)=\frac{1}{N} \sum_{w \in \Lambda^{*} \backslash\{0\}} \frac{e^{2 i \pi w \cdot x}}{(2 \pi|w|)^{2 \alpha}} .
$$

For a configuration of $N$ points $a_{i}$ in $\mathbb{R}^{\mathrm{d}} /(n \Lambda)$ we may now define the periodic Riesz interaction energy

$$
\mathcal{W}_{n \Lambda}\left(a_{i}, \ldots, a_{N}\right)=c_{\mathrm{d}, s}^{2}\left(\frac{1}{N} \sum_{i \neq j} G_{n \Lambda}\left(a_{i}-a_{j}\right)+M_{n \Lambda}\right),
$$

where for any lattice $\Lambda, M_{\Lambda}$ is the so-called Madelung constant of the lattice, defined by

$$
M_{\Lambda}:=\lim _{x \rightarrow 0}\left(G_{\Lambda}(x)-c_{\mathrm{d}, s} \mathrm{~g}(x)\right)
$$

and $c_{\mathrm{d}, s}$ is the constant defined by $(-\Delta)^{\alpha} \mathrm{g}=c_{\mathrm{d}, s} \delta_{0}$.

One can easily check that for $n \Lambda$-periodic configurations of the form $\cup_{i=1}^{N}\left\{a_{i}+n \Lambda\right\}$, W coincides with $\mathcal{W}_{n \Lambda}$. Another route for defining the energy of non-periodic infinite configurations is then to try to extend the formula (1.8), such an approach was initiated in \[BS\] for point processes, and the comparison of the various definitions was explored in more details in \[Le\]. The non-periodic situation is in fact quite subtle as illustrated in \[GS\] who also provide necessary conditions and sufficient conditions for a configuration to have finite $\mathbb{W}$ energy in terms of the growth rate of its discrepancy in balls.

In \[SS1\] it was shown that $\mathbb{W}$ can be derived as the limiting interaction energy for vortices in the 2D Ginzburg-Landau model of superconductivity. The same was done starting from the Ohta-Kawasaki model (essentially a two-dimensional version of Gamow’s liquid drop model for matter) in \[GMS\]. In \[SS2, RoSe, PS\], W was derived as the limiting (as $N \rightarrow \infty$ ) interaction energy for (scaling limits of) minimizers of Coulomb and Riesz energies at finite number $N$ of points (with a confining potential). In \[LS1\], W was shown to also govern the random point configurations obtained as limits of Coulomb and Riesz gases (i.e. typical configurations under the Gibbs measure, at inverse temperature $\beta$ ). For more background, in particular on the physical aspects, we refer to \[S2, S1\]. These derivations in fact originally naturally motivated the definition of $\mathbb{W}$ discussed above and showed that it is relevant, and they also reduced the corresponding initial problems to the question of minimization of $\mathbb{W}$.

In dimension 2, W was shown to be minimized within the class of lattices of covolume 1 by the triangular lattice in \[SS1\], respectively \[PS\], by showing that this question could be reduced to the question of minimizing the Epstein zeta function, previously solved in Cas, Ran, Enno1, Enno2, Dia, Mont (see also \[Ch, SaSt, OSP\] for general dimension). In \[SS1\] it was conjectured, in view of the observations of triangular Abrikosov lattices of vortices in superconductors (and in line with the Cohn-Kumar conjecture) that the triangular lattice should minimize $\mathbb{W}$ in the 2D logarithmic case, among the class of all configurations of density 1. This conjecture is still open, but we show here that it is implied by the Cohn-Kumar conjecture. Related to that physical motivation, let us point out that the triangular Abrikosov lattice also arises in a different regime of higher magnetic fields in the Ginzburg-Landau model as well as in superfluids model, the minimization problem is then different and consists in minimizing of the fourth power of a product of Theta functions (see for instance \[ABN, AS, Ni\]) which does not obviously seem to be of pair interaction type - it would be very interesting to see if the Cohn-Kumar conjecture could help for that question too.

In \[SS1, RoSe, PS\] (this was also detailed in \[CP\]) it was shown by a (rather delicate) screening procedure that for any $\Lambda$ and any $\max (\mathrm{d}-2,0) \leq s<\mathrm{d}$, there exists a minimizing sequence for $\mathbb{W}$ formed of $n \Lambda$-periodic configurations with period $n \rightarrow \infty$, hence for every $\max (\mathrm{d}-2,0) \leq s<\mathrm{d}$ and every lattice $\Lambda$ of covolume 1,

$$
\min \mathbb{W}=\lim _{n \rightarrow \infty} \min \mathcal{W}_{n \Lambda} .
$$

One can also show with the same ideas that, up to multiplicative and additive constants

$$
\mathrm{e}_{\mathrm{Jel}}=\lim _{n \rightarrow \infty} \min \mathcal{W}_{n \Lambda} .
$$

This is one of the key steps in the proof of the main result of \[CP\], and an alternative short proof is provided in \[LLS\] in the Coulomb case.

The screening procedure also allowed to prove in \[RNS, PRN\] a result of "equidistribution" of the points and the energy of minimizers, in the Coulomb case, which is still weaker than a periodicity result.

As a result of (1.10), in order to identify $\min \mathbb{W}$ we can reduce to computing $\lim _{n \rightarrow \infty} \min \mathcal{W}_{n \Lambda_{0}}$. This reduction is the most delicate and longest step in the non-Coulomb case, as the final result is subsequently an easy consequence of the following formula

**Lemma 1**. Let $\Lambda$ be a lattice of covolume 1, $n$ an integer, and $N=n^{\mathrm{d}}$. The function $G_{n \Lambda}$ being as in (1.5), we have

$$
G_{n \Lambda}(x)=\frac{1}{\Gamma\left(\frac{\mathrm{~d}-s}{2}\right)} \int_{0}^{\infty}\left(\sum_{v \in n \Lambda} \Psi_{t}(x-v)-\frac{1}{N}\right) t^{\frac{\mathrm{d}-s}{2}-1} d t
$$

where $\Psi_{t}(x)$ is the standard heat kernel $(4 \pi t)^{-\frac{\mathrm{d}}{2}} e^{-|x|^{2} /(4 t)}$. We will see in Section 2.1 that for any $x \notin n \Lambda$, this integral makes sense for any $0 \leq s<\mathrm{d}$, which gives a way of extending the definition of $\mathcal{W}_{n \Lambda}$ to all $0 \leq s<\mathrm{d}$. The formula (1.11) for $\Lambda=\mathbb{Z}^{d}$ appears for instance in \[RoSt\].

Formula (1.11) is the central point of the proof. It expresses the periodic Riesz kernel $G_{n \Lambda}$ as the Mellin transform of the heat kernel on the torus $\sum_{v \in n \Lambda} \Psi_{t}(x-v)-\frac{1}{N}$, except extended to $\mathrm{d}-s<\mathrm{d}$.

Since the standard heat kernel $\Psi_{t}$ is a completely monotone function of the squared distance, the Cohn-Kumar conjecture applies to it and the same then holds for $G_{n \Lambda}$ by integration. This allows to identify the minimum of $\mathcal{W}_{n \Lambda_{0}}$, and then that of $\mathbb{W}$ by taking the large $n$ limit (details are in Section 2.3).

Yet another point of view on the question of summing Coulomb interactions is that of Ewald summation (essentially, an instance of Poisson summation). It consists in defining a periodic Riesz function as the analytic continuation of the Epstein-Hurwitz zeta function

$$
\zeta_{\Lambda}(s, x):=\sum_{v \in \Lambda} \frac{1}{|x+v|^{s}}
$$

naturally defined for $s>\mathrm{d}$ and $x \notin \Lambda$. This is made rigorous in \[HSS, HSSS\] (see also \[BoHS, Chap. 10\]) via "convergence factors" (on the physics side, see \[BGMWZ\] and references therein). For $s>\mathrm{d}$ one can prove that

$$
\zeta_{\Lambda}(s, x)+\frac{2 \pi^{\frac{\mathrm{d}}{2}}}{|\Lambda| \Gamma\left(\frac{s}{2}\right)(\mathrm{d}-s)}=F_{s, \Lambda}(x)
$$

with

$$
F_{s, \Lambda}(x):=\sum_{v \in \Lambda} \int_{1}^{\infty} e^{-|x+v|^{2} t} \frac{t^{\frac{s}{2}-1}}{\Gamma\left(\frac{s}{2}\right)} d t+\frac{1}{|\Lambda|} \sum_{w \in \Lambda^{*} \backslash\{0\}} e^{2 i \pi w \cdot x} \int_{0}^{1} \frac{\pi^{\frac{d}{2}}}{t^{\frac{d}{2}}} e^{-\frac{\pi^{2}|w|^{2}}{t}} \frac{t^{\frac{s}{2}-1}}{\Gamma\left(\frac{s}{2}\right)} d t
$$

(this is similar to the calculations made by Riemann on his zeta function) hence $F_{s, \Lambda}(x)-$ $\frac{2 \pi^{\frac{\mathrm{d}}{2}}}{|\Lambda| \Gamma\left(\frac{s}{2}\right)(\mathrm{d}-s)}$ provides an analytic continuation of $\zeta_{\Lambda}(\cdot, x)$ and thus a definition for any $s$. The authors of \[HSS, HSSS, BoHS\] then use $F_{s, \Lambda}$ as the periodized Riesz interaction function of the torus $\mathbb{R}^{\mathrm{d}} / \Lambda$. Starting from (1.11), decomposing the integral into the integral over $(0,1)$ and that over $(1, \infty)$ and using the Poisson summation formula for the first part (see details in Section 2.2), one checks that $F_{s, \Lambda}$ is (up to constants) equal to $G_{\Lambda}$, so the same result as below applies to $\sum_{i \neq j} F_{s, n \Lambda_{0}}\left(a_{i}-a_{j}\right)$. Note that a similar formula to (1.11) but relating the Epstein zeta function to the Jacobi Theta function is also well-known, see for instance \[CKMRV2, p. 8\] and BoHS, Chap. 10\], and this formula can be used to retrieve (1.11).

### 1.3. Result

We can now provide a complete statement.

**Theorem 2**. If the Cohn-Kumar conjecture (for smooth functions) is true, then $\Lambda_{0}$ achieves the minimum of $\mathcal{W}_{n \Lambda_{0}}$ for every integer n and every $0 \leq s<\mathrm{d}$, hence of $\mathrm{e}_{\mathrm{Jel}}$ and of $\mathbb{W}$ in all Coulomb cases $(\mathrm{d} \geq 2)$ and all Riesz cases with $\max (\mathrm{d}-2,0) \leq s<\mathrm{d}$.

Of course, since the conjecture holds in dimension 8 and 24 we then have a positive answer:

**Corollary 3**. The $E_{8}$ lattice in dimension 8, resp. Leech lattice in dimension 24, achieves the minima above.

Combined with the results of \[RoSe, PS\], this shows a complete crystallization result at zero temperature for the Coulomb and Riesz gases in dimensions 8 and 24.

As mentioned above, in dimension 2 and for the Coulomb interaction, it was conjectured in \[SS1\] that the triangular lattice achieves the minimum of $\mathbb{W}$. By analyzing the minimization of the logarithmic energy on the 2-sphere, it was then shown by Bétermin and Sandier \[BS\] that this conjecture is equivalent to a conjecture of Brauchart-Hardin-Saff made in \[BrHS\] by an analytic continuation argument. We can thus say that

**Corollary 4**. In dimension 2, the Cohn-Kumar conjecture implies the mutually equivalent conjectures of \[BrHS\], \[SS1\] and \[Wi\].

Thus, proving the Cohn-Kumar conjecture in dimension 2 would prove the Wigner conjecture in dimension 2, complete the program of \[SS1\] of proving the emergence of the triangular Abrikosov lattice of vortices starting from the Ginzburg-Landau model of superconductivity, as well as complete the proof of crystallization of the two-dimensional Coulomb gas at zero temperature in \[SS2\].

We have not said anything about the uniqueness of $\Lambda_{0}$ as a minimizer. Because of the definition (1.1), uniqueness cannot hold since any finite set perturbation of $\Lambda_{0}$ remains a minimizer. The same is true for $\mathbb{W}$ in view of its definition (A.3)-(A.4). However, when restricting to a periodic situation and minimizing $\mathcal{W}_{n \Lambda_{0}}$ for fixed $n$, the result of \[CKMRV2\] gives uniqueness of $\Lambda_{0}$ up to isometries.

Acknowledgements: MP is supported by the Fondecyt Iniciación grant number 11170264 entitled "Sharp asymptotics for large particle systems and topological singularities". SS is supported by by NSF grant DMS-1700278 and by a Simons Investigator grant. She wishes to thank Stephen Miller for stimulating the writing of this note and to him, Mathieu Lewin and Ed Saff for helpful comments on the first draft.

## 2. Proofs

### 2.1. Proof of Lemma 1

First, we note that

$$
\sum_{v \in n \Lambda} \Psi_{t}(x-v)-\frac{1}{N}:=\Phi_{t}(x)
$$

is the heat kernel of $\mathbb{R}^{\mathrm{d}} /(n \Lambda)$ (with average 0). By the spectral gap of the torus, it decays exponentially fast in time, hence the integral in (1.11) converges.

For the usual Coulomb kernel (up to a multiplicative constant) g with $s=\mathrm{d}-2$ (or $\mathrm{g}=-\log$ in dimension 2) it is well-known that at least in dimension $\mathrm{d} \geq 3, \mathrm{~g}(x)$ is the integral in time of the standard heat kernel. To get the similar formula with weight (1.11) for the fractional periodic Green function in all dimensions we can either proceed by Fourier transform and using the formula (1.2), or by spectral representation of $(-\Delta)$ and using (1.2), as follows.

The operator $(-\Delta)^{-\frac{\mathrm{d}-s}{2}}$ is well-defined over the $L^{2}$-orthogonal space to the constant functions on $\mathbb{R}^{d} / \Lambda$. If $0=\lambda_{1}<\lambda_{2} \leq \cdots$ are the eigenvalues of $-\Delta$ over $L^{2}\left(\mathbb{R}^{d} / \Lambda\right)$ counted with multiplicity and $\varphi_{k}$ are corresponding eigenfunctions, then

$$
G_{\Lambda}(x-y)=\sum_{k \geq 2} \lambda_{k}^{-\frac{\mathrm{d}-s}{2}} \varphi_{k}(x) \varphi_{k}(y) \quad \text { and } \quad \Psi_{t}(x-y)=\sum_{k \geq 1} e^{-t \lambda_{k}} \varphi_{k}(x) \varphi_{k}(y) .
$$

The $L^{2}$-projection onto the constant functions (i.e. onto the eigenspace corresponding to $\lambda_{1}$ ) is given by the constant kernel $N^{-1}$. Now using the formula $\lambda_{k}^{-\alpha}=\frac{1}{\Gamma(\alpha)} \int_{0}^{\infty} e^{-t \lambda_{k}} t^{\alpha-1} d t$ for $\alpha=\frac{\mathrm{d}-s}{2}$ and by the orthogonality of the $\varphi_{k}$, we find the desired formula (1.11).

### 2.2. Equality between $F_{s, \Lambda}$ and $G_{\Lambda}$

Starting from the definition of $G_{\Lambda}$ in (1.11), we split the integral into two intervals, \[0, 1\] and $[1, \infty)$. In the first interval we rewrite

$$
\sum_{v \in \Lambda} \Psi_{t}(x-v)-\frac{1}{|\Lambda|}=\Phi_{t}(x)=\sum_{v \in \Lambda} \frac{e^{-\frac{|x+v|^{2}}{4 t}}}{(4 \pi t)^{\frac{\mathrm{d}}{2}}}-\frac{1}{|\Lambda|} .
$$

In the second interval, we may use Poisson summation to rewrite

$$
\Phi_{t}(x)=\frac{1}{|\Lambda|} \sum_{w \in \Lambda^{*} \backslash\{0\}} e^{-4 \pi^{2}|w|^{2} t} e^{2 i \pi w \cdot x} .
$$

We then integrate over each interval and perform the change of variables $t \rightarrow 1 / t$ to retrieve $F_{s, \Lambda}$ as in (1.14), up to multiplicative and additive constants.

### 2.3. Proof of Theorem 2

If $a_{1}, \ldots, a_{N}$ is a configuration of $N$ points in $\mathbb{R}^{\mathrm{d}} /(n \Lambda)$, then the $n \Lambda$-periodic configuration in the whole $\mathbb{R}^{\mathrm{d}}$ formed by $\cup_{i=1}^{N}\left\{a_{i}+n \Lambda\right\}$ has $p$-energy equal to

$$
\frac{1}{N} \sum_{j \neq k} \sum_{v \in n \Lambda \backslash\left\{a_{k}-a_{j}\right\}} p\left(\left|v+a_{j}-a_{k}\right|\right) .
$$

If the Cohn-Kumar conjecture holds, then this quantity must be larger than that of $\Lambda_{0}$. We deduce that, for $p$ smooth and completely monotone in the squared distance, we have

$$
\frac{1}{N} \sum_{j \neq k} \sum_{v \in n \Lambda \backslash\left\{a_{k}-a_{j}\right\}} p\left(\left|v+a_{j}-a_{k}\right|\right) \geq E_{p}\left(\Lambda_{0}\right)=\frac{1}{N} \sum_{j \neq k} \sum_{v \in n \Lambda_{0} \backslash\left\{a_{k}^{0}-a_{j}^{0}\right\}} p\left(\left|v+a_{j}^{0}-a_{k}^{0}\right|\right) .
$$

Here we view $a_{j}^{0}$ as the configuration of points of $\Lambda_{0}$ in $\mathbb{R}^{\mathrm{d}} /\left(n \Lambda_{0}\right)$ which is also identified informally with $\Lambda_{0}$ itself.

Applying (2.1) to $p=\Psi_{t}$ (which is completely monotone in the squared distance), and plugging into (1.11) we deduce that, for any configuration $a_{1}, \ldots, a_{N}$ in $\mathbb{R}^{\mathrm{d}} /\left(n \Lambda_{0}\right)$,

$$
\begin{aligned}
\sum_{j \neq k} G_{n \Lambda_{0}}\left(a_{j}-a_{k}\right) & =\frac{1}{\Gamma\left(\frac{\mathrm{~d}-s}{2}\right)} \sum_{j \neq k} \int_{0}^{\infty}\left(\sum_{v \in n \Lambda_{0}} \Psi_{t}\left(a_{j}-a_{k}-v\right)-\frac{1}{N}\right) t^{\frac{\mathrm{d}-s}{2}-1} d t \\
& \geq \frac{1}{\Gamma\left(\frac{\mathrm{~d}-s}{2}\right)} \sum_{j \neq k} \int_{0}^{\infty}\left(\sum_{v \in n \Lambda_{0}} \Psi_{t}\left(a_{j}^{0}-a_{k}^{0}-v\right)-\frac{1}{N}\right) t^{\frac{\mathrm{d}-s}{2}-1} d t \\
& =\sum_{j \neq k} G_{n \Lambda_{0}}\left(a_{j}^{0}-a_{k}^{0}\right)
\end{aligned}
$$

In view of (1.8) and (1.10) this completes the proof.

## Appendix A. Definition of W

For the interested reader we recall here the full definition of W from SS1, RoSe, PS\], with simplifications from \[LS1\]. Let us start with the Coulomb case which is the easiest.

Let $K_{R}$ denote the cube $[-R / 2, R / 2]^{\mathrm{d}}$ and $f$ the average. For any $\eta \in(0,1)$, we define

$$
\mathrm{g}_{\eta}:=\min (\mathrm{g}, \mathrm{~g}(\eta)), \quad \mathbf{f}_{\eta}:=\mathrm{g}-\mathrm{g}_{\eta} .
$$

Given a function $h$ corresponding to a Coulomb potential generated by $\mathcal{C}-1$, that is satisfying a relation of the form

$$
-\Delta h=c_{\mathrm{d}}\left(\sum_{x \in \mathcal{C}} \delta_{x}-1\right)
$$

we set

$$
h_{\eta}:=h-\sum_{x \in \mathcal{C}} \nabla \mathbf{f}_{\eta}(\cdot-x)
$$

which corresponds to the same potential but truncated near each $x \in \mathcal{C}$ (or equivalently with charges spread over $\partial B(x, \eta))$. Given an infinite point configuration in $\mathbb{R}^{\mathrm{d}}$ the Coulomb renormalized energy is defined as

$$
\mathbb{W}(\mathcal{C})=\inf \left\{\liminf _{R \rightarrow \infty} \lim _{\eta \rightarrow 0} f_{K_{R}}\left|\nabla h_{\eta}\right|^{2}-c_{\mathrm{d}} \mathrm{~g}(\eta), \quad-\Delta h=c_{\mathrm{d}}\left(\sum_{x \in \mathcal{C}} \delta_{x}-1\right) \text { in } \mathbb{R}^{\mathrm{d}}\right\} .
$$

The Riesz case is a little more complicated since then the Riesz kernel is not the kernel of a local operator. To handle this, we use the Caffarelli-Silvestre extension procedure \[CS\]: we work in the extended space $\mathbb{R}^{\mathrm{d}} \times \mathbb{R}$ or $\mathbb{R}^{\mathrm{d}+1}$ (and identify $\mathbb{R}^{\mathrm{d}}$ with $\mathbb{R}^{\mathrm{d}} \times\{0\}$ ) with the last variable denoted $y$. We let $\delta_{\mathbb{R}^{\mathrm{d}}}$ denote the uniform measure on $\mathbb{R}^{\mathrm{d}} \times\{0\}$. Then $\mathrm{g}(x)=|x|^{-s}$ is the kernel of the operator $-\operatorname{div}\left(|y|^{\gamma} \nabla \cdot\right)$ in $\mathbb{R}^{\mathrm{d}+1}$ for $\gamma=s-\mathrm{d}+1$. We still use the definition (A.1) as well as (A.2).

The Riesz renormalized energy of $\mathcal{C}$ is then defined by

$$
\begin{aligned}
\mathbb{W}(\mathcal{C})=\inf & \left\{\liminf _{R \rightarrow \infty} \lim _{\eta \rightarrow 0} \frac{1}{R^{\mathrm{d}}} \int_{K_{R} \times \mathbb{R}}|y|^{\gamma}\left|\nabla h_{\eta}\right|^{2}-c_{\mathrm{d}, s} \mathrm{~g}(\eta),\right. \\
& \left.-\operatorname{div}\left(|y|^{\gamma} \nabla h\right)=c_{\mathrm{d}, s}\left(\sum_{x \in \mathcal{C}} \delta_{(x, 0)}-\delta_{\mathbb{R}^{\mathrm{d}}}\right) \text { in } \mathbb{R}^{\mathrm{d}+1}\right\} .
\end{aligned}
$$

## References

\[AS\] A. Aftalion, S. Serfaty, Lowest Landau level approach for the Abrikosov lattice of a superconductor close to $H_{c_{2}}$, Selecta Math, 13, (2007), No 2, 183-202. \[ABN\] A. Aftalion, X. Blanc, F. Nier, Lowest Landau level functional and Bargmann spaces for Bose-Einstein condensates, J. Funct. Anal. 241 (2006), 661-702. \[BBH\] F. Bethuel, H. Brezis, F. Hélein, Ginzburg-Landau Vortices, Birkhäuser, 1994. \[BPL\] L. Bétermin, M. Petrache, L. de Luca, Crystallization to a square lattice for a 2-body potential, arXiv:1907.06105. \[BS\] L. Bétermin, E. Sandier, Renormalized energy and asymptotic expansion of optimal logarithmic energy on the sphere, Constr. Approx. 47, No 1, (2018), 39-74. \[BLe\] X. Blanc, M. Lewin, The Crystallization Conjecture: A Review, EMS surveys 2 (2015), 255-306. \[BoHS\] S. Borodachov, D. Hardin, E. Saff, Discrete Energy on Rectifiable Sets, to appear in Springer Mathematical Monographs. \[BoS\] A. Borodin, S. Serfaty, Renormalized Energy Concentration in Random Matrices, Comm. Math. Phys. 320, No 1, (2013), 199-244. \[BGMWZ\] J. Borwein, M. Glasser, R. McPhedran, J. Wan, I. Zucker, Lattice sums, then and now, Cambridge University Press, 2013. \[BrHS\] S. Brauchart, D. Hardin, E. Saff, The next-order term for optimal Riesz and logarithmic energy asymptotics on the sphere. Recent advances in orthogonal polynomials, special functions, and their applications, 31-61, Contemp. Math., 578, Amer. Math. Soc., Providence, RI, 2012. \[CS\] L. A. Caffarelli, L. Silvestre, An extension problem related to the fractional Laplacian, Comm. PDE 32, (2007), no 7-9, 1245-1260. \[Cas\] J. W. S. Cassels, On a problem of Rankin about the Epstein zeta-function. Proc. Glasgow Math. Assoc. 4 (1959), 73-80. \[Ch\] P. Chiu, Height of flat tori, Proc. Amer. Math. Soc. 125 (1997), no. 3, 723-730. \[Coh\] H. Cohn, A conceptual breakthrough in sphere packing, Notices AMS 64 (2017), no. 2, 102-115. \[CK\] H. Cohn, A. Kumar, Universally optimal distribution of points on spheres. J. Amer. Math. Soc. 20 (2007), no. 1, 99-148. \[CKMRV1\] H. Cohn, A. Kumar, S. D. Miller, D. Radchenko, M. Viazovska, The sphere packing problem in dimension 24, Ann. of Math. (2) 185 (2017), no. 3, 1017-1033. \[CKMRV2\] H. Cohn, A. Kumar, S. D. Miller, D. Radchenko, M. Viazovska, Universal optimality of the E8 and Leech lattices and interpolation formulas, arXiv:1902.05438. \[CP\] C. Cotar, M. Petrache, Equality of the Jellium and Uniform Electron Gas next-order asymptotic terms for Coulomb and Riesz potentials, arXiv:1707.07664. \[CS\] R. Coulangeon, A. Schürmann, Energy minimization, periodic sets and spherical designs, Int. Math. Res. Not. (2012), no. 4, 829-848. \[Dia\] P. H. Diananda, Notes on two lemmas concerning the Epstein zeta-function. Proc. Glasgow Math. Assoc. 6, (1964), 202-204. \[Enno1\] V. Ennola, A remark about the Epstein zeta function. Proc. Glasgow Math. Assoc. 6, (1964), 198-201. \[Enno2\] V. Ennola, On a problem about the Epstein zeta-function. Proc. Cambridge Philos. Soc. 60, 855-875, (1964). \[GS\] Y. Ge, E. Sandier, On lattices with finite Coulombian interaction energy in the plane, arXiv: 1307.2621. \[GMS\] D. Goldman, C. Muratov, S. Serfaty, The Gamma-limit of the two-dimensional Ohta-Kawasaki functional. Part II: Droplet arrangement at the sharp-interface level via the Renormalized Energy, Arch. Rat. Mech. Anal. 212 (2014), no. 2, 445-501. \[HSS\] D. Hardin, E. Saff, B. Simanek, Periodic discrete energy for long-range potentials, J. Math. Phys. 55 (2014), no. 12, 123509. \[HSSS\] D. Hardin, E. Saff, B. Simanek, Y. Su, Next order energy asymptotics for Riesz potentials on flat tori, Inter. Math. Res. Not. (2017), No. 12, 3529-3556. \[dLV\] D. de Laat, F. Vallentin, A breakthrough in sphere packing : the search for magic functions, Nieuw Archief voor Wiskunde (5) 17 (2016), 184-192. \[Le\] T. Leblé, Logarithmic, Coulomb and Riesz energy of point processes, J. Stat. Phys 162 (4), (2016), 887-923. \[LS1\] T. Leblé, S. Serfaty, Large Deviation Principle for Empirical Fields of Log and Riesz gases, Inventiones Math. 210, No. 3, 645-757. \[LLS\] M. Lewin, E. Lieb, R. Seiringer, A floating Wigner crystal with no boundary charge fluctuations, to appear in Phys. Rev. B. \[LN\] E. Lieb, H. Narnhofer, The thermodynamic limit for jellium, J. Stat. Phys. 12, No 4 (1975), 291-310. \[Mont\] H. L. Montgomery, Minimal Theta functions. Glasgow Math J. 30, (1988), No. 1, 75-85, (1988). \[Ni\] F. Nier, A propos des fonctions theta et des réseaux d?Abrikosov, Séminaire Equations aux dérivées partielles (Polytechnique), (2006-2007), Talk no. 12. \[OSP\] B. Osgood, R. Phillips, P. Sarnak, Extremals of Determinants of Laplacians, J. Funct. Anal. 80 (1988), 148-211. \[PRN\] M. Petrache, S. Rota Nodari, Equidistribution of jellium energy for Coulomb and Riesz Interactions, Constr. Approx. 47, (2018), 163-210. \[PS\] M. Petrache, S. Serfaty, Next Order Asymptotics and Renormalized Energy for Riesz Interactions, J. Inst. Math. Jussieu 16 (2017) No. 3, 501-569. \[Ra\] C. Radin, The ground states for soft disks, J. Stat. Phys. 26 (1981), no. 2, 365-373. \[Ran\] R. A. Rankin, A minimum problem for the Epstein zeta function,. Proc. Glasgow Math. Assoc, 1 (1953), 149-158. \[RoSt\] L. Roncal, P. R. Stinga, Fractional Laplacian on the torus, Comm. Contemp. Math. 18.03 (2016), 1550033. \[RNS\] S. Rota Nodari, S. Serfaty, Renormalized energy equidistribution and local charge balance in 2D Coulomb systems, Inter. Math. Res. Not. 11 (2015), 3035-3093. \[RoSe\] N. Rougerie, S. Serfaty, Higher Dimensional Coulomb Gases and Renormalized Energy Functionals, Comm. Pure Appl. Math 69 (2016), 519-605. \[SS1\] E. Sandier, S. Serfaty, From the Ginzburg-Landau model to vortex lattice problems, Comm. Math. Phys. 313 (2012), 635-743. \[SS2\] E. Sandier, S. Serfaty, 2D Coulomb Gases and the Renormalized Energy, Annals of Proba, 43, no 4, (2015), 2026-2083. \[SaSt\] P. Sarnak and A. Strömbergsson, Minima of Epstein’s zeta function and heights of flat tori, Invent. Math. 165 (2006), no. 1, 115-151. \[S1\] S. Serfaty, Coulomb gases and Ginzburg-Landau vortices, Zurich Lectures in Advanced Mathematics, 70, Eur. Math. Soc., 2015. \[S2\] S. Serfaty, Systems of points with Coulomb interactions, Proceedings International Congress of Mathematicians, Rio de Janeiro, 2018. \[Th\] F. Theil, A proof of crystallization in two dimensions, Comm. Math. Phys. 262 (2006), no. 1, 209-236. \[Via\] M. Viazovska, The sphere packing problem in dimension 8, Ann. of Math. 185 (2) (2017), no. 3, 991-1015. \[Wi\] E. P. Wigner, On the interaction of electrons in metals, Phys. Rev. 46, (1934), 1002-1011. (M. Petrache) Puc Chile, Facultad de Matematicas, Av. Vicuna Mackenna 4860, 6904441, Santiago, Chile E-mail address: decostruttivismo@gmail.com (S. Serfaty) Courant Institute of Mathematical Sciences, New York University, 251 Mercer St., New York, NY 10012 E-mail address: serfaty@cims.nyu.edu
