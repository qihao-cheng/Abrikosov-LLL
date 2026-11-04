---
title: "Remarks on the Brascamp--Lieb inequality"
author: ["Dario Cordero-Erausquin", "Galyna V. Livshyts", "Liran Rotem"]
---

Dario Cordero-Erausquin · Galyna V. Livshyts · Liran Rotem

[原版 PDF](source.pdf) · [全部论文](../library.md)

> [!abstract] Abstract
> We prove several variants of the Brascamp-Lieb inequality which are adapted to additional symmetries, weights, and non-Euclidean radial structures. First, an improved Brascamp-Lieb inequality for even functions yields a strengthened Prékopa-Leindler theorem for even strongly log-concave functions. We also record a Legendre-transform proof of a generalized log-Sobolev inequality for logconcave functions. Further results include a Brascamp-Lieb inequality with a concave weight, an unconditional second-order Poincaré inequality, a rotation-trick improvement for arbitrary even log-concave measures, and a Poincaré-type inequality associated with smooth norms.

> [!note]- Original contents · PDF page numbers
> - 1. Introduction ..... 1
> - 2. Preliminaries ..... 9
> - 3. Second variation of Prékopa-Leindler ..... 12
> - 4. A generalized log-Sobolev inequality ..... 15
> - 5. A Brascamp-Lieb inequality with a concave weight ..... 28
> - 6. An improved Brascamp-Lieb inequality in the unconditional case ..... 34
> - 7. The Brascamp-Lieb rotation trick ..... 36
> - 8. A Poincaré inequality for smooth norms ..... 37
> - References ..... 41

## 1. Introduction

The Brascamp-Lieb inequality \[4\] is a fundamental functional inequality with deep connections to convex geometry. Let $V: \mathbb{R}^{n} \rightarrow \mathbb{R}$ be a $C^{2}$ function such that $\nabla^{2} V \succ 0$ at every point. Let $\mu$ be the probability measure on $\mathbb{R}^{n}$ with density $Z^{-1} e^{-V}$, where $Z=\int e^{-V}$ (unless explicitly stated otherwise, all integrations are over $\mathbb{R}^{n}$ ). For a $C^{1}$ function $f: \mathbb{R}^{n} \rightarrow \mathbb{R}$ with $\int|f| \mathrm{d} \mu<\infty$, define

$$
\operatorname{Var}_{\mu} f=\int f^{2} \mathrm{~d} \mu-\left(\int f \mathrm{~d} \mu\right)^{2} .
$$

The Brascamp-Lieb inequality then states that for such a function $f$ we have

$$
\operatorname{Var}_{\mu} f \leq \int\left\langle\left(\nabla^{2} V\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \mu .
$$

In particular, if $\nabla^{2} V \succeq \alpha \mathrm{Id}$ for some $\alpha>0$, then

$$
\operatorname{Var}_{\mu} f \leq \frac{1}{\alpha} \int|\nabla f|^{2} \mathrm{~d} \mu .
$$

For example, the standard Gaussian measure $\gamma$, with density $\frac{\mathrm{d} \gamma}{\mathrm{d} x}=Z^{-1} e^{-|x|^{2} / 2}$, satisfies a Poincaré inequality with constant 1; this was known as a folklore result decades before the work of Brascamp and Lieb. In this note we prove new variants of several functional inequalities related to the Brascamp-Lieb inequality.

We begin in Section 3, which concerns the Prékopa-Leindler inequality \[18, 19, 16\]. This inequality states that for all $0 \leq t \leq 1$ and for all measurable functions $f, g, h$ : $\mathbb{R}^{n} \rightarrow(-\infty, \infty]$ satisfying

$$
h((1-t) x+t y) \leq(1-t) f(x)+t g(y)
$$

for all $x, y \in \mathbb{R}^{n}$, one has

$$
\int e^{-h} \geq\left(\int e^{-f}\right)^{1-t}\left(\int e^{-g}\right)^{t} .
$$

The Prékopa-Leindler inequality is a functional version of the Brunn-Minkowski inequality: For Borel sets $A, B \subseteq \mathbb{R}^{n}$, take $e^{-f}=\mathbf{1}_{A}, e^{-g}=\mathbf{1}_{B}$, and $e^{-h}=\mathbf{1}_{(1-t) A+t B}$ to obtain

$$
\operatorname{Vol}((1-t) A+t B) \geq \operatorname{Vol}(A)^{1-t} \operatorname{Vol}(B)^{t} .
$$

The original paper \[4\] of Brascamp and Lieb studies both extensions of the Prékopa-Leindler inequality and the Brascamp-Lieb inequality, but these two directions are treated rather independently. Later, Bobkov and Ledoux \[3\] proved the Brascamp-Lieb inequality from the Prékopa-Leindler inequality. To sketch the connection, fix convex functions $f_{0}, f_{1}: \mathbb{R}^{n} \rightarrow(-\infty, \infty]$ and consider

$$
f_{t}(z)=\inf _{z=(1-t) x+t y}\left((1-t) f_{0}(x)+t f_{1}(y)\right) .
$$

The Prékopa-Leindler inequality implies that

$$
\alpha(t)=\int e^{-f_{t}}
$$

is $\log$-concave, i.e. $\log \alpha$ is a concave function. In particular this implies that $(\log \alpha)^{\prime \prime}(t) \leq 0$, which yields the Brascamp-Lieb inequality.

In Section 3 we reverse this line of reasoning. We first prove a strengthened Brascamp-Lieb inequality for even functions, and then deduce the following strengthened Prékopa-Leindler inequality.

**Theorem 1.1**. Let $f, g: \mathbb{R}^{n} \rightarrow(-\infty, \infty]$ be even functions such that $f-c|x|^{2}$ and $g-c|x|^{2}$ are convex for some $c>0$. Fix $0 \leq t \leq 1$, and assume that a measurable function $h: \mathbb{R}^{n} \rightarrow \mathbb{R}$ satisfies

$$
h((1-t) x+t y) \leq(1-t) f(x)+t g(y)
$$

for all $x, y \in \mathbb{R}^{n}$. Then

$$
\int e^{-h} e^{\frac{c}{2}|x|^{2}} \geq\left(\int e^{-f} e^{\frac{c}{2}|x|^{2}}\right)^{1-t}\left(\int e^{-g} e^{\frac{c}{2}|x|^{2}}\right)^{t} .
$$

Here $|\cdot|$ denotes the Euclidean norm. The theorem does not follow from the usual Prékopa-Leindler inequality after subtracting $c|x|^{2} / 2$, since the shifted functions need not satisfy the required pointwise hypothesis.

In Section 4 we turn our attention to log-Sobolev inequalities. The classical log-Sobolev inequality, due to Gross \[11\], may be written as

$$
\operatorname{Ent}(\phi)+n \log (\sqrt{2 \pi} e) \int \phi \leq \frac{1}{2} \int \frac{|\nabla \phi|^{2}}{\phi},
$$

where

$$
\operatorname{Ent}(\phi)=\int \phi \log \phi-\int \phi \cdot \log \int \phi
$$

is the Euclidean entropy of a function $\phi: \mathbb{R}^{n} \rightarrow[0, \infty)$. There are several equivalent formulations of this inequality, including the standard one where the entropy is taken with respect to the Gaussian measure; see e.g. \[1, Theorem 1.3.8\].

Bobkov and Ledoux \[3\] showed that the Prékopa-Leindler inequality also implies Gross’s log-Sobolev inequality. For log-concave functions, one obtains a more general inequality using the same function $\alpha(t)$ from (3). Since $\log \alpha(t)$ is concave by Prékopa-Leindler, we have

$$
(\log \alpha)^{\prime}(0) \geq \log \alpha(1)-\log \alpha(0) .
$$

This gives the following theorem.

**Theorem 1.2**. Let $G: \mathbb{R}^{n} \rightarrow(-\infty,+\infty]$ be a proper lower semicontinuous convex function such that

$$
\int_{\mathbb{R}^{n}} e^{-G} d x=1 .
$$

Then, for every positive integrable log-concave function $\phi: \mathbb{R}^{n} \rightarrow(0, \infty)$,

$$
\int_{\mathbb{R}^{n}} G^{*}\left(-\frac{\nabla \phi}{\phi}\right) \phi d x \geq n \int_{\mathbb{R}^{n}} \phi d x+\operatorname{Ent}(\phi),
$$

where

$$
G^{*}(y)=\sup _{x \in \mathbb{R}^{n}}(\langle x, y\rangle-G(x))
$$

and

$$
\operatorname{Ent}(\phi)=\int_{\mathbb{R}^{n}} \phi \log \phi d x-\left(\int_{\mathbb{R}^{n}} \phi d x\right) \log \left(\int_{\mathbb{R}^{n}} \phi d x\right) .
$$

The gradient is understood almost everywhere, and the integral on the left is understood in the extended sense.

Taking

$$
G(x)=\frac{|x|^{2}}{2}+\frac{n}{2} \log (2 \pi),
$$

we have

$$
G^{*}(y)=\frac{|y|^{2}}{2}-\frac{n}{2} \log (2 \pi),
$$

and Theorem 1.2 implies the classical log-Sobolev inequality (4), restricted here to the log-concave case. Taking

$$
G(x)= \begin{cases}\log \operatorname{Vol}\left(B_{2}^{n}\right), & |x| \leq 1, \\ +\infty, & |x|>1,\end{cases}
$$

we have $G^{*}(y)=|y|-\log \operatorname{Vol}\left(B_{2}^{n}\right)$, and hence obtain

$$
\operatorname{Ent}(\phi)+\left(n+\log \operatorname{Vol}\left(B_{2}^{n}\right)\right) \int \phi \leq \int|\nabla \phi| .
$$

Bobkov and Ledoux organized the computation in \[3\] somewhat differently, obtaining less general inequalities but without the restriction to log-concave functions.

In the remaining sections of this paper, we present several extensions and variants of the Brascamp-Lieb inequality. Our interest comes from the connection of these inequalities to convex geometry, and in particular to the B-conjecture. In \[7\], Cordero-Erausquin, Fradelizi and Maurey proved that if $\gamma$ is the standard Gaussian measure on $\mathbb{R}^{n}$ and $K \subseteq \mathbb{R}^{n}$ is an origin-symmetric convex body, then

$$
t \mapsto \gamma\left(e^{t} K\right)
$$

is log-concave. This answered a question which Latała attributes to Banaszczyk; see \[15\]. Interestingly, the same result was proved by Brascamp and Lieb in \[5\], decades before Latała even suggested the problem, but this result remained largely unnoticed until lately - see the short discussion after Theorem 1.7. In any case, the authors of \[7\] conjectured that (5) remains true with the Gaussian measure replaced by any even log-concave measure on $\mathbb{R}^{n}$. This conjecture became known as the B-conjecture.

Very recently, after this manuscript was mostly complete, the B-conjecture was presumably resolved by OpenAI using an internal model. More precisely, their preprint \[17\] claims a proof of the celebrated log-Brunn-Minkowski conjecture, originally raised and solved in dimension $n=2$ by Böröczky, Lutwak, Yang and Zhang \[2\]. A result of Saroglou \[20\] shows that the log-Brunn-Minkowski conjecture implies the B-conjecture in full generality. We would also like to mention the paper \[9\], where the B-conjecture was previously resolved when the measure is a certain Gaussian mixture.

While this recent result is a (yet to be peer reviewed) major achievement, it is actually not very relevant to the functional inequalities discussed in this paper and does not make them redundant in any way. Much more relevant to us is the work \[8\], where the B-conjecture was proved for rotation-invariant log-concave measures. The proof relied crucially on an improved Brascamp-Lieb inequality for even functions. Let $V(x)=v(|x|)$ be a $C^{2}$ convex function on $\mathbb{R}^{n}$ which depends only on $|x|$. Let $\mu$ be the probability measure with density $Z^{-1} e^{-V}$, and let $\nu$ be any even probability measure which is more log-concave than $\mu$, meaning that $\frac{\mathrm{d} \nu}{\mathrm{d} \mu}$ is an even log-concave function. Then, for every even $C^{1}$ function $f: \mathbb{R}^{n} \rightarrow \mathbb{R}$,

$$
\operatorname{Var}_{\nu} f \leq \int\left\langle\left(\nabla^{2} V+\frac{v^{\prime}(|x|)}{|x|} \mathrm{Id}\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \nu .
$$

Since $v^{\prime}(|x|) /|x| \geq 0$, this is an improvement over the classical Brascamp-Lieb inequality in the case $\nu=\mu$ and $f$ is even. For the Gaussian measure, $v(t)=t^{2} / 2$, and (6) reduces to a Poincaré inequality with constant 1/2, which was precisely the original result of \[7\].

Using standard techniques, (6) was derived in \[8\] from the following Poincaré-type inequality: for every $C^{2}$ even function $u: \mathbb{R}^{n} \rightarrow \mathbb{R}$,

$$
\int \frac{v^{\prime}(|x|)}{|x|}|\nabla u|^{2} \mathrm{~d} \nu \leq \int\left\|\nabla^{2} u\right\|_{H S}^{2} \mathrm{~d} \nu,
$$

where $\left\|\nabla^{2} u\right\|_{H S}^{2}=\sum_{i, j} u_{x_{i} x_{j}}^{2}$ is the Hilbert-Schmidt norm. While \[8\] treats the rotation-invariant case, the same argument gives the following abstract criterion.

**Proposition 1.3**. Let $\mu$ be an even log-concave probability measure with $C^{2}$ density $Z^{-1} e^{-V}$. Assume that there exists a matrix-valued function $T: \mathbb{R}^{n} \rightarrow M_{n \times n}(\mathbb{R})$ with the following properties:

- (1)  $T(x)$ is symmetric and $\nabla^{2} V(x)+T(x)$ is positive definite for all $x \in \mathbb{R}^{n}$.

- (2)  $T(x) x=\nabla V(x)$ for all $x \in \mathbb{R}^{n}$.

- (3)  For every probability measure $\nu$ which is even and more log-concave than $\mu$, and for every $C^{2}$ even function $u: \mathbb{R}^{n} \rightarrow \mathbb{R}$, one has

$$
\int\langle T \nabla u, \nabla u\rangle \mathrm{d} \nu \leq \int\left\|\nabla^{2} u\right\|_{H S}^{2} \mathrm{~d} \nu .
$$

Then, for all such $\nu$ and all $C^{1}$ even functions $f: \mathbb{R}^{n} \rightarrow \mathbb{R}$,

$$
\operatorname{Var}_{\nu} f \leq \int\left\langle\left(\nabla^{2} V+T\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \nu,
$$

and the measure $\mu$ satisfies the $B$-conjecture. We prove Proposition 1.3 in Section 6. This proposition illustrates how secondorder improvements of the Brascamp-Lieb inequality can have geometric consequences. While the fact that $\mu$ satisfies the B-conjecture may now be redundant by \[17\], we emphasize that the validity of (9) is a stronger analytic fact that is not established in that work, and the study of improved Brascamp-Lieb-type inequalities is still very much an interesting area of active research.

In this spirit, all the results below are motivated by this connection between functional inequalities and convex geometry, but the particular extensions proved here are mostly of independent analytic interest and are therefore unaffected by the recent AI breakthrough.

**Remark 1.4**. Before presenting our new inequalities, let us make a comment on the inequality (7). By inspecting the proof in \[8\], one sees that something stronger is actually true: For every smooth odd function $h: \mathbb{R}^{n} \rightarrow \mathbb{R}$ one has

$$
\int \frac{v^{\prime}(|x|)}{|x|} h^{2} \mathrm{~d} \nu+\int \frac{(\langle\nabla h, x\rangle-h)^{2}}{|x|^{2}} \mathrm{~d} \nu \leq \int|\nabla h|^{2} \mathrm{~d} \nu .
$$

The inequality (7) then follows by neglecting the middle term, choosing $h=u_{x_{i}}$ and summing over $1 \leq i \leq n$.

Assuming that $\frac{\mathrm{d} \nu}{\mathrm{d} \mu}=e^{-W}$ where $W$ is finite and smooth, the inequality (10) admits the following alternative formulation: By performing the change of functions $h(x)=$ $|x| f(x)$, computing both sides and integrating by parts one obtains the inequality

$$
(n-1) \int f^{2} \mathrm{~d} \nu-\int\langle\nabla W, x\rangle f^{2} \mathrm{~d} \nu \leq \int|x|^{2}\left|\nabla_{S} f\right|^{2} \mathrm{~d} \nu .
$$

Here $f: \mathbb{R}^{n} \rightarrow \mathbb{R}$ is a smooth odd function, and

$$
\nabla_{S} f(x)=\nabla f(x)-\left\langle\nabla f(x), \frac{x}{|x|}\right\rangle \frac{x}{|x|}
$$

denotes the spherical gradient. Note that in this equivalent formulation the inequality no longer depends explicitly on $v$, but does depend explicitly on $W$.

In Section 5, we prove a Brascamp-Lieb inequality with a concave weight.

**Theorem 1.5**. Let $K \subset \mathbb{R}^{n}$ be a convex domain, and let $V: \mathbb{R}^{n} \rightarrow \mathbb{R}$ be a $C^{2}$ function such that

$$
0<Z:=\int_{\mathbb{R}^{n}} e^{-V} d x<\infty, \quad \nabla^{2} V(x) \succeq 0 \quad \text { for every } x \in K .
$$

Let

$$
d \mu=Z^{-1} e^{-V} d x,
$$

and let $g: K \rightarrow[0, \infty)$ be a finite concave function. Then every $f \in C^{1}(K)$ satisfying

$$
\int_{K}|f| d \mu<\infty, \quad \int_{K} f d \mu=0
$$

satisfies

$$
\int_{K} g f^{2} d \mu \leq \int_{K} g\left\langle\left(\nabla^{2} V\right)^{-1} \nabla f, \nabla f\right\rangle d \mu,
$$

where the inequality is understood in the extended sense if the right-hand side is infinite.

The fact that one may restrict the Brascamp-Lieb inequality to a convex set restriction to a convex set is standard. The new point in Theorem 1.5 is the presence of the concave weight $g$. Since every non-negative concave function is log-concave, one could apply Brascamp-Lieb to $V-\log g$, but this gives the result under the centering condition $\int_{K} g f \mathrm{~d} \mu=0$. The theorem shows that the same conclusion holds under the different condition $\int_{K} f \mathrm{~d} \mu=0$.

In Section 6, we turn to the unconditional case. A function $u: \mathbb{R}^{n} \rightarrow \mathbb{R}$ is unconditional if

$$
u\left(x_{1}, \ldots, x_{n}\right)=u\left(\epsilon_{1} x_{1}, \ldots, \epsilon_{n} x_{n}\right)
$$

for all $x \in \mathbb{R}^{n}$ and all $\left(\epsilon_{1}, \ldots, \epsilon_{n}\right) \in\{ \pm 1\}^{n}$. Unconditional measures and sets are defined similarly. The inequality (8) holds for unconditional functions in a particularly strong form.

**Theorem 1.6**. Let $\mu$ be an even log-concave probability measure on $\mathbb{R}^{n}$ with $C^{2}$ density $Z^{-1} e^{-V}$. Fix any matrix-valued function $T: \mathbb{R}^{n} \rightarrow M_{n \times n}(\mathbb{R})$ such that $T(x)$ is symmetric, $T_{i j}(x) x_{i} x_{j} \geq 0$ for all $1 \leq i, j \leq n$, and $T(x) x=\nabla V(x)$. Let $\nu$ be any measure such that $\frac{\mathrm{d} \nu}{\mathrm{d} \mu}$ is unconditional and log-concave, and let $u: \mathbb{R}^{n} \rightarrow \mathbb{R}$ be a $C^{2}$ unconditional function. Then

$$
\int\langle T \nabla u, \nabla u\rangle \mathrm{d} \nu \leq \int\left\|\nabla^{2} u\right\|_{H S}^{2} \mathrm{~d} \nu .
$$

If $\mu$ itself is also unconditional and $\nabla^{2} V+T \succ 0$, the argument of Proposition 1.3 applies on the subspace of unconditional functions and gives the improved Brascamp-Lieb inequality

$$
\operatorname{Var}_{\nu} f \leq \int\left\langle\left(\nabla^{2} V+T\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \nu
$$

for every admissible $T$ and every unconditional function $f$. In particular, the map $t \mapsto \mu\left(e^{t} K\right)$ is log-concave when both $\mu$ and $K$ are unconditional, but this geometric consequence is not substantial: Even before the recent AI breakthroughs, the B-conjecture in the unconditional setting had much simpler proofs, as was observed in \[7\].

In Section 7, we prove a general improvement of the Brascamp-Lieb inequality for even functions.

**Theorem 1.7**. Let $\mu$ be an even probability measure on $\mathbb{R}^{n}$ with density $Z^{-1} e^{-V}$, where $V: \mathbb{R}^{n} \rightarrow \mathbb{R}$ is $C^{2}$ and convex. Define

$$
H_{V}(x)=\int\left(\nabla^{2} V(x)+\nabla^{2} V(y)\right)^{-1} \mathrm{~d} \mu(y) .
$$

Then every $C^{1}$ even function $f: \mathbb{R}^{n} \rightarrow \mathbb{R}$ satisfies

$$
\operatorname{Var}_{\mu} f \leq \int\left\langle H_{V} \nabla f, \nabla f\right\rangle \mathrm{d} \mu .
$$

If $V$ is not strongly convex, the quadratic form defined by $H_{V}$ is still well-defined by

$$
\left\langle H_{V}(x) z, z\right\rangle=\lim _{\epsilon \rightarrow 0^{+}} \int\left\langle\left(\nabla^{2} V(x)+\nabla^{2} V(y)+\epsilon \mathrm{Id}\right)^{-1} z, z\right\rangle \mathrm{d} \mu(y) \in[0, \infty] .
$$

Since $H_{V} \preceq\left(\nabla^{2} V\right)^{-1}$, Theorem 1.7 is a strengthening of the Brascamp-Lieb inequality. If $\nabla^{2} V \succeq \mathrm{Id}$, then $H_{V} \preceq \frac{1}{2} \mathrm{Id}$, and we recover the improved Poincaré inequality from \[7\],

$$
\operatorname{Var}_{\mu} f \leq \frac{1}{2} \int|\nabla f|^{2} \mathrm{~d} \mu .
$$

Surprisingly, as we already mentioned, this inequality and its connection to the B-conjecture were known already to Brascamp and Lieb. It appeared in \[5\], but was not noticed by the community until very recently (see, e.g. the discussion in \[6\]). The proof of \[5\] is very different than the known one from \[7\], and relies on a "rotation trick". A variant of the same trick proves Theorem 1.7.

Finally, in Section 8, we extend (7) to non-Euclidean norms.

**Theorem 1.8**. Let $\|\cdot\|$ be a norm on $\mathbb{R}^{n}$ whose unit ball

$$
K=\left\{x \in \mathbb{R}^{n}:\|x\| \leq 1\right\}
$$

is smooth and has strictly positive Gaussian curvature at every boundary point. Let $v:[0, \infty) \rightarrow \mathbb{R}$ be $C^{1}$ and increasing, and let $\mu$ be the measure on $\mathbb{R}^{n}$ with density $e^{-v(\|x\|)}$. Let $\nu$ be any even measure which is more log-concave than $\mu$. Then for every odd $C^{1}$ function $f: \mathbb{R}^{n} \rightarrow \mathbb{R}$,

$$
\int \frac{v^{\prime}(\|x\|)}{\|x\|} f^{2} \mathrm{~d} \nu \leq \int\left\langle\left(\nabla^{2} \alpha\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \nu,
$$

where $\alpha(x)=\frac{1}{2}\|x\|^{2}$.

When $v(t)=t^{2} / 2$, the result follows immediately from the classical Brascamp-Lieb inequality. When $K$ is the Euclidean ball, applying (12) to $f=u_{x_{i}}$ and summing over $i$ recovers (7). For a general norm, the same argument gives, for even $C^{2}$ functions $u: \mathbb{R}^{n} \rightarrow \mathbb{R}$,

$$
\int \frac{v^{\prime}(\|x\|)}{\|x\|}|\nabla u|^{2} \mathrm{~d} \nu \leq \int \sum_{i=1}^{n}\left\langle\left(\nabla^{2} \alpha\right)^{-1} \nabla u_{x_{i}}, \nabla u_{x_{i}}\right\rangle \mathrm{d} \nu .
$$

The right-hand side of (13) does not seem to have a simple invariant form, and we therefore do not know how to deduce an analogue of (6) from it.

Acknowledgement. The authors are supported by NSF-BSF DMS-2247834 and the equivalent BSF grant 2022707. The first named author is also supported by Israel Science Foundation grant 2574/24. The second named author is grateful to the Lady Davis Fellowship at the Technion.

AI use statement. The mathematical content of this paper and the initial draft were generated solely by the authors over the course of several years, with the exception of Remarks 5.2 and 5.3. Recently, ChatGPT-5.6 pro (Sol Ultra) was used during the editorial process to identify mathematical and typographical errors, improve the writing, make some arguments more detailed, and to generate the Remarks 5.2 and 5.3. For these remarks, the authors prompted ChatGPT to provide potential applications of the results in Section 5, and amid many ideas that it suggested, the content of these two remarks was selected by the authors for inclusion in the paper.

## 2. Preliminaries

We now collect the analytic and convex-geometric facts used throughout the paper. All integrations by parts below are first justified for smooth compactly supported functions and smooth uniformly convex potentials. The stated forms then follow by standard approximation arguments (see e.g. \[8, Theorem 4\]). When a Hessian is only non-negative, all expressions such as $\left\langle\left(\nabla^{2} V\right)^{-1} \nabla f, \nabla f\right\rangle$ are understood as limits after replacing $V$ by $V+\varepsilon|x|^{2} / 2$ and then letting $\varepsilon \rightarrow 0$.

If $\mu$ has density $Z^{-1} e^{-V}$, write

$$
L_{\mu} u=\Delta u-\langle\nabla V, \nabla u\rangle,
$$

so we have the integration by parts formula

$$
\int g L_{\mu} u \mathrm{~d} \mu=-\int\langle\nabla g, \nabla u\rangle \mathrm{d} \mu .
$$

We will also use the Bochner identity

$$
\int\left(L_{\mu} u\right)^{2} \mathrm{~d} \mu=\int\left(\left\|\nabla^{2} u\right\|_{H S}^{2}+\left\langle\nabla^{2} V \nabla u, \nabla u\right\rangle\right) \mathrm{d} \mu .
$$

For completeness, we recall a standard proof of the Brascamp-Lieb inequality:

**Theorem 2.1** (Brascamp-Lieb inequality). Let $\mu$ be a probability measure with density $Z^{-1} e^{-V}$, where $V \in C^{2}$ and $\nabla^{2} V \succ 0$. Then for every smooth $f: \mathbb{R}^{n} \rightarrow \mathbb{R}$ we have

$$
\operatorname{Var}_{\mu} f \leq \int\left\langle\left(\nabla^{2} V\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \mu .
$$

> [!proof]- Proof
> As already stated, we may assume by standard approximation arguments that $f$ is compactly supported. We may also assume without loss of generality that $\int f \mathrm{~d} \mu=0$. By the standard theory of elliptic PDEs (see e.g. \[10\]) we may then find $u: \mathbb{R}^{n} \rightarrow \mathbb{R}$ smooth such that $L_{\mu} u=f$.
>
> Using (14) and the Cauchy-Schwarz inequality we obtain
>
> $$
> \begin{aligned}
> \int f^{2} \mathrm{~d} \mu & =\int f L_{\mu} u \mathrm{~d} \mu=-\int\langle\nabla f, \nabla u\rangle \mathrm{d} \mu \\
> & \leq\left(\int\left\langle\left(\nabla^{2} V\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \mu\right)^{1 / 2}\left(\int\left\langle\nabla^{2} V \nabla u, \nabla u\right\rangle \mathrm{d} \mu\right)^{1 / 2} \\
> & \leq\left(\int\left\langle\left(\nabla^{2} V\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \mu\right)^{1 / 2}\left(\int f^{2} \mathrm{~d} \mu\right)^{1 / 2},
> \end{aligned}
> $$
>
> where in the last inequality we also used Bochner’s identity and the fact that $f=$ $L_{\mu} u$. The claim now follows immediately. $\square$



Legendre transform. Given a convex function $f: \mathbb{R}^{n} \rightarrow(-\infty, \infty]$, its Legendre transform is

$$
f^{*}(x)=\sup _{y \in \mathbb{R}^{n}}(\langle x, y\rangle-f(y)) .
$$

If $f$ is smooth and strictly convex, then

$$
f(x)+f^{*}(\nabla f(x))=\langle\nabla f(x), x\rangle,
$$

and $\nabla f^{*}(\nabla f(x))=x$. Given convex functions $\left.f_{0}, f_{1}: \mathbb{R}^{n} \rightarrow(-\infty, \infty]\right)$ and $0 \leq t \leq 1$, consider the inf-convolution $f_{t}$ defined by

$$
f_{t}(z)=\left((1-t) f_{0} \star t f_{1}\right)(z)=\inf _{(1-t) x+t y=z}\left((1-t) f_{0}(x)+t f_{1}(y)\right) .
$$

Then

$$
f_{t}^{*}=(1-t) f_{0}^{*}+t f_{1}^{*} .
$$

In other words, the Legendre transform linearizes the inf-convolution. Of key importance for us will be the first and second variation formulas for the Legendre transform. These are well-known, but we provide a proof sketch for convenience:

**Lemma 2.2**. Let $I \subset \mathbb{R}$ be an open interval, and let

$$
(x, t) \longmapsto f_{t}(x)
$$

be a $C^{2}$ function on $\mathbb{R}^{n} \times I$. Assume that there exists $m>0$ such that

$$
\nabla^{2} f_{t}(x) \succeq m \operatorname{Id}
$$

for every $x \in \mathbb{R}^{n}$ and $t \in I$. Then $f_{t}^{*}$ is finite and $C^{2}$ on $\mathbb{R}^{n}$. Moreover, for every $y \in \mathbb{R}^{n}$,

$$
\frac{\mathrm{d}}{\mathrm{~d} t} f_{t}^{*}(y)=-\dot{f}_{t}\left(\nabla f_{t}^{*}(y)\right),
$$

and

$$
\begin{aligned}
\frac{\mathrm{d}^{2}}{\mathrm{~d} t^{2}} f_{t}^{*}(y)= & -\ddot{f}_{t}\left(\nabla f_{t}^{*}(y)\right) \\
& +\left\langle\left(\nabla^{2} f_{t}\left(\nabla f_{t}^{*}(y)\right)\right)^{-1} \nabla \dot{f}_{t}\left(\nabla f_{t}^{*}(y)\right), \nabla \dot{f}_{t}\left(\nabla f_{t}^{*}(y)\right)\right\rangle .
\end{aligned}
$$

> [!proof]- Proof
> The lower Hessian bound implies that $f_{t}$ is superlinear and strictly convex. Hence, for every $y \in \mathbb{R}^{n}$, the supremum defining $f_{t}^{*}(y)$ is attained at a unique point
>
> $$
> x_{t}=\nabla f_{t}^{*}(y),
> $$
>
> characterized by
>
> $$
> \nabla f_{t}\left(x_{t}\right)=y .
> $$
>
> Thus
>
> $$
> f_{t}^{*}(y)=\left\langle y, x_{t}\right\rangle-f_{t}\left(x_{t}\right) .
> $$
>
> Differentiating with respect to $t$, and using $\nabla f_{t}\left(x_{t}\right)=y$, gives
>
> $$
> \frac{\mathrm{d}}{\mathrm{~d} t} f_{t}^{*}(y)=-\dot{f}_{t}\left(x_{t}\right) .
> $$
>
> Differentiating the identity $\nabla f_{t}\left(x_{t}\right)=y$, we obtain
>
> $$
> \nabla \dot{f}_{t}\left(x_{t}\right)+\nabla^{2} f_{t}\left(x_{t}\right) \dot{x}_{t}=0,
> $$
>
> and therefore
>
> $$
> \dot{x}_{t}=-\left(\nabla^{2} f_{t}\left(x_{t}\right)\right)^{-1} \nabla \dot{f}_{t}\left(x_{t}\right) .
> $$
>
> Differentiating the first-variation formula once more now gives
>
> $$
> \begin{aligned}
> \frac{\mathrm{d}^{2}}{\mathrm{~d} t^{2}} f_{t}^{*}(y) & =-\ddot{f}_{t}\left(x_{t}\right)-\left\langle\nabla \dot{f}_{t}\left(x_{t}\right), \dot{x}_{t}\right\rangle \\
> & =-\ddot{f}_{t}\left(x_{t}\right)+\left\langle\left(\nabla^{2} f_{t}\left(x_{t}\right)\right)^{-1} \nabla \dot{f}_{t}\left(x_{t}\right), \nabla \dot{f}_{t}\left(x_{t}\right)\right\rangle .
> \end{aligned}
> $$
>
> Substituting $x_{t}=\nabla f_{t}^{*}(y)$ proves the result. $\square$



## 3. Second variation of Prékopa-Leindler

In this section we prove Theorem 1.1. We begin with an improved Brascamp-Lieb inequality for even functions.

**Proposition 3.1**. Let $V: \mathbb{R}^{n} \rightarrow \mathbb{R}$ be an even $C^{2}$ function which satisfies $\nabla^{2} V \succeq$ $c \operatorname{Id}$ for some $c>0$. Let $\mu$ be the probability measure with density $\frac{1}{Z} e^{-V}$. Then for every smooth even function $f: \mathbb{R}^{n} \rightarrow \mathbb{R}$ we have

$$
\operatorname{Var}_{\mu} f \leq \int\left\langle\left(\nabla^{2} V+c \mathrm{Id}\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \mu .
$$

Note that one can obtain Proposition 3.1 as a corollary of Theorem 1.7. Still, we will give a more standard $L^{2}$-type proof.

> [!proof]- Proof
> We may assume $f$ is compactly supported and $\int f \mathrm{~d} \mu=0$. Choose $u: \mathbb{R}^{n} \rightarrow$ $\mathbb{R}$ which solves $L_{\mu} u=f$. Since $V$ and $f$ are even, the solution $u$ is also even. Hence each derivative $u_{i}$ is odd and has mean zero. Using the fact that $\nabla^{2} V \succeq c \mathrm{Id}$ and the usual Brascamp-Lieb inequality for $\mu$ we obtain
>
> $$
> c \int|\nabla u|^{2} \mathrm{~d} \mu=c \sum_{i=1}^{n} \int u_{i}^{2} \mathrm{~d} \mu \leq \sum_{i=1}^{n} \int\left|\nabla u_{i}\right|^{2} \mathrm{~d} \mu=\int\left\|\nabla^{2} u\right\|_{H S}^{2} \mathrm{~d} \mu .
> $$
>
> Using this and the Bochner identity (15) we deduce that
>
> $$
> \int f^{2} \mathrm{~d} \mu \geq \int\left\langle\left(\nabla^{2} V+c \mathrm{Id}\right) \nabla u, \nabla u\right\rangle \mathrm{d} \mu .
> $$
>
> The rest of the proof is identical to the proof given in Theorem 2.1. Using integration by parts and the Cauchy-Schwarz inequality we have
>
> $$
> \begin{aligned}
> \int f^{2} \mathrm{~d} \mu= & \int f L_{\mu} u \mathrm{~d} \mu=-\int\langle\nabla f, \nabla u\rangle \mathrm{d} \mu \\
> \leq & \left(\int\left\langle\left(\nabla^{2} V+c \mathrm{Id}\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \mu\right)^{1 / 2} \\
> & \times\left(\int\left\langle\left(\nabla^{2} V+c \mathrm{Id}\right) \nabla u, \nabla u\right\rangle \mathrm{d} \mu\right)^{1 / 2} \\
> \leq & \left(\int\left\langle\left(\nabla^{2} V+c \mathrm{Id}\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \mu\right)^{1 / 2}\left(\int f^{2} \mathrm{~d} \mu\right)^{1 / 2} .
> \end{aligned}
> $$
>
> This proves the result. $\square$



Next, we explain the well-known connection between the Prékopa-Leindler inequality and the Brascamp-Lieb inequality.

**Proposition 3.2**. Let $f_{0}, f_{1} \in C^{2}\left(\mathbb{R}^{n}\right)$, and assume that there exist constants $0<$ $m \leq M<\infty$ such that

$$
m \operatorname{Id} \preceq \nabla^{2} f_{0}(x), \nabla^{2} f_{1}(x) \preceq M \mathrm{Id} \quad \text { for every } x \in \mathbb{R}^{n} .
$$

For $0 \leq t \leq 1$, define

$$
f_{t}^{*}=(1-t) f_{0}^{*}+t f_{1}^{*}
$$

and

$$
\psi_{t}(x)=\left(f_{1}^{*}-f_{0}^{*}\right)\left(\nabla f_{t}(x)\right) .
$$

Let $\nu$ be a nonzero Borel measure on $\mathbb{R}^{n}$. Assume that, for some a satisfying $0<a<m / 2$,

$$
\int_{\mathbb{R}^{n}} e^{-a|x|^{2}} \mathrm{~d} \nu(x)<\infty .
$$

Set

$$
\alpha(t)=\int_{\mathbb{R}^{n}} e^{-f_{t}} \mathrm{~d} \nu
$$

and let $\mu_{t}$ be the probability measure defined by

$$
\frac{\mathrm{d} \mu_{t}}{\mathrm{~d} \nu}=\frac{e^{-f_{t}}}{\alpha(t)} .
$$

Then $\alpha$ is positive and twice differentiable on (0, 1), and

$$
(\log \alpha)^{\prime \prime}(t) \leq 0
$$

is equivalent to

$$
\operatorname{Var}_{\mu_{t}}\left(\psi_{t}\right) \leq \int_{\mathbb{R}^{n}}\left\langle\left(\nabla^{2} f_{t}\right)^{-1} \nabla \psi_{t}, \nabla \psi_{t}\right\rangle \mathrm{d} \mu_{t} .
$$

Consequently, $\alpha$ is log-concave on \[0, 1\] if and only if the preceding inequality holds for every $0<t<1$.

> [!proof]- Proof
> The Hessian bounds on $f_{0}$ and $f_{1}$ imply
>
> $$
> \frac{1}{M} \operatorname{Id} \preceq \nabla^{2} f_{0}^{*}, \nabla^{2} f_{1}^{*} \preceq \frac{1}{m} \operatorname{Id} .
> $$
>
> Therefore
>
> $$
> \frac{1}{M} \operatorname{Id} \preceq \nabla^{2}\left((1-t) f_{0}^{*}+t f_{1}^{*}\right) \preceq \frac{1}{m} \mathrm{Id},
> $$
>
> and hence
>
> $$
> m \operatorname{Id} \preceq \nabla^{2} f_{t} \preceq M \operatorname{Id}
> $$
>
> for every $0 \leq t \leq 1$. Applying Lemma 2.2 to the family
>
> $$
> (1-t) f_{0}^{*}+t f_{1}^{*},
> $$
>
> whose Legendre transform is $f_{t}$, gives
>
> $$
> \dot{f}_{t}=-\psi_{t} .
> $$
>
> The second-variation formula gives
>
> $$
> \ddot{f}_{t}=\left\langle\left(\nabla^{2} f_{t}\right)^{-1} \nabla \psi_{t}, \nabla \psi_{t}\right\rangle .
> $$
>
> The uniform Hessian bounds also imply, uniformly in $t \in[0,1]$,
>
> $$
> f_{t}(x) \geq \frac{m}{2}|x|^{2}-C(1+|x|),
> $$
>
> as well as
>
> $$
> \left|\psi_{t}(x)\right| \leq C\left(1+|x|^{2}\right), \quad\left|\nabla \psi_{t}(x)\right| \leq C(1+|x|) .
> $$
>
> Together with the assumption on $\nu$, these estimates justify differentiation under the integral sign. We therefore have
>
> $$
> \alpha^{\prime}(t)=-\int_{\mathbb{R}^{n}} \dot{f}_{t} e^{-f_{t}} \mathrm{~d} \nu=\int_{\mathbb{R}^{n}} \psi_{t} e^{-f_{t}} \mathrm{~d} \nu
> $$
>
> and
>
> $$
> \begin{aligned}
> \alpha^{\prime \prime}(t) & =\int_{\mathbb{R}^{n}}\left(\dot{f}_{t}^{2}-\ddot{f}_{t}\right) e^{-f_{t}} \mathrm{~d} \nu \\
> & =\int_{\mathbb{R}^{n}}\left(\psi_{t}^{2}-\left\langle\left(\nabla^{2} f_{t}\right)^{-1} \nabla \psi_{t}, \nabla \psi_{t}\right\rangle\right) e^{-f_{t}} \mathrm{~d} \nu .
> \end{aligned}
> $$
>
> Dividing by $\alpha(t)$, we obtain
>
> $$
> (\log \alpha)^{\prime \prime}(t)=\operatorname{Var}_{\mu_{t}}\left(\psi_{t}\right)-\int_{\mathbb{R}^{n}}\left\langle\left(\nabla^{2} f_{t}\right)^{-1} \nabla \psi_{t}, \nabla \psi_{t}\right\rangle \mathrm{d} \mu_{t} .
> $$
>
> This proves the equivalence. $\square$



> [!proof]- Proof of Theorem 1
> 1. Write $f_{0}=f$ and $f_{1}=g$. It is enough to prove the result when
>
> $$
> h=f_{t}=\left((1-t) f_{0}^{*}+t f_{1}^{*}\right)^{*}
> $$
>
> because the assumption of the theorem is exactly that $h \leq f_{t}$, and hence $e^{-h} \geq e^{-f_{t}}$. By approximation, we may assume $f_{0}$ and $f_{1}$ satisfy the regularity assumptions of Proposition 3.2 (Since $m \geq 2 c$, the integrability hypothesis in Proposition 3.2 is satisfied by choosing $c / 2<a<m / 2$.). The assumptions of the theorem then imply that $\nabla^{2} f_{0}, \nabla^{2} f_{1} \succeq 2 c \cdot \mathrm{Id}$. Using the relation
>
> $$
> f_{t}^{*}=(1-t) f_{0}^{*}+t f_{1}^{*},
> $$
>
> and the formula $\nabla^{2} f_{t}^{*}(x)=\left(\nabla^{2} f_{t}\left(\nabla f_{t}^{*}(x)\right)\right)^{-1}$, it follows that $\nabla^{2} f_{t} \succeq 2 c$. Id for all $t \in[0,1]$.
>
> Next we define
>
> $$
> \alpha(t)=\int e^{-f_{t}(x)} e^{\frac{c}{2}|x|^{2}} \mathrm{~d} x=\int e^{-f_{t}} \mathrm{~d} \nu,
> $$
>
> where $\nu$ has density $e^{\frac{c}{2}|x|^{2}}$. By Proposition 3.2 we know that the inequality $(\log \alpha)^{\prime \prime}(t) \leq$ 0 is equivalent to
>
> $$
> \operatorname{Var}_{\mu_{t}}\left(\psi_{t}\right) \leq \int\left\langle\left(\nabla^{2} f_{t}\right)^{-1} \nabla \psi_{t}, \nabla \psi_{t}\right\rangle \mathrm{d} \mu_{t},
> $$
>
> where $\psi_{t}=\left(f_{1}^{*}-f_{0}^{*}\right) \circ \nabla f_{t}$ and $\frac{\mathrm{d} \mu_{t}}{\mathrm{~d} \nu}=\frac{1}{Z_{t}} e^{-f_{t}}$. In other words, $\mu_{t}$ has density proportional to $e^{-V_{t}}$, where $V_{t}=f_{t}-\frac{c}{2}|x|^{2}$. But then $\nabla^{2} V_{t} \succeq(2 c-c) \cdot \mathrm{Id}=c \mathrm{Id}$, and $\nabla^{2} f_{t}=\nabla^{2} V_{t}+c \mathrm{Id}$, so the validity of (18) follows immediately from Proposition 3.1 (note that $\psi_{t}$ is even since $f_{0}^{*}, f_{1}^{*}$ and $f_{t}$ are all even).
>
> It follows that $(\log \alpha)^{\prime \prime}(t) \leq 0$ for all $t \in[0,1]$, so $\alpha$ is $\log$-concave. Therefore
>
> $$
> \alpha(t) \geq \alpha(0)^{1-t} \alpha(1)^{t},
> $$
>
> which is the desired inequality. $\square$



## 4. A generalized log-Sobolev inequality

We start by restating Theorem 1.2. Throughout this section, all unspecified integrals are over $\mathbb{R}^{n}$.

**Theorem 4.1** (Minkowski’s first inequality for functions, or generalized log-Sobolev inequality). Let $F: \mathbb{R}^{n} \rightarrow \mathbb{R}$ be convex, and let $G: \mathbb{R}^{n} \rightarrow \mathbb{R} \cup\{+\infty\}$ be a proper lower semicontinuous convex function. Assume that

$$
0<Z_{F}:=\int_{\mathbb{R}^{n}} e^{-F} d x<\infty, \quad 0<Z_{G}:=\int_{\mathbb{R}^{n}} e^{-G} d x<\infty .
$$

Then

$$
\int_{\mathbb{R}^{n}} G^{*}(\nabla F) e^{-F} d x \geq \int_{\mathbb{R}^{n}} F^{*}(\nabla F) e^{-F} d x+Z_{F} \log \frac{Z_{G}}{Z_{F}} .
$$

Equivalently,

$$
\int_{\mathbb{R}^{n}} G^{*}(\nabla F) e^{-F} d x \geq n Z_{F}-\int_{\mathbb{R}^{n}} F e^{-F} d x+Z_{F} \log \frac{Z_{G}}{Z_{F}} .
$$

Here $\nabla F$ is understood almost everywhere, and the integral on the left-hand side is understood as an extended integral in $(-\infty,+\infty]$.

In particular, if $Z_{F}=Z_{G}$, then

$$
\int_{\mathbb{R}^{n}} G^{*}(\nabla F) e^{-F} d x \geq \int_{\mathbb{R}^{n}} F^{*}(\nabla F) e^{-F} d x
$$

Thus, among the admissible convex functions $G$ satisfying $Z_{G}=Z_{F}$, the left-hand side is minimized at $G=F$.

Proof. We divide the proof into the regular case and an approximation argument. Step 1: the regular case. Assume that $F, G \in C^{2}\left(\mathbb{R}^{n}\right)$ and that there exist constants $0<m \leq M<\infty$ such that

$$
m I \leq \nabla^{2} F(x), \nabla^{2} G(x) \leq M I \quad \text { for every } x \in \mathbb{R}^{n} .
$$

For $0 \leq t \leq 1$, define

$$
H_{t}=(1-t) F^{*}+t G^{*}, \quad F_{t}=H_{t}^{*}, \quad \alpha(t)=\int_{\mathbb{R}^{n}} e^{-F_{t}} d x
$$

The Prékopa-Leindler inequality implies that $t \mapsto \log \alpha(t)$ is concave. Since $F_{0}=F$ and $F_{1}=G$, we obtain

$$
\frac{\alpha^{\prime}(0)}{\alpha(0)} \geq \log \alpha(1)-\log \alpha(0)=\log \frac{Z_{G}}{Z_{F}} .
$$

For every $x$ and $t$, the supremum defining $F_{t}(x)$ has a unique maximizer $y_{t}(x)$ under our assumption. Thus

$$
F_{t}(x)=\left\langle x, y_{t}(x)\right\rangle-(1-t) F^{*}\left(y_{t}(x)\right)-t G^{*}\left(y_{t}(x)\right) .
$$

Differentiating this identity in $t$, and using Lemma 2.2, gives

$$
\frac{\partial}{\partial t} F_{t}(x)=F^{*}\left(y_{t}(x)\right)-G^{*}\left(y_{t}(x)\right) .
$$

At $t=0$, the maximizing point is

$$
y_{0}(x)=\nabla F(x) .
$$

Consequently,

$$
\left.\frac{\partial}{\partial t}\right|_{t=0+} F_{t}(x)=F^{*}(\nabla F(x))-G^{*}(\nabla F(x)) .
$$

The two-sided Hessian bounds imply uniform quadratic estimates for $F_{t}$, for $t$ in a neighborhood of zero. More precisely, there are constants $c, C>0$ such that

$$
F_{t}(x) \geq c|x|^{2}-C
$$

and

$$
\left|\frac{\partial}{\partial t} F_{t}(x)\right| \leq C\left(1+|x|^{2}\right) .
$$

Therefore differentiation under the integral sign is justified, and

$$
\alpha^{\prime}(0)=\int_{\mathbb{R}^{n}}\left(G^{*}(\nabla F)-F^{*}(\nabla F)\right) e^{-F} d x .
$$

Substitution into (21) gives

$$
\int_{\mathbb{R}^{n}} G^{*}(\nabla F) e^{-F} d x \geq \int_{\mathbb{R}^{n}} F^{*}(\nabla F) e^{-F} d x+Z_{F} \log \frac{Z_{G}}{Z_{F}} .
$$

In view of our regularity assumption, Fenchel’s identity and integration by parts give

$$
F^{*}(\nabla F(x))=\langle x, \nabla F(x)\rangle-F(x)
$$

and

$$
\int_{\mathbb{R}^{n}}\langle x, \nabla F(x)\rangle e^{-F(x)} d x=n Z_{F} .
$$

Hence

$$
\int_{\mathbb{R}^{n}} F^{*}(\nabla F) e^{-F} d x=n Z_{F}-\int_{\mathbb{R}^{n}} F e^{-F} d x .
$$

This proves both formulations in the regular case.

## Step 2: approximation.

We first record some standard integrability facts. Put

$$
f=e^{-F} .
$$

Since $F$ is finite and convex and $f$ is integrable, there exist constants $c, C>0$ such that

$$
f(x) \leq C e^{-c|x|} .
$$

Moreover,

$$
f \in W^{1,1}\left(\mathbb{R}^{n}\right), \quad \int_{\mathbb{R}^{n}}(1+|x|)|\nabla f(x)| d x<\infty .
$$

For completeness, these assertions follow from the coarea formula. Indeed, the superlevel sets of $f$ are bounded convex sets contained in balls whose radii are bounded by $C(1+|\log t|)$. Monotonicity of the surface area of convex bodies under inclusion therefore gives

$$
\int_{0}^{\|f\|_{\infty}}(1+|\log t|)^{n} d t<\infty
$$

as an upper bound for the relevant coarea integrals. In particular,

$$
\int_{\mathbb{R}^{n}} \nabla F e^{-F} d x=-\int_{\mathbb{R}^{n}} \nabla f d x=0 .
$$

Also, $F e^{-F}=-f \log f$ is integrable. If $x_{0} \in \operatorname{dom} G$, then

$$
G^{*}(y) \geq\left\langle x_{0}, y\right\rangle-G\left(x_{0}\right) .
$$

Together with (22), this shows that the negative part of $G^{*}(\nabla F) e^{-F}$ is integrable. Thus the left-hand side of the theorem is well-defined as an extended integral. Part 2a: regular $F$ and $G$ with bounded effective domain. Assume that $F$ satisfies the regularity assumptions of Step 1 and that

$$
D:=\overline{\operatorname{dom} G}
$$

is compact. Set

$$
H=G^{*} .
$$

Then $H$ is finite and globally Lipschitz. Let $L$ be a Lipschitz constant for $H$. Choose a smooth nonnegative symmetric mollifier $\rho$, supported in the Euclidean unit ball and satisfying $\int \rho=1$, and put

$$
\rho_{\delta}(y)=\delta^{-n} \rho(y / \delta), \quad K_{\delta}=H * \rho_{\delta}, \quad H_{\delta}(y)=K_{\delta}(y)+\frac{\delta}{2}|y|^{2} .
$$

Since $\rho_{\delta}$ is centered, convexity and Lipschitz continuity of $H$ give

$$
H(y) \leq K_{\delta}(y) \leq H(y)+c_{\rho} L \delta,
$$

where $c_{\rho}$ depends only on $\rho$. Moreover,

$$
\delta I \leq \nabla^{2} H_{\delta} \leq\left(\delta+\frac{C_{\rho} L}{\delta}\right) I .
$$

Define

$$
G_{\delta}=H_{\delta}^{*} .
$$

The preceding two-sided Hessian bounds imply corresponding two-sided positive Hessian bounds for $G_{\delta}$. Thus $G_{\delta}$ satisfies the regularity assumptions of Step 1.

We claim that

$$
\int_{\mathbb{R}^{n}} e^{-G_{\delta}} d x \longrightarrow Z_{G} .
$$

Let

$$
G_{\delta}^{\mathrm{MY}}(x)=\inf _{z \in \mathbb{R}^{n}}\left\{G(z)+\frac{|x-z|^{2}}{2 \delta}\right\}
$$

be the Moreau envelope of $G$. From (24) and the order-reversing property of the Legendre transform, we obtain

$$
G-c_{\rho} L \delta \leq K_{\delta}^{*} \leq G .
$$

Since

$$
G_{\delta}=K_{\delta}^{*} \square \frac{|\cdot|^{2}}{2 \delta},
$$

it follows that

$$
G_{\delta}^{\mathrm{MY}}-c_{\rho} L \delta \leq G_{\delta} \leq G .
$$

Because $G_{\delta}^{\mathrm{MY}} \rightarrow G$ pointwise in the extended sense, we have $G_{\delta} \rightarrow G$ pointwise in the extended sense.

Since $D$ is compact and $G$ is bounded below on its effective domain, there is $b \in \mathbb{R}$ such that

$$
G_{\delta}^{\mathrm{MY}}(x) \geq b+\frac{\operatorname{dist}(x, D)^{2}}{2 \delta} .
$$

Consequently, for $0<\delta \leq 1$, the functions $e^{-G_{\delta}}$ are dominated by a fixed integrable function proportional to

$$
\exp \left(-\frac{\operatorname{dist}(x, D)^{2}}{2}\right) .
$$

Dominated convergence proves (25). Applying Step 1 to $F$ and $G_{\delta}$, whose conjugate is $H_{\delta}$, gives

$$
\int_{\mathbb{R}^{n}} H_{\delta}(\nabla F) e^{-F} d x \geq n Z_{F}-\int_{\mathbb{R}^{n}} F e^{-F} d x+Z_{F} \log \frac{\int e^{-G_{\delta}}}{Z_{F}} .
$$

On the other hand, (24) gives

$$
H_{\delta}(y) \leq H(y)+c_{\rho} L \delta+\frac{\delta}{2}|y|^{2} .
$$

Since the Hessian bounds on $F$ imply

$$
\int_{\mathbb{R}^{n}}|\nabla F|^{2} e^{-F} d x<\infty,
$$

we may let $\delta \downarrow 0$ and obtain

$$
\int_{\mathbb{R}^{n}} G^{*}(\nabla F) e^{-F} d x \geq n Z_{F}-\int_{\mathbb{R}^{n}} F e^{-F} d x+Z_{F} \log \frac{Z_{G}}{Z_{F}} .
$$

Part 2b: arbitrary $F$ and $G$ with bounded effective domain. Continue to assume that $\overline{\operatorname{dom} G}$ is compact, and write again

$$
H=G^{*} .
$$

Thus $H$ is finite and globally Lipschitz. Let $\gamma_{s}$ denote the centered Gaussian density with covariance $s I$, and define

$$
f_{s}=f * \gamma_{s}, \quad F_{s}=-\log f_{s} .
$$

By Prékopa’s theorem, $F_{s}$ is convex. It is also smooth, and the Gaussian differentiation formula gives

$$
0 \leq \nabla^{2} F_{s} \leq \frac{1}{s} I .
$$

For $\varepsilon>0$, define

$$
F_{s, \varepsilon}(x)=F_{s}(x)+\frac{\varepsilon}{2}|x|^{2} .
$$

Then

$$
\varepsilon I \leq \nabla^{2} F_{s, \varepsilon} \leq\left(\frac{1}{s}+\varepsilon\right) I .
$$

Therefore Part 2a applies to $F_{s, \varepsilon}$ and $G$. Letting $\varepsilon \downarrow 0$, by monotone convergence theorem, we have

$$
\int_{\mathbb{R}^{n}} e^{-F_{s, \varepsilon}} d x \longrightarrow \int_{\mathbb{R}^{n}} f_{s} d x=Z_{F}
$$

and, by dominated convergence,

$$
\int_{\mathbb{R}^{n}} F_{s, \varepsilon} e^{-F_{s, \varepsilon}} d x \longrightarrow \int_{\mathbb{R}^{n}} F_{s} f_{s} d x .
$$

Since $H$ is Lipschitz, $\nabla F_{s}$ has at most linear growth, and $f_{s}$ has exponential tails, we also have

$$
\int_{\mathbb{R}^{n}} H\left(\nabla F_{s, \varepsilon}\right) e^{-F_{s, \varepsilon}} d x \longrightarrow \int_{\mathbb{R}^{n}} H\left(\nabla F_{s}\right) f_{s} d x .
$$

It follows from (27) that

$$
\int_{\mathbb{R}^{n}} H\left(\nabla F_{s}\right) f_{s} d x \geq n Z_{F}-\int_{\mathbb{R}^{n}} F_{s} f_{s} d x+Z_{F} \log \frac{Z_{G}}{Z_{F}} .
$$

We now compare the regularized left-hand side with the original one. Since

$$
\nabla f=-f \nabla F,
$$

differentiation of the convolution gives

$$
\nabla F_{s}(x) f_{s}(x)=\int_{\mathbb{R}^{n}} \nabla F(y) f(y) \gamma_{s}(x-y) d y .
$$

Thus $\nabla F_{s}(x)$ is the barycenter of $\nabla F(y)$ with respect to the probability measure

$$
\frac{f(y) \gamma_{s}(x-y)}{f_{s}(x)} d y .
$$

Convexity of $H$ therefore yields

$$
H\left(\nabla F_{s}(x)\right) f_{s}(x) \leq \int_{\mathbb{R}^{n}} H(\nabla F(y)) f(y) \gamma_{s}(x-y) d y .
$$

Integrating in $x$ gives the crucial estimate

$$
\int_{\mathbb{R}^{n}} H\left(\nabla F_{s}\right) f_{s} d x \leq \int_{\mathbb{R}^{n}} H(\nabla F) f d x .
$$

Finally, $f_{s} \rightarrow f$ pointwise and locally uniformly. The exponential tail estimate for $f$ implies, uniformly for $0<s \leq 1$, that

$$
f_{s}(x) \leq C^{\prime} e^{-c^{\prime}|x|} .
$$

It follows by dominated convergence that

$$
\int_{\mathbb{R}^{n}} f_{s} \log f_{s} d x \longrightarrow \int_{\mathbb{R}^{n}} f \log f d x,
$$

or equivalently,

$$
\int_{\mathbb{R}^{n}} F_{s} f_{s} d x \longrightarrow \int_{\mathbb{R}^{n}} F e^{-F} d x .
$$

Combining (28), (29), and (30), and then letting $s \downarrow 0$, proves (20) whenever $\overline{\operatorname{dom} G}$ is compact. Part 2c: arbitrary $G$. Choose $x_{0} \in \operatorname{dom} G$. For all sufficiently large $R$, let

$$
G_{R}=G+\iota_{\overline{B_{R}}},
$$

where $\iota_{\overline{B_{R}}}$ is zero on $\overline{B_{R}}$ and $+\infty$ outside $\overline{B_{R}}$. Then

$$
e^{-G_{R}}=e^{-G} \mathbf{1}_{\overline{B_{R}}}, \quad Z_{G_{R}} \uparrow Z_{G} .
$$

Moreover,

$$
G_{R}^{*}(y)=\sup _{x \in \overline{B_{R}}}\{\langle x, y\rangle-G(x)\} \uparrow G^{*}(y) .
$$

For every $R \geq\left|x_{0}\right|$,

$$
G_{R}^{*}(y) \geq\left\langle x_{0}, y\right\rangle-G\left(x_{0}\right) .
$$

Consequently,

$$
G_{R}^{*}(\nabla F)-\left\langle x_{0}, \nabla F\right\rangle+G\left(x_{0}\right)
$$

is a nonnegative increasing sequence. By monotone convergence and (22),

$$
\int_{\mathbb{R}^{n}} G_{R}^{*}(\nabla F) e^{-F} d x \uparrow \int_{\mathbb{R}^{n}} G^{*}(\nabla F) e^{-F} d x .
$$

Applying the already proved compact-domain case to $G_{R}$ and letting $R \rightarrow \infty$ proves (20) for arbitrary $G$.

It remains to identify the first two terms on the right-hand side. The exponential tail estimate implies that $F$ is coercive, so it has a minimizer $a \in \mathbb{R}^{n}$. By convexity,

$$
\langle x-a, \nabla F(x)\rangle \geq 0
$$

at every differentiability point of $F$. Let $\chi_{R}$ be radial cutoff functions centered at $a$, increasing pointwise to one, such that

$$
\left|(x-a) \cdot \nabla \chi_{R}(x)\right| \leq C
$$

and $\nabla \chi_{R}$ is supported in $\{R \leq|x-a| \leq 2 R\}$. Integration by parts gives

$$
\begin{aligned}
\int_{\mathbb{R}^{n}} \chi_{R}\langle x-a, \nabla F\rangle e^{-F} d x & =-\int_{\mathbb{R}^{n}} \chi_{R}\langle x-a, \nabla f\rangle d x \\
& =n \int_{\mathbb{R}^{n}} \chi_{R} f d x+\int_{\mathbb{R}^{n}}\left\langle x-a, \nabla \chi_{R}\right\rangle f d x .
\end{aligned}
$$

The last term tends to zero as $R \rightarrow \infty$. Since the integrand on the left is nonnegative, monotone convergence yields

$$
\int_{\mathbb{R}^{n}}\langle x-a, \nabla F\rangle e^{-F} d x=n Z_{F} .
$$

Together with (23), this gives

$$
\int_{\mathbb{R}^{n}}\langle x, \nabla F\rangle e^{-F} d x=n Z_{F} .
$$

Finally, Fenchel’s identity gives almost everywhere

$$
F^{*}(\nabla F(x))=\langle x, \nabla F(x)\rangle-F(x) .
$$

Therefore

$$
\int_{\mathbb{R}^{n}} F^{*}(\nabla F) e^{-F} d x=n Z_{F}-\int_{\mathbb{R}^{n}} F e^{-F} d x .
$$

Substituting this identity into (20) proves (19). $\square$

**Remark 4.2**. Let $K, L \subset \mathbb{R}^{n}$ be convex bodies. We first assume that $|K|=|L|$. For $m>0$, set

$$
F_{m}=m d_{K}, \quad G_{m}=m d_{L},
$$

and

$$
A_{m}=\int_{\mathbb{R}^{n}} e^{-m d_{K}} d x, \quad B_{m}=\int_{\mathbb{R}^{n}} e^{-m d_{L}} d x
$$

The conjugates of these functions are

$$
F_{m}^{*}=h_{K}+\iota_{m B_{2}^{n}}, \quad G_{m}^{*}=h_{L}+\iota_{m B_{2}^{n}} .
$$

Since $\nabla F_{m}=m \nabla d_{K} \in m B_{2}^{n}$ almost everywhere, Theorem 4.1 gives

$$
\int_{\mathbb{R}^{n}}\left(h_{L}\left(m \nabla d_{K}\right)-h_{K}\left(m \nabla d_{K}\right)\right) e^{-m d_{K}} d x \geq A_{m} \log \frac{B_{m}}{A_{m}} .
$$

For any convex body $M$, the coarea formula gives

$$
\begin{aligned}
\int_{\mathbb{R}^{n}} h_{M}\left(m \nabla d_{K}\right) e^{-m d_{K}} d x & =m \int_{0}^{\infty} e^{-m r} \int_{\partial\left(K+r B_{2}^{n}\right)} h_{M}\left(n_{K+r B_{2}^{n}}\right) d \mathcal{H}^{n-1} d r \\
& =n \int_{0}^{\infty} e^{-s} V_{1}\left(K+\frac{s}{m} B_{2}^{n}, M\right) d s
\end{aligned}
$$

Here we used

$$
\int_{\partial C} h_{M}\left(n_{C}\right) d \mathcal{H}^{n-1}=n V_{1}(C, M) .
$$

Therefore, by continuity of mixed volumes and dominated convergence,

$$
\lim _{m \rightarrow \infty} \int_{\mathbb{R}^{n}} h_{M}\left(m \nabla d_{K}\right) e^{-m d_{K}} d x=n V_{1}(K, M)
$$

Indeed, for $m \geq 1$ the integrand is dominated by

$$
n e^{-s} V_{1}\left(K+s B_{2}^{n}, M\right),
$$

which is integrable because $V_{1}\left(K+s B_{2}^{n}, M\right)$ is a polynomial in $s$.

Moreover,

$$
A_{m} \longrightarrow|K|, \quad B_{m} \longrightarrow|L|,
$$

by dominated convergence. Since $|K|=|L|$, the right-hand side of (31) tends to zero. Passing to the limit gives

$$
V_{1}(K, L) \geq V_{1}(K, K)=|K| .
$$

For arbitrary $K$ and $L$, apply the equal-volume case to $K$ and $\lambda L$, where

$$
\lambda=\left(\frac{|K|}{|L|}\right)^{1 / n} .
$$

Using $V_{1}(K, \lambda L)=\lambda V_{1}(K, L)$, we obtain

$$
V_{1}(K, L) \geq|K|^{\frac{n-1}{n}}|L|^{\frac{1}{n}},
$$

which is Minkowski’s first inequality. Recall that, for a nonnegative integrable function $\phi$ and a probability measure $\mu$, its entropy relative to $\mu$ is

$$
\operatorname{Ent}_{\mu}(\phi):=\int \phi \log \phi d \mu-\left(\int \phi d \mu\right) \log \left(\int \phi d \mu\right)
$$

where $0 \log 0=0$. Jensen’s inequality gives $\operatorname{Ent}_{\mu}(\phi) \geq 0$. For Lebesgue measure we write $\operatorname{Ent}(\phi)$. Notice that entropy relative to Lebesgue measure need not be nonnegative.

If $Z_{G}=1$ and $\phi=e^{-F}$, then

$$
\operatorname{Ent}(\phi)=-\int_{\mathbb{R}^{n}} F e^{-F} d x-\left(\int_{\mathbb{R}^{n}} e^{-F} d x\right) \log \left(\int_{\mathbb{R}^{n}} e^{-F} d x\right) .
$$

Thus Theorem 4.1 implies the following.

**Corollary 4.3**. Let $\phi=e^{-F}$ be a nonzero integrable log-concave function, and let $G: \mathbb{R}^{n} \rightarrow \mathbb{R} \cup\{+\infty\}$ be a proper lower semicontinuous convex function such that

$$
\int_{\mathbb{R}^{n}} e^{-G} d x=1 .
$$

Under the hypotheses of Theorem 4.1,

$$
\int_{\mathbb{R}^{n}} G^{*}\left(-\frac{\nabla \phi}{\phi}\right) \phi d x \geq n \int_{\mathbb{R}^{n}} \phi d x+\operatorname{Ent}(\phi) .
$$

The quotient $-\nabla \phi / \phi$ is taken on { $\phi>0\}$; the nonsmooth cases below follow by convex approximation.

We now record several special choices of $G$. Let $\omega_{n}=\left|B_{2}^{n}\right|$ and choose

$$
G^{*}(y)=|y|-\log \omega_{n} .
$$

Then

$$
G(x)=\iota_{B_{2}^{n}}(x)+\log \omega_{n}, \quad \int_{\mathbb{R}^{n}} e^{-G} d x=1
$$

The preceding corollary therefore gives the following result; see also Bobkov and Ledoux \[3\].

**Corollary 4.4** ( $L^{1}$ log-Sobolev inequality). Let $\phi$ be a nonzero nonnegative integrable log-concave function in $B V\left(\mathbb{R}^{n}\right)$. Then

$$
\operatorname{Ent}(\phi)+\left(n+\log \omega_{n}\right) \int_{\mathbb{R}^{n}} \phi d x \leq|D \phi|\left(\mathbb{R}^{n}\right) .
$$

In particular, if $\phi \in W^{1,1}\left(\mathbb{R}^{n}\right)$, then

$$
\operatorname{Ent}(\phi)+\left(n+\log \omega_{n}\right) \int_{\mathbb{R}^{n}} \phi d x \leq \int_{\mathbb{R}^{n}}|\nabla \phi| d x .
$$

Alternatively, choose

$$
G(x)=\frac{|x|^{2}}{2}+\frac{n}{2} \log (2 \pi) .
$$

Then

$$
G^{*}(y)=\frac{|y|^{2}}{2}-\frac{n}{2} \log (2 \pi), \quad \int_{\mathbb{R}^{n}} e^{-G} d x=1
$$

For a positive log-concave function $\phi$, the entropy form of Theorem 4.1 gives

$$
\operatorname{Ent}(\phi)+n \log (\sqrt{2 \pi} e) \int_{\mathbb{R}^{n}} \phi d x \leq \frac{1}{2} \int_{\mathbb{R}^{n}} \frac{|\nabla \phi|^{2}}{\phi} d x .
$$

Writing $\phi=f^{2}$ gives

$$
\operatorname{Ent}\left(f^{2}\right)+n \log (\sqrt{2 \pi} e) \int_{\mathbb{R}^{n}} f^{2} d x \leq 2 \int_{\mathbb{R}^{n}}|\nabla f|^{2} d x
$$

for nonnegative log-concave $f$. In fact, (33) is valid for every $f \in W^{1,2}\left(\mathbb{R}^{n}\right)$ and is equivalent to the classical Gaussian log-Sobolev inequality (in the partial case of log-concave functions):

**Corollary 4.5** (Classical Gaussian log-Sobolev inequality). Let $\gamma$ be the standard Gaussian probability measure on $\mathbb{R}^{n}$. Then, for every log-concave $g \in W^{1,2}(\gamma)$,

$$
\operatorname{Ent}_{\gamma}\left(g^{2}\right) \leq 2 \int_{\mathbb{R}^{n}}|\nabla g|^{2} d \gamma .
$$

**Remark 4.6**. In fact the above result is classical and holds for all $W^{1,2}(\gamma)$, not just log-concave ones.

Indeed, let

$$
\rho(x)=(2 \pi)^{-n / 2} e^{-|x|^{2} / 2}
$$

be the Gaussian density and set $f=g \sqrt{\rho}$. A direct integration by parts gives the identity

$$
\begin{aligned}
& 2 \int_{\mathbb{R}^{n}}|\nabla f|^{2} d x-\operatorname{Ent}\left(f^{2}\right)-n \log (\sqrt{2 \pi} e) \int_{\mathbb{R}^{n}} f^{2} d x \\
& \quad=2 \int_{\mathbb{R}^{n}}|\nabla g|^{2} d \gamma-\operatorname{Ent}_{\gamma}\left(g^{2}\right)
\end{aligned}
$$

which proves the equivalence. More generally, let $p>1$, let $q=p /(p-1)$, and set

$$
Z_{n, q}=\int_{\mathbb{R}^{n}} e^{-|x|^{q} / q} d x=\left|S^{n-1}\right| \int_{0}^{\infty} r^{n-1} e^{-r^{q} / q} d r
$$

Choose

$$
G^{*}(y)=\frac{|y|^{p}}{p}-\log Z_{n, q} .
$$

Since

$$
G(x)=\frac{|x|^{q}}{q}+\log Z_{n, q},
$$

we have $\int e^{-G}=1$.

**Corollary 4.7** ( $L^{p}$ log-Sobolev inequality). Let $p>1$, let $q=p /(p-1)$, and let $f$ be a nonzero nonnegative log-concave function in $W^{1, p}\left(\mathbb{R}^{n}\right)$. Then

$$
\operatorname{Ent}\left(f^{p}\right)+C_{n, p} \int_{\mathbb{R}^{n}} f^{p} d x \leq p^{p-1} \int_{\mathbb{R}^{n}}|\nabla f|^{p} d x,
$$

where

$$
C_{n, p}=n+\log Z_{n, q} .
$$

Equivalently,

$$
C_{n, p}=n+\log \left(\left|S^{n-1}\right| \int_{0}^{\infty} r^{n-1} e^{-r^{q} / q} d r\right) .
$$

> [!proof]- Proof
> Apply Corollary 4.3 to $\phi=f^{p}$. On $\{f>0\}$,
>
> $$
> -\frac{\nabla \phi}{\phi}=-p \frac{\nabla f}{f},
> $$
>
> and hence
>
> $$
> \begin{aligned}
> \int_{\mathbb{R}^{n}} G^{*}\left(-\frac{\nabla \phi}{\phi}\right) \phi d x= & p^{p-1} \int_{\mathbb{R}^{n}}|\nabla f|^{p} d x \\
> & -\left(\log Z_{n, q}\right) \int_{\mathbb{R}^{n}} f^{p} d x .
> \end{aligned}
> $$
>
> The conclusion follows. $\square$



The same $L^{p}$ inequality is valid without the log-concavity assumption, by the sharp Euclidean $L^{p}$ log-Sobolev inequality. The argument above only proves it directly on the log-concave class.

We finish with a version relative to an arbitrary log-concave probability measure.

**Theorem 4.8** (Weighted generalized log-Sobolev inequality). Let

$$
d \mu(x)=Z^{-1} e^{-V(x)} d x,
$$

where $V: \mathbb{R}^{n} \rightarrow \mathbb{R} \cup\{+\infty\}$ is proper, lower semicontinuous and convex, and $0<$ $Z<\infty$. Let $f: \mathbb{R}^{n} \rightarrow \mathbb{R}$ be convex and continuously differentiable, and let $G$ : $\mathbb{R}^{n} \rightarrow \mathbb{R} \cup\{+\infty\}$ be proper, lower semicontinuous and convex. Assume that

$$
0<\int e^{-f} d \mu<\infty, \quad 0<\int e^{-G} d \mu<\infty,
$$

and that, for some $\delta>0$,

$$
\int \exp \left(-f+\delta\left[G^{*}(\nabla f)-f^{*}(\nabla f)\right]_{+}\right) d \mu<\infty,
$$

while

$$
\int\left[G^{*}(\nabla f)-f^{*}(\nabla f)\right]_{-} e^{-f} d \mu<\infty .
$$

Then

$$
\begin{aligned}
\int G^{*}(\nabla f) e^{-f} d \mu \geq & \operatorname{Ent}_{\mu}\left(e^{-f}\right)+\int\langle x, \nabla f(x)\rangle e^{-f} d \mu \\
& +\left(\int e^{-f} d \mu\right) \log \left(\int e^{-G} d \mu\right) .
\end{aligned}
$$

In particular, if

$$
\int e^{-G} d \mu=1
$$

and $f$ attains its minimum at the origin, then

$$
\int G^{*}(\nabla f) e^{-f} d \mu \geq \operatorname{Ent}_{\mu}\left(e^{-f}\right) .
$$

This applies, in particular, when $f$ is even.

> [!proof]- Proof
> For $0<t<1$, let
>
> $$
> f_{t}=\left((1-t) f^{*}+t G^{*}\right)^{*} .
> $$
>
> For every $x, y \in \mathbb{R}^{n}$, the definition of the Legendre transform gives
>
> $$
> f_{t}((1-t) x+t y) \leq(1-t) f(x)+t G(y) .
> $$
>
> Combining this with the convexity of $V$ and applying the Prékopa-Leindler inequality, we obtain
>
> $$
> \int e^{-f_{t}} d \mu \geq\left(\int e^{-f} d \mu\right)^{1-t}\left(\int e^{-G} d \mu\right)^{t} .
> $$
>
> On the other hand, taking $\nabla f(x)$ as a competitor in the supremum defining $f_{t}(x)$, we find
>
> $$
> f_{t}(x) \geq f(x)-t\left(G^{*}(\nabla f(x))-f^{*}(\nabla f(x))\right) .
> $$
>
> It follows that
>
> $$
> \left(\int e^{-f} d \mu\right)^{1-t}\left(\int e^{-G} d \mu\right)^{t} \leq \int \exp \left(-f+t\left(G^{*}(\nabla f)-f^{*}(\nabla f)\right)\right) d \mu .
> $$
>
> The two sides agree at $t=0$. The integrability assumptions allow us to differentiate this inequality from the right at $t=0$, giving
>
> $$
> \left(\int e^{-f} d \mu\right) \log \frac{\int e^{-G} d \mu}{\int e^{-f} d \mu} \leq \int\left(G^{*}(\nabla f)-f^{*}(\nabla f)\right) e^{-f} d \mu .
> $$
>
> Finally,
>
> $$
> f^{*}(\nabla f(x))=\langle x, \nabla f(x)\rangle-f(x)
> $$
>
> and
>
> $$
> \operatorname{Ent}_{\mu}\left(e^{-f}\right)=-\int f e^{-f} d \mu-\left(\int e^{-f} d \mu\right) \log \left(\int e^{-f} d \mu\right) .
> $$
>
> Substitution gives (34). If $f$ attains its minimum at the origin, convexity gives
>
> $$
> \langle x, \nabla f(x)\rangle \geq f(x)-f(0) \geq 0 .
> $$
>
> Thus, when $\int e^{-G} d \mu=1$, the additional terms on the right-hand side of (34) are nonnegative. Finally, every even convex function attains its minimum at the origin. $\square$



Related inequalities obtained by Prékopa-Leindler methods were studied by Bobkov and Ledoux \[3\].

## 5. A Brascamp-Lieb inequality with a concave weight

We begin with a weighted Bochner identity (see \[14\], \[12\]).

**Lemma 5.1** (Weighted Bochner identity). Let $\mathrm{d} \mu=e^{-V} \mathrm{~d} x$, where $V \in C^{2}\left(\mathbb{R}^{n}\right)$, and let $g, u$ be smooth. Assume that all the terms below are integrable and that the integrations by parts have no boundary contribution. Then

$$
\begin{aligned}
\int_{\mathbb{R}^{n}} g\left(L_{\mu} u\right)^{2} \mathrm{~d} \mu= & \int_{\mathbb{R}^{n}} g\left(\left\|\nabla^{2} u\right\|_{H S}^{2}+\left\langle\nabla^{2} V \nabla u, \nabla u\right\rangle\right) \mathrm{d} \mu \\
& -\int_{\mathbb{R}^{n}}\left\langle\nabla^{2} g \nabla u, \nabla u\right\rangle \mathrm{d} \mu-2 \int_{\mathbb{R}^{n}}\langle\nabla g, \nabla u\rangle L_{\mu} u \mathrm{~d} \mu .
\end{aligned}
$$

Proof for completeness. Recall that

$$
L_{\mu}=\Delta-\langle\nabla V, \nabla\rangle
$$

and that

$$
\frac{1}{2} L_{\mu}|\nabla u|^{2}=\left\langle\nabla u, \nabla L_{\mu} u\right\rangle+\left\|\nabla^{2} u\right\|_{H S}^{2}+\left\langle\nabla^{2} V \nabla u, \nabla u\right\rangle .
$$

Integration by parts gives

$$
\begin{aligned}
\int g\left(L_{\mu} u\right)^{2} \mathrm{~d} \mu= & -\int L_{\mu} u\langle\nabla g, \nabla u\rangle \mathrm{d} \mu-\int g\left\langle\nabla L_{\mu} u, \nabla u\right\rangle \mathrm{d} \mu \\
= & -\int L_{\mu} u\langle\nabla g, \nabla u\rangle \mathrm{d} \mu \\
& +\int g\left(\left\|\nabla^{2} u\right\|_{H S}^{2}+\left\langle\nabla^{2} V \nabla u, \nabla u\right\rangle\right) \mathrm{d} \mu-\frac{1}{2} \int g L_{\mu}|\nabla u|^{2} \mathrm{~d} \mu .
\end{aligned}
$$

Moreover,

$$
\left.-\frac{1}{2} \int g L_{\mu}|\nabla u|^{2} \mathrm{~d} \mu=\left.\frac{1}{2} \int\langle\nabla g, \nabla| \nabla u\right|^{2}\right\rangle \mathrm{d} \mu=\int\left\langle\nabla^{2} u \nabla g, \nabla u\right\rangle \mathrm{d} \mu .
$$

Finally,

$$
\begin{aligned}
0 & =\int \operatorname{div}_{\mu}(\langle\nabla g, \nabla u\rangle \nabla u) \mathrm{d} \mu \\
& =\int\left(\left\langle\nabla^{2} g \nabla u, \nabla u\right\rangle+\left\langle\nabla^{2} u \nabla g, \nabla u\right\rangle+\langle\nabla g, \nabla u\rangle L_{\mu} u\right) \mathrm{d} \mu .
\end{aligned}
$$

Substitution gives the asserted identity. $\square$

> [!proof]- Proof of Theorem 1
> 5. We first prove the assertion on a bounded convex domain $D$ with smooth boundary. Assume that $V$ and $f$ are smooth on a neighborhood of $\bar{D}$, that $g \in C^{2}(\bar{D})$ is nonnegative and concave, and that
>
> $$
> \int_{D} f \mathrm{~d} \mu=0 .
> $$
>
> Let $u$ be the solution, unique up to an additive constant, of the weighted Neumann problem
>
> $$
> \begin{cases}L_{\mu} u=f & \text { in } D \\ \partial_{\nu} u=0 & \text { on } \partial D\end{cases}
> $$
>
> where $\nu$ is the outward unit normal. The displayed centering condition is precisely the compatibility condition for this problem.
>
> We use the convention
>
> $$
> \mathrm{II}(X, Y)=\left\langle D_{X} \nu, Y\right\rangle
> $$
>
> for the second fundamental form of $\partial D$. Thus II $\succeq 0$ because $D$ is convex. The boundary version of Lemma 5.1 is
>
> $$
> \begin{aligned}
> \int_{D} g\left(L_{\mu} u\right)^{2} \mathrm{~d} \mu= & \int_{D} g\left(\left\|\nabla^{2} u\right\|_{H S}^{2}+\left\langle\nabla^{2} V \nabla u, \nabla u\right\rangle\right) \mathrm{d} \mu \\
> & -\int_{D}\left\langle\nabla^{2} g \nabla u, \nabla u\right\rangle \mathrm{d} \mu-2 \int_{D}\langle\nabla g, \nabla u\rangle L_{\mu} u \mathrm{~d} \mu \\
> & +\int_{\partial D} g \mathrm{II}\left(\nabla_{\partial D} u, \nabla_{\partial D} u\right) e^{-V} \mathrm{~d} \mathcal{H}^{n-1} .
> \end{aligned}
> $$
>
> Indeed, the proof of the lemma applies verbatim except when $L_{\mu}|\nabla u|^{2}$ is integrated by parts. Tangentially differentiating the Neumann condition gives
>
> $$
> \frac{1}{2} \partial_{\nu}|\nabla u|^{2}=-\mathrm{II}\left(\nabla_{\partial D} u, \nabla_{\partial D} u\right) .
> $$
>
> This produces the last term in (36). The integration of
>
> $$
> \operatorname{div}_{\mu}(\langle\nabla g, \nabla u\rangle \nabla u)
> $$
>
> has no boundary contribution because its normal component contains the factor $\partial_{\nu} u$.
>
> Using $L_{\mu} u=f$, integration by parts and (36), we obtain
>
> $$
> \begin{aligned}
> \int_{D} g f^{2} \mathrm{~d} \mu= & 2 \int_{D} g f L_{\mu} u \mathrm{~d} \mu-\int_{D} g\left(L_{\mu} u\right)^{2} \mathrm{~d} \mu \\
> = & -2 \int_{D} g\langle\nabla f, \nabla u\rangle \mathrm{d} \mu \\
> & -\int_{D} g\left(\left\|\nabla^{2} u\right\|_{H S}^{2}+\left\langle\nabla^{2} V \nabla u, \nabla u\right\rangle\right) \mathrm{d} \mu \\
> & +\int_{D}\left\langle\nabla^{2} g \nabla u, \nabla u\right\rangle \mathrm{d} \mu \\
> & -\int_{\partial D} g \mathrm{II}\left(\nabla_{\partial D} u, \nabla_{\partial D} u\right) e^{-V} \mathrm{~d} \mathcal{H}^{n-1} .
> \end{aligned}
> $$
>
> Here the two terms containing $f\langle\nabla g, \nabla u\rangle$ cancel. Since $g \geq 0, \nabla^{2} g \preceq 0$, and $\mathrm{II} \succeq 0$, it follows that
>
> $$
> \int_{D} g f^{2} \mathrm{~d} \mu \leq \int_{D} g\left(-2\langle\nabla f, \nabla u\rangle-\left\langle\nabla^{2} V \nabla u, \nabla u\right\rangle\right) \mathrm{d} \mu .
> $$
>
> For a positive definite matrix $A$ and vectors $a, b$,
>
> $$
> -2\langle a, b\rangle-\langle A b, b\rangle \leq\left\langle A^{-1} a, a\right\rangle .
> $$
>
> Taking
>
> $$
> A=\nabla^{2} V, \quad a=\nabla f, \quad b=\nabla u,
> $$
>
> we conclude that
>
> $$
> \int_{D} g f^{2} \mathrm{~d} \mu \leq \int_{D} g\left\langle\left(\nabla^{2} V\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \mu .
> $$
>
> If $\nabla^{2} V$ is only positive semidefinite, the same argument remains valid provided the inverse quadratic form is understood in the extended sense
>
> $$
> \left\langle A^{-1} a, a\right\rangle:=\sup _{z \in \mathbb{R}^{n}}\{2\langle a, z\rangle-\langle A z, z\rangle\} \in[0,+\infty] .
> $$
>
> Indeed, the preceding pointwise estimate follows by choosing $z=-b$. When $A$ is positive definite, (37) is the usual inverse quadratic form.
>
> We now pass to an arbitrary convex set $K$ with $0<\mu(K)<\infty$. Choose an increasing sequence of bounded smooth convex domains $D_{j}$ such that
>
> $$
> \overline{D_{j}} \subset \operatorname{int} K, \quad \bigcup_{j=1}^{\infty} D_{j}=\operatorname{int} K .
> $$
>
> Set
>
> $$
> a_{j}=\frac{1}{\mu\left(D_{j}\right)} \int_{D_{j}} f \mathrm{~d} \mu .
> $$
>
> Since $f \in L^{1}(K, \mu)$ and $\int_{K} f \mathrm{~d} \mu=0$, we have $a_{j} \rightarrow 0$. Fix $j$. A finite concave function is continuous in the interior of its domain. Since $\overline{D_{j}} \subset \operatorname{int} K$, we may convolve $g$ with a standard mollifier on a neighborhood of $\overline{D_{j}}$. In this way we obtain smooth nonnegative concave functions $g_{j, \varepsilon}$ such that
>
> $$
> g_{j, \varepsilon} \longrightarrow g \quad \text { uniformly on } \overline{D_{j}} .
> $$
>
> If $g$ is not identically zero, its nonnegativity and concavity imply that $g>0$ on int $K$; hence $g$ has a positive minimum on $\overline{D_{j}}$. Thus, whenever the right-hand side of the desired inequality is finite, its unweighted quadratic-form integrand is integrable on $D_{j}$. If the right-hand side is infinite, the conclusion is automatic. Consequently, uniform convergence is sufficient in the following passage to the limit. (The case $g \equiv 0$ is trivial.) Applying the smooth-domain inequality to $f-a_{j}$ and $g_{j, \varepsilon}$, and then letting $\varepsilon \downarrow 0$, gives
>
> $$
> \int_{D_{j}} g\left(f-a_{j}\right)^{2} \mathrm{~d} \mu \leq \int_{D_{j}} g\left\langle\left(\nabla^{2} V\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \mu .
> $$
>
> Finally, Fatou’s lemma on the left and monotone convergence on the right yield
>
> $$
> \begin{aligned}
> \int_{K} g f^{2} \mathrm{~d} \mu & \leq \liminf _{j \rightarrow \infty} \int_{D_{j}} g\left(f-a_{j}\right)^{2} \mathrm{~d} \mu \\
> & \leq \lim _{j \rightarrow \infty} \int_{D_{j}} g\left\langle\left(\nabla^{2} V\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \mu \\
> & =\int_{K} g\left\langle\left(\nabla^{2} V\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \mu .
> \end{aligned}
> $$
>
> The boundary of a full-dimensional convex set has Lebesgue measure zero, so replacing $\operatorname{int} K$ by $K$ does not change the integrals. This proves the theorem. $\square$



**Remark 5.2**. The proof in fact yields a stronger form of Theorem 1.5. Assume first that $g$ is positive and of class $C^{2}$, and set

$$
A_{g}=\nabla^{2} V-\frac{\nabla^{2} g}{g} .
$$

Indeed, in the weighted Bochner identity the two corresponding quadratic terms combine as

$$
\int_{K} g\left\langle\nabla^{2} V \nabla u, \nabla u\right\rangle d \mu-\int_{K}\left\langle\nabla^{2} g \nabla u, \nabla u\right\rangle d \mu=\int_{K} g\left\langle A_{g} \nabla u, \nabla u\right\rangle d \mu .
$$

Consequently, if $A_{g}$ is positive definite, then for every $f$ such that

$$
\int_{K} f d \mu=0
$$

the same argument gives

$$
\int_{K} g f^{2} d \mu \leq \int_{K} g\left\langle A_{g}^{-1} \nabla f, \nabla f\right\rangle d \mu .
$$

If $g$ is concave, then

$$
A_{g} \geq \nabla^{2} V .
$$

Thus, whenever the relevant matrices are positive definite,

$$
A_{g}^{-1} \leq\left(\nabla^{2} V\right)^{-1},
$$

and the preceding inequality strengthens (11). More generally, concavity is not needed for the estimate involving $A_{g}$ : it is enough to assume that

$$
g \nabla^{2} V-\nabla^{2} g
$$

is positive definite. A corresponding degenerate statement can be obtained by approximation when this matrix is only positive semidefinite.

**Remark 5.3** (Bounded domains, balls, and polytopes). The preceding strengthening is particularly useful on bounded domains. Let $K \subset \mathbb{R}^{n}$ be bounded and take $V=0$, so that $\mu$ is normalized Lebesgue measure on $K$. Retaining the Hessian term in the proof and using

$$
\left\|\nabla^{2} u\right\|_{\mathrm{HS}}^{2} \geq \frac{1}{n}(\Delta u)^{2}
$$

gives the following dimensional estimate. If $g$ is positive and concave and $-\nabla^{2} g$ is positive definite, then

$$
\int_{K} g f^{2} d x \leq \frac{n}{n+1} \int_{K} g^{2}\left\langle\left(-\nabla^{2} g\right)^{-1} \nabla f, \nabla f\right\rangle d x, \quad \int_{K} f d x=0 .
$$

The normalization of Lebesgue measure is immaterial, since the same constant occurs on both sides.

Equivalently, let

$$
d \nu(x)=\frac{g(x) d x}{\int_{K} g d x} .
$$

Applying the preceding inequality to

$$
f-\frac{1}{|K|} \int_{K} f d x
$$

and then minimizing the left-hand side over constants gives

$$
\operatorname{Var}_{\nu}(f) \leq \frac{n}{n+1} \int_{K}\left\langle\left(-\frac{\nabla^{2} g}{g}\right)^{-1} \nabla f, \nabla f\right\rangle d \nu
$$

For example, on the Euclidean unit ball, take

$$
g(x)=1-|x|^{2} .
$$

Since

$$
-\nabla^{2} g=2 I,
$$

we obtain

$$
\int_{B_{2}^{n}}\left(1-|x|^{2}\right) f^{2} d x \leq \frac{n}{2(n+1)} \int_{B_{2}^{n}}\left(1-|x|^{2}\right)^{2}|\nabla f|^{2} d x, \quad \int_{B_{2}^{n}} f d x=0
$$

Equivalently, if $\nu$ is the probability measure on $B_{2}^{n}$ with density proportional to 1 - $|x|^{2}$, then

$$
\operatorname{Var}_{\nu}(f) \leq \frac{n}{2(n+1)} \int_{B_{2}^{n}}\left(1-|x|^{2}\right)|\nabla f|^{2} d \nu
$$

In dimension one this inequality is sharp, with equality for $f(x)=x$. The use of a weight vanishing on the boundary is justified by replacing $g$ with $g+\varepsilon$ and letting $\varepsilon \downarrow 0$.

There is also a natural polytope example. Let

$$
P=\left\{x \in \mathbb{R}^{n}: \ell_{i}(x)=b_{i}-\left\langle a_{i}, x\right\rangle>0, \quad i=1, \ldots, m\right\}
$$

be a bounded full-dimensional polytope, where the inequalities define the facets of $P$, each facet being listed once. Set

$$
g(x)=\left(\prod_{i=1}^{m} \ell_{i}(x)\right)^{1 / m} .
$$

The function $g$ is concave. Define

$$
v_{i}(x)=\frac{a_{i}}{\ell_{i}(x)}, \quad \bar{v}(x)=\frac{1}{m} \sum_{i=1}^{m} v_{i}(x) .
$$

$A$ direct calculation gives

$$
-\frac{\nabla^{2} g(x)}{g(x)}=\frac{1}{m} \sum_{i=1}^{m} v_{i}(x) \otimes v_{i}(x)-\bar{v}(x) \otimes \bar{v}(x) .
$$

Denote this matrix by $H_{P}(x)$. Thus $H_{P}(x)$ is the covariance matrix, with equal weights, of the vectors

$$
\frac{a_{i}}{\ell_{i}(x)} .
$$

It is a centered version of the logarithmic-barrier metric. For every $x \in P$, the matrix $H_{P}(x)$ is positive definite. Indeed, if

$$
\left\langle H_{P}(x) z, z\right\rangle=0,
$$

then the numbers $\left\langle v_{i}(x), z\right\rangle$ are all equal. If their common value is zero, then $P$ contains the entire line $x+\mathbb{R} z$. If their common value is nonzero, all the supporting hyperplanes of $P$ pass through a common point and $P$ contains an unbounded ray. Both conclusions contradict the boundedness of $P$.

Consequently,

$$
\int_{P} g f^{2} d x \leq \frac{n}{n+1} \int_{P} g\left\langle H_{P}^{-1} \nabla f, \nabla f\right\rangle d x, \quad \int_{P} f d x=0 .
$$

If

$$
d \nu_{P}(x)=\frac{g(x) d x}{\int_{P} g d x}
$$

then one also has the Poincaré-type inequality

$$
\operatorname{Var}_{\nu_{P}}(f) \leq \frac{n}{n+1} \int_{P}\left\langle H_{P}^{-1} \nabla f, \nabla f\right\rangle d \nu_{P}
$$

When $P$ is a simplex, $m=n+1$, and after an affine identification with the standard simplex the measure $\nu_{P}$ is the symmetric Dirichlet distribution whose parameters are

$$
\alpha_{1}=\cdots=\alpha_{n+1}=1+\frac{1}{n+1}=\frac{n+2}{n+1} .
$$

The polytope estimate follows from the smooth case by approximation from the interior. All the preceding inequalities are affine invariant.

## 6. An improved Brascamp-Lieb inequality in the unconditional case

In this section we give the short proof of Theorem 1.6.

> [!proof]- Proof of Theorem 1
> 6. Write $\mathrm{d} \nu=e^{-U} \mathrm{~d} \mu$, where $U$ is convex and unconditional. Since $u$ is unconditional, each partial derivative $\partial_{i} u$ is odd in the $i$-th variable, and we may write
>
> $$
> \partial_{i} u=x_{i} g_{i}
> $$
>
> with $g_{i}$ smooth and even in the $i$-th coordinate. Using $T_{i j} x_{i} x_{j} \geq 0$ and $a b \leq$ $\left(a^{2}+b^{2}\right) / 2$,
>
> $$
> \begin{aligned}
> \int\langle T \nabla u, \nabla u\rangle \mathrm{d} \nu & =\sum_{i, j=1}^{n} \int T_{i j} x_{i} x_{j} g_{i} g_{j} \mathrm{~d} \nu \leq \sum_{i, j=1}^{n} \int T_{i j} x_{i} x_{j} \frac{g_{i}^{2}+g_{j}^{2}}{2} \mathrm{~d} \nu \\
> & =\sum_{i, j=1}^{n} \int T_{i j} x_{i} x_{j} g_{i}^{2} \mathrm{~d} \nu=\sum_{i=1}^{n} \int(T x)_{i} x_{i} g_{i}^{2} \mathrm{~d} \nu \\
> & =\sum_{i=1}^{n} \int \partial_{i} V x_{i} g_{i}^{2} \mathrm{~d} \nu .
> \end{aligned}
> $$
>
> For each $i$, integration by parts with $\mathrm{d} \nu=Z_{\nu}^{-1} e^{-V-U} \mathrm{~d} x$ gives
>
> $$
> \int \partial_{i} V x_{i} g_{i}^{2} \mathrm{~d} \nu=\int\left(g_{i}^{2}+2 x_{i} g_{i} \partial_{i} g_{i}-x_{i} g_{i}^{2} \partial_{i} U\right) \mathrm{d} \nu .
> $$
>
> Since $U$ is convex and unconditional, $x_{i} \partial_{i} U \geq 0$. Hence
>
> $$
> \int \partial_{i} V x_{i} g_{i}^{2} \mathrm{~d} \nu \leq \int\left(g_{i}^{2}+2 x_{i} g_{i} \partial_{i} g_{i}\right) \mathrm{d} \nu \leq \int\left|\nabla\left(x_{i} g_{i}\right)\right|^{2} \mathrm{~d} \nu .
> $$
>
> Summing over $i$ gives
>
> $$
> \int\langle T \nabla u, \nabla u\rangle \mathrm{d} \nu \leq \sum_{i=1}^{n} \int\left|\nabla \partial_{i} u\right|^{2} \mathrm{~d} \nu=\int\left\|\nabla^{2} u\right\|_{H S}^{2} \mathrm{~d} \nu .
> $$
>
> $\square$



**Corollary 6.1**. Let $\mu$ be an unconditional log-concave probability measure on $\mathbb{R}^{n}$ with $C^{2}$ density $Z^{-1} e^{-V}$. Let $T$ satisfy the assumptions of Theorem 1.6, and assume in addition that $\nabla^{2} V+T \succ 0$. Then for every probability measure $\nu$ with unconditional log-concave density with respect to $\mu$, and every smooth unconditional $f: \mathbb{R}^{n} \rightarrow \mathbb{R}$,

$$
\operatorname{Var}_{\nu} f \leq \int\left\langle\left(\nabla^{2} V+T\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \nu .
$$

This corollary follows from Proposition 1.3, with the observation that the same proof continues to hold when the word "even" is replaced everywhere with the word "unconditional". To avoid repetition we only prove Proposition 1.3 as stated:

> [!proof]- Proof of Proposition 1
> 3. Let $\mathrm{d} \nu=\frac{1}{Z} e^{-W} \mathrm{~d} \mu$, where $W$ is convex and even. Let $f$ be even and centered with respect to $\nu$. We solve $L_{\nu} u=f$. Since $\nu$ and $f$ are even, $u$ may be chosen even. By the Bochner identity for the potential $V+W$,
>
> $$
> \int f^{2} \mathrm{~d} \nu=\int\left(\left\|\nabla^{2} u\right\|_{H S}^{2}+\left\langle\left(\nabla^{2} V+\nabla^{2} W\right) \nabla u, \nabla u\right\rangle\right) \mathrm{d} \nu .
> $$
>
> Using (8) and $\nabla^{2} W \succeq 0$, we get
>
> $$
> \int f^{2} \mathrm{~d} \nu \geq \int\left\langle\left(\nabla^{2} V+T\right) \nabla u, \nabla u\right\rangle \mathrm{d} \nu .
> $$
>
> On the other hand,
>
> $$
> \int f^{2} \mathrm{~d} \nu=-\int\langle\nabla f, \nabla u\rangle \mathrm{d} \nu,
> $$
>
> and (9) follows in the same way as in Theorem 2.1 or Proposition 3.1. It remains to recall the standard implication to the B-conjecture. Let $K$ be an origin-symmetric convex body, and put $F(t)=\mu\left(e^{t} K\right)$. After the change of variables $x=e^{t} y$, differentiation gives
>
> $$
> \frac{F^{\prime}(t)}{F(t)}=\int(n-\langle\nabla V(x), x\rangle) \mathrm{d} \nu_{t}(x),
> $$
>
> where $\nu_{t}$ is the normalized restriction of $\mu$ to $e^{t} K$. A second differentiation yields
>
> $$
> (\log F)^{\prime \prime}(t)=\operatorname{Var}_{\nu_{t}}(\langle\nabla V, x\rangle)-\int\left(\left\langle\nabla^{2} V x, x\right\rangle+\langle\nabla V, x\rangle\right) \mathrm{d} \nu_{t} .
> $$
>
> For $q(x)=\langle\nabla V(x), x\rangle$ we have
>
> $$
> \nabla q=\left(\nabla^{2} V\right) x+\nabla V=\left(\nabla^{2} V+T\right) x .
> $$
>
> Applying (9) to the even function $q$ under $\nu_{t}$ gives
>
> $$
> \operatorname{Var}_{\nu_{t}}(q) \leq \int\left\langle\left(\nabla^{2} V+T\right) x, x\right\rangle \mathrm{d} \nu_{t}=\int\left(\left\langle\nabla^{2} V x, x\right\rangle+\langle\nabla V, x\rangle\right) \mathrm{d} \nu_{t} .
> $$
>
> Hence $(\log F)^{\prime \prime}(t) \leq 0$. $\square$



## 7. The Brascamp-Lieb rotation trick

In this section we prove Theorem 1.7:

> [!proof]- Proof of Theorem 1
> 7. By adding a constant to $V$ we may assume that $\int e^{-V}=1$. Fix a $C^{1}$ even function $f: \mathbb{R}^{n} \rightarrow \mathbb{R}$. We use the identity
>
> $$
> \operatorname{Var}_{\mu} f=\frac{1}{2} \iint(f(x)-f(y))^{2} e^{-V(x)-V(y)} \mathrm{d} x \mathrm{~d} y .
> $$
>
> Next we perform the change of variables $x=\frac{u+v}{\sqrt{2}}, y=\frac{u-v}{\sqrt{2}}$, which has Jacobian $\equiv 1$, and obtain
>
> $$
> \operatorname{Var}_{\mu} f=\frac{1}{2} \iint\left(f\left(\frac{u+v}{\sqrt{2}}\right)-f\left(\frac{u-v}{\sqrt{2}}\right)\right)^{2} e^{-V\left(\frac{u+v}{\sqrt{2}}\right)-V\left(\frac{u-v}{\sqrt{2}}\right)} \mathrm{d} u \mathrm{~d} v .
> $$
>
> For a fixed $u \in \mathbb{R}^{n}$ we define
>
> $$
> \begin{aligned}
> f_{u}(v) & =f\left(\frac{u+v}{\sqrt{2}}\right)-f\left(\frac{u-v}{\sqrt{2}}\right) \\
> V_{u}(v) & =V\left(\frac{u+v}{\sqrt{2}}\right)+V\left(\frac{u-v}{\sqrt{2}}\right) .
> \end{aligned}
> $$
>
> Note that $f_{u}$ is odd and $V_{u}$ is even, and so $\int f_{u} e^{-V_{u}}=0$. Since $V_{u}$ is convex it follows from the usual Brascamp-Lieb inequality that
>
> $$
> \operatorname{Var}_{\mu} f=\frac{1}{2} \iint f_{u}(v)^{2} e^{-V_{u}(v)} \mathrm{d} v \mathrm{~d} u \leq \frac{1}{2} \iint\left\langle\left(\nabla^{2} V_{u}\right)^{-1} \cdot \nabla f_{u}, \nabla f_{u}\right\rangle e^{-V_{u}(v)} \mathrm{d} v \mathrm{~d} u .
> $$
>
> Computing these derivatives (in $v$ ) we have
>
> $$
> \nabla f_{u}(v)=\frac{1}{\sqrt{2}}\left(\nabla f\left(\frac{u+v}{\sqrt{2}}\right)+\nabla f\left(\frac{u-v}{\sqrt{2}}\right)\right)
> $$
>
> as well as
>
> $$
> \nabla^{2} V_{u}(v)=\frac{1}{2}\left(\nabla^{2} V\left(\frac{u+v}{\sqrt{2}}\right)+\nabla^{2} V\left(\frac{u-v}{\sqrt{2}}\right)\right) .
> $$
>
> Therefore, performing a change of variables back to $x$ and $y$, we obtain
>
> $$
> \begin{aligned}
> \operatorname{Var}_{\mu} f & \leq \frac{1}{2} \iint\left\langle\left(\frac{\nabla^{2} V(x)+\nabla^{2} V(y)}{2}\right)^{-1}\left(\frac{\nabla f(x)+\nabla f(y)}{\sqrt{2}}\right),\left(\frac{\nabla f(x)+\nabla f(y)}{\sqrt{2}}\right)\right\rangle \mathrm{d} \mu(x) \mathrm{d} \mu(y) \\
> & =\frac{1}{2} \iint\left\langle\left(\nabla^{2} V(x)+\nabla^{2} V(y)\right)^{-1}(\nabla f(x)+\nabla f(y)), \nabla f(x)+\nabla f(y)\right\rangle \mathrm{d} \mu(x) \mathrm{d} \mu(y) .
> \end{aligned}
> $$
>
> We now expand the inner product, and note that the "cross term"
>
> $$
> \left\langle\left(\nabla^{2} V(x)+\nabla^{2} V(y)\right)^{-1} \nabla f(x), \nabla f(y)\right\rangle
> $$
>
> is odd in $y$ for every fixed $x$, so its integral vanishes. Using this and the symmetry between $x$ and $y$ we obtain
>
> $$
> \begin{aligned}
> \operatorname{Var}_{\mu} f & \leq \iint\left\langle\left(\nabla^{2} V(x)+\nabla^{2} V(y)\right)^{-1} \nabla f(x), \nabla f(x)\right\rangle \mathrm{d} \mu(x) \mathrm{d} \mu(y) \\
> & =\int\left\langle\left(\int\left(\nabla^{2} V(x)+\nabla^{2} V(y)\right)^{-1} \mathrm{~d} \mu(y)\right) \cdot \nabla f(x), \nabla f(x)\right\rangle \mathrm{d} \mu(x) \\
> & =\int\left\langle H_{V} \nabla f, \nabla f\right\rangle \mathrm{d} \mu,
> \end{aligned}
> $$
>
> as claimed. $\square$



## 8. A Poincaré inequality for smooth norms

In this section we prove Theorem 1.8. We begin by collecting the necessary ingredients. The first ingredient gives us a more geometric representation for the inverse Hessian $\left(\nabla^{2} \alpha\right)^{-1}$.

**Lemma 8.1**. Let $\|\cdot\|$ be a norm on $\mathbb{R}^{n}$ with unit ball $K$, where $K$ is smooth and has strictly positive Gaussian curvature. Define $\alpha(x)=\frac{1}{2}\|x\|^{2}$. Then for every $x \in \partial K$ and every $u, v \in \mathbb{R}^{n}$ we have

$$
\left\langle\left(\nabla^{2} \alpha(x)\right)^{-1} u, v\right\rangle=\langle x, u\rangle\langle x, v\rangle+\left\langle x, n_{K}\right\rangle \mathrm{II}^{-1}\left(P_{T_{x} \partial K} u, P_{T_{x} \partial K} v\right) .
$$

Here $n_{K}$ denotes the outer unit normal to $\partial K$ at $x, P_{T_{x} \partial K}$ denotes the orthogonal projection onto the tangent plane $T_{x} \partial K$, and $\mathrm{II}^{-1}$ denotes the inverse of the second fundamental form of the hypersurface $\partial K$ at the point $x$.

> [!proof]- Proof
> Let us simplify our notation, writing $P$ for $P_{T_{x} \partial K}$. We will also use $S$ for the shape operator $S: T_{x} \partial K \rightarrow T_{x} \partial K$, with the sign convention that $S u=\partial_{u}\left(n_{K}\right)$. Finally, we will suppress the dependence on $x$ whenever appropriate, writing for example $\left(\nabla^{2} \alpha\right)^{-1}$ instead of $\left(\nabla^{2} \alpha(x)\right)^{-1}$.
>
> Since $\alpha \equiv \frac{1}{2}$ on $\partial K$ we know that $\nabla \alpha=\lambda n_{K}$ for some $\lambda \in \mathbb{R}$. To compute $\lambda$ we note that $\alpha$ is 2-homogeneous and therefore
>
> $$
> 1=2 \alpha=\langle\nabla \alpha, x\rangle=\lambda\left\langle n_{K}, x\right\rangle,
> $$
>
> and so $\nabla \alpha=\frac{n_{K}}{\left\langle n_{K}, x\right\rangle}$. Again, since $\alpha$ is 2-homogeneous, we have that
>
> $$
> \nabla^{2} \alpha \cdot x=\nabla \alpha=\frac{n_{K}}{\left\langle n_{K}, x\right\rangle} .
> $$
>
> On the other hand, for all $\xi \in T_{x} \partial K$ we may use the fact that $\partial_{\xi}\left(n_{K}\right)=S \xi$. We have
>
> $$
> \partial_{\xi}\left(\left\langle n_{K}, x\right\rangle\right)=\langle S \xi, x\rangle+\left\langle n_{K}, \xi\right\rangle=\langle S \xi, x\rangle,
> $$
>
> and therefore
>
> $$
> \nabla^{2} \alpha \cdot \xi=\partial_{\xi}(\nabla \alpha)=\partial_{\xi}\left(\frac{n_{K}}{\left\langle n_{K}, x\right\rangle}\right)=\frac{S \xi}{\left\langle n_{K}, x\right\rangle}-\frac{\langle S \xi, x\rangle}{\left\langle n_{K}, x\right\rangle^{2}} n_{K} .
> $$
>
> It follows from (38) and (39) that if we define temporarily
>
> $$
> A u=\langle x, u\rangle x+\left\langle n_{K}, x\right\rangle S^{-1} P u
> $$
>
> then for all $u \in \mathbb{R}^{n}$ we have
>
> $$
> \begin{aligned}
> \left(\nabla^{2} \alpha\right)(A u) & =\langle x, u\rangle \frac{n_{K}}{\left\langle n_{K}, x\right\rangle}+\left\langle n_{K}, x\right\rangle\left(\frac{P u}{\left\langle n_{K}, x\right\rangle}-\frac{\langle P u, x\rangle}{\left\langle n_{K}, x\right\rangle^{2}} n_{K}\right) \\
> & =P u+\langle u-P u, x\rangle \frac{n_{K}}{\left\langle n_{K}, x\right\rangle} \\
> & =P u+\left\langle\left\langle u, n_{K}\right\rangle n_{K}, x\right\rangle \frac{n_{K}}{\left\langle n_{K}, x\right\rangle}=P u+\left\langle u, n_{K}\right\rangle n_{K}=u,
> \end{aligned}
> $$
>
> which precisely means that $A=\left(\nabla^{2} \alpha\right)^{-1}$. Therefore
>
> $$
> \begin{aligned}
> \left\langle\left(\nabla^{2} \alpha\right)^{-1} u, v\right\rangle & =\langle A u, v\rangle=\langle x, u\rangle\langle x, v\rangle+\left\langle n_{K}, x\right\rangle\left\langle S^{-1} P u, v\right\rangle \\
> & =\langle x, u\rangle\langle x, v\rangle+\left\langle n_{K}, x\right\rangle \mathrm{II}^{-1}(P u, P v)
> \end{aligned}
> $$
>
> as claimed. $\square$



Our second ingredient is a Poincaré-type inequality on $\partial K$ :

**Lemma 8.2**. Let $V: \mathbb{R}^{n} \rightarrow \mathbb{R}$ be a smooth, convex function. Let $\mu_{\partial K}$ be the measure on $\partial K$ with density $e^{-V}\left\langle x, n_{K}\right\rangle$ with respect to $\left.\mathcal{H}^{n-1}\right|_{\partial K}$. Then for every $C^{1}$ function $f: \partial K \rightarrow \mathbb{R}$ such that $\int_{\partial K} f \mathrm{~d} \mu_{\partial K}=0$ we have

$$
\int_{\partial K}(n-1-\langle\nabla V, x\rangle) f^{2} \mathrm{~d} \mu_{\partial K} \leq \int_{\partial K} \mathrm{II}^{-1}\left(\nabla_{\partial K} f, \nabla_{\partial K} f\right)\left\langle x, n_{K}\right\rangle \mathrm{d} \mu_{\partial K} .
$$

**Lemma 8.2** is nothing more than a reformulation of a result of Kolesnikov-Milman from \[14\]. Specifically, restricting Theorem 1.1 of \[14\] to the manifold with boundary $K$ and to the case $N=\infty$, one obtains the following:

**Proposition 8.3**. Let $V: \mathbb{R}^{n} \rightarrow \mathbb{R}$ be a smooth, convex function. Then for every $C^{1}$ function $g: \partial K \rightarrow \mathbb{R}$ such that $\int_{\partial K} g e^{-V}=0$ we have

$$
\int_{\partial K}\left(H-\left\langle\nabla V, n_{K}\right\rangle\right) g^{2} e^{-V} \leq \int_{\partial K} \mathrm{II}^{-1}\left(\nabla_{\partial K} g, \nabla_{\partial K} g\right) e^{-V},
$$

where $H$ denotes the mean curvature. Here we use the convention that an integral on $\partial K$ is always with respect to the Hausdorff measure $\left.\mathcal{H}^{n-1}\right|_{\partial K}$ unless explicitly stated otherwise. Lemma 8.2 is obtained from Proposition 8.3 using a careful integration by parts:

> [!proof]- Proof of Lemma 8
> 2. Given $f: \partial K \rightarrow \mathbb{R}$ we define $g: \partial K \rightarrow \mathbb{R}$ by $g=f\left\langle x, n_{K}\right\rangle$. Since
>
> $$
> \int_{\partial K} g e^{-V}=\int_{\partial K} f\left\langle x, n_{K}\right\rangle e^{-V}=\int_{\partial K} f \mathrm{~d} \mu_{\partial K}=0,
> $$
>
> we deduce from Proposition 8.3 that
>
> $$
> \int_{\partial K}\left(H-\left\langle\nabla V, n_{K}\right\rangle\right) g^{2} e^{-V} \leq \int_{\partial K} \mathrm{II}^{-1}\left(\nabla_{\partial K} g, \nabla_{\partial K} g\right) e^{-V} .
> $$
>
> Similarly to Lemma 8.1, let us write $P$ for the orthogonal projection to $T_{x} \partial K$ and $S: T_{x} \partial K \rightarrow T_{x} \partial K$ for the shape operator. Note that for $h=\left\langle x, n_{K}\right\rangle$ and $\xi \in T_{x} \partial K$ we have
>
> $$
> \partial_{\xi} h=\left\langle\xi, n_{K}\right\rangle+\langle x, S \xi\rangle=\langle x, S \xi\rangle=\langle P x, S \xi\rangle=\langle S P x, \xi\rangle,
> $$
>
> so $\nabla_{\partial K} h=S P x$. Therefore
>
> $$
> \begin{aligned}
> \mathrm{II}^{-1}\left(\nabla_{\partial K} g, \nabla_{\partial K} g\right) & =\left\langle S^{-1} \nabla_{\partial K}(f h), \nabla_{\partial K}(f h)\right\rangle \\
> & =h^{2}\left\langle S^{-1} \nabla_{\partial K} f, \nabla_{\partial K} f\right\rangle+2 h f\left\langle S^{-1} \nabla_{\partial K} h, \nabla_{\partial K} f\right\rangle+f^{2}\left\langle S^{-1} \nabla_{\partial K} h, \nabla_{\partial K} h\right\rangle \\
> & =h^{2} \mathrm{II}^{-1}\left(\nabla_{\partial K} f, \nabla_{\partial K} f\right)+\underbrace{h\left\langle P x, \nabla_{\partial K}\left(f^{2}\right)\right\rangle}_{(\star)}+\underbrace{f^{2}\left\langle P x, \nabla_{\partial K} h\right\rangle}_{(* *)} .
> \end{aligned}
> $$
>
> We now integrate by parts the term (★). Note that
>
> $$
> \begin{aligned}
> \operatorname{div}_{\partial K}(P x) & =\operatorname{div}_{\partial K} x-\operatorname{div}_{\partial K}\left(h n_{K}\right)=n-1-\left\langle\nabla_{\partial K} h, n_{K}\right\rangle-h \operatorname{div}_{\partial K}\left(n_{K}\right) \\
> & =n-1-h H,
> \end{aligned}
> $$
>
> and therefore
>
> $$
> \begin{aligned}
> \int_{\partial K} h\left\langle P x, \nabla_{\partial K}\left(f^{2}\right)\right\rangle e^{-V}= & -\int_{\partial K} \operatorname{div}_{\partial K}\left(h e^{-V} \cdot P x\right) f^{2} \\
> = & -\int_{\partial K}\left(\left\langle\left(\nabla_{\partial K} h-h \nabla_{\partial K} V\right), P x\right\rangle+h(n-1-h H)\right) f^{2} e^{-V} \\
> = & -\int_{\partial K} f^{2}\left\langle P x, \nabla_{\partial K} h\right\rangle e^{-V}+\int_{\partial K} f^{2} h\left\langle\nabla_{\partial K} V, P x\right\rangle e^{-V} \\
> & \quad-\int_{\partial K}(n-1-h H) h f^{2} e^{-V} .
> \end{aligned}
> $$
>
> The first term in the expression above precisely cancels the term (\*\*), so the righthand side of (40) can be written as
>
> $$
> \int_{\partial K} \mathrm{II}^{-1}\left(\nabla_{\partial K} f, \nabla_{\partial K} f\right) h \mathrm{~d} \mu_{\partial K}+\int_{\partial K} f^{2}\left\langle\nabla_{\partial K} V, P x\right\rangle \mathrm{d} \mu_{\partial K}-\int_{\partial K}(n-1-h H) f^{2} \mathrm{~d} \mu_{\partial K} .
> $$
>
> On the other hand, recalling that $g=h f$ the left-hand side of (40) is
>
> $$
> \int_{\partial K}\left(H-\left\langle\nabla V, n_{K}\right\rangle\right) f^{2} h^{2} e^{-V}=\int_{\partial K}\left(H-\left\langle\nabla V, n_{K}\right\rangle\right) f^{2} h \mathrm{~d} \mu_{\partial K} .
> $$
>
> The term $\int_{\partial K} H f^{2} h \mathrm{~d} \mu_{\partial K}$ cancels, and thus (40) is equivalent to
>
> $$
> \int_{\partial K}\left[(n-1)-\left\langle\nabla_{\partial K} V, P x\right\rangle-\left\langle\nabla V, n_{K}\right\rangle h\right] f^{2} \mathrm{~d} \mu_{\partial K} \leq \int_{\partial K} \mathrm{II}^{-1}\left(\nabla_{\partial K} f, \nabla_{\partial K} f\right) h \mathrm{~d} \mu_{\partial K} .
> $$
>
> Finally, we observe that
>
> $$
> \left\langle\nabla_{\partial K} V, P x\right\rangle+\left\langle\nabla V, n_{K}\right\rangle h=\langle P(\nabla V), P x\rangle+\left\langle\nabla V, n_{K}\right\rangle\left\langle x, n_{K}\right\rangle=\langle\nabla V, x\rangle,
> $$
>
> so the proof is complete. $\square$



The last ingredient we need is the following one-dimensional lemma, which is precisely \[8, Lemma 8\]:

**Lemma 8.4**. Let $v, w:[0, \infty) \rightarrow \mathbb{R}$ be continuous functions and $C^{1}$ on $(0, \infty)$. Let $f$ be a $C^{1}$ function on $[0, \infty)$ which is compactly supported (for simplicity) and satisfies $f(0)=0$. Then for every $\alpha \geq 0$ we have

$$
\int_{0}^{\infty} \frac{v^{\prime}}{t} f^{2} t^{\alpha} e^{-v-w} \mathrm{~d} t \leq \int_{0}^{\infty}\left(\left(f^{\prime}\right)^{2}+\alpha \cdot\left(\frac{f}{t}\right)^{2}-w^{\prime} \frac{f^{2}}{t}\right) t^{\alpha} e^{-v-w} \mathrm{~d} t .
$$

With all our lemmas stated, we are ready to prove Theorem 1.8.

> [!proof]- Proof of Theorem 1
> 8. Since $\nu$ is even and more log-concave than $\mu$, we may write
>
> $$
> \mathrm{d} \nu(x)=e^{-W(x)} \mathrm{d} \mu(x)=e^{-v(\|x\|)-W(x)} \mathrm{d} x,
> $$
>
> where $W$ is even and convex. Using the standard approximation arguments one may assume that $f$ is compactly supported and that the function $W$ is smooth. The co-area formula implies that for all integrable functions $\phi$ we have
>
> $$
> \int_{\mathbb{R}^{n}} \phi(x) \mathrm{d} x=\int_{\partial K} \int_{0}^{\infty} \phi(r x) r^{n-1} \mathrm{~d} r \mathrm{~d} \sigma_{K}(x)
> $$
>
> where $\sigma_{K}$ is the measure on $\partial K$ with density $h(x)=\left\langle x, n_{K}\right\rangle$. In particular, we have
>
> $$
> \int \frac{v^{\prime}(\|x\|)}{\|x\|} f^{2} \mathrm{~d} \nu=\int_{\partial K} \int_{0}^{\infty} \frac{v^{\prime}(r)}{r} f(r x)^{2} r^{n-1} e^{-v(r)-W(r x)} \mathrm{d} r \mathrm{~d} \sigma_{K}(x) .
> $$
>
> Choosing $f_{x}(r)=f(r x)$ and $w_{x}(r)=W(r x)$, we have $f_{x}(0)=f(0)=0$ as $f$ is odd. Therefore we may use Lemma 8.4 and bound our integral by
>
> $$
> \int_{\partial K} \int_{0}^{\infty}[\underbrace{\langle\nabla f(r x), x\rangle^{2}}_{(A)}+\underbrace{(n-1)\left(\frac{f(r x)}{r}\right)^{2}-\langle\nabla W(r x), x\rangle \frac{f^{2}(r x)}{r}}_{(B)}] r^{n-1} e^{-v(r)-W(r x)} \mathrm{d} r \mathrm{~d} \sigma_{K}(x) .
> $$
>
> For term $(B)$ we will exchange the order of the integrals, and use Lemma 8.2 for the functions $f_{r}(x)=\frac{f(r x)}{r}$ and $W_{r}(x)=W(r x)$. Since $f_{r}$ is odd and $h e^{-W_{r}}$ is even we have $\int_{\partial K} f_{r} h e^{-W_{r}}=0$, and so by the lemma
>
> $$
> \int_{\partial K}(n-1-\langle\nabla W(r x), r x\rangle)\left(\frac{f(r x)}{r}\right)^{2} h e^{-W(r x)} \leq \int_{\partial K} \mathrm{II}^{-1}\left(\nabla_{\partial K} f_{r}(x), \nabla_{\partial K} f_{r}(x)\right) h^{2} e^{-W(r x)} .
> $$
>
> Note that $\nabla_{\partial K} f_{r}(x)=P_{x}(\nabla f(r x))$, where $P_{x}$ denotes the projection to $T_{x} \partial K$. Therefore we see that our integral $\int \frac{v^{\prime}(\|x\|)}{\|x\|} f^{2} \mathrm{~d} \nu$ is bounded by
>
> $$
> \int_{\partial K} \int_{0}^{\infty}\left[\langle\nabla f(r x), x\rangle^{2}+\mathrm{II}^{-1}\left(P_{x} \nabla f(r x), P_{x} \nabla f(r x)\right) h\right] r^{n-1} e^{-v(r)-W(r x)} \mathrm{d} r \mathrm{~d} \sigma_{K}(x) .
> $$
>
> Using Lemma 8.1 the right-hand side above is equal to
>
> $$
> \int_{\partial K} \int_{0}^{\infty}\left\langle\left(\nabla^{2} \alpha(r x)\right)^{-1} \nabla f(r x), \nabla f(r x)\right\rangle r^{n-1} e^{-v(r)-W(r x)} \mathrm{d} r \mathrm{~d} \sigma_{K}(x),
> $$
>
> where we also used the fact that $\nabla^{2} \alpha$ is 0-homogeneous and therefore $\nabla^{2} \alpha(r x)=$ $\nabla^{2} \alpha(x)$. Again by the co-area formula this expression is nothing more than
>
> $$
> \int_{\mathbb{R}^{n}}\left\langle\left(\nabla^{2} \alpha\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \nu,
> $$
>
> so the proof is complete. $\square$



## References

- [1] S. Artstein-Avidan, A. Giannopoulos and V. D. Milman, Asymptotic Geometric Analysis, Part I, Mathematical Surveys and Monographs, vol. 202, American Mathematical Society, Providence, RI, 2015.

- [2] K. J. Böröczky, E. Lutwak, D. Yang and G. Zhang, The log-Brunn-Minkowski inequality, Adv. Math. 231 (2012), no. 3-4, 1974-1997.

- [3] S. G. Bobkov and M. Ledoux, From Brunn-Minkowski to Brascamp-Lieb and to logarithmic Sobolev inequalities, Geom. Funct. Anal. 10 (2000), no. 5, 1028-1052.

- [4] H. J. Brascamp and E. H. Lieb, On extensions of the Brunn-Minkowski and Prékopa-Leindler theorems, including inequalities for log concave functions, and with an application to the diffusion equation, J. Funct. Anal. 22 (1976), no. 4, 366-389.

- [5] H. J. Brascamp and E. H. Lieb, Some inequalities for Gaussian measures and the long-range order of the one-dimensional plasma. In Functional Integration and its Applications, Proceedings of the Conference on Functional Integration, Cumberland Lodge, England, edited by A. M. Arthurs, pages 1-14. Clarendon Press, 1975.

- [6] D. Cordero-Erausquin and A. Eskenazis, Concavity principles for weighted marginals, arXiv preprint arXiv:2506.16941 (2025).

- [7] D. Cordero-Erausquin, M. Fradelizi and B. Maurey, The (B) conjecture for the Gaussian measure of dilates of symmetric convex sets and related problems, J. Funct. Anal. 214 (2004), no. 2, 410-427.

- [8] D. Cordero-Erausquin and L. Rotem, Improved log-concavity for rotationally invariant measures of symmetric convex sets, Ann. Probab. 51 (2023), no. 3, 987-1003.

<!-- -->

- [9] A. Eskenazis, P. Nayar and T. Tkocz, Gaussian mixtures: entropy and geometric inequalities, Ann. Probab. 46 (2018), no. 5, 2908-2945.

- [10] L. C. Evans, Partial Differential Equations, 2nd ed., Graduate Studies in Mathematics, vol. 19, American Mathematical Society, Providence, RI, 2010.

- [11] L. Gross, Logarithmic Sobolev inequalities, Amer. J. Math. 97 (1975), no. 4, 1061-1083.

- [12] A. V. Kolesnikov and G. V. Livshyts, On the Gardner-Zvavitch conjecture: symmetry in inequalities of Brunn-Minkowski type, Adv. Math. 384 (2021), Paper No. 107689, 23 pp.

- [13] A. V. Kolesnikov and E. Milman, Sharp Poincaré-type inequality for the Gaussian measure on the boundary of convex sets, in Geometric Aspects of Functional Analysis, Lecture Notes in Math., vol. 2169, Springer, Cham, 2017, pp. 221-234.

- [14] A. V. Kolesnikov and E. Milman, Poincaré and Brunn-Minkowski inequalities on the boundary of weighted Riemannian manifolds , Amer. J. Math. 140 (2018), no. 5, 1147-1185.

- [15] R. Latała, On some inequalities for Gaussian measures, Proceedings of the International Congress of Mathematicians, Vol. II (Beijing, 2002), Higher Ed. Press, Beijing, 2002, pp. 813-822.

- [16] L. Leindler, On a certain converse of Hölder’s inequality. II, Acta Sci. Math. (Szeged) 33 (1972), 217-223.

- [17] OpenAI, The logarithmic Brunn-Minkowski conjecture, OpenAI Math Release preprint https://github.com/openai/math/blob/main/preprints/The-logarithmic-Brunn-Minkowski-conjecture-September-23-2026/paper.pdf (2026)

- [18] A. Prékopa, Logarithmic concave measures with application to stochastic programming, Acta Sci. Math. (Szeged) 32 (1971), 301-316.

- [19] A. Prékopa, On logarithmic concave measures and functions, Acta Sci. Math. (Szeged) 34 (1973), 335-343.

- [20] C. Saroglou, More on logarithmic sums of convex bodies, Mathematika 62 (2016), no. 3, 818-841.

Sorbonne Université Email address: dario.cordero@imj-prg.fr School of Mathematics, Georgia Institute of Technology, Atlanta, GA Email address: glivshyts6@math.gatech.edu Technion, Israel Email address: lrotem@technion.ac.il
