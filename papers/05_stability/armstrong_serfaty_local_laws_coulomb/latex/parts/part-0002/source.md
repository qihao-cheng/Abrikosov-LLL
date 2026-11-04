Proof. Let us first change \(\widetilde{\mathrm{r}}_{i}\) relative to \(\omega\) into \(\widetilde{\mathrm{r}}_{i}\) relative to \(\omega_{1}\) for \(x_{i} \in \omega_{1}\) respectively \(\widetilde{\mathrm{r}}_{i}\) relative to \(\omega_{2}\) for \(x_{i} \in \omega_{2}\). This increases these truncation parameters, hence in view of Lemma B.1, it may only decrease the computed value of \(\mathrm{H}_{U}\). Splitting the obtained integral
into two pieces we deduce that
\[
\begin{aligned}
\mathrm{H}_{U}^{\omega}\left(X_{N}, \Omega\right) \geq \frac{1}{2 \mathrm{c}_{\mathrm{d}}} & \left(\int_{\omega_{1}}\left|\nabla w_{\breve{r}_{i}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \omega_{1}} \mathrm{~g}\left(\widetilde{r}_{i}\right)\right)-\sum_{i, x_{i} \in \omega_{1}} \int_{\Omega \cap U} \mathbf{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right) d \mu(x) \\
& \quad+\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\omega_{2}}\left|\nabla w_{\widetilde{r}_{i}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \omega_{2}} \mathrm{~g}\left(\widetilde{r}_{i}\right)\right)-\sum_{i, x_{i} \in \omega_{2}} \int_{\Omega \cap U} \mathbf{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right) d \mu(x),
\end{aligned}
\]
where \(w\) is as in (2.30) and the \(\widetilde{\mathrm{r}}_{i}\) are those relative to \(\omega_{1}\), resp. \(\omega_{2}\). It follows that (3.3) holds. The first item of (3.2) is a consequence of the minimality property (2.31). The second item is proven by using the minimality property (2.31). \(\square\)

As already observed and used in [SS1, SS2, RS, PS, LS1], solving Neumann problems allows to get subadditive energy estimates over subcubes by using the following lemma (whose proof we omit) which exploits that the Neumann electric field is the \(L^{2}\) projection of any compatible electric field onto gradients.

Lemma 3.4 (Projection lemma). Assume that \(U\) is a compact subset of \(\mathbb{R}^{\mathrm{d}}\) with piecewise \(C^{1}\) boundary. Assume \(E\) is a vector-field satisfying a relation of the form
\[
\left\{\begin{array}{lr}
-\operatorname{div} E=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) & \text { in } U \\
E \cdot \nu=0 & \text { on } \partial U,
\end{array}\right.
\]
and \(u\) solves
\[
\left\{\begin{array}{lr}
-\Delta u=c_{d}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) & \text { in } U \\
\frac{\partial u}{\partial \nu}=0 & \text { on } \partial U .
\end{array}\right.
\]
Then
\[
\int_{U}\left|\nabla u_{\breve{r}}\right|^{2} \leq \int_{U}\left|E-\sum_{i=1}^{N} \nabla \mathbf{f}_{\breve{r}_{i}}\left(\cdot-x_{i}\right)\right|^{2} .
\]

We now check that the energies F is sub-additive, as desired. One can check that G is superadditive as a consequence of (3.3).

Lemma 3.5 (Sub and superadditivity). Assume \(U\) is the union of two sets \(U_{1}, U_{2}\) with disjoint interiors and piecewise \(C^{1}\) boundaries. If \(X_{N}\) is a configuration in \(U_{1}\) and \(Y_{N^{\prime}}\) a configuration in \(U_{2}\) with \(\mu\left(U_{1}\right)=N, \mu\left(U_{2}\right)=N^{\prime}\), then
\[
\mathrm{F}\left(X_{N} \cup Y_{N^{\prime}}, U\right) \leq \mathrm{F}\left(X_{N}, U_{1}\right)+\mathrm{F}\left(Y_{N^{\prime}}, U_{2}\right) .
\]
Proof. For (3.5), let \(u\) and \(u^{\prime}\) be the solutions to the Neumann problems associated with the definition of F in (2.21) and set \(E=\nabla u, E^{\prime}=\nabla u^{\prime}\). We have
\[
-\operatorname{div} E=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) \text { in } U_{1} \quad-\operatorname{div} E^{\prime}=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N^{\prime}} \delta_{y_{i}}-\mu\right) \text { in } U_{2} .
\]
We may now define \(E^{0}=E \mathbf{1}_{U_{1}}+E^{\prime} \mathbf{1}_{U_{2}}\) and note that it satisfies
\[
\begin{cases}-\operatorname{div} E^{0}=\mathrm{c}_{\mathrm{d}}\left(\sum_{p \in X_{N} \cup Y_{N^{\prime}}} \delta_{p}-\mu\right) & \text { in } U \\ E^{0} \cdot \nu=0 & \text { on } \partial U\end{cases}
\]

Indeed, no divergence is created across \(\partial U_{1} \cap \partial U_{2}\) thanks to the vanishing normal components on both sides. The result then follows from Lemma 3.4. \(\square\)

The subadditivity property has the following counterpart for the partition functions.
Lemma 3.6. Assume \(U\) is partitioned into \(p\) disjoint sets \(Q_{i}, i \in[1, p]\) which are such that \(\mu\left(Q_{i}\right)=N_{i}\) with \(N_{i}\) integer. We have
\[
\mathrm{K}(U) \geq \frac{N!N^{-N}}{N_{1}!\ldots N_{p}!N_{1}^{-N_{1}} \ldots N_{p}^{-N_{p}}} \prod_{i=1}^{p} \mathrm{~K}\left(Q_{i}\right) .
\]
Proof. It suffices to partition the phase space into sets of the form \(\left\{x_{i_{1}}, \ldots, x_{i_{N_{j}}} \in Q_{j}\right\}\) for each \(j=1, \ldots, p\), then to use (3.5), noting that the number of ways to distribute \(N\) points in the \(p\) sets with \(N_{i}\) points in each set is \(\frac{N!}{N_{1}!\ldots N_{p}!}\). \(\square\)
3.3. Preliminary energy and free energy controls. We start with a rough bound on F which yields an upper bound for K.

Lemma 3.7 (Upper bound for \(\mathrm{K}(U)\) ). Assume \(\mu(U)=N\), then we have for any \(X_{N}\),
\[
\mathrm{F}\left(X_{N}, U\right) \geq-C N,
\]
and
\[
\log \mathrm{K}(U) \leq C \beta N,
\]
where \(C>0\) depends only on d and \(\Lambda\).
Proof. The relation (3.9) is a consequence of (B.8) and (3.10) follows directly. \(\square\)

Obtaining a lower bounds is a much more delicate task. For that we use an argument inspired by [GaZ2]. We have the following a priori lower bound, in which the logarithmic correction \(\chi(\beta)\) (in dimension 2, for \(\beta\) small) appears for the first time. At this point we need to distinguish between the number of points a configuration has in a generic set \(U\), that we will denote \(\bar{N}\), and the number of points in the original problem, denoted \(N\), which corresponds to \(\mu\left(\mathbb{R}^{\mathrm{d}}\right)\) and also dictated the blow-up lengthscale \(N^{-\frac{1}{\mathrm{~d}}}\).

Proposition 3.8. Assume \(U\) is either \(\mathbb{R}^{\mathrm{d}}\) or a finite disjoint union of hyperrectangles with parallel sides belonging to \(\mathcal{Q}_{R}\) for some \(R \geq \max \left(1, \beta^{-\frac{1}{\mathrm{~d}}}\right)\) all included in \(\Sigma\), or the complement of such a set. Let \(\mu\) be a density such that \(0<m \leq \mu \leq \Lambda\) in the set \(\Sigma\) and satisfying (1.13). Assume \(\mu(U)=\bar{N}\) is an integer. If \(\mathrm{d}=2\) assume in addition (if \(U\) is unbounded) that
\[
\mu\left(\Sigma^{c} \cap U\right) \leq C \frac{\bar{N}}{\log N}
\]
and
\[
\iint_{U^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y) \geq-C \bar{N}^{2} \log N .
\]
There exists \(C>0\), depending only on \(m, \mathrm{~d}\) and \(\Lambda\) and the constants in (3.11) and (3.12), such that
\[
\log \mathrm{K}(U) \geq-C \begin{cases}\beta \chi(\beta) \bar{N} & \text { in } \mathrm{d}=2, \\ \beta \bar{N}+|\partial U| \min \left(\beta^{\frac{1}{\mathrm{~d}-2}}, 1\right) & \text { in } \mathrm{d} \geq 3 .\end{cases}
\]

We note that (3.12) is automatically satisfied by scaling with \(C=\frac{1}{2}\) if \(\mu\) is the blown-up of \(\mu_{\theta}\) by \(N^{\frac{1}{\mathrm{~d}}}\).

Proof. Step 1: the case of the whole space. In the whole space with \(\mu(U)=\mu\left(\mathbb{R}^{\mathrm{d}}\right)=N\) we have
\[
\mathrm{F}\left(X_{N}, \mathbb{R}^{\mathrm{d}}\right)=\frac{1}{2} \iint_{\triangle^{c}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(y) .
\]
Starting from (2.33) we have
\[
\mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right)=N^{-N} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mathbb{R}^{\mathrm{d}}\right)\right) d \mu^{\otimes N}\left(X_{N}\right)
\]
Using Jensen's inequality as inspired by [GaZ2], we may then write
\[
\log \mathrm{K}\left(\mathbb{R}^{d}\right) \geq-\frac{\beta}{N^{N}} \int_{\left(\mathbb{R}^{d}\right)^{N}} \mathrm{~F}\left(X_{N}, \mathbb{R}^{d}\right) d \mu^{\otimes N}\left(X_{N}\right) .
\]
We next insert the result of (3.14) to obtain
\[
\begin{array}{rl}
\int_{\left(\mathbb{R}^{\mathbb{d}^{d}}\right)^{N}} & \mathrm{~F}\left(X_{N}, \mathbb{R}^{\mathrm{d}}\right) d \mu^{\otimes N} \\
= & \frac{1}{2} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}}\left(\sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)-2 \sum_{i=1}^{N} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~g}\left(x_{i}-y\right) d \mu(y)\right. \\
& \left.\quad+\iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)\right) d \mu^{\otimes N}\left(X_{N}\right) \\
= & \frac{1}{2}\left(N(N-1) N^{N-2}-2 N N^{N-1}+N N^{N-1}\right) \iint_{\left(\mathbb{R}^{\mathrm{d}}\right)^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y) \\
= & -\frac{1}{2} N^{N-1} \iint_{\left(\mathbb{R}^{\mathrm{d}}\right)^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)
\end{array}
\]
It follows that
\[
\log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right) \geq \frac{\beta}{2 N} \iint_{\left(\mathbb{R}^{\mathrm{d}}\right)^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y) .
\]
If \(\mathrm{d} \geq 3, \mathrm{~g} \geq 0\) hence this yields \(\log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right) \geq 0\), which implies the desired result. If \(\mathrm{d}=2\), this yields \(\log \mathrm{K}\left(\mathbb{R}^{2}\right) \geq-\beta N \log N\), which is unsufficient if \(\beta\) is not very small. We will improve this below.
Step 2: The case of a more general domain.
Substep 2.1: setting up the Green function.
Let \(U\) be a general domain with piecewise \(C^{1}\) boundary such that \(\mu(U)=\bar{N}\) an integer. We note that the assumption on \(U\) implies that \(\partial U\) is a bounded set.

Denote \(\widehat{U}:=\{x \in U: \operatorname{dist}(x, \partial U) \leq 1\}\) and let \(\bar{\mu}\) be defined in \(\widehat{U}\) by
\[
\bar{\mu}(x):= \begin{cases}\mu(x) \exp (-\beta M \mathrm{~h}(x)) & \text { if } \beta \leq 1, \\ 0 & \text { if } \beta>1,\end{cases}
\]
where h is as in (2.20) and \(M>0\) is a constant to be selected below. Below (in Substep 2.3) we will extend the definition of \(\bar{\mu}\) to the rest of \(U\) in such a way that it remains bounded, that \(\mu=\bar{\mu}\) on \(\{x \in U: \operatorname{dist}(x, \partial U)>2\}\), and that \(\bar{\mu}(U)=\mu(U)=\bar{N}\).

First we claim that we have
\[
\begin{aligned}
\mathrm{F}\left(X_{\bar{N}}, U\right)=\frac{1}{2} \iint_{\triangle^{c}} G_{U}(x, y) d\left(\sum_{i=1}^{\bar{N}} \delta_{x_{i}}-\mu\right)(x) d\left(\sum_{i=1}^{\bar{N}} \delta_{x_{i}}\right. & -\mu)(y) \\
& +\frac{1}{2} \sum_{i=1}^{\bar{N}} H_{U}\left(x_{i}\right)+\sum_{i=1}^{\bar{N}} \mathrm{~h}\left(x_{i}\right)
\end{aligned}
\]
where \(G_{U}\) is the Neumann Green kernel of \(U\), characterized as the solution of
\[
\begin{cases}-\Delta G_{U}(x, y)=\mathrm{c}_{\mathrm{d}}\left(\delta_{y}(x)-\frac{1}{\bar{\mu}(U)} \bar{\mu}\right) & \text { in } U, \\ -\frac{\partial G_{U}}{\partial \nu}=0 & \text { on } \partial U,\end{cases}
\]
and
\[
H_{U}(x):=\lim _{y \rightarrow x} G_{U}(x, y)-\mathrm{g}(x-y) .
\]
We check that \(G_{U}\) and thus \(H_{U}\) exist and are well-defined up to an additive constants. First, under our assumptions we claim that \(v=\mathrm{g} *\left(\delta_{y}-\frac{1}{\bar{\mu}(U)} \bar{\mu}\right)\) is well-defined. Indeed, in dimension \(\mathrm{d} \geq 3\) the convolution of g with \(\bar{\mu}\) is well-defined (since \(\bar{\mu} \in \cap_{p} L^{p}\) ) and is in \(L^{p}\) by the Hardy-Littlewood Sobolev inequality. In dimension \(\mathrm{d}=2\) we need that \(\int_{U} \mathrm{~g}(x-z) d \bar{\mu}(z)<\infty\). If \(U\) is bounded then this is immediate from the boundedness of \(\mu\) and \(\bar{\mu}\). If \(U\) is unbounded, since \(\bar{\mu}\) and \(\mu\) differ only near \(\partial U\) which is bounded, it follows from (1.13). Secondly, we may solve for \(w=G_{U}-v\) which satisfies
\[
\begin{cases}-\Delta w=0 & \text { in } U \\ \frac{\partial w}{\partial \nu}=-\frac{\partial v}{\partial \nu} & \text { on } \partial U\end{cases}
\]
which can be done variationally since \(\partial U\) is bounded.
We may now observe that \(u:=\int_{U} G_{U}(x, y) d f(y)\) is solution to
\[
\begin{cases}-\Delta u=\mathrm{c}_{\mathrm{d}}\left(f-\frac{\bar{\mu}}{\bar{\mu}(U)} \int_{U} f\right) & \text { in } U \\ \frac{\partial u}{\partial \nu}=0 & \text { on } \partial U .\end{cases}
\]
The function \(u\) of (2.22) is thus equal to \(\int_{U} G_{U}(x, y) d\left(\sum_{i=1}^{\bar{N}} \delta_{x_{i}}-\mu\right)(y)\). To obtain the claim (3.17) it then suffices to integrate by parts from the formula (2.21) similarly as in (2.18).
Substep 2.2: lower bound.
Starting from (2.33) we have in both cases \(\beta \geq 1\) or \(\beta \leq 1\),
\[
\mathrm{K}(U) \geq \bar{N}^{-\bar{N}} \int_{U^{\bar{N}}} \exp \left(-\beta \mathrm{F}\left(X_{\bar{N}}, U\right)-\sum_{i=1}^{\bar{N}} \log \frac{\bar{\mu}}{\mu}\left(x_{i}\right)\right) d \bar{\mu}^{\otimes \bar{N}}\left(X_{\bar{N}}\right),
\]
with the convention that \(\bar{\mu} \log \bar{\mu}=0\) when \(\bar{\mu}=0\). Using Jensen's inequality, we may then write
\[
\log \mathrm{K}(U) \geq \frac{1}{\bar{N}^{\bar{N}}} \int_{U^{\bar{N}}}\left(-\beta \mathrm{F}\left(X_{\bar{N}}, U\right)-\sum_{i=1}^{\bar{N}} \log \frac{\bar{\mu}}{\mu}\left(x_{i}\right)\right) d \bar{\mu}^{\otimes \bar{N}}\left(X_{\bar{N}}\right)
\]

We next insert the result of (3.17) to find
\[
\begin{aligned}
& \int_{U^{\bar{N}}}\left(\mathrm{~F}\left(X_{\bar{N}}, U\right)+\frac{1}{\beta} \sum_{i=1}^{\bar{N}} \log \frac{\bar{\mu}}{\mu}\left(x_{i}\right)\right) d \bar{\mu}^{\otimes \bar{N}}\left(X_{\bar{N}}\right) \\
& =\frac{1}{2} \int_{U^{\bar{N}}}\left(\sum_{i \neq j} G_{U}\left(x_{i}, x_{j}\right)-2 \sum_{i=1}^{\bar{N}} \int_{U} G_{U}\left(x_{i}, y\right) d \mu(y)+\iint_{U^{2}} G_{U} d \mu d \mu\right) d \bar{\mu}^{\otimes \bar{N}}\left(X_{\bar{N}}\right) \\
& \quad+\int_{U^{\bar{N}}}\left(\frac{1}{2} \sum_{i=1}^{\bar{N}} H_{U}\left(x_{i}\right)+\sum_{i=1}^{\bar{N}} \mathrm{~h}\left(x_{i}\right)+\frac{1}{\beta} \sum_{i=1}^{\bar{N}} \log \frac{\bar{\mu}}{\mu}\left(x_{i}\right)\right) d \bar{\mu}^{\otimes \bar{N}}\left(X_{\bar{N}}\right) \\
& =\frac{1}{2} \bar{N}(\bar{N}-1) \bar{N}^{\bar{N}-2} \iint_{U^{2}} G_{U}(x, y) d \bar{\mu}(x) d \bar{\mu}(y)-\bar{N}^{\bar{N}} \iint_{U^{2}} G_{U}(x, y) d \bar{\mu}(x) d \mu(y) \\
& \quad+\frac{1}{2} \bar{N}^{\bar{N}} \iint_{U^{2}} G_{U}(x, y) d \mu(x) d \mu(y)+\frac{1}{2} \bar{N}^{\bar{N}} \int_{U}\left(H_{U}(x)+\frac{2}{\beta} \log \frac{\bar{\mu}}{\mu}(x)+2 \mathrm{~h}(x)\right) d \bar{\mu}(x) \\
& =\frac{1}{2} \bar{N}^{\bar{N}}\left[\iint_{U^{2}} G_{U}(x, y) d(\mu-\bar{\mu})(x) d(\mu-\bar{\mu})(y)-\frac{1}{\bar{N}} \iint_{U^{2}} G_{U}(x, y) d \bar{\mu} d \bar{\mu}\right. \\
& \left.\quad+\int_{U}\left(H_{U}+\frac{2}{\beta} \log \frac{\bar{\mu}}{\mu}+2 \mathrm{~h}\right) d \bar{\mu}\right] .
\end{aligned}
\]
It follows that
\[
\begin{gathered}
\log \mathrm{K}(U) \geq-\beta \frac{1}{2}\left[\iint_{U^{2}} G_{U}(x, y) d(\mu-\bar{\mu})(x) d(\mu-\bar{\mu})(y)-\bar{N}^{-1} \iint_{U^{2}} G_{U}(x, y) d \bar{\mu}(x) d \bar{\mu}(y)\right. \\
\left.+\int_{U}\left(H_{U}+\frac{2}{\beta} \log \frac{\bar{\mu}}{\mu}+2 \mathrm{~h}\right) d \bar{\mu}\right]
\end{gathered}
\]

Substep 2.3: discussion of the three terms and end of the definition of \(\bar{\mu}\). We now give an upper bound for the three terms in the right-hand side. We observe that by definition (3.16) bounding \(\int\left(2 \log \frac{\bar{\mu}}{\mu}+2 \beta \mathrm{~h}\right) d \bar{\mu}\) involves evaluating \(\int \beta \mathrm{g}(r) \exp (-C \beta(\mathrm{~g}(r)-C)) d r\), while bounding \(\int|\mu-\bar{\mu}|\) involves evaluating \(\int|\exp (-C \beta(\mathrm{~g}(r)-C))-1| d r\), where \(r\) is the distance to \(\partial U\).

With explicit computations using the expression for g and a change of variables we observe that
\[
\int_{0}^{1} \beta \mathrm{~g}(r) \exp (-\beta \mathrm{g}(r)) d r \leq C \begin{cases}\min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right) & \text { if } \mathrm{d} \geq 3 \\ \min (1, \beta) & \text { if } \mathrm{d}=2\end{cases}
\]
and
\[
\int_{0}^{1}|\exp (-\beta \mathrm{g}(r))-1| d r \leq C \begin{cases}\min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right) & \text { if } \mathrm{d} \geq 3 \\ \min (1, \beta) & \text { if } \mathrm{d}=2\end{cases}
\]

Thus we find
\[
\int_{\widehat{U}}|\mu-\bar{\mu}|+\int_{\widehat{U}}\left(\log \frac{\bar{\mu}}{\mu}+\beta \mathbf{h}(x)\right) d \bar{\mu} \leq C \mu(\widehat{U}) \begin{cases}\min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right) & \text { if } \mathrm{d} \geq 3 \\ \min (1, \beta) & \text { if } \mathrm{d}=2\end{cases}
\]
We next claim that we can distribute \(\bar{\mu}-\mu\) in \(\{x \in U, \operatorname{dist}(x, \partial U) \leq 2\} \backslash \widehat{U}\) so that
\[
\iint_{U^{2}} G_{U}(x, y) d(\mu-\bar{\mu})(x) d(\mu-\bar{\mu})(y) \leq C \mu(\widehat{U})
\]
and
\[
\int_{U} \log \frac{\bar{\mu}}{\mu} d \bar{\mu} \leq C \mu(\widehat{U}) \begin{cases}\min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right) & \text { if } \mathrm{d} \geq 3 \\ \min (1, \beta) & \text { if } \mathrm{d}=2\end{cases}
\]
This will allow us to extend \(\bar{\mu}-\mu\) by 0 in \(\{x \in U, \operatorname{dist}(x, \partial U) \geq 2\}\) in such a way that \(\bar{\mu}(U)=\mu(U)\) and \(\bar{\mu} \leq C\). This is accomplished by partitioning \(\{x \in U, \operatorname{dist}(x, \partial U) \leq 2\}\) into disjoint cells \(\mathcal{C}_{i}\) of bounded size, and then design \(\bar{\mu}\) in \(\mathcal{C}_{i}\) so that \(\bar{\mu}\) remains bounded by a constant depending only on \(\mathrm{d}, m\) and \(\Lambda\), and \(\int_{\mathcal{C}_{i}} \mu-\bar{\mu}=0\). We may then solve for \(-\Delta u_{i}=\mu-\bar{\mu}\) with zero Neumann data on the boundary of each cell \(\mathcal{C}_{i}\). Letting \(E=\sum_{i} \mathbf{1}_{\mathcal{C}_{i}} \nabla u_{i}\) we have that \(-\operatorname{div} E=\mu-\bar{\mu}\) in \(U\) and \(E \cdot \nu=0\) on \(\partial U\). Then, by \(L^{2}\) projection argument as in Lemma 3.4 we find that
\[
\iint_{U^{2}} G_{U}(x, y) d(\mu-\bar{\mu})(x) d(\mu-\bar{\mu})(y) \leq \int_{U}|E|^{2} \leq \sum_{i} \int_{\mathcal{C}_{i}}\left|\nabla u_{i}\right|^{2},
\]
and this is bounded by a constant times the number of cells, which is proportional to \(|\partial U|\), hence equivalently to \(\mu(\widehat{U})\) since \(\mu\) is bounded below in \(\Sigma\) and \(\partial U\) must be included in \(\Sigma\) by assumption. This proves (3.24) and (3.25) is bounded by the number of cells times the bound of (3.21).

We then apply Proposition A. 1 of the appendix with the measure \(\frac{\bar{\mu}}{\bar{\mu}(U)}\), up to adding a constant to \(G_{U}\) (hence subtracting it from \(H_{U}\), which has a null total effect in the above right-hand side) we have
\[
\int_{U} G_{U}(x, y) d x=0
\]
and
\[
H_{U}(x) \leq-\bar{N}^{-1} \int_{U} \mathrm{~g}(x-z) d \bar{\mu}(z)+C \max (\mathrm{~g}(\operatorname{dist}(x, \partial U)), 1) .
\]
We then deduce that in view of (3.16), we have
\[
H_{U}+\frac{2}{\beta} \log \frac{\bar{\mu}}{\mu}+\mathrm{h} \leq-\bar{N}^{-1} \int_{U} \mathrm{~g}(x-z) d \bar{\mu}(z)+C \max (\mathrm{~g}(\operatorname{dist}(x, \partial U)), 1)-2 M \mathrm{~h}+\mathrm{h} \text { in } \widehat{U} .
\]
In \(U \widehat{U}\), since dist \((x, \partial U) \geq 1\), thanks to (3.27), we have instead
\[
H_{U}+\mathrm{h} \leq-\bar{N}^{-1} \int_{U} \mathrm{~g}(x-z) d \bar{\mu}(z)+C
\]

Choosing \(M\) so that \(2 M-1=C\) with \(C\) the same constant as in (3.27), and using (3.25), we deduce that
\[
\begin{aligned}
& \int_{U}\left(H_{U}+\frac{2}{\beta} \log \frac{\bar{\mu}}{\mu}+\mathrm{h}\right) d \bar{\mu} \\
& \quad \leq-\bar{N}^{-1} \iint_{U^{2}} \mathrm{~g}(x-y) d \bar{\mu}(x) d \bar{\mu}(y)+C \bar{N}+C \mu(\widehat{U}) \begin{cases}\frac{1}{\beta} \min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right) & \text { if } \mathrm{d} \geq 3, \\
\frac{1}{\beta} \min (1, \beta) & \text { if } \mathrm{d}=2 .\end{cases}
\end{aligned}
\]
In view of (3.19), we have that \(\int_{U} G_{U}(x, y) d \bar{\mu}(y)=c s t\), while \(\iint_{U^{2}} G_{U}(x, y) d \bar{\mu}(y) d x=0\) from (3.26), hence \(c s t=0\). It follows that
\[
\iint_{U^{2}} G_{U} d \bar{\mu}(x) d \bar{\mu}(y)=0 .
\]
Finally
\[
\bar{N}^{-1} \iint_{U^{2}} \mathrm{~g}(x-y) d \bar{\mu}(x) d \bar{\mu}(y) \geq \begin{cases}0 & \text { if } \mathrm{d} \geq 3, \\ -C \bar{N}(\log R+1) & \text { if } \mathrm{d}=2, U=Q_{R}, \\ -C \bar{N} \log N & \text { otherwise. }\end{cases}
\]
Inserting this and (3.29), (3.28) and (3.24) into (3.20) and using (3.12) we conclude that, for a constant \(C>0\) depending only on \(\mathrm{d}, m\), and \(\Lambda\),
\[
\log \mathrm{K}(U) \geq-C \mu(\widehat{U})\left\{\begin{array}{lll}
\min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right) & \text { if } \mathrm{d} \geq 3, \\
\min (1, \beta) & \text { if } \mathrm{d}=2
\end{array}-C \beta \begin{cases}0 & \text { if } \mathrm{d} \geq 3, \\
\bar{N}(\log R+1) & \text { if } \mathrm{d}=2, U=Q_{R} \\
\bar{N} \log N & \text { if } \mathrm{d}=2, U \text { unbounded. }\end{cases}\right.
\]
In the case \(\mathrm{d} \geq 3\) this completes the proof.
We next treat the case of a cube in \(\mathrm{d}=2\) by a superadditivity argument.
Substep 2.4: the superadditivity argument. Let us now partition \(U=Q_{R}\) into \(p\) hyperrectangles in \(\mathcal{Q}_{r}\) with \(r=\max \left(1, \beta^{-\frac{1}{2}}\right)\). Note that this scale is roughly equal to \(\rho_{\beta}\), the minimal lengthscale at temperature \(\beta\), see (1.15). For each hyperrectangle, we have from (3.30) a \(\log \mathrm{K}\) bounded below by \(-C r^{\mathrm{d}-1} \min (1, \beta)-C \beta r^{\mathrm{d}}(1+\log r)\).

Using (3.8) and Stirling's formula (the \(\log \left(N!N^{-N}\right)\) cancels with \(\sum_{i} \log \left(N_{i}!N_{i}^{-N_{i}}\right)\) up to order \(\log N\) ) and since \(p=O(\beta \bar{N})\) we thus get
\[
\begin{aligned}
\log \mathrm{K}(U) & \geq-C p \log r^{\mathrm{d}}-C p+p\left(-C \min (1, \beta) r^{\mathrm{d}-1}-C \beta r^{\mathrm{d}}(1+\log r)\right) \\
& \geq \begin{cases}-C \bar{N} \beta(1+|\log \beta|) & \text { if } \beta \leq 1 \\
-C \beta \bar{N} & \text { if } \beta>1 .\end{cases}
\end{aligned}
\]
In view of (1.14), we thus conclude as desired that
\[
\log \mathrm{K}(U) \geq-C \beta \chi(\beta) \bar{N} .
\]
This completes the proof in the case \(\mathrm{d}=2\) and \(U\) is a cube. We can check that the same argument works as well for other nondegenerate Lipschitz cells.
Step 3: the case of general \(U\). We split \(\Sigma \cap U\) (which is a set which a Lipschitz boundary) into nondegenerate cells \(Q_{i}\) of size \(\min \left(1, \beta^{-\frac{1}{2}}\right)\) with \(\mu\left(Q_{i}\right)\) integer. The same superadditivity
argument as in the last step provides the bound
\[
\log \mathrm{K}(\Sigma \cap U) \geq-C \beta \chi(\beta) \mu(\Sigma \cap U) \geq-C \beta \chi(\beta) \bar{N} .
\]
On the other hand we may insert (3.11) into (3.30) to get \(\log \mathrm{K}\left(\Sigma^{c} \cap U\right) \geq-C \beta \bar{N}\). Another application of the superadditivity (3.8) relative to \(\Sigma \cap U\) and \(\Sigma^{c} \cap U\) concludes the proof of (3.13). \(\square\)

Thanks to the a priori bounds (3.10) and (3.13), we deduce a first control on the exponential moments of the energy. (In the rest of the paper, we highlight when needed the dependence in \(\beta\) of the partition functions, as a superscript.)
Corollary 3.9. Assume \(U\) and \(\mu\) are as in Proposition 3.8, and \(\mu(U)=\bar{N}\). There exists a constant \(C>0\) depending only on \(\mathrm{d}, m, \Lambda\) and the constants in (3.11) and (3.12) such that
\[
\log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}\left(X_{\bar{N}}, U\right)\right)\right) \leq \log \frac{\mathrm{K}^{\beta / 2}(U)}{\mathrm{K}^{\beta}(U)} \leq C \beta \chi(\beta) \bar{N}+C|\partial U| \min \left(\beta^{\frac{1}{\mathrm{~d}-2}}, 1\right) .
\]

\section*{4. Comparison of Neumann and Dirichlet problems by screening}

The screening procedure first introduced in [SS1] using ideas of [ACO] consists in taking a configuration \(X_{n}\) in a set whose energy H or G is known and modifying it near the boundary of the set to produce some configurations \(Y_{\mathrm{n}}\) with a corrected number of points for which the energy F is controlled by \(\mathrm{H}\left(X_{n}\right)\) plus a small, well quantified, error. It has been improved over the years, and we here provide for the first time a result with optimal errors. An informal description of the method as well as the proof of the following main result, are postponed to Appendix C.

In the following result, two lengthscales \(\ell\) and \(\widetilde{\ell}\) will appear, \(\widetilde{\ell}\) represents the distance over which one needs to look for a good contour by a mean value argument, then \(\ell\) represents the distance needed to screen the configuration away from that good contour. The screening will only be possible if that distance is large enough compared to the boundary energy. In other words, only configurations with well controlled boundary energy are "screenable".

For any given configuration, the set \(\mathcal{O}\) (like "old") represents the interior set in which the configuration and the associated field are left unchanged, while in the complement denoted \(\mathcal{N}\) (like "new"), the configuration is discarded and replaced by an arbitrary configuration with the correct number of points. Because we are dealing with statistical mechanics, we need not only to construct one screened configuration, but a whole family of them in order to retrieve a sufficient volume of configurations. A new feature here is to sample the new points of the screened configuration according to a Coulomb Gibbs measure in the set \(\mathcal{N}\) (this done in Proposition 4.2).

By abuse of notation we will also write \(Q_{R+t}\) to denote the \(t\)-neighborhood of \(Q_{R}\) if \(t \geq 0\), and the set \(\left\{x \in Q_{R}, \operatorname{dist}\left(x, \partial Q_{R}\right) \geq|t|\right\}\) if \(t \leq 0\).

We have to perform two variants of the screening: an "outer screening" when \(\Omega=Q_{R}\) and an "inner screening" when \(\Omega=U \backslash Q_{R}\). Both are entirely parallel. The main result is the following
Proposition 4.1 (Screening). Assume \(U\) is either \(\mathbb{R}^{\mathrm{d}}\) or a finite disjoint union of hyperrectangles with parallel sides belonging to \(\mathcal{Q}_{R}\) for some \(R \geq \max \left(1, \beta^{-\frac{1}{\mathrm{~d}}}\right)\) all included in \(\Sigma\), or the complement of such a set. Assume \(\mu\) is a density satisfying \(0<m \leq \mu \leq \Lambda\) in \(\Omega=Q_{R} \cap U\) (outer case), resp. \(\Omega=U \backslash Q_{R}\) (inner case) where \(Q_{R}\) is a hyperrectangle of sidelengths in \([R, 2 R]\) with sides parallel to those of \(U\), and such that \(\mu(\Omega)=\mathrm{n}\), an integer. There exists
\(C>5\) depending only on \(\mathrm{d}, m\) and \(\Lambda\) such that the following holds. Let \(\ell\) and \(\widetilde{\ell}\) be such that \(R \geq \tilde{\ell} \geq \ell \geq C\) and in the inner case also assume \(Q_{R} \cap U \subseteq\{x \in U, \operatorname{dist}(x, \partial \Sigma \cap U) \geq \tilde{\ell}\}\).

Let \(X_{n}\) be a configuration of points in \(\Omega\) and let \(u\) solve
\[
\begin{cases}-\Delta u=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{n} \delta_{x_{i}}-\mu\right) & \text { in } \Omega \\ \frac{\partial u}{\partial \nu}=0 & \text { on } \partial U \cap \Omega .\end{cases}
\]
We denote if \(\Omega=Q_{R} \cap U\)
\[
S\left(X_{n}\right)=\int_{\left(Q_{R-\tilde{\ell}} \mid Q_{R-2 \tilde{\ell}}\right) \cap U}\left|\nabla u_{\widetilde{\mathfrak{r}}}\right|^{2} \quad S^{\prime}\left(X_{n}\right)=\sup _{x} \int_{\left(Q_{R-\tilde{\ell}} \backslash Q_{R-2 \tilde{\ell}}\right) \cap \square_{\tilde{\ell}}(x) \cap U}\left|\nabla u_{\widetilde{\mathfrak{r}}}\right|^{2},
\]
respectively if \(\Omega=U \backslash Q_{R}\),
\[
S\left(X_{n}\right)=\int_{\left(Q_{R+2 \tilde{\ell}} \mid Q_{R+\tilde{\ell}}\right) \cap U}\left|\nabla u_{\widetilde{\mathfrak{r}}}\right|^{2} \quad S^{\prime}\left(X_{n}\right)=\sup _{x} \int_{\left(\left(Q_{R+2 \tilde{\ell}} \mid Q_{R+\tilde{\ell}}\right) \cap \square_{\tilde{\ell}}(x)\right) \cap U}\left|\nabla u_{\widetilde{\mathfrak{r}}}\right|^{2},
\]
where \(\widetilde{\mathrm{r}}\) is defined as in (2.25).
Assume the screenability condition
\[
\ell^{\mathrm{d}+1}>C \min \left(S^{\prime}\left(X_{n}\right), \frac{S\left(X_{n}\right)}{\tilde{\ell}}\right) .
\]

There exists a \(T \in[\widetilde{\ell}, 2 \widetilde{\ell}]\), a set \(\mathcal{O}\) such that \(Q_{R-T-1} \cap U \subseteq \mathcal{O} \subseteq Q_{R-T+1} \cap U\) (resp. \(U \backslash Q_{R-T+1} \subseteq \mathcal{O} \subseteq U \backslash Q_{R-T-1}\) ), a subset \(I_{\partial} \subseteq\{1, \ldots, n\}\) and a positive measure \(\widetilde{\mu}\) in \(\mathcal{N}:=\) \(\Omega \backslash \mathcal{O}\) (all depending on \(X_{n}\) ) such that the following holds:
\begin{itemize}
\item[-] \(n_{\mathcal{O}}\) being the number of points of \(X_{n}\) such that \(B\left(x_{i}, \widetilde{\mathrm{r}}_{i}\right)\) intersects \(\mathcal{O}\), we have
\[
\begin{gathered}
\widetilde{\mu}(\mathcal{N})=\mathrm{n}-n_{\mathcal{O}}, \quad|\mu(\mathcal{N})-\widetilde{\mu}(\mathcal{N})| \leq C\left(R^{\mathrm{d}-1}+\frac{S\left(X_{n}\right)}{\widetilde{\ell}}\right) \\
\|\mu-\widetilde{\mu}\|_{L^{\infty}(\mathcal{N})} \leq \frac{m}{2}, \quad \int_{\mathcal{N}}(\widetilde{\mu}-\mu)^{2} \leq C \frac{S\left(X_{n}\right)}{\ell \widetilde{\ell}}
\end{gathered}
\]
\item[-] we have \(\# I_{\partial} \leq C \frac{S\left(X_{n}\right)}{\widehat{\ell}}\)
\item[-] for any configuration \(Z_{\mathrm{n}-n_{\mathcal{O}}}\) of \(\mathrm{n}-n_{\mathcal{O}}\) points in \(\mathcal{N}\), the configuration \(Y_{\mathrm{n}}\) in \(\Omega\) made by the union of the points \(x_{i}\) of \(X_{n}\) such that \(B\left(x_{i}, \widetilde{r}_{i}\right)\) intersects \(\mathcal{O}\) and the points \(z_{i}\) of \(Z_{\mathrm{n}-n_{\mathcal{O}}}\) satisfies
\[
\begin{aligned}
\mathrm{F}\left(Y_{\mathrm{n}}, \Omega\right) \leq & \mathrm{H}_{U}\left(X_{n}, \Omega\right) \\
& +C\left(\frac{\ell S\left(X_{n}\right)}{\widetilde{\ell}}+R^{\mathrm{d}-1} \widetilde{\ell}+\mathrm{F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)+|\mathrm{n}-n|+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)
\end{aligned}
\]
where the index set \(J=J\left(X_{n}\right)\) in the sum is given by
\[
J:=\left\{(i, j) \in I_{\partial} \times\left\{1, \ldots, \mathrm{n}-n_{\mathcal{O}}\right\}:\left|x_{i}-z_{j}\right| \leq \widetilde{r}_{i}\right\} .
\]
\end{itemize}

Once this result is established one may tune the parameters \(\ell, \widetilde{\ell}\) to obtain the best results. For instance, at the beginning we may only know that \(\int_{Q_{R}}\left|\nabla u_{\mathrm{r}}\right|^{2}\) is bounded by \(O\left(R^{\mathrm{d}}\right)\), we then bound \(S\left(X_{n}\right)\) and \(S^{\prime}\left(X_{n}\right)\) by \(O\left(R^{\mathrm{d}}\right)\), optimize the right-hand side of (4.7) and choose \(\ell \leq \tilde{\ell}\) satisfying the constraints and obtain
\[
\mathrm{F}\left(Y_{\mathrm{n}}, \Omega\right) \leq \mathrm{H}_{U}\left(X_{n}, \Omega\right)+C\left(R^{\mathrm{d}-\sigma}+|n-\mathrm{n}|\right),
\]
for some \(\sigma>0\), i.e. we get an error which is smaller than the order of the energy. The error \(|n-\mathrm{n}|\) can be controlled via the energy on a slightly larger domain, and shown to be negligible as well.

At the end of the bootstrap argument, we will know that the energy and points are well distributed down to say, scale \(C\). This means that we then know that (for good configurations) \(S^{\prime}\left(X_{n}\right)\) is controlled by \(\widetilde{\ell}^{\mathrm{d}}\) and \(S\left(X_{n}\right)\) by \(R^{\mathrm{d}-1} \widetilde{\ell}\). The condition (4.4) is then automatically satisfied and we can thus take \(\ell=C, \widetilde{\ell}=C\), and we may also control \(n-\mathrm{n}\) by \(O\left(R^{\mathrm{d}-1}\right)\) to obtain a bound
\[
\mathrm{F}\left(Y_{\mathrm{n}}, \Omega\right) \leq \mathrm{H}_{U}\left(X_{n}, \Omega\right)+C R^{\mathrm{d}-1}
\]
i.e. with an error only proportional to the surface, the best one can hope to achieve by this approach.

The above proposition is sufficient when studying energy minimizers, but when studying Gibbs measures, we actually need to show that given a set of configurations with well-controlled energy, we may screen them and sample new points in \(\mathcal{N}\) to obtain a set with large enough volume in which (4.7) holds. This is possible and yields comparison of partition functions (reduced to screenable configurations) as stated in the following.

Proposition 4.2. With the same assumptions and notation as in the previous proposition. Assume in addition that \(\widetilde{\ell} \geq \beta^{-\frac{1}{2}}\) if \(\mathrm{d}=2\). Let us define the set \(\mathcal{D}_{s, z}\) to be
\[
\mathcal{D}_{s, z}=\left\{X_{n} \in \Omega^{n}, S\left(X_{n}\right) \leq s \text { and } S^{\prime}\left(X_{n}\right) \leq z\right\}
\]
where \(S, S^{\prime}\) are as in (4.2), resp. (4.3). For any number \(s\) such that
\[
\ell^{\mathrm{d}+1}>C \min \left(\frac{s}{\tilde{\ell}}, z\right),
\]
and
\[
s<c \tilde{\ell}^{2} R^{\mathrm{d}-1}
\]
for some \(c>0\) small enough (depending only on \(\mathrm{d}, m, \Lambda\) ), there exists \(\alpha, \alpha^{\prime}\) satisfying
\[
\left|\frac{\alpha^{\prime}}{\alpha}-1\right| \leq C\left(\frac{1}{\tilde{\ell}}+\frac{s}{\widetilde{\ell}^{2} R^{\mathrm{d}-1}}\right), \quad \frac{1}{C} \widetilde{\ell} R^{\mathrm{d}-1} \leq \alpha \leq C \tilde{\ell} R^{\mathrm{d}-1}
\]
such that letting
\[
\varepsilon_{e}:=C\left(\frac{s \ell}{\tilde{\ell}}+R^{\mathrm{d}-1} \tilde{\ell} \chi(\beta)+|n-\mathrm{n}|\right)
\]
and
\[
\varepsilon_{v}:=C \frac{s}{\ell \widetilde{\ell}}+\alpha-\alpha^{\prime}+(\mathrm{n}-n-\alpha) \log \frac{\alpha}{\alpha^{\prime}}-\left(\alpha+n-\mathrm{n}+\frac{1}{2}\right) \log \left(1+\frac{n-\mathrm{n}}{\alpha}\right)+\frac{1}{2} \log \frac{n}{\mathrm{n}}
\]
we have
\[
n^{-n} \int_{\mathcal{D}_{s, z}} \exp \left(-\beta \mathbf{H}_{U}\left(X_{n}, \Omega\right)\right) d \mu^{\otimes n}\left(X_{n}\right) \leq C \mathrm{~K}(\Omega) \exp \left(\beta \varepsilon_{e}+\varepsilon_{v}\right) .
\]

Here the quantity \(\varepsilon_{e}\) corresponds to the energy error while \(\varepsilon_{v}\) corresponds to the volume error. We want the volume errors to be bounded by \(O(\beta)\) times the volume, which is more difficult to obtain when \(\beta\) is small.

Proof. For each \(X_{n} \in \mathcal{D}_{s, z}\) with \(s, z\) satisfying (4.10), the screening construction of Proposition 4.1 can be applied, providing a number \(n_{\mathcal{O}}\left(X_{n}\right)\) and a set \(\mathcal{O}\left(X_{n}\right)\) (we emphasize here for a moment their dependence on \(X_{n}\) ). When screening we delete \(n-n_{\mathcal{O}}\) points in the configuration, those that fell outside of \(\mathcal{O}\), there are \(\binom{n}{n_{\mathcal{O}}}\) ways of choosing the indices of the points that get deleted. In terms of volume of configurations, this loses at most \(\mu(\mathcal{N})^{n-n_{\mathcal{O}}}\) volume. In addition we glue each \(\left.X_{n}\right|_{\mathcal{O}}\) with \(\mathrm{n}-n_{\mathcal{O}}\) points of \(Z_{\mathrm{n}-n_{\mathcal{O}}}=\left(z_{1}, \ldots, z_{\mathrm{n}-n_{\mathcal{O}}}\right)\), there are \(\binom{\mathrm{n}}{n_{\mathcal{O}}}\) ways of choosing the indices for the gluing, resulting in configurations \(Y_{\mathrm{n}}\) in \(\Omega^{n}\) satisfying (4.7). We integrate the choices of ( \(z_{1}, \ldots, z_{\mathrm{n}-n_{\mathcal{O}}}\) ) with respect to the measure \(\mu\) restricted to \(\mathcal{N}\). We deduce that
\[
\begin{aligned}
& \int_{\Omega^{\mathrm{n}}} \exp \left(-\beta \mathrm{F}\left(Y_{\mathrm{n}}, \Omega\right)\right) d \mu^{\otimes \mathrm{n}}\left(Y_{\mathrm{n}}\right) \\
& \quad \geq \int_{\mathcal{D}_{s, z}} \int_{\mathcal{N}\left(X_{n}\right)^{\mathrm{n}-n_{\mathcal{O}}}} \exp \left[-\beta \mathrm{H}_{U}\left(X_{n}, \Omega\right)-C \beta\left(\frac{s \ell}{\widetilde{\ell}}+R^{\mathrm{d}-1} \widetilde{\ell}+\mathrm{F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}\left(X_{n}\right), \mathcal{N}\left(X_{n}\right)\right)\right.\right. \\
& \left.\left.\quad+|\mathrm{n}-n|+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)\right] \\
& \quad \times\left.\frac{\left(\mathrm{n}_{\mathcal{O}}\right)}{\binom{n}{n_{\mathcal{O}}}} \frac{1}{\mu(\mathcal{N})^{n-n_{\mathcal{O}}}} d \mu\right|_{\mathcal{N}} ^{\otimes\left(\mathrm{n}-n_{\mathcal{O}}\right)}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}\right) d \mu^{\otimes n}\left(X_{n}\right) .
\end{aligned}
\]
Below we will show that, for each \(X_{n} \in \mathcal{D}_{s, z}\), we have
\[
\begin{aligned}
\int_{\mathcal{N}^{\mathrm{n}-n_{\mathcal{O}}}} \exp \left(-C \beta\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)\right.\right. & \left.\left.+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)\right)\left.d \mu\right|_{\mathcal{N}} ^{\otimes\left(\mathrm{n}-n_{\mathcal{O}}\right)}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}\right) \\
& \geq\left(\mathrm{n}-n_{\mathcal{O}}\right)^{\mathrm{n}-n_{\mathcal{O}}} \exp \left(\int_{\mathcal{N}} \widetilde{\mu} \log \frac{\mu}{\widetilde{\mu}}-C \beta \chi(\beta) R^{\mathrm{d}-1} \widetilde{\ell}\right) .
\end{aligned}
\]
Before giving the proof of (4.17), we use it to obtain the proposition. Thanks to (4.6), (4.11) and (4.5) we have \(\left|\frac{\mu}{\mu}-1\right|<\frac{1}{2}\) if \(c\) is chosen small enough and thus by Taylor expansion
\[
\int_{\mathcal{N}} \widetilde{\mu} \log \frac{\mu}{\widetilde{\mu}}=\int_{\mathcal{N}} \mu-\widetilde{\mu}+O\left(\int_{\mathcal{N}} \frac{|\mu-\widetilde{\mu}|^{2}}{\widetilde{\mu}}\right)=\mu(\mathcal{N})-\widetilde{\mu}(\mathcal{N})+O\left(\frac{s}{\ell \widetilde{\ell}}\right) .
\]
By Stirling's formula,
\[
\begin{aligned}
& \log \left(\frac{\mathrm{n}!\left(n-n_{\mathcal{O}}\right)!}{n!\left(\mathrm{n}-n_{\mathcal{O}}\right)!} \frac{\left(\mathrm{n}-n_{\mathcal{O}}\right)^{\mathrm{n}-n_{\mathcal{O}}}}{\mu(\mathcal{N})^{n-n_{\mathcal{O}}}}\right) \\
& \quad \geq \mathrm{n} \log \mathrm{n}-n \log n+\left(n-n_{\mathcal{O}}\right) \log \frac{n-n_{\mathcal{O}}}{\mu(\mathcal{N})}+\frac{1}{2} \log \frac{\mathrm{n}\left(n-n_{\mathcal{O}}\right)}{n\left(\mathrm{n}-n_{\mathcal{O}}\right)}-C .
\end{aligned}
\]

Combining (4.17)-(4.19) and inserting into (4.16), we obtain, for a constant \(C\) depending only on \(\mathrm{d}, m\) and \(\Lambda\),
\[
\begin{aligned}
& \int_{\Omega^{\mathrm{n}}} \exp \left(-\beta \mathrm{F}\left(Y_{\mathrm{n}}, \Omega\right)\right) d \mu^{\otimes \mathrm{n}}\left(Y_{\mathrm{n}}\right) \\
& \quad \geq \exp \left(-C \beta\left(\frac{s \ell}{\tilde{\ell}}+R^{\mathrm{d}-1} \tilde{\ell} \chi(\beta)+|\mathrm{n}-n|\right)-C \frac{s}{\tilde{\ell} \tilde{\ell}}\right) \\
& \quad \quad \times \int_{\mathcal{D}_{s, z}}\left[\exp \left(-\beta \mathrm{H}_{U}\left(X_{n}, \Omega\right)+\mathrm{n} \log \mathrm{n}-n \log n+\mu(\mathcal{N})-\widetilde{\mu}(\mathcal{N})\right)\right. \\
& \left.\quad \quad \times \exp \left(\left(n-n_{\mathcal{O}}\right) \log \frac{n-n_{\mathcal{O}}}{\mu(\mathcal{N})}+\frac{1}{2} \log \frac{\mathrm{n}\left(n-n_{\mathcal{O}}\right)}{n\left(\mathrm{n}-n_{\mathcal{O}}\right)}-C\right)\right] d \mu^{\otimes n}\left(X_{n}\right)
\end{aligned}
\]
We may next use a mean-value argument to obtain, for some configuration \(X_{n}^{0} \in \Omega^{n}\),
\[
\begin{aligned}
& \int_{\Omega^{\mathrm{n}}} \exp \left(-\beta \mathrm{F}\left(Y_{\mathrm{n}}, \Omega\right)\right) d \mu^{\otimes \mathrm{n}}\left(Y_{\mathrm{n}}\right) \\
& \quad \geq \exp \left[\mathrm{n} \log \mathrm{n}-n \log n+\mu\left(\mathcal{N}\left(X_{n}^{0}\right)\right)-\widetilde{\mu}\left(\mathcal{N}\left(X_{n}^{0}\right)\right)+\left(n-n_{\mathcal{O}}\left(X_{n}^{0}\right)\right) \log \frac{n-n_{\mathcal{O}}\left(X_{n}^{0}\right)}{\mu\left(\mathcal{N}\left(X_{n}^{0}\right)\right)}\right. \\
& \left.\quad \quad+\frac{1}{2} \log \frac{\mathrm{n}\left(n-n_{\mathcal{O}}\left(X_{n}^{0}\right)\right)}{n\left(\mathrm{n}-n_{\mathcal{O}}\left(X_{n}^{0}\right)\right)}-C-C \beta\left(\frac{s \ell}{\tilde{\ell}}+R^{\mathrm{d}-1} \widetilde{\ell} \chi(\beta)+|\mathrm{n}-n|\right)-\frac{C s}{\ell \widetilde{\ell}}\right] \\
& \quad \quad \times \int_{\mathcal{D}_{s, z}} \exp \left(-\beta \mathbf{H}_{U}\left(X_{n}, \Omega\right)\right) d \mu^{\otimes n}\left(X_{n}\right)
\end{aligned}
\]
Letting then \(\alpha=\widetilde{\mu}\left(\mathcal{N}\left(X_{n}^{0}\right)\right)\) and \(\alpha^{\prime}=\mu\left(\mathcal{N}\left(X_{n}^{0}\right)\right)\), we have in view of (4.5) that (4.12) holds and we may rewrite the second exponential term as
\[
\exp \left(\mathrm{n} \log \mathrm{n}-n \log n+\alpha^{\prime}-\alpha+(n-\mathrm{n}+\alpha) \log \frac{n-\mathrm{n}+\alpha}{\alpha^{\prime}}+\frac{1}{2} \log \frac{\mathrm{n}(n-\mathrm{n}+\alpha)}{n \alpha}\right) .
\]
Rearranging terms we obtain the proposition.
It remains to prove (4.17). Applying Jensen's inequality, we find
\[
\begin{array}{r}
\left.\int_{\mathcal{N}^{\mathrm{n}-n_{\mathcal{O}}}} \exp \left(-C \beta\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)\right) d \mu\right|_{\mathcal{N}} ^{\otimes\left(\mathrm{n}-n_{\mathcal{O}}\right)}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}\right) \\
=\int_{\mathcal{N}^{\mathrm{n}-n_{\mathcal{O}}}} \exp \left[-C \beta\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)+\sum_{i=1}^{\mathrm{n}-n_{\mathcal{O}}} \log \frac{\mu}{\widetilde{\mu}}\left(z_{i}\right)\right] d \widetilde{\mu}^{\otimes\left(\mathrm{n}-n_{\mathcal{O}}\right)}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}\right) \\
\geq \widetilde{\mu}(\mathcal{N})^{\mathrm{n}-n_{\mathcal{O}}} \exp \left[\widetilde { \mu } ( \mathcal { N } ) ^ { n _ { \mathcal { O } } - \mathrm { n } } \int _ { \mathcal { N } ^ { \mathrm { n } - n _ { \mathcal { O } } } } \left(-C \beta\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)\right.\right. \\
\left.\left.+\sum_{i=1}^{\mathrm{n}-n_{\mathcal{O}}} \log \frac{\mu}{\widetilde{\mu}}\left(z_{i}\right)\right) d \widetilde{\mu}^{\otimes\left(\mathrm{n}-n_{\mathcal{O}}\right)}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}\right)\right]
\end{array}
\]
where we recall that \(\widetilde{\mu}(\mathcal{N})=\mathrm{n}-n_{\mathcal{O}}\). We then use the same proof as that of Proposition 3.8. The term \(\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\) adds a contribution
\[
-C \beta\left(\mathrm{n}-n_{\mathcal{O}}\right)^{\mathrm{n}-n_{\mathcal{O}}} \sum_{i \in I_{\partial}} \int_{\left|z-x_{i}\right| \leq \widehat{r}_{i}} \mathrm{~g}\left(x_{i}-z\right) d \widetilde{\mu}(z) \geq-C \beta\left(\mathrm{n}-n_{\mathcal{O}}\right)^{\mathrm{n}-n_{\mathcal{O}}} \# I_{\partial}
\]
and, by \(\# I_{\partial} \leq C s / \tilde{\ell}\) and (4.11), we conclude that
\[
\begin{aligned}
& \left.\int_{\mathcal{N}^{\mathrm{n}-n_{\mathcal{O}}}} \exp \left(-C \beta\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)\right) d \mu\right|_{\mathcal{N}} ^{\otimes\left(\mathrm{n}-n_{\mathcal{O}}\right)}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}\right) \\
& \quad \geq\left(\mathrm{n}-n_{\mathcal{O}}\right)^{\mathrm{n}-n_{\mathcal{O}}} \exp \left(\int_{\mathcal{N}} \widetilde{\mu} \log \frac{\mu}{\widetilde{\mu}}-C \beta R^{\mathrm{d}-1} \widetilde{\ell}\left(1+(\log R) \mathbf{1}_{\mathrm{d}=2}\right)\right)
\end{aligned}
\]
In the case \(\mathrm{d}=2\), in view of the fact that \(\tilde{\ell} \geq \beta^{-\frac{1}{2}}\), we see from its construction (in Appendix C) that \(\mathcal{N}\) can be partitioned into disjoint nondegenerate cells of size \(\max \left(1, \beta^{-\frac{1}{2}}\right)\) in which \(\widetilde{\mu}\) integrates to an integer. Using superadditivity as in the proof of Proposition 3.8, we conclude that (4.17) holds. \(\square\)

Corollary 4.3. With the same assumptions and notation as in the previous proposition, there exists \(C>0\) depending only on \(\mathrm{d}, m, \Lambda\) such that the following holds. Let
\[
\mathcal{B}_{n}=\left\{X_{n} \in \Omega^{n}, \sup _{x} \int_{\left\{(\partial \Omega)_{-2 \tilde{\ell}} \cap \square_{L}(x)\right.}\left|\nabla u_{\widetilde{\mathbf{r}}}\right|^{2} \leq \chi(\beta) M L^{\mathrm{d}}\right\}
\]
where \((\partial \Omega)_{-2 \widetilde{\ell}}\) denotes \(Q_{R-\tilde{\ell}} \backslash Q_{R-2 \tilde{\ell}} \cap U\) if \(\Omega=Q_{R} \cap U\) and \(Q_{R+2 \tilde{\ell}} \backslash Q_{R+\tilde{\ell}} \cap U\) if \(\Omega=U \backslash Q_{R}\). If
\[
R>L>C M \max \left(1, \beta^{-\frac{1}{2}} \mathbf{1}_{\mathrm{d}=2}\right),
\]
and \(\operatorname{dist}\left(Q_{R}, \partial \Sigma \cap U\right) \geq L\), we have
\[
\begin{aligned}
& n^{-n} \int_{\mathcal{B}_{n}} \exp \left(-\beta \mathrm{H}_{U}\left(X_{n}, \Omega\right)\right) d \mu^{\otimes n}\left(X_{n}\right) \\
& \quad \leq C \mathrm{~K}(\Omega) \exp \left(\beta\left(C R^{\mathrm{d}-1} L \chi(\beta) M+|n-\mathrm{n}|\right)+\frac{C M \chi(\beta) R^{\mathrm{d}-1}}{L}\right. \\
& \left.\quad+\alpha-\alpha^{\prime}+(\mathrm{n}-n-\alpha) \log \frac{\alpha}{\alpha^{\prime}}-\left(\alpha+n-\mathrm{n}+\frac{1}{2}\right) \log \left(1+\frac{n-\mathrm{n}}{\alpha}\right)+\frac{1}{2} \log \frac{n}{\mathrm{n}}\right),
\end{aligned}
\]
with \(\alpha, \alpha^{\prime}\) satisfying
\[
\left|\frac{\alpha^{\prime}}{\alpha}-1\right| \leq C \frac{\chi(\beta)}{L}, \quad \frac{1}{C} L R^{\mathrm{d}-1} \leq \alpha \leq C L R^{\mathrm{d}-1} .
\]
Proof. If \(X_{n}\) in \(\mathcal{B}_{n}\) then
\[
S\left(X_{n}\right) \leq \frac{R^{\mathrm{d}-1}}{L^{\mathrm{d}-1}} M \chi(\beta) L^{\mathrm{d}}, \quad S^{\prime}\left(X_{n}\right) \leq M \chi(\beta) L^{\mathrm{d}} .
\]
using the definition (4.2) or (4.3). We check that setting \(\ell=\widetilde{\ell}=L\) and \(s=M \frac{R^{\mathrm{d}-1}}{L^{\mathrm{d}-1}} \chi(\beta) L^{\mathrm{d}}\) and \(z=M \chi(\beta) L^{\mathrm{d}}\) we have that if (4.20) holds, then up to making the constant larger in (4.20), (4.10) and (4.11) hold and the result follows by applying the result of Proposition 4.2. \(\square\)

Remark 4.4. When summing the contributions over \(\Omega\) where \(n\) points fall and \(U \backslash \Omega\) where \(N-n\) points fall, the errors of (4.14) compensate and add up to a well bounded error. More precisely, if \(\alpha, \alpha^{\prime}\), respectively \(\gamma, \gamma^{\prime}\) satisfy (4.12) then for every \(n\) we have
\[
\begin{array}{r}
\alpha-\alpha^{\prime}+(\mathrm{n}-n-\alpha) \log \frac{\alpha}{\alpha^{\prime}}-\left(\alpha+n-\mathrm{n}+\frac{1}{2}\right) \log \left(1+\frac{n-\mathrm{n}}{\alpha}\right)+\frac{1}{2} \log \frac{n}{\mathrm{n}} \\
+\gamma^{\prime}-\gamma+(n-\mathrm{n}-\gamma) \log \frac{\gamma}{\gamma^{\prime}}-\left(\gamma+\mathrm{n}-n+\frac{1}{2}\right) \log \left(1+\frac{\mathrm{n}-n}{\gamma}\right)+\frac{1}{2} \log \frac{N-n}{N-\mathrm{n}} \\
\leq C\left(\frac{R^{\mathrm{d}-1}}{\widetilde{\ell}}+\frac{s^{2}}{\widetilde{\ell}^{3} R^{\mathrm{d}-1}}\right)
\end{array}
\]
Proof. First we notice that since the expressions arising here originate in Stirling's formula, they can be restricted to the case of \(\alpha+n-\mathrm{n} \geq 1, \gamma+\mathrm{n}-n \geq 1, n \geq 1\) and \(N-n \geq 1\) (all the quantities involved are integers).

We then study the expression in the left-hand side of (4.22) as a function of the real variable \(n\) (with the above constraints). Differentiating in \(n\), we find that it achieves its maximum when
\[
\begin{aligned}
\log \frac{\gamma \alpha^{\prime}}{\gamma^{\prime} \alpha}-\log \left(1+\frac{n-\mathrm{n}}{\alpha}\right)+\frac{1}{2(\alpha+n-\mathrm{n})}+\log \left(1+\frac{\mathrm{n}-n}{\gamma}\right) & -\frac{1}{2(\gamma+\mathrm{n}-n)} \\
& +\frac{1}{2 n}-\frac{1}{2(N-n)}=0 .
\end{aligned}
\]
Using \(\alpha+n-\mathrm{n} \geq 1, \gamma+\mathrm{n}-n \geq 1, n \geq 1, N-n \geq 1\) and (4.12) we deduce that
\[
\left|\log \left(1+\frac{\mathrm{n}-n}{\gamma}\right)-\log \left(1+\frac{n-\mathrm{n}}{\alpha}\right)\right| \leq C
\]
and thus
\[
\frac{1+\frac{\mathrm{n}-n}{\gamma}}{1+\frac{n-\mathrm{n}}{\alpha}} \text { is bounded above and below }
\]
and it follows easily in view of (4.12) that \(|n-\mathrm{n}| \leq C \tilde{\ell} R^{\mathrm{d}-1}\). To find the maximum of (4.22) it thus suffices to maximize it for such \(n\) 's. But for such \(n\) 's we may check that \(\frac{1}{2} \log \left(1+\frac{n-\mathrm{n}}{\alpha}\right)\), \(\frac{1}{2} \log \left(1+\frac{\mathrm{n}-n}{\gamma}\right), \log \frac{n}{\mathrm{n}}\) and \(\log \frac{N-n}{N-\mathrm{n}}\) are all bounded by a constant depending only on \(\mathrm{d}, m, \Lambda\), hence it suffices to obtain a bound for
\[
\begin{aligned}
\alpha-\alpha^{\prime}+(\mathrm{n}-n-\alpha) \log & \frac{\alpha}{\alpha^{\prime}}-(\alpha+n-\mathrm{n}) \log \left(1+\frac{n-\mathrm{n}}{\alpha}\right) \\
& +\gamma^{\prime}-\gamma+(n-\mathrm{n}-\gamma) \log \frac{\gamma}{\gamma^{\prime}}-(\gamma+\mathrm{n}-n) \log \left(1+\frac{\mathrm{n}-n}{\gamma}\right)
\end{aligned}
\]
Differentiating in \(n\), we find that this expression is maximal exactly for
\[
1+\frac{\mathrm{n}-n}{\gamma}=\frac{\gamma^{\prime} \alpha}{\gamma \alpha^{\prime}}\left(1+\frac{n-\mathrm{n}}{\alpha}\right) \Leftrightarrow n=\mathrm{n}+\frac{\frac{\gamma}{\gamma^{\prime}}-\frac{\alpha}{\alpha^{\prime}}}{\frac{1}{\gamma^{\prime}}+\frac{1}{\alpha^{\prime}}}
\]

Inserting this into (4.23) we find that the expression is then equal to
\[
\begin{aligned}
\alpha-\alpha^{\prime}-\alpha \log \frac{\alpha}{\alpha^{\prime}}-\alpha \log \left(1+\frac{n-\mathrm{n}}{\alpha}\right)-\gamma \log \left(1+\frac{\mathrm{n}-n}{\gamma}\right)+(\mathrm{n} & -n) \log \frac{\gamma^{\prime}}{\gamma} \\
& =O\left(\frac{R^{\mathrm{d}-1}}{\widetilde{\ell}}+\frac{s^{2}}{\widetilde{\ell}^{3} R^{\mathrm{d}-1}}\right)
\end{aligned}
\]
where we used a Taylor expansion and (4.12). \(\square\)

The next goal is to select \(s, \ell, \widetilde{\ell}\) to optimize the errors made in Proposition 4.2. This way we obtain the main result of this section, which shows that if one has good energy controls at some scale, one can deduce some control at slightly smaller scales.

In all the rest of the paper, we will denote the event that \(X_{\bar{N}}\) has \(n\) points in \(\Omega\) by
\[
\mathcal{A}_{n}:=\left\{X_{\bar{N}} \in U^{\bar{N}}, \#\left(\left\{X_{\bar{N}}\right\} \cap \Omega\right)=n\right\} .
\]

Proposition 4.5. Assume \(U\) is either \(\mathbb{R}^{\mathrm{d}}\) or a finite disjoint union of disjoint hyperrectangles all included in \(\Sigma\) with parallel sides belonging to \(\mathcal{Q}_{\rho}\) for some \(\rho \geq \max \left(1, \beta^{-\frac{1}{2}}\right)\), or the complement of such a set. Let \(\mu\) be a density such that \(0<m \leq \mu \leq \Lambda\) in the set \(\Sigma\) and \(\mu(U)=\bar{N}\) is an integer. Let \(C_{0}=\frac{2 C}{4 c_{\mathrm{d}}}\) for the constant \(C\) of (B.8).

There exists a constant \(C>0\) depending only on \(\mathrm{d}, m\) and \(\Lambda\) such that the following holds. Assume that \(Q_{R}\) is a hyperrectangle of sidelengths in \([R, 2 R]\) with sides parallel to those of \(U\), that \(\mu\left(Q_{R} \cap U\right)=\mathrm{n}\) and \(Q_{R} \cap U \subseteq \Sigma\). Assume that there exists a cube \(\square_{L}\) of size \(L\) such that
\[
\left|\log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\square_{L}}(\cdot, U)+C_{0} \#\left(\left\{X_{\bar{N}}\right\} \cap \square_{L}\right)\right)\right)\right)\right| \leq \mathcal{C} \beta \chi(\beta) L^{\mathrm{d}}
\]
with \(\mathcal{C}>1\), and such that \(\square_{L}\) contains \(Q_{R+\tilde{\ell}} \cap U\) with
\[
\begin{gathered}
L \geq R \geq \frac{1}{2} L, \\
R>C^{\prime} \max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)
\end{gathered}
\]
and
\[
\widetilde{\ell}=C^{\prime \prime} \max \left(\left(\frac{R}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}} R, R^{1-\frac{2}{\mathrm{~d}+2}}\right),
\]
for some \(C^{\prime}, C^{\prime \prime}\) large enough, both depending only on \(\mathrm{d}, m, \Lambda\) and \(\mathcal{C}\). Assume in addition that
\[
\operatorname{dist}\left(Q_{R} \cap U, \partial \Sigma \cap U\right) \geq \tilde{\ell} .
\]
Then there exists a sequence \(\gamma_{n}\) satisfying
\[
\sum_{n=0}^{\bar{N}} \gamma_{n} \leq \exp \left(-\mathcal{C} \beta \chi(\beta) R^{\mathrm{d}}\right) .
\]
such that we have
\[
\begin{aligned}
\mathbb{E}_{\mathbf{Q}(U)}\left(\operatorname { e x p } \left(\frac { \beta } { 2 } \mathrm { F } ^ { Q _ { R - 2 \widetilde { \ell } } } \left(X_{\bar{N}},\right.\right.\right. & \left.\left.U) \mathbf{1}_{\mathcal{A}_{n}}\right)\right) \\
& \leq \gamma_{n}+\frac{\mathrm{K}^{\frac{\beta}{2}}\left(Q_{R}\right)}{\mathrm{K}^{\beta}\left(Q_{R}\right)} \exp \left(\beta\left(\frac{\mathcal{C}}{4} \chi(\beta) R^{\mathrm{d}}+|n-\mathrm{n}|+\frac{C_{0}}{2} n\right)\right) .
\end{aligned}
\]

Once one has obtained local laws down to the minimal scale \(\rho_{\beta}\), Corollary 4.3 will allow to improve the error term and bound it by \(R^{\mathrm{d}-1}\).

Proof. Step 1: the case of excess energy. Recalling the definition of \(\mathcal{A}_{n}\) in (4.24), and letting \(S\) be as in (4.2) and \(M>0\) be a constant to be determined below, we define
\[
\mathcal{B}_{n}:=\left\{X_{\bar{N}} \in \mathcal{A}_{n}, S\left(\left.X_{\bar{N}}\right|_{\Omega^{c}}\right) \leq M \mathcal{C} \chi(\beta) L^{\mathrm{d}}, S\left(\left.X_{\bar{N}}\right|_{\Omega}\right) \leq M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\right\} .
\]
We also define
\[
\begin{aligned}
& \mathcal{B}_{n}^{+}:=\left\{X_{\bar{N}-n} \in(U \backslash \Omega)^{\bar{N}-n}, S\left(X_{\bar{N}-n}\right) \leq M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\right\}, \\
& \mathcal{B}_{n}^{-}:=\left\{X_{n} \in \Omega^{n}, S\left(X_{n}\right) \leq M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\right\} .
\end{aligned}
\]
It is clear that if \(X_{\bar{N}} \in \mathcal{B}_{n}\) then \(\left.X_{\bar{N}}\right|_{\Omega^{c}} \in \mathcal{B}_{n}^{+}\)and \(\left.X_{\bar{N}}\right|_{\Omega} \in \mathcal{B}_{n}^{-}\). Also, if \(X_{\bar{N}} \in \mathcal{B}_{n}^{c}\) then, in view of (B.8) and the definition of \(S\), we have
\[
\mathrm{F}^{\square_{L} \backslash \stackrel{\circ}{\Omega}}\left(X_{\bar{N}}, U\right)+C_{0} \#\left(\left\{X_{\bar{N}}\right\} \cap \square_{L}\right) \geq \frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{C}
\]
hence
\[
\begin{aligned}
& \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\square_{L}}(\cdot, U)+C_{0} \#\left(\left\{X_{\bar{N}}\right\} \cap \square_{L}\right)\right) \mathbf{1}_{\mathcal{B}_{n}^{c}}\right)\right) \\
& \quad \geq \exp \left(\frac{\beta}{2} \frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{C}\right) \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{\AA}(\cdot, U)\right) \mathbf{1}_{\mathcal{B}_{n}^{c}}\right) .
\end{aligned}
\]
It follows that
\[
\mathbb{E}_{\mathbf{Q}(U)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{̊}(\cdot, U)\right) \mathbf{1}_{\mathcal{B}_{n}^{c}}\right) \leq \gamma_{n},
\]
with \(\sum_{n=0}^{N} \gamma_{n} \leq \exp \left(-\mathcal{C} \beta \chi(\beta) R^{\mathrm{d}}\right)\) in view of (4.25), provided \(M\) is chosen large enough, depending only on \(\mathrm{d}, m, \Lambda\). We henceforth fix \(M\).
Step 2: the case of good energy bounds.
We now wish to estimate the same quantity in the event \(\mathcal{B}_{n}\). We wish to choose \(\tilde{\ell}=\widetilde{\eta} R\) with \(\widetilde{\eta}<\frac{1}{4}\) to be determined later, and \(\ell=\eta \widetilde{\ell}\) with \(0 \leq \eta \leq 1\), satisfying
\[
\ell^{\mathrm{d}+1} \geq \frac{C M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{\widetilde{\ell}}
\]
with \(C\) as in (4.10). This way, choosing \(s=M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\), the screenability condition (4.10) will be verified. To apply Proposition 4.2, we also need
\[
\max \left(\beta^{-\frac{1}{2}} \mathbf{1}_{\mathrm{d}=2}, 1\right) \leq \widetilde{\eta} R
\]
and
\[
C M \mathcal{C} \chi(\beta) L^{\mathrm{d}}<\widetilde{\ell}^{2} R^{\mathrm{d}-1} .
\]

Using (3.3), (3.2) and (B.8), we have
\[
\begin{aligned}
\frac{\beta}{2} \mathrm{~F}^{̊}\left(X_{\bar{N}}, U\right)-\beta \mathrm{F}\left(X_{\bar{N}}, U\right) & \leq \frac{\beta}{2} \mathrm{~F}^{̊}\left(X_{\bar{N}}, U\right)-\beta \mathrm{F}^{\Omega}\left(X_{\bar{N}}, U\right)-\beta \mathrm{F}^{U \backslash \Omega}\left(X_{\bar{N}}, U\right) \\
& \leq \frac{\beta}{2} \mathrm{~F}^{\circ}\left(X_{\bar{N}}, U\right)-\frac{\beta}{2} \mathrm{~F}^{\Omega}\left(X_{\bar{N}}, U\right)-\frac{\beta}{2} \mathrm{~F}^{\Omega}\left(X_{\bar{N}}, U\right)-\beta \mathrm{F}^{U \backslash \Omega}\left(X_{\bar{N}}, U\right) \\
& \leq-\frac{\beta}{2} \mathrm{~F}^{\Omega \backslash \Omega^{\prime}}\left(X_{\bar{N}}, U\right)-\frac{\beta}{2} \mathrm{~F}^{\Omega}\left(X_{\bar{N}}, U\right)-\beta \mathrm{F}^{U \backslash \Omega}\left(X_{\bar{N}}, U\right) \\
& \leq-\frac{\beta}{2} \mathrm{~F}^{\Omega}\left(X_{\bar{N}}, U\right)-\beta \mathrm{F}^{U \backslash \Omega}\left(X_{\bar{N}}, U\right)+\frac{\beta}{2} C_{0} n \\
& \leq-\frac{\beta}{2} \mathrm{H}_{U}\left(\left.X_{\bar{N}}\right|_{\Omega}, \Omega\right)-\beta \mathrm{H}_{U}\left(\left.X_{\bar{N}}\right|_{U \backslash \Omega}, U \backslash \Omega\right)+\frac{\beta}{2} C_{0} n
\end{aligned}
\]
Thus,
\[
\begin{aligned}
& \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{\AA}(\cdot, U)\right) 1_{\mathcal{B}_{n}}\right) \\
& =\frac{1}{\bar{N}^{\bar{N}} \mathrm{~K}(U)} \int_{\mathcal{B}_{n}} \exp \left(\frac{\beta}{2} \mathrm{~F}^{\AA}\left(X_{\bar{N}}, U\right)-\beta \mathrm{F}\left(X_{\bar{N}}, U\right)\right) d \mu^{\otimes \bar{N}} \\
& \leq \frac{1}{\bar{N}^{\bar{N}} \mathrm{~K}(U)} \frac{\overline{N!}}{n!(\bar{N}-n)!} \int_{\Omega^{n} \cap \mathcal{B}_{n}^{-}} \exp \left(-\frac{\beta}{2} \mathrm{H}_{U}(\cdot, \Omega)+\frac{\beta}{2} C_{0} n\right) d \mu^{\otimes n} \\
& \quad \times \int_{(U \backslash \Omega)^{\bar{N}-n} \cap \mathcal{B}_{n}^{+}} \exp \left(-\beta \mathrm{H}_{U}(\cdot, U \backslash \Omega)\right) d \mu^{\otimes(\bar{N}-n)}
\end{aligned}
\]
Inserting (4.15) applied in \(\Omega\) (with \(\beta / 2\) instead of \(\beta\) ) and in \(U \backslash \Omega\) and using Remark 4.4, we deduce that
\[
\begin{aligned}
& \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{̊}(\cdot, U)\right) \mathbf{1}_{\mathcal{B}_{n}}\right) \\
& \quad \leq \frac{1}{\bar{N}^{\bar{N}} \mathrm{~K}(U)} \frac{\overline{N!}}{n!(\bar{N}-n)!} C n^{n}(\bar{N}-n)^{\bar{N}-n} \mathrm{~K}^{\frac{\beta}{2}}(\Omega) \mathrm{K}^{\beta}(U \backslash \Omega) \exp \left(\beta \varepsilon_{e}+\varepsilon_{v}+\frac{\beta}{2} C_{0} n\right)
\end{aligned}
\]
with
\[
\varepsilon_{e}:=C\left(\ell \frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{\tilde{\ell}}+R^{\mathrm{d}-1} \tilde{\ell} \chi(\beta)+|n-\mathrm{n}|\right)
\]
and
\[
\varepsilon_{v}:=C\left(\frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{\tilde{\ell} \tilde{\ell}}+\frac{R^{\mathrm{d}-1}}{\tilde{\ell}}+\frac{\left(M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\right)^{2}}{\widetilde{\ell}^{3} R^{\mathrm{d}-1}}\right),
\]
where we used the choice \(s:=M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\). We may also bound from below \(\mathrm{K}(U)\) using (3.8) applied with \(\Omega\) and \(U \backslash \Omega\), which yields
\[
\frac{\bar{N}!\mathrm{n}^{\mathrm{n}}(\bar{N}-\mathrm{n})^{N-\mathrm{n}}}{\bar{N}^{\bar{N}} \mathrm{~K}(U) \mathrm{n}!(\bar{N}-\mathrm{n})!} \mathrm{K}^{\frac{\beta}{2}}(\Omega) \mathrm{K}^{\beta}(U \backslash \Omega) \leq \frac{\mathrm{K}^{\frac{\beta}{2}}(\Omega)}{\mathrm{K}^{\beta}(\Omega)} .
\]

Inserting into the above, we obtain that
\[
\begin{aligned}
& \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{̊}(\cdot, U)\right) \mathbf{1}_{\mathcal{B}_{n}}\right) \\
& \quad \leq C \frac{\mathrm{n}!(\bar{N}-\mathrm{n})!n^{n}(\bar{N}-n)^{\bar{N}-n}}{n!(\bar{N}-n)!\mathrm{n}^{\mathrm{n}}(\bar{N}-\mathrm{n})^{\bar{N}-\mathrm{n}}} \frac{\mathrm{~K}^{\frac{\beta}{2}}(\Omega)}{\mathrm{K}^{\beta}(\Omega)} \exp \left(\beta \varepsilon_{e}+\varepsilon_{v}+\frac{\beta}{2} C_{0} n\right)
\end{aligned}
\]
By Stirling's formula, for every \(n \leq \bar{N}\), we have
\[
\frac{\mathrm{n}!(\bar{N}-\mathrm{n})!n^{n}(\bar{N}-n)^{\bar{N}-n}}{n!(\bar{N}-n)!\mathrm{n}^{\mathrm{n}}(\bar{N}-\mathrm{n})^{N-\mathrm{n}}} \sim \sqrt{\frac{\mathrm{n}(\bar{N}-\mathrm{n})}{n(\bar{N}-n)}} \leq C .
\]
We may therefore absorb the log of this quantity into \(\varepsilon_{v}\), and conclude that
\[
\mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{̊}(\cdot, U)\right) 1_{\mathcal{B}_{n}}\right) \leq C \frac{\mathrm{~K}^{\frac{\beta}{2}}(\Omega)}{\mathrm{K}^{\beta}(\Omega)} \exp \left(\beta \varepsilon_{e}+\varepsilon_{v}+\frac{\beta}{2} C_{0} n\right) .
\]

We now search for the smallest \(\tilde{\ell}\) such that the terms of \(\beta \varepsilon_{e}+\varepsilon_{v}\) (except those involving \(n\) and n) are \(\leq \beta \chi(\beta) \frac{\mathcal{C}}{4} R^{\mathrm{d}}\) that is
\[
\left\{\begin{array}{l}
C \frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}} \ell}{\widetilde{\ell}} \leq \frac{\mathcal{C}}{4} \chi(\beta) R^{\mathrm{d}} \\
C R^{\mathrm{d}-1} \widetilde{\ell} \chi(\beta) \leq \frac{\mathcal{C}}{4} \chi(\beta) R^{\mathrm{d}} \\
C \frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{\ell \widetilde{\ell}} \leq \frac{\mathcal{C}}{4} \beta \chi(\beta) R^{\mathrm{d}} \\
C \frac{R^{\mathrm{d}-1}}{\widetilde{\ell}} \leq \frac{\mathcal{C}}{4} \beta \chi(\beta) R^{\mathrm{d}} \\
C \frac{\left(M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\right)^{2}}{\widetilde{\ell}^{3} R^{\mathrm{d}-1}} \leq \frac{\mathcal{C}}{4} \beta \chi(\beta) R^{\mathrm{d}}
\end{array}\right.
\]
and also (4.32), (4.33), (4.34) are satisfied. With our choice \(R \leq L \leq 2 R\) and \(\ell=\eta \widetilde{\ell}, \widetilde{\ell}=\widetilde{\eta} R\), after direct computations we find that this reduces to the conditions:
\[
\left\{\begin{array}{l}
C \eta M \leq \frac{1}{4} \\
C \widetilde{\eta} \leq \frac{\mathcal{C}}{4} \\
\frac{C M}{\eta \widetilde{\eta}^{2}} \leq \frac{\beta}{4} R^{2}, \\
\frac{C}{\widetilde{\eta}} \leq \frac{\mathcal{C}}{4} \beta \chi(\beta) R^{2}, \\
C M^{2} \mathcal{C} \chi(\beta) \leq \frac{\beta}{4} R^{2} \widetilde{\eta}^{3}, \\
\eta^{\mathrm{d}+1} \widetilde{\eta}^{\mathrm{d}+2} R^{2} \geq C M \mathcal{C} \chi(\beta), \\
\widetilde{\eta} R \geq \max \left(\beta^{-\frac{1}{2}} \mathbf{1}_{\mathrm{d}=2}, 1\right), \\
C M \mathcal{C} \chi(\beta)<\widetilde{\eta}^{2} R
\end{array}\right.
\]
for some constant \(C>0\) large enough, and depending only on \(\mathrm{d}, m\) and \(\Lambda\). We can take \(\eta\) small enough that the first condition is realized. We can then make the other conditions realized by requiring
\[
\left\{\begin{array}{l}
R^{2} \min \left(\beta \chi(\beta)^{-1}, 1\right) \geq C^{\prime} \\
\widetilde{\eta}=C^{\prime \prime} \max \left(\left(R^{2} \beta \chi(\beta)^{-1}\right)^{-1 / 3}, R^{-\frac{2}{\mathrm{~d}+2}}\right)
\end{array}\right.
\]
where \(C^{\prime}, C^{\prime \prime}\) are large enough constants depending on the other parameters. Combining (4.37) with (4.31), we obtain the result. \(\square\)

\section*{5. Main bootstrap and first conclusions}

This section contains the core of the proof, i.e. the bootstrap procedure that allows to show that if local laws hold down to a certain scale, they hold at slightly smaller scales. We note that the local laws are valid up to the boundary as long as one remains in the set where \(\mu \geq m>0\).

Proposition 5.1. Assume \(\mu\) and \(U\) are as in Proposition 3.8. Let \(\mu\) be a density such that \(0<m \leq \mu \leq \Lambda\) in the set \(\Sigma\). Assume that \(\mu(U)=\bar{N}\) is an integer and that
\[
\text { if } \mathrm{d} \geq 3, \quad|\partial U| \min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right) \leq \beta \bar{N} .
\]
There exists \(C>2\) depending only on \(\mathrm{d}, m\) and \(\Lambda\) such that the following holds. Let
\[
\rho_{\beta}=C \max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}, \beta^{\frac{1}{\mathrm{~d}-2}-1} \mathbf{1}_{\mathrm{d} \geq 5}\right) .
\]
Let \(\square_{R}(x)\) be a cube of size \(R \geq \rho_{\beta}\) centered at \(x\) included in \(\Sigma\) satisfying
\[
\operatorname{dist}\left(\square_{R}(x), \partial \Sigma \cap U\right) \geq d_{0}:=C \max \left(\left(\frac{N^{\frac{1}{\mathrm{~d}}}}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}} N^{\frac{1}{\mathrm{~d}}}, N^{\frac{1}{\mathrm{~d}+2}}\right) .
\]
Then we have, for \(C_{0}:=\frac{2 C}{4 \mathrm{c}_{\mathrm{d}}}\) with \(C\) the constant in (B.8),
\[
\log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{1}{2} \beta\left(\mathrm{~F}^{\square_{R}(x) \cap U}(\cdot, U)+C_{0} \#\left(\left\{X_{\bar{N}}\right\} \cap \square_{R}(x)\right)\right)\right) \leq C \beta \chi(\beta) R^{\mathrm{d}} .\right.
\]
Proof of Proposition 5.1. We first note that it is enough to prove the result in hyperrectangles \(Q_{R} \in \mathcal{Q}_{R}\), with sides parallel to those of \(U\) and even more generally in \(Q_{R-2 \widetilde{\ell}}\) if \(\widetilde{\ell}<\frac{1}{4} R\), with \(R \geq \rho_{\beta}\) as in (5.2). Indeed, thanks to the lower bound on \(\mu\), general cubes of size satisfying (5.2) can be covered by a finite number of such hyperrectangles. The proof then proceeds by a bootstrap on the scales: we wish to show that if
\[
\log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\square_{L}(x)}(\cdot, U)+C_{0} \#\left(\left\{X_{\bar{N}}\right\} \cap \square_{L}(x)\right)\right)\right)\right) \leq \mathcal{C} \beta \chi(\beta) L^{\mathrm{d}},
\]
for any \(\square_{L}(x)\) sufficiently far from \(\partial \Sigma\), then if \(\frac{3}{4} L \geq R \geq \frac{1}{2} L\), and as long as \(R\) is large enough, we have
\[
\log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}_{R-2 \tilde{\ell}(\cdot, U)}+C_{0} \#\left(\left\{X_{\bar{N}}\right\} \cap Q_{R}\right)\right)\right)\right) \leq \mathcal{C} \beta \chi(\beta) R^{\mathrm{d}} .
\]
By iteration, this will clearly imply the result: indeed in view of Corollary 3.9 and (5.1) and up to changing \(\mathcal{C}\) if necessary, we have that (5.5) holds for \(L \geq \frac{1}{2} N^{\frac{1}{\mathrm{~d}}}\). Without loss of generality, we may now assume for the rest of the proof that \(L \leq \frac{1}{2} N^{\frac{1}{\mathrm{~d}}}\).

To make sure that the constants are independent of \(\beta\) and \(R\), we have used the notation \(\mathcal{C}\), and we wish to prove (5.6) with the same constant \(\mathcal{C}\) as in (5.5). In the sequel, unless specified, all constants \(C>0\) will be independent of \(\mathcal{C}\), i.e they may depend only on \(\mathrm{d}, m\) and \(\Lambda\).

Let us now consider \(Q_{R} \in \mathcal{Q}_{R}\), denote \(\mathrm{n}=\mu\left(Q_{R} \cap U\right)\) and as previously, denote by \(\mathcal{A}_{n}\) the event that \(X_{\bar{N}}\), a configuration of \(\bar{N}\) points in \(U\), has \(n\) points in \(Q_{R} \cap U\). We wish to control
\[
\begin{aligned}
& \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\left.Q_{R-2 \tilde{\ell}}(\cdot, U)+C_{0} n\right)}\right)\right)\right. \\
& \quad=\sum_{n=0}^{\bar{N}} \exp \left(\frac{\beta}{2} C_{0} n\right) \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{Q_{R-2 \tilde{\ell}}}(\cdot, U)\right) 1_{\mathcal{A}_{n}}\right)\right) .
\end{aligned}
\]
The terms in the sum for which \(n\) is close to n, more precisely \(|n-\mathrm{n}| \leq K R^{\mathrm{d}-\frac{1}{2}}\) are easily treated using (4.30). The terms for which \(|n-\mathrm{n}|>K R^{\mathrm{d}-\frac{1}{2}}\) will be handled separately and controlled by energy-excess considerations.

To apply Proposition 4.5 we need \(Q_{R+\tilde{\ell}}\) to be included in a cube \(\square_{L}\) in which the local laws hold and at distance \(\geq \tilde{\ell}\) as in (4.27) from \(\partial \Sigma\). At the first iteration \(L\) is of order \(N^{\frac{1}{\mathrm{~d}}}\) and \(R \geq \frac{1}{2} L\) so we need
\[
\operatorname{dist}\left(Q_{R}, \partial \Sigma\right) \geq C^{\prime \prime} \max \left(\left(\frac{N^{\frac{1}{\mathrm{~d}}}}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}} N^{\frac{1}{\mathrm{~d}}}, N^{\frac{1}{\mathrm{~d}+2}}\right) .
\]
At further iterations, to have \(Q_{R+\tilde{\ell}}\) be included in \(\square_{L}\), we need a further distance of \(C^{\prime \prime} \max \left(\left(\frac{R}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-3}\right.\) Since \(R\) is multiplied by a factor in \(\left[\frac{1}{2}, \frac{3}{4}\right]\) at each step, summing the series over the iterations gives a total distance
\[
C^{\prime \prime \prime} \max \left(\left(\frac{N^{\frac{1}{\mathrm{~d}}}}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}} N^{\frac{1}{\mathrm{~d}}}, N^{\frac{1}{\mathrm{~d}+2}}\right)
\]
hence a condition of the form (5.3) suffices.
Step 1: the bad event. We claim that in the bad event \(|\mathrm{n}-n| \geq K R^{\mathrm{d}-\frac{1}{2}}\), we have
\[
\mathrm{F}^{Q_{R+3}}\left(X_{N}, U\right)-\mathrm{F}^{Q_{R}}\left(X_{N}, U\right) \geq C R^{1-\mathrm{d}}|\mathrm{n}-n|^{2}-C \mathcal{N}_{Q_{R+3}}
\]
where \(\mathcal{N}_{Q_{R+3}}\) denotes the number of points in \(Q_{R+3}\) and \(C>0\) depends only on \(\Lambda\) and d. Assuming this, and changing \(C_{0}\) to the larger constant in (5.7) if necessary, we then write
\[
\begin{aligned}
& \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{Q_{R}}(\cdot, U)+C_{0} n\right)\right) 1_{\mathcal{A}_{n}}\right) \\
& \leq \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{Q_{R+3}}(\cdot, U)+C_{0} \mathcal{N}_{Q_{R+3}}\right)\right) 1_{\mathcal{A}_{n}}\right) \exp \left(-\beta C R^{1-\mathrm{d}}|\mathrm{n}-n|^{2}+\beta C_{0} n\right) .
\end{aligned}
\]
Since \(L \leq 2 R\) and \(|\mathrm{n}-n| \geq K R^{\mathrm{d}-\frac{1}{2}}\), we now see that if we choose \(K=C \sqrt{\mathcal{C} \chi(\beta)}\) where \(C>0\) is large enough and depends only on \(C, C_{0}\) and d, the exponent in the second term in the right-hand side is at most \(-\mathcal{C} \beta \chi(\beta) L^{\mathrm{d}}\).

Using (3.2), (3.3) and (B.8) we may check that
\[
\mathrm{F}^{Q_{R+3}}(\cdot, U)+C_{0} \mathcal{N}_{Q_{R+3}} \leq \mathrm{F}^{\square_{L}}(\cdot, U)+C_{0} \mathcal{N}_{\square_{L}}
\]
hence in view of (5.8) and the assumption that (5.5) satisfied in a cube \(\square_{L}\) containing \(Q_{R+3}\), we may bound
\[
\begin{aligned}
& \sum_{n=K R^{\mathrm{d}}}^{\bar{N}} \log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{Q_{R}}(\cdot, U)+C_{0} n\right)\right) \mathbf{1}_{\mathcal{A}_{n}}\right) \\
& \quad \leq \exp \left(-\mathcal{C} \beta \chi(\beta) L^{\mathrm{d}}\right) \sum_{n=0}^{\bar{N}} \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\square_{L}}(\cdot, U)+\beta C_{0} \mathcal{N}_{\square_{L}}\right)\right) \mathbf{1}_{\mathcal{A}_{n}}\right) \leq 1 .
\end{aligned}
\]

