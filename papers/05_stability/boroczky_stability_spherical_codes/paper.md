---
title: "Stability of optimal spherical codes"
author: ["Károly J. Böröczky", "Alexey Glazyrin"]
---

Károly J. Böröczky\*, Alexey Glazyrin ${ }^{\dagger}$

[原版 PDF](source.pdf) · [全部论文](../../../library.md)

> [!abstract] Abstract
> For many extremal configurations of points on a sphere, the linear programming approach can be used to show their optimality. In this paper we establish the general framework for showing stability of such configurations and use this framework to prove the stability of the two spherical codes formed by minimal vectors of the lattice $E_{8}$ and of the Leech lattice.

## 1 Definitions and main results

By a spherical $d$-dimensional code we mean a finite set of points from the unit sphere $\mathbb{S}^{d-1}$. A $d$-dimensional spherical code with $N$ points is called a $(d, N, s)$ -code if all pairwise dot products of distinct points from the code are not greater than $s$. When we say that a $(d, N, s)$-code is optimal, we mean that there doesn’t exist a $\left(d, N^{\prime}, s\right)$-code with $N^{\prime}>N$.

In this paper, we consider optimal spherical codes whose optimality can be shown via the linear programming bound. In particular, we want to concentrate on two classical codes, the (8, 240, 1/2)-code and the (24, 196560, 1/2)-code. The optimality of these codes was shown independently by Odlyzko and Sloane \[12\] and by Levenshtein \[11\]. Bannai and Sloane \[3\] proved that both the $(8,240,1 / 2)$-code and the (24, 196560, 1/2)-code are unique up to orthogonal transformations in their respective spaces. Actually, assuming that the non-zero vectors of minimal length of the corresponding lattices are of unit length, the (8, 240, 1/2)-code consists of $E_{8} \cap S^{7}$, and the (24, 196560, 1/2)-code consists of $\Lambda_{24} \cap S^{23}$, where $\Lambda_{24}$ is the Leech lattice. These codes solve the kissing number problem in $\mathbb{R}^{8}$ and $\mathbb{R}^{24}$ (see Conway, Sloane \[6\] and Erikson, Zinoviev \[8\]); namely, the maximum number of non-overlapping unit balls touching a given unit ball is 240 in $\mathbb{R}^{8}$ and 196560 in $\mathbb{R}^{24}$. Some recent related results include Balla, Draxler, Keevash, Sudakov \[1\] about spherical codes, and Keevash, Long \[10\] about stability of codes.

> [!note]- Source note
> \*Alfréd Rényi Institute of Mathematics, Hungarian Academy of Sciences, Reáltanoda u. 13-15., H-1053 Budapest, Hungary, boroczky.karoly.j@renyi.hu, Research is supported in parts by NKFIH grant 132002. ${ }^{\dagger}$ The University of Texas Rio Grande Valley, School of Mathematical & Statistical Sciences, One West University Blvd, Brownsville, Texas, USA, Alexey.Glazyrin@utrgv.edu, Research is partially supported by NSF grant DMS-2054536

We will call two symmetric matrices $P, Q$ of the same size $\delta$-close if $\| P-$ $Q \|\left.\right|_{\text {max }} \leq \delta$.

**Definition 1**. Two spherical $d$-dimensional codes $A=\left\{a_{1}, \ldots, a_{k}\right\}$ and $B=$ $\left\{b_{1}, \ldots, b_{k}\right\}$ are called $\delta$-close if there is a permutation $\sigma$ on $B$ such that the Gram matrices of $A$ and $\sigma(B)$ are $\delta$-close.

As in the papers and books referenced above, our approach is based on the linear programming bound. For the linear programming bound for sphere packings on $\mathbb{S}^{d-1}$ we define Gegenbauer polynomials $Q_{i}, i \in \mathbb{N}$, in one variable where each $Q_{i}$ is of degree $i$, and satisfies the following recursion:

$$
\begin{aligned}
Q_{0}(t) & =1 \\
Q_{1}(t) & =t \\
Q_{i+1}(t) & =\frac{(2 i+d-2) t Q_{i}(t)-i Q_{i-1}(t)}{i+d-2} \text { for } i \geq 2 .
\end{aligned}
$$

We do not signal the dependence of $Q_{i}$ on $d$ because the original notation for the Gegenbaur polynomial is $Q_{i}=Q_{i}^{(\alpha)}$ for $\alpha=\frac{d-2}{2}$ as

$$
\int_{-1}^{1} Q_{i}(t) Q_{j}(t)\left(1-t^{2}\right)^{\frac{d-3}{2}} d t=0 \quad \text { if } i \neq j
$$

Polynomials are normalized so that $Q_{i}(1)=1$ for all $i$. The main property of these polynomials is that for any spherical code $\left\{a_{1}, \ldots, a_{k}\right\} \subset \mathbb{S}^{d-1}$ and any non-negative $i$, the $k \times k$ matrix $Q_{i}\left(\left\langle a_{m}, a_{n}\right\rangle\right)$ is positive semi-definite (see Schoenberg \[14\] or the book of Erikson and Zinoviev \[8\]).

We use the following version of the linear programming bound.

**Theorem 1**. Let $d \geq 2$. If $f=f_{0} Q_{0}+f_{1} Q_{1}+\ldots+f_{k} Q_{k}$ for $k \geq 1$ and $f_{1}, \ldots, f_{k} \geq 0$, then, for a spherical code $X$ with $N$ points,

$$
N f(1)+\sum_{\substack{x, y \in X \\ x \neq y}} f(\langle x, y\rangle) \geq N^{2} f_{0} .
$$

> [!proof]- Proof
> The $N \times N$ matrix formed by $\left(f-f_{0} Q_{0}\right)(\langle x, y\rangle)$ for all $x, y \in X$ must be positive semi-definite. Hence its sum of elements is non-negative. Since
>
> $$
> \sum_{x, y \in X} f(\langle x, y\rangle)=N f(1)+\sum_{\substack{x, y \in X \\ x \neq y}} f(\langle x, y\rangle)
> $$
>
> and
>
> $$
> \sum_{x, y \in X} f_{0} Q_{0}(\langle x, y\rangle)=N^{2} f_{0},
> $$
>
> the statement of the theorem follows immediately. $\square$



| $n$ | $N$ | $M$ | Inner products | Name |
|:---|:---|:---|:---|:---|
| 2 | $N$ | $N-1$ | $\cos (2 \pi j / N)(1 \leq j \leq N / 2)$ | $N$-gon |
| $n$ | $N \leq n$ | 1 | $-1 /(N-1)$ | simplex |
| $n$ | $n+1$ | 2 | $-1 / n$ | simplex |
| $n$ | $2 n$ | 3 | -1,0 | cross polytope |
| 3 | 12 | 5 | $-1, \pm 1 / \sqrt{5}$ | icosahedron |
| 4 | 120 | 11 | $-1, \pm 1 / 2,0,( \pm 1 \pm \sqrt{5}) / 4$ | 600-cell |
| 8 | 240 | 7 | -1, ±1/2, 0 | $E_{8}$ roots |
| 7 | 56 | 5 | -1, ±1/3 | kissing |
| 6 | 27 | 4 | -1/2, 1/4 | kissing/Schläfli |
| 5 | 16 | 3 | -3/5, 1/5 | kissing |
| 24 | 196560 | 11 | $-1, \pm 1 / 2, \pm 1 / 4,0$ | Leech lattice |
| 23 | 4600 | 7 | -1, ±1/3, 0 | kissing |
| 22 | 891 | 5 | -1/2, -1/8, 1/4 | kissing |
| 23 | 552 | 5 | -1, ±1/5 | equiangular lines |
| 22 | 275 | 4 | -1/4, 1/6 | kissing |
| 21 | 162 | 3 | -2/7, 1/7 | kissing |
| 22 | 100 | 3 | -4/11, 1/11 | Higman-Sims |
| $q \frac{q^{3}+1}{q+1}$ | $(q+1)\left(q^{3}+1\right)$ | 3 | $-1 / q, 1 / q^{2}$ | isotropic subspaces |
|  | (4 if $q=2$ ) |  |  | ( $q$ a prime power) |

Table 1: Table of the known sharp configurations, together with the 600-cell (from \[5\]).

The classical linear programming bound (sometimes called the Delsarte bound) for $(d, N, s)$-codes is a simple corollary of Theorem 1; if we additionally require $f_{0}>0$ and $f(t) \leq 0$ for all $t \in[-1, s]$, then for any $(d, N, s)$-code

$$
N \leq f(1) / f_{0},
$$

because all $f(\langle x, y\rangle)$ will be non-positive for $x \neq y$.

**Definition 2**. A spherical $(d, N, s)$-code is called Delsarte-tight if there exists a polynomial $f=f_{0} Q_{0}+f_{1} Q_{1}+\ldots+f_{k} Q_{k}$ for $k \geq 1, f_{0}>0$ and $f_{1}, \ldots, f_{k} \geq 0$, such that $f(t) \leq 0$ for all $t \in[-1, s]$ and $N=f(1) / f_{0}$.

In the case all coefficients $f_{1}, \ldots, f_{k}$ are strictly positive, a Delsarte-tight set is known in literature as a sharp set (see \[2\] for more details). This is not always the case that all these coefficients are strictly positive. For instance, the vertices of a 600-cell in $\mathbb{S}^{3}$ form a Delsarte-tight but not sharp set. Table 1 from \[5\] lists all known sharp configurations with their inner products and types.

The main goal of this paper is to find out what codes satisfy the relaxed condition on the maximal inner product if the strict condition defines a Delsarte- tight $(d, N, s)$-code. We consider $(d, N, s+\varepsilon)$-codes and show how close they must be to Delsarte-tight $(d, N, s)$-codes.

Theorem 2 (Weak stability of Delsarte-tight codes). If there exists a Delsartetight $(d, N, s)$-code, then, for sufficiently small positive $\varepsilon$, any $d$-dimensional spherical code with all pairwise dot products less than $s+\varepsilon$ has no more than $N$ points and for any $(d, N, s+\varepsilon)$-code $S$ there is a constant $C$ and an isometry $A$ of $\mathbb{S}^{d-1}$ such that pairwise spherical distances between the points of $A(S)$ and the points of some Delsarte-tight $(d, N, s)$-code $T$ are not greater than $C \varepsilon^{1 / m}$, where $m$ is the largest root multiplicity of the polynomial $f$ corresponding to a Delsarte-tight code $T$ as described in Definition 2.

In all known examples of Delsarte-tight spherical codes (see Table 1), the largest root multiplicity $m$ of their corresponding polynomials is 1 or 2. Theorem 2 is applicable to all codes from Table 1. Essentially for these codes, the theorem means 1/2-Hölder contunuity of optimal codes depending on the maximal inner product.

For several optimal spherical codes (simplex, cross polytope, icosahedron, 600-cell), their optimality can be show using the so-called simplex bound. The strong stability of the simplex bound for these codes was shown in \[4\].

As the main results of this paper we show the strong stability of the linear programming bound for the (8, 240, 1/2)-code and the (24, 196560, 1/2)-code.

Theorem 3 (Strong stability of the (8, 240, 1/2)-code). For sufficiently small positive $\varepsilon$, any 8-dimensional spherical code with all pairwise dot products less than $1 / 2+\varepsilon$ has no more than 240 points and for any (8, 240, 1/2 + $\varepsilon$ )-code $S$ there is a constant $C_{8}$ and an isometry $A$ of $\mathbb{S}^{7}$ such that pairwise spherical distances between the points of $A(S)$ and the points of the (8, 240, 1/2)-code are not greater than $C_{8} \varepsilon$.

Theorem 4 (Strong stability of the (24, 196560, 1/2)-code). For sufficiently small positive $\varepsilon$, any 24-dimensional spherical code with all pairwise dot products less than $1 / 2+\varepsilon$ has no more than 196560 points and for any (24, 196560, 1/2 + $\varepsilon)$-code $S$ there is a constant $C_{24}$ and an isometry $A$ of $\mathbb{S}^{23}$ such that pairwise spherical distances between the points of $A(S)$ and the points of the (24, 196560, 1/2)-code are not greater than $C_{24} \varepsilon$.

We also find concrete Lipschitz constants $C_{8}$ and $C_{24}$. The paper is organized as follows. In Section 2 we prove the weak stability of Gram matrices of Delsarte-tight codes. Section 3 is devoted to the stability of eigendecompositions of positive semi-definite matrices. These two sections combined give the proof of Theorem 2. In Sections 4 and 5 we analyze the (8, 240, 1/2)- and (24, 196560, 1/2)-codes and obtain the strong stability of these codes subsequently proving Theorems 3 and 4, respectively.

## 2 Weak stability of Gram matrices for Delsartetight codes

**Lemma 2.1**. A symmetric real matrix with 1’s on the diagonal is a Gram matrix of a $d$-dimensional spherical code if and only if all principal minors of this matrix of size greater than $d$ are 0 and all principal minors of this matrix of size not greater than $d$ are non-negative.

> [!proof]- Proof
> Since all principal minors are non-negative, by Sylvester’s criterion, the matrix is positive semi-definite and thus is a Gram matrix of a spherical code. If a symmetric matrix has rank $r$, then at least one principal minor of size $r$ is not 0 \[15, Chapter VI, Theorem 4\]. Any principal minor of size greater than $d$ is 0. Therefore, the rank of the matrix is not greater than $d$ and the spherical code is $d$-dimensional. $\square$



We consider a fixed set $X=\left\{x_{1}, \ldots, x_{l}\right\}$ of real numbers and a set $M_{X}$ of all square matrices of size not greater than $N$ with all their entries from $X$.

**Lemma 2.2**. There exists $\varepsilon=\varepsilon(X, N)$ such that for any $\delta<\varepsilon$ and any square matrix $A$ of size not greater than $N$ which is $\delta$-close to a matrix $B$ from $M_{X}$, the following conditions hold: 1) if $\operatorname{det} A=0$, then $\operatorname{det} B=0$; 2) if $\operatorname{det} A \geq 0$, then $\operatorname{det} B \geq 0$.

> [!proof]- Proof
> There are finitely many matrices in $M_{X}$ so there is the minimal nonzero value $K$ among all $|\operatorname{det} B|, B \in M_{X}$. Due to the Lipschitz continuity of determinants, there exists also a constant $C$ such that $|\operatorname{det} A-\operatorname{det} B| \leq C \delta$ for any matrix $B, B \in M_{X}$, and any $A \delta$-close to $B$. It is clear that, if we choose $\varepsilon=K / C$, both conditions 1) and 2) must hold because the determinants of $A$ and $B$ will differ by less than $K$. $\square$



**Theorem 5**. If there exists a Delsarte-tight $(d, N, s)$-code, then, for sufficiently small positive $\varepsilon$, any $d$-dimensional spherical code with all pairwise dot products less than $s+\varepsilon$ has no more than $N$ points and for any $(d, N, s+\varepsilon)$-code $S$ there is a constant $K$ such that this code is $K \varepsilon^{1 / m}$-close to some $(d, N, s)$-code, where $m$ is the largest root multiplicity of the polynomial $f$ described in Definition 2.

> [!proof]- Proof
> We will begin the proof with several properties of Delsarte-tight sets. If we have equality in (2), then (1) shows that all values $\langle x, y\rangle$ for $x \neq y$, $x, y \in X$ are roots of $f$. Denote the set of roots of $f$ from the segment $[-1, s]$ by $x_{1}, \ldots, x_{l}$ and define $R=\left\{1, x_{1}, \ldots, x_{l}\right\}$. By $M_{R}$ we mean the set of all matrices of size no greater than $N$ with all entries from $R$.
>
> From the proof of Theorem 1 we can also conclude that the sum of elements of each matrix $Q_{i}(\langle x, y\rangle)$ is 0 in case the coefficient $f_{i}$ of $Q_{i}$ in the Gegenbauer expansion of $f$ is strictly positive.
>
> In case $f(s)<0$, we can choose any $\varepsilon$ such that $f$ is negative on $[s, s+\varepsilon]$. The linear programming bound will work for $s+\varepsilon$ as well and, since there are no roots of $f$ on $[s, s+\varepsilon]$, any $(d, N, s+\varepsilon)$-code is a $(d, N, s)$-code too. Hence we can assume that $f(s)=0$.
>
> Denote the minimal root of $f$ from $(s, 1)$ by $r$ if such a root exists. Otherwise, we take $r=1$. We will denote by $M$ the maximal value of $f(t) /(t-s)$ on $\left[s, \frac{s+r}{2}\right]$. Then for any positive $\varepsilon, \varepsilon \leq \frac{r-s}{2}$, the value of $f$ on $[s, s+\varepsilon]$ is not greater than $M \varepsilon$.
>
> Assume we had a $\left(d, N^{\prime}, s+\varepsilon\right)$-code $S$ with $N^{\prime} \geq N$. We want to prove the first part of the theorem and show that $N^{\prime}=N$ if $\varepsilon$ is small enough. For any pair $x, y$ of distinct points from $S$, the value of $f(\langle x, y\rangle)$ is either nonpositive if $\langle x, y\rangle \in[-1, s]$ or, as we have shown above, not greater than $M \varepsilon$ if $\langle x, y\rangle \in[s, s+\varepsilon]$. This implies that
>
> $$
> \sum_{\substack{x, y \in X \\ x \neq y}} f(\langle x, y\rangle) \leq N^{\prime}\left(N^{\prime}-1\right) M \varepsilon .
> $$
>
> Combining this inequality with Theorem 1 we get
>
> $$
> \begin{gathered}
> N^{\prime} f(1)+N^{\prime}\left(N^{\prime}-1\right) M \varepsilon \geq N^{\prime 2} f_{0}, \\
> f(1)+\left(N^{\prime}-1\right) M \varepsilon \geq N^{\prime} f_{0} .
> \end{gathered}
> $$
>
> From the tightness of the linear programming bound for the $(d, N, s)$-code we know that $f(1)=N f_{0}$. If we assume $N^{\prime}>N$, we get
>
> $$
> \varepsilon \geq \frac{N^{\prime}-N}{N^{\prime}-1} \cdot \frac{f_{0}}{M} \geq \frac{1}{N} \cdot \frac{f_{0}}{M},
> $$
>
> which doesn’t hold for $\varepsilon<\frac{f_{0}}{N M}$. From this moment on, we consider only $\varepsilon<\min \left\{\frac{f_{0}}{N M}, \frac{r-s}{2}\right\}$ to prove the second part of the theorem. From Theorem 1 we conclude that $\sum_{\substack{x, y \in X \\ x \neq y}} f(\langle x, y\rangle)=$ 0. All positive elements of this sum are not greater than $M \varepsilon$ so any negative element is at least $-\left(N^{2}-N-1\right) M \varepsilon$.
>
> Denote the multiplicities of roots $x_{1}, \ldots, x_{l}$ of $f$ by $m_{1}, \ldots, m_{l}$, respectively. We define $M^{\prime}$ as the minimum of $\max \left\{\left|\frac{f(t)}{\left(t-x_{1}\right)^{m_{1}}}\right|, \ldots,\left|\frac{f(t)}{\left(t-x_{l}\right)^{m_{l}}}\right|\right\}$ over all $t \in$ \[-1, 1\]. By definition $M^{\prime}>0$. For each point $t \in[-1, s]$ there is $x_{j}$ such that $f(t) \leq-M^{\prime}\left|t-x_{j}\right|^{m_{j}}$. If $t=\langle x, y\rangle$ for distinct points $x, y$ from the $(d, N, s+\varepsilon)$ -code then we can combine it with the previous inequality:
>
> $$
> \begin{gathered}
> -M^{\prime}\left|t-x_{j}\right|^{m_{j}} \geq f(t) \geq-\left(N^{2}-N-1\right) M \varepsilon, \\
> \left|t-x_{j}\right| \leq\left(\left(N^{2}-N-1\right) \frac{M}{M^{\prime}} \varepsilon\right)^{1 / m_{j}} \leq K \varepsilon^{1 / m},
> \end{gathered}
> $$
>
> where $K=\max \left\{\left(N^{2}-N-1\right) \frac{M}{M^{\prime}}, 1\right\}$. We have just proved that the Gram matrix of the $(d, N, s+\varepsilon)$ code is $K \varepsilon^{1 / m_{-}}$ close to some matrix $B$ from $M_{R}$. From Lemma 2.2, there exists $\varepsilon_{0}=\varepsilon_{0}(R, N)$ such that, whenever $K \varepsilon^{1 / m}<\varepsilon_{0}$, if a minor of the Gram matrix of $X$ is 0 , then the corresponding minor of $B$ is 0 and, if a minor of the Gram matrix of $X$ is non-negative, then the corresponding minor of $B$ is non-negative. This means that, for $\varepsilon<\left(\frac{\varepsilon_{0}}{K}\right)^{m}$, all principal minors of $B$ of size greater than $d$ are 0 and all principal minors of $B$ of size not greater than $d$ are non-negative. By Lemma 2.1, $B$ is the Gram matrix of a $d$-dimensional spherical code. All non-diagonal entries of $B$ are roots of $f$ so the code is a Delsarte-tight $(d, N, s)$-code. $\square$



## 3 Stability of eigenvectors of positive semi-definite matrices

For a $N \times N$ matrix $T$, we write $\|T\|$ to denote its spectral norm and, for a $v \in \mathbb{R}^{d}$, we write $\|v\|$ to denote its $l_{2}$-norm. We say that two $N \times N$ matrices $A=\left[a_{i j}\right]$ and $B=\left[b_{i j}\right]$ are $\delta$-close for $\delta>0$ if $\left|a_{i j}-b_{i j}\right| \leq \delta$ for $i, j=1, \ldots, d$. It is well-known that $A$ and $B$ are $\|A-B\|$-close on the one hand, and if $A$ and $B$ are $\delta$-close, then $\|A-B\| \leq N \delta$ on the other hand.

For a linear subspace $L$ in some Euclidean space, we write $\cdot \mid L$ to denote the orthogonal projection into $L$. The following statement is Lemma 2.1 in Böröczky, Böröczky, Glazyrin, Kovács \[4\], which is needed in the proof of Theorem 6.

**Lemma 3.1**. If $d \geq 2, \varepsilon \in\left(0, \frac{1}{2 d}\right)$, and $u_{1}, \ldots, u_{d} \in S^{d-1}$ satisfy $\left|\left\langle u_{i}, u_{j}\right\rangle\right| \leq \varepsilon$ for $i \neq j$, then there exist an orthonormal basis $w_{1}, \ldots, w_{d}$ of $\mathbb{R}^{d}$ such that $\left\|u_{i}-w_{i}\right\| \leq 2 d \varepsilon$ for $i=1, \ldots, d$.

**Theorem 6**. For any non-trivial positive semi-definite symmetric matrix $B$ of size $N \geq 2$, one finds $\delta_{0}>0$ and $K>0$ depending on $B$ with the following property. If $A$ is a symmetric matrix of the same rank as $B$ and $\delta$-close to $B$, $0<\delta<\delta_{0}$, then there exist $N \times N$ positive semi-definite symmetric matrices $P$ and $Q$ such that $A=P P$ and $B=Q Q$ where $P$ and $Q$ are $K \delta$-close to each other.

Remark We may choose $K=\frac{85 N^{5} \max \{\sqrt{\|B\|}, 1\}}{\Delta}$ where $\Delta>0$ is the minimum of the minimal gap between consecutive eigenvalues of $B$ and the smallest positive eigenvalue of $B$.

> [!proof]- Proof
> For a positive semi-definite diagonal matrix $T$, we write $\sqrt{T}$ to denote the positive semi-definite diagonal matrix whose square is $T$.
>
> Let $r \geq 1$ be the common rank of $A$ and $B$. In addition, let $0<\lambda_{1}<$ $\ldots<\lambda_{k}, k \leq r$, be the different positive eigenvalues of $B$ with corresponding mutually orthogonal eigenspaces $L_{1}, \ldots, L_{k}, k \leq r$, whose dimensions naturally add up to $r$, and hence $L=L_{1}+\ldots+L_{k}$ is $r$ dimensional. Let $\Delta \in(0,1]$ be maximal such that $\lambda_{1} \geq \Delta$, and $\lambda_{j}-\lambda_{i} \geq \Delta$ for $j>i$. We assume that $\delta$ is small enough to have
>
> $$
> \frac{14 N^{4}}{\Delta} \cdot \delta<\frac{1}{2 N} .
> $$
>
> Let $D$ be the diagonal matrix $D$ such that the first $r$ diagonal entries are positive and increasing with the index, and $\lambda_{i}$ occurs as diagonal entry $\operatorname{dim} L_{i}$ times.
>
> There exists an $N \times N$ orthogonal matrix $M$ such that $M^{-1} B M=D$, and let $E=M^{-1} A M-D$. Since $\|A-B\| \leq N \delta$, we deduce that $\|E\| \leq N \delta$. We write coordinates in $\mathbb{R}^{N}$ with respect to the new orthonormal basis obtained via $M$. In particular, $D$ acts on $L_{i}$ by multiplication by $\lambda_{i}, i=1, \ldots, k$. For $j=1, \ldots, k$, let $I_{j} \subset\{1, \ldots, k\}$ be the set of indices of basis vectors contained in $L_{j}$, and hence $I_{1} \cup \ldots \cup I_{k}=\{1, \ldots, r\}$.
>
> Let $v_{1}, \ldots, v_{N}$ be an orthonomal set of eigenvectors of $M^{-1} A M$. We claim that there exist at least $r$ indices $i \in\{1, \ldots, N\}$ such that $\left\|v_{i} \mid L\right\| \geq \frac{1}{\sqrt{N}}$, or in other words, we may reindex $v_{1}, \ldots, v_{N}$ in a way such that
>
> $$
> \left\|v_{i} \mid L\right\| \geq \frac{1}{\sqrt{N}} \text { if } i \leq r .
> $$
>
> We suppose that (4) does not hold, and seek a contradicton. Obviously $r<N$ in this case. The indirect hypothesis yields that there exists a subset $J \subset$ $\{1, \ldots, N\}$ of indices of cardinality $N-r+1$ such that $\left\|v_{i} \mid L\right\|<\frac{1}{\sqrt{N}}$ for $i \in J$, and hence
>
> $$
> \left\|v_{i} \mid L^{\perp}\right\|>\sqrt{1-\frac{1}{N}} \text { for } i \in J .
> $$
>
> In addition, if $i \neq j$ for $i, j \in J$, then
>
> $$
> \left|\left\langle\left(v_{i} \mid L^{\perp}\right),\left(v_{j} \mid L^{\perp}\right)\right\rangle\right|=\left|\left\langle\left(v_{i} \mid L\right),\left(v_{j} \mid L\right)\right\rangle\right|<\frac{1}{N} .
> $$
>
> As $L^{\perp}$ is $N-r$ dimensional, there exists coefficient $\gamma_{i} \in \mathbb{R}$ for $i \in I$ with $\gamma=\max _{i \in J}\left|\gamma_{i}\right|>0$ such that $\sum_{i \in J} \gamma_{i}\left(v_{i} \mid L^{\perp}\right)=o$. There exists a $j \in J$ such that $\gamma=\left|\gamma_{j}\right|$. We deduce from the triangle inequality, (5) and (6) that
>
> $$
> 0=\left|\left\langle\left(v_{j} \mid L^{\perp}\right), \sum_{i \in J} \gamma_{i}\left(v_{j} \mid L^{\perp}\right)\right\rangle\right|>\gamma\left(1-\frac{1}{N}\right)-(N-r) \gamma \cdot \frac{1}{N} \geq 0 .
> $$
>
> This contradiction proves (4). For $i \leq r$, we have
>
> $$
> \left\|\left(\mu_{i} \operatorname{Id}-D\right) v_{i}\right\|=\left\|E v_{i}\right\| \leq N \delta .
> $$
>
> According to (4), there exists $\alpha \in I$ such that the $\alpha$ th coordinate of $v$ is at least $1 / \sqrt{N r}$ in absolute value. If $\alpha \in I_{j}$, then we have
>
> $$
> \left|\mu_{i}-\lambda_{j}\right| \leq \sqrt{N r} N \cdot \delta \leq N^{2} \delta,
> $$
>
> and hence (3) implies
>
> $$
> \left|\sqrt{\lambda_{j}}-\sqrt{\mu_{i}}\right|=\frac{\left|\mu_{i}-\lambda_{j}\right|}{\sqrt{\lambda_{j}}+\sqrt{\mu_{i}}} \leq \frac{N^{2}}{\sqrt{\Delta}} \cdot \delta \leq \frac{N^{2}}{\Delta} \cdot \delta .
> $$
>
> In addition, (3), (9) and the rank of $B$ being $r$ yield
>
> $$
> \mu_{i}>\Delta / 2 \text { for } i=1, \ldots, r \text { and } \mu_{i}=0 \text { for } i>r .
> $$
>
> If $\lambda_{q} \neq \lambda_{j}$, then $\left|\mu_{i}-\lambda_{q}\right|>\Delta / 2$ by (3) and (9). It follows from this observation, from (9) and (11) that writing $v_{i}=\left(t_{1}, \ldots, t_{N}\right)$, we have
>
> $$
> \left|t_{\alpha}\right| \leq \frac{2 N^{2}}{\Delta} \cdot \delta \quad \text { provided } \alpha \notin I_{j},
> $$
>
> and hence
>
> $$
> \left\|v_{i} \mid L_{j}^{\perp}\right\| \leq \frac{2 N^{2} \sqrt{N}}{\Delta} \cdot \delta .
> $$
>
> We conclude from (3) and (12) that
>
> $$
> \left\|v_{i} \mid L_{j}\right\| \geq 1-\frac{4 N^{5}}{\Delta^{2}} \cdot \delta^{2}>\frac{3}{4}
> $$
>
> We deduce from (13) that for any $i \in I$, there exists a unique $j(i) \in\{1, \ldots, k\}$ such that $\left\|v_{i} \mid L_{j(i)}\right\|>\frac{3}{4}$, and we define $\tilde{v}_{i}=v_{i} \mid L_{j(i)}$. In particular, if $j=j(i)=$ $j(l)$ for $i, j \in I$, then (3) and (12) imply that
>
> $$
> \begin{aligned}
> \left\|\tilde{v}_{i}\right\| & \geq 1-\frac{4 N^{5}}{\Delta^{2}} \cdot \delta^{2} \quad>1-\frac{\delta}{\Delta} \\
> \left|\left\langle\tilde{v}_{i}, \tilde{v}_{l}\right\rangle\right| & \leq \frac{4 N^{5}}{\Delta^{2}} \cdot \delta^{2}<\frac{\delta}{\Delta}
> \end{aligned} \quad \text { if } i \neq l .
> $$
>
> Using (3) and similar argument as in (7) shows that for any $L_{j}, j=1, \ldots, k$, the vectors of the form $\tilde{v}_{i}$ with $i \in I$ that are contained in $L_{j}$ are independent, therefore their number of is at most $\operatorname{dim} L_{j}$. We deduce from pigeon hole principe that possibly after renumbering $v_{1}, \ldots, v_{N}$, we may asume that $\tilde{v}_{i} \in L_{j}$ if and only if $i \in I_{j}$.
>
> We claim that there exist an orthonormal basis $w_{1}, \ldots, w_{r}$ of $L$ such that if $i \in I_{j}$, then $w_{i} \in L_{j}$ and
>
> $$
> \left\|w_{i}-v_{i}\right\| \leq \frac{7 N^{3}}{\Delta} \cdot \delta .
> $$
>
> For any $i \leq r$, we set $v_{i}^{\prime}=\tilde{v}_{i} /\left\|\tilde{v}_{i}\right\| \in L_{j} \cap S^{N-1}$, and hence (3) and (14) yield that if $i, l \in I_{j}, i \neq l$, then
>
> $$
> \left|\left\langle v_{i}^{\prime}, v_{l}^{\prime}\right\rangle\right| \leq\left(1-\frac{\delta}{\Delta}\right)^{-2} \frac{\delta}{\Delta}<\frac{2 \delta}{\Delta} .
> $$
>
> In addition, combining (12) and (14) implies
>
> $$
> \left\|v_{i}^{\prime}-v_{i}\right\| \leq \frac{3 N^{2.5}}{\Delta} \cdot \delta .
> $$
>
> On the other hand, for any $j \in\{1, \ldots, k\}$, we deduce from (3), (16) and Lemma 3.1 that there exist an orthornormal basis $\left\{w_{i}: i \in I_{j}\right\}$ of $L_{j}$ such that
>
> $$
> \left\|w_{i}-v_{i}^{\prime}\right\| \leq \frac{4 N}{\Delta} \cdot \delta \text { for } i \in I_{j},
> $$
>
> Combining (17) and (18) yields (15). Next we extend the basis $w_{1}, \ldots, w_{r}$ of $L$ in (15) into an orthonormal basis $w_{1}, \ldots, w_{N}$ of $\mathbb{R}^{N}$ such that
>
> $$
> \left\|w_{i}-v_{i}\right\| \leq \frac{28 N^{4}}{\Delta} \cdot \delta \text { for } i=1, \ldots, N .
> $$
>
> Having (15) at hand, we may assume that $r<N$. If $1 \leq i \leq r$ and $r<j \leq N$, then $\left\langle v_{j}, v_{i}\right\rangle=0$ and (15) yield that $\left|\left\langle w_{i}, v_{j}\right\rangle\right| \leq \frac{7 N^{3}}{\Delta} \cdot \delta$. Therefore if $r<j \leq N$, then
>
> $$
> \begin{aligned}
> \left\|v_{j} \mid L\right\| & \leq \frac{7 N^{4}}{\Delta} \cdot \delta \\
> \left\|v_{j} \mid L^{\perp}\right\| & \geq 1-\frac{7 N^{4}}{\Delta} \cdot \delta
> \end{aligned}
> $$
>
> From this point, we follow a similar path as in the case of (15). For $j=$ $r+1, \ldots, N$, we write $\tilde{v}_{j}=v_{j} \mid L^{\perp}$ and $v_{j}^{\prime}=\tilde{v}_{j} /\left\|\tilde{v}_{j}\right\| \in L^{\perp} \cap S^{N-1}$, and hence (20) yields that
>
> $$
> \left\|v_{j}-v_{j}^{\prime}\right\| \leq \frac{14 N^{4}}{\Delta} \cdot \delta,
> $$
>
> and if $r+1 \leq j<l \leq N$, then (3) and (20) imply that
>
> $$
> \begin{aligned}
> \left|\left\langle v_{i}^{\prime}, v_{l}^{\prime}\right\rangle\right| & \leq\left(1-\frac{7 N^{4}}{\Delta} \cdot \delta\right)^{-2}\left|\left\langle\tilde{v}_{i}, \tilde{v}_{l}\right\rangle\right|<2\left|\left\langle\tilde{v}_{i}, \tilde{v}_{l}\right\rangle\right|=2\left|\left\langle\left(v_{j} \mid L\right),\left(v_{l} \mid L\right)\right\rangle\right| \\
> & <2 \cdot \frac{7 N^{4}}{\Delta} \cdot \delta \cdot \frac{1}{2 N}<\frac{7 N^{3}}{\Delta} \cdot \delta .
> \end{aligned}
> $$
>
> In turn, we conclude from (3), (22) and Lemma 3.1 that there exist an orthornormal basis $w_{r+1}, \ldots, w_{N}$ of $L^{\perp}$ such that
>
> $$
> \left\|w_{j}-v_{j}^{\prime}\right\| \leq \frac{14 N^{4}}{\Delta} \cdot \delta \text { for } j=r+1, \ldots, N,
> $$
>
> Combining (15), (21) and (23) yields (19). We write $\widetilde{D}$ to denote the diagonal matrix whose first $r$ diagonal entries are $\mu_{1}, \ldots, \mu_{r}>0$ in this order, and the rest of the entries are 0 (compare (11)). For the $N \times N$ orthogonal transformation $F$ defined by $F w_{i}=v_{i}$ for $i=1, \ldots, N$, we have
>
> $$
> \widetilde{D}=F M A M^{-1} F^{-1} .
> $$
>
> Writing $\widetilde{E}=\sqrt{\widetilde{D}}-\sqrt{D}$, it follows from (10) that
>
> $$
> \|\widetilde{E}\| \leq \frac{N^{2}}{\Delta} \cdot \delta .
> $$
>
> In addition, (3) and (19) yield that
>
> $$
> \left\|F^{-1}-\mathrm{Id}\right\| \leq \frac{28 N^{5}}{\Delta} \cdot \delta \quad \text { and } \quad\|F-\mathrm{Id}\| \leq \frac{28 N^{5}}{\Delta} \cdot \delta<1 .
> $$
>
> For the positive semi-definite $P=M^{-1} F^{-1} \sqrt{\widetilde{D}} F M$ and $Q=M^{-1} \sqrt{D} M$ matrices, we have $A=P P$ and $B=Q Q$, and
>
> $$
> \begin{aligned}
> \|P-Q\| & =\left\|M^{-1} F^{-1} \sqrt{\widetilde{D}} F M-M^{-1} \sqrt{D} M\right\|=\left\|M^{-1}\left(F^{-1} \sqrt{\widetilde{D}} F-\sqrt{D}\right) M\right\| \\
> & \leq\left\|F^{-1} \sqrt{\widetilde{D}} F-\sqrt{D}\right\|=\left\|F^{-1}(\sqrt{D}+\widetilde{E}) F-\sqrt{D}\right\| \\
> & \leq\left\|\left(F^{-1}-\mathrm{Id}\right) \sqrt{D}(F-\mathrm{Id})+\left(F^{-1}-\mathrm{Id}\right) \sqrt{D}+\sqrt{D}(F-\mathrm{Id})\right\|+\left\|F^{-1} \widetilde{E} F\right\| \\
> & \leq \sqrt{\lambda_{r}}\left(\left\|F^{-1}-\mathrm{Id}\right\| \cdot\|F-\mathrm{Id}\|+\left\|F^{-1}-\mathrm{Id}\right\|+\|F-\mathrm{Id}\|\right)+\|\widetilde{E}\|
> \end{aligned}
> $$
>
> Combining (24) and (25) implies
>
> $$
> \|P-Q\| \leq \frac{85 N^{5} \max \{\sqrt{\|B\|}, 1\}}{\Delta} \cdot \delta,
> $$
>
> thus we may choose $K=\frac{85 N^{5} \max \{\sqrt{\|B\|}, 1\}}{\Delta}$. $\square$



Theorem 2 immediately follows from Theorems 5 and 6.

> [!proof]- Proof of Theorem 2
> We use notation from Theorem 5. The Gram matrix $A$ of any $(d, N, s+\varepsilon)$-code is $K \varepsilon^{1 / m}$-close to the Gram matrix $B$ of a Delsarte-tight $(d, N, s)$-code for sufficiently small $\varepsilon$. Then, by Theorem 6, $B$ and $A$ can be represented as $Q Q$ and $P P$, respectively, where $Q$ and $P$ are positive semidefinite symmetric matrices which are $\frac{85 N^{5} \max \{\sqrt{\|B\|}, 1\}}{\Delta} K \varepsilon^{1 / m}$-close, where $\Delta$ is the minimum of the minimal gap between two consecutive eigenvalues of $B$ and the minimal positive eigenvalue of $B$. The matrices $P$ and $Q$ define by their column vectors two $d$-dimensional spherical codes whose Gram matrices are $A$ and $B$, respectively. The corresponding columns $P^{i}$ and $Q^{i}, 1 \leq i \leq$ $N$, are unit $d$-dimensional vectors whose components differ by no more than $\frac{85 N^{5} \max \{\sqrt{\|B\|}, 1\}}{\Delta} K \varepsilon^{1 / m}$ so $\left\|P^{i}-Q^{i}\right\| \leq \sqrt{d} \cdot \frac{85 N^{5} \max \{\sqrt{\|B\|}, 1\}}{\Delta} K \varepsilon^{1 / m}$. Using $\angle\left(P^{i}, Q^{i}\right) \leq \frac{\pi}{2}\left\|P^{i}-Q^{i}\right\|$, we get that the sphecrical distance between $P^{i}$ and $Q^{i}$ is not greater than $C \varepsilon^{1 / m}$, where $C=\frac{\pi}{2} \sqrt{d} \cdot \frac{85 N^{5} \max \{\sqrt{\|B\|}, 1\}}{\Delta} K$. $\square$



## 4 Stability of the (8, 240, 1/2)-code

The set of minimal vectors of the $E_{8}$ lattice forms the Delsarte-tight (8, 240, 1/2)-code. The polynomial $f$ for this code is

$$
\begin{gathered}
f(t)=\frac{320}{3}(t+1)(t+1 / 2)^{2} t^{2}(t-1 / 2)= \\
=Q_{0}+\frac{16}{7} Q_{1}+\frac{200}{63} Q_{2}+\frac{832}{231} Q_{3}+\frac{1216}{429} Q_{4}+\frac{5120}{3003} Q_{5}+\frac{2560}{4641} Q_{6},
\end{gathered}
$$

where $f_{0}=1$ and $f(1)=240$.

It follows from the proof of Theorem 5 that for any $\varepsilon<5 \cdot 10^{-6}$ any $\left(8, N^{\prime}, 1 / 2+\varepsilon\right)$-code must have no more than 240 points. For the weak stability, slightly generalizing the outcome of Theorem 5, we get that for any $\varepsilon<\frac{1}{\left(6 \cdot 10^{7} \cdot 240!\cdot 2^{240}\right)^{2}}$ the combinatorial structure of a $(8,240,1 / 2+\varepsilon)$-code is the same as for the (8, 240, 1/2)-code and all dot products in a $(8,240,1 / 2+\varepsilon)$ -code differ by not more than $3 \cdot 10^{7} \sqrt{\varepsilon}$ from 0 or -1/2 or by not more than $3 \cdot 10^{7} \varepsilon$ from -1 or 1/2. From now on we consider only $(8,240,1 / 2+\varepsilon)$-codes as described above. In what follows, we will show that the linear programming approach and the combinatorial structure of the code force all dot products to be within $O(\varepsilon)$ of the dot products of the (8, 240, 1/2)-code.

For any two points $x, y$ in the (8,240,1/2)-code such that $\langle x, y\rangle=-1 / 2$, there is a point $z$ such that $\langle x, z\rangle=\langle y, z\rangle=1 / 2$. This is true because $x+y$ must belong to $E_{8}$ as well, has length 1 and forms the angles of $\pi / 3$ with both $x$ and $y$. From here we conclude that for any two points $x, y$ of a $(8,240,1 / 2+\varepsilon)$ -code such that $\langle x, y\rangle$ is close to -1/2 there exists a point $z$ with $\langle x, z\rangle$ and $\langle y, z\rangle$ not smaller than $1 / 2-3 \cdot 10^{7} \varepsilon$. From the triangle inequality for spherical distances, we get that $\langle x, y\rangle \geq-1 / 2-9 \cdot 10^{7} \varepsilon$.

Similarly to the proof of Theorem 1, for any $(d, N, s)$-code $X$, any $f=$ $f_{0} Q_{0}+f_{1} Q_{1}+\ldots+f_{k} Q_{k}$ with non-negative coefficients, and any $i \in[1, k]$,

$$
N f(1)+\sum_{\substack{x, y \in X \\ x \neq y}} f(\langle x, y\rangle) \geq N^{2} f_{0}+\sum_{x, y \in X} f_{i} Q_{i}(\langle x, y\rangle) \geq N^{2} f_{0} .
$$

For $N$ and $f$ satisfying the conditions of a Delsarte-tight code, $N f(1)=$ $N^{2} f_{0}$ so we get

$$
\sum_{\substack{x, y \in X \\ x \neq y}} f(\langle x, y\rangle) \geq \sum_{x, y \in X} f_{i} Q_{i}(\langle x, y\rangle) \geq 0 .
$$

As we know, $f(\langle x, y\rangle)$ for $x \neq y$ in our code is either non-positive or not greater than $\max _{t \in[1 / 2,1]}\left\{\frac{f(t)}{t-1 / 2}\right\} \varepsilon=480 \varepsilon$. Therefore, for each $i \in[1,6]$,

$$
0 \leq \sum_{x, y \in X} Q_{i}(\langle x, y\rangle) \leq \frac{1}{f_{i}}\left(240^{2}-240\right) \cdot 480 \varepsilon .
$$

We note that for the (8, 240, 1/2)-code all six sums are 0. We use the inequality $0 \leq \sum_{x, y \in X} Q_{2}(\langle x, y\rangle)$. For $d=8, Q_{2}(t)=\frac{8}{7} t^{2}-\frac{1}{7}$. If $\langle x, y\rangle$ is close to $1 / 2, Q_{2}(\langle x, y\rangle) \leq Q_{2}(1 / 2)+7 \cdot 10^{7} \varepsilon$. If $\langle x, y\rangle$ is close to 0 , $Q_{2}(\langle x, y\rangle) \leq Q_{2}(0)+2 \cdot 10^{15} \varepsilon$. If $\langle x, y\rangle$ is close to $-1, Q_{2}(\langle x, y\rangle) \leq Q_{2}(-1)$. If $\langle x, y\rangle$ is close to -1/2 and less than -1/2, $Q_{2}(\langle x, y\rangle) \leq Q_{2}(-1 / 2)+3 \cdot 10^{8} \varepsilon$. Overall, for all considered cases if $\langle x, y\rangle$ is close to $\alpha, Q_{2}(\langle x, y\rangle)-Q_{2}(\alpha) \leq$ $2 \cdot 10^{15} \varepsilon$. Since the sum for $Q_{2}$ is 0 on the (8,240,1/2)-code, the total sum of $Q_{2}(\langle x, y\rangle)-Q_{2}(\alpha)$ is non-negative too. The sum of non-negative terms from here is not greater than $\left(240^{2}-240\right) \cdot 2 \cdot 10^{15} \varepsilon<2 \cdot 10^{20} \varepsilon$. The only unobserved case so far is the one when $\langle x, y\rangle$ is close to -1/2 and not smaller than -1/2.

In this case, $Q_{2}(\langle x, y\rangle)-Q_{2}(-1 / 2)$ is non-positive and cannot be larger by its absolute value than the sum of all positive elements. Therefore,

$$
\begin{gathered}
Q_{2}(\langle x, y\rangle)-Q_{2}(-1 / 2) \geq-2 \cdot 10^{20} \varepsilon, \\
\langle x, y\rangle \leq-1 / 2+2 \cdot 10^{20} \varepsilon .
\end{gathered}
$$

In the (8, 240, 1/2)-code for any pair of points $x, y$ such that $\langle x, y\rangle=0$, there exist 12 more points $z$ such that $\langle x, z\rangle=\langle y, z\rangle=1 / 2$ (due to the association scheme structure this number is 12 for any such pair of $x$ and $y$ ). Note that all these points including $x$ and $y$ belong to the 6-dimensional sphere of radius $\frac{1}{\sqrt{2}}$ with the center at $\frac{x+y}{2} .14$ points on the same 6-dimensional sphere of radius $\frac{1}{\sqrt{2}}$ with the minimal distance equal to $1=\sqrt{2} \cdot \frac{1}{\sqrt{2}}$ must be located in the vertices of the 7-dimensional cross-polytope. All pairs of points with $\langle x, y\rangle=0$ are then partitioned into 7-tuples from the same 7-dimensional cross-polytope.

Consider two pairs of points $x, y$ and $z, t$ from the $(8,240,1 / 2+\varepsilon)$-code $X$ such that $\langle x, y\rangle$ and $\langle z, t\rangle$ are close to 0 and the other four dot products between pairs of these points are close to 1/2. We denote $\langle x, y\rangle$ by $\alpha$ and $\langle z, t\rangle$ by $\beta$. Assume also that $\langle x, z\rangle=1 / 2+\delta_{1},\langle x, t\rangle=1 / 2+\delta_{2},\langle y, z\rangle=1 / 2+\delta_{3}$, $\langle y, t\rangle=1 / 2+\delta_{4}$. All $\left|\delta_{i}\right|, 1 \leq i \leq 4$, are not greater than $3 \cdot 10^{7} \varepsilon$. The Gram matrix for these four points should be positive semi-definite so its determinant is non-negative:

$$
\begin{gathered}
0 \leq\left|\begin{array}{cccc}
1 & \alpha & \frac{1}{2}+\delta_{1} & \frac{1}{2}+\delta_{2} \\
\alpha & 1 & \frac{1}{2}+\delta_{3} & \frac{1}{2}+\delta_{4} \\
\frac{1}{2}+\delta_{1} & \frac{1}{2}+\delta_{3} & 1 & \beta \\
\frac{1}{2}+\delta_{2} & \frac{1}{2}+\delta_{4} & \beta & 1
\end{array}\right| \leq\left|\begin{array}{cccc}
1 & \alpha & \frac{1}{2} & \frac{1}{2} \\
\alpha & 1 & \frac{1}{2} & \frac{1}{2} \\
\frac{1}{2} & \frac{1}{2} & 1 & \beta \\
\frac{1}{2} & \frac{1}{2} & \beta & 1
\end{array}\right|+2 \cdot 10^{9} \varepsilon= \\
=(1-\alpha)(1-\beta)(\alpha \beta+\alpha+\beta)+2 \cdot 10^{9} \varepsilon .
\end{gathered}
$$

Hence we get that $\alpha \beta+\alpha+\beta \geq-3 \cdot 10^{9} \varepsilon$. Since $\alpha \beta \leq 9 \cdot 10^{14} \varepsilon, \alpha+\beta \geq-10^{15} \varepsilon$. For each 7-dimensional cross-polytope described above we can average these inequalities over all pairs and get that the sum of the seven dot products in it is at least $-35 \cdot 10^{14} \varepsilon$. On the other hand, if we set aside one pair of opposite vertices in a cross-polytope and average over six pairs , we will get that their sum is at least $-30 \cdot 10^{14} \varepsilon$. Overall, if we set aside one fixed pair of points $x_{0}, y_{0}$ such that $\left\langle x_{0}, y_{0}\right\rangle$ is close to 0 , then all other pairs of such points on average has a dot product at least $-5 \cdot 10^{14} \varepsilon$

Using inequality (28) for the Gram matrix (matrix for $Q_{1}$ ) we get that

$$
0 \leq \sum_{x, y \in X}\langle x, y\rangle \leq 2 \cdot 10^{7} \varepsilon .
$$

For all pairs $x, y$, where $\langle x, y\rangle$ is close to -1, -1/2, 1/2, $\langle x, y\rangle$ differs from all these numbers by no more than $2 \cdot 10^{20} \varepsilon$. If we fix one pair of points $x_{0}, y_{0}$ such that $\left\langle x_{0}, y_{0}\right\rangle$ is close to 0, then, using all lower bounds above, we get

$$
\begin{gathered}
\left\langle x_{0}, y_{0}\right\rangle-\left(240^{2}-240-1\right) \cdot 2 \cdot 10^{20} \varepsilon \leq 2 \cdot 10^{7} \varepsilon, \\
\left\langle x_{0}, y_{0}\right\rangle \leq 2 \cdot 10^{25} \varepsilon .
\end{gathered}
$$

Hence for all $x, y$ such that $\langle x, y\rangle$ is close to $0,\langle x, y\rangle \leq 2 \cdot 10^{25} \varepsilon$. We can use this to bound $\langle x, y\rangle$ from below as well, using the inequality $\alpha+\beta \geq-10^{15} \varepsilon$ : $\langle x, y\rangle \geq-10^{15} \varepsilon-2 \cdot 10^{25} \varepsilon \geq-3 \cdot 10^{25} \varepsilon$.

Combining all the bounds we obtained, the $(8,240,1 / 2+\varepsilon)$-code is $3 \cdot 10^{25} \varepsilon$ -close to the (8, 240, 1/2)-code. Coupling this with Theorem 6 we get Theorem 3. The proof follows the proof of Theorem 2 almost word-for-word. The constant $C_{8}$ we obtain satisfies

$$
C_{8} \geq \frac{\pi}{2} \sqrt{8} \cdot \frac{85 \cdot 240^{5} \max \{\sqrt{\|B\|}, 1\}}{\Delta} \cdot 3 \cdot 10^{25},
$$

where $B$ is the Gram matrix of the (8, 240, 1/2)-code and $\Delta$ is the minimum of the minimal gap between two consecutive eigenvalues of $B$ and the minimal positive eigenvalue of $B .\|B\|$ is not greater than 240 and $\Delta$ may be estimated by using the root separation bounds from \[13\]. Overall, we get that it is sufficient to take $C_{8}=10^{206}$.

## 5 Stability of the (24, 196560, 1/2)-code

The set of minimal vectors of the Leech lattice forms the Delsarte-tight (24, 196560, 1/2)-code with the polynomial

$$
\begin{aligned}
& f(t)=\frac{1490944}{15}(t+1)(t+1 / 2)^{2}(t+1 / 4)^{2} t^{2}(t-1 / 4)^{2}(t-1 / 2)= \\
& =Q_{0}+\frac{48}{23} Q_{1}+\frac{1144}{425} Q_{2}+\frac{12992}{3825} Q_{3}+\frac{73888}{22185} Q_{4}+\frac{2169856}{687735} Q_{5}+
\end{aligned}
$$

$$
+\frac{59062016}{25365285} Q_{6}+\frac{4472832}{2753575} Q_{7}+\frac{23855104}{28956015} Q_{8}+\frac{7340032}{20376455} Q_{9}+\frac{7340032}{80848515} Q_{10},
$$

so that $f_{0}=1$ and $f(1)=196560$. The structure of the proof will be generally similar to the one for the (8, 240, 1/2)-code. Firstly, we use the proof of Theorem 5 and see that for $\varepsilon<$ $10^{-11}$ any $\left(24, N^{\prime}, 1 / 2+\varepsilon\right)$-code with $N^{\prime} \geq 196560$ must have precisely 196560 points. The proof of Theorem 5 also implies that, when $\varepsilon<\frac{1}{\left(4 \cdot 10^{16} \cdot 196560!\cdot 4^{196560}\right)^{2}}$, the structure of this code is combinatorially the same as the one of the (24, 196560, 1/2)-code and all inner products close to $1 / 2$ and -1 must be within $2 \cdot 10^{16} \varepsilon$ from $1 / 2$ and -1 , respectively, all inner products close to $-1 / 4,-1 / 2,0,1 / 4$ must be within $2 \cdot 10^{16} \sqrt{\varepsilon}$ from $-1 / 4,-1 / 2,0,1 / 4$, respectively. From now on we consider only codes with these constraints on dot products. For the main part of the proof, we will use the linear programming approach and the combinatorics of the (24, 196560, 1/2)-code to show that all inner products of such $(24,196560,1 / 2+\varepsilon)$-codes are, in fact, within $O(\varepsilon)$ of their counterparts among minimal vectors of the Leech lattice.

Inequality (27) is true for any case of a Delsarte-tight code so we can find an analogue of inequality (28) in the 24-dimensional case. In a (24, 196560, 1/2)-code $X, f(\langle x, y\rangle)$ for $x, y \in X, x \neq y$, is either non-positive or not greater than $\max _{t \in[1 / 2,1]}\left\{\frac{f(t)}{t-1 / 2}\right\} \varepsilon=393120 \varepsilon$. Therefore, for each $i \in[1,10]$,

$$
0 \leq \sum_{x, y \in X} Q_{i}(\langle x, y\rangle) \leq \frac{1}{f_{i}}\left(196560^{2}-196560\right) \cdot 393120 \varepsilon<2 \cdot 10^{17} \varepsilon .
$$

Similarly to the 8-dimensional case, we note that these sums are identically 0 if $X$ is the unique (24, 196560, 1/2)-code.

We will split all pairs of points from $X^{2}$ into groups $A_{\alpha}, \alpha=-1,-1 / 2,-1 / 4$, $0,1 / 4,1 / 2,1$, such that $(x, y) \in A_{\alpha}$ if $\langle x, y\rangle$ is close to $\alpha$ (the corresponding pair of points in the (24, 196560, 1/2)-code has inner product $\alpha$ ). By $S_{\alpha}$ we denote $\sum_{(x, y) \in A_{\alpha}}(\langle x, y\rangle-\alpha)$. By using inequalities (30), we will show that all $S_{\alpha}$ are $O(\varepsilon)$.

This immediately holds for $S_{1}$ (since it is identically 0 ), $S_{1 / 2}, S_{-1}$ :

$$
-\left(196560^{2}-196560\right) \cdot 2 \cdot 10^{16} \varepsilon \leq S_{1 / 2} \leq\left(196560^{2}-196560\right) \varepsilon \text {, hence }\left|S_{1 / 2}\right| \leq 8 \cdot 10^{26} \varepsilon \text {; }
$$

$$
0 \leq S_{-1} \leq\left(196560^{2}-196560\right) \cdot 2 \cdot 10^{16} \varepsilon \text {, hence }\left|S_{-1}\right| \leq 8 \cdot 10^{26} \varepsilon \text {. }
$$

We use inequalities (30) for $i=1,2,3,4$ approximating $Q_{i}(\langle x, y\rangle)$ by $Q_{i}(\alpha)+$ $(\langle x, y\rangle-\alpha) Q_{i}^{\prime}(\alpha)$. We also change the left and right sides of the inequalities to $\pm 10^{45} \varepsilon$ in order to cover deficiencies caused by omitting higher order terms: $(\langle x, y\rangle-\alpha)^{2} \leq 4 \cdot 10^{32} \varepsilon$, all terms with degree at least 3 are much smaller because they are $O\left(\varepsilon^{3 / 2}\right)$ and $\varepsilon$ is extremely small.

$$
\begin{gathered}
-10^{45} \varepsilon \leq S_{-1}+S_{-1 / 2}+S_{-1 / 4}+S_{0}+S_{1 / 4}+S_{1 / 2} \leq 10^{45} \varepsilon ; \\
-10^{45} \varepsilon \leq-\frac{48}{23} S_{-1}-\frac{24}{23} S_{-1 / 2}-\frac{12}{23} S_{-1 / 4}+\frac{12}{23} S_{1 / 4}+\frac{24}{23} S_{1 / 2} \leq 10^{45} \varepsilon ; \\
-10^{45} \varepsilon \leq \frac{75}{23} S_{-1}+\frac{33}{46} S_{-1 / 2}+\frac{15}{184} S_{-1 / 4}-3 S_{0}+\frac{15}{184} S_{1 / 4}+\frac{33}{46} S_{1 / 2} \leq 10^{45} \varepsilon ;
\end{gathered}
$$

$$
-10^{45} \varepsilon \leq-\frac{104}{23} S_{-1}-\frac{208}{575} S_{-1 / 2}-\frac{13}{230} S_{-1 / 4}+\frac{13}{230} S_{1 / 4}+\frac{208}{575} S_{1 / 2} \leq 10^{45} \varepsilon .
$$

This system of inequalities must imply that all $S_{\alpha}$ are $O(\varepsilon)$ because the coefficients for $S_{-1 / 2}, S_{-1 / 4}, S_{0}, S_{1 / 4}$ form a non-singular matrix. More precisely, from the second and forth inequalities we can immediately get that $\left|S_{-1 / 2}\right| \leq 10^{46} \varepsilon$ and $\left|S_{1 / 4}-S_{-1 / 4}\right| \leq 2 \cdot 10^{46} \varepsilon$. From the first and the third inequality we then get that $\left|S_{1 / 4}+S_{-1 / 4}\right| \leq 2 \cdot 10^{46} \varepsilon$ too so both $\left|S_{1 / 4}\right|$ and $\left|S_{-1 / 4}\right|$ are not greater than $2 \cdot 10^{46} \varepsilon$. Using the bound for $\left|S_{1 / 4}+S_{-1 / 4}\right|$ we also find that $\left|S_{0}\right| \leq 4 \cdot 10^{46} \varepsilon$.

Now we will use the bound on $S_{0}$ to show that, for each pair of points $x, y \in X$ such that $\langle x, y\rangle$ is close to $0,\langle x, y\rangle$ is $O(\varepsilon)$. The proof is similar to the one for the 8-dimensional kissing configuration.

In the (24, 196560, 1/2)-code for any pair of points $x, y$ such that $\langle x, y\rangle=$ 0 , there exist 44 more points $z$ such that $\langle x, z\rangle=\langle y, z\rangle=1 / 2$ (due to the association scheme structure this number is 44 for any such pair of $x$ and $y$ ). All these points including $x$ and $y$ belong to the 22-dimensional sphere of radius $\frac{1}{\sqrt{2}}$ with the center at $\frac{x+y}{2}$. 46 points on the same 22-dimensional sphere of radius $\frac{1}{\sqrt{2}}$ with the minimal distance equal to 1 must be the vertices of the 23-dimensional cross-polytope. All pairs of points with $\langle x, y\rangle=0$ are then partitioned into 23-tuples from the same 23-dimensional cross-polytope.

For two pairs of points $x, y$ and $z, t$ from $X$ such that $\langle x, y\rangle$ and $\langle z, t\rangle$ are close to 0 and the other four dot products between these points are close to $1 / 2$, denote $\langle x, y\rangle$ by $\alpha$ and $\langle z, t\rangle$ by $\beta$. Assume also that $\langle x, z\rangle=1 / 2+\delta_{1}$, $\langle x, t\rangle=1 / 2+\delta_{2},\langle y, z\rangle=1 / 2+\delta_{3},\langle y, t\rangle=1 / 2+\delta_{4}$. All $\delta_{i}, 1 \leq i \leq 4$, are not greater than $2 \cdot 10^{16} \varepsilon$. The Gram matrix for these four points should be positive semi-definite so its determinant is non-negative:

$$
\begin{gathered}
0 \leq\left|\begin{array}{cccc}
1 & \alpha & \frac{1}{2}+\delta_{1} & \frac{1}{2}+\delta_{2} \\
\alpha & 1 & \frac{1}{2}+\delta_{3} & \frac{1}{2}+\delta_{4} \\
\frac{1}{2}+\delta_{1} & \frac{1}{2}+\delta_{3} & 1 & \beta \\
\frac{1}{2}+\delta_{2} & \frac{1}{2}+\delta_{4} & \beta & 1
\end{array}\right| \leq\left|\begin{array}{cccc}
1 & \alpha & \frac{1}{2} & \frac{1}{2} \\
\alpha & 1 & \frac{1}{2} & \frac{1}{2} \\
\frac{1}{2} & \frac{1}{2} & 1 & \beta \\
\frac{1}{2} & \frac{1}{2} & \beta & 1
\end{array}\right|+10^{18} \varepsilon= \\
=(1-\alpha)(1-\beta)(\alpha \beta+\alpha+\beta)+10^{18} \varepsilon .
\end{gathered}
$$

Hence we get that $\alpha \beta+\alpha+\beta \geq-10^{18} \varepsilon$. Since $\alpha \beta \leq 4 \cdot 10^{32} \varepsilon, \alpha+\beta \geq$ $-6 \cdot 10^{32} \varepsilon$. Averaging this inequality over all pairs from a 23-dimensional cross-polytope described above we get the the sum of dot products for pairs of opposite vertices in such a cross-polytope is at least $-23 \cdot 3 \cdot 10^{32} \varepsilon$. On the other hand, averaging over all pairs from a cross-polytope, except for a fixed pair $\left(x_{0}, y_{0}\right)$, the sum of dot products is at least $-22 \cdot 3 \cdot 10^{32} \varepsilon$. From these inequalities,

$$
S_{0} \geq\left\langle x_{0}, y_{0}\right\rangle-\left(196560^{2}-196560-1\right) \cdot 3 \cdot 10^{32} \varepsilon \geq\left\langle x_{0}, y_{0}\right\rangle-2 \cdot 10^{43} \varepsilon .
$$

Combining this with the bound on $S_{0}$, we find that $\left|\left\langle x_{0}, y_{0}\right\rangle\right| \leq 5 \cdot 10^{46} \varepsilon$. For the next step we will show that if $\left\langle x_{0}, y_{0}\right\rangle$ is close to -1 then $\left\langle x_{0}, y_{0}\right\rangle$ differs from -1 by $O\left(\varepsilon^{2}\right)$. In order to do this we use the following lemma.

**Lemma 5.1**. In a $d$-dimensional spherical code $\left\{x, z_{1}, z_{2}, \ldots, z_{d-1}\right\},\left|\left\langle x, z_{i}\right\rangle\right|<$ $\delta$ for all $i$ from 1 to $d-1$ and for a fixed $\delta>0$. If $z_{1}, z_{2}, \ldots, z_{d-1}$ are linearly independent, then, for one of the two unit vectors orthogonal to the span of $z_{1}, z_{2}, \ldots, z_{d-1}$, its spherical distance to $x$ is not greater than $\frac{\pi}{2} \sqrt{\frac{d-1}{\lambda_{1}(G)}} \delta$, where $\lambda_{1}(G)$ is the minimal eigenvalue of the Gram matrix $G$ of $z_{1}, z_{2}, \ldots, z_{d-1}$.

> [!proof]- Proof
> We denote one of the unit vectors orthogonal to the span of $z_{1}, z_{2}, \ldots, z_{d-1}$ by $z_{\perp}$ if $\left\langle x, z_{\perp}\right\rangle \geq 0$. We represent $x$ as $\alpha_{\perp} z_{\perp}+x_{z}$, where $x_{z}$ belongs to the span of $z_{1}, z_{2}, \ldots, z_{d-1}$. Then $\left|\left\langle x_{z}, z_{i}\right\rangle\right|<\delta$ for all $i$ from 1 to $d-1$. We denote $\left\langle x_{z}, z_{i}\right\rangle$ by $\Delta_{i}$ for all $i$ and the vector $\left(\Delta_{1}, \ldots, \Delta_{d-1}\right)$ by $\Delta$. If $\alpha=\left(\alpha_{1}, \ldots, \alpha_{d-1}\right)$ is the vector of coordinates of $x_{z}$ in the basis $z_{1}, z_{2}, \ldots, z_{d-1}$, then $\Delta=G \alpha$ and $\alpha=G^{-1} \Delta$. On the other hand,
>
> $$
> \left\|x_{z}\right\|^{2}=\alpha^{T} G \alpha \leq\|\alpha\| \cdot\|\Delta\|=\left\|G^{-1} \Delta\right\| \cdot\|\Delta\| \leq \frac{1}{\lambda_{1}(G)}\|\Delta\|^{2} \leq \frac{d-1}{\lambda_{1}(G)} \delta^{2} .
> $$
>
> Therefore, $\angle\left(z_{\perp}, x\right)=\arcsin \left\|x_{z}\right\| \leq \frac{\pi}{2}\left\|x_{z}\right\| \leq \frac{\pi}{2} \sqrt{\frac{d-1}{\lambda_{1}(G)}} \delta$. $\square$



We consider an arbitrary pair $x_{0}, y_{0}$ of points from $X$ such that $\left\langle x_{0}, y_{0}\right\rangle$ is close to -1. Among 93150 points $x$ from $X$ such that $\left\langle x_{0}, x\right\rangle$ is close to 0, we choose arbitrarily 23 points so that their counterparts in the (24, 196560, 1/2)-code form a basis. Since all dot products in this basis are ±1/2, ±1/4, 0, the Gram matrix of this basis has determinant not smaller than $\frac{1}{4^{23}}$. We can deduce that the Gram matrix of the corresponding basis in $X$ has determinant not smaller than $\frac{1}{4^{24}}$. Each eigenvalue of the Gram matrix is not greater than 13 (for instance, by the Gershgorin circle theorem). Hence the smallest one is at least $\frac{1}{4^{24} 13^{23}}$. Lemma 5.1 implies that the angle between $x_{0}$ and $y_{0}$ must be at least

$$
\pi-\pi \sqrt{\frac{23}{\lambda_{1}(G)}} \cdot 5 \cdot 10^{46} \varepsilon \geq \pi-\pi \sqrt{23 \cdot 4^{24} \cdot 13^{23}} \cdot 5 \cdot 10^{46} \varepsilon \geq \pi-10^{68} \varepsilon .
$$

For any points $x, y \in X$ such that $\langle x, y\rangle$ is close to -1/2, we consider a point $z \in X$ such that $\langle x, z\rangle$ is close to -1 and $\langle y, z\rangle$ is close to 1/2. Then, by the inequality on $\angle(x, z)$ proven above, $\langle x, y\rangle$ differs from $-\langle y, z\rangle$ by no more than $10^{68} \varepsilon$. Given that $\langle y, z\rangle$ is within $2 \cdot 10^{16} \varepsilon$ of $1 / 2$ we can conclude that $\langle x, y\rangle$ is within $2 \cdot 10^{68} \varepsilon$ of $-1 / 2$.

For the next step, consider a pair of points $x^{\prime}$ and $y^{\prime}$ of the (24, 196560, 1/2)-code such that $\left\langle x^{\prime}, y^{\prime}\right\rangle=1 / 4$. There are exactly 275 points $u^{\prime}$ of the (24, 196560, 1/2)-code such that $\left\langle x^{\prime}, u^{\prime}\right\rangle=\left\langle y^{\prime}, u^{\prime}\right\rangle=1 / 2$ (this number is the same for all such pairs $x^{\prime}, y^{\prime}$ due to the association scheme structure). It is not hard to see that, after the appropriate dilation, these 275 points form a (22,275,1/6)-code. This is a Delsarte-tight code in dimension 22 with exactly two inner products, $1 / 6$ and -1/4. It must possess the structure of a strongly regular graph (see \[7\]). Due to this structure, there is a unique (22, 275, 1/6)-code \[9\]. In what follows we will analyze the counterpart of this code in the $(24,196560,1 / 2+\varepsilon)$-code $X$.

Consider two points $x, y \in X$ such that $\langle x, y\rangle$ is close to $1 / 4$. We denote $\langle x, y\rangle$ by $1 / 4+\delta$, where $|\delta|$ is known to be not greater than $2 \cdot 10^{16} \sqrt{\varepsilon}$. With the slight abuse of notation, by $\pm t$, for any real $t$, we will mean an unknown real number between $-t$ and $t$. For instance, for each point $u \in X$ such that both $\langle x, u\rangle$ and $\langle y, u\rangle$ are close to 1/2, we can write $\langle x, u\rangle=1 / 2 \pm 2 \cdot 10^{16} \varepsilon$ and $\langle y, u\rangle=1 / 2 \pm 2 \cdot 10^{16} \varepsilon$. Any point $u$ of this kind may be uniquely represented as $\alpha x+\beta y+\gamma z$, where $z$ is a unit vector orthogonal both to $x$ and $y$ and $\alpha, \beta, \gamma$ are real with $\gamma>0$. Straightforward calculations show that both $\alpha$ and $\beta$ must be $2 / 5 \pm 3 \cdot 10^{16} \varepsilon$. Since $\|u\|=1$, we get

$$
\begin{gathered}
\alpha^{2}+2 \alpha \beta\left(\frac{1}{4}+\delta\right)+\beta^{2}+\gamma^{2}=1, \\
\frac{2}{5}+\frac{8}{25} \delta+\gamma^{2} \pm 7 \cdot 10^{16} \varepsilon=1, \\
\gamma=\sqrt{\frac{3}{5}}-\frac{4 \sqrt{15}}{75} \delta \pm 2 \cdot 10^{31} \varepsilon .
\end{gathered}
$$

Now we consider two points $u_{1}, u_{2} \in X$ satisfying the conditions above. Hence for their representations $u_{1}=\alpha_{1} x+\beta_{1} y+\gamma_{1} z_{1}$ and $u_{2}=\alpha_{2} x+\beta_{2} y+\gamma_{2} z_{2}$, $\alpha_{1}=2 / 5 \pm 3 \cdot 10^{16} \varepsilon, \beta_{1}=2 / 5 \pm 3 \cdot 10^{16} \varepsilon, \gamma_{1}=\sqrt{\frac{3}{5}}-\frac{4 \sqrt{15}}{75} \delta \pm 2 \cdot 10^{31} \varepsilon$, $\alpha_{2}=2 / 5 \pm 3 \cdot 10^{16} \varepsilon, \beta_{2}=2 / 5 \pm 3 \cdot 10^{16} \varepsilon, \gamma_{2}=\sqrt{\frac{3}{5}}-\frac{4 \sqrt{15}}{75} \delta \pm 2 \cdot 10^{31} \varepsilon$. Then we can estimate $\left\langle u_{1}, u_{2}\right\rangle$ :

$$
\begin{aligned}
\left\langle u_{1}, u_{2}\right\rangle= & \alpha_{1} \alpha_{2}+\left(\alpha_{1} \beta_{2}+\beta_{1} \alpha_{2}\right)\left(\frac{1}{4}+\delta\right)+\beta_{1} \beta_{2}+\gamma_{1} \gamma_{2}\left\langle z_{1}, z_{2}\right\rangle= \\
& =\frac{2}{5}+\frac{8}{25} \delta+\left(\frac{3}{5}-\frac{8}{25} \delta\right)\left\langle z_{1}, z_{2}\right\rangle \pm 6 \cdot 10^{32} \varepsilon .
\end{aligned}
$$

We know that $\left\langle u_{1}, u_{2}\right\rangle$ is not greater than $1 / 2+\varepsilon$. Therefore,

$$
\left(\frac{3}{5}-\frac{8}{25} \delta\right)\left\langle z_{1}, z_{2}\right\rangle \leq \frac{1}{10}-\frac{8}{25} \delta+7 \cdot 10^{32} \varepsilon .
$$

This inequality must hold for all pairs from 275 points $z$ from the unit sphere in $\mathbb{R}^{22}$. From the tightness of the $(22,275,1 / 6)$-code, this may happen only if for some of these pairs $\left\langle z_{1}, z_{2}\right\rangle \geq \frac{1}{6}$. We conclude that

$$
\left(\frac{3}{5}-\frac{8}{25} \delta\right) \frac{1}{6} \leq \frac{1}{10}-\frac{8}{25} \delta+7 \cdot 10^{32} \varepsilon .
$$

Subsequently, $\delta \leq 3 \cdot 10^{33} \varepsilon$. Hence we proved that for any two points $x, y \in X$ such that $\langle x, y\rangle$ is close to $1 / 4,\langle x, y\rangle \leq 1 / 4+3 \cdot 10^{33} \varepsilon$. There are no more than $196560^{2}-196560$ pairs like this so, using that $\left|S_{1 / 4}\right| \leq 2 \cdot 10^{46} \varepsilon$, we also get

$$
\begin{gathered}
\langle x, y\rangle \geq 1 / 4+S_{1 / 4}-\left(196560^{2}-196560\right) \cdot 3 \cdot 10^{33} \varepsilon \geq \\
\geq 1 / 4-2 \cdot 10^{46} \varepsilon-\left(196560^{2}-196560\right) \cdot 3 \cdot 10^{33} \varepsilon \geq 1 / 4-3 \cdot 10^{46} \varepsilon .
\end{gathered}
$$

This means that if $\langle x, y\rangle$ is close to 1/4, $\langle x, y\rangle$ differs from 1/4 by no more than $3 \cdot 10^{46} \varepsilon$.

For any points $x, y \in X$ such that $\langle x, y\rangle$ is close to -1/4, we consider a point $z \in X$ such that $\langle x, z\rangle$ is close to -1 and $\langle y, z\rangle$ is close to 1/4. Then, by the inequality on $\angle(x, z)$ we proved, $\langle x, y\rangle$ differs from $-\langle y, z\rangle$ by no more than $10^{68} \varepsilon$. Given that $\langle y, z\rangle$ is within $3 \cdot 10^{46} \varepsilon$ of $1 / 4$ we can conclude that $\langle x, y\rangle$ is within $2 \cdot 10^{68} \varepsilon$ of -1/4.

Combining all the results from this section, we have shown that any (24, 196560, 1/2+ $\varepsilon)$-code $X$ and the unique $(24,196560,1 / 2)$-code are $2 \cdot 10^{68} \varepsilon$-close. Together with Theorem 6 this gives the proof of Theorem 4. The proof is very similar to the proofs of Theorem 2 and Theorem 3. The constant $C_{24}$ should satisfy

$$
C_{24} \geq \frac{\pi}{2} \sqrt{24} \cdot \frac{85 \cdot 196560^{5} \max \{\sqrt{\|B\|}, 1\}}{\Delta} \cdot 2 \cdot 10^{68},
$$

where $B$ is the Gram matrix of the (24, 196560, 1/2)-code and $\Delta$ is the minimum of the minimal gap between two consecutive eigenvalues of $B$ and the minimal positive eigenvalue of $B$. $\|B\|$ is not greater than 196560 and $\Delta$ may be estimated by using the root separation bounds from \[13\]. Overall, it is sufficient to take $C_{24}=10^{3120}$.

## References

- [1] I. Balla, F. Draxler, P. Keevash and B. Sudakov: Equiangular lines and spherical codes in Euclidean space. Inventiones 211 (2018), 179-212.

- [2] E. Bannai and E. Bannai: A survey on spherical designs and algebraic combinatorics on spheres. European J. Combin., 30(6):1392-1425, 2009.

- [3] E. Bannai, N.J.A. Sloane: Uniquenes of certain spherical codes. Can. J. Math., 33 (1981), 437-449.

- [4] K. Böröczky, K.J. Böröczky, A. Glazyrin, Á. Kovács: Stability of the simplex bound for packings by equal spherical caps determined by simplicial regular polytopes. Bezdek-Schulte Volume, accepted.

- [5] H. Cohn and A. Kumar: Universally optimal distribution of points on spheres. J. Amer. Math. Soc., 20(1):99-148, 2007.

<!-- -->

- [6] J.H. Conway, N.J.A. Sloane: Sphere packings, Lattices and Groups. Springer-Verlag, Berlin, New York 1998.

- [7] P. Delsarte, J. M. Goethals, J. J. Seidel: Spherical codes and designs, Geometriae Dedicata 6 (1977), 363-388.

- [8] T. Ericson, V. Zinoviev: Codes on Euclidean spheres. North-Holland, 2001.

- [9] J.-M. Goethals, J. J. Seidel: The regular two-graph on 276 vertices. Discr. Math. 12 (1975) 143-158.

- [10] P. Keevash and E. Long: Stability for vertex isoperimetry in the cube. J. Combin. Theory Ser. B. 145 (2020), 113-114.

- [11] V. I. Levenshtein: Boundaries for packings in $n$-dimensional Euclidean space. Dokl. Akad. Nauk SSSR, 245(6):1299-1303, 1979.

- [12] A. M. Odlyzko and N. J. A. Sloane: New bounds on the number of unit spheres that can touch a unit sphere in $n$ dimensions. J. Combin. Theory Ser. A, 26(2):210-214, 1979.

- [13] S.M. Rump: Polynomial minimum root separation. Mathematics of Computation, 145(33), 327-336, 1979.

- [14] I. J. Schoenberg: Positive definite functions on spheres. Duke Math. J., 9:96-108, 1942.

- [15] J. H. M. Wedderburn: Lectures on matrices. American Mathematical Soc., Vol. 17, 1934.
