In this section we give the short proof of Theorem 1.6.
Proof of Theorem 1.6. Write \(\mathrm{d} \nu=e^{-U} \mathrm{~d} \mu\), where \(U\) is convex and unconditional. Since \(u\) is unconditional, each partial derivative \(\partial_{i} u\) is odd in the \(i\)-th variable, and we may write
\[
\partial_{i} u=x_{i} g_{i}
\]
with \(g_{i}\) smooth and even in the \(i\)-th coordinate. Using \(T_{i j} x_{i} x_{j} \geq 0\) and \(a b \leq\) \(\left(a^{2}+b^{2}\right) / 2\),
\[
\begin{aligned}
\int\langle T \nabla u, \nabla u\rangle \mathrm{d} \nu & =\sum_{i, j=1}^{n} \int T_{i j} x_{i} x_{j} g_{i} g_{j} \mathrm{~d} \nu \leq \sum_{i, j=1}^{n} \int T_{i j} x_{i} x_{j} \frac{g_{i}^{2}+g_{j}^{2}}{2} \mathrm{~d} \nu \\
& =\sum_{i, j=1}^{n} \int T_{i j} x_{i} x_{j} g_{i}^{2} \mathrm{~d} \nu=\sum_{i=1}^{n} \int(T x)_{i} x_{i} g_{i}^{2} \mathrm{~d} \nu \\
& =\sum_{i=1}^{n} \int \partial_{i} V x_{i} g_{i}^{2} \mathrm{~d} \nu .
\end{aligned}
\]
For each \(i\), integration by parts with \(\mathrm{d} \nu=Z_{\nu}^{-1} e^{-V-U} \mathrm{~d} x\) gives
\[
\int \partial_{i} V x_{i} g_{i}^{2} \mathrm{~d} \nu=\int\left(g_{i}^{2}+2 x_{i} g_{i} \partial_{i} g_{i}-x_{i} g_{i}^{2} \partial_{i} U\right) \mathrm{d} \nu .
\]
Since \(U\) is convex and unconditional, \(x_{i} \partial_{i} U \geq 0\). Hence
\[
\int \partial_{i} V x_{i} g_{i}^{2} \mathrm{~d} \nu \leq \int\left(g_{i}^{2}+2 x_{i} g_{i} \partial_{i} g_{i}\right) \mathrm{d} \nu \leq \int\left|\nabla\left(x_{i} g_{i}\right)\right|^{2} \mathrm{~d} \nu .
\]
Summing over \(i\) gives
\[
\int\langle T \nabla u, \nabla u\rangle \mathrm{d} \nu \leq \sum_{i=1}^{n} \int\left|\nabla \partial_{i} u\right|^{2} \mathrm{~d} \nu=\int\left\|\nabla^{2} u\right\|_{H S}^{2} \mathrm{~d} \nu .
\] \(\square\)

Corollary 6.1. Let \(\mu\) be an unconditional log-concave probability measure on \(\mathbb{R}^{n}\) with \(C^{2}\) density \(Z^{-1} e^{-V}\). Let \(T\) satisfy the assumptions of Theorem 1.6, and assume in addition that \(\nabla^{2} V+T \succ 0\). Then for every probability measure \(\nu\) with unconditional log-concave density with respect to \(\mu\), and every smooth unconditional \(f: \mathbb{R}^{n} \rightarrow \mathbb{R}\),
\[
\operatorname{Var}_{\nu} f \leq \int\left\langle\left(\nabla^{2} V+T\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \nu .
\]

This corollary follows from Proposition 1.3, with the observation that the same proof continues to hold when the word "even" is replaced everywhere with the word "unconditional". To avoid repetition we only prove Proposition 1.3 as stated:
Proof of Proposition 1.3. Let \(\mathrm{d} \nu=\frac{1}{Z} e^{-W} \mathrm{~d} \mu\), where \(W\) is convex and even. Let \(f\) be even and centered with respect to \(\nu\). We solve \(L_{\nu} u=f\). Since \(\nu\) and \(f\) are even, \(u\) may be chosen even. By the Bochner identity for the potential \(V+W\),
\[
\int f^{2} \mathrm{~d} \nu=\int\left(\left\|\nabla^{2} u\right\|_{H S}^{2}+\left\langle\left(\nabla^{2} V+\nabla^{2} W\right) \nabla u, \nabla u\right\rangle\right) \mathrm{d} \nu .
\]
Using (8) and \(\nabla^{2} W \succeq 0\), we get
\[
\int f^{2} \mathrm{~d} \nu \geq \int\left\langle\left(\nabla^{2} V+T\right) \nabla u, \nabla u\right\rangle \mathrm{d} \nu .
\]
On the other hand,
\[
\int f^{2} \mathrm{~d} \nu=-\int\langle\nabla f, \nabla u\rangle \mathrm{d} \nu,
\]
and (9) follows in the same way as in Theorem 2.1 or Proposition 3.1.
It remains to recall the standard implication to the B-conjecture. Let \(K\) be an origin-symmetric convex body, and put \(F(t)=\mu\left(e^{t} K\right)\). After the change of variables \(x=e^{t} y\), differentiation gives
\[
\frac{F^{\prime}(t)}{F(t)}=\int(n-\langle\nabla V(x), x\rangle) \mathrm{d} \nu_{t}(x),
\]
where \(\nu_{t}\) is the normalized restriction of \(\mu\) to \(e^{t} K\). A second differentiation yields
\[
(\log F)^{\prime \prime}(t)=\operatorname{Var}_{\nu_{t}}(\langle\nabla V, x\rangle)-\int\left(\left\langle\nabla^{2} V x, x\right\rangle+\langle\nabla V, x\rangle\right) \mathrm{d} \nu_{t} .
\]
For \(q(x)=\langle\nabla V(x), x\rangle\) we have
\[
\nabla q=\left(\nabla^{2} V\right) x+\nabla V=\left(\nabla^{2} V+T\right) x .
\]
Applying (9) to the even function \(q\) under \(\nu_{t}\) gives
\[
\operatorname{Var}_{\nu_{t}}(q) \leq \int\left\langle\left(\nabla^{2} V+T\right) x, x\right\rangle \mathrm{d} \nu_{t}=\int\left(\left\langle\nabla^{2} V x, x\right\rangle+\langle\nabla V, x\rangle\right) \mathrm{d} \nu_{t} .
\]
Hence \((\log F)^{\prime \prime}(t) \leq 0\). \(\square\)

\section*{7. The Brascamp-Lieb rotation trick}

In this section we prove Theorem 1.7:
Proof of Theorem 1.7. By adding a constant to \(V\) we may assume that \(\int e^{-V}=1\). Fix a \(C^{1}\) even function \(f: \mathbb{R}^{n} \rightarrow \mathbb{R}\). We use the identity
\[
\operatorname{Var}_{\mu} f=\frac{1}{2} \iint(f(x)-f(y))^{2} e^{-V(x)-V(y)} \mathrm{d} x \mathrm{~d} y .
\]
Next we perform the change of variables \(x=\frac{u+v}{\sqrt{2}}, y=\frac{u-v}{\sqrt{2}}\), which has Jacobian \(\equiv 1\), and obtain
\[
\operatorname{Var}_{\mu} f=\frac{1}{2} \iint\left(f\left(\frac{u+v}{\sqrt{2}}\right)-f\left(\frac{u-v}{\sqrt{2}}\right)\right)^{2} e^{-V\left(\frac{u+v}{\sqrt{2}}\right)-V\left(\frac{u-v}{\sqrt{2}}\right)} \mathrm{d} u \mathrm{~d} v .
\]
For a fixed \(u \in \mathbb{R}^{n}\) we define
\[
\begin{aligned}
f_{u}(v) & =f\left(\frac{u+v}{\sqrt{2}}\right)-f\left(\frac{u-v}{\sqrt{2}}\right) \\
V_{u}(v) & =V\left(\frac{u+v}{\sqrt{2}}\right)+V\left(\frac{u-v}{\sqrt{2}}\right) .
\end{aligned}
\]
Note that \(f_{u}\) is odd and \(V_{u}\) is even, and so \(\int f_{u} e^{-V_{u}}=0\). Since \(V_{u}\) is convex it follows from the usual Brascamp-Lieb inequality that
\[
\operatorname{Var}_{\mu} f=\frac{1}{2} \iint f_{u}(v)^{2} e^{-V_{u}(v)} \mathrm{d} v \mathrm{~d} u \leq \frac{1}{2} \iint\left\langle\left(\nabla^{2} V_{u}\right)^{-1} \cdot \nabla f_{u}, \nabla f_{u}\right\rangle e^{-V_{u}(v)} \mathrm{d} v \mathrm{~d} u .
\]
Computing these derivatives (in \(v\) ) we have
\[
\nabla f_{u}(v)=\frac{1}{\sqrt{2}}\left(\nabla f\left(\frac{u+v}{\sqrt{2}}\right)+\nabla f\left(\frac{u-v}{\sqrt{2}}\right)\right)
\]
as well as
\[
\nabla^{2} V_{u}(v)=\frac{1}{2}\left(\nabla^{2} V\left(\frac{u+v}{\sqrt{2}}\right)+\nabla^{2} V\left(\frac{u-v}{\sqrt{2}}\right)\right) .
\]
Therefore, performing a change of variables back to \(x\) and \(y\), we obtain
\[
\begin{aligned}
\operatorname{Var}_{\mu} f & \leq \frac{1}{2} \iint\left\langle\left(\frac{\nabla^{2} V(x)+\nabla^{2} V(y)}{2}\right)^{-1}\left(\frac{\nabla f(x)+\nabla f(y)}{\sqrt{2}}\right),\left(\frac{\nabla f(x)+\nabla f(y)}{\sqrt{2}}\right)\right\rangle \mathrm{d} \mu(x) \mathrm{d} \mu(y) \\
& =\frac{1}{2} \iint\left\langle\left(\nabla^{2} V(x)+\nabla^{2} V(y)\right)^{-1}(\nabla f(x)+\nabla f(y)), \nabla f(x)+\nabla f(y)\right\rangle \mathrm{d} \mu(x) \mathrm{d} \mu(y) .
\end{aligned}
\]
We now expand the inner product, and note that the "cross term"
\[
\left\langle\left(\nabla^{2} V(x)+\nabla^{2} V(y)\right)^{-1} \nabla f(x), \nabla f(y)\right\rangle
\]
is odd in \(y\) for every fixed \(x\), so its integral vanishes. Using this and the symmetry between \(x\) and \(y\) we obtain
\[
\begin{aligned}
\operatorname{Var}_{\mu} f & \leq \iint\left\langle\left(\nabla^{2} V(x)+\nabla^{2} V(y)\right)^{-1} \nabla f(x), \nabla f(x)\right\rangle \mathrm{d} \mu(x) \mathrm{d} \mu(y) \\
& =\int\left\langle\left(\int\left(\nabla^{2} V(x)+\nabla^{2} V(y)\right)^{-1} \mathrm{~d} \mu(y)\right) \cdot \nabla f(x), \nabla f(x)\right\rangle \mathrm{d} \mu(x) \\
& =\int\left\langle H_{V} \nabla f, \nabla f\right\rangle \mathrm{d} \mu,
\end{aligned}
\]
as claimed. \(\square\)

\section*{8. A Poincaré inequality for smooth norms}

In this section we prove Theorem 1.8. We begin by collecting the necessary ingredients. The first ingredient gives us a more geometric representation for the inverse Hessian \(\left(\nabla^{2} \alpha\right)^{-1}\).

Lemma 8.1. Let \(\|\cdot\|\) be a norm on \(\mathbb{R}^{n}\) with unit ball \(K\), where \(K\) is smooth and has strictly positive Gaussian curvature. Define \(\alpha(x)=\frac{1}{2}\|x\|^{2}\). Then for every \(x \in \partial K\) and every \(u, v \in \mathbb{R}^{n}\) we have
\[
\left\langle\left(\nabla^{2} \alpha(x)\right)^{-1} u, v\right\rangle=\langle x, u\rangle\langle x, v\rangle+\left\langle x, n_{K}\right\rangle \mathrm{II}^{-1}\left(P_{T_{x} \partial K} u, P_{T_{x} \partial K} v\right) .
\]
Here \(n_{K}\) denotes the outer unit normal to \(\partial K\) at \(x, P_{T_{x} \partial K}\) denotes the orthogonal projection onto the tangent plane \(T_{x} \partial K\), and \(\mathrm{II}^{-1}\) denotes the inverse of the second fundamental form of the hypersurface \(\partial K\) at the point \(x\).

Proof. Let us simplify our notation, writing \(P\) for \(P_{T_{x} \partial K}\). We will also use \(S\) for the shape operator \(S: T_{x} \partial K \rightarrow T_{x} \partial K\), with the sign convention that \(S u=\partial_{u}\left(n_{K}\right)\). Finally, we will suppress the dependence on \(x\) whenever appropriate, writing for example \(\left(\nabla^{2} \alpha\right)^{-1}\) instead of \(\left(\nabla^{2} \alpha(x)\right)^{-1}\).

Since \(\alpha \equiv \frac{1}{2}\) on \(\partial K\) we know that \(\nabla \alpha=\lambda n_{K}\) for some \(\lambda \in \mathbb{R}\). To compute \(\lambda\) we note that \(\alpha\) is 2-homogeneous and therefore
\[
1=2 \alpha=\langle\nabla \alpha, x\rangle=\lambda\left\langle n_{K}, x\right\rangle,
\]
and so \(\nabla \alpha=\frac{n_{K}}{\left\langle n_{K}, x\right\rangle}\). Again, since \(\alpha\) is 2-homogeneous, we have that
\[
\nabla^{2} \alpha \cdot x=\nabla \alpha=\frac{n_{K}}{\left\langle n_{K}, x\right\rangle} .
\]
On the other hand, for all \(\xi \in T_{x} \partial K\) we may use the fact that \(\partial_{\xi}\left(n_{K}\right)=S \xi\). We have
\[
\partial_{\xi}\left(\left\langle n_{K}, x\right\rangle\right)=\langle S \xi, x\rangle+\left\langle n_{K}, \xi\right\rangle=\langle S \xi, x\rangle,
\]
and therefore
\[
\nabla^{2} \alpha \cdot \xi=\partial_{\xi}(\nabla \alpha)=\partial_{\xi}\left(\frac{n_{K}}{\left\langle n_{K}, x\right\rangle}\right)=\frac{S \xi}{\left\langle n_{K}, x\right\rangle}-\frac{\langle S \xi, x\rangle}{\left\langle n_{K}, x\right\rangle^{2}} n_{K} .
\]
It follows from (38) and (39) that if we define temporarily
\[
A u=\langle x, u\rangle x+\left\langle n_{K}, x\right\rangle S^{-1} P u
\]
then for all \(u \in \mathbb{R}^{n}\) we have
\[
\begin{aligned}
\left(\nabla^{2} \alpha\right)(A u) & =\langle x, u\rangle \frac{n_{K}}{\left\langle n_{K}, x\right\rangle}+\left\langle n_{K}, x\right\rangle\left(\frac{P u}{\left\langle n_{K}, x\right\rangle}-\frac{\langle P u, x\rangle}{\left\langle n_{K}, x\right\rangle^{2}} n_{K}\right) \\
& =P u+\langle u-P u, x\rangle \frac{n_{K}}{\left\langle n_{K}, x\right\rangle} \\
& =P u+\left\langle\left\langle u, n_{K}\right\rangle n_{K}, x\right\rangle \frac{n_{K}}{\left\langle n_{K}, x\right\rangle}=P u+\left\langle u, n_{K}\right\rangle n_{K}=u,
\end{aligned}
\]
which precisely means that \(A=\left(\nabla^{2} \alpha\right)^{-1}\). Therefore
\[
\begin{aligned}
\left\langle\left(\nabla^{2} \alpha\right)^{-1} u, v\right\rangle & =\langle A u, v\rangle=\langle x, u\rangle\langle x, v\rangle+\left\langle n_{K}, x\right\rangle\left\langle S^{-1} P u, v\right\rangle \\
& =\langle x, u\rangle\langle x, v\rangle+\left\langle n_{K}, x\right\rangle \mathrm{II}^{-1}(P u, P v)
\end{aligned}
\]
as claimed. \(\square\)

Our second ingredient is a Poincaré-type inequality on \(\partial K\) :
Lemma 8.2. Let \(V: \mathbb{R}^{n} \rightarrow \mathbb{R}\) be a smooth, convex function. Let \(\mu_{\partial K}\) be the measure on \(\partial K\) with density \(e^{-V}\left\langle x, n_{K}\right\rangle\) with respect to \(\left.\mathcal{H}^{n-1}\right|_{\partial K}\). Then for every \(C^{1}\) function \(f: \partial K \rightarrow \mathbb{R}\) such that \(\int_{\partial K} f \mathrm{~d} \mu_{\partial K}=0\) we have
\[
\int_{\partial K}(n-1-\langle\nabla V, x\rangle) f^{2} \mathrm{~d} \mu_{\partial K} \leq \int_{\partial K} \mathrm{II}^{-1}\left(\nabla_{\partial K} f, \nabla_{\partial K} f\right)\left\langle x, n_{K}\right\rangle \mathrm{d} \mu_{\partial K} .
\]

Lemma 8.2 is nothing more than a reformulation of a result of Kolesnikov-Milman from [14]. Specifically, restricting Theorem 1.1 of [14] to the manifold with boundary \(K\) and to the case \(N=\infty\), one obtains the following:

Proposition 8.3. Let \(V: \mathbb{R}^{n} \rightarrow \mathbb{R}\) be a smooth, convex function. Then for every \(C^{1}\) function \(g: \partial K \rightarrow \mathbb{R}\) such that \(\int_{\partial K} g e^{-V}=0\) we have
\[
\int_{\partial K}\left(H-\left\langle\nabla V, n_{K}\right\rangle\right) g^{2} e^{-V} \leq \int_{\partial K} \mathrm{II}^{-1}\left(\nabla_{\partial K} g, \nabla_{\partial K} g\right) e^{-V},
\]
where \(H\) denotes the mean curvature.
Here we use the convention that an integral on \(\partial K\) is always with respect to the Hausdorff measure \(\left.\mathcal{H}^{n-1}\right|_{\partial K}\) unless explicitly stated otherwise. Lemma 8.2 is obtained from Proposition 8.3 using a careful integration by parts:

Proof of Lemma 8.2. Given \(f: \partial K \rightarrow \mathbb{R}\) we define \(g: \partial K \rightarrow \mathbb{R}\) by \(g=f\left\langle x, n_{K}\right\rangle\). Since
\[
\int_{\partial K} g e^{-V}=\int_{\partial K} f\left\langle x, n_{K}\right\rangle e^{-V}=\int_{\partial K} f \mathrm{~d} \mu_{\partial K}=0,
\]
we deduce from Proposition 8.3 that
\[
\int_{\partial K}\left(H-\left\langle\nabla V, n_{K}\right\rangle\right) g^{2} e^{-V} \leq \int_{\partial K} \mathrm{II}^{-1}\left(\nabla_{\partial K} g, \nabla_{\partial K} g\right) e^{-V} .
\]

Similarly to Lemma 8.1, let us write \(P\) for the orthogonal projection to \(T_{x} \partial K\) and \(S: T_{x} \partial K \rightarrow T_{x} \partial K\) for the shape operator. Note that for \(h=\left\langle x, n_{K}\right\rangle\) and \(\xi \in T_{x} \partial K\) we have
\[
\partial_{\xi} h=\left\langle\xi, n_{K}\right\rangle+\langle x, S \xi\rangle=\langle x, S \xi\rangle=\langle P x, S \xi\rangle=\langle S P x, \xi\rangle,
\]
so \(\nabla_{\partial K} h=S P x\). Therefore
\[
\begin{aligned}
\mathrm{II}^{-1}\left(\nabla_{\partial K} g, \nabla_{\partial K} g\right) & =\left\langle S^{-1} \nabla_{\partial K}(f h), \nabla_{\partial K}(f h)\right\rangle \\
& =h^{2}\left\langle S^{-1} \nabla_{\partial K} f, \nabla_{\partial K} f\right\rangle+2 h f\left\langle S^{-1} \nabla_{\partial K} h, \nabla_{\partial K} f\right\rangle+f^{2}\left\langle S^{-1} \nabla_{\partial K} h, \nabla_{\partial K} h\right\rangle \\
& =h^{2} \mathrm{II}^{-1}\left(\nabla_{\partial K} f, \nabla_{\partial K} f\right)+\underbrace{h\left\langle P x, \nabla_{\partial K}\left(f^{2}\right)\right\rangle}_{(\star)}+\underbrace{f^{2}\left\langle P x, \nabla_{\partial K} h\right\rangle}_{(* *)} .
\end{aligned}
\]
We now integrate by parts the term (★). Note that
\[
\begin{aligned}
\operatorname{div}_{\partial K}(P x) & =\operatorname{div}_{\partial K} x-\operatorname{div}_{\partial K}\left(h n_{K}\right)=n-1-\left\langle\nabla_{\partial K} h, n_{K}\right\rangle-h \operatorname{div}_{\partial K}\left(n_{K}\right) \\
& =n-1-h H,
\end{aligned}
\]
and therefore
\[
\begin{aligned}
\int_{\partial K} h\left\langle P x, \nabla_{\partial K}\left(f^{2}\right)\right\rangle e^{-V}= & -\int_{\partial K} \operatorname{div}_{\partial K}\left(h e^{-V} \cdot P x\right) f^{2} \\
= & -\int_{\partial K}\left(\left\langle\left(\nabla_{\partial K} h-h \nabla_{\partial K} V\right), P x\right\rangle+h(n-1-h H)\right) f^{2} e^{-V} \\
= & -\int_{\partial K} f^{2}\left\langle P x, \nabla_{\partial K} h\right\rangle e^{-V}+\int_{\partial K} f^{2} h\left\langle\nabla_{\partial K} V, P x\right\rangle e^{-V} \\
& \quad-\int_{\partial K}(n-1-h H) h f^{2} e^{-V} .
\end{aligned}
\]
The first term in the expression above precisely cancels the term (**), so the righthand side of (40) can be written as
\[
\int_{\partial K} \mathrm{II}^{-1}\left(\nabla_{\partial K} f, \nabla_{\partial K} f\right) h \mathrm{~d} \mu_{\partial K}+\int_{\partial K} f^{2}\left\langle\nabla_{\partial K} V, P x\right\rangle \mathrm{d} \mu_{\partial K}-\int_{\partial K}(n-1-h H) f^{2} \mathrm{~d} \mu_{\partial K} .
\]
On the other hand, recalling that \(g=h f\) the left-hand side of (40) is
\[
\int_{\partial K}\left(H-\left\langle\nabla V, n_{K}\right\rangle\right) f^{2} h^{2} e^{-V}=\int_{\partial K}\left(H-\left\langle\nabla V, n_{K}\right\rangle\right) f^{2} h \mathrm{~d} \mu_{\partial K} .
\]

The term \(\int_{\partial K} H f^{2} h \mathrm{~d} \mu_{\partial K}\) cancels, and thus (40) is equivalent to
\[
\int_{\partial K}\left[(n-1)-\left\langle\nabla_{\partial K} V, P x\right\rangle-\left\langle\nabla V, n_{K}\right\rangle h\right] f^{2} \mathrm{~d} \mu_{\partial K} \leq \int_{\partial K} \mathrm{II}^{-1}\left(\nabla_{\partial K} f, \nabla_{\partial K} f\right) h \mathrm{~d} \mu_{\partial K} .
\]
Finally, we observe that
\[
\left\langle\nabla_{\partial K} V, P x\right\rangle+\left\langle\nabla V, n_{K}\right\rangle h=\langle P(\nabla V), P x\rangle+\left\langle\nabla V, n_{K}\right\rangle\left\langle x, n_{K}\right\rangle=\langle\nabla V, x\rangle,
\]
so the proof is complete. \(\square\)

The last ingredient we need is the following one-dimensional lemma, which is precisely [8, Lemma 8]:

Lemma 8.4. Let \(v, w:[0, \infty) \rightarrow \mathbb{R}\) be continuous functions and \(C^{1}\) on \((0, \infty)\). Let \(f\) be a \(C^{1}\) function on \([0, \infty)\) which is compactly supported (for simplicity) and satisfies \(f(0)=0\). Then for every \(\alpha \geq 0\) we have
\[
\int_{0}^{\infty} \frac{v^{\prime}}{t} f^{2} t^{\alpha} e^{-v-w} \mathrm{~d} t \leq \int_{0}^{\infty}\left(\left(f^{\prime}\right)^{2}+\alpha \cdot\left(\frac{f}{t}\right)^{2}-w^{\prime} \frac{f^{2}}{t}\right) t^{\alpha} e^{-v-w} \mathrm{~d} t .
\]

With all our lemmas stated, we are ready to prove Theorem 1.8.
Proof of Theorem 1.8. Since \(\nu\) is even and more log-concave than \(\mu\), we may write
\[
\mathrm{d} \nu(x)=e^{-W(x)} \mathrm{d} \mu(x)=e^{-v(\|x\|)-W(x)} \mathrm{d} x,
\]
where \(W\) is even and convex.
Using the standard approximation arguments one may assume that \(f\) is compactly supported and that the function \(W\) is smooth. The co-area formula implies that for all integrable functions \(\phi\) we have
\[
\int_{\mathbb{R}^{n}} \phi(x) \mathrm{d} x=\int_{\partial K} \int_{0}^{\infty} \phi(r x) r^{n-1} \mathrm{~d} r \mathrm{~d} \sigma_{K}(x)
\]
where \(\sigma_{K}\) is the measure on \(\partial K\) with density \(h(x)=\left\langle x, n_{K}\right\rangle\). In particular, we have
\[
\int \frac{v^{\prime}(\|x\|)}{\|x\|} f^{2} \mathrm{~d} \nu=\int_{\partial K} \int_{0}^{\infty} \frac{v^{\prime}(r)}{r} f(r x)^{2} r^{n-1} e^{-v(r)-W(r x)} \mathrm{d} r \mathrm{~d} \sigma_{K}(x) .
\]
Choosing \(f_{x}(r)=f(r x)\) and \(w_{x}(r)=W(r x)\), we have \(f_{x}(0)=f(0)=0\) as \(f\) is odd. Therefore we may use Lemma 8.4 and bound our integral by
\[
\int_{\partial K} \int_{0}^{\infty}[\underbrace{\langle\nabla f(r x), x\rangle^{2}}_{(A)}+\underbrace{(n-1)\left(\frac{f(r x)}{r}\right)^{2}-\langle\nabla W(r x), x\rangle \frac{f^{2}(r x)}{r}}_{(B)}] r^{n-1} e^{-v(r)-W(r x)} \mathrm{d} r \mathrm{~d} \sigma_{K}(x) .
\]

For term \((B)\) we will exchange the order of the integrals, and use Lemma 8.2 for the functions \(f_{r}(x)=\frac{f(r x)}{r}\) and \(W_{r}(x)=W(r x)\). Since \(f_{r}\) is odd and \(h e^{-W_{r}}\) is even we have \(\int_{\partial K} f_{r} h e^{-W_{r}}=0\), and so by the lemma
\[
\int_{\partial K}(n-1-\langle\nabla W(r x), r x\rangle)\left(\frac{f(r x)}{r}\right)^{2} h e^{-W(r x)} \leq \int_{\partial K} \mathrm{II}^{-1}\left(\nabla_{\partial K} f_{r}(x), \nabla_{\partial K} f_{r}(x)\right) h^{2} e^{-W(r x)} .
\]
Note that \(\nabla_{\partial K} f_{r}(x)=P_{x}(\nabla f(r x))\), where \(P_{x}\) denotes the projection to \(T_{x} \partial K\). Therefore we see that our integral \(\int \frac{v^{\prime}(\|x\|)}{\|x\|} f^{2} \mathrm{~d} \nu\) is bounded by
\[
\int_{\partial K} \int_{0}^{\infty}\left[\langle\nabla f(r x), x\rangle^{2}+\mathrm{II}^{-1}\left(P_{x} \nabla f(r x), P_{x} \nabla f(r x)\right) h\right] r^{n-1} e^{-v(r)-W(r x)} \mathrm{d} r \mathrm{~d} \sigma_{K}(x) .
\]
Using Lemma 8.1 the right-hand side above is equal to
\[
\int_{\partial K} \int_{0}^{\infty}\left\langle\left(\nabla^{2} \alpha(r x)\right)^{-1} \nabla f(r x), \nabla f(r x)\right\rangle r^{n-1} e^{-v(r)-W(r x)} \mathrm{d} r \mathrm{~d} \sigma_{K}(x),
\]
where we also used the fact that \(\nabla^{2} \alpha\) is 0-homogeneous and therefore \(\nabla^{2} \alpha(r x)=\) \(\nabla^{2} \alpha(x)\). Again by the co-area formula this expression is nothing more than
\[
\int_{\mathbb{R}^{n}}\left\langle\left(\nabla^{2} \alpha\right)^{-1} \nabla f, \nabla f\right\rangle \mathrm{d} \nu,
\]
so the proof is complete. \(\square\)

\section*{References}
\begin{itemize}
\item[] [1] S. Artstein-Avidan, A. Giannopoulos and V. D. Milman, Asymptotic Geometric Analysis, Part I, Mathematical Surveys and Monographs, vol. 202, American Mathematical Society, Providence, RI, 2015.
\item[] [2] K. J. Böröczky, E. Lutwak, D. Yang and G. Zhang, The log-Brunn-Minkowski inequality, Adv. Math. 231 (2012), no. 3-4, 1974-1997.
\item[] [3] S. G. Bobkov and M. Ledoux, From Brunn-Minkowski to Brascamp-Lieb and to logarithmic Sobolev inequalities, Geom. Funct. Anal. 10 (2000), no. 5, 1028-1052.
\item[] [4] H. J. Brascamp and E. H. Lieb, On extensions of the Brunn-Minkowski and Prékopa-Leindler theorems, including inequalities for log concave functions, and with an application to the diffusion equation, J. Funct. Anal. 22 (1976), no. 4, 366-389.
\item[] [5] H. J. Brascamp and E. H. Lieb, Some inequalities for Gaussian measures and the long-range order of the one-dimensional plasma. In Functional Integration and its Applications, Proceedings of the Conference on Functional Integration, Cumberland Lodge, England, edited by A. M. Arthurs, pages 1-14. Clarendon Press, 1975.
\item[] [6] D. Cordero-Erausquin and A. Eskenazis, Concavity principles for weighted marginals, arXiv preprint arXiv:2506.16941 (2025).
\item[] [7] D. Cordero-Erausquin, M. Fradelizi and B. Maurey, The (B) conjecture for the Gaussian measure of dilates of symmetric convex sets and related problems, J. Funct. Anal. 214 (2004), no. 2, 410-427.
\item[] [8] D. Cordero-Erausquin and L. Rotem, Improved log-concavity for rotationally invariant measures of symmetric convex sets, Ann. Probab. 51 (2023), no. 3, 987-1003.
\end{itemize}
\begin{itemize}
\item[] [9] A. Eskenazis, P. Nayar and T. Tkocz, Gaussian mixtures: entropy and geometric inequalities, Ann. Probab. 46 (2018), no. 5, 2908-2945.
\item[] [10] L. C. Evans, Partial Differential Equations, 2nd ed., Graduate Studies in Mathematics, vol. 19, American Mathematical Society, Providence, RI, 2010.
\item[] [11] L. Gross, Logarithmic Sobolev inequalities, Amer. J. Math. 97 (1975), no. 4, 1061-1083.
\item[] [12] A. V. Kolesnikov and G. V. Livshyts, On the Gardner-Zvavitch conjecture: symmetry in inequalities of Brunn-Minkowski type, Adv. Math. 384 (2021), Paper No. 107689, 23 pp.
\item[] [13] A. V. Kolesnikov and E. Milman, Sharp Poincaré-type inequality for the Gaussian measure on the boundary of convex sets, in Geometric Aspects of Functional Analysis, Lecture Notes in Math., vol. 2169, Springer, Cham, 2017, pp. 221-234.
\item[] [14] A. V. Kolesnikov and E. Milman, Poincaré and Brunn-Minkowski inequalities on the boundary of weighted Riemannian manifolds , Amer. J. Math. 140 (2018), no. 5, 1147-1185.
\item[] [15] R. Latała, On some inequalities for Gaussian measures, Proceedings of the International Congress of Mathematicians, Vol. II (Beijing, 2002), Higher Ed. Press, Beijing, 2002, pp. 813-822.
\item[] [16] L. Leindler, On a certain converse of Hölder's inequality. II, Acta Sci. Math. (Szeged) 33 (1972), 217-223.
\item[] [17] OpenAI, The logarithmic Brunn-Minkowski conjecture, OpenAI Math Release preprint https://github.com/openai/math/blob/main/preprints/The-logarithmic-Brunn-Minkowski-conjecture-September-23-2026/paper.pdf (2026)
\item[] [18] A. Prékopa, Logarithmic concave measures with application to stochastic programming, Acta Sci. Math. (Szeged) 32 (1971), 301-316.
\item[] [19] A. Prékopa, On logarithmic concave measures and functions, Acta Sci. Math. (Szeged) 34 (1973), 335-343.
\item[] [20] C. Saroglou, More on logarithmic sums of convex bodies, Mathematika 62 (2016), no. 3, 818-841.
\end{itemize}

Sorbonne Université
Email address: dario.cordero@imj-prg.fr
School of Mathematics, Georgia Institute of Technology, Atlanta, GA
Email address: glivshyts6@math.gatech.edu
Technion, Israel
Email address: lrotem@technion.ac.il