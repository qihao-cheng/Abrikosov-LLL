---
title: "The next-order term for optimal Riesz and logarithmic energy asymptotics on the sphere"
author: ["J. Brauchart", "D. Hardin", "E. Saff"]
---

J. Brauchart · D. Hardin · E. Saff

[原版 PDF](source.pdf) · [全部论文](../../../library.md)

> [!abstract] Abstract
> We survey known results and present estimates and conjectures for the next-order term in the asymptotics of the optimal logarithmic energy and Riesz $s$-energy of $N$ points on the unit sphere in $\mathbb{R}^{d+1}, d \geq 1$. The conjectures are based on analytic continuation assumptions (with respect to $s$ ) for the coefficients in the asymptotic expansion (as $N \rightarrow \infty$ ) of the optimal $s$-energy.

## 1. Introduction

Let $\mathbb{S}^{d}$ denote the unit sphere in the Euclidean space $\mathbb{R}^{d+1}, d \geq 1$. The discrete logarithmic energy problem on $\mathbb{S}^{d}$ is concerned with investigating the properties of $N$-point systems $\mathbf{x}_{1}^{*}, \ldots, \mathbf{x}_{N}^{*}$ on $\mathbb{S}^{d}$ maximizing the product of all mutual pairwise Euclidean distances

$$
M\left(\mathbf{x}_{1}, \ldots, \mathbf{x}_{N}\right):=\prod_{j \neq k}\left|\mathbf{x}_{j}-\mathbf{x}_{k}\right|=\prod_{1 \leq j<k \leq N}\left|\mathbf{x}_{j}-\mathbf{x}_{k}\right|^{2},
$$

or equivalently, minimizing

$$
\mathrm{E}_{\log }\left(\mathbf{x}_{1}, \ldots, \mathbf{x}_{N}\right):=-\log M\left(\mathbf{x}_{1}, \ldots, \mathbf{x}_{N}\right)=\sum_{j \neq k} \log \frac{1}{\left|\mathbf{x}_{j}-\mathbf{x}_{k}\right|}=2 \sum_{1 \leq j<k \leq N} \log \frac{1}{\left|\mathbf{x}_{j}-\mathbf{x}_{k}\right|}
$$

over all $N$-point configurations $\left(\mathbf{x}_{1}, \ldots, \mathbf{x}_{N}\right)$ on $\mathbb{S}^{d}$. One goal of this article is to investigate the asymptotic expansion as $N$ goes to infinity of the minimum ( $N$-point) logarithmic energy of $\mathbb{S}^{d}$

$$
\mathcal{E}_{\log }\left(\mathbb{S}^{d} ; N\right):=\min \left\{\mathrm{E}_{\log }\left(\mathbf{x}_{1}, \ldots, \mathbf{x}_{N}\right) \mid \mathbf{x}_{1}, \ldots, \mathbf{x}_{N} \in \mathbb{S}^{d}\right\}=\mathrm{E}_{\log }\left(\mathbf{x}_{1}^{*}, \ldots, \mathbf{x}_{N}^{*}\right), \quad N \geq 2 .
$$

We remark that in his list of "Mathematical problems for the next century" Smale \[42, 43\] posed as Problem \#7 the challenge to design a fast (polynomial time) algorithm for

> [!note]- Source note
> Date: November 6, 2018. 2000 Mathematics Subject Classification. Primary 52A40; Secondary 31C20, 41A60. Key words and phrases. Dirichlet function, Logarithmic Energy, Riemann Zeta function, Riesz energy. \*Recipient of an APART-fellowship of the Austrian Academy of Sciences. Research conducted at the Center for Constructive Approximation at Vanderbilt University and the School of Mathematics and Statistics at the University of New South Wales. †The research of this author was supported, in part, by the U. S. National Science Foundation under grants DMS-0808093 and DMS-1109266.

generating "nearly" optimal logarithmic energy points on the unit sphere in $\mathbb{R}^{3}$ that satisfy

$$
\mathrm{E}_{\log }\left(\mathbf{x}_{1}, \ldots, \mathbf{x}_{N}\right)-\mathcal{E}_{\log }\left(\mathbb{S}^{2} ; N\right) \leq c \log N \quad \text { for some universal constant } c .
$$

This problem emerged from computational complexity theory (cf. Shub and Smale \[41\]). The right-hand side of (1) is referred to as the discrete logarithmic energy of the normalized counting measure $\mu\left[\mathbf{x}_{1}, \ldots, \mathbf{x}_{N}\right]$, which places the charge $1 / N$ at each point $\mathbf{x}_{1}, \ldots, \mathbf{x}_{N}$. By the continuous logarithmic energy of a (Borel) probability measure $\mu$ supported on $\mathbb{S}^{d}$ we mean

$$
\mathcal{I}_{\log }[\mu]:=\iint \log \frac{1}{|\mathbf{x}-\mathbf{y}|} \mathrm{d} \mu(\mathbf{x}) \mathrm{d} \mu(\mathbf{y}) .
$$

Note that $\mathcal{I}_{\log }[\mu]=+\infty$ for any discrete measure $\mu$. Classical potential theory yields that $\mathcal{I}_{\text {log }}[\mu]$ is uniquely minimized by the normalized surface area measure $\sigma_{d}, \int_{\mathbb{S}_{d}} \mathrm{~d} \sigma_{d}=1$, over the class $\mathcal{M}\left(\mathbb{S}^{d}\right)$ of all (Borel) probability measures $\mu$ supported on $\mathbb{S}^{d}$; that is,

$$
V_{\log }\left(\mathbb{S}^{d}\right):=\inf \left\{\mathcal{I}_{\log }[\mu] \mid \mu \in \mathcal{M}\left(\mathbb{S}^{d}\right)\right\}=\mathcal{I}_{\log }\left[\sigma_{d}\right]=\log \frac{1}{2}+\frac{1}{2}[\psi(d)-\psi(d / 2)],
$$

where $\psi(z):=\Gamma^{\prime}(z) / \Gamma(z)$ is the digamma function. The last expression in (3) follows, for example, from \[14, Eq. (2.26)\].

It is known that the minimum $N$-point logarithmic energy of $\mathbb{S}^{d}$ satisfies

$$
V_{\log }\left(\mathbb{S}^{d}\right)-\frac{1}{2} \frac{\log N}{N}+\frac{c_{1}}{N} \leq \frac{\mathcal{E}_{\log }\left(\mathbb{S}^{d} ; N\right)}{N^{2}} \leq V_{\log }\left(\mathbb{S}^{d}\right)-\frac{1}{d} \frac{\log N}{N}+\frac{c_{2}}{N}
$$

for some constants $c_{1}, c_{2}$ depending on $d$ only. The lower bound follows from \[49\]. The upper bound follows from an averaging argument as in the proof of Theorem 1 in \[27\], which is based on equal area partitions \[30\]. These bounds give the correct form of the second-order term in the asymptotics of the minimum $N$-point logarithmic energy of $\mathbb{S}^{2}$. It should be mentioned that \[38\] also cites \[29, p. 150\] as a reference to a more general method to obtain lower bounds for minimum logarithmic energy valid over more general Riemann surfaces, which in the case of the 2-sphere also gives the lower bound in (4) (cf. \[38, Sec. 3\]). In a recent paper the first author improved the lower bound for higher-dimensional spheres. In \[14, Lemma 1.1\] it was shown that

$$
\frac{\mathcal{E}_{\log }\left(\mathbb{S}^{d} ; N\right)}{N^{2}} \geq V_{\log }\left(\mathbb{S}^{d}\right)-\frac{1}{d} \frac{\log N}{N}-\frac{C_{d}^{\prime}}{N}+\mathcal{O}_{\varepsilon}\left(N^{-1-2 \varepsilon / d}\right), \quad N \rightarrow \infty,
$$

where the positive constant $C_{d}^{\prime}$ does not depend on $N$ and is given by

$$
C_{d}^{\prime}:=V_{\log }\left(\mathbb{S}^{d}\right)+\frac{1}{d} \frac{\Gamma(d) \Gamma(1+\lfloor d / 2\rfloor-d / 2)}{2^{d} \Gamma(d / 2) \Gamma(1+\lfloor d / 2\rfloor)}+\frac{1}{2} \sum_{r=1}^{\lfloor d / 2\rfloor} \frac{1}{r}>0 ;
$$

the number $\varepsilon$ satisfies $0<\varepsilon<1$ ( $d$ even) or $0<\varepsilon<1 / 2$ ( $d$ odd). Combining the upper bound in (4) and the lower bound in (5) we obtain the following asymptotic expansion of the minimum $N$-point logarithmic energy of $\mathbb{S}^{d}$ :

$$
\mathcal{E}_{\log }\left(\mathbb{S}^{d} ; N\right)=V_{\log }\left(\mathbb{S}^{d}\right) N^{2}-\frac{1}{d} N \log N+\mathcal{O}(N), \quad N \rightarrow \infty .
$$

We remark that the minimum $N$-point logarithmic energy of the unit circle $\mathbb{S}$ is attained at the $N$-th roots of unity and (cf., for example, \[15\])

$$
\mathcal{E}_{\log }(\mathbb{S} ; N)=-N \log N, \quad N \geq 2 .
$$

(In this case $V_{\log }(\mathbb{S})=0$.) In view of (6) it is tempting to ask if the following limit exists:

$$
\lim _{N \rightarrow \infty} \frac{1}{N}\left[\mathcal{E}_{\log }\left(\mathbb{S}^{d} ; N\right)-V_{\log }\left(\mathbb{S}^{d}\right) N^{2}+\frac{1}{d} N \log N\right]=?
$$

In particular, it is plausible and consistent with the lower bound (5) that this limit is negative for all $d \geq 2$ if it exists. Indeed, in \[38, 39\] it is shown (also see below) that on the unit sphere in $\mathbb{R}^{3}$ (that is, $d=2$ ) the square-bracketed expression in (7) can be bounded by negative quantities from below and above.

In formulating our Conjecture 4 for $\mathcal{E}_{\text {log }}\left(\mathbb{S}^{2} ; N\right)$ (see Section 4), we will make heavy use of the observation that the discrete logarithmic energy is the limiting case (as $s \rightarrow 0$ ) of the Riesz s-energy

$$
\mathrm{E}_{s}\left(\mathbf{x}_{1}, \ldots, \mathbf{x}_{N}\right):=\sum_{j \neq k} \frac{1}{\left|\mathbf{x}_{j}-\mathbf{x}_{k}\right|^{s}}=2 \sum_{1 \leq j<k \leq N} \frac{1}{\left|\mathbf{x}_{j}-\mathbf{x}_{k}\right|^{s}},
$$

by means of $\left(1 /|\cdot|^{s}-1\right) / s \rightarrow \log (1 /|\cdot|)$ as $s \rightarrow 0$. For $N \geq 2$, we shall also consider the optimal $N$-point Riesz $s$-energy of a compact set $A \subset \mathbb{R}^{d+1}$ defined by

$$
\mathcal{E}_{s}(A ; N):= \begin{cases}\min \left\{\mathrm{E}_{s}\left(\mathbf{x}_{1}, \ldots, \mathbf{x}_{N}\right) \mid \mathbf{x}_{1}, \ldots, \mathbf{x}_{N} \in A\right\} & \text { for } s \geq 0 \text { or } s=\log , \\ \max \left\{\mathrm{E}_{s}\left(\mathbf{x}_{1}, \ldots, \mathbf{x}_{N}\right) \mid \mathbf{x}_{1}, \ldots, \mathbf{x}_{N} \in A\right\} & \text { for } s<0,\end{cases}
$$

where we note that $\mathcal{E}_{0}(A ; N)=N^{2}-N$, which is attained by any $N$-point configuration on $A$. Furthermore, it is known (cf. \[12\]) that

$$
\left.\frac{\mathrm{d}}{\mathrm{~d} s} \mathcal{E}_{s}(A, N)\right|_{s=0^{+}}=\mathcal{E}_{\log }(A, N) \quad(N \geq 2) .
$$

As in the logarithmic case, the optimal continuous $s$-energy of $\mathbb{S}^{d}$ for $-2<s<d$ is given by

$$
V_{s}\left(\mathbb{S}^{d}\right):=\iint \frac{1}{|\mathbf{x}-\mathbf{y}|^{s}} \mathrm{~d} \sigma_{d}(\mathbf{x}) \mathrm{d} \sigma_{d}(\mathbf{y})=2^{d-s-1} \frac{\Gamma((d+1) / 2) \Gamma((d-s) / 2)}{\sqrt{\pi} \Gamma(d-s / 2)},
$$

and the $s$-capacity of $\mathbb{S}^{d}$ is given by $\operatorname{cap}_{s}\left(\mathbb{S}^{d}\right):=1 / V_{s}\left(\mathbb{S}^{d}\right)$. In Sections 3 and 4 we will discuss estimates and asymptotics for the optimal $N$-point $s$-energy on $\mathbb{S}^{d}$.

## 2. The logarithmic energy on the unit sphere in $\mathbb{R}^{3}$

Let $\Delta_{\log }(N) N$ be the remainder term in

$$
\mathcal{E}_{\log }\left(\mathbb{S}^{2} ; N\right)=V_{\log }\left(\mathbb{S}^{2}\right) N^{2}-\frac{1}{2} N \log N+\Delta_{\log }(N) N .
$$

Rakhmanov, Saff and Zhou \[38, 39\] proved the following estimates\*

$$
\begin{aligned}
\liminf _{N \rightarrow \infty} \Delta_{\log }(N) & \geq-\frac{1}{2} \log \left[\frac{\pi}{2}\left(1-e^{-a}\right)^{b}\right]=-0.22553754 \ldots, \\
\limsup _{N \rightarrow \infty} \Delta_{\log }(N) & \leq-\frac{1}{2} \log \frac{\pi \sqrt{3}}{2}+\frac{\pi}{4 \sqrt{3}}=-0.0469945 \ldots,
\end{aligned}
$$

where

$$
a:=\frac{2 \sqrt{2 \pi}}{\sqrt{27}}(\sqrt{2 \pi+\sqrt{27}}+\sqrt{2 \pi}), \quad b:=\frac{\sqrt{2 \pi+\sqrt{27}}-\sqrt{2 \pi}}{\sqrt{2 \pi+\sqrt{27}}+\sqrt{2 \pi}},
$$

and they stated the following conjecture:

Conjecture 1 (\[38\]). There exist constants $C_{\log , 2}$ and $D_{\log , 2}$, independent of $N$, such that

$$
\mathcal{E}_{\log }\left(\mathbb{S}^{2} ; N\right)=\left(\frac{1}{2}-\log 2\right) N^{2}-\frac{1}{2} N \log N+C_{\log , 2} N+D_{\log , 2} \log N+\mathcal{O}(1) \quad \text { as } N \rightarrow \infty .
$$

The authors of \[38\] supported their conjecture by fitting the conjectured formula to the data obtained by high-precision computer experiments to find extremal configurations $(N \leq 200)$ and their logarithmic energy by minimizing the absolute $\ell_{1}$-deviation. This leads to the following approximation ${ }^{\dagger}$

$$
\mathcal{E}_{\log }\left(\mathbb{S}^{2} ; N\right) \approx\left(\frac{1}{2}-\log 2\right) N^{2}-\frac{1}{2} N \log N-0.052844 N+0.27644 .
$$

(In \[38\] it is remarked that the logarithmic term was ignored in the fitting algorithm because it did not appear to be significant.)

So far no conjecture for the precise value of $C_{\text {log }, 2}$ in (13) has been given. Conjecture 4 in Section 4 fills this gap. Our approach for arriving at this conjecture is as follows: Since the logarithmic energy of an $N$-point configuration $X_{N}$ can be obtained by taking the derivative with respect to $s$ of the Riesz $s$-energy of $X_{N}$ and letting $s$ go to zero, we shall differentiate the asymptotic expansion of the minimal $N$-point Riesz s-energy of $\mathbb{S}^{2}$ (see (8)) and then let $s$ go to zero from the right to derive plausible asymptotic formulas for the $N$-point logarithmic energy of $\mathbb{S}^{2}$. In this derivation there is an implicit interchange of differentiation and minimization which is formally justified by (9).

In order to illustrate this approach, we begin with the simplest case, which is the unit circle $\mathbb{S}$. Recently, we obtained in \[15\] the complete asymptotic expansion of the Riesz $s$-energy $\mathcal{L}_{s}(N)$ of $N$-th roots of unity, which are the only (up to rotation) optimal energy points on the unit circle if $s>-2, s \neq 0$, as well as for the logarithmic case. In fact, the

> [!note]- Source note
> \*We remark that there is a typographical error in the sign of the second ratio in the upper bound in \[38, Eq. (3.10)\]. ${ }^{\dagger}$ Note that the logarithmic energy in \[38, 39\] is precisely half of ours.

expansion is valid for $s \in \mathbb{C}$ with $s$ not zero or an odd positive integer:

$$
\begin{aligned}
\mathcal{L}_{s}(N)= & V_{s}(\mathbb{S}) N^{2}+\frac{2 \zeta(s)}{(2 \pi)^{s}} N^{1+s}+\frac{2}{(2 \pi)^{s}} \sum_{n=1}^{p} \alpha_{n}(s) \zeta(s-2 n) N^{1+s-2 n} \\
& +\mathcal{O}_{s, p}\left(N^{-1+\operatorname{Re} s-2 p}\right) \quad \text { as } N \rightarrow \infty(p=1,2,3, \ldots)
\end{aligned}
$$

where $\zeta(s)$ is the classical Riemann zeta function. The coefficients $\alpha_{n}(s), n \geq 0$, satisfy the generating function relation

$$
\left(\frac{\sin \pi z}{\pi z}\right)^{-s}=\sum_{n=0}^{\infty} \alpha_{n}(s) z^{2 n}, \quad|z|<1, s \in \mathbb{C}, \quad \alpha_{n}(s)=\frac{(-1)^{n} B_{2 n}^{(s)}(s / 2)}{(2 n)!}(2 \pi)^{2 n} .
$$

Here, $B_{n}^{(\alpha)}(x)$ denotes the so-called generalized Bernoulli polynomial of degree $n$. In particular, one has the following recurrence relation for $n \geq 1$ (cf. Luke \[31, p. 34f\])

$$
B_{2 n}^{(2 \rho)}(\rho)=-2 \rho \sum_{m=0}^{n-1}\binom{2 n-1}{2 m+1} \frac{B_{2 m+2}}{2 m+2} B_{2 n-2-2 m}^{(2 \rho)}(\rho), \quad B_{0}^{(2 \rho)}(\rho)=1,
$$

where $B_{0}=1, B_{1}=-1 / 2, B_{2}=1 / 6, B_{3}=0, \ldots$ are the Bernoulli numbers. The constant $V_{s}(\mathbb{S})$ is the Riesz $s$-energy of the unit circle if $-2<s<1, s \neq 0$, and its analytic continuation to $\mathbb{C} \backslash\{1,3,5,7, \ldots\}$ otherwise:

$$
V_{s}(\mathbb{S}):=\frac{2^{-s} \Gamma((1-s) / 2)}{\sqrt{\pi} \Gamma(1-s / 2)}, \quad s \in \mathbb{C}, s \neq 1,3,5, \ldots, \quad V_{0}:=1 .
$$

Using properties of the digamma function and the Riemann zeta function, we obtain

$$
\begin{aligned}
\left.\frac{\mathrm{d} V_{s}(\mathbb{S})}{\mathrm{d} s}\right|_{s \rightarrow 0} & =\left.\left\{V_{s}(\mathbb{S})\left[\frac{1}{2}(\psi(1-s / 2)-\psi((1-s) / 2))-\log 2\right]\right\}\right|_{s \rightarrow 0}=0, \\
\left.\frac{\mathrm{~d}}{\mathrm{~d} s}\left\{\frac{2 \zeta(s)}{(2 \pi)^{s}} N^{1+s}\right\}\right|_{s \rightarrow 0} & =\left.\left\{\frac{2 \zeta(s)}{(2 \pi)^{s}} N^{1+s}\left[\log N+\frac{\zeta^{\prime}(s)}{\zeta(s)}-\log (2 \pi)\right]\right\}\right|_{s \rightarrow 0}=-N \log N .
\end{aligned}
$$

Moreover, using that the Riemann zeta function vanishes at negative even integers and $B_{2 k}^{(0)}(0)=0$ for $k \geq 1$ (cf. (15)), we obtain

$$
\left.\frac{\mathrm{d}}{\mathrm{~d} s}\left\{\frac{2 \alpha_{n}(s)}{(2 \pi)^{s}} N^{1+s-2 n} \zeta(s-2 n)\right\}\right|_{s \rightarrow 0}=0 \quad \text { for } n=1,2,3, \ldots .
$$

Thus, putting everything together, we arrive at

$$
\mathcal{E}_{\log }(\mathbb{S} ; N)=\left.\frac{\mathrm{d} \mathcal{L}_{s}(N)}{\mathrm{d} s}\right|_{s \rightarrow 0}=-N \log N,
$$

as we expected. A second fundamental observation is that the coefficients of the powers of $N$ in the asymptotic expansion of $\mathcal{L}_{s}(N)$ can be extended to meromorphic functions on $\mathbb{C}$. In this way one sees that the leading two terms "swap places" when moving $s$ from the interval $(-2,1)$ to interval (1, 3). (Note that we assume that $\mathcal{L}_{s}(N)=N(N-1)$ at $s=0$.) Thus, each term’s singularity at $s=1$ can be avoided by moving away from the real line. In other words, the second term of the asymptotics of $\mathcal{L}_{s}(N)$ in the finite energy case $s \in(-2,1)$ is the analytic continuation of the leading term in the hyper-singular case $s \in(1,3)$ and vice versa.

This is the motivation for trying the same ideas for the $d$-sphere in Section 4.

## 3. Asymptotics of optimal Riesz $s$-energy

### 3.1. The dominant term

The leading term of the asymptotic expansion (as $N \rightarrow \infty$ ) of the maximal (if $s<0$ ) and minimal (if $s>0$ ) Riesz $s$-energy of a compact set $A$ in $\mathbb{R}^{p}$ is well understood if $A$ has finite $s$-energy (that is, positive $s$-capacity). For sets of vanishing $s$-capacity the leading term is rather well understood in the sense that the existence of the coefficient has been established for a large class of compact sets by the second and third authors, but the determination of this coefficient for $s>d$ (except for one-dimensional sets) has to date remained a challenging open problem.

The general theory for (the energy integral associated with) the continuous $s$-potential $(s<0)$ covered in Björck \[9\] provides Frostman-type results, existence and uniqueness results for the equilibrium measure $\mu_{s}$, and characterization of the support of $\mu_{s}$ for general compact sets $A$ in $\mathbb{R}^{p}$. Of particular interest is the observation that the support of $\mu_{s}$ is concentrated in the extreme points of the convex hull of $A$ if $s<-1$ and for $s<-2$ any maximal distribution (there is no unique equilibrium measure anymore for $s \leq-2$ ) consists of no more than $(p+1)$ point masses. The singular Riesz $s$-potential on $\mathbb{S}^{d}, 0<s<d$, is the subject of classical potential theory (see, for example, Landkof \[28\]) with the value of the energy integral for $\mathbb{S}^{d}$ being already studied by Pólya and Szegő \[35\]. The range of the potential theoretical regime is thus limited to $-2<s<d$.

The first results for the $d$-sphere in the hypersingular case $s \geq d$ were given in \[27\]. This included the leading term for the exceptional case $s=d$, bounds for the leading term for $s>d$, separation results, and conjectures for the leading coefficient for the 2-sphere. In subsequent work the existence of the leading term for $s>d$ was proven for the class of $d$-rectifiable sets (\[24, 25\]) as well as for weighted Riesz $s$-energy on such sets (\[11\]).

The potential-theoretic regime $-2<s<d$. A standard argument from classical potential theory involving the concept of transfinite diameter yields that the positive $N$-th generalized diameter of $\mathbb{S}^{d}, D_{N}^{s}\left(\mathbb{S}^{d}\right):=N(N-1) / \mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right)$, forms a monotonically decreasing (increasing) sequence ${ }^{\ddagger}$ bounded from below (above) if $s>0(s<0)$. This implies the existence of the limit $D^{s}:=\lim _{N \rightarrow \infty} D_{N}^{s}\left(\mathbb{S}^{d}\right)$ called the generalized transfinite diameter of $\mathbb{S}^{d}$ introduced by Pólya and Szegő in \[35\], where it is further shown that the $s$-capacity and generalized transfinite diameter are equal.

**Theorem 1**. Let $d \geq 1$. Then for $-2<s<d$

$$
\lim _{N \rightarrow \infty} \mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right) / N^{2}=V_{s}\left(\mathbb{S}^{d}\right)=1 / \operatorname{cap}_{s}\left(\mathbb{S}^{d}\right)=1 / D^{s} .
$$

> [!note]- Source note
> ${ }^{\ddagger}$ This monotonicity holds more generally for any compact set $A$.

Thus, in the potential-theoretic regime the dominant term grows like $N^{2}$ as $N \rightarrow \infty$ and its coefficient in the asymptotic expansion of the optimal $s$-energy of $\mathbb{S}^{d}$ encodes the $s$-capacity as well as the generalized transfinite diameter $D^{s}$ of $\mathbb{S}^{d}$.

For future reference, we remark that $V_{s}\left(\mathbb{S}^{d}\right)$ can be analytically extended to the complex $s$-plane except at the simple poles at $s=d+2 k, k=0,1,2, \ldots$ if $d$ is odd and for $k=0, \ldots, \frac{d}{2}-1$ if $d$ is even. The residue at $s=d+2 k$, regardless of the parity of $d$, is

$$
(-1)^{k} 2^{-2 k-1} \Gamma((d+1) / 2) /[\sqrt{\pi} k!\Gamma(d / 2-k)] .
$$

We will denote this meromorphic extension with the same symbol $V_{s}\left(\mathbb{S}^{d}\right)$. The hypersingular case $s \geq d$. Since for $s \geq d$ the $s$-energy integral for every positive Borel probability measure supported on $\mathbb{S}^{d}$ is $+\infty$, potential theory fails to work. (The boundary or exceptional case $s=d$ can still be treated using a particular normalization of the energy integral and a limit process as $s$ approaches $d$ from below, see \[16\]).

The dominant term of the asymptotic expansion of the minimal $s$-energy grows like $N^{2} \log N$ in the boundary case $s=d$. The coefficient is also known.

Theorem 2 (boundary case $s=d$, \[27\]).

$$
\lim _{N \rightarrow \infty} \frac{\mathcal{E}_{d}\left(\mathbb{S}^{d} ; N\right)}{N^{2} \log N}=\frac{\mathcal{H}_{d}\left(\mathbb{B}^{d}\right)}{\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)}=\frac{1}{d} \frac{\Gamma((d+1) / 2)}{\sqrt{\pi} \Gamma(d / 2)} .
$$

Here and hereafter, $\mathcal{H}_{d}(\cdot)$ denotes $d$-dimensional Hausdorff measure in $\mathbb{R}^{p}, p \geq d$, normalized such that a $d$-sided cube with side length 1 has $\mathcal{H}_{d}$-measure equal to 1. In particular, $\mathcal{H}_{d}\left(\mathbb{B}^{d}\right)$ denotes the volume of the unit ball in $\mathbb{R}^{d}$ while $\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)$ denotes the surface area of the unit sphere in $\mathbb{R}^{d+1}$.

In \[27\] the order of the growth rate of $\mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right)$ was established: there are constants $C_{1}, C_{2}>0$ such that

$$
C_{1} N^{1+s / d} \leq \mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right) \leq C_{2} N^{1+s / d} \quad(s>d \geq 2) .
$$

The second and third author \[25\] showed that the limit of the sequence $\mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right) / N^{1+s / d}$, indeed, exists. More generally, the following result holds, which has been referred to as the Poppy-seed Bagel Theorem because of its interpretation for distributing points on a torus:

Theorem 3 (\[25, 11\]). Let $d \geq 1$ and $A \subset \mathbb{R}^{p}$ an infinite compact $d$-rectifiable set. Then for $s>d$

$$
\lim _{N \rightarrow \infty} \mathcal{E}_{s}(A ; N) / N^{1+s / d}=C_{s, d} /\left[\mathcal{H}_{d}(A)\right]^{s / d},
$$

where $C_{s, d}$ is a finite positive constant (independent of $A$ ). By $d$-rectifiable set we mean the Lipschitz image of a bounded set in $\mathbb{R}^{d}$. In particular,

$$
\lim _{N \rightarrow \infty} \frac{\mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right)}{N^{1+s / d}}=\frac{C_{s, d}}{\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)^{s / d}}=C_{s, d}\left[\frac{\Gamma\left(\frac{d+1}{2}\right)}{2 \pi^{(d+1) / 2}}\right]^{s / d}, \quad s>d
$$

In \[32, Thm. 3.1\] it is shown that $C_{s, 1}=2 \zeta(s)$. For $d \geq 2$ the precise value of $C_{s, d}$ is not known. The significance (and difficulty of determining $C_{s, d}$ ) is deeply rooted in the connection to densest sphere packings. Let $\delta_{N}$ denote the best-packing distance of $N$-point configuration on $\mathbb{S}^{d}$. It is shown in \[10\] that

$$
\lim _{s \rightarrow \infty}\left[C_{s, d}\right]^{1 / s}=1 / C_{\infty, d}, \quad C_{\infty, d}:=\lim _{N \rightarrow \infty} N^{1 / d} \delta_{N}=2\left[\Delta_{d} / \mathcal{H}_{d}\left(\mathbb{B}^{d}\right)\right]^{1 / d},
$$

where $\Delta_{d}$ is the largest sphere packing density in $\mathbb{R}^{d}$, which is only known for three cases: $\Delta_{1}=1, \Delta_{2}=\pi / \sqrt{12}$ (Thue in 1892 and L. Fejes Tóth \[21\]), and $\Delta_{3}=\pi / \sqrt{18}$ (Kepler conjecture proved by Hales \[23\]).

It is not difficult to see that the Epstein zeta function $\zeta_{\Lambda}(s)$ for a lattice $\Lambda \subset \mathbb{R}^{d}$ defined for $s>d$ by

$$
\zeta_{\Lambda}(s):=\sum_{0 \neq \mathbf{x} \in \Lambda}|\mathbf{x}|^{-s}
$$

yields an upper bound for $C_{s, d}$ as we now show. Let $\Omega$ denote a fundamental parallelotope for $\Lambda$. For $n \in \mathbb{N}$, the intersection $X_{n}$ of $\Omega$ and the scaled lattice $(1 / n) \Lambda$ contains exactly $N=n^{d}$ points and, for $s>d$, we have

$$
E_{s}\left(X_{n}\right)=\sum_{\mathbf{x} \in X_{n}} \sum_{\mathbf{x} \neq \mathbf{y} \in X_{n}}|\mathbf{x}-\mathbf{y}|^{-s} \leq \sum_{\mathbf{x} \in X_{n}} \sum_{\mathbf{x} \neq \mathbf{y} \in(1 / n) \Lambda}|\mathbf{x}-\mathbf{y}|^{-s}=n^{d+s} \zeta_{\Lambda}(s)=N^{1+s / d} \zeta_{\Lambda}(s) .
$$

Referring to (20) with $A=\Omega$, one obtains the following result.

**Proposition 1**. For $s>d$,

$$
C_{s, d} \leq \min _{\Lambda}|\Lambda|^{s / d} \zeta_{\Lambda}(s),
$$

where the minimum is taken over all lattices $\Lambda \subset \mathbb{R}^{d}$ with covolume $|\Lambda|>0$. In particular, as shown in \[27\],

$$
C_{s, 2} \leq\left(\frac{\sqrt{3}}{2}\right)^{s / 2} \zeta_{\Lambda_{2}}(s) \text { and } \lim _{N \rightarrow \infty} \frac{\mathcal{E}_{s}\left(\mathbb{S}^{2}, N\right)}{N^{1+s / 2}} \leq \frac{(\sqrt{3} / 2)^{s / 2} \zeta_{\Lambda_{2}}(s)}{(4 \pi)^{s / 2}}, \quad s>2,
$$

where $\Lambda_{2}$ is the hexagonal lattice consisting of points of the form $m(0,1)+n(1 / 2, \sqrt{3} / 2)$ with $m$ and $n$ integers.

For most values of $d$ we do not expect equality to hold in (22); that is, we do not expect lattice packings to be optimal (especially for $d$ large where it is expected that best packings are highly ’disordered’ and far from being lattice arrangements, cf. \[47\]); however, recent results and conjectures of Cohn and Elkies \[18\], Cohn and Kumar \[19\] and Cohn, Kumar, and Schürmann \[20\] suggest that equality holds in (22) for $d=2,4,8$ and 24 leading to the following:

**Conjecture 2**. For $d=2,4,8$ and $24, C_{s, d}=\left|\Lambda_{d}\right|^{s / d} \zeta_{\Lambda_{d}}(s)$ for $s>d$, where $\Lambda_{d}$ denotes, respectively, the hexagonal lattice, $D_{4}, E_{8}$, and the Leech lattice.

For $d=2$, this conjecture appears in \[27\].

### 3.2. The second-order term

The only known results so far are estimates of the difference $\mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right)-V_{s}\left(\mathbb{S}^{d}\right) N^{2}$ in the potential-theoretic regime. At the end of this section we present a lower bound for the optimal $d$-energy, the first hypersingular case.

The average distance problem $(s=-1)$ on a sphere was studied by Alexander \[2, 4\] $(d=$ 2) and Stolarsky \[45\] ( $d \geq 2$, see citations therein for earlier work), later by Harman \[26\] ( $d \geq 2$, correct order and signs of the bounds up to $\log N$ factor in upper bound) and Beck \[7\] $(d \geq 2$, settled the correct order and signs of the bounds); generalized sums of distances $(-2<s<0)$ were studied by Stolarsky \[44\] on $d$-spheres and by Alexander and Stolarsky \[5\], Alexander \[3\] for general compact sets in $\mathbb{R}^{p}$ and general energy functionals; eventually, Wagner (\[48\] upper bound and \[49\] lower bound) arrived at

$$
-\alpha N^{1+s / d} \leq \mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right)-V_{s}\left(\mathbb{S}^{d}\right) N^{2} \leq-\beta N^{1+s / d} \quad(-2<s<0) .
$$

where $\alpha$ and $\beta$ are positive constants depending on $s$ and $d$ but not $N$. For the singular Riesz $s$-potential on $\mathbb{S}^{2}$, Wagner \[49\] found the upper bound

$$
\mathcal{E}_{s}\left(\mathbb{S}^{2} ; N\right) \leq V_{s}\left(\mathbb{S}^{2}\right) N^{2}-C_{2} N^{1+s / 2}, \quad C_{2}>0(0<s<2) .
$$

The method of the alternative proof in \[38\] was generalized in \[27\] leading to

$$
\mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right) \leq V_{s}\left(\mathbb{S}^{d}\right) N^{2}-C_{2}^{\prime} N^{1+s / d}, \quad C_{2}^{\prime}>0 \quad(0<s<d) .
$$

Wagner \[48\] also gave the lower bounds

$$
\mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right) \geq V_{s}\left(\mathbb{S}^{d}\right) N^{2}- \begin{cases}C_{1} N^{1+s / d} & d-2<s<d \\ C_{1}^{\prime} N^{1+s /(s+2)} & 0<s \leq d-2, d \geq 3\end{cases}
$$

which were improved by the first author \[13\]. All results combined together lead to the correct order of growth for the second-order term:

**Proposition 2**. Let $d \geq 2$. Then for each $-2<s<d$, there exist constants $c, C>0$ which depend on $s$ and $d$, such that

$$
-c N^{1+s / d} \leq \mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right)-V_{s}\left(\mathbb{S}^{d}\right) N^{2} \leq-C N^{1+s / d}, \quad N \geq 2 .
$$

Next, we present bounds for the hypersingular case $s \geq d$ which follow from a careful inspection of the proof of the dominant term in \[27\]. See also \[13\] for the potential-theoretic case $0<s<d$.

**Proposition 3**. Let $d \geq 2$. Then, as $N \rightarrow \infty$,

$$
-c(d) N^{2}+\mathcal{O}\left(N^{2-2 / d} \log N\right) \leq \mathcal{E}_{d}\left(\mathbb{S}^{d} ; N\right)-\frac{\mathcal{H}_{d}\left(\mathbb{B}^{d}\right)}{\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)} N^{2} \log N \leq \frac{\mathcal{H}_{d}\left(\mathbb{B}^{d}\right)}{\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)} N^{2} \log \log N+\mathcal{O}\left(N^{2}\right),
$$

where the constant $c(d)$ is given by

$$
c(d):=\frac{\mathcal{H}_{d}\left(\mathbb{B}^{d}\right)}{\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)}\left\{1-\log \frac{\mathcal{H}_{d}\left(\mathbb{B}^{d}\right)}{\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)}+d[\psi(d / 2)-\psi(1)-\log 2]\right\}>0 .
$$

(Recall that $\psi$ denotes the digamma function.)

**Remark**. For $d=2$ one has $c(2)=1 / 4$ and an $\mathcal{O}(N)$ term in the lower bound instead of $\mathcal{O}(N \log N)$.

The proof of Proposition 3 is given in Section 6 along with proofs of other new results stated in this section.

Following the approach leading to Proposition 3 we obtain for $s>d$ the following crude estimate, which, curiously, reproduces the conjectured second term but only provides a lower bound for the leading term (that is, for the constant $C_{s, d}$ in the leading term).

**Proposition 4**. Let $d \geq 2$ and $s>d$. Then, for $(s-d) / 2$ not an integer,

$$
\mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right) \geq A_{s, d} N^{1+s / d}+V_{s}\left(\mathbb{S}^{d}\right) N^{2}+\mathcal{O}\left(N^{1+s / d-2 / d}\right) \quad \text { as } N \rightarrow \infty,
$$

where

$$
A_{s, d}=\frac{d}{s-d}\left[\frac{1}{2} \frac{\Gamma((d+1) / 2) \Gamma(1+(s-d) / 2)}{\sqrt{\pi} \Gamma(1+s / 2)}\right]^{s / d} .
$$

Note that for $s>d+2$ in the above proposition the $\mathcal{O}\left(N^{1+(s-2) / d}\right)$ term dominates the $N^{2}$-term.

The upper bound of $\mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right)$ in the hypersingular case $s>d$ is in the spirit of Proposition 4.

**Proposition 5**. Let $d \geq 2$ and $s>d$. Then, for $(s-d) / 2$ not an integer,

$$
\mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right) \leq\left[\frac{\mathcal{H}_{d}\left(\mathbb{B}^{d}\right)}{\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)(1-d / s)}\right]^{s / d} N^{1+s / d}+\frac{s}{d} V_{s}\left(\mathbb{S}^{d}\right) N^{2}+\mathcal{O}\left(N^{1+s / d-2 / d}\right) .
$$

The constant $A_{s, d}$ in Proposition 4 and the corresponding constant in Proposition 5 provide lower and upper bounds for the constant $C_{s, d}$ appearing in Proposition 2.

**Corollary 4**. Let $d \geq 2$ and $s>d$. Then for $(s-d) / 2$ not an integer

$$
A_{s, d} \leq \frac{C_{s, d}}{\left[\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)\right]^{s / d}} \leq\left[\frac{\mathcal{H}_{d}\left(\mathbb{B}^{d}\right)}{\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)(1-d / s)}\right]^{s / d},
$$

where $A_{s, d}$ is given in Proposition 4. For $d=2$, the above bounds for $C_{s, d} /\left[\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)\right]^{s / d}$ reduce to

$$
2^{-s / 2} s^{-s / 2} /[s / 2-1] \leq C_{s, 2} /[4 \pi]^{s / 2} \leq 2^{-s}[s /(s-2)]^{s / 2} .
$$

## 4. Conjectures for the Riesz $s$-energy

A straightforward generalization of the asymptotics for the unit circle (14) would be

$$
\begin{gathered}
\mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right)=V_{s}\left(\mathbb{S}^{d}\right) N^{2}+\frac{C_{s, d}}{\left[\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)\right]^{s / d}} N^{1+s / d}+\sum_{n=1}^{p} \beta_{n}(s, d) N^{1+s / d-2 n / d} \\
+\mathcal{O}_{s, d, p}\left(N^{1+s / d-2 p / d-2 / d}\right), \quad \text { as } N \rightarrow \infty
\end{gathered}
$$

for $s$ not a pole of $V_{s}\left(\mathbb{S}^{d}\right)$ given in (10) and $C_{s, d}$ as defined in (20). The exceptional cases are caused by the simple poles of $V_{s}\left(\mathbb{S}^{d}\right)$ as a complex function in $s$. As $s \rightarrow d$, one of the terms in the finite sum has to compensate for the pole of the $N^{2}$ term, thus introducing a logarithmic term (cf. the motivation for Conjecture 5 in Section 7). Recall that for even $d$ there are only finitely many poles suggesting that there might only be finitely many exceptional cases for even $d$.

It is possible that the higher-order terms $(p \geq 1)$ may not exist in this form, ${ }^{8}$ the presence of the $N^{2}$ and $N^{1+s / d}$ is motivated by known results and the principle of analytic continuation. In the potential theoretic case $-2<s<d$, the leading term is the $N^{2}$ -term and $V_{s}\left(\mathbb{S}^{d}\right)$ equals the continuous $s$-energy of $\mathbb{S}^{d}$ (see Theorem 1) and is its analytic continuation elsewhere. By the same token, the leading term in the hypersingular case $s>d$ is the $N^{1+s / d}$-term (see Theorem 2) whose coefficient $C_{s, d}$ is assumed to have an analytic continuation to the complex $s$-plane as well.

**Conjecture 3**. Let $d \geq 2$. For $-2<s<d+2, s \neq d$, there is a constant $C_{s, d}$ such that

$$
\mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right)=V_{s}\left(\mathbb{S}^{d}\right) N^{2}+\frac{C_{s, d}}{\left[\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)\right]^{s / d}} N^{1+s / d}+o\left(N^{1+s / d}\right) \quad \text { as } N \rightarrow \infty,
$$

where, for $s>d$, the constant $C_{s, d}$ is the same as that in (20). Furthermore, for $d=2,4,8$ and 24, $C_{s, d}=\left|\Lambda_{d}\right|^{s / d} \zeta_{\Lambda_{d}}(s)$, where $\Lambda_{d}$ is as in Conjecture 2. For $d=2,-2<s<4$, and $s \neq 2$, (25) reduces to

$$
\mathcal{E}_{s}\left(\mathbb{S}^{2} ; N\right)=\frac{2^{1-s}}{2-s} N^{2}+\frac{(\sqrt{3} / 2)^{s / 2} \zeta_{\Lambda_{2}}(s)}{(4 \pi)^{s / 2}} N^{1+s / 2}+o\left(N^{1+s / 2}\right) \quad \text { as } N \rightarrow \infty .
$$

**Remark**. Note that $s=0$ in (25) does not refer to the logarithmic case but rather to $\mathcal{E}_{0}\left(\mathbb{S}^{d} ; N\right)=N(N-1)$, from which we deduce that $C_{0, d}=-1$.

For $s$ in the range $-2<s<d+2(s \neq d)$, the $N^{2}$-term and $N^{1+s / d}$-term are the two leading terms, interchanging their role as dominant term as $s$ passes by the boundary case $s=d$, where $V_{s}\left(\mathbb{S}^{d}\right)$ has a pole. Its next pole for $s>d$ occurs at $s=d+2$. For higher values of $s(s>d+2)$ the $N^{2}$-term is conjectured to be dominated by other powers of $N$.

**Remark**. Starting with the assumption that the Riesz $s$-energy of $N$ points is approximately given by $N$ times the potential $\Phi$ (or "point energy") created by all other $N-1$ points at a given point and using a semicontinuum approximation ${ }^{1}$ to approximate $\Phi$, Berezin \[8\]

> [!note]- Source note
> ${ }^{\text {§ }}$ In fact, Michael Kiessling from Rutgers University pointed out that higher-order terms might not exist, instead one could have an oscillating term as $N$ grows. Moreover, numerical results in Melnyk et al \[33\] suggest that for $N$ fixed there might be an abrupt change of optimal configuration when an increasing $s$ passes certain critical values that depend on $N$. This behavior might also influence the existence of higher-order terms. ${ }$ This technique can be found in old papers addressing problems in solid state physics, cf. \[22, p. 188f\].

arrived at the plausible asymptotics

$$
\begin{aligned}
\mathcal{E}_{s}\left(\mathbb{S}^{2} ; N\right) \approx N^{2} & \frac{2^{1-s}}{2-s}\left[1-(n / N)^{1-s / 2}\right]+N\left(\frac{N \sqrt{3}}{8 \pi}\right)^{s / 2} \\
\times & {\left[\frac{6}{1^{s}}+\frac{6}{(\sqrt{3})^{s}}+\frac{6}{2^{s}}+\frac{12}{(\sqrt{7})^{s}}+\frac{6}{3^{s}}+\frac{6}{(2 \sqrt{3})^{s}}+\frac{12}{(\sqrt{13})^{s}}+\cdots\right] . }
\end{aligned}
$$

The denominators \[without the power\] are the first 7 distances in the hexagonal lattice $\Lambda_{2}$ and the numerators give the number of nearest neighbors with the corresponding distance. Thus, $\Phi$ is approximated by the flat hexagonal lattice using the nearest neighbors up to level 7 and the remaining $N-n$ points are approximated by a continuum), where $n$ is one plus the number of at most 7-th nearest neighbors. The ⋯ indicates that the local approximation can be extended to include more nearest neighbors. In fact, for $s>2$ the square-bracketed expression is the truncated zeta function for the hexagonal lattice. Figure 1 shows the distance distribution function for numerical approximation of a local optimal 900-point 1-energy configuration (cf. Womersley \[51\]). The first few rescaled lattice distances are superimposed over this graph. Note the remarkable coincidences with the peaks of the distance distribution function.

The zeta function $\zeta_{\Lambda_{2}}(s)$ appears in number theory as the zeta function of the imaginary quadratic field $\mathbb{Q}(\sqrt{-3})$, whose integers can be identified with the hexagonal lattice $\Lambda_{2}$. It is known (cf., for example, \[17, Ch. X, Sec. 7\]) that $\zeta_{\Lambda_{2}}(s)$ admits a factorization

$$
\zeta_{\Lambda_{2}}(s)=6 \zeta(s / 2) \mathrm{L}_{-3}(s / 2), \quad \operatorname{Re} s>2,
$$

into a product of the Riemann zeta function $\zeta$ and the first negative primitive Dirichlet L-Series

$$
\mathrm{L}_{-3}(s):=1-\frac{1}{2^{s}}+\frac{1}{4^{s}}-\frac{1}{5^{s}}+\frac{1}{7^{s}}-\cdots, \quad \operatorname{Re} s>1 .
$$

The Dirichlet L-series above can be also expressed in terms of the Hurwitz zeta function $\zeta(s, a)$ at rational values $a$, cf. \[27\]. That is,

$$
\mathrm{L}_{-3}(s)=3^{-s}[\zeta(s, 1 / 3)-\zeta(s, 2 / 3)], \quad \zeta(s, a):=\sum_{k=0}^{\infty} \frac{1}{(k+a)^{s}}, \quad \operatorname{Re} s>1
$$

**Remark**. It is understood that $\zeta_{\Lambda_{2}}$ in (26) is the meromorphic extension to $\mathbb{C}$ of the righthand side of (27). Since $\zeta(s)$ is negative on the interval \[-1, 1), has a pole at $s=1$, and is positive on $(1, \infty)$ and the Dirichlet L-Series is positive on the interval $(-1, \infty)$ (27)), it follows that $C_{s, 2}$ in (26) would be negative for $-2<s<2$ and positive for $s>2$.

Based on the motivating discussion in Section 7, we propose the following conjecture for the logarithmic energy.

> [!note]- Source note
> ${ }^{| |}$Note that $\mathrm{L}_{-3}(1-2 m)=0$ for $m=1,2,3,4, \ldots$, cf. \[50\].

![Figure 1](<https://cdn.mathpix.com/cropped/d22f1a87-c2d7-4bdb-b1d2-742f3a281516-13.jpg?height=1034&width=853&top_left_y=327&top_left_x=619>)

Figure 1. The histogram (counting number of occurrences) and the empiric distribution function of the first 100000 distances of a local optimal 900-point 1-energy configuration. The vertical lines denote the hexagonal lattice distances adjusted such that the smallest distance coincidences with the best-packing distance.

**Conjecture 4**. For $d=2,4,8$, and 24,

$$
\mathcal{E}_{\log }\left(\mathbb{S}^{d} ; N\right)=V_{\log }\left(\mathbb{S}^{d}\right) N^{2}-\frac{1}{d} N \log N+C_{\log , d} N+o(N), \quad \text { as } N \rightarrow \infty,
$$

where the constant of the $N$-term is given by

$$
C_{\log , d}=\frac{1}{d} \log \left(\mathcal{H}_{d}\left(\mathbb{S}^{d}\right) /\left|\Lambda_{d}\right|\right)+\zeta_{\Lambda_{d}}^{\prime}(0) .
$$

For the case $d=2$, (31) reduces to

$$
C_{\log , 2}=2 \log 2+\frac{1}{2} \log \frac{2}{3}+3 \log \frac{\sqrt{\pi}}{\Gamma(1 / 3)}=-0.05560530494339251850 \ldots<0 .
$$

**Remark**. We expect, more generally, that (30) holds for arbitrary $d$ provided that $C_{s, d}$ is differentiable at $s=0$, in which case (31) becomes

$$
C_{\log , d}=\left.\frac{\mathrm{d}}{\mathrm{~d} s} C_{s, d}\right|_{s=0}+(1 / d) \log \mathcal{H}_{d}\left(\mathbb{S}^{d}\right) .
$$

Regarding the bounds (11) and (12), note that $C_{\text {log }, 2}$ is closer to the upper bound given in (12), which gives rise to the question if the related argument can be improved to give the precise value.

### 4.1. The boundary case $s=d$

As with the unit circle, we expect to obtain the asymptotics of the optimal Riesz energy in the singular case from the corresponding asymptotics of the Riesz $s$-energy, $s \neq d$ and $s$ sufficiently close to $d$, by means of a limit process $s \rightarrow d$. This approach leads to the next conjectures whose motivating analysis is given in Section 7.

**Conjecture 5**. Let $d \geq 1$. Then

$$
\mathcal{E}_{d}\left(\mathbb{S}^{d} ; N\right)=\frac{\mathcal{H}_{d}\left(\mathbb{B}^{d}\right)}{\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)} N^{2} \log N+C_{d, d} N^{2}+\mathcal{O}(1) \quad \text { as } N \rightarrow \infty,
$$

where

$$
C_{d, d}=\lim _{s \rightarrow d}\left[V_{s}\left(\mathbb{S}^{d}\right)+\frac{C_{s, d}}{\left[\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)\right]^{s / d}}\right] .
$$

For $d=2$, this becomes

$$
C_{2,2}=\frac{1}{4}[\gamma-\log (2 \sqrt{3} \pi)]+\frac{\sqrt{3}}{4 \pi}\left[\gamma_{1}(2 / 3)-\gamma_{1}(1 / 3)\right]=-0.08576841030090248365 \cdots<0 .
$$

Here, $\gamma$ is the Euler-Mascheroni constant and $\gamma_{n}(a)$ is the generalized Stieltjes constant appearing as the coefficient $\gamma_{n}(a) / n!$ of $(1-s)^{n}$ in the Laurent series expansion of the Hurwitz zeta function $\zeta(s, a)$ about $s=1$.

## 5. Numerical Results

Rob Womersley from UNSW kindly provided numerical data, which we used to test our conjectures. For the logarithmic and the Coulomb cases $(s=1)$ on $\mathbb{S}^{2}$ results for small numbers $(N=4, \ldots, 500)$ and for large numbers of points $\left(N=(n+1)^{2}\right.$ points, $N$ up to 22801) are given. The reader is cautioned that these numerical data represent approximate optimal energies which we denote by $\hat{\mathcal{E}}_{\text {log }}\left(\mathbb{S}^{2} ; N\right)$ or $\hat{\mathcal{E}}_{s}\left(\mathbb{S}^{2} ; N\right)$.

A general observation is the slow convergence of the sequence of $s$-energy values.

### 5.1. Logarithmic case

Figures 2 and 3 show the convergence to the conjectured coefficient of the $N$-term (see Conjecture 4)

$$
\left\{\hat{\mathcal{E}}_{\log }\left(\mathbb{S}^{2} ; N\right)-\left[V_{\log }\left(\mathbb{S}^{2}\right) N^{2}-\frac{1}{2} N \log N\right]\right\} / N .
$$

The horizontal line indicates the value of $C_{\text {log }, 2}$ given in Conjecture 4.

![Figure 1](<https://cdn.mathpix.com/cropped/d22f1a87-c2d7-4bdb-b1d2-742f3a281516-15.jpg?height=669&width=1097&top_left_y=359&top_left_x=497>)

Figure 2. The logarithmic case on $\mathbb{S}^{2}, N=4,5,6 \ldots, 500$ points. The horizontal axis shows $N$ on a logarithmic scale and the quantity (32) on the vertical axis. The horizontal line shows the conjectured limit $C_{\text {log }, 2}$.

![Figure 1](<https://cdn.mathpix.com/cropped/d22f1a87-c2d7-4bdb-b1d2-742f3a281516-15.jpg?height=665&width=1095&top_left_y=1317&top_left_x=498>)

Figure 3. The logarithmic case on $\mathbb{S}^{2}$ with $N=4,9,16 \ldots, 10201$ points. The same quantities are shown as in Figure 2.

### 5.2. The Coulomb case $s=1$

Figures 4 and 5 show the convergence to the conjectured coefficient of the $N^{1+1 / 2}$-term (see Conjecture 5)

$$
\left\{\hat{\mathcal{E}}_{1}\left(\mathbb{S}^{2} ; N\right)-1 \times N^{2}\right\} / N^{1+1 / 2} .
$$

The horizontal line indicates the value of $C_{1,2} / \sqrt{4 \pi}$.

![Figure 1](<https://cdn.mathpix.com/cropped/d22f1a87-c2d7-4bdb-b1d2-742f3a281516-16.jpg?height=659&width=1097&top_left_y=483&top_left_x=498>)

Figure 4. The Coulomb case $(s=1)$ on $\mathbb{S}^{2}, N=4,5,6 \ldots, 500$ points. The horizontal axis shows $N$ on a logarithmic scale and the quantity (33) on the vertical axis. The horizontal line shows the conjectured limit $C_{1,2} / \sqrt{4 \pi}$.

![Figure 1](<https://cdn.mathpix.com/cropped/d22f1a87-c2d7-4bdb-b1d2-742f3a281516-16.jpg?height=664&width=1095&top_left_y=1516&top_left_x=499>)

Figure 5. The Coulomb case $(s=1)$ on $\mathbb{S}^{2}, N=4,9,16 \ldots, 22801$ points. The same quantities are shown as in Figure 4.

### 5.3. The boundary case $s=d=2$

Figure 6 shows the convergence to the conjectured coefficient of the $N^{2}$-term (see Conjecture 5)

$$
\left\{\hat{\mathcal{E}}_{2}\left(\mathbb{S}^{2} ; N\right)-\frac{1}{4} N^{2} \log N\right\} / N^{2} .
$$

The horizontal line indicates the value of $C_{2,2}$.

![Figure 1](<https://cdn.mathpix.com/cropped/d22f1a87-c2d7-4bdb-b1d2-742f3a281516-17.jpg?height=669&width=1095&top_left_y=661&top_left_x=498>)

Figure 6. The boundary case $(s=2)$ on $\mathbb{S}^{2}, N=4,5,6 \ldots, 500$ points. The horizontal axis shows $N$ on a linear scale and the quantity (34) on the vertical axis. The horizontal line shows the conjectured limit $C_{2,2}$.

## 6. Proofs

In the following we set

$$
\omega_{d}:=\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)=\frac{2 \pi^{(d+1) / 2}}{\Gamma((d+1) / 2)} .
$$

> [!proof]- Proof of lower bound in Proposition 3
> This proof follows the first part of the proof of Theorem 3 in \[27\]. By an idea of Wagner, the (hyper)singular Riesz $d$-kernel $1 / r^{d}$ is approximated by the smaller continuous kernel $1 /\left(\varepsilon+r^{2}\right)^{d / 2}(\varepsilon>0)$. Then, for $\mathbf{x}, \mathbf{y} \in \mathbb{S}^{d}$, we have $1 /\left(\varepsilon+|\mathbf{x}-\mathbf{y}|^{2}\right)^{d / 2}=K_{\varepsilon}(\langle\mathbf{x}, \mathbf{y}\rangle)$ where $K_{\varepsilon}(t):=(2-2 t+\varepsilon)^{-d / 2}$. Note that $K_{\varepsilon}$ is positive definite in the sense of Schoenberg \[40\]; that is, it has an expansion $K_{\varepsilon}(t)=\sum_{n=0}^{\infty} a_{n}(\varepsilon) P_{n}^{d}(t)$ in terms of ultraspherical (normalized Gegenbauer polynomials $P_{n}^{d}(t)=C_{n}^{\lambda}(t) / C_{n}^{\lambda}(1)$, where $\lambda=(d-1) / 2)$ with positive coefficients $a_{n}(\varepsilon)(n \geq 1)$ giving rise to the estimates
>
> $$
> \begin{aligned}
> E_{d}\left(X_{N}\right) & \geq \sum_{j \neq k} \frac{1}{\left[\varepsilon+\left|\mathbf{x}_{j}-\mathbf{x}_{k}\right|^{2}\right]^{d / 2}}=\sum_{j, k} K_{\varepsilon}\left(\left\langle\mathbf{x}_{j}, \mathbf{x}_{k}\right\rangle\right)-\sum_{j} K_{\varepsilon}\left(\left\langle\mathbf{x}_{j}, \mathbf{x}_{j}\right\rangle\right) \\
> & \geq a_{0}(\varepsilon) N^{2}-K_{\varepsilon}(1) N,
> \end{aligned}
> $$
>
> where we used the positivity of $K_{\varepsilon}$ and $P_{0}^{d}(t)=1$ (cf. Sec. 3 of \[27\]). Using the integral representation \[1, Eq. 15.6.1\] of the regularized Gauss hypergeometric function we obtain
>
> $$
> \begin{aligned}
> a_{0}(\varepsilon) & =\frac{\omega_{d-1}}{\omega_{d}} \int_{-1}^{1}(2-2 t+\varepsilon)^{-d / 2}\left(1-t^{2}\right)^{d / 2-1} \mathrm{~d} t \\
> & =(4+\varepsilon)^{-d / 2} 2^{d-1} \frac{\omega_{d-1}}{\omega_{d}} \int_{0}^{1} u^{d / 2-1}(1-u)^{d / 2-1}\left(1-\frac{1}{1+\varepsilon / 4} u\right)^{-d / 2} \mathrm{~d} u \\
> & =(4+\varepsilon)^{-d / 2} 2^{d-1} \frac{\omega_{d-1}}{\omega_{d}} \Gamma(d / 2)_{2}^{2} \tilde{\mathrm{~F}}_{1}\left(\begin{array}{c}
> d / 2, d / 2 \\
> d
> \end{array} ; \frac{1}{1+\varepsilon / 4}\right) .
> \end{aligned}
> $$
>
> Assuming that $\varepsilon<2$, we apply the linear transformation \[1, Eq. 15.8.11\] with the understanding that $\psi(d / 2-k) / \Gamma(d / 2-k)$ is interpreted as $(-1)^{k-d / 2+1}(k-d / 2)$ ! if $d / 2-k$ is a non-positive integer:
>
> $$
> \begin{aligned}
> a_{0}(\varepsilon)= & -\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}} \Gamma(d / 2) \sum_{k=0}^{\infty} \frac{(d / 2)_{k}}{k!k!\Gamma(d / 2-k)}\left(\frac{\varepsilon}{4}\right)^{k}\left[\log \frac{\varepsilon}{4}-2 \psi(k+1)+\psi(d / 2+k)+\psi(d / 2-k)\right] \\
> = & \frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}}\left(-\log \frac{\varepsilon}{4}\right){ }_{2} \mathrm{~F}_{1}\left(\begin{array}{c}
> \left.1-d / 2, d / 2 ;-\frac{\varepsilon}{4}\right) \\
> 1 \\
> \\
> - \\
> 2
> \end{array} \frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}} \Gamma(d / 2) \sum_{k=0}^{\infty} \frac{(d / 2)_{k}}{k!k!\Gamma(d / 2-k)}\left(\frac{\varepsilon}{4}\right)^{k}[\psi(d / 2+k)+\psi(d / 2-k)-2 \psi(k+1)] .\right.
> \end{aligned}
> $$
>
> Note that the (non-regularized) Gauss hypergeometric function is a polynomial of degree $d / 2-1$ if $d$ is even and reduces to 1 if $d=2$. Using the series representation \[1, Eq. 15.2.1\] we arrive at
>
> $$
> \begin{aligned}
> & a_{0}(\varepsilon)=\frac{1}{2} \frac{\omega_{1}}{\omega_{2}}(-\log \varepsilon)+\frac{\omega_{1}}{\omega_{2}} \log 2+\mathcal{O}(\varepsilon)=\frac{1}{4} \log (4 / \varepsilon)+\mathcal{O}(\varepsilon) \quad \text { as } \varepsilon \rightarrow 0 \text { if } d=2, \\
> & a_{0}(\varepsilon)=\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}}(-\log \varepsilon)-\frac{\omega_{d-1}}{\omega_{d}}[\psi(d / 2)-\psi(1)-\log 2]+\mathcal{O}(\varepsilon \log (1 / \varepsilon)) \quad \text { as } \varepsilon \rightarrow 0 \text { if } d \geq 3 .
> \end{aligned}
> $$
>
> Using the substitution $\varepsilon=a^{2} N^{-2 / d}$ and noting that $K_{\varepsilon}(1)=\varepsilon^{-d / 2}$, there follows from (35) (one has $\mathcal{O}\left(N^{2-2 / d}\right)$ as $N \rightarrow \infty$ if $d=2$ )
>
> $$
> \mathcal{E}_{d}\left(\mathbb{S}^{d} ; N\right) \geq \begin{cases}\frac{1}{4} N^{2} \log N-f(2 ; a) N^{2}+\mathcal{O}(N), & d=2 \\ \frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}} N^{2} \log N-f(d ; a) N^{2}+\mathcal{O}\left(N^{2-2 / d} \log N\right), & d \geq 3\end{cases}
> $$
>
> as $N \rightarrow \infty$, where for each positive integer $d$ the function
>
> $$
> f(d ; a):=\frac{\omega_{d-1}}{\omega_{d}}[\log a+\psi(d / 2)-\psi(1)-\log 2]+a^{-d}, \quad a>0,
> $$
>
> has a single global minimum at $a^{*}=\left[\omega_{d-1} /\left(d \omega_{d}\right)\right]^{-1 / d}$ in the interval ( $0, \infty$ ) with value
>
> $$
> f\left(d ; a^{*}\right)=\frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}}\left[1-\log \left(\frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}}\right)+d(\psi(d / 2)-\psi(1)-\log 2)\right] .
> $$
>
> Let $F_{d}:=\omega_{d-1} /\left(d \omega_{d}\right)$. Then it is elementary to verify that $F_{d}=\mathcal{H}_{d}\left(\mathbb{B}^{d}\right) / \mathcal{H}_{d}\left(\mathbb{S}^{d}\right)$. It remains to show that $f\left(d ; a^{*}\right)>0$. It is easy to see that $F_{d}>F_{d+2}>0$ and $F_{1}=1 / \pi<1$ and $F_{2}=1 / 4<1$. Thus, $1-\log F_{d}>0$. Since the digamma function is strictly increasing, the expression $\psi(d / 2)-\psi(1)-\log 2>0$ for $d \geq 4$ making $f\left(d ; a^{*}\right)>0$ for $d \geq 4$. Direct computations show that
>
> $$
> f\left(1 ; a^{*}\right)=[1+\log (\pi / 8)] / \pi, \quad f\left(2 ; a^{*}\right)=1 / 4, \quad f\left(3 ; a^{*}\right)=2[7+\log (3 \pi / 1024)] /(3 \pi)
> $$
>
> are all positive, which completes the proof of the lower bound. $\square$



We need the following auxiliary results for the upper bound in Proposition 3 . Let $C(\mathbf{x}, \rho)$ denote the spherical cap $\left\{\mathbf{y} \in \mathbb{S}^{d}:|\mathbf{y}-\mathbf{x}| \leq \rho\right\}=\left\{\mathbf{y} \in \mathbb{S}^{d}:\langle\mathbf{y}, \mathbf{x}\rangle \geq 1-\rho^{2} / 2\right\}$.

**Lemma 5**. Let $d \geq 1$. Then for $\mathbf{x} \in \mathbb{S}^{d}$ and $0<\rho \leq 2$, the normalized surface area measure of the spherical cap $C(\mathbf{x}, \rho)$ is given by

$$
\sigma_{d}(C(\mathbf{x}, \rho))=\frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}} \rho^{d}{ }_{2} \mathrm{~F}_{1}\left(\begin{array}{c}
1-d / 2, d / 2 \\
1+d / 2
\end{array} ; \rho^{2} / 4\right),
$$

where the Gauss hypergeometric function is a polynomial if $d$ is even and reduces to 1 if $d=2$.

> [!proof]- Proof
> Using the definition of the spherical cap, the Funk-Hecke formula (see \[34\]), and the substitution $t=1-\left(\rho^{2} / 2\right) u$, the surface area of a spherical cap can be written in terms of a hypergeometric function as follows
>
> $$
> \begin{aligned}
> \sigma_{d}(C(\mathbf{x}, \rho)) & =\int_{C(\mathbf{x}, \rho)} \mathrm{d} \sigma_{d}=\frac{\omega_{d-1}}{\omega_{d}} \int_{1-\rho^{2} / 2}^{1}\left(1-t^{2}\right)^{d / 2-1} \mathrm{~d} t \\
> & =\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}} \rho^{d} \int_{0}^{1} u^{d / 2-1}(1-u)^{1-1}\left[1-\left(\rho^{2} / 4\right) u\right]^{d / 2-1} \mathrm{~d} u \\
> & =\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}} \rho^{d} \frac{\Gamma(d / 2) \Gamma(1)}{\Gamma(1+d / 2)}{ }_{2} \mathrm{~F}_{1}\left(\begin{array}{c}
> 1-d / 2, d / 2 \\
> 1+d / 2
> \end{array} ; \rho^{2} / 4\right)
> \end{aligned}
> $$
>
> from which the result follows using properties of the Gamma function. $\square$



**Lemma 6**. Let $m$ be a positive integer. For $z \in \mathbb{C} \backslash\{-1,-2,-3, \ldots\}$ there holds

$$
\sum_{k=0}^{m} \frac{(z)_{k}(-z)_{m-k}}{k!(m-k)!}[\psi(k+z)-\psi(k+1)]=\frac{(1-z)_{m}}{m!m} .
$$

> [!proof]- Proof
> Let $f_{m}(x)$ denote the sum for real $x>0$. Using the integral representation \[36, Eq. 2.2.4(20)\]
>
> $$
> \int_{0}^{1} \frac{t^{\alpha}-t^{\beta}}{1-t} \mathrm{~d} t=\psi(\beta+1)-\psi(\alpha+1), \quad \operatorname{Re} \alpha, \operatorname{Re} \beta>-1,
> $$
>
> we obtain
>
> $$
> f_{m}(x)=\int_{0}^{1} \frac{1-t^{x-1}}{1-t} g_{m}(x, t) \mathrm{d} t, \quad g_{m}(x, t):=\sum_{k=0}^{m} \frac{(x)_{k}(-x)_{m-k}}{k!(m-k)!} t^{k},
> $$
>
> where the function $g_{m}(x, t)$ can be expressed as regularized Gauss hypergeometric functions
>
> $$
> g_{m}(x, t)=(-1)^{m} \frac{\Gamma(1+x)}{m!}{ }_{2} \tilde{\mathrm{~F}}_{1}\left(\begin{array}{c}
> -m, x \\
> 1+x-m
> \end{array} ; t\right)=(-1)^{m} \frac{\Gamma(1+x)}{m!}(1-t){ }_{2} \tilde{\mathrm{~F}}_{1}\left(\begin{array}{c}
> 1-m, 1+x \\
> 1+x-m
> \end{array} ; t\right) .
> $$
>
> Substituting the series expansion of $g_{m}(x, t)$ we have (for $x-m$ not a negative integer)
>
> $$
> \begin{aligned}
> f_{m}(x) & =(-1)^{m} \frac{\Gamma(1+x)}{m!} \sum_{k=0}^{m-1} \frac{(1-m)_{k}(1+x)_{k}}{\Gamma(1+x-m+k) k!} \int_{0}^{1}\left(t^{k}-t^{k+x-1}\right) \mathrm{d} t \\
> & =(-1)^{m} \frac{\Gamma(1+x)}{m!} \sum_{k=0}^{m-1} \frac{(1-m)_{k}(1+x)_{k}}{\Gamma(1+x-m+k) k!} \frac{1}{k+1}-(-1)^{m} \frac{\Gamma(1+x)}{m!} \sum_{k=0}^{m-1} \frac{(1-m)_{k}(1+x)_{k}}{\Gamma(1+x-m+k) k!} \frac{1}{k+x} \\
> & =(-1)^{m} \frac{1}{m!(-m)} \sum_{k=1}^{m} \frac{(-m)_{k}}{\Gamma(x-m+k) k!}-(-1)^{m} \frac{1}{m!} \sum_{k=0}^{m-1} \frac{(1-m)_{k}}{\Gamma(1+x-m+k) k!} \\
> & =(-1)^{m} \frac{1}{m!(-m)} \frac{\Gamma(x)}{\Gamma(x-m)} \sum_{k=1}^{m} \frac{(-m)_{k}(x)_{k}}{(x-m)_{k} k!}-(-1)^{m} \frac{1}{m!} \frac{\Gamma(x)}{\Gamma(x+1-m)} \sum_{k=0}^{m-1} \frac{(1-m)_{k}(x)_{k}}{(x+1-m)_{k} k!} \\
> & =(-1)^{m} \frac{1}{m!(-m)} \frac{\Gamma(x)}{\Gamma(x-m)}\left({ }_{2} \mathrm{~F}_{1}(-m, x ; 1)-1\right)-(-1)^{m} \frac{1}{m!} \frac{\Gamma(x)}{\Gamma(x+1-m)}{ }_{2} \mathrm{~F}_{1}\left(\begin{array}{c}
> 1-m, x \\
> x+1-m
> \end{array} ; 1\right) .
> \end{aligned}
> $$
>
> Using the Chu-Vandermonde Identity \[1, Eq. 15.4.24\] ${ }_{2} \mathrm{~F}_{1}(-\underset{c}{n}, b ; 1)=(c-b)_{n} /(c)_{n}$, we obtain
>
> $$
> \begin{aligned}
> f_{m}(x) & =(-1)^{m} \frac{1}{m!(-m)} \frac{\Gamma(x)}{\Gamma(x-m)}\left[\frac{(-m)_{m}}{(x-m)_{m}}-1\right]-(-1)^{m} \frac{1}{m!} \frac{\Gamma(x)}{\Gamma(x+1-m)} \frac{(1-m)_{m-1}}{(x+1-m)_{m-1}} \\
> & =(-1)^{m} \frac{1}{m!(-m)} \frac{\Gamma(x)}{\Gamma(x-m)}\left[(-1)^{m} m!\frac{\Gamma(x-m)}{\Gamma(x)}-1\right]-\frac{1}{(-m)} \\
> & =(-1)^{m} \frac{1}{m!m} \frac{\Gamma(x)}{\Gamma(x-m)}=\frac{1}{m!m} \frac{(-1)^{m}}{(x)_{-m}}=\frac{(1-x)_{m}}{m!} \frac{1}{m},
> \end{aligned}
> $$
>
> where in the last line we used properties of the Pochhammer symbol (see, for example, \[37, Appendix II.2\]. Since $f_{m}(x)$ is, in fact, analytic in $\mathbb{C}$ with poles at negative integers due to the digamma function (the singularity at 0 can be removed), the identity
>
> $$
> f_{m}(x)=\frac{(1-x)_{m}}{m!m}
> $$
>
> can be extended to $\mathbb{C} \backslash\{-1,-2,-3, \ldots\}$ by analytic continuation. $\square$



**Lemma 7**. Let $d \geq 1$. For $\mathbf{x} \in \mathbb{S}^{d}$ and $0<\rho<2$

$$
\begin{aligned}
\int_{\mathbb{S}^{d} \backslash C(\mathbf{x}, \rho)}|\mathbf{x}-\mathbf{y}|^{-d} \mathrm{~d} \sigma_{d}(\mathbf{y})= & \frac{\omega_{d-1}}{\omega_{d}}(-\log \rho)-\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}}[\psi(d / 2)-\psi(1)-2 \log 2] \\
& -\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}} \sum_{m=1}^{\infty} \frac{(1-d / 2)_{m}}{m!m}\left(\frac{\rho}{2}\right)^{2 m},
\end{aligned}
$$

where the series terminates after finitely many terms if $d$ is even.

> [!proof]- Proof
> Writing $|\mathbf{x}-\mathbf{y}|^{-d}=[2(1-t)]^{-d / 2}$ with $t=\langle\mathbf{x}, \mathbf{y}\rangle$ and using the substitution $1+t=$ $2\left(1-\rho^{2} / 4\right) u$ the integral can be expressed as a hypergeometric function as in the proof of Lemma 5:
>
> $$
> \begin{aligned}
> \int_{\mathbb{S}^{d} \backslash C(\mathbf{x}, \rho)}|\mathbf{x}-\mathbf{y}|^{-d} \mathrm{~d} \sigma_{d}(\mathbf{y}) & =\frac{\omega_{d-1}}{\omega_{d}} \int_{-1}^{1-\rho^{2} / 2}[2(1-t)]^{-d / 2}\left(1-t^{2}\right)^{d / 2-1} \mathrm{~d} t \\
> & =\frac{\omega_{d-1}}{\omega_{d}} 2^{-d / 2} \int_{-1}^{1-\rho^{2} / 2}(1-t)^{-1}(1+t)^{d / 2-1} \mathrm{~d} t \\
> & =\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}}\left(1-\rho^{2} / 4\right)^{d / 2} \int_{0}^{1} u^{d / 2-1}(1-u)^{1-1}\left[1-\left(1-\rho^{2} / 4\right) u\right]^{-1} \mathrm{~d} u \\
> & =\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}}\left(1-\rho^{2} / 4\right)^{d / 2} \Gamma(d / 2) \Gamma(1){ }_{2} \tilde{\mathrm{~F}}_{1}(1, d / 2 \\
> 1+d / 2 & \left.; 1-\rho^{2} / 4\right)
> \end{aligned}
> $$
>
> The linear transformation \[1, Eq. 15.8.10\] applied to the hypergeometric function above gives
>
> $$
> \begin{aligned}
> & \int_{\mathbb{S}^{d} \backslash C(\mathbf{x}, \rho)}|\mathbf{x}-\mathbf{y}|^{-d} \mathrm{~d} \sigma_{d}(\mathbf{y}) \\
> & =-\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}}\left(1-\rho^{2} / 4\right)^{d / 2} \sum_{k=0}^{\infty} \frac{(1)_{k}(d / 2)_{k}}{k!k!}(\rho / 2)^{2 k}[2 \log (\rho / 2)+\psi(k+d / 2)-\psi(k+1)] \\
> & =-\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}}\left(1-\rho^{2} / 4\right)^{d / 2}\left\{2\left(\log \frac{\rho}{2}\right) \sum_{k=0}^{\infty} \frac{(d / 2)_{k}}{k!}\left(\frac{\rho}{2}\right)^{2 k}+\sum_{k=0}^{\infty} \frac{(d / 2)_{k}}{k!}[\psi(k+d / 2)-\psi(k+1)]\left(\frac{\rho}{2}\right)^{2 k}\right\} \\
> & =\frac{\omega_{d-1}}{\omega_{d}}(-\log \rho)+\frac{\omega_{d-1}}{\omega_{d}} \log 2-\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}}\left(1-\rho^{2} / 4\right)^{d / 2} \sum_{k=0}^{\infty} \frac{(d / 2)_{k}}{k!}[\psi(k+d / 2)-\psi(k+1)]\left(\frac{\rho}{2}\right)^{2 k} .
> \end{aligned}
> $$
>
> The binomial expansion of the factor $\left(1-\rho^{2} / 4\right)^{d / 2}$ is absolutely convergent for $0 \leq \rho<2$ as is the infinite series above. This gives
>
> $$
> \begin{aligned}
> & \left(1-\rho^{2} / 4\right)^{d / 2} \sum_{k=0}^{\infty} \frac{(d / 2)_{k}}{k!}[\psi(k+d / 2)-\psi(k+1)]\left(\frac{\rho}{2}\right)^{2 k} \\
> & \quad=\sum_{k=0}^{\infty} \sum_{n=0}^{\infty} \frac{(d / 2)_{k}}{k!}[\psi(k+d / 2)-\psi(k+1)] \frac{(-d / 2)_{n}}{n!}\left(\frac{\rho}{2}\right)^{2 k+2 n}=\sum_{m=0}^{\infty} b_{m}(d)\left(\frac{\rho}{2}\right)^{2 m} .
> \end{aligned}
> $$
>
> where
>
> $$
> b_{m}(d):=\sum_{k=0}^{m} \frac{(d / 2)_{k}(-d / 2)_{m-k}}{k!(m-k)!}[\psi(k+d / 2)-\psi(k+1)],
> $$
>
> Then $b_{0}(d)=\psi(d / 2)-\psi(1)$ and, by Lemma 6,
>
> $$
> b_{m}(d)=\frac{(1-d / 2)_{m}}{m!m}, \quad m \geq 1 .
> $$
>
> Thus, we obtain
>
> $$
> \begin{aligned}
> \int_{\mathbb{S}^{d} \backslash C(\mathbf{x}, \rho)}|\mathbf{x}-\mathbf{y}|^{-d} \mathrm{~d} \sigma_{d}(\mathbf{y}) & =\frac{\omega_{d-1}}{\omega_{d}}(-\log \rho)+\frac{\omega_{d-1}}{\omega_{d}} \log 2 \\
> & -\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}}\left\{\psi(d / 2)-\psi(1)+\sum_{m=1}^{\infty} \frac{(1-d / 2)_{m}}{m!m}\left(\frac{\rho}{2}\right)^{2 m}\right\} .
> \end{aligned}
> $$
>
> $\square$



> [!proof]- Proof of upper bound in Proposition 3
> A closer inspection of the second part of the proof of Theorem 3 in \[27\] gives almost (up to a $\log \log N$ factor) the correct order of the second term. Let $X_{N}^{*}=\left\{\mathbf{x}_{1}^{*}, \ldots, \mathbf{x}_{N}^{*}\right\}$ be an optimal $d$-energy configuration on $\mathbb{S}^{d}$. For $r>0$ consider
>
> $$
> D_{k}(r):=\mathbb{S}^{d} \backslash C\left(\mathbf{x}_{k}^{*}, r N^{-1 / d}\right), \quad k=1, \ldots, N, \quad D(r):=\bigcap_{k=1}^{N} D_{k}(r) .
> $$
>
> Since $X_{N}^{*}$ is a minimal $d$-energy configuration, for each $j=1, \ldots, N$ the function
>
> $$
> U_{j}(\mathbf{x}):=\sum_{k: k \neq j} \frac{1}{\left|\mathbf{x}_{k}^{*}-\mathbf{x}\right|^{d}}, \quad \mathbf{x} \in \mathbb{S}^{d} \backslash\left(X_{N}^{*} \backslash\left\{\mathbf{x}_{j}^{*}\right\}\right),
> $$
>
> attains its minimum at $\mathbf{x}_{j}^{*}$. By Lemma 7 and for $\rho=r N^{-1 / d}(0<\rho<2)$ we get
>
> $$
> \begin{aligned}
> \sigma_{d}(D(r)) U_{j}\left(\mathbf{x}_{j}\right) \leq & \int_{D(r)} U_{j}(\mathbf{x}) \mathrm{d} \sigma_{d}(\mathbf{x}) \leq \sum_{k: k \neq j} \int_{D_{k}(r)} \frac{1}{\left|\mathbf{x}_{k}^{*}-\mathbf{x}\right|^{d}} \mathrm{~d} \sigma_{d}(\mathbf{x}) \\
> = & (N-1)\left\{\frac{\omega_{d-1}}{\omega_{d}}\left(-\log \left(r N^{-1 / d}\right)\right)-\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}}[\psi(d / 2)-\psi(1)-2 \log 2]\right. \\
> & \left.-\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}} \sum_{m=1}^{\infty} \frac{(1-d / 2)_{m}}{m!}\left(\frac{r N^{-1 / d}}{2}\right)^{2 m}\right\} .
> \end{aligned}
> $$
>
> Hence,
>
> $$
> \begin{aligned}
> \mathcal{E}_{d}\left(\mathbb{S}^{d} ; N\right)=\sum_{j=1}^{N} U_{j}\left(\mathbf{x}_{j}^{*}\right) \leq & \frac{N(N-1)}{\sigma_{d}(D(r))}\left\{\frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}} \log N+\frac{\omega_{d-1}}{\omega_{d}}(-\log r)-\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}}[\psi(d / 2)-\psi(1)-2 \log 2]\right. \\
> & \left.-\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}} \sum_{m=1}^{\infty} \frac{(-d / 2)_{m}}{(m-1)!}\left(\frac{1}{m}-\frac{2}{d}\right)\left(\frac{r N^{-1 / d}}{2}\right)^{2 m}\right\} .
> \end{aligned}
> $$
>
> Subtracting off the dominant term of the asymptotic expansion, we obtain
>
> $$
> \begin{aligned}
> & \mathcal{E}_{d}\left(\mathbb{S}^{d} ; N\right)-\frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}} N^{2} \log N \leq \frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}} \frac{1-\sigma_{d}(D(r))-1 / N}{\sigma_{d}(D(r))} N^{2} \log N+\frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}} \frac{N(N-1)}{\sigma_{d}(D(r))}\left(-\log r^{d}\right) \\
> & \quad-\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}}[\psi(d / 2)-\psi(1)-2 \log 2] \frac{N(N-1)}{\sigma_{d}(D(r))}-\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}} \frac{N(N-1)}{\sigma_{d}(D(r))} \sum_{m=1}^{\infty} \frac{(-d / 2)_{m}}{(m-1)!}\left(\frac{1}{m}-\frac{2}{d}\right)\left(\frac{r N^{-1 / d}}{2}\right)^{2 m}
> \end{aligned}
> $$
>
> Using Lemma 5 in the trivial bound (recall $\rho=r N^{-1 / d}$ )
>
> $$
> \sigma_{d}(D(r)) \geq 1-N \sigma_{d}\left(C\left(\mathbf{x}_{1}^{*}, r N^{-1 / d}\right)\right)=1-\frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}} r^{d}{ }_{2} \mathrm{~F}_{1}\left(\begin{array}{c}
> 1-d / 2, d / 2 \\
> 1+d / 2
> \end{array} ; r^{2} N^{-2 / d} / 4\right)
> $$
>
> gives
>
> $$
> \left[1-\sigma_{d}(D(r))\right] \log N \leq \frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}} r^{d} \log N{ }_{2} \mathrm{~F}_{1}\left(\begin{array}{c}
> 1-d / 2, d / 2 \\
> 1+d / 2
> \end{array} ; r^{2} N^{-2 / d} / 4\right) .
> $$
>
> Choosing $r^{d}=1 / \log N$, we arrive at the result. $\square$



> [!proof]- Proof of Proposition 4
> We follow the Proof of Proposition 3, now for the kernel $K_{\varepsilon}(s ; t):=$ $(2-2 t+\varepsilon)^{-s / 2}$ which is positive definite in the sense of Schoenberg \[40\] with the expansion $K_{\varepsilon}(s ; t)=\sum_{n=0}^{\infty} a_{n}(s ; \varepsilon) P_{n}^{d}(t)$. (The positivity of the coefficients $a_{n}(s ; \varepsilon)$ can be seen by applying Rodrigues formula (see \[34\]) and integration by parts $n$ times.) We have
>
> $$
> E_{s}\left(X_{N}\right) \geq a_{0}(s ; \varepsilon) N^{2}-K_{\varepsilon}(s ; 1) N=a_{0}(s ; \varepsilon) N^{2}-\varepsilon^{-s / 2} N,
> $$
>
> where the coefficient $a_{0}(s ; \varepsilon)$ can be expressed in terms of a regularized Gauss hypergeomtric function
>
> $$
> \begin{aligned}
> a_{0}(s ; \varepsilon) & =\frac{\omega_{d-1}}{\omega_{d}} \int_{-1}^{1}(2-2 t+\varepsilon)^{-s / 2}\left(1-t^{2}\right)^{d / 2-1} \mathrm{~d} t \\
> & =2^{d-s-1} \frac{\omega_{d-1}}{\omega_{d}}(1+\varepsilon / 4)^{-s / 2} \int_{0}^{1} u^{d / 2-1}(1-u)^{d / 2-1}\left(1-\frac{1}{1+\varepsilon / 4} u\right)^{-s / 2} \mathrm{~d} u \\
> & =2^{d-s-1} \frac{\omega_{d-1}}{\omega_{d}} \Gamma(d / 2) \Gamma(d / 2)(1+\varepsilon / 4)^{-s / 2}{ }_{2} \tilde{\mathrm{~F}}_{1}\left(\begin{array}{c}
> s / 2, d / 2 \\
> d
> \end{array} ; \frac{1}{1+\varepsilon / 4}\right) .
> \end{aligned}
> $$
>
> For $(s-d) / 2$ not an integer we can do asymptotic analysis by applying the linear transformation \[1, Eq. 15.8.5\], that is
>
> $$
> \begin{aligned}
> { }_{2} \tilde{\mathrm{~F}}_{1}\left(s / 2, d / 2 ; \frac{1}{d} ; \frac{\pi}{1+\varepsilon / 4}\right)= & \frac{(1+\varepsilon / 4)^{s / 2}}{\sin [\pi(d-s) / 2]}\left\{\frac{{ }^{2} \tilde{\mathrm{~F}}_{1}(s / 2,1-d+s / 2}{\Gamma(d-s / 2) \Gamma(d / 2)} ;-\frac{\varepsilon}{4}\right) \\
> & \left.-\frac{[(\varepsilon / 4) /(1+\varepsilon / 4)]^{(d-s) / 2}(1+\varepsilon / 4)^{d-s / 2}}{\Gamma(s / 2) \Gamma(d / 2)}{ }_{2} \tilde{\mathrm{~F}}_{1}\left(\begin{array}{c}
> d-s / 2,1-s / 2 \\
> 1-(s-d) / 2
> \end{array} ;-\frac{\varepsilon}{4}\right)\right\},
> \end{aligned}
> $$
>
> which, after simplifications and application of the last transformation in \[1, Eq.s 15.8.1\], yields
>
> $$
> \begin{aligned}
> a_{0}(s ; \varepsilon)= & V_{s}\left(\mathbb{S}^{d}\right) \frac{1}{\Gamma((d-s) / 2)} \frac{\pi}{\sin [\pi(d-s) / 2]}{ }_{2} \tilde{\mathrm{~F}}_{1}\left(\begin{array}{c}
> s / 2,1-d+s / 2 \\
> 1+(s-d) / 2
> \end{array} ;-\frac{\varepsilon}{4}\right) \\
> & -2^{d-1-s} \frac{\omega_{d-1}}{\omega_{d}} \frac{\Gamma(d / 2)}{\Gamma(s / 2)} \frac{\pi}{\sin [\pi(d-s) / 2]}\left(\frac{\varepsilon}{4}\right)^{(d-s) / 2}{ }_{2} \tilde{\mathrm{~F}}_{1}\left(\begin{array}{c}
> 1-d / 2, d / 2 \\
> 1-(s-d) / 2
> \end{array} ;-\frac{\varepsilon}{4}\right) .
> \end{aligned}
> $$
>
> Changing to Gauss hypergeometric functions shows that
>
> $$
> \begin{aligned}
> a_{0}(s ; \varepsilon)= & 2^{d-1-s} \frac{\omega_{d-1}}{\omega_{d}} \frac{\Gamma(d / 2)}{\Gamma(s / 2)} \frac{\pi}{\sin [\pi(s-d) / 2]} \frac{1}{\Gamma(1-(s-d) / 2)}\left(\frac{\varepsilon}{4}\right)^{(d-s) / 2}{ }_{2} \mathrm{~F}_{1}\left(\begin{array}{c}
> 1-d / 2, d / 2 \\
> 1-(s-d) / 2
> \end{array} ;-\frac{\varepsilon}{4}\right) \\
> & +V_{s}\left(\mathbb{S}^{d}\right) \frac{1}{\Gamma((d-s) / 2)} \frac{1}{\Gamma(1-(d-s) / 2)} \frac{\pi}{\sin [\pi(d-s) / 2]}{ }_{2} \mathrm{~F}_{1}\left(\begin{array}{c}
> s / 2,1-d+s / 2 \\
> 1+(s-d) / 2
> \end{array} ;-\frac{\varepsilon}{4}\right) .
> \end{aligned}
> $$
>
> Application of the reflection formula for the gamma function \[1, Eq.s 5.5.3\] and the substitution $\varepsilon / 4=a^{2 /(d-s)} N^{-2 / d}$ gives
>
> $$
> \begin{aligned}
> a_{0}(s ; \varepsilon)= & 2^{d-1-s} \frac{\omega_{d-1}}{\omega_{d}} \frac{\Gamma(d / 2) \Gamma((s-d) / 2)}{\Gamma(s / 2)} a N^{-1+s / d}{ }_{2} \mathrm{~F}_{1}\left(\begin{array}{c}
> 1-d / 2, d / 2 \\
> 1-(s-d) / 2
> \end{array} ;-a^{2 /(d-s)} N^{-2 / d}\right) \\
> & +V_{s}\left(\mathbb{S}^{d}\right){ }_{2} \mathrm{~F}_{1}\left(\begin{array}{c}
> s / 2,1-d+s / 2 \\
> 1+(s-d) / 2
> \end{array} ;-a^{2 /(d-s)} N^{-2 / d}\right) .
> \end{aligned}
> $$
>
> Note that the first hypergeometric function above is a polynomial if $d$ is even and reduces to 1 if $d=2$. Hence, using the series expansion of a hypergeometric function,
>
> $$
> \mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right) \geq f(s, d ; a) N^{1+s / d}+V_{s}\left(\mathbb{S}^{d}\right) N^{2}+\mathcal{O}\left(N^{1+s / d-2 / d}\right) \quad \text { as } N \rightarrow \infty,
> $$
>
> where the function $f(s, d ; a):=c a-2^{-s} a^{s /(s-d)}$ with (cf. (18))
>
> $$
> c=c_{s, d}=2^{d-1-s} \frac{\omega_{d-1}}{\omega_{d}} \frac{\Gamma(d / 2) \Gamma((s-d) / 2)}{\Gamma(s / 2)}=2^{d-1-s} \frac{\Gamma((d+1) / 2) \Gamma((s-d) / 2)}{\sqrt{\pi} \Gamma(s / 2)}
> $$
>
> has a unique maximum at $a^{*}=\left[2^{s} c(s-d) / s\right]^{(s-d) / d}$ with value
>
> $$
> \begin{aligned}
> A_{s, d}: & =f\left(s, d ; a^{*}\right)=c\left[2^{s} c(s-d) / s\right]^{s / d-1}-2^{-s}\left[2^{s} c(s-d) / s\right]^{s / d}=\frac{d}{s-d}\left[2^{s-d} \frac{s-d}{s} c\right]^{s / d} \\
> & =\frac{d}{s-d}\left[\frac{1}{2} \frac{\Gamma((d+1) / 2) \Gamma(1+(s-d) / 2)}{\sqrt{\pi} \Gamma(1+s / 2)}\right]^{s / d} .
> \end{aligned}
> $$
>
> $\square$



For the proof of Proposition 5 we need the following auxiliary result.

**Lemma 8**. Let $d \geq 1$ and $s>d$ and $(s-d) / 2$ not an integer. For $\mathbf{x} \in \mathbb{S}^{d}$ and $0<\rho<2$ we have

$$
\int_{\mathbb{S}^{d} \backslash C(\mathbf{x}, \rho)}|\mathbf{x}-\mathbf{y}|^{-s} \mathrm{~d} \sigma_{d}(\mathbf{y})=V_{s}\left(\mathbb{S}^{d}\right)+\frac{2^{d-s}}{s-d} \frac{\omega_{d-1}}{\omega_{d}}(\rho / 2)^{d-s}{ }_{2} \mathrm{~F}_{1}\left(\begin{array}{c}
1-d / 2,(d-s) / 2 \\
1-(s-d) / 2
\end{array} ; \frac{\rho^{2}}{4}\right) .
$$

> [!proof]- Proof
> Similar as in the proof of Lemma 7 we obtain
>
> $$
> \begin{aligned}
> \int_{\mathbb{S}^{d} \backslash C(\mathbf{x}, \rho)} & |\mathbf{x}-\mathbf{y}|^{-s} \mathrm{~d} \sigma_{d}(\mathbf{y})=\frac{\omega_{d-1}}{\omega_{d}} \int_{-1}^{1-\rho^{2} / 2}[2(1-t)]^{-s / 2}\left(1-t^{2}\right)^{d / 2-1} \mathrm{~d} t \\
> = & \frac{\omega_{d-1}}{\omega_{d}} 2^{-s / 2} \int_{-1}^{1-\rho^{2} / 2}(1-t)^{(d-s) / 2-1}(1+t)^{d / 2-1} \mathrm{~d} t \\
> = & 2^{d-1-s} \frac{\omega_{d-1}}{\omega_{d}}\left(1-\rho^{2} / 4\right)^{d / 2} \int_{0}^{1} u^{d / 2-1}(1-u)^{1-1}\left[1-\left(1-\rho^{2} / 4\right) u\right]^{(d-s) / 2-1} \mathrm{~d} u \\
> = & 2^{d-1-s} \frac{\omega_{d-1}}{\omega_{d}}\left(1-\rho^{2} / 4\right)^{d / 2} \Gamma(d / 2) \Gamma(1)_{2} \tilde{\mathrm{~F}}_{1}\left(\begin{array}{c}
> 1+(s-d) / 2, d / 2 \\
> 1+d / 2
> \end{array} ; 1-\rho^{2} / 4\right),
> \end{aligned}
> $$
>
> for $(s-d) / 2$ not a positive integer we can apply the linear transformation \[1, Eq. 15.8.4\],
>
> $$
> \begin{aligned}
> = & 2^{d-1-s} \frac{\omega_{d-1}}{\omega_{d}}\left(1-\rho^{2} / 4\right)^{d / 2} \frac{\pi}{\sin [\pi(d-s) / 2]}\left\{\frac{\Gamma(d / 2) \Gamma(1)}{\Gamma(d-s / 2) \Gamma(1)}{ }_{2} \tilde{\mathrm{~F}}_{1}\left(\begin{array}{c}
> 1+(s-d) / 2, d / 2 \\
> 1+(s-d) / 2
> \end{array} ; \frac{\rho^{2}}{4}\right)\right. \\
> & \left.-\frac{\Gamma(d / 2) \Gamma(1)}{\Gamma(1+(s-d) / 2) \Gamma(d / 2)}\left(\rho^{2} / 4\right)^{(d-s) / 2}{ }_{2} \tilde{\mathrm{~F}}_{1}\left(\begin{array}{c}
> d-s / 2,1 \\
> 1-(s-d) / 2
> \end{array} ; \frac{\rho^{2}}{4}\right)\right\},
> \end{aligned}
> $$
>
> where the first regularized hypergeometric function can be evaluated using \[1, Eq. 15.4.6\] and the second can be transformed by the last linear transformation in \[1, Eq. 15.8.1\],
>
> $$
> \begin{aligned}
> = & 2^{d-1-s} \frac{\omega_{d-1}}{\omega_{d}}\left(1-\rho^{2} / 4\right)^{d / 2} \frac{\pi}{\sin [\pi(d-s) / 2]}\left\{\frac{\Gamma(d / 2)}{\Gamma(d-s / 2) \Gamma(1+(s-d) / 2)}\left(1-\rho^{2} / 4\right)^{-d / 2}\right. \\
> & \left.-\frac{1}{\Gamma(1+(s-d) / 2)}\left(\rho^{2} / 4\right)^{(d-s) / 2}\left(1-\rho^{2} / 4\right)^{-d / 2}{ }_{2} \tilde{\mathrm{~F}}_{1}\left(\begin{array}{c}
> 1-d / 2,(d-s) / 2 \\
> 1-(s-d) / 2
> \end{array} ; \frac{\rho^{2}}{4}\right)\right\} \\
> = & 2^{d-1-s \frac{\omega_{d-1}}{\omega_{d}} \frac{\Gamma(d / 2)}{\Gamma(d-s / 2)} \frac{\pi}{\sin [\pi(d-s) / 2]} \frac{1}{\Gamma(1-(d-s) / 2)}} \\
> & -2^{d-1-s} \frac{\omega_{d-1}}{\omega_{d}} \frac{\pi}{\sin [\pi(d-s) / 2]} \frac{1}{\Gamma(1+(s-d) / 2)}(\rho / 2)^{d-s}{ }_{2} \tilde{\mathrm{~F}}_{1}\left(\begin{array}{c}
> 1-d / 2,(d-s) / 2 \\
> 1-(s-d) / 2
> \end{array} ; \frac{\rho^{2}}{4}\right),
> \end{aligned}
> $$
>
> after changing to a non-regularized hypergeometric function and using the reflection formula for the gamma function,
>
> $$
> =2^{d-1-s} \frac{\omega_{d-1}}{\omega_{d}} \frac{\Gamma(d / 2) \Gamma((d-s) / 2)}{\Gamma(d-s / 2)}+\frac{2^{d-s}}{s-d} \frac{\omega_{d-1}}{\omega_{d}}(\rho / 2)^{d-s}{ }_{2} \mathrm{~F}_{1}\left(\begin{array}{c}
> 1-d / 2,(d-s) / 2 \\
> 1-(s-d) / 2
> \end{array} ; \frac{\rho^{2}}{4}\right) .
> $$
>
> The substitution $\omega_{d-1} / \omega_{d}=\Gamma((d+1) / 2) /[\sqrt{\pi} \Gamma(d / 2)]$ (cf. (18)) shows that the first term is $V_{s}\left(\mathbb{S}^{d}\right)$ by Eq. (10). The result follows. $\square$



> [!proof]- Proof of Proposition 5
> We follow the proof of the upper bound in Proposition 3. Since $X_{N}^{*}$ is a minimal $s$-energy configuration, for each $j=1, \ldots, N$ the function
>
> $$
> U_{j}(\mathbf{x}):=\sum_{k: k \neq j} \frac{1}{\left|\mathbf{x}_{k}^{*}-\mathbf{x}\right|^{s}}, \quad \mathbf{x} \in \mathbb{S}^{d} \backslash\left(X_{N}^{*} \backslash\left\{\mathbf{x}_{j}^{*}\right\}\right),
> $$
>
> attains its minimum at $\mathbf{x}_{j}^{*}$. By Lemma 8 with $\rho=r N^{-1 / d}(0<\rho<2)$ we get
>
> $$
> \begin{aligned}
> \sigma_{d}(D(r)) U_{j}\left(\mathbf{x}_{j}\right) & \leq \int_{D(r)} U_{j}(\mathbf{x}) \mathrm{d} \sigma_{d}(\mathbf{x}) \leq \sum_{k: k \neq j} \int_{D_{k}(r)} \frac{1}{\left|\mathbf{x}_{k}^{*}-\mathbf{x}\right|^{s}} \mathrm{~d} \sigma_{d}(\mathbf{x}) \\
> & =(N-1)\left\{V_{s}\left(\mathbb{S}^{d}\right)+\frac{1}{s-d} \frac{\omega_{d-1}}{\omega_{d}} r^{d-s} N^{-1+s / d}{ }_{2} \mathrm{~F}_{1}\left(\begin{array}{c}
> 1-d / 2,(d-s) / 2 \\
> 1-(s-d) / 2
> \end{array} ; \frac{r^{2}}{4} N^{-2 / d}\right)\right\} .
> \end{aligned}
> $$
>
> Hence
>
> $$
> \begin{aligned}
> \sigma_{d}(D(r)) \mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right) & \leq N^{2}\left\{V_{s}\left(\mathbb{S}^{d}\right)+\frac{1}{s-d} \frac{\omega_{d-1}}{\omega_{d}} r^{d-s} N^{-1+s / d}{ }_{2} \mathrm{~F}_{1}\left(\begin{array}{c}
> 1-d / 2,(d-s) / 2 \\
> 1-(s-d) / 2
> \end{array} ; \frac{r^{2}}{4} N^{-2 / d}\right)\right\} \\
> & =\frac{1}{s-d} \frac{\omega_{d-1}}{\omega_{d}} r^{d-s} N^{1+s / d}+V_{s}\left(\mathbb{S}^{d}\right) N^{2}+\mathcal{O}\left(r^{2+d-s} N^{1+s / d-2 / d}\right)
> \end{aligned}
> $$
>
> By relations (19) and (36), we have
>
> $$
> \sigma_{d}(D(r)) \mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right) \geq\left(1-\frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}} r^{d}\right) \mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right)+\mathcal{O}\left(r^{2+d} N^{1+s / d-2 / d}\right) .
> $$
>
> Note, that for $d=2$ the hypergeometric function in (36) reduces to one and the $\mathcal{O}$ (.)-term above disappears. Hence
>
> $$
> \mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right) \leq \frac{1}{s-d} \frac{\omega_{d-1}}{\omega_{d}} \frac{r^{d-s}}{1-\frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}} r^{d}} N^{1+s / d}+\frac{V_{s}\left(\mathbb{S}^{d}\right)}{1-\frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}} r^{d}} N^{2}+\mathcal{O}\left(r^{2+d-s} N^{1+s / d-2 / d}\right) .
> $$
>
> The function $h(r)=r^{d-s} /\left(1-c r^{d}\right)$ (where $c=(1 / d)\left(\omega_{d-1} / \omega_{d}\right)$ ) has a single minimum in the interval $(0, \infty)$ at $r^{*}=c^{-1 / d}(1-d / s)^{1 / d}$ with value $h\left(r^{*}\right)=(s / d) c^{-1+s / d}(1-d / s)^{1-s / d}$, where $1-c r^{d}=d / s>0$. The result follows. $\square$



## 7. Motivations for conjectures

Motivation for Conjecture 4. Suppose Conjecture 3 holds. Proceeding formally, we obtain

$$
\mathcal{E}_{\log }\left(\mathbb{S}^{d} ; N\right)=\left.\frac{\mathrm{d}}{\mathrm{~d} s} \mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right)\right|_{s \rightarrow 0^{+}}=\left.\frac{\mathrm{d}}{\mathrm{~d} s}\left[V_{s}\left(\mathbb{S}^{d}\right) N^{2}+\left(\frac{\left|\Lambda_{d}\right|}{\omega_{d}}\right)^{s / d} \zeta_{\Lambda_{d}}(s) N^{1+s / d}\right]\right|_{s \rightarrow 0^{+}}+\Delta\left(\mathbb{S}^{d} ; N\right),
$$

where

$$
\Delta\left(\mathbb{S}^{d} ; N\right)=\lim _{s \rightarrow 0^{+}} \frac{1}{s}\left[\mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right)-V_{s}\left(\mathbb{S}^{d}\right) N^{2}-\left(\frac{\left|\Lambda_{d}\right|}{\omega_{d}}\right)^{s / d} \zeta_{\Lambda_{d}}(s) N^{1+s / d}\right] .
$$

Assuming the limit exists and that $\Delta\left(\mathbb{S}^{d} ; N\right)=o(N)$ as $N \rightarrow \infty$, we have

$$
\begin{aligned}
\mathcal{E}_{\log }\left(\mathbb{S}^{d} ; N\right) & =\left.\frac{\mathrm{d}}{\mathrm{~d} s}\left[V_{s}\left(\mathbb{S}^{d}\right) N^{2}+\left(\frac{\left|\Lambda_{d}\right|}{\omega_{d}}\right)^{s / d} \zeta_{\Lambda_{d}}(s) N^{1+s / d}\right]\right|_{s \rightarrow 0^{+}}+o(N), \\
& =V_{\log }\left(\mathbb{S}^{d}\right) N^{2}+\zeta_{\Lambda_{d}}(0) \frac{1}{d} N \log N+\left[\zeta_{\Lambda_{d}}^{\prime}(0)+\frac{\zeta_{\Lambda_{d}}(0)}{d} \log \left(\frac{\left|\Lambda_{d}\right|}{\omega_{d}}\right)\right] N+o(N), \\
& =V_{\log }\left(\mathbb{S}^{d}\right) N^{2}-\frac{1}{d} N \log N+\left[\zeta_{\Lambda_{d}}^{\prime}(0)-\frac{1}{d} \log \left(\frac{\left|\Lambda_{d}\right|}{\omega_{d}}\right)\right] N+o(N), \\
& =V_{\log }\left(\mathbb{S}^{d}\right) N^{2}-\frac{1}{d} N \log N+C_{\log , d} N+o(N) \quad \text { as } N \rightarrow \infty,
\end{aligned}
$$

where (cf. (3) and (10)) we used

$$
\left.\frac{\mathrm{d}}{\mathrm{~d} s} V_{s}\left(\mathbb{S}^{d}\right)\right|_{s \rightarrow 0^{+}}=\left.\frac{\mathrm{d}}{\mathrm{~d} s}\left[2^{d-s-1} \frac{\Gamma((d+1) / 2) \Gamma((d-s) / 2)}{\sqrt{\pi} \Gamma(d-s / 2)}\right]\right|_{s \rightarrow 0^{+}}=\log \frac{1}{2}+\frac{1}{2}[\psi(d)-\psi(d / 2)]=V_{\log }\left(\mathbb{S}^{d}\right),
$$

and also used the fact that $\zeta_{\Lambda}(0)=-1$ holds for any lattice $\Lambda$ (cf. \[46\]). Using Proposition 6 in the appendix and $\left|\Lambda_{2}\right|=\sqrt{3} / 2$ (for the hexagonal lattice with unit length edges), we obtain

$$
C_{\log , 2}=\zeta_{\Lambda_{2}}^{\prime}(0)-\frac{1}{2} \log \frac{\sqrt{3}}{8 \pi}=\log (2 \pi)-\frac{\log 3}{4}-3 \log \Gamma(1 / 3)-\frac{1}{2} \log \frac{\sqrt{3}}{8 \pi}=2 \log 2+\frac{1}{2} \log \frac{2}{3}+3 \log \frac{\sqrt{\pi}}{\Gamma(1 / 3)} .
$$

$\square$

Motivation for Conjecture 5. We first remark that $V_{s}\left(\mathbb{S}^{d}\right)$ has a simple pole at $s=d$ with

$$
V_{s}\left(\mathbb{S}^{d}\right)=\frac{a_{-1, d}}{s-d}+A_{d}+\mathcal{O}(|s-d|) \text { as } s \rightarrow d,
$$

where

$$
a_{-1, d}:=\operatorname{Res}_{s=d} V_{s}\left(\mathbb{S}^{d}\right)=-d \frac{\mathcal{H}_{d}\left(\mathbb{B}^{d}\right)}{\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)}
$$

and

$$
A_{d}:=\lim _{s \rightarrow d}\left[V_{s}\left(\mathbb{S}^{d}\right)-\frac{a_{-1, d}}{s-d}\right]=-\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}}(\gamma-2 \log 2+\psi(d / 2)) .
$$

In addition to Conjecture 3, we further assume that $C_{s, d}$ behaves, near $s=d$, as follows

$$
\frac{C_{s, d}}{\left[\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)\right]^{s / d}}=b_{-1, d} /(s-d)+B_{d}+\mathcal{O}(|s-d|) \text { as } s \rightarrow d,
$$

where

$$
b_{-1, d}:=-a_{-1, d} \quad \text { and } \quad B_{d}:=\lim _{s \rightarrow d}\left[\frac{C_{s, d}}{\left[\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)\right]^{s / d}}-\frac{b_{-1, d}}{s-d}\right] .
$$

Proceeding similarly as before and taking $s \rightarrow d$, we have

$$
\begin{aligned}
\mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right)= & V_{s}\left(\mathbb{S}^{d}\right) N^{2}+\frac{C_{s, d}}{\left[\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)\right]^{s / d}} N^{1+s / d}+\Delta_{s}\left(\mathbb{S}^{d} ; N\right) \\
= & {\left[V_{s}\left(\mathbb{S}^{d}\right)-\frac{a_{-1, d}}{s-d}\right] N^{2}+\frac{a_{-1, d}}{s-d}\left(N^{2}-N^{1+s / d}\right) } \\
& +\left[\frac{C_{s, d}}{\left[\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)\right]^{s / d}}-\frac{b_{-1, d}}{s-d}\right] N^{1+s / d}+\Delta_{s}\left(\mathbb{S}^{d} ; N\right) \\
& \longrightarrow A_{d} N^{2}+\frac{\mathcal{H}_{d}\left(\mathbb{B}^{d}\right)}{\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)} N^{2} \log N+B_{d} N^{2}+\Delta_{d}\left(\mathbb{S}^{d} ; N\right),
\end{aligned}
$$

where we assume the limit $\Delta_{d}\left(\mathbb{S}^{d} ; N\right)$ exists and that $\Delta_{d}\left(\mathbb{S}^{d} ; N\right)=o\left(N^{2}\right)$ as $N \rightarrow \infty$. Multiplying both sides of (40) with $\left[\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)\right]^{s / d}$ and expanding $\left[\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)\right]^{s / d}$ about $s=d$, we obtain that

$$
C_{s, d}=\frac{\omega_{d-1}}{s-d}+\widetilde{B}_{d}+\mathcal{O}(|s-d|) \quad \text { as } s \rightarrow d,
$$

where

$$
\widetilde{B}_{d}:=\lim _{s \rightarrow d}\left[C_{s, d}-\frac{\omega_{d-1}}{s-d}\right] .
$$

Furthermore, the following relation holds between coefficient of the $N^{2}$-term and $\widetilde{B}_{d}$ :

$$
C_{d, d}:=A_{d}+B_{d}=-\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}}(\gamma-2 \log 2+\psi(d / 2))-\frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}} \log \omega_{d}+\frac{\widetilde{B}_{d}}{\omega_{d}} .
$$

In the case $d=2$ (with the help of Mathematica), we obtain

$$
a_{-1,2}=\operatorname{Res}_{s=2} \frac{2^{1-s}}{2-s}=-1 / 2, \quad b_{-1,2}=\operatorname{Res}_{s=2} \frac{C_{s, 2}}{(4 \pi)^{s / 2}}=1 / 2
$$

and

$$
\begin{aligned}
A_{2}=\lim _{s \rightarrow 2}\left[\frac{2^{1-s}}{2-s}-\frac{a_{-1,2}}{s-2}\right] & =\frac{\log 2}{2} \\
B_{2}=\lim _{s \rightarrow 2}\left[\frac{C_{s, 2}}{(4 \pi)^{s / 2}}-\frac{b_{-1,2}}{s-2}\right] & =\frac{1}{4}[\gamma-\log (8 \sqrt{3} \pi)]+\frac{\sqrt{3}}{4 \pi}\left[\gamma_{1}(2 / 3)-\gamma_{1}(1 / 3)\right],
\end{aligned}
$$

where $\gamma$ is the Euler-Mascheroni constant and $\gamma_{n}(a)$ is the generalized Stieltjes constant appearing as the coefficient of $(1-s)^{n}$ in the expansion of $\zeta(s, a)$ about $s=1$. $\square$

## Appendix A. Auxiliary results

## Proposition 6.

$$
\begin{array}{ll}
\mathrm{L}_{-3}(0)=1 / 3, & \mathrm{~L}_{-3}^{\prime}(0)=-\frac{1}{3} \log 3+\log \frac{\Gamma(1 / 3)}{\Gamma(2 / 3)}=\frac{\log 3}{6}+2 \log \frac{\Gamma(1 / 3)}{\sqrt{2 \pi}}, \\
\zeta_{\Lambda_{2}}(0)=-1, & \zeta_{\Lambda_{2}}^{\prime}(0)=\log \frac{\sqrt{3}}{\sqrt{2 \pi}}+\frac{3}{2} \log \frac{\Gamma(2 / 3)}{\Gamma(1 / 3)}=\log (2 \pi)-\frac{\log 3}{4}-3 \log \Gamma(1 / 3) .
\end{array}
$$

> [!proof]- Proof
> Note that one has the following identities (cf. \[6, p. 264\])
>
> $$
> \zeta(0, a)=(1 / 2)-a,\left.\quad \frac{\mathrm{~d}}{\mathrm{~d} s} \zeta(s, a)\right|_{s \rightarrow 0}=\log \Gamma(a)-\log \sqrt{2 \pi} .
> $$
>
> By (29) and the last two relations
>
> $$
> \begin{aligned}
> & \mathrm{L}_{-3}(0)=\zeta(0,1 / 3)-\zeta(0,2 / 3)=(1 / 2)-(1 / 3)-(1 / 2)+(2 / 3)=1 / 3, \\
> & \mathrm{~L}_{-3}^{\prime}(0)=\left.\frac{\mathrm{d}}{\mathrm{~d} s}\left\{3^{-s}[\zeta(s, 1 / 3)-\zeta(s, 2 / 3)]\right\}\right|_{s \rightarrow 0}=-\log 3 \mathrm{~L}_{-3}(0)+\log \Gamma(1 / 3)-\log \Gamma(2 / 3) .
> \end{aligned}
> $$
>
> For the second relation for $\mathrm{L}_{-3}^{\prime}(0)$ we used $\Gamma(2 / 3)=2 \pi /[\sqrt{3} \Gamma(1 / 3)]$. By (27) and $\zeta(0)=-1 / 2$, we get
>
> $$
> \begin{aligned}
> & \zeta_{\Lambda_{2}}(0)=6 \zeta(0) \mathrm{L}_{-3}(0)=6(-1 / 2)(1 / 3)=-1 \\
> & \zeta_{\Lambda_{2}}^{\prime}(0)=\left.\frac{\mathrm{d}}{\mathrm{~d} s}\left\{6 \zeta(s / 2) \mathrm{L}_{-3}(s / 2)\right\}\right|_{s \rightarrow 0}=3 \zeta^{\prime}(0) \mathrm{L}_{-3}(0)+3 \zeta(0) \mathrm{L}_{-3}^{\prime}(0) .
> \end{aligned}
> $$
>
> Since $\zeta(s)=\zeta(s, 1)$, we derive from (41) the special values $\zeta(0)=-1 / 2$ and $\zeta^{\prime}(0)=$ $-\log \sqrt{2 \pi}$. This completes the proof. $\square$



## References

- [1] Digital Library of Mathematical Functions. 2010-05-07. National Institute of Standards and Technology from http://dlmf.nist.gov/.

- [2] R. Alexander. On the sum of distances between $n$ points on a sphere. Acta Math. Acad. Sci. Hungar., 23:443-448, 1972.

- [3] R. Alexander. Generalized sums of distances. Pacific J. Math., 56(2):297-304, 1975.

- [4] R. Alexander. On the sum of distances between $n$ points on a sphere. II. Acta Math. Acad. Sci. Hungar., 29(3-4):317-320, 1977.

- [5] R. Alexander and K. B. Stolarsky. Extremal problems of distance geometry related to energy integrals. Trans. Amer. Math. Soc., 193:1-31, 1974.

- [6] T. M. Apostol. Introduction to analytic number theory. Springer-Verlag, New York, 1976. Undergraduate Texts in Mathematics.

- [7] J. Beck. Sums of distances between points on a sphere-an application of the theory of irregularities of distribution to discrete geometry. Mathematika, 31(1):33-41, 1984.

- [8] A. A. Berezin. Asymptotics of the maximum number of repulsive particles on a spherical surface. J. Math. Phys., 27(6):1533-1536, 1986.

- [9] G. Björck. Distributions of positive mass, which maximize a certain generalized energy integral. Ark. Mat., 3:255-269, 1956.

<!-- -->

- [10] S. V. Borodachov, D. P. Hardin, and E. B. Saff. Asymptotics of best-packing on rectifiable sets. Proc. Amer. Math. Soc., 135(8):2369-2380 (electronic), 2007.

- [11] S. V. Borodachov, D. P. Hardin, and E. B. Saff. Asymptotics for discrete weighted minimal Riesz energy problems on rectifiable sets. Trans. Amer. Math. Soc., 360(3):1559-1580 (electronic), 2008.

- [12] S. V. Borodachov, D. P. Hardin, and E. B. Saff. Minimal discrete energy on the sphere and other manifolds. Springer-Verlag, to appear.

- [13] J. S. Brauchart. About the second term of the asymptotics for optimal Riesz energy on the sphere in the potential-theoretical case. Integral Transforms Spec. Funct., 17(5):321-328, 2006.

- [14] J. S. Brauchart. Optimal logarithmic energy points on the unit sphere. Math. Comp., 77(263):1599-1613, 2008.

- [15] J. S. Brauchart, D. P. Hardin, and E. B. Saff. The Riesz energy of the $N$ th roots of unity: an asymptotic expansion for large N. Bull. Lond. Math. Soc., 41(4):621-633, 2009.

- [16] M. T. Calef and D. P. Hardin. Riesz $s$-equilibrium measures on $d$-rectifiable sets as $s$ approaches $d$. Potential Anal., 30(4):385-401, 2009.

- [17] H. Cohn. Advanced number theory. Dover Publications Inc., New York, 1980. Reprint of $A$ second course in number theory, 1962, Dover Books on Advanced Mathematics.

- [18] H. Cohn and N. Elkies. New upper bounds on sphere packings. I. Ann. of Math. (2), 157(2):689-714, 2003.

- [19] H. Cohn and A. Kumar. Universally optimal distribution of points on spheres. J. Amer. Math. Soc., 20(1):99-148 (electronic), 2007.

- [20] H. Cohn, A. Kumar, and A. Schürmann. Ground states and formal duality relations in the gaussian core model. Phys. Rev. E, 80(3):061116, 2009.

- [21] L. Fejes Tóth. Lagerungen in der Ebene auf der Kugel und im Raum, volume 65 of Die Grundlehren der mathematischen Wissenschaften. Springer-Verlag, Berlin, second edition, 1972.

- [22] B. S. Gourary and F. J. Adrian. Solid State Physics, volume 10. Academic Press, New York and London, 1960.

- [23] T. C. Hales. A proof of the Kepler conjecture. Ann. of Math. (2), 162(3):1065-1185, 2005.

- [24] D. P. Hardin and E. B. Saff. Discretizing manifolds via minimum energy points. Notices Amer. Math. Soc., 51(10):1186-1194, 2004.

- [25] D. P. Hardin and E. B. Saff. Minimal Riesz energy point configurations for rectifiable $d$-dimensional manifolds. Adv. Math., 193(1):174-204, 2005.

- [26] G. Harman. Sums of distances between points of a sphere. Internat. J. Math. Math. Sci., 5(4):707-714, 1982.

- [27] A. B. J. Kuijlaars and E. B. Saff. Asymptotics for minimal discrete energy on the sphere. Trans. Amer. Math. Soc., 350(2):523-538, 1998.

- [28] N. S. Landkof. Foundations of modern potential theory. Springer-Verlag, New York, 1972. Translated from the Russian by A. P. Doohovskoy, Die Grundlehren der mathematischen Wissenschaften, Band 180.

- [29] S. Lang. Introduction to Arakelov theory. Springer-Verlag, New York, 1988.

- [30] P. Leopardi. A partition of the unit sphere into regions of equal area and small diameter. Electron. Trans. Numer. Anal., 25:309-327 (electronic), 2006.

- [31] Y. L. Luke. The special functions and their approximations, Vol. I. Mathematics in Science and Engineering, Vol. 53. Academic Press, New York, 1969.

- [32] A. Martínez-Finkelshtein, V. Maymeskul, E. A. Rakhmanov, and E. B. Saff. Asymptotics for minimal discrete Riesz energy on curves in $\mathbb{R}^{d}$. Canad. J. Math., 56(3):529-552, 2004.

- [33] T. W. Melnyk, O. Knop, and W. R. Smith. Extremal arrangements of points and unit charges on a sphere: equilibrium configurations revisited. Canad. J. Chem., 55(10):1745-1761, 1977.

- [34] C. Müller. Spherical harmonics, volume 17 of Lecture Notes in Mathematics. Springer-Verlag, Berlin, 1966.

<!-- -->

- [35] G. Pólya and G. Szegő. Über den transfiniten Durchmesser (Kapazitätskonstante) von ebenen und räumlichen Punktmengen. J. Reine Angew. Math., 165:4-49, 1931.

- [36] A. P. Prudnikov, Y. A. Brychkov, and O. I. Marichev. Integrals and series. Vol. 1. Gordon & Breach Science Publishers, New York, 1986. Elementary functions, Translated from the Russian and with a preface by N. M. Queen.

- [37] A. P. Prudnikov, Y. A. Brychkov, and O. I. Marichev. Integrals and series. Vol. 3. Gordon and Breach Science Publishers, New York, 1990. More special functions, Translated from the Russian by G. G. Gould.

- [38] E. A. Rakhmanov, E. B. Saff, and Y. M. Zhou. Minimal discrete energy on the sphere. Math. Res. Lett., 1(6):647-662, 1994.

- [39] E. A. Rakhmanov, E. B. Saff, and Y. M. Zhou. Electrons on the sphere. In Computational methods and function theory 1994 (Penang), volume 5 of Ser. Approx. Decompos., pages 293-309. World Sci. Publ., River Edge, NJ, 1995.

- [40] I. J. Schoenberg. Positive definite functions on spheres. Duke Math. J., 9:96-108, 1942.

- [41] M. Shub and S. Smale. Complexity of Bezout’s theorem. III. Condition number and packing. J. Complexity, 9(1):4-14, 1993. Festschrift for Joseph F. Traub, Part I.

- [42] S. Smale. Mathematical problems for the next century. Math. Intelligencer, 20(2):7-15, 1998.

- [43] S. Smale. Mathematical problems for the next century. In Mathematics: frontiers and perspectives, pages 271-294. Amer. Math. Soc., Providence, RI, 2000.

- [44] K. B. Stolarsky. Sums of distances between points on a sphere. Proc. Amer. Math. Soc., 35:547-549, 1972.

- [45] K. B. Stolarsky. Sums of distances between points on a sphere. II. Proc. Amer. Math. Soc., 41:575-582, 1973.

- [46] A. Terras. Harmonic analysis on symmetric spaces and applications. II. Springer-Verlag, Berlin, 1988.

- [47] S. Torquato and F. H. Stillinger. New conjectural lower bounds on the optimal density of sphere packings. Experiment. Math., 15(3):307-331, 2006.

- [48] G. Wagner. On means of distances on the surface of a sphere (lower bounds). Pacific J. Math., 144(2):389-398, 1990.

- [49] G. Wagner. On means of distances on the surface of a sphere. II. Upper bounds. Pacific J. Math., 154(2):381-396, 1992.

- [50] E. W. Weisstein. Dirichlet L-Series. From MathWorld-A Wolfram Web Resource. http://mathworld.wolfram.com/DirichletL-Series.html, March 302009.

- [51] R. S. Womersley and I. H. Sloan. Interpolation and Cubature on the Sphere: Minimum energy points. http://web.maths.unsw.edu.au/ ${ }^{\sim}$ rsw/Sphere/, Jan 2003.

J. S. Brauchart: School of Mathematics and Statistics, University of New South Wales, Sydney, NSW, 2052, Australia E-mail address: j.brauchart@unsw.edu.au D. P. Hardin and E. B. Saff: Center for Constructive Approximation, Department of Mathematics, Vanderbilt University, Nashville, TN 37240, USA E-mail address: Doug.Hardin@Vanderbilt.Edu E-mail address: Edward.B.Saff@Vanderbilt.Edu
