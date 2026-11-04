Corollary 5.19 (First concentration bound, in blown-up scale). Let \(\mu\) be a bounded nonnegative density with \(\int_{\mathbb{R}^{\mathrm{d}}} \mu=N\) and \(\mathbb{Q}_{\beta}\) as in (5.2.11), then, under the same assumptions as Corollary 5.15, we have
\[
\left|\log \mathbb{E}_{\mathbb{Q}_{\beta}(\mu)}\left(\exp \frac{\beta}{2} \mathrm{~F}\left(X_{N}, \mu\right)\right)\right| \leq C \beta \chi(\beta) N
\]
where \(C\) depends only on d,s and \(\|\mu\|_{L^{\infty}}\).
Proof. It suffices to rewrite
\[
\begin{array}{r}
\mathbb{E}_{\mathbb{Q}_{\beta}(\mu)}\left(\exp \frac{\beta}{2} \mathrm{~F}\left(X_{N}, \mu\right)\right)=\frac{1}{\mathrm{~K}_{\beta}(\mu)} \int_{\left(\mathbb{R}^{d}\right)^{N}} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mu\right)+\frac{\beta}{2} \mathrm{~F}\left(X_{N}, \mu\right)\right) d \mu^{\otimes N}\left(X_{N}\right) \\
=\frac{\mathrm{K}_{\beta / 2}(\mu)}{\mathrm{K}_{\beta}(\mu)}
\end{array}
\]
which we bound thanks to (5.2.47). \(\square\)

This estimate means that \(\mathrm{F}\left(X_{N}, \mu\right)\) is typically bounded by \(C N\) (modulo the \(\chi(\beta)\) at low beta in the case \(\mathrm{s} \leq 0\) ) i.e the next order energy is of the order of the number of points / of the blown-up volume occupied by the particles. This is to be compared with the leading order energy which scales like \(N^{2}\).

We can then translate this into an estimate at the original scale. For this, we need to restate the assumptions at that scale, using (5.2.30). There exists a set \(\Lambda\) with piecewise \(C^{1}\) boundary, s.t. \(\mu \geq m>0\) in \(\Lambda\)
with
\[
\frac{N^{-\frac{\mathrm{s}}{\mathrm{~d}}}}{\mu\left(\Lambda^{c}\right)} \iint_{\left(\Lambda^{c}\right)^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)-\frac{\log N}{\mathrm{~d}} \mu\left(\Lambda^{c}\right) \mathbf{1}_{\mathrm{s}=0} \geq-C \chi(\beta) N .
\]

Corollary 5.20 (First concentration bound - thermal equilibrium measure version). For all (2.0.1), for any \(N\) and \(\beta\), and any probability measure \(\mu\) with bounded density, and if \(\mathrm{s} \leq 0\) assuming in addition (5.2.60), (5.2.61) and (5.2.37), we have
\[
\left|\log \mathbb{E}_{\mathbb{Q}_{N, \beta}(\mu)}\left(\exp \frac{\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}}{2}\left(\mathrm{~F}_{N}\left(X_{N}, \mu\right)+\left(\frac{N}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}\right)\right)\right| \leq C \beta \chi(\beta) N .
\]
If these assumptions are satisfied for \(\mu=\mu_{\theta}{ }^{4}\), we have
\[
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \frac{\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}}{2}\left(\mathrm{~F}_{N}\left(X_{N}, \mu_{\theta}\right)+\left(\frac{N}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}\right)\right)\right| \leq C \beta \chi(\beta) N
\]
where \(C>0\) depends only on \(\mathrm{s}, \mathrm{d}\) and \(\|\mu\|_{L^{\infty}}\) resp. \(\left\|\mu_{\theta}\right\|_{L^{\infty}}\), and the constants in the assumptions.

In view of the results of Lemma 4.20, the bound (5.2.62) shows that \(\widehat{\mu_{N}}\) concentrates near \(\mu_{\theta}\), with explicit bounds:

\footnotetext{
\({ }^{4}\) which we have seen is true in all cases \(\mathrm{s}>0\) and in the \(\mathrm{d}=2\) Coulomb case under the assumption (5.2.37) and (A1)-(A5)
}

Corollary 5.21 (Concentration around the equilibrium measure - Local laws at the macroscopic scale). Let \(\varphi\) be a regular function, then, under the same assumptions,
\[
\left|\log \mathbb{E}_{\mathbb{Q}_{N, \beta}(\mu)}\left(\exp \frac{\beta}{C\|\varphi\|^{2}} N^{2-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\int_{\mathbb{R}^{\mathrm{d}}} \varphi d\left(\widehat{\mu_{N}}-\mu\right)\right)^{2}\right)\right| \leq C \beta \chi(\beta) N,
\]
where \(C\) depends only on \(\mathrm{s}, \mathrm{d}\) and \(\|\mu\|_{L^{\infty}}\) and
\[
\|\varphi\|= \begin{cases}\|\nabla \varphi\|_{L^{2}}+\|\nabla \varphi\|_{L^{\infty}} & \text { if } \mathrm{s}=\mathrm{d}-2 \\ \|\varphi\|_{\dot{H}^{\frac{\mathrm{d}-\mathrm{s}}{2}}}+\left\|(-\Delta)^{\frac{\mathrm{d}-\mathrm{s}}{2}} \varphi\right\|_{L^{\infty}} & \text { if } \mathrm{s} \neq \mathrm{d}-2 .\end{cases}
\]

Proof. It suffices to insert (4.3.1) or (4.3.2) combined with (4.2.15) into (5.2.63). \(\square\)

More precise concentration results but in \(W_{1}\) distance, using "Coulomb-transport inequalities", are obtained in [CHM18] for a fixed \(\beta\) regimes. Analogous concentration near \(\mu_{\theta}\) in the small \(\beta\) regime is established in [PG23a].

We then also reexpress these concentration estimates in terms of the charge discrepancies of Section 4.4. Combining the result of Lemma 4.26 with (4.2.15) and inserting into (5.2.62), we obtain

Corollary 5.22 (First discrepancy bound). Let \(B_{R}\) be any ball of radius \(R\) in \(\mathbb{R}^{d}\), and let \(D\left(B_{R}\right)\) be as in (4.4.1). Under the same assumptions, we have
\[
\begin{aligned}
\left\lvert\, \log \mathbb{E}_{\mathbb{Q}_{N, \beta}(\mu)}\left(\exp \left(\beta C^{-1} N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \frac{D\left(B_{R}\right)^{2}}{R^{\mathrm{s}}}\left|\min \left(1, \frac{D\left(B_{R}\right)}{\|\mu\|_{L^{\infty}\left(B_{R}\right)} R^{\mathrm{d}}}\right)\right|\right)\right)\right. & \leq C \beta \chi(\beta) N,
\end{aligned}
\]
for some \(C>0\) depending only on \(\mathrm{d}, \mathrm{s}\) and \(\|\mu\|_{L^{\infty}}\).
Again, this gives the result for the Gibbs measure by using (5.1.14).
We will see in Chapter 8 a localized version of the results of Corollary 5.21 and 5.22, which we call local laws.
5.2.5.2. Concentration around the equilibrium measure. We now give the analogue statements relative to the equilibrium measure, relying on Corollary 5.18.

Corollary 5.23 (First concentration bound - equilibrium measure version). For all (2.0.1), assume (A1)-(A4) so that \(\mu_{V}\) exists and is compactly supported. Assume also that \(\mu_{V}\) has a bounded density. Then for all \(\beta>0\), we have
\[
\begin{aligned}
\left\lvert\, \log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\operatorname { e x p } \frac { \beta N ^ { - \frac { \mathrm { s } } { \mathrm { d } } } } { 2 } \left(\mathrm{~F}_{N}\left(X_{N}, \mu_{V}\right)+\left(\frac{N}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}+\right.\right.\right. & \left.\left.N \sum_{i=1}^{N} \zeta\left(x_{i}\right)\right)\right) \mid \\
& \leq C \beta \chi(\beta) N+C_{\zeta} N,
\end{aligned}
\]
where \(C>0\) depends only on \(\mathrm{s}, \mathrm{d}\) and \(\left\|\mu_{V}\right\|_{L^{\infty}}\) and \(C_{\zeta}\) depends on (A4) and \(\zeta\).
Proof. We start from (5.1.7) and (5.1.5) to write
\[
\mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \frac{\beta N^{-\frac{s}{d}}}{2}\left(\mathrm{~F}_{N}\left(X_{N}, \mu_{V}\right)+N \sum_{i=1}^{N} \zeta\left(x_{i}\right)\right)\right)=\frac{\tilde{\mathrm{K}}_{N, \beta / 2}\left(\mu_{V}, \zeta\right)}{\tilde{\mathrm{K}}_{N, \beta}\left(\mu_{V}, \zeta\right)} .
\]
We next bound the log of the ratio in the right-hand side using (5.2.5) and (5.2.49) and deduce the result. \(\square\)

Similarly as Corollary 5.21 we obtain a bound for linear statistics.
Corollary 5.24 (Concentration around the equilibrium measure - Local laws at the macroscopic scale). Let \(\varphi\) be a regular function, then, under the same assumptions,
\[
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \frac{\beta}{C\|\varphi\|^{2}} N^{2-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\int_{\mathbb{R}^{\mathrm{d}}} \varphi d\left(\widehat{\mu_{N}}-\mu_{V}\right)\right)^{2}\right)\right| \leq C \beta \chi(\beta) N+C_{\zeta} N,
\]
where \(C\) depends only on \(\mathrm{s}, \mathrm{d}\) and \(\left\|\mu_{V}\right\|_{L^{\infty}}\) and
\[
\|\varphi\|= \begin{cases}\|\nabla \varphi\|_{L^{2}}+\|\nabla \varphi\|_{L^{\infty}} & \text { if } \mathrm{s}=\mathrm{d}-2 \\ \|\varphi\|_{\dot{H}^{\frac{\mathrm{d}-\mathrm{s}}{2}}}+\left\|(-\Delta)^{\frac{\mathrm{d}-\mathrm{s}}{2}} \varphi\right\|_{L^{\infty}} & \text { if } \mathrm{s} \neq \mathrm{d}-2 .\end{cases}
\]

Of course an analogue to Corollary 5.22 can also be written down.
5.2.5.3. Bound on the minimal energy. We finally note that Lemma 5.12 and Proposition 5.14 provide an easy (probabilistic) way to prove an upper bound on the minimal modulated energy. Of course, this can be combined with the splitting formula (5.1.1) or (5.1.9) to provide a bound for the minimum of \(\mathcal{H}_{N}\).

Corollary 5.25. (Original scale) Let \(\mu\) be a bounded probability density over \(\mathbb{R}^{\mathrm{d}}\). In the case \(\mathrm{s} \leq 0\), assume also that \(\mu\) satisfies (5.2.60)-(5.2.61) for \(\beta=1\). Then we have
\[
\min \left(\mathrm{F}_{N}(\cdot, \mu)+\left(\frac{N}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}\right) \leq C N^{1+\frac{\mathrm{s}}{\mathrm{~d}}} \mathbf{1}_{\mathrm{s} \leq 0}
\]
for some \(C\) depending only on \(\mathrm{d},\|\mu\|_{L^{\infty}}\) and the constants in the assumptions.
(Blown-up scale) Let \(\mu\) be a bounded density such that \(\int_{\mathbb{R}^{\mathrm{d}}} \mu=N\). In the case \(\mathrm{s} \leq 0\), assume also that \(\mu\) satisfies (5.2.28)-(5.2.29) for \(\beta=1\). Then
\[
\min \mathrm{F}(\cdot, \mu) \leq C N \mathbf{1}_{\mathrm{s} \leq 0}
\]
for some \(C\) depending only on \(\mathrm{d}, \mathrm{s},\|\mu\|_{L^{\infty}}\) and the constants in the assumptions.
Proof. Applying Lemma 5.12 and Proposition 5.14 with \(\beta=1\) we have
\[
\log \left(\int \exp \left(-N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\mathrm{~F}_{N}\left(X_{N}, \mu\right)+\left(\frac{N}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}\right)\right) d \mu^{\otimes N}\left(X_{N}\right)\right) \geq-C N \mathbf{1}_{\mathrm{s} \leq 0}
\]
with \(C\) depending only on \(\mathrm{d}, V\). A mean-value argument ensures that there exists \(X_{N}\) such that \(\mathrm{F}_{N}\left(X_{N}, \mu\right) \leq C N^{1+\frac{\mathrm{s}}{\mathrm{d}}} \mathbf{1}_{\mathrm{s} \leq 0}\) for the same \(C\). \(\square\)

The bound (5.2.69) can also be proven (as first done in [PS17] for instance) by constructing a test configuration with the help of the subadditivity of Chapter 7, see Chapter 8 for more detail.

\subsection*{5.3. Localization, separation and discrepancy}

We now turn to other methods, in particular involving maximum principle ideas, that allow to obtain more refined estimates on localization, point separation and discrepancy.
5.3.1. Localization. The splitting formula (5.1.1) indicates that \(\zeta\) acts as an effective confinement potential, which vanishes in the drople, i.e the set \(\omega\) equal to the zero set of \(\zeta\), which contains \(\Sigma\) (with possibly strict inclusion). The concentration result Corollary 5.23 provides an average localization result. Indeed, insert the lower bound (4.2.11) into (5.2.66) we obtain

Corollary 5.26 (Average localization). Assume (A1)-(A4) so that \(\mu_{V}\) exists and is compactly supported. Assume also that \(\mu_{V}\) has a bounded density. Then for all \(\beta>0\), we have
\[
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \frac{\beta N^{1-\frac{\mathrm{s}}{\mathrm{~d}}}}{2} \sum_{i=1}^{N} \zeta\left(x_{i}\right)\right)\right| \leq C \beta \chi(\beta) N+C_{\zeta} N,
\]
where \(C>0\) depends only on \(\mathrm{s}, \mathrm{d}\) and \(\left\|\mu_{V}\right\|_{L^{\infty}}\) and \(C_{\zeta}\) depends on (A4) and \(\zeta\).
By Markov's inequality, this allows to bound from above the probability that \(\sum_{i} \zeta\left(x_{i}\right)\) becomes large, which allows to control the distance to \(\Sigma\) when estimates such as (2.5.22) and (2.4.3), coming from the analysis of the (fractional) obstacle problem, are available.

In the two-dimensional Coulomb gas, a stronger result is proven in [Ame21], we will discuss it below, see also [CHM18] for the Coulomb case in any \(\mathrm{d} \geq 2\).

We now prove perfect localization in the droplet for minimizers, i.e. that all the points belong to \(\Sigma\), the support of \(\mu_{V}\). The simple argument (found in [RNS15] in the two-dimensional case) relies on the maximum principle.

Theorem 5.1 (Perfect localization for minimizers). Assume \(\mathrm{s}=\mathrm{d}-2\). Let \(X_{N}\) minimize \(\mathcal{H}_{N}\). Then for all \(i, x_{i} \in \Sigma\), the support of \(\mu_{V}\).

Proof. The main point is that for minimizers, each point is at the minimum of the potential generated by the other points. Indeed, for any \(x\), we may write that
\[
\mathcal{H}_{N}\left(X_{N}\right) \leq \mathcal{H}_{N}\left(\widehat{X_{N}}\right)
\]
where the points of \(\widehat{X_{N}}\) are defined by
\[
\hat{x}_{j}= \begin{cases}x_{j} & \text { if } j \neq i \\ x & \text { if } j=i .\end{cases}
\]
Spelling out the definition of the energy, this implies by direct comparison that
\[
\sum_{j \neq i} \mathrm{~g}\left(x_{i}-x_{j}\right)+N V\left(x_{i}\right) \leq \sum_{j \neq i} \mathrm{~g}\left(x-x_{j}\right)+N V(x)
\]
or in other words
\[
h_{i}\left(x_{i}\right) \leq h_{i}(x)
\]
where
\[
h_{i}:=\sum_{j \neq i} \mathrm{~g}\left(\cdot-x_{j}\right)+N V=\sum_{j \neq i} \mathrm{~g}\left(\cdot-x_{j}\right)+N\left(\zeta-h^{\mu_{V}}+c\right)
\]
using (2.1.12). We then notice that in \(\Sigma^{c}, \sum_{j \neq i} \mathrm{~g}\left(\cdot-x_{j}\right)\) is superharmonic and \(h^{\mu_{V}}\) is harmonic. Thus \(\sum_{j \neq i} \mathrm{~g}\left(\cdot-x_{j}\right)-N h^{\mu_{V}}=\mathrm{g} *\left(\sum_{j \neq i} \delta_{x_{j}}-N \mu_{V}\right)\), which is asymptotic to -g at \(\infty\) since \(\mu_{V}\) is compactly supported, can only achieve its strict minimum relative to \(\Sigma^{c}\) on \(\partial \Sigma\) (after distinguishing the cases \(\mathrm{s} \leq 0\) and \(\mathrm{s}>0\) ). Meanwhile \(\zeta+c\) is also minimized in \(\Sigma\). So we conclude that \(h_{i}\) is minimized in \(\mathbb{R}^{\mathrm{d}} \backslash \Sigma\) on \(\partial \Sigma\), and thus if \(x_{i} \in \mathbb{R}^{\mathrm{d}} \backslash \Sigma\), we have a contradiction with (5.3.3). \(\square\)

In the case of general \(\mathrm{s} \in(\mathrm{d}-2, \mathrm{~d})\), the result is still true and the argument is similar, except we use the maximum principle for the operator \(\operatorname{div}\left(|y|^{\gamma} \nabla \cdot\right)\) in \(\mathbb{R}^{\mathrm{d}+1} \backslash(\Sigma \times\{0\})\), see [PS17] for the full proof.
5.3.2. Isotropic averaging and consequences. We now continue with maximumprinciple based arguments, and present a result showing that points of energy minimizers are well-separated. Separation results for Fekete points but also subsequently for Riesz s-energy minimizers have been established in very general geometries [Dah78, BDS14, HRSV19]. The result we present below was shown in the two-dimensional Coulomb case in [AOC12], and recently extended to the low temperature regime \(\beta \geq C \log N\) in [AR23], still in the 2D Coulomb case. A variant of the short proof below was given in [RNS15] in the d-dimensional Coulomb case and in [PS17] in the Riesz case \(\mathrm{s} \in[\mathrm{d}-2, \mathrm{~d})\), using a maximum-principle unpublished argument of Lieb [Lie09]. We now present a reformulation of the argument that works in the Coulomb case and relies on isotropic averaging. The isotropic averaging method was introduced in the context of the Gibbs measure (with temperature) in [Leb23], and made into a systematic and powerful method, that we discuss below, by Thoma in [Tho24].

Theorem 5.2 (Point separation for minimizers in the Coulomb case by isotropic averaging). Assume \(\mathrm{s}=\mathrm{d}-2\). Assume \(V\) is such that \((\Delta V)_{+} \in L^{\infty}\). Let \(X_{N}\) be a minimizer of \(\mathcal{H}_{N}\). There exists an explicit constant \(C>0\) depending only on d such that
\[
\min _{i \neq j}\left|x_{i}-x_{j}\right| \geq \frac{C}{\left(N\left\|(-\Delta V)_{+}\right\|_{L^{\infty}}\right)^{1 / \mathrm{d}}} .
\]

Proof. The core of the isotropic averaging is very similar to the monotonicity argument of Section 4.2. Let us use the same notation, in particular \(\delta_{x}^{(\eta)}\). If \(X_{N}\) minimizes \(\mathcal{H}_{N}\) then its energy is less than that obtained by isotropically averaging over the position of one point, call it \(x_{i}\). In other words, averaging (5.3.2) over \(x\), we may write that
\[
\sum_{j \neq i}\left(\mathrm{~g}\left(x_{i}-x_{j}\right)-\int \mathrm{g}\left(x-x_{j}\right) d \delta_{x_{i}}^{(\eta)}(x) \leq N \int\left(V(x)-V\left(x_{i}\right)\right) d \delta_{x_{i}}^{(\eta)}(x)\right.
\]
Using that \(\mathrm{g} * \delta_{0}^{(\eta)}=\mathrm{g}_{\eta}\) by definition and the radial nature of \(\delta_{x_{i}}^{(\eta)}\), we deduce that
\[
\sum_{j \neq i} \mathrm{~g}\left(x_{i}-x_{j}\right)-\mathrm{g}_{\eta}\left(x_{i}-x_{j}\right) \leq N \eta^{2}\left\|(\Delta V)_{+}\right\|_{L^{\infty}} .
\]
We now recall that \(\mathrm{g}_{\eta} \leq \mathrm{g}\) and \(\mathrm{g}_{\eta}(x)=\mathrm{g}(\eta)\) for \(|x| \leq \eta\), thus the sum contains only nonnegative terms, and restricting it to the points such that \(\left|x_{i}-x_{j}\right| \leq \frac{1}{2} \eta\) (supposing that such points exist) we obtain
\[
\sum_{j \neq i,\left|x_{i}-x_{j}\right| \leq \frac{1}{2} \eta} \mathrm{~g}\left(\frac{\eta}{2}\right)-\mathrm{g}(\eta) \leq N \eta^{2}\left\|(\Delta V)_{+}\right\|_{L^{\infty}} .
\]
We may now choose
\[
\eta< \begin{cases}\left(2 N\left\|(\Delta V)_{+}\right\|_{L^{\infty}}\right)^{-1} & \text { if } \mathrm{d}=1 \\ \left(N\left\|(\Delta V)_{+}\right\|_{L^{\infty}} /(\log 2)\right)^{-\frac{1}{2}} & \text { if } \mathrm{d}=2 \\ \left(\frac{2^{\mathrm{d}-1}-1}{N\left\|(\Delta V)_{+}\right\|_{L^{\infty}}}\right)^{\frac{1}{\mathrm{~d}}} & \text { if } \mathrm{d} \geq 3 .\end{cases}
\]
to obtain a contradiction, thus implying that there is no other point in \(B\left(x_{i}, \frac{1}{2} \eta\right)\) than \(x_{i}\). \(\square\)

The fact that \(V\) can contain a possibly singular arbitrary superharmonic part, without changing the estimate (because it does not change \((-\Delta V)_{+}\)) is useful when considering particles subjected to an external potential itself generated by point charges, and for "incompressibility estimates" in the Laughlin phase as in [LRY18], this is taken advantage of in [Tho24].

The article [Tho24] provides a temperature-dependent version of the argument in the proof above by estimating quantitatively the entropic effect of the isotropic averaging (in other words, the change of volume in phase space due to it). Thanks to these quantitative estimates, Thoma is able to obtain, for the Coulomb case in arbitrary dimension
\begin{itemize}
\item[-] "overcrowding estimates" phrased at the blown-up scale that are valid up to the boundary and confirm the predictions of [JLM93] (see Section 10.3 for the statement of the prediction).
\end{itemize}

Theorem 5.3 ( [Tho24]). Assume \(\mathrm{s}=\mathrm{d}-2, \mathrm{~d} \geq 2\). For any \(\beta\), any ball \(B_{R}\) of radius \(R\), if \(Q \geq C R^{\mathrm{d}}+C \beta^{-1} R^{\mathrm{d}-2}\), then
\[
\mathbb{P}_{N, \beta}\left(\#\left(X_{N}^{\prime} \cap B_{R}\right) \geq Q\right) \leq \begin{cases}\exp \left(-\frac{\beta}{4} Q^{2} \log \frac{Q}{R^{2}}+C \beta Q^{2}+C Q\right) & \mathrm{d}=2 \\ \exp \left(-C \beta R^{2-\mathrm{d}} Q(Q-1)\right) & \mathrm{d} \geq 3\end{cases}
\]
\begin{itemize}
\item[-] estimates for the size of the minimal gap \(\eta:=\min _{i \neq j}\left|x_{i}-x_{j}\right|\) between particles, which in the case \(\mathrm{d}=2\) takes the form of the sharp estimate
\end{itemize}
\[
\mathbb{P}_{N, \beta}\left(\eta N^{1 / \mathrm{d}} \leq \gamma N^{-\frac{1}{2+\beta}}\right) \leq C \gamma^{2+\beta} \quad \forall \gamma>0
\]
where \(C\) is independent of \(N\) and one can let \(\beta \rightarrow \infty\) as \(N \rightarrow \infty\) to retrieve the result of Theorem 5.2 which is analogous to the freezing regime of [Ame18, AR23]. Note that in the case of the two-dimensional Coulomb gas at \(\beta=2\), precise asymptotics for large gap probabilities are known [For92, Cha24].
\begin{itemize}
\item[-] uniform upper bounds on the \(k\)-point correlation function \(\rho_{k}\) as defined in (1.3.4) which in the case \(k=1\) provide so-called Wegner estimates.
\item[-] non-number-rigidity in dimension \(\mathrm{d} \geq 3\) and the possibility of number rigidity in dimension \(\mathrm{d}=2\) in [Tho23].
\end{itemize}

Less sharp separation estimates in the bulk (with temperature) are also given in Corollary 8.9. Note that a sort of opposite question to that of obtaining charge overcrowding probabilities is to estimate the probability of a hole (without any point). This involves potential theory and balayage of measure and is addressed in [Adh18, Cha23b], see also [GN18] for a review of such questions.

A corollary of Theorem 5.3 is to give the existence of a limiting point process to the shifted blown-up configuration \(\left\{X_{N}^{\prime}-x\right\}\), for any \(x \in \mathbb{R}^{\mathrm{d}}\) (and not only for \(x\) in the bulk). Besides this result, the existence of limiting point process was only known in the one-dimensional logarithmic case (with the sine- \(\beta\) process [KN04, VV09]) and the two-dimensional Ginibre ensemble case for which \(V\) is quadratic and \(\beta=2\), converging to the Ginibre point process. Recently, [Bou23a] proved the convergence for the general one-dimensional Riesz case for all \(\beta\).

There is a large statistical mechanics literature (see [GLM80, GLM78, Mar88] and references therein) from the 70's on sum rules and various relations for correlation functions of interacting particle systems, in particular Kirkwood-Salzbourg, BBGKY, KMS, DLR equations. These can be shown to be equivalent relations in the case of regular interaction kernels
but in the case of singular interactions like the Coulomb one, the existence of solutions to these hierarchies was not known. The existence of a limiting point process, though up to subsequences, is thus important toward putting these ideas on firmer ground.

\subsection*{5.3.3. Discrepancy, separation and localization estimates by complex analy-} sis. Obtaining bounds on the charge discrepancies (also called Beurling-Landau densities in the context of sampling and interpolation theory) as defined in (4.4.1) has always been one of the important goals of the analysis of Coulomb systems. We described in Section 4.4 how the electric formulation rapidly provides discrepancy estimates, which are however suboptimal. In the series of works [AOC12, AR23, MR23], tools from complex analysis and interpolation theory are used, and the role of the electric formulation is played by Lagrange interpolation polynomials and reproducing kernel estimates, which are however restricted to the two-dimensional situation. We now present the Lagrange interpolation polynomial approach originating in [Ame21].

For any \(i\), introduce the Lagrange interpolant
\[
L_{i}(x)=\prod_{j \neq i} \frac{\left(x-x_{j}\right)}{\left(x_{i}-x_{j}\right)} \frac{e^{-N V(x)}}{e^{-N V\left(x_{i}\right)}},
\]
for which one observes that \(L_{i}\left(x_{i}\right)=1\) and \(L_{i}\left(x_{j}\right)=0\) for any \(j \neq i\). Also, since we are in the two-dimensional Coulomb case, by (1.1.1) we may rewrite \(L_{i}\) as
\[
L_{i}(x)=\frac{e^{-\mathcal{H}_{N}\left(\widehat{X_{N}}\right)}}{e^{-\mathcal{H}_{N}\left(X_{N}\right)}}
\]
where the points of \(\widehat{X_{N}}\) are as above defined by
\[
\hat{x}_{j}= \begin{cases}x_{j} & \text { if } j \neq i \\ x & \text { if } j=i .\end{cases}
\]
Thus, if \(X_{N}\) are Fekete points (minimizing \(\mathcal{H}_{N}\) ) then \(L_{i}(x) \leq 1\) for every \(x\). Controls of \(L_{i}\) express rigidity of the configuration. For such controls, the crucial fact is that, under the assumption that \(V\) is analytic, the function \(L_{i}\) is also analytic away from the points. Using complex analysis estimates based on Cauchy's formula, which replace maximum principle arguments, this allows to obtain regularity for \(L_{i}\), for instance control \(\left\|L_{i}\right\|_{L^{\infty}}\) and \(\left\|\nabla L_{i}\right\|_{L^{\infty}}\) by weaker norms of \(L_{i}\). For instance once \(\left\|L_{i}\right\|_{L^{\infty}} \leq C\) and \(\left\|\nabla L_{i}\right\|_{L^{\infty}} \leq C N^{1 / 2}\) is proven, one can easily deduce separation of Fekete points as in Theorem 5.2: indeed, for \(X_{N}\) Fekete points, by the above remarks, for \(i \neq j\),
\[
1=\left|L_{i}\left(x_{j}\right)-L_{i}\left(x_{i}\right)\right| \leq\left\|\nabla L_{i}\right\|_{L^{\infty}}\left|x_{i}-x_{j}\right| \leq C N^{1 / 2}\left|x_{i}-x_{j}\right|
\]
which yields the separation lower bound \(\left|x_{i}-x_{j}\right| \geq N^{-1 / 2} / C\).
Let us now give a rough idea of how the Lagrange interpolation idea can be used in the situation with temperature, the goal still being to show controls on norms of \(L_{i}\), encoding some rigidity of the configurations.

It follows from (5.3.8) and definition (1.1.5) that for any test function \(\varphi\),
\[
\begin{aligned}
\mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\varphi\left(x, x_{i}\right) L_{i}(x)^{\beta}\right)=\frac{1}{Z_{N, \beta}} \int_{\left(\mathbb{R}^{2}\right)^{N}} \varphi(x, & \left.x_{i}\right) \frac{e^{-\beta \mathcal{H}_{N}\left(\widehat{X_{N}}\right)}}{e^{-\beta \mathcal{H}_{N}\left(X_{N}\right)}} e^{-\beta \mathcal{H}_{N}\left(X_{N}\right)} d X_{N} \\
& =\frac{1}{Z_{N, \beta}} \int_{\left(\mathbb{R}^{2}\right)^{N}} \varphi\left(x, x_{i}\right) e^{-\beta \mathcal{H}_{N}\left(\widehat{X_{N}}\right)} d X_{N}
\end{aligned}
\]
and integrating in \(x\) we obtain
\[
\begin{aligned}
\int \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\varphi\left(x, x_{i}\right) L_{i}(x)^{\beta}\right) d x & =\frac{1}{Z_{N, \beta}} \int_{\left(\mathbb{R}^{2}\right)^{N} \times \mathbb{R}^{2}} \varphi\left(x, x_{i}\right) e^{-\beta \mathcal{H}_{N}\left(\widehat{X_{N}}\right)} d X_{N} d x \\
& =\frac{1}{Z_{N, \beta}} \int_{\left(\mathbb{R}^{2}\right)^{N} \times \mathbb{R}^{2}} \varphi\left(x, x_{i}\right) e^{-\beta \mathcal{H}_{N}\left(\widehat{X_{N}}\right)} d \widehat{X_{N}} d x_{i} \\
& =\int \varphi(x, y) d \rho_{N}^{(1)}(x) d y
\end{aligned}
\]
where \(\rho_{N}^{(1)}\) is the one-point correlation function as defined in (1.3.4).
Applying for instance with \(\varphi(x, y)=\mathbf{1}_{A}(y)\) one obtains
\[
\mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\mathbf{1}_{A}\left(x_{i}\right)\left\|L_{i}\right\|_{L^{\beta}\left(\mathbb{R}^{2}\right)}^{\beta}\right)=|A|,
\]
where \(|A|\) denotes the measure of the set.
We now give an example of a maximum-principe based lemma from [Ame21].
Lemma 5.27. Let \(q\) be a holomorphic polynomial with degree \(\leq N-1\), then, letting \(f=\) \(q e^{-N V}\) we have
\[
f(x) \leq\|f\|_{L^{\infty}} e^{-N \zeta(x)}
\]
and, letting \(s>\max _{\bar{U}}(\Delta V)\) where \(U\) is some bounded open neighborhood of \(\Sigma\), we have for any \(x \in U\),
\[
|f(x)|^{\beta} \leq e^{C s \beta} f_{B\left(x, \frac{1}{\sqrt{N}}\right)}|f|^{\beta}
\]
where \(\zeta\) is the function of (2.1.12), and \(C\) depends only on \(U\).
Proof. Let us start with (5.3.11). We let \(u=\frac{1}{N} \log \left(\frac{|q|}{\|f\|_{L^{\infty}}}\right)\) and remark that, since the logarithmic of the modulus of a holomorphic function is harmonic, \(u\) is harmonic, hence
\[
\Delta\left(u+h^{\mu_{V}}-c\right)=-\mathrm{c}_{\mathrm{d}} \mu_{V} \leq 0
\]
where \(h^{\mu_{V}}=\mathrm{g} * \mu_{V}\) and \(c\) is the constant in (2.1.12). Moreover, by the assumption on the degree of \(q, u(x) \geq \log |x|+O(1)\) as \(|x| \rightarrow \infty\), hence, since \(h^{\mu_{V}}\) behaves like \(-\log |x|\) at \(\infty\), we have \(u+h^{\mu_{V}}-c \geq O(1)\). But a superharmonic nonnegative function in the plane is constant by the maximum principle. So we have \(u+h^{\mu_{V}}-c=c s t\). Moreover by definition of \(f\) we have \(q e^{-N V} \leq\|f\|_{L^{\infty}}\) hence after taking the log of the modulus of both sides, \(u \leq V\) and thus \(u+h^{\mu_{V}}-c \leq \zeta\) by (2.1.12). In particular \(u+h^{\mu_{V}}-c \leq 0\) in \(\omega\) so the constant above must be \(\leq 0\). It follows that \(u+h^{\mu_{V}}-c \leq 0\) hence \(u \leq V-\zeta\), hence the result (5.3.11) after taking the exponential.

For the second result (5.3.12), let \(F(x)=|f(x)|^{\beta} e^{\frac{1}{2} s \beta|x|^{2}}\). By definition of \(f\) and choice of \(s\), we have
\[
\Delta \log F(x) \geq-\beta N \Delta V(x)+s \beta N \geq 0 .
\]

Using that \(\Delta \log F=\frac{1}{F} \Delta F-\frac{1}{F^{2}}|\nabla F|^{2}\), we find that \(F\) is subharmonic in \(U\). By the meanvalue inequality for subharmonic functions it follows that for \(N\) large enough
\[
F(x) \leq f_{B\left(x, N^{-1 / \mathrm{d}}\right)} F \leq e^{C s \beta} f_{B\left(x, N^{-1 / \mathrm{d}}\right)}|f|^{\beta}
\]
which implies the result. \(\square\)

Applying this lemma to \(q(x)=\frac{\prod_{j \neq i}\left(x-x_{j}\right)}{\prod_{j \neq i}\left(x_{i}-x_{j}\right) e^{-N V\left(x_{j}\right)}}\) and returning to (5.3.7) one immediately deduces that

Corollary 5.28. Under the same assumptions, we have
\[
\left|L_{i}(x)\right| \leq\left\|L_{i}\right\|_{L^{\infty}} e^{-N \zeta(x)}
\]
and for any \(x \in U\),
\[
\left|L_{i}(x)\right|^{\beta} \leq e^{C s \beta} N \int_{B\left(x, \frac{1}{\sqrt{N}}\right)}\left|L_{i}\right|^{\beta} .
\]

The relation (5.3.10) allows to control the \(L^{\beta}\left(\mathbb{R}^{2}\right)\) norm of \(L_{i}\) with large probability: it suffices to find a bounded set \(A\) that contains all the points except with small probability (this is provided by a first, weak, confinement), then argue that (5.3.10) yields
\[
\mathbb{P}_{N, \beta}\left(\left\|L_{i}\right\|_{L^{\beta}}>\lambda\right) \leq \mathbb{P}_{N, \beta}\left(\left\|L_{i}\right\|_{L^{\beta}}>\lambda \mathbf{1}_{A}\left(x_{i}\right)\right)+\mathbb{P}_{N, \beta}\left(\mathbf{1}_{A^{c}}\left(x_{i}\right)\right)
\]
with both terms in the right-hand side being small if \(\lambda\) is large. Then, once \(\left\|L_{i}\right\|_{L^{\beta}}\) is bounded, up to a small probability event, (5.3.14) allows to upgrade this into an \(L^{\infty}\) bound \(\left\|L_{i}\right\|_{L^{\infty}} \leq C N^{\frac{1}{\beta}}\). We can then reinsert this into (5.3.13) to obtain
\[
\left|L_{i}(x)\right| \leq C e^{-N \zeta(x)} N^{\frac{1}{\beta}} .
\]
But since \(L_{i}\left(x_{i}\right)=1\), taking the logarithm we deduce that for every \(i\)
\[
\zeta\left(x_{i}\right) \leq \frac{1}{\beta} \frac{\log N}{N}+\frac{C}{N}
\]
up to a small probability event. Together with (2.5.22) it provides the following strong localization result.

Theorem 5.4 (Strong localization, [Ame21]). Assume \(\mathrm{d}=2\) and \(\mathrm{s}=0\). The points of \(X_{N}\) belong to
\[
\left\{x, \operatorname{dist}(x, \Sigma) \leq C \sqrt{\frac{\log N}{\beta N}}\right\}
\]
except on an event with probability \(o_{N}(1)\).
We refer to [Ame21] for a more general and precise statement which contains correction terms and is valid as long as \(\beta \gg \frac{\log N}{N}\). Such results were known earlier for the \(\mathrm{d}=1\) logarithmic case, at least if \(V\) is quadratic.

The same starting point (controls of \(L^{\beta}\) norms of \(L_{i}\), except with small probability) is used in [AR23] and [MR23] to obtain strong discrepancy estimates, still in the two-dimensional Coulomb case. One may say that in these works, Lagrange interpolants are combined with
reproducing kernel representations and techniques from sampling and interpolation and spectral analysis of Toeplitz operators, while in [Tho24] this is replaced by isotropic averaging combined with the electric formulation to deduce control on discrepancies.

In [MR23] these techniques are pushed to obtain a new "freezing" regime for \(\beta \geq c \log N\). More precisely, it is shown, that when \(\beta \geq c \log N\), the orders of the separation and discrepancy are the same as that of energy minimizers (the \(\beta=\infty\) case), while for \(\beta\) of order 1, they are known to fluctuate more [LR10] while the point separation is not bounded below independently of \(N\) (see for instance (5.3.6)).

In [AMR22] the same results are shown in the the one-dimensional logarithmic case \(\mathrm{s}=0\) in the case of quadratic \(V\). Using known discrepancy and fluctuation results, the authors can in addition show that the freezing regime is exactly \(\beta \geq c \log N\).

\section*{CHAPTER 6}

\section*{The commutator estimate and application to dynamics}

We continue here our study of the modulated energy \(\mathrm{F}_{N}\) of Chapter 4, and make a detour through the study of dynamics of Coulomb and Riesz systems, in particular to the question of deriving mean-field limits for dynamics of the type (1.1.7), (1.1.8) (with possibly \(\beta=\infty\) ) via the modulated energy method.

At the core of the method is a functional inequality on \(\mathrm{F}_{N}\) that we call a commutator estimate, and which will also be important in Chapter 9 for studying fluctuations of Coulomb gases.

We start by presenting the functional inequality in Section 6.1, and then turn to the dynamics in Section 6.2. Again we consider throughout the interaction range (2.0.1).

\subsection*{6.1. The functional inequality}

For the questions mentioned above (dynamics, fluctuations), we need to consider how \(\mathrm{F}_{N}\) varies when the points are transported by a perturbation of identity \(\Phi_{t}:=I+t v(x)\), while \(\mu\) is pushed-forward by the same map \(\Phi_{t}\). We easily observe that
\[
\begin{aligned}
\left.\frac{d}{d t}\right|_{t=0} \mathrm{~F}_{N}\left((I+t v)^{\oplus N}\right. & \left.\left(X_{N}\right),(I+t v) \# \mu\right) \\
& =\frac{1}{2} \int_{\left(\mathbb{R}^{d}\right)^{2} \backslash \Delta}(v(x)-v(y)) \cdot \nabla \mathrm{g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu\right)^{\otimes 2}(x, y),
\end{aligned}
\]
where \((I+t v)^{\oplus N}\left(X_{N}\right)=\left(x_{1}+t v\left(x_{1}\right), \ldots, x_{N}+t v\left(x_{N}\right)\right)\). More generally, for any \(n \geq 1\),
\[
\left.\frac{d^{n}}{d t^{n}}\right|_{t=0} \mathrm{~F}_{N}\left((I+t v)^{\oplus N}\left(X_{N}\right),(I+t v) \# \mu\right)=\mathrm{A}_{n}\left(X_{N}, \mu, v\right),
\]
where we let
\[
\mathrm{A}_{n}\left(X_{N}, \mu, v\right):=\frac{1}{2} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{2} \backslash \triangle} \nabla^{\otimes n} \mathrm{~g}(x-y):(v(x)-v(y))^{\otimes n} d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu\right)^{\otimes 2}(x, y),
\]
where : denotes the inner product between the tensors. We will discuss the control of such next order quantities in Section 6.1.3 below.

The functional inequality we were referring to shows that \(\mathrm{A}_{1}\), the first variation of \(\mathrm{F}_{N}\) along the transport by a Lipschitz vector field \(v\) is controlled by \(\mathrm{F}_{N}\) itself. It first appeared in [Ser20b] after a partial result in [Due16]. It was then recognized in [Ros20] that it could be seen as a commutator estimate and thanks to this point of view it was generalized in [NRS22] to a broader class of interactions. We now present the sharp version of the estimate as obtained in [RS24c]. The notation used is that of Section 4.5, in particular \(\mathrm{F}_{N}^{\Omega}\) corresponds to the modulated energy localized in a subset \(\Omega\). The estimate is localized in the sense that if the vector field \(v\) is localized in \(\Omega\), say a small region of \(\mathbb{R}^{\mathrm{d}}\), then the variation of energy is bounded in terms of the localized energy \(\mathrm{F}_{N}^{\Omega}\) only. This is unlike typical commutator
estimates found in the harmonic analysis or PDE literature, and it will be essential for the analysis of fluctuations of Coulomb/Riesz gases at mesoscales.

Theorem 6.1 (Sharp commutator estimate). There exists a constant \(C>0\) depending only d and s such that the following holds. Let \(\mu \in L^{\infty}\left(\mathbb{R}^{\mathrm{d}}\right)\) be a probability density satisfying (4.1.1). Let \(v: \mathbb{R}^{\mathrm{d}} \rightarrow \mathbb{R}^{\mathrm{d}}\) be a Lipschitz vector field and \(\Omega\) be a closed set containing a \(3 \lambda\)-neighborhood of \(\operatorname{supp} \nabla v\) where \(\lambda=\left(N\|\mu\|_{L^{\infty}}\right)^{-1 / \mathrm{d}}<1 .^{1}\) For any pairwise distinct configuration \(X_{N} \in\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\), it holds that
\[
\begin{aligned}
\mid \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{2} \backslash \triangle}(v(x)- & v(y)) \cdot \nabla \mathrm{g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu\right)^{\otimes 2}(x, y) \mid \\
& \leq C\|\nabla v\|_{L^{\infty}}\left(\mathrm{F}_{N}^{\Omega}\left(X_{N}, \mu\right)-\# I_{\Omega}\left(\frac{\log \lambda}{2}\right) \mathbf{1}_{\mathrm{s}=0}+C\|\mu\|_{L^{\infty}}^{\frac{\mathrm{s}}{\mathrm{~d}}} \# I_{\Omega} N^{\frac{\mathrm{s}}{\mathrm{~d}}}\right),
\end{aligned}
\]
where \(\mathrm{F}_{N}^{\Omega}\) is as in (4.5.2).
In a first pass, the reader may simply take \(\Omega=\mathbb{R}^{\mathrm{d}}\) and \(\mathrm{F}_{N}^{\Omega}=\mathrm{F}_{N}\), which will suffice for the dynamics.

As seen in [NRS22], (6.1.4) can be seen as a commutator estimate, because, letting \(f=\sum_{i=1}^{N} \delta_{x_{i}}-N \mu\) and ignoring the excision of the diagonal, we may rewrite the integral in the left-hand side of (6.1.4) as
\[
\int v \cdot \nabla(\mathrm{~g} * f)-\mathrm{g} *(\operatorname{div}(v f))=\left\langle f,\left[v, \frac{\nabla}{(-\Delta)^{\frac{\mathrm{d}-\mathrm{s}}{2}}}\right] f\right\rangle_{L^{2}} .
\]
Although commutators of this type have been studied in the harmonic analysis literature (see [SSS19] and references therein), the estimates there only apply to divergence-free vector fields, are not localizable, and do not quite provide what we need. In [NRS22], this general commutator point of view was exploited and a proof that covers more general interactions g that have singularities of Riesz type (but without being necessarily exactly the Riesz kernel) for any \(\mathrm{s} \in[0, \mathrm{~d})\), was provided.

Here, we give the simplest proof, which works when considering all the exact Riesz kernels (2.0.1).
6.1.1. Proof outline. The proof relies crucially on the electric formulation in extended space (we use the same notation as in Section 4.1.3) and the notion of stress-energy tensor, a standard notion in mechanics and calculus of variations. [?]

Definition 6.1 (Stress-energy tensor). Given two (regular enough) distributions \(f\) and \(w\), we define the cross stress-energy tensor as
\[
\left[\nabla h^{f}, \nabla h^{w}\right]_{i j}:=|y|^{\gamma}\left(\partial_{i} h^{f} \partial_{j} h^{w}+\partial_{j} h^{f} \partial_{i} h^{w}-\nabla h^{f} \cdot \nabla h^{w} \delta_{i j}\right),
\]
where \(\delta_{i j}\) is the Kronecker symbol and \(h^{f}=\mathrm{g} * f\) is naturally extended to \(\mathbb{R}^{\mathrm{d}+\mathrm{k}}=\{(x, y), x \in\) \(\left.\mathbb{R}^{\mathrm{d}}, y \in \mathbb{R}\right\}\) if \(\mathrm{k}=1\).

\footnotetext{
\({ }^{1}\) In [RS24c], we present a slightly more precise version where the definition of \(\lambda\) is instead \(\left(N\|\mu\|_{L^{\infty}(\Omega)}\right)^{-1 / \mathrm{d}}\).
}

Strictly speaking, the stress-energy tensor associated to the potential \(h^{f}\) (naturally extended to a function on \(\mathbb{R}^{\mathrm{d}+\mathrm{k}}\) ) is the quantity \(\left[\nabla h^{f}, \nabla h^{f}\right]\), but it is convenient, as in [Ser20b], to view it as a bilinear function.

Our interest in the stress-energy tensor stems from the relation
\[
\operatorname{div}\left[\nabla h^{f}, \nabla h^{f}\right]=\nabla h^{f} \operatorname{div}\left(|y|^{\gamma} \nabla h^{f}\right)=-\mathrm{c}_{\mathrm{d}, \mathrm{~s}} \nabla h^{f} f,
\]
which is true by direct computation if \(f\) is sufficiently regular. Here the divergence of the tensor is a vector, whose components are equal to the divergence of the rows/columns of the tensor. This way, nonlinear terms of the form \(\nabla h^{f} f\) can be rewritten in divergence form. Moreover by definition (6.1.5), the term \(\left[\nabla h^{f}, \nabla h^{f}\right]\) is pointwise controlled by the energy density:
\[
\left|\left[\nabla h^{f}, \nabla h^{f}\right]\right| \leq|y|^{\gamma}\left|\nabla h^{f}\right|^{2} .
\]

Arguing formally, if one neglects the issue of the diagonal terms in both sides of (6.1.4), after desymmetrizing the left-hand side of (6.1.4) and using that g is even, one can rewrite it as
\[
\iint_{\triangle^{c}} v(x) \cdot \nabla \mathrm{g}(x-y) d f(x) d f(y)-\iint_{\triangle^{c}} v(y) \cdot \nabla \mathrm{g}(x-y) d f(x) d f(y)=2 \int_{\mathbb{R}^{\mathrm{d}}} v \cdot \nabla h^{f} d f,
\]
with \(f=\sum_{i=1}^{N} \delta_{x_{i}}-1\). Using (6.1.6) and an integration by parts, this can be reinterpreted as \(\frac{2}{c_{\mathrm{d}, \mathrm{s}}} \int \nabla v:\left[\nabla h^{f}, \nabla h^{f}\right]\), and thanks to the pointwise control (6.1.7), we have bounded the left-hand side of (6.1.4) as follows:
\[
\iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}}(v(x)-v(y)) \cdot \nabla \mathrm{g}(x-y) d f(x) d f(y) \leq C\|\nabla v\|_{L^{\infty}} \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}}|y|^{\gamma}\left|\nabla h^{f}\right|^{2},
\]
where, in view of (4.1.29), we formally recognize in the right-hand side the electric rewriting of \(\mathrm{F}_{N}\left(X_{N}, \mu\right)\). Of course, the main problem is that this neglects the issue of the diagonal, and that the estimate needs to be properly renormalized on both sides. The truncation method presented in Chapter 4, as well as all the properties demonstrated there, provide the right tool to do it. More specifically, the key is to take the point-dependent truncation parameters \(\mathrm{r}_{i}\) (minimal distances) as defined in (4.2.13) and to apply (6.1.8) to \(f=\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\mathrm{r}_{i}\right)}-N \mu\) instead. Then, the right-hand side equals \(\int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}}|y|^{\gamma}\left|\nabla h_{N, \mathrm{r}}\right|^{2}\), which, crucially, we are able to control by \(\mathrm{F}_{N}\) itself (without needing to substract off a renormalization term!) thanks to (4.2.15). Then, what remains to be done, which is the most delicate part of the proof, is to evaluate the renormalization error of the left-hand side of (6.1.8) (i.e. the error made when replacing \(\sum_{i=1}^{N} \delta_{x_{i}}\) by \(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\mathrm{r}_{i}\right)}\) ) in terms of the \(\mathrm{r}_{i}\) and \(\sum_{i} \mathrm{~g}\left(\mathrm{r}_{i}\right)\), which we also control thanks to (4.2.14).

To make this strategy rigorous, let us start by reformulating a useful identity from [Ser20b, Lemma 4.3].

Lemma 6.2. Let \(v: \mathbb{R}^{\mathrm{d}} \rightarrow \mathbb{R}^{\mathrm{d}}\) be a Lipschitz vector field. Let us extend it trivially into a vector-field on \(\mathbb{R}^{\mathrm{d}+\mathrm{k}}\), still denoted v, by letting it depend only on the first d coordinates, and have vanishing last component (we note that the extension has the same Lipschitz norm as the original vector field). For any test functions \(f\) and \(w\) in the Schwartz class of \(\mathbb{R}^{\mathrm{d}}\), it holds that
\[
\int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{2}}(v(x)-v(y)) \cdot \nabla \mathrm{g}(x-y) d f(x) d w(y)=\frac{1}{\mathrm{c}_{\mathrm{d}, \mathrm{~s}}} \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} \nabla v:\left[\nabla h^{f}, \nabla h^{w}\right] .
\]

Applying (6.1.9) to \(w=f\) and desymmetrizing the left-hand side, we obtain
\[
\int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} \nabla v:\left[\nabla h^{f}, \nabla h^{f}\right]=2 \mathrm{c}_{\mathrm{d}, \mathrm{~s}} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{2}} v(x) \cdot \nabla \mathrm{g}(x-y) d f(x) d f(y)
\]
where the right-hand side also equals \(2 \mathrm{c}_{\mathrm{d}, \mathrm{s}} \int_{\mathbb{R}^{\mathrm{d}}} v \cdot \nabla h^{f} d f\) by definition of \(h^{f}\). Hence, we have obtained the rigorous version of the claimed relation (6.1.6).
6.1.2. Proof of Theorem 6.1. First, we may assume that the points of \(X_{N}\) are pairwise distinct, otherwise the right-hand side is \(+\infty\). Let us consider \(\vec{\eta}\) such that for every \(i, \eta_{i} \leq \mathrm{r}_{i}\). Let
\[
h_{N}^{i}(x):=h_{N}(x)-\mathrm{g}\left(x-x_{i}\right),
\]
be the potential in \(\mathbb{R}^{\mathrm{d}}\) generated by the configuration with \(x_{i}\) removed and \(\mu\), naturally extended to \(\mathbb{R}^{\mathrm{d}+\mathrm{k}}\), and observe in view of (4.1.20) that if the balls \(\left\{B\left(x_{i}, \eta_{i}\right)\right\}_{i=1}^{N}\) are pairwise disjoint, then
\[
\nabla h_{N, \vec{\eta}}=\nabla h_{N}^{i}+\nabla \mathrm{g}_{\eta_{i}}= \begin{cases}\nabla h_{N} & \text { outside } \cup_{i=1}^{N} B\left(x_{i}, \eta_{i}\right) \\ \nabla h_{N}^{i} & \text { in } B\left(x_{i}, \eta_{i}\right) .\end{cases}
\]
From this property, it follows that
\[
\int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}}|y|^{\gamma}\left|\nabla h_{N, \vec{\eta}}\right|^{2}=\int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}} \backslash \cup_{i} B\left(x_{i}, \eta_{i}\right)}|y|^{\gamma}\left|\nabla h_{N}\right|^{2}+\sum_{i=1}^{N} \int_{B\left(x_{i}, \eta_{i}\right)}|y|^{\gamma}\left|\nabla h_{N}^{i}\right|^{2} .
\]

We now turn to the proof of the estimate (6.1.4).
Step 1. Rewriting the left-hand side. Desymmetrize the left-hand side of (6.1.4), we may rewrite it as
\[
\begin{aligned}
I:= & \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{2} \backslash \triangle}(v(x)-v(y)) \cdot \nabla \mathrm{g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu\right)^{\otimes 2}(x, y) \\
& =2 \sum_{i=1}^{N} \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} v\left(x_{i}\right) \cdot \nabla \mathrm{g}\left(x_{i}-x\right) d\left(\sum_{j \neq i} \delta_{x_{j}}-N \mu\right)(x) \\
& -2 N \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} v(x) \cdot \nabla \mathrm{g}(x-y) d \mu(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu\right)(y) \\
& =2 \sum_{i=1}^{N} v\left(x_{i}\right) \cdot \nabla h_{N}^{i}\left(x_{i}\right)-2 N \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} v \cdot \nabla h_{N} d \mu .
\end{aligned}
\]
Using (6.1.12) and \(h_{N}=h_{N, \vec{\eta}}+\sum_{i=1}^{N} \mathrm{f}_{\eta_{i}}\left(\cdot-x_{i}\right)\), we next decompose \(I\) as Term \({ }_{1}+\) Term \(_{2}+\) \(\mathrm{Term}_{3}\), where
\[
\operatorname{Term}_{1}:=2 \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} v \cdot \nabla h_{N, \vec{\eta}} d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\eta_{i}\right)}-N \mu\right),
\]
\[
\begin{aligned}
& 6) \quad \operatorname{Term}_{2}:=2 \sum_{i=1}^{N} \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}}\left(v\left(x_{i}\right)-v\right) \cdot \nabla h_{N}^{i} d \delta_{x_{i}}^{\left(\eta_{i}\right)} \\
& +2 \sum_{i=1}^{N} \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}}\left(v\left(x_{i}\right)-v\right) \cdot \nabla \mathrm{g}_{\eta_{i}}\left(\cdot-x_{i}\right) d \delta_{x_{i}}^{\left(\eta_{i}\right)}+2 N \sum_{i=1}^{N} \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}}\left(v\left(x_{i}\right)-v\right) \cdot \nabla \mathrm{f}_{\eta_{i}}\left(\cdot-x_{i}\right) d \mu
\end{aligned}
\]
and
\[
\begin{aligned}
\operatorname{Term}_{3}:=2 \sum_{i=1}^{N} \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} v\left(x_{i}\right) \cdot \nabla h_{N}^{i} d\left(\delta_{x_{i}}-\delta_{x_{i}}^{\left(\eta_{i}\right)}\right) & -2 \sum_{i=1}^{N} \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} v\left(x_{i}\right) \cdot \nabla \mathrm{g}_{\eta_{i}}\left(\cdot-x_{i}\right) d \delta_{x_{i}}^{\left(\eta_{i}\right)} \\
& -2 N \sum_{i=1}^{N} \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} v\left(x_{i}\right) \cdot \nabla \mathrm{f}_{\eta_{i}}\left(\cdot-x_{i}\right) d \mu
\end{aligned}
\]

Step 2. Showing that \(\mathrm{Term}_{3}=0\). By definition (6.1.11) of \(h_{N}^{i}\), we may write
\[
\begin{aligned}
\operatorname{Term}_{3}= & 2 \sum_{i=1}^{N} \sum_{j \neq i} \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} v\left(x_{i}\right) \cdot \nabla \mathrm{g}\left(\cdot-x_{j}\right) d\left(\delta_{x_{i}}-\delta_{x_{i}}^{\left(\eta_{i}\right)}\right) \\
& \quad-2 N \sum_{i=1}^{N} \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} v\left(x_{i}\right) \cdot \nabla \mathrm{g}(\cdot-y) d \mu(y) d\left(\delta_{x_{i}}-\delta_{x_{i}}^{\left(\eta_{i}\right)}\right) \\
& -2 \sum_{i=1}^{N} \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} v\left(x_{i}\right) \cdot \nabla \mathrm{g}_{\eta_{i}}\left(\cdot-x_{i}\right) d \delta_{x_{i}}^{\left(\eta_{i}\right)}-2 N \sum_{i=1}^{N} \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} v\left(x_{i}\right) \cdot \nabla \mathrm{f}_{\eta_{i}}\left(\cdot-x_{i}\right) d \mu .
\end{aligned}
\]
Thanks to (4.1.23) and (4.1.18), we have for \(i \neq j\),
\[
\int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} \nabla \mathrm{~g}\left(\cdot-x_{j}\right) d\left(\delta_{x_{i}}-\delta_{x_{i}}^{\left(\eta_{i}\right)}\right)=\nabla \mathrm{g}\left(x_{i}-x_{j}\right)-\nabla \mathrm{g}_{\eta_{i}}\left(x_{i}-x_{j}\right)=\nabla \mathrm{f}_{\eta_{i}}\left(x_{i}-x_{j}\right) .
\]
The right-hand side vanishes because \(\left|x_{i}-x_{j}\right|>\eta_{i}\) for \(j \neq i\) (by assumption that \(\eta_{i} \leq \mathbf{r}_{i}\) ) and \(\mathrm{f}_{\eta_{i}}\) vanishes outside of \(B\left(0, \eta_{i}\right)\). Thus, the first line of (6.1.18) vanishes. By the same reasoning, the second line of (6.1.18) equals
\[
-2 N \sum_{i=1}^{N} \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} v\left(x_{i}\right) \cdot \nabla \mathrm{f}_{\eta_{i}}\left(x_{i}-y\right) d \mu(y),
\]
thus it cancels with the last term on the third line of (6.1.18). It remains to show that for every \(i\),
\[
\int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} v\left(x_{i}\right) \cdot \nabla \mathrm{g}_{\eta_{i}}\left(\cdot-x_{i}\right) d \delta_{x_{i}}^{\left(\eta_{i}\right)}=0
\]
This is true because by definition (4.1.21) and (6.1.6),
\[
\begin{aligned}
\nabla \mathrm{g}_{\eta_{i}}\left(\cdot-x_{i}\right) \delta_{x_{i}}^{\left(\eta_{i}\right)} & =-\frac{1}{\mathrm{c}_{\mathrm{d}, \mathrm{~s}}} \nabla \mathrm{~g}_{\eta_{i}}\left(\cdot-x_{i}\right) \operatorname{div}\left(|y|^{\gamma} \nabla \mathrm{g}_{\eta_{i}}\left(\cdot-x_{i}\right)\right) \\
& =-\frac{1}{2 \mathrm{c}_{\mathrm{d}, \mathrm{~s}}} \operatorname{div}\left[\nabla \mathrm{~g}_{\eta_{i}}\left(\cdot-x_{i}\right), \nabla \mathrm{g}_{\eta_{i}}\left(\cdot-x_{i}\right)\right] .
\end{aligned}
\]

Step 3. Estimating Term \({ }_{1}\). Using Lemma 6.2 and that \(\operatorname{supp} \nabla v \subset \Omega\), we rewrite \(\mathrm{Term}_{1}\) as
\[
\operatorname{Term}_{1}=\int_{\Omega \times \mathbb{R}^{k}} \nabla v:\left[\nabla h_{N, \vec{\eta}}, \nabla h_{N, \vec{\eta}}\right],
\]
where we use again the definition (6.1.5). It follows now from the pointwise bound (6.1.7) that
\[
\mid \text { Term }\left._{1}\left|\leq C\|\nabla v\|_{L^{\infty}} \int_{\Omega \times \mathbb{R}^{k}}\right| y\right|^{\gamma}\left|\nabla h_{N, \vec{\eta}}\right|^{2} .
\]

Step 4. Estimating Term \({ }_{2}\). Note that if \(i\) is such that \(\operatorname{dist}\left(x_{i}, \operatorname{supp} \nabla v\right)>\lambda\), the corresponding terms in Term \({ }_{2}\) vanish. For the remaining \(i\), using the mean-value theorem on \(v-v\left(x_{i}\right)\) and the explicit form of the probability measure \(\delta_{x_{j}}^{\left(\eta_{j}\right)}\) given after Definition 4.6, we see that
\[
\begin{aligned}
2 \sum_{i=1}^{N} \mid \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}}\left(v\left(x_{i}\right)\right. & -v) \cdot \nabla h_{N}^{i} d \delta_{x_{i}}^{\left(\eta_{i}\right)} \mid \\
& \leq C\|\nabla v\|_{L^{\infty}} \sum_{i, \operatorname{dist}\left(x_{i}, \operatorname{supp} \nabla v\right) \leq \lambda} \eta_{i}^{-\mathrm{s}} \int_{\partial B\left(x_{i}, \eta_{i}\right)}|y|^{\gamma}\left|\nabla h_{N}^{i}\right| d \mathcal{H}^{\mathrm{d}+\mathrm{k}-1},
\end{aligned}
\]
where \(\partial B\left(x_{i}, \eta_{i}\right)\) is the sphere in \(\mathbb{R}^{\mathrm{d}+\mathrm{k}}\) and \(\mathcal{H}^{\mathrm{d}+\mathrm{k}-1}\) is the Hausdorff measure. Similarly,
\[
2 \sum_{i=1}^{N}\left|\int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}}\left(v-v\left(x_{i}\right)\right) \cdot \nabla \mathrm{g}_{\eta_{i}}\left(\cdot-x_{i}\right) d \delta_{x_{i}}^{\left(\eta_{i}\right)}\right| \leq C\|\nabla v\|_{L^{\infty}} \sum_{i, \operatorname{dist}\left(x_{i}, \operatorname{supp} \nabla v\right) \leq \lambda} \eta_{i}^{-\mathrm{s}} .
\]
Finally, recalling that \(\mathrm{f}_{\eta}\) is supported in \(B(0, \eta)\), we have
\[
2 \sum_{i=1}^{N}\left|\int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}}\left(v-v\left(x_{i}\right)\right) \cdot \nabla \mathrm{f}_{\eta_{i}}\left(\cdot-x_{i}\right) d \mu\right| \leq C\|\nabla v\|_{L^{\infty}}\|\mu\|_{L^{\infty}} \sum_{i, \operatorname{dist}\left(x_{i}, \operatorname{supp} \nabla v\right) \leq \lambda} \eta_{i}^{\mathrm{d}-\mathrm{s}} .
\]
Combining (6.1.25), (6.1.26), (6.1.27) yields
\[
\begin{aligned}
& 1.28) \quad\left|\operatorname{Term}_{2}\right| \\
& \leq C\|\nabla v\|_{L^{\infty}} \sum_{i, \operatorname{dist}\left(x_{i}, \operatorname{supp} \nabla v\right) \leq \lambda}\left(\eta_{i}^{-\mathrm{s}}+N\|\mu\|_{L^{\infty}} \eta_{i}^{\mathrm{d}-\mathrm{s}}+\eta_{i}^{-\mathrm{s}} \int_{\partial B\left(x_{i}, \eta_{i}\right)}|y|^{\gamma}\left|\nabla h_{N}^{i}\right| d \mathcal{H}^{\mathrm{d}+\mathrm{k}-1}\right) .
\end{aligned}
\]

Step 5. Conclusion. Combining the estimates (6.1.24) and (6.1.28), we have found that there exists a constant \(C>0\) depending only on \(\mathrm{d}, \mathrm{s}\), such that for every choice of \(\vec{\eta}\) satisfying \(\eta_{i} \leq \mathrm{r}_{i}\), we have
\[
\begin{aligned}
|I| & \leq C\|\nabla v\|_{L^{\infty}}\left[\int_{\Omega \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|\nabla h_{N, \vec{\eta}}\right|^{2}\right. \\
& \left.+\sum_{i, \operatorname{dist}\left(x_{i}, \operatorname{supp} \nabla v\right) \leq \lambda}\left(\eta_{i}^{-\mathrm{s}}+N\|\mu\|_{L^{\infty}} \eta_{i}^{\mathrm{d}-\mathrm{s}}+\eta_{i}^{-\mathrm{s}} \int_{\partial B\left(x_{i}, \eta_{i}\right)}|y|^{\gamma}\left|\nabla h_{N}^{i}\right| d \mathcal{H}^{\mathrm{d}+\mathrm{k}-1}\right)\right]
\end{aligned}
\]
For each \(t \in\left[\frac{1}{2}, 1\right]\), we apply this relation with \(\eta_{i}=\operatorname{tr}_{i}\) and then average both sides of the resulting inequality over \(t \in\left[\frac{1}{2}, 1\right]\). The average of the last term on the right-hand side
becomes
\[
\leq C \sum_{i, \operatorname{dist}\left(x_{i}, \operatorname{supp} \nabla v\right) \leq \lambda} \mathrm{r}_{i}^{-\mathrm{s}-1} \int_{B\left(x_{i}, \mathrm{r}_{i}\right)}|y|^{\gamma}\left|\nabla h_{N}^{i}\right| .
\]
Applying Cauchy-Schwarz's inequality, we can also estimate
\[
\int_{B\left(x_{i}, \mathrm{r}_{i}\right)}|y|^{\gamma}\left|\nabla h_{N}^{i}\right| \leq\left(\int_{B\left(x_{i}, \mathrm{r}_{i}\right)}|y|^{\gamma}\left|\nabla h_{N}^{i}\right|^{2}\right)^{\frac{1}{2}}\left(\int_{B\left(0, \mathrm{r}_{i}\right)}|y|^{\gamma}\right)^{\frac{1}{2}} .
\]
Since \(\gamma>-1\) the last integral is convergent and bounded by \(C \mathrm{r}_{i}^{\mathrm{d}+1+\gamma}\) if \(\mathrm{k}=1\) or \(C \mathrm{r}_{i}^{\mathrm{d}}\) otherwise, which is always \(C r_{i}^{\mathbf{s}+2}\) by (2.2.4). Using (6.1.13) and Cauchy-Schwarz inequality, the average of the last term on the right-hand side of (6.1.29) is thus bounded by
\[
\begin{aligned}
& C \sum_{i, \operatorname{dist}\left(x_{i}, \operatorname{supp} \nabla v\right) \leq \lambda} \mathrm{r}_{i}^{-\frac{\mathrm{s}}{2}}\left(\int_{B\left(x_{i}, \mathrm{r}_{i}\right)}|y|^{\gamma}\left|\nabla h_{N}^{i}\right|^{2}\right)^{\frac{1}{2}} \\
& \leq C\left(\sum_{i, \operatorname{dist}\left(x_{i}, \operatorname{supp} \nabla v\right) \leq \lambda} \mathrm{r}_{i}^{-\mathrm{s}}\right)^{\frac{1}{2}}\left(\int_{\Omega \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|\nabla h_{N, \mathrm{r}}\right|^{2}\right)^{\frac{1}{2}} \\
& \leq C\left(\sum_{i, \operatorname{dist}\left(x_{i}, \operatorname{supp} \nabla v\right) \leq \lambda} \mathrm{r}_{i}^{-\mathrm{s}}+\int_{\Omega \times \mathbb{R}^{k}}|y|^{\gamma}\left|\nabla h_{N, \mathrm{r}}\right|^{2}\right) .
\end{aligned}
\]
Inserting this estimate into (6.1.29), we obtain, after averaging over \(t \in\left[\frac{1}{2}, 1\right]\),
\[
\begin{aligned}
|I| \leq C\|\nabla v\|_{L^{\infty}}\left(f_{t \in\left[\frac{1}{2}, 1\right]}\right. & \int_{\Omega \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|\nabla h_{N, t \mathrm{r}}\right|^{2}(x) d x+\int_{\Omega \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|\nabla h_{N, \mathrm{r}}\right|^{2} \\
& \left.+\sum_{i, \operatorname{dist}\left(x_{i}, \operatorname{supp} \nabla v\right) \leq \lambda} \mathrm{r}_{i}^{-\mathrm{s}}+N\|\mu\|_{L^{\infty}} \sum_{i, \operatorname{dist}\left(x_{i}, \operatorname{supp} \nabla v\right) \leq \lambda} \mathrm{r}_{i}^{\mathrm{d}-\mathrm{s}}\right) .
\end{aligned}
\]
Recall from the statement of the proposition that \(\Omega\) contains a closed \(3 \lambda\)-neighborhood of \(\operatorname{supp} \nabla v\), so that the condition \(\operatorname{dist}\left(x_{i}, \operatorname{supp} \nabla v\right) \leq \lambda\) implies \(x_{i} \in \Omega\) and \(\operatorname{dist}\left(x_{i}, \partial \Omega\right) \geq 2 \lambda\), thus for such points we have \(\mathrm{r}_{i}=\tilde{\mathrm{r}}_{i}\) in the notation (4.5.1). Using the estimates (4.5.4), (4.5.5) on the right-hand side of (6.1.33) and recalling \(\mathrm{r}_{i} \leq \lambda \leq\left(\|\mu\|_{L^{\infty}} N\right)^{-\frac{1}{\mathrm{~d}}}\), we conclude that
\[
|I| \leq C\|\nabla v\|_{L^{\infty}}\left(\mathrm{F}_{N}^{\Omega}\left(X_{N}, \mu\right)-\left(\frac{\# I_{\Omega} \log \lambda}{2}\right) \mathbf{1}_{\mathrm{s}=0}+C\|\mu\|_{L^{\infty}}^{\frac{\mathrm{s}}{\mathrm{~d}}} \# I_{\Omega} N^{\frac{\mathrm{s}}{\mathrm{~d}}}\right),
\]
which completes the proof.
6.1.3. Next order commutator estimates. In the study of fluctuations in Chapter 10, we will need a second order version of the commutator estimate, controlling (6.1.2) with \(n=2\) instead of (6.1.1), in a localizable way. This was first done in [LS18] in the two-dimensional Coulomb case, also subsequently in a nonlocalized way in [Ros20], and then revisited in [Ser20b] in the Coulomb case, but the estimate is only sharp in the case \(\mathrm{d}=2, \mathrm{~s}=0\). In [NRS22], second order commutator estimates were also proven for all the Riesz cases, with suboptimal error terms. The proof relied on commutator estimates. Finally, estimates for all order \(n\), with sharp error terms and which are localizable are obtained in [RS24c].

We now state the result from [RS24c] valid for all (2.0.1), and refer the reader to that paper for the proof, which is considerably more involved than that of Theorem 6.1.

Theorem 6.2 (Sharp next-order commutator estimates [RS24c]). Let \(\mu\) be a probability measure with a bounded density, satisfying (4.1.1). Assume that \(v: \mathbb{R}^{\mathrm{d}} \rightarrow \mathbb{R}^{\mathrm{d}}\) is smooth, that \(\Omega^{\prime}\) is a ball of radius \(\ell\) containing a \(2 \lambda\)-neighboorhood of the support of \(\nabla v\) and \(\Omega\) contains a 5ட-neighborhood of \(\Omega^{\prime}\), where \(\ell>2 \lambda\). For any \(n \geq 2\), we have for \(N\) small enough,
\[
\begin{aligned}
& 35) \quad\left|\mathrm{A}_{n}\left(X_{N}, \mu, v\right)\right| \\
& \leq C\left(\sum_{p=0}^{n}\left(\ell\left\|\nabla^{2} v\right\|_{L^{\infty}}\right)^{p} \sum_{\substack{1 \leq c_{1}, \ldots, c_{n-p} \\
c_{i} \text { integer } \\
c_{1}+\cdots+c_{n-p} \leq 2 n}} \lambda^{-(n-p)+\sum_{k=1}^{p} c_{n-k}}\left\|\nabla^{\otimes c_{1}} v\right\|_{L^{\infty}} \cdots\left\|\nabla^{\otimes c_{n-p}} v\right\|_{L^{\infty}}\right) \\
& \times\left(\mathrm{F}_{N}^{\Omega}\left(X_{N}, \mu\right)+\# I_{\Omega} \frac{\log \left(N\|\mu\|_{L^{\infty}}\right)}{2 \mathrm{~d}} \mathbf{1}_{\mathrm{s}=0}+C \# I_{\Omega}\|\mu\|_{L^{\infty}}^{\frac{\mathrm{s}}{\mathrm{~d}}} N^{\frac{\mathrm{s}}{\mathrm{~d}}}\right) .
\end{aligned}
\]
where \(C>0\) depends only on d, s and \(n\).
The factor in front of the energy has the natural scaling in \(\ell\). For instance, in a typical situation of application, \(\left\|\nabla^{m} v\right\|_{L^{\infty}} \leq M \ell^{-m}\), where \(\ell\) is the lengthscale of variation of \(v\). In that situation, using that \(\ell \geq \lambda\), the theorem yields
\[
\left|\mathrm{A}_{n}\left(X_{N}, \mu, v\right)\right| \leq C \ell^{-n}\left(\mathrm{~F}_{N}^{\Omega}\left(X_{N}, \mu\right)+\# I_{\Omega} \frac{\log \left(N\|\mu\|_{L^{\infty}}\right)}{2 \mathrm{~d}} \mathbf{1}_{\mathrm{s}=0}+C \# I_{\Omega}\|\mu\|_{L^{\infty}}^{\frac{\mathrm{s}}{\mathrm{~d}}} N^{\frac{\mathrm{s}}{\mathrm{~d}}}\right),
\]
where \(C\) depends on \(M\).
We may note that for the one-dimensional Coulomb case, it is immediate from the definition (6.1.3) that \(\mathrm{A}_{2} \equiv 0\), since \(\mathrm{g}^{\prime \prime}(x-y)=\delta_{0}(x-y)\).

\subsection*{6.2. Application to dynamics}
6.2.1. Mean-field limits. As mentioned above, the commutator estimate has found two important applications, one is to central limit theorems for fluctuations in Coulomb gases, which we will see in Chapter 9 and 10, one is to dynamics, via the modulated energy method.

The question of proving mean-field limits for interacting systems is a classical one in statistical physics, and has attracted much attention in mathematics. We refer the reader to the surveys [CD22, Jab14, JW17, Gol22] and references therein.

The question is to understand the limit as \(N \rightarrow \infty\) of the empirical measure
\[
\mu_{N}^{t}:=\frac{1}{N} \sum_{i=1}^{N} \delta_{x_{i}^{t}}
\]
associated to a solution \(X_{N}^{t}:=\left(x_{1}^{t}, \ldots, x_{N}^{t}\right)\) of a system of ODEs of the form
\[
\left\{\begin{array}{l}
\dot{x}_{i}=-\frac{1}{N} \mathbb{M} \nabla_{x_{i}} \mathcal{H}_{N}\left(x_{1}, \ldots, x_{N}\right), \quad i=1, \ldots, N \\
x_{i}(0)=x_{i}^{0}
\end{array}\right.
\]
Here \(\mathbb{M}\) is a fixed matrix that satisfies \(\langle\mathbb{M} \xi, \xi\rangle \geq 0\). The case \(\mathbb{M}=I\) corresponds to the gradient-flow dynamics. The case where \(\mathbb{M}\) is antisymmetric corresponds to conservative dynamics, including for instance the important "point-vortex system" in fluids. The energy \(\mathcal{H}_{N}\)
is of the form (1.1.1) but for possibly general interaction potential g (more general evolutions are also considered). Studying the same evolutions with added noise or diffusion
\[
d x_{i}=-\frac{1}{N} \nabla_{x_{i}} \mathcal{H}_{N}\left(x_{1}, \ldots, x_{N}\right) d t+\sqrt{\frac{2}{\theta}} d W_{i},
\]
or
\[
d x_{i}=-\frac{1}{N} \mathbb{M} \nabla_{x_{i}} \mathcal{H}_{N}\left(x_{1}, \ldots, x_{N}\right) d t+\sqrt{\frac{2}{\theta}} d W_{i},
\]
with \(W_{i}\) being \(N\) independent Brownian motions and \(\theta>0\) an inverse temperature, is also very interesting, as discussed in the introduction.

If the points \(x_{i}^{0}\), which themselves depend on \(N\), are such that \(\mu_{N}^{0}\) converges to some regular measure \(\mu^{0}\), then a formal derivation leads to expecting that for \(t>0, \mu_{N}^{t}\) converges to the solution of the Cauchy problem with initial data \(\mu^{0}\) for the limiting continuity equation
\[
\left.\partial_{t} \mu=\operatorname{div}((\mathbb{M} \nabla \mathrm{g}) * \mu) \mu\right),
\]
or in the case with noise
\[
\left.\partial_{t} \mu=\operatorname{div}((\mathbb{M} \nabla \mathrm{g}) * \mu) \mu\right)+\frac{1}{\theta} \Delta \mu .
\]

Proving the convergence in law of the empirical measure is more or less equivalent (see [CD22]) to proving propagation of chaos (a notion introduced by Kac in kinetic theory). One says that there is propagation of chaos if, when particles are initially distributed according to a probability density \(f_{N}^{0}\left(x_{1}, \ldots, x_{N}\right)\) in a tensorized form
\[
f_{N}^{0}\left(x_{1}, \ldots, x_{N}\right)=\mu^{0}\left(x_{1}\right) \ldots \mu^{0}\left(x_{N}\right),
\]
(in other words, initial particles positions are iid) then at later times, \(f_{N}^{t}\) is approximately in tensorized form \(\mu^{t}\left(x_{1}\right) \ldots \mu^{t}\left(x_{N}\right)\). The same questions also apply to second-order evolutions of the form (1.1.9), which lead to Vlasov-type kinetic equations.

To rigorously establish convergence, various methods have been put forward: classical trajectorial methods [McK67,Szn91] for the case with noise, relative entropy method which works well in the presence of noise (see [JW18, BJS23, BDJ24] and [Lac23], and the related method in [HCR24], for the best results to date), and methods that rely on finding a good metric, such as a Wasserstein distance, to measure the distance from \(\mu_{N}^{t}\) to \(\mu^{t}\) and its time evolution. Such methods have allowed to treat some singular interactions, but not as singular as the Coulomb, let alone super-Coulomb Riesz, interaction, which remained open until recently.

The crucial point is that the modulated energy \(\mathrm{F}_{N}\left(X_{N}, \mu\right)\) acts as a good distance to measure the distance of the empirical measure to the expected limit, or to quantify a weakstrong uniqueness result at the level of the mean-field equation (6.2.5). This modulated energy method was introduced in [Ser17] in the closely related context of dynamics of Ginzburg-Landau vortices in (1.2.4) - (1.2.5). It was then first adapted to the context of Coulomb and Riesz gases in dimension \(\mathrm{d} \leq 2\) in [Due16]. The full Coulomb and Riesz cases with (1.1.2) without noise was finally treated in [Ser20b] thanks to the commutator estimate of Theorem 6.1. It gives quantitative convergence of the empirical measure to the solution of (6.2.5) in modulated energy. Let us state a main result.

Theorem 6.3 (Mean-field convergence for Coulomb and Riesz first order dynamics). Assume \(\mathrm{d}-2 \leq \mathrm{s}<\mathrm{d}\). Assume \(\mu^{0}\) is a probability density satisfying
\[
\int_{\mathbb{R}^{d}}\left|\mathrm{~g}_{-}\right| d \mu^{0}<\infty,
\]
and is such that \(\mu^{t}\), solution of (6.2.5) with initial data \(\mu^{0}\), satisfies on some interval \([0, T]\),
\[
\sup _{t \in[0, T]}\left\|\mu^{t}\right\|_{L^{\infty}}<\infty, \quad \sup _{t \in[0, T]}\left\|\nabla^{\otimes 2} \mathrm{~g} * \mu^{t}\right\|_{L^{\infty}}<\infty,
\]
then, letting \(X_{N}^{t}\) be the solution to (6.2.2), if \(\mathrm{F}_{N}\left(X_{N}^{0}, \mu^{0}\right)+N\left(\frac{\log N}{2 \mathrm{~d}}\right) \mathbf{1}_{\mathrm{s}=0}=o\left(N^{2}\right)\), we have
\[
\frac{1}{N} \sum_{i=1}^{N} \delta_{x_{i}^{t}} \rightharpoonup \mu^{t} \quad \text { for every } t \in[0, T],
\]
with convergence in modulated energy or by Corollary 4.22 in \(H^{-\sigma}\left(\mathbb{R}^{\mathrm{d}}\right)\). More precisely we have that (6.2.14) holds in \([0, T]\).

The condition (6.2.8) boils down to a question of regularity of the solution to (6.2.5) and, if such a regularity is known, can then be reduced to a condition on the initial distribution \(\mu^{0}\). We refer to [Ser20b] for a discussion of the regularity results proven in the literature.

Examining the proof, particularly the last application of Gronwall's lemma that yields (6.2.14), thanks to the fact that the commutator estimate (6.1.4) is made explicit in its \(\mu\) -dependence, we obtain a uniform in time rate of convergence provided \(\int_{0}^{\infty}\left\|\nabla \mathrm{g} * \mu^{s}\right\|_{L^{\infty}} d s<\infty\), i.e. provided the solution \(\mu^{t}\) has sufficient decay as \(t \rightarrow \infty\), which is a purely PDE question. We know how to prove this in the setting of the torus [dCRS23], and also in the case of added diffusion in the sub-Coulomb Riesz case in the whole space [RS23a]. In both instances this strong decay of the solution allows to obtain uniform in time convergence.

The modulated energy method for dynamics was later improved, allowing to treat more general interactions [NRS22], or relaxing assumptions on the regularity of the solution [Ros22, Ros20]. Other applications to dynamics, including quantum dynamics, all relying on the commutator estimate Theorem 6.1, have been given in [HKI21, Ros23, BP23, GP21, Mé23, RS24a].
6.2.2. Weak-strong uniqueness proof. Let us now present the short proof of the weak-strong uniqueness principle for (6.2.5) as it will be a model for the main proof. We focus on the dissipative case \(\mathbb{M}=I\) (the conservative one is an easy adaptation) and on the Coulomb case for simplicity, the Riesz case is the same, using the extension procedure and adding the \(|y|^{\gamma}\) weight.

Let \(\mu_{1}\) and \(\mu_{2}\) be two solutions to (6.2.5) and \(h_{i}=\mathrm{g} * \mu_{i}\) the associated potentials, which solve (2.11). Let us compute
\[
\begin{aligned}
\partial_{t} \int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla\left(h_{1}-h_{2}\right)\right|^{2} & =2 \mathrm{c}_{\mathrm{d}} \int_{\mathbb{R}^{\mathrm{d}}}\left(h_{1}-h_{2}\right) \partial_{t}\left(\mu_{1}-\mu_{2}\right) \\
& =2 \mathrm{c}_{\mathrm{d}} \int_{\mathbb{R}^{\mathrm{d}}}\left(h_{1}-h_{2}\right) \operatorname{div}\left(\mu_{1} \nabla h_{1}-\mu_{2} \nabla h_{2}\right) \\
& =-2 \mathrm{c}_{\mathrm{d}} \int_{\mathbb{R}^{\mathrm{d}}}\left(\nabla h_{1}-\nabla h_{2}\right) \cdot\left(\mu_{1} \nabla h_{1}-\mu_{2} \nabla h_{2}\right) \\
& =-2 \mathrm{c}_{\mathrm{d}} \int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla\left(h_{1}-h_{2}\right)\right|^{2} \mu_{1}-2 \mathrm{c}_{\mathrm{d}} \int_{\mathbb{R}^{\mathrm{d}}} \nabla h_{2} \cdot \nabla\left(h_{1}-h_{2}\right)\left(\mu_{1}-\mu_{2}\right) .
\end{aligned}
\]
In the right-hand side, we recognize from (6.1.6) the divergence of the stress-energy tensor \(\left[\nabla\left(h_{1}-h_{2}\right), \nabla\left(h_{1}-h_{2}\right)\right]\), hence
\[
\partial_{t} \int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla\left(h_{1}-h_{2}\right)\right|^{2} \leq 2 \int_{\mathbb{R}^{\mathrm{d}}} \nabla h_{2} \cdot \operatorname{div}\left[\nabla\left(h_{1}-h_{2}\right), \nabla\left(h_{1}-h_{2}\right)\right]
\]
so, if \(\nabla^{2} h_{2}\) is bounded, we may integrate by parts the right-hand side and bound it pointwise, thanks to (6.1.7), by
\[
2\left\|\nabla^{2} h_{2}\right\|_{L^{\infty}} \int_{\mathbb{R}^{\mathrm{d}}}\left|\left[\nabla\left(h_{1}-h_{2}\right), \nabla\left(h_{1}-h_{2}\right)\right]\right| \leq 2\left\|\nabla^{2} h_{2}\right\|_{L^{\infty}} \int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla\left(h_{1}-h_{2}\right)\right|^{2} .
\]
By Gronwall's lemma, we conclude that
\[
\int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla\left(h^{\mu_{1}^{t}}-h^{\mu_{2}^{t}}\right)\right|^{2} \leq \exp \left(C \int_{0}^{t}\left\|\nabla^{2}\left(\mathrm{~g} * \mu_{2}^{s}\right)\right\|_{L^{\infty}} d s\right) \int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla\left(h^{\mu_{1}^{0}}-h^{\mu_{2}^{0}}\right)\right|^{2} .
\]
Let us recall that \(\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla\left(h^{\mu_{1}^{t}}-h^{\mu_{2}^{t}}\right)\right|^{2}\) can also be rewritten as
\[
\iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d\left(\mu_{1}^{t}-\mu_{2}^{t}\right)(x) d\left(\mu_{1}^{t}-\mu_{2}^{t}\right)(y)
\]
and is the (square of the) \(\dot{H}^{-1}\left(\mathbb{R}^{\mathrm{d}}\right)\) semi-norm of \(\mu_{1}^{t}-\mu_{2}^{t}\). (6.2.10) constitutes a weak-strong uniqueness principle since it states that any solution ( \(\mu_{1}\) here) that starts close to a strong solution ( \(\mu_{2}\) here, for which \(\left\|\nabla^{2}\left(\mathrm{~g} * \mu_{2}^{s}\right)\right\|_{L^{\infty}}\) is to be controlled), remains close to it on fixed time intervals.
6.2.3. Time-derivative of the modulated energy. In the case of the empirical measure, the computation above is to be performed on the modulated energy, which takes care of the Dirac singularities.

To be able to use the electric formulation for \(\mathrm{F}_{N}\left(X_{N}^{t}, \mu^{t}\right)\) and use Theorem 6.1, we need (4.1.1) to be satisfied by \(\mu^{t}\). This is the reason for the assumption (6.2.7). Indeed, if \(\mathrm{s}>0\), the assumption of boundedness of \(\mu^{t}\) in \(L^{\infty}\) in (6.2.8) and the decay of g suffice to ensure that (4.1.1) holds. In the case \(\mathrm{s} \leq 0\), we claim that the assumption (6.2.7) is propagated in time by (6.2.5), i.e.
\[
\int_{\mathbb{R}^{\mathrm{d}}}\left(-\mathrm{g}_{-}\right) d \mu^{t}<\infty,
\]
where we recall that \(\mathrm{g}_{-}=\min (\mathrm{g}, 0)\). Then we conclude the desired condition as in Step 2 of the proof of Lemma 2.18. To justify (6.2.11), it suffices to use (6.2.5), integration by parts and the bounds (6.2.8) to find
\[
\partial_{t} \int_{\mathbb{R}^{\mathrm{d}}}\left(-\mathrm{g}_{-}\right) \mu^{t}=\int_{\mathbb{R}^{\mathrm{d}}} \nabla \mathrm{~g}_{-} \cdot \mathbb{M} \nabla h^{\mu^{t}} \mu^{t} \leq\left\|\nabla h^{\mu^{t}}\right\|_{L^{\infty}} \int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla \mathrm{~g}_{-}\right| \mu^{t} \leq C_{t} \int_{\mathbb{R}^{\mathrm{d}}}\left(1-\mathrm{g}_{-}\right) \mu^{t}
\]
by observing that \(\left|\nabla \mathrm{g}_{-}\right| \leq C\left(1-\mathrm{g}_{-}\right)\). Using Gronwall's lemma then allows to deduce from (6.2.7) that (6.2.11) holds for each \(t \geq 0\).

We next turn to the computation of the time derivative of the modulated energy, taking advantage of the laws of evolution.

Lemma 6.3. If \(X_{N}^{t}\) is a solution of (6.2.2) and \(\mu^{t}\) solves (6.2.5), then letting \(\mu_{N}^{t}\) be as in (6.2.1), we have
\[
\begin{aligned}
& \partial_{t} \mathrm{~F}_{N}\left(X_{N}^{t}, \mu^{t}\right) \\
\leq & -\frac{N^{2}}{2} \iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}} \backslash \triangle} \mathbb{M}\left(\nabla h^{\mu^{t}}(x)-\nabla h^{\mu^{t}}(y)\right) \cdot \nabla \mathrm{g}(x-y) d\left(\mu_{N}^{t}-\mu^{t}\right)(x) d\left(\mu_{N}^{t}-\mu^{t}\right)(y) .
\end{aligned}
\]

