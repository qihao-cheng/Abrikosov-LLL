Inserting the expression (10.2.26) into (10.2.28), we have thus found
\[
\begin{aligned}
& \log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \left(-\tau \ell^{2} \beta^{-\frac{1}{2}}\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{-1-\frac{\mathrm{d}}{2}} \beta N^{1-\frac{\mathrm{s}}{\mathrm{~d}}} \operatorname{Fluct}_{\mu_{\theta}}(\xi)\right)\right) \\
& =\frac{N^{1+\frac{2}{\mathrm{~d}}} \tau^{2} \ell^{4}\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{-2-\mathrm{d}}}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\mathbb{R}^{\mathrm{d}}}|\nabla \xi|^{2}-\frac{1}{\theta \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}} \frac{|\Delta \xi|^{2}}{\mu_{\theta}}\right) \\
& +\frac{\tau \ell^{2} N\left(N^{\left.\frac{1}{\mathrm{~d}} \ell\right)^{-1-\frac{\mathrm{d}}{2}} \beta^{\frac{1}{2}}}\right.}{\mathrm{c}_{\mathrm{d}}}\left(-\frac{1}{4}\left(\int_{\mathbb{R}^{\mathrm{d}}} \Delta \xi \log \mu_{\theta}\right) \mathbf{1}_{\mathrm{d}=2}+\left(\int_{\mathbb{R}^{\mathrm{d}}} \Delta \xi \frac{f_{\mathrm{d}}^{\prime}\left(\beta \mu_{\theta}^{-1}\right)}{\mu_{\theta}^{2}}\right) \mathbf{1}_{\mathrm{d}=1}\right)+o(1) .
\end{aligned}
\]
Moreover, by assumption on \(\xi\), we have
\[
\int_{\mathbb{R}^{\mathrm{d}}}|\nabla \xi|^{2}-\frac{1}{\theta \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}} \frac{|\Delta \xi|^{2}}{\mu_{\theta}}=\ell^{\mathrm{d}-2} \int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla \xi_{0}\right|^{2}+O\left(\left|\xi_{0}\right|_{C^{2}} \frac{\ell^{\mathrm{d}-4}}{\theta}\right)
\]
and since, as noted after (10.1.1) we have \(\ell \gg \theta^{-1 / 2}\), the second term is \(o\left(\ell^{\mathrm{d}-2}\right)\). When \(\mathrm{d}=2\), we have thus obtained that
\[
\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \left(-\tau \beta^{\frac{1}{2}} \operatorname{Fluct}_{\mu_{\theta}}(\xi)\right)\right)=\frac{\tau^{2}}{2 \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla \xi_{0}\right|^{2}+\tau \frac{\beta^{\frac{1}{2}}}{4 \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}} \Delta \xi \log \mu_{\theta}+o(1) .
\]
This implies the result of Theorem 10.2 since the inverse Laplace transform of a Gaussian is a Gaussian.

In the case \(\mathrm{d}=1\), by change of variables, we check that
\[
\frac{\tau \ell\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{-\frac{1}{2}} \beta^{\frac{1}{2}}}{\mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}} \Delta \xi \frac{f_{\mathrm{d}}^{\prime}\left(\beta \mu_{\theta}^{-1}\right)}{\mu_{\theta}^{2}}=\frac{\tau\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{-\frac{1}{2}} \beta^{\frac{1}{2}}}{\mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}} \Delta \xi_{0}(y) \frac{f_{\mathrm{d}}^{\prime}\left(\beta \mu_{\theta}(\bar{x}+\ell y)^{-1}\right)}{\mu_{\theta}(\bar{x}+\ell y)} d y,
\]
and since \(N^{1 / \mathrm{d}} \ell \rightarrow+\infty\), this linear term tends to 0. We have then obtained for \(\mathrm{d}=1\) that
\[
\begin{aligned}
\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \left(-\tau \beta^{\frac{1}{2}}\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{\frac{1}{2}} \operatorname{Fluct}_{\mu_{\theta}}(\xi)\right)\right) & =\frac{\tau^{2} \ell^{2-\mathrm{d}}}{2 \mathrm{c}_{\mathrm{d}}}\left(\ell^{\mathrm{d}-2} \int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla \xi_{0}\right|^{2}+o\left(\ell^{\mathrm{d}-2}\right)\right)+o(1) \\
& =\frac{\tau^{2}}{2 \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla \xi_{0}\right|^{2}+o(1),
\end{aligned}
\]
and we conclude that Theorem 10.4 holds as well.
The proof for the low temperature case Theorems 10.3 and 10.5 is similar: we choose instead (10.2.27) which is equivalent to taking \(\tau=s \beta^{-\frac{1}{2}}\) and obtain instead
\[
\begin{aligned}
& \log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \left(-s\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{1-\frac{\mathrm{d}}{2}} \operatorname{Fluct}_{\mu_{\theta}}(\xi)\right)\right)=\frac{s^{2} \beta^{-1}}{2 \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla \xi_{0}\right|^{2} \\
& -\frac{s}{4 \mathrm{c}_{\mathrm{d}}}\left(\int_{\mathbb{R}^{\mathrm{d}}} \Delta \xi \log \mu_{\theta}\right) \mathbf{1}_{\mathrm{d}=2}+\frac{s\left(N^{\frac{1}{\mathrm{~d}} \ell}\right)^{-\frac{1}{2}}}{\mathrm{c}_{\mathrm{d}}}\left(\int_{\mathbb{R}} \Delta \xi_{0}(y) \frac{f_{\mathrm{d}}^{\prime}\left(\beta \mu_{\theta}(\bar{x}+\ell y)^{-1}\right)}{\mu_{\theta}(\bar{x}+\ell y)} d y\right) \mathbf{1}_{\mathrm{d}=1}+o(1)
\end{aligned}
\] \(\square\)

Remark 10.9. The strategy of proof could work as well in higher dimensions, but encounters two obstacles. The first is that the proof requires to know a \(C^{2}\) bound on \(f_{\mathrm{d}}\). This can be hypothetized away, as a sort of no phase-transition assumption, since phase transitions correspond to loss of regularity of the free energy and \(f_{\mathrm{d}}\) is the thermodynamic limit, i.e. free energy per unit volume, also defined as the pressure. The second is that the error rate \(\mathcal{R}\) needs to be quantitative and tend to 0 at a certain rate in order to compensate for the \(\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{\mathrm{d}-2}\) factor that appears in the third error. Provided we know such a rate, and assume
the regularity of \(f_{\mathrm{d}}\) we thus can obtain by the same proof a CLT in higher dimension. The rate obtained in Proposition 9.9, which we do not believe to be optimal, is however not sufficient.

Remark 10.10. We note that the local laws are needed only to obtain the CLT at mesoscopic scales \(\ell \ll 1\).
10.2.3. Approach via the usual equilibrum measure. Working with the usual equilibrium measure avoids having to analyze precisely the thermal equilibrium measure and thus having to use the results of Theorem 2.2, in particular the \(C^{k}\) bounds for the thermal equilibrium measure (2.5.33). The downside is that the results are less precise when \(\beta\) gets small, and do not allow to go down to the threshhold scaling \(\theta=\theta_{0}\), i.e. \(\beta=N^{\frac{\mathrm{s}}{\mathrm{d}}-1} \theta_{0}\) for some fixed \(\theta_{0}\).

When working with the equilibrium measure, we use instead of \(\mathrm{K}_{N, \beta}\) and \(\mathbb{Q}_{N, \beta}\) the quantities \(\tilde{\mathrm{K}}_{N, \beta}(\mu, \zeta)\) and \(\tilde{\mathbb{Q}}_{N, \beta}(\mu, \zeta)\) in (5.1.5), (5.1.6). One may check that the analysis of Chapters 7 and 8, i.e. the screening, almost additivity and local laws, holds as well for fixed \(\beta\) when using \(\mathbb{Q}_{N, \beta}(\mu, \zeta)\). It was first done this way in [LS17].

One can also argue that in view of (5.1.14) and (5.1.7), we have \(\tilde{\mathbb{Q}}_{N, \beta}\left(\mu_{V}, \zeta\right)=\mathbb{Q}_{N, \beta}\left(\mu_{\theta}\right)=\) \(\mathbb{P}_{N, \beta}\), hence in view of Theorem 8.2, the local laws hold for \(\tilde{\mathbb{Q}}_{N, \beta}\left(\mu_{V}, \zeta\right)\), under the sole assumption that \(\mu_{\theta} \geq m>0\), which is a much milder fact to check than (2.5.33) - a local uniform convergence of \(\mu_{\theta}\) to \(\mu_{V}\) in \(\Sigma\) as \(\theta \gg 1\) suffices.

Let us now continue explaining the approach under this assumption that local laws hold for \(\mathbb{P}_{N, \beta}\) hence \(\tilde{\mathbb{Q}}_{N, \beta}\left(\mu_{V}, \zeta\right)\). We assume for simplicity that the test function \(\xi\) is supported in \(\Sigma\). When working at mesoscales, we assume that \(Q_{\ell} \subset \hat{\Sigma}\) (as in (10.1.2)) contains a \(2 N^{-1 / \mathrm{d}}\)-neighborhood of \(\operatorname{supp} \xi\).

In the case where one works with \(\mu_{V}\), in view of (5.1.4) and with obvious notation we have, letting still \(V_{t}=V+t \xi\),
\[
\begin{aligned}
\mathbb{E}_{\mathbb{P}_{N, \beta}}\left(e^{-\beta t N^{1-\frac{\mathrm{s}}{\mathrm{~d}}} \sum_{i=1}^{N} \xi\left(x_{i}\right)}\right) & =\frac{Z_{N, \beta}\left(V_{t}\right)}{Z_{N, \beta}(V)} \\
= & \exp \left(-\beta N^{2-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\mathcal{E}^{V_{t}}\left(\mu_{V_{t}}\right)-\mathcal{E}^{V}\left(\mu_{V}\right)\right)\right) \frac{\tilde{\mathrm{K}}_{N, \beta}\left(\mu_{V_{t}}, \zeta_{V_{t}}\right)}{\tilde{\mathrm{K}}_{N, \beta}\left(\mu_{V}, \zeta_{V}\right)} .
\end{aligned}
\]

Because \(\xi\) is supported in \(\Sigma\), by Theorem 2.1 and the unique characterization of the equilibrium measure, one may check that the perturbed equilibrium measure is simply equal to
\[
\mu_{V_{t}}=\mu_{V}+\frac{t}{\mathrm{c}_{\mathrm{d}}} \Delta \xi,
\]
and that \(\zeta_{V_{t}}=\zeta_{V}\). This is the reason why the interior case is easier to treat than the case where the support of \(\xi\) overlaps \(\Sigma^{c}\), then the support of the equilibrium measure changes (see [SS18]). Again we refer to [LS18] for the treatment of that more general situation.

We are in a situation where \(\zeta\) is independent of \(t\). Moreover, defining
\[
\mu_{0}=\mu_{V}, \quad \mu_{s}=\mu_{0}+\frac{s}{\mathrm{c}_{\mathrm{d}}} \Delta \xi, \quad \psi_{s}=-\frac{\nabla \xi}{\mathrm{c}_{\mathrm{d}} \mu_{s}},
\]
we have by Lemma 9.6 that
\[
\mu_{s}=\Phi_{s} \# \mu_{0},
\]
with \(\Phi_{s}\) as in (9.1.2).

Moreover, since for \(|s| \leq|t|\), we have \(\mu_{s}=\mu_{V_{s}}\), the measure \(\tilde{\mathbb{Q}}_{N, \beta}\left(\mu_{s}, \zeta\right)\) is equal to \(\mathbb{P}_{N, \beta}\) for the potential \(V_{s}\), and by the assumption made above, it also satisfies the local laws.

To take limits in (10.2.34), let us now examine the ratio of the reduced partition functions via the variant of the transport calculus in Lemma 9.5.

Lemma 10.11. Let \(\mu_{s}, \psi_{s}\) and \(\xi\) be as above. We have
\[
\begin{aligned}
\log \frac{\tilde{\mathrm{K}}_{N, \beta}\left(\mu_{t}, \zeta\right)}{\tilde{\mathrm{K}}_{N, \beta}\left(\mu_{0}, \zeta\right)} & =-N\left(\int_{\mathbb{R}^{\mathrm{d}}} \mu_{t} \log \mu_{t}-\int_{\mathbb{R}^{\mathrm{d}}} \mu_{0} \log \mu_{0}\right) \\
& +\int_{0}^{t} \mathbb{E}_{\tilde{\mathbb{Q}}_{N, \beta}\left(\mu_{s}, \zeta\right)}\left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~A}_{1}\left(X_{N}, \mu_{s}, \psi_{s}\right)+\operatorname{Fluct}_{\mu_{s}}\left(\operatorname{div} \psi_{s}\right)\right) d s
\end{aligned}
\]
and
\[
\begin{aligned}
\text { 6) } \quad \log \frac{\tilde{\mathrm{K}}_{N, \beta}\left(\mu_{t}, \zeta\right)}{\tilde{\mathrm{K}}_{N, \beta}\left(\mu_{0}, \zeta\right)}=-N\left(\int_{\mathbb{R}^{\mathrm{d}}} \mu_{t} \log \mu_{t}-\int_{\mathbb{R}^{\mathrm{d}}} \mu_{0} \log \mu_{0}\right) \\
+\mathbb{E}_{\tilde{\mathbb{Q}}_{N, \beta}\left(\mu_{0}, \zeta_{0}\right)}\left(\operatorname { e x p } \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\mathrm{~A}_{1}\left(X_{N}, \mu_{0}, \psi_{0}\right)+\int_{0}^{t}(t-s) \mathrm{A}_{2}\left(\Phi_{s}\left(X_{N}\right), \mu_{s}, \psi_{s}\right)\right)\right.\right. \\
\left.\left.+\int_{0}^{t} \operatorname{Fluct}_{\mu_{0}}\left(\left(\operatorname{div} \psi_{s}\right) \circ \Phi_{s}\right) d s\right)\right) .
\end{aligned}
\]

Proof. Since \(\mu_{s}=\Phi_{s} \# \mu_{0}\), integrating (9.1.20) we obtain
\[
\log \frac{\tilde{\mathrm{K}}_{N, \beta}\left(\mu_{t}, \zeta\right)}{\tilde{\mathrm{K}}_{N, \beta}\left(\mu_{0}, \zeta\right)}=\int_{0}^{t} \mathbb{E}_{\tilde{\mathbb{Q}}_{\left(\mu_{s}, \zeta\right)}}\left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~A}_{1}\left(X_{N}, \mu_{s}, \psi_{s}\right)+\sum_{i=1}^{N} \operatorname{div} \psi_{s}\left(x_{i}\right)\right) d s .
\]
We may rewrite
\[
\sum_{i=1}^{N} \operatorname{div} \psi_{s}\left(x_{i}\right)=N \int_{\mathbb{R}^{d}} \operatorname{div} \psi_{s} d \mu_{s}+\operatorname{Fluct}_{\mu_{s}}\left(\operatorname{div} \psi_{s}\right)
\]
On the other hand, we observe that, using integration by parts,
\[
\begin{array}{r}
\frac{d}{d s} \int_{\mathbb{R}^{d}} \mu_{s} \log \mu_{s}=\int_{\mathbb{R}^{d}} \log \mu_{s} \frac{d}{d s} \mu_{s}=-\int_{\mathbb{R}^{d}} \operatorname{div}\left(\psi_{s} \mu_{s}\right) \log \mu_{s}=\int_{\mathbb{R}^{d}} \psi_{s} \mu_{s} \cdot \nabla \log \mu_{s} \\
=\int_{\mathbb{R}^{d}} \psi_{s} \cdot \nabla \mu_{s}=-\int_{\mathbb{R}^{d}} \operatorname{div} \psi_{s} d \mu_{s} .
\end{array}
\]
Assembling these relations, we find that (10.2.35) holds.
Let us now write (9.1.21) with \(\mu_{0}\) in place of \(\mu_{t}\) and \(\Phi_{t}\) in place of \(\phi_{h}\), recalling that \(\Phi_{t} \# \mu_{0}=\mu_{t}\), using that \(\Phi_{t}\) is supported where \(\zeta_{t}\) and \(\zeta_{0}\) vanish, and inserting (10.2.17), we find
\[
\begin{aligned}
& \frac{\tilde{\mathrm{K}}_{N, \beta}\left(\mu_{t}, \zeta\right)}{\tilde{\mathrm{K}}_{N, \beta}\left(\mu_{0}, \zeta\right)}=\mathbb{E}_{\tilde{\mathbb{Q}}_{N, \beta}\left(\mu_{0}, \zeta_{0}\right)}\left(\operatorname { e x p } \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left(t \mathrm{~A}_{1}\left(X_{N}, \mu_{0}, \psi_{0}\right)+\int_{0}^{t}(t-s) \mathrm{A}_{2}\left(\Phi_{s}\left(X_{N}\right), \mu_{s}, \psi_{s}\right) d s\right)\right.\right. \\
& \left.\left.\quad+\sum_{i=1}^{N} \log \operatorname{det} D \Phi_{t}\left(x_{i}\right)\right)\right) .
\end{aligned}
\]

Using (9.1.11) we may also compute that \(\frac{d}{d s} \log \operatorname{det} D \Phi_{s}=\left(\operatorname{div} \psi_{s}\right) \circ \Phi_{s}\), hence
\[
\begin{aligned}
\sum_{i=1}^{N} \log \operatorname{det} D \Phi_{t}\left(x_{i}\right) & =\int_{0}^{t} \sum_{i=1}^{N} \operatorname{div} \psi_{s}\left(\Phi_{s}\left(x_{i}\right)\right) d s \\
& =\int_{0}^{t} \int_{\mathbb{R}^{\mathrm{d}}} N \operatorname{div} \psi_{s}\left(\Phi_{s}\right) d \mu_{0}+\operatorname{Fluct}_{\mu_{0}}\left(\operatorname{div} \psi_{s} \circ \Phi_{s}\right) d s \\
& =\int_{0}^{t} \int_{\mathbb{R}^{\mathrm{d}}} N \operatorname{div} \psi_{s} d \mu_{s}+\operatorname{Fluct}_{\mu_{0}}\left(\operatorname{div} \psi_{s} \circ \Phi_{s}\right) d s \\
& =-N\left(\int_{\mathbb{R}^{\mathrm{d}}} \mu_{t} \log \mu_{t}-\int_{\mathbb{R}^{\mathrm{d}}} \mu_{0} \log \mu_{0}\right)+\int_{0}^{t} \operatorname{Fluct}_{\mu_{0}}\left(\operatorname{div} \psi_{s} \circ \Phi_{s}\right) d s
\end{aligned}
\]
where we used (10.2.37). We conclude that (10.2.36) holds. \(\square\)

At this point, inserting this relation into (10.2.34) we are in a very similar situation as that of (10.1.4). First, we need to estimate \(\mathcal{E}^{V_{t}}\left(\mu_{t}\right)-\mathcal{E}^{V}\left(\mu_{V}\right)\) and to bound \(\operatorname{Fluct}_{\mu_{V}}\left(\operatorname{div} \psi_{0}\right)\). The former is done via the following explicit estimate, proved in Section 10.2.4.

Lemma 10.12. Assume that \(\xi\) is \(C^{2}\) and supported in \(\Sigma=\{\zeta=0\}\) (see notation in (2.1.12)), then
\[
\mathcal{E}^{V_{t}}\left(\mu_{V_{t}}\right)-\mathcal{E}^{V}\left(\mu_{V}\right)=t \int_{\mathbb{R}^{\mathrm{d}}} \xi d \mu_{V}-\frac{t^{2}}{2 \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}|\nabla \xi|^{2} .
\]

For the latter, we have the following, obtained by the rough fluctuations bounds of (4.3.1) combined with (4.2.15) (see Section 10.2.4 for the proof). Using that
\[
\begin{aligned}
& \left|\psi_{t}\right|_{C^{1}} \leq C\left(\left(\left|\mu_{V}\right|_{C^{1}}+|t||\xi|_{C^{3}}\right)|\xi|_{C^{1}}+|\xi|_{C^{2}}\right) \\
& \left|\psi_{t}\right|_{C^{2}} \leq C\left(\left(\left|\mu_{V}\right|_{C^{2}}+|t||\xi|_{C^{4}}\right)|\xi|_{C^{1}}+\left(\left|\mu_{V}\right|_{C^{1}}+|t||\xi|_{C^{3}}\right)|\xi|_{C^{2}}+|\xi|_{C^{3}}\right),
\end{aligned}
\]
we obtain
Lemma 10.13. Under the same assumptions,
\[
\begin{aligned}
& \left|\int_{0}^{t} \mathbb{E}_{\mathbb{Q}_{\left(\mu_{s}, \zeta\right)}}\left(\operatorname{Fluct}_{\mu_{s}}\left(\operatorname{div} \psi_{s}\right)\right)\right| \\
& \leq C|t| \sqrt{\chi(\beta)} N^{\frac{1}{2}+\frac{\mathrm{s}}{2 \mathrm{~d}} \ell^{\mathrm{d}}}\left(\left(\left|\mu_{V}\right|_{C^{2}}+|t||\xi|_{C^{4}}\right)|\xi|_{C^{1}}+\left(\left|\mu_{V}\right|_{C^{1}}+|t||\xi|_{C^{3}}\right)|\xi|_{C^{2}}+|\xi|_{C^{3}}\right) .
\end{aligned}
\]

Here we need that \(\psi_{s}\) is \(C^{2}\), which is implied by the conditions \(\xi \in C^{3}, \mu_{V} \in C^{2}\). In view of (2.1.16) the regularity on \(V\) needed is \(C^{4}\).

Remark 10.14. We have not tried to optimize over the regularity of \(\psi\) here, the estimates of (4.3.1) are in fact valid with less regularity on \(\operatorname{div} \psi\).

To estimate the ratio in (10.2.34), we may first use (10.2.35). We directly estimate (as in (10.2.8)) that
\[
\int_{\mathbb{R}^{d}} \mu_{V_{t}} \log \mu_{V_{t}}-\int_{\mathbb{R}^{d}} \mu_{V} \log \mu_{V}=\frac{t}{\mathrm{c}_{d}} \int_{\mathbb{R}^{d}} \Delta \xi\left(\log \mu_{V}\right)+O\left(t^{2}|\xi|_{C^{2}} \ell^{d}\right) .
\]
One may then obtain a bound on \(\int_{0}^{t} \mathbb{E}_{\mathbb{Q}_{\left(\mu_{s}, \zeta\right)}}\left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{d}}} \mathrm{A}_{1}\left(X_{N}, \mu_{s}, \psi_{s}\right)\right)\) as in (10.1.10), but with \(\mu_{\theta}\) replaced by \(\mu_{V}\), by simply inserting the commutator estimate of Theorem 6.1 combined
with the local laws. The only regularity needed to apply the commutator estimate is that \(\psi_{s}\) be Lipschitz, which is implied by \(\xi \in C^{2}\) and \(\mu_{V} \in C^{1}\).

Using (10.2.39) and (10.2.40), we then obtain the following control on fluctuations.
Theorem 10.6 (Control of fluctuations, Coulomb case, equilibrium measure). Let \(\mathrm{d} \geq 1\). Assume (A1)-(A5). Assume that a cube \(Q_{\ell}\), with \(\ell\) satisfying (10.1.1), in which local laws hold contains a \(2 N^{-1 / \mathrm{d}}\)-neighborhood of \(\operatorname{supp} \xi\), or take \(\ell=1\). Assume \(\xi \in C^{3}\left(Q_{\ell}\right)\) and \(\mu_{V} \in C^{2}\left(Q_{\ell}\right)\). Then, for any \(t\) such that \(|t||\xi|_{C^{2}}\) is small enough, we have
\[
\begin{aligned}
& 43) \quad\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(e^{\beta t N^{1-\frac{\mathrm{s}}{\mathrm{~d}} \operatorname{Fluct}_{\mu_{V}}}(\xi)}\right)\right| \leq \\
& \quad C t \sqrt{\chi(\beta)} N^{\frac{1}{2}+\frac{\mathrm{s}}{2 \mathrm{~d}} \ell^{\mathrm{d}}}\left(\left(\left|\mu_{V}\right|_{C^{2}}+t|\xi|_{C^{4}}\right)|\xi|_{C^{1}}+\left(\left|\mu_{V}\right|_{C^{1}}+|t||\xi|_{C^{3}}\right)|\xi|_{C^{2}}+|\xi|_{C^{3}}\right) \\
& +C|t| \beta \chi(\beta) N \ell^{\mathrm{d}}\left(\left(\left|\mu_{V}\right|_{C^{1}}+|t||\xi|_{C^{3}}\right)|\xi|_{C^{1}}+|\xi|_{C^{2}}\right)+C\left(t^{2}|\xi|_{C^{2}} N \ell^{\mathrm{d}}+t^{2} \beta N^{2-\frac{\mathrm{s}}{\mathrm{~d}} \ell^{\mathrm{d}}}|\xi|_{C^{1}}^{2}\right),
\end{aligned}
\]
where the constants depend on \(\mathrm{d}, \mathrm{s}, m,\left\|\mu_{V}\right\|_{L^{\infty}}\), but not on \(\xi, \beta, N\) or \(t\).
These estimates are as good as those of Theorem 10.1 when \(\beta\) is fixed, but not when \(\beta \rightarrow 0\) as \(N \rightarrow \infty\). One can then derive similar corollaries.

To prove central limit theorems, we instead insert (10.2.36) into (10.2.34) and still use (10.2.38) and (10.2.41). We use again Proposition 6.2 to bound the \(\mathrm{A}_{2}\) terms. The evaluation of \(\mathbb{E}\left(\exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{d}}} \mathrm{A}_{1}\left(X_{N}, \mu_{0}, \psi_{0}\right)\right)\right.\) we use should be done as in Proposition 10.8 except working with \(\tilde{\mathbb{Q}}_{N, \beta}\left(\mu_{0}, \zeta\right)\) instead of \(\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)\). This way, choosing \(t=\tau \beta^{-1} N^{-1}\), one can arrive, as in [LS18], to a two-dimensional CLT in the form
\[
\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(e^{-\tau \operatorname{Fluct}_{\mu_{V}}(\xi)}\right) \rightarrow-\tau \operatorname{mean}(\xi)+\frac{\tau^{2}}{2} \operatorname{var}(\xi)
\]
with
\[
\operatorname{mean}(\xi)=\left\{\begin{array}{ll}
\left(\frac{1}{\beta}-\frac{1}{4}\right) \frac{1}{\mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}\left(\log \mu_{V}\right) \Delta \xi_{0}, & \ell=1 \\
0 & \ell \rightarrow 0
\end{array} \quad \operatorname{var}(\xi)=\frac{1}{\beta \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla \xi_{0}\right|^{2},\right.
\]
valid for fixed \(\beta\), any \(\ell \gg N^{-1 / \mathrm{d}}\), and requiring only that \(\mu_{V} \in C^{2}\) (hence \(V \in C^{4}\) suffices) and \(\xi \in C^{4}\). One can check that this result is consistent with Theorem 10.1 in view the difference between \(\mu_{V}\) and \(\mu_{\theta}\) given by (2.5.32).

\subsection*{10.2.4. Proof of auxiliary lemmas.}

Proof of Lemma 10.1. With the quantities introduced, proceeding as in the proof of the splitting formula (5.1.1) except splitting with respect to the probability \(\nu_{\theta}^{t}\) instead of \(\mu_{\theta}\) and using (10.1.5), we find
\[
\begin{aligned}
& \mathcal{H}_{N}^{V_{t}}\left(X_{N}\right)=N^{2} \mathcal{E}\left(\nu_{\theta}^{t}\right)+N \int_{\mathbb{R}^{\mathrm{d}}}\left(\mathrm{~g} * \nu_{\theta}^{t}+V_{t}\right) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \nu_{\theta}^{t}\right)+\mathrm{F}_{N}\left(X_{N}, \nu_{\theta}^{t}\right) \\
& \quad=N^{2} \mathcal{E}\left(\nu_{\theta}^{t}\right)+N \int_{\mathbb{R}^{\mathrm{d}}}\left(-\frac{1}{\theta} \log \nu_{\theta}^{t}+\varepsilon_{t}\right) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \nu_{\theta}^{t}\right)+\mathrm{F}_{N}\left(X_{N}, \nu_{\theta}^{t}\right) \\
& \quad=N^{2} \mathcal{E}_{\theta}\left(\nu_{\theta}^{t}\right)+\mathrm{F}_{N}\left(X_{N}, \nu_{\theta}^{t}\right)-\frac{N}{\theta} \sum_{i=1}^{N} \log \nu_{\theta}^{t}\left(x_{i}\right)+N \int_{\mathbb{R}^{\mathrm{d}}} \varepsilon_{t} d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \nu_{\theta}^{t}\right) .
\end{aligned}
\]

Inserting into the definition of the Gibbs measure (1.1.5), we obtain (10.1.4). We now prove that \(\varepsilon_{t}\), which measures how far \(\nu_{\theta}^{t}\) is from solving the same equation as \(\mu_{\theta}^{V_{t}}\) (see (2.5.13)), is a small function as \(\theta \gg 1\). Notice that \(\varepsilon_{t}\) is supported in \(\operatorname{supp} \xi\) and that
\[
\mathrm{g} *\left(\nu_{\theta}^{t}-\mu_{\theta}\right)=-t \xi .
\]
Since \(\mathrm{g} * \mu_{\theta}+V+\frac{1}{\theta} \log \mu_{\theta}=c_{\theta}\) by (5.1.8) and by definition (10.1.3), we deduce that
\[
\varepsilon_{t}=\mathrm{g} * \nu_{\theta}^{t}+V+t \xi+\frac{1}{\theta} \log \nu_{\theta}^{t}-c_{\theta}=\frac{1}{\theta} \log \frac{\nu_{\theta}^{t}}{\mu_{\theta}}=\frac{1}{\theta} \log \left(1+\frac{t}{\mathrm{c}_{\mathrm{d}}} \frac{\Delta \xi}{\mu_{\theta}}\right) .
\]
With direct computations and (2.5.33), it follows that (10.1.6) and (10.1.7) hold. \(\square\)

Proof of Lemma 10.2. We have
\[
\begin{aligned}
& \mathcal{E}_{\theta}\left(\nu_{\theta}^{t}\right)-\mathcal{E}_{\theta}\left(\mu_{\theta}\right) \\
& =\left(\frac{1}{2} \iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d \nu_{\theta}^{t}(x) d \nu_{\theta}^{t}(y)-\frac{1}{2} \iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d \mu_{\theta}(x) d \mu_{\theta}(y)+\int_{\mathbb{R}^{\mathrm{d}}} V_{t} d \nu_{\theta}^{t}-\int_{\mathbb{R}^{\mathrm{d}}} V d \mu_{\theta}\right) \\
& \quad+\frac{1}{\theta}\left(\int_{\mathbb{R}^{\mathrm{d}}} \nu_{\theta}^{t} \log \nu_{\theta}^{t}-\int_{\mathbb{R}^{\mathrm{d}}} \mu_{\theta} \log \mu_{\theta}\right) \\
& \quad=\frac{1}{2} \iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d\left(\nu_{\theta}^{t}-\mu_{\theta}\right)(x) d\left(\nu_{\theta}^{t}-\mu_{\theta}\right)(y)+\iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d\left(\nu_{\theta}^{t}-\mu_{\theta}\right)(x) d \mu_{\theta}(y) \\
& \quad+\int_{\mathbb{R}^{\mathrm{d}}} V d\left(\nu_{\theta}^{t}-\mu_{\theta}\right)+t \int_{\mathbb{R}^{\mathrm{d}}} \xi d \mu_{\theta}+t \int_{\mathbb{R}^{\mathrm{d}}} \xi d\left(\nu_{\theta}^{t}-\mu_{\theta}\right)+\frac{1}{\theta}\left(\int_{\mathbb{R}^{\mathrm{d}}} \nu_{\theta}^{t} \log \nu_{\theta}^{t}-\int_{\mathbb{R}^{\mathrm{d}}} \mu_{\theta} \log \mu_{\theta}\right) \\
& =\frac{1}{2} \iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d\left(\nu_{\theta}^{t}-\mu_{\theta}\right)(x) d\left(\nu_{\theta}^{t}-\mu_{\theta}\right)(y)+\int_{\mathbb{R}^{\mathrm{d}}}\left(\mathrm{~g} * \mu_{\theta}+V+\frac{1}{\theta} \log \mu_{\theta}\right) d\left(\nu_{\theta}^{t}-\mu_{\theta}\right) \\
& \quad+t \int_{\mathbb{R}^{\mathrm{d}}} \xi d \mu_{\theta}+t \int_{\mathbb{R}^{\mathrm{d}}} \xi d\left(\nu_{\theta}^{t}-\mu_{\theta}\right)+\frac{1}{\theta} \int_{\mathbb{R}^{\mathrm{d}}} \nu_{\theta}^{t}\left(\log \nu_{\theta}^{t}-\log \mu_{\theta}\right)
\end{aligned}
\]
The second term of the right-hand side vanishes by characterization of \(\mu_{\theta}\) in (2.5.13), and we are left with
\[
\begin{aligned}
& \mathcal{E}_{\theta}\left(\nu_{\theta}^{t}\right)-\mathcal{E}_{\theta}\left(\mu_{\theta}\right)-t \int_{\mathbb{R}^{\mathrm{d}}} \xi d \mu_{\theta} \\
= & \frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla\left(\mathrm{~g} *\left(\nu_{\theta}^{t}-\mu_{\theta}\right)\right)\right|^{2}+t \int_{\mathbb{R}^{\mathrm{d}}} \xi d\left(\nu_{\theta}^{t}-\mu_{\theta}\right)+\frac{1}{2 \theta} \int_{\mathbb{R}^{\mathrm{d}}} \mu_{\theta}\left(\frac{\nu_{\theta}^{t}}{\mu_{\theta}}-1\right)^{2}+O\left(\frac{1}{\theta} \int_{\mathbb{R}^{\mathrm{d}}}\left(\frac{\nu_{\theta}^{t}}{\mu_{\theta}}-1\right)^{3} \mu_{\theta}\right)
\end{aligned}
\]
where we Taylor expanded the logarithm. We then use (10.1.3) to see that
\[
\left|\nabla\left(\mathrm{g} *\left(\nu_{\theta}^{t}-\mu_{\theta}\right)\right)\right|^{2}=t^{2}|\nabla \xi|^{2}
\]
and
\[
\frac{\nu_{\theta}^{t}}{\mu_{\theta}}=1+t \frac{\Delta \xi}{\mathrm{c}_{\mathrm{d}} \mu_{\theta}} .
\]
We thus find (10.1.8). Alternatively we can Taylor expand the log only to first order and get instead a bound by
\[
C t^{2}\left(\int_{\mathbb{R}^{\mathrm{d}}}|\nabla \xi|^{2}+\frac{1}{\theta} \int_{\mathbb{R}^{\mathrm{d}}} \mu_{\theta}\left|\frac{\Delta \xi}{\mu_{\theta}}\right|^{2}\right)
\]
from which we deduce (10.1.9). \(\square\)

Proof of Lemma 10.3. By Theorem 8.2, local laws and concentration hold for \(\mathbb{Q}_{N, \beta}\left(\nu_{\theta}^{t}\right)\) in \(\hat{\Sigma}\) where \(\nu_{\theta}^{t}\) is bounded below provided \(t|\xi|_{C^{2}}\) is small enough. A rescaling of (8.4.6) yields that for any \(\varphi\) such that \(\|\nabla \varphi\|_{L^{\infty}} \leq N^{\frac{1}{\mathrm{~d}}}\),
\[
\left|\log \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\nu_{\theta}^{t}\right)}\left(\exp \frac{\beta}{C N \ell^{\mathrm{d}}}\left(\operatorname{Fluct}_{\nu_{\theta}^{t}}(\varphi)\right)^{2}\right)\right| \leq C \beta \chi(\beta) N^{-\frac{\mathfrak{s}}{\mathrm{d}} \ell^{\mathrm{d}}}\|\nabla \varphi\|_{L^{\infty}}^{2}
\]
We may then apply this to \(\varphi=\sqrt{C} \ell^{\frac{\mathrm{d}}{2}} N^{\frac{1}{\mathrm{~d}}+\frac{1}{2}} \sqrt{\lambda} \varepsilon_{t}\). Thus, for any \(\lambda\) such that \(\sqrt{\lambda C} \ell^{\frac{\mathrm{d}}{2}} N^{\frac{1}{2}}\left|\varepsilon_{t}\right|_{C^{1}} \leq\) 1 (which ensures that \(\|\nabla \varphi\|_{L^{\infty}} \leq N^{1 / \mathrm{d}}\) ), using also Young's inequality to write
\[
\theta \int \varepsilon_{t} d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \nu_{\theta}^{t}\right) \leq \theta \lambda\left(\operatorname{Fluct}_{\nu_{\theta}^{t}}\left(\varepsilon_{t}\right)\right)^{2}+\frac{\theta}{4 \lambda},
\]
we have
\[
\log \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\nu_{\theta}^{t}\right)}\left(\exp \left(\theta \operatorname{Fluct}_{\nu_{\theta}^{t}}\left(\varepsilon_{t}\right)\right)\right) \leq C \lambda \beta \chi(\beta) N^{1+\frac{2-\mathrm{s}}{\mathrm{~d}}} \ell^{2 \mathrm{~d}}\left|\varepsilon_{t}\right|_{C^{1}}^{2}+\frac{\theta}{4 \lambda}
\]
and optimizing over \(\lambda \leq\left|\varepsilon_{t}\right|_{C^{1}}^{-2}\left(N \ell^{\mathrm{d}}\right)^{-1}\) we find
\[
\left|\log \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\nu_{\theta}^{t}\right)}\left(\exp \left(-\theta \operatorname{Fluct}_{\nu_{\theta}^{t}}\left(\varepsilon_{t}\right)\right)\right)\right| \leq C \sqrt{\chi(\beta)} \beta N^{1+\frac{1}{\mathrm{~d}}} \ell^{\mathrm{d}}\left|\varepsilon_{t}\right|_{C^{1}}+C \theta N \ell^{\mathrm{d}}\left|\varepsilon_{t}\right|_{C^{1}}^{2}
\]
hence the result (10.1.11).
We next turn to proving (10.1.12). This time we bound
\[
\left|\operatorname{Fluct}_{\nu_{\theta}^{t}}\left(\varepsilon_{t}\right)\right| \leq\left\|\varepsilon_{t}\right\|_{L^{\infty}}\left(\# I_{Q_{\ell}}+N \ell^{\mathrm{d}}\right)
\]
where \(\# I_{Q_{\ell}}\) denotes the number of points in each configuration that fall in the set \(Q_{\ell}\) containing the support of \(\xi\). We can in turn bound from above
\[
\# I_{Q_{\ell}} \leq N \int_{Q_{\ell}} d \nu_{\theta}^{t}+D(x, C \ell)
\]
where \(B(x, C \ell)\) is a ball that contains \(Q_{\ell}\) and \(D(x, \ell)=\int_{B(x, C \ell)} \sum_{i=1}^{N} \delta_{x_{i}}-N d \mu\). Arguing as before, we write
\[
\theta\left\|\varepsilon_{t}\right\|_{L^{\infty}} D(x, C \ell) \leq\left\|\varepsilon_{t}\right\|_{L^{\infty}}\left(D^{2}(x, C \ell) \beta N^{\frac{2}{\mathrm{~d}}-1} \ell^{2-\mathrm{d}} \lambda+\frac{\theta N \ell^{\mathrm{d}-2}}{4 \lambda}\right)
\]
and thus using a rescaling of (8.4.2) and (3.2.4), we find,
\[
\log \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\nu_{\theta}^{t}\right)}\left(\exp \left(\theta\left\|\varepsilon_{t}\right\|_{L^{\infty}} D(x, C \ell)\right)\right) \leq C\left\|\varepsilon_{t}\right\|_{L^{\infty}} \lambda \beta \chi(\beta) N \ell^{\mathrm{d}}+\frac{\beta\left\|\varepsilon_{t}\right\|_{L^{\infty}} N^{1+\frac{2}{\mathrm{~d}} \ell^{\mathrm{d}-2}}}{4 \lambda} .
\]
Optimizing over \(\lambda \leq\left\|\varepsilon_{t}\right\|_{L^{\infty}}^{-1}\) we find
\[
\log \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\nu_{\theta}^{t}\right)}\left(\exp \left(\theta\left\|\varepsilon_{t}\right\|_{L^{\infty}} D(x, C \ell)\right)\right) \leq C\left\|\varepsilon_{t}\right\|_{L^{\infty}} \sqrt{\chi(\beta)} \beta N^{1+\frac{1}{\mathrm{~d}} \ell^{\mathrm{d}-1}}+C\left\|\varepsilon_{t}\right\|_{L^{\infty}}^{2} \beta N^{1+\frac{2}{\mathrm{~d}}} \ell^{\mathrm{d}-2} .
\]
After observing that \(\sqrt{\chi(\beta)} N^{-\frac{1}{\mathrm{~d}} \ell^{-1}} \leq 1\) by (10.1.1) and (8.0.2). It follows that
\[
\left|\log \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\nu_{\theta}^{t}\right)}\left(\exp \left(-\theta \operatorname{Fluct}_{\nu_{\theta}^{t}}\left(\varepsilon_{t}\right)\right)\right)\right| \leq C\left\|\varepsilon_{t}\right\|_{L^{\infty}} \theta N \ell^{\mathrm{d}}+C\left\|\varepsilon_{t}\right\|_{L^{\infty}}^{2} \theta N \ell^{\mathrm{d}-2},
\]
hence the result. \(\square\)

Proof of Lemma 10.12. By definition (2.0.2), we compute that
\[
\begin{array}{rl}
\mathcal{E}^{V_{t}}\left(\mu_{V_{t}}\right)-\mathcal{E}^{V}\left(\mu_{V}\right)=\frac{1}{2} \iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} & \mathrm{~g}(x-y) d \mu_{V_{t}}(x) d \mu_{V_{t}}(y) \\
& -\frac{1}{2} \iint \mathrm{~g}(x-y) d \mu(x) d \mu(y)+\int_{\mathbb{R}^{\mathrm{d}}} V d\left(\mu_{t}-\mu\right)+t \int_{\mathbb{R}^{\mathrm{d}}} \xi d \mu_{t} .
\end{array}
\]
Inserting that \(\mu_{V_{t}}=\mu_{V}+\frac{t}{c_{\mathrm{d}}} \Delta \xi\) and that \(\mathrm{g} * \Delta \xi=-\mathrm{c}_{\mathrm{d}} \xi\), we obtain
\[
\begin{aligned}
\mathcal{E}^{V_{t}}\left(\mu_{V_{t}}\right)-\mathcal{E}^{V}\left(\mu_{V}\right) & =\frac{t}{\mathrm{c}_{\mathrm{d}}} \iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d \mu_{V}(x) d \Delta \xi(y)+\frac{t}{\mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}} V \Delta \xi+t \int_{\mathbb{R}^{\mathrm{d}}} \xi d \mu_{V} \\
& +\frac{1}{2} \frac{t^{2}}{\mathrm{c}_{\mathrm{d}}^{2}} \iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) \Delta \xi(x) \Delta \xi(y)+\frac{t^{2}}{\mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}} \xi \Delta \xi \\
& =\frac{t}{\mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}\left(h^{\mu_{V}}+V\right) \Delta \xi-\frac{t^{2}}{2 \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}} \xi \Delta \xi+\frac{t^{2}}{\mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}} \xi \Delta \xi+t \int_{\mathbb{R}^{\mathrm{d}}} \xi d \mu_{V} \\
& =\frac{t}{\mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}(\zeta+c) \Delta \xi+\frac{t^{2}}{2 \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}|\nabla \xi|^{2}+t \int_{\mathbb{R}^{\mathrm{d}}} \xi d \mu_{V} .
\end{aligned}
\]
Using that \(\xi\) is supported in the set \(\{\zeta=0\}\), we conclude that (10.2.38) holds. \(\square\)

Proof of Lemma 10.13. Since local laws and concentration hold for \(\mathbb{Q}_{N, \beta}\left(\mu_{s}, \zeta\right)\) in \(\hat{\Sigma}\) where \(\mu_{s}\) is bounded below, a rescaling of (8.4.6) yields, after application of Jensen's inequality, that for any \(\varphi\),
\[
\left|\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{s}, \zeta\right)}\left(\left(\operatorname{Fluct}_{\mu_{s}}(\varphi)\right)^{2}\right)\right| \leq C \chi(\beta) N \ell^{\mathrm{d}} N^{\frac{\mathrm{s}}{\mathrm{~d}}} \ell^{\mathrm{d}}\|\nabla \varphi\|_{L^{\infty}}^{2}
\]
We may then apply this to \(\varphi=\operatorname{div} \psi_{s}\). Thus, for any \(\lambda\), since we have
\[
\mid \text { Fluct }_{\mu_{s}}\left(\operatorname{div} \psi_{s}\right) \left\lvert\, \leq \lambda\left(\text { Fluct }_{\mu_{s}}\left(\operatorname{div} \psi_{s}\right)\right)^{2}+\frac{1}{4 \lambda}\right.,
\]
we also have
\[
\left|\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{s}, \zeta\right)}\left(\operatorname{Fluct}_{\mu_{s}}\left(\operatorname{div} \psi_{s}\right)\right)\right| \leq C \lambda \chi(\beta) N^{1+\frac{\mathrm{s}}{\mathrm{~d}} \ell^{2 \mathrm{~d}}}\left|\operatorname{div} \psi_{s}\right|_{C^{1}}^{2}+\frac{1}{4 \lambda}
\]
and optimizing over \(\lambda\) we find
\[
\left|\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{s}, \zeta\right)}\left(\operatorname{Fluct}_{\mu_{s}}\left(\operatorname{div} \psi_{s}\right)\right)\right| \leq C \sqrt{\chi(\beta)} N^{\frac{1}{2}+\frac{s}{2 \mathrm{~d}} \ell^{\mathrm{d}}}\left|\operatorname{div} \psi_{s}\right|_{C^{1}}
\]
hence the result. \(\square\)

\subsection*{10.3. Nonsmooth test-functions}

Understanding fluctuations for less smooth test-functions, in particular for indicator functions of sets, which correspond to fluctuations of number of points or charge fluctuations, is generally harder. Such fluctuations are expected to be larger than those for regular test functions. It is generally not known what the threshold of regularity to have, say, boundedness of fluctuations, is. However, in the one-dimensional logarithmic case this is proven: the variance of of the number of points in an interval is logarithmic in the size of the interval [NV21].

It was conjectured for a long time in the statistical mechanics literature [Mar88, MY80, Leb83, LWL00, JLM93, Tor18] that the two-component Coulomb gas is "hyperuniform" (in the terminology of [Tor18] for all \(\beta>0\), i.e. the charge fluctuations in a ball has much
smaller variance than that of a Poisson point process, i.e. than the area (after zooming). This was proven in [Leb23] in the following.

Theorem 10.7 (Hyperuniformity of the 2D Coulomb gas [Leb23]). Let \(\mathrm{d}=2, \mathrm{~s}=0\), and \(\beta>0\). Let \(\left\{x_{N}\right\}_{N}\) be a sequence of points in \(\Sigma\) with \(\operatorname{dist}\left(x_{N}, \partial \Sigma\right) \geq c>0\) and \(R=R_{N}\) such that \(R_{N} \gg N^{-1 / 2}\) as \(N \rightarrow \infty\). Then, under \(\mathbb{P}_{N, \beta}\) the variance of the number of points in \(B\left(x_{N}, R\right)\) is \(o\left(\left(N^{1 / 2} R\right)^{2}\right)\).

In the determinantal case \(\beta=2\) this was already known at the level of the Ginibre point process [Shi06, OS08, FL22] and at the level of the Coulomb gas [Cha24, ACCL24], with the stronger bound \(O\left(N^{1 / 2} R\right)\) corresponding to the perimeter, which is conjectured to be the variance order for all \(\beta>0\). In fact the more precise
\[
\operatorname{Var}\left(\#\left\{X_{N} \cap \Omega\right\}\right)=C N^{1 / 2}|\partial \Omega|
\]
is conjectured, see [MY80]. The proof of Theorem 10.7 follows the overall road map introduced in [NSV08] in the context of zeroes of Gaussian Analytic Functions. Its implementation relies on all the tools presented so far (electric formulation, transport, screening) but also new ideas such as isotropic averaging and the analysis of "subsystems".

In dimension 2, precise conjectures, the so-called Jancovici-Lebowitz-Manificat laws, are also given for the deviations of charge discrepancies in balls in [JLM93]. They assert that, asymptotically, and in blown-up scale,
\[
\log \mathbb{P}_{N, \beta}\left(D(x, R) \geq R^{\alpha}\right) \simeq-R^{\varphi(\alpha)}+o(1) \quad \text { as } R \rightarrow \infty
\]
where \(D(x, R)\) is the discrepancy in \(B(x, R)\) and
\[
\varphi(\alpha)= \begin{cases}2 \alpha-1 & \text { if } \frac{1}{2}<\alpha \leq 1, \\ 3 \alpha-2 & \text { if } 1 \leq \alpha \leq 2, \\ 2 \alpha & \text { if } \alpha \geq 2 .\end{cases}
\]
We saw in Section 5.3.2 that part of these conjectures were proved in [Tho24]. It was also proven very recently in [NY24] that they hold for the hierarchical Coulomb gas studied in [Cha19, GS20] and alluded to in Section 10.1.3.

\section*{Part 4 \\ Microscopic behavior and local limits}

\section*{CHAPTER 11}

\section*{The jellium renormalized energy}

In this last part, we return to the general Riesz case (2.0.1).
We work in blow-up coordinates and see how we can derive an infinite volume version of the next order energy F, called "renormalized jellium energy." This function was first introduced in [SS12] in the context of Ginzburg-Landau vortices, which corresponds to the two-dimensional Coulomb case. The definition and the name were inspired by the work of [BBH94] on Ginzburg-Landau vortices. In [RS15], a definition based on smearing the charges was provided for the general Coulomb case, and in [PS17] it was generalized to the Riesz case \(\mathrm{d}-2 \leq \mathrm{s}<\mathrm{d}\) based on the truncation procedure. We now present a new and simpler definition, relying on the idea of letting the truncation depend on the point as in Chapter 4. This definition avoids the need to introduce an extra parameter \(\eta\) and take a double limit as in [RS15,PS17].

\subsection*{11.1. Motivation}

Let us return to the electric formulation for F, via the electric potential. In the blown-up setting, we have from (5.2.15) and (5.2.16)
\[
-\operatorname{div}\left(|y|^{\gamma} \nabla h_{N}\right)=\mathrm{c}_{\mathrm{d}, \mathrm{~s}}\left(\sum_{i=1}^{N} \delta_{x_{i}^{\prime}}-\mu^{\prime} \delta_{\mathbb{R}^{\mathrm{d}}}\right) \quad \text { in } \mathbb{R}^{\mathrm{d}+\mathrm{k}}
\]
where \(\mu^{\prime}\) is the blown-up reference probability measure (typically either \(\mu_{V}\) or \(\mu_{\theta}\) ) around some origin \(x_{0}, \mu^{\prime}\left(x^{\prime}\right)=\mu\left(x^{\prime} N^{-\frac{1}{\mathrm{~d}}}+x_{0}\right)\). Let us assume that \(\mathrm{F}\left(X_{N}^{\prime}, \mu^{\prime}\right) \leq C N\), which is true for typical configurations by (5.2.59). Then for most blow-up centers \(x_{0}\), the number of points becomes infinite and they fill up the whole space, with their local density remaining bounded. In such a situation \(\sum_{i=1}^{N} \delta_{x_{i}}\) converges to a distribution \(\mathcal{C} \in \mathcal{X}\left(\mathbb{R}^{\mathrm{d}}\right)\), where for \(A\) a Borel set of \(\mathbb{R}^{\mathrm{d}}\) we denote by \(\mathcal{X}(A)\) the set of (possibly infinite) locally finite point configurations in \(A\) or equivalently the set of non-negative, purely atomic Radon measures on \(A\) giving an integer mass to singletons (see [DVJ88]). We mostly use \(\mathcal{C}\) for denoting a point configuration in \(\mathcal{X}\left(\mathbb{R}^{\mathrm{d}}\right)\) and we will write \(\mathcal{C}\) for \(\sum_{p \in \mathcal{C}} \delta_{p}\) and also \(\mathcal{C}(U)\) for \(\int_{U} \sum_{p \in \mathcal{C}} \delta_{p}\). Note that points could appear with multiplicity. We say that \(\mathcal{C}\) is simple if no point of the configuration has multiplicity \(>1\).

Taking \(N \rightarrow \infty\) in (11.1.1) and assuming that the density \(\mu\) is continuous, we expect to obtain a relation of the form
\[
-\operatorname{div}\left(|y|^{\gamma} \nabla H\right)=\mathrm{c}_{\mathrm{d}, \mathrm{~s}}\left(\sum_{p \in \mathcal{C}} \delta_{p}-m \delta_{\mathbb{R}^{\mathrm{d}}}\right) \quad \text { in } \mathbb{R}^{\mathrm{d}+\mathrm{k}}
\]
with \(m=\mu\left(x_{0}\right)\). This corresponds to what is called in physics a jellium, that is an infinite configuration of discrete positive charges in a uniform neutralizing bath, with uniform density
\(m\). This is also called Uniform Electron Gas and used as a toy model for solid matter seen as a gas of electrons in a uniform background charge representing the atomic nuclei density.

The goal of this chapter is to define a Coulomb/Riesz jellium energy for such a system. It is a priori not clear how to do this because of the infinite size of the system and because of the lack of local charge neutrality of the system. Computing the sum of pair interactions between the charges in the jellium leads to a priori divergent sums. The definition we present instead replaces it with (renormalized variants of) the extensive quantity \(\int|y|^{\gamma}|\nabla H|^{2}\) (see (4.1.6) and the comments following it).

The name renormalized energy reflects the fact that the integral of \(|y|^{\gamma}|\nabla H|^{2}\) is infinite, and is computed in a renormalized way by first applying a truncation and then removing the appropriate divergent part \(\mathrm{c}_{\mathrm{d}, \mathrm{s}} \mathrm{g}(\eta)\), as in Chapter 4.

\subsection*{11.2. Definitions and first properties}

As in Chapter 7 we consider more generally the electric field \(E=\nabla H\) and, forgetting that \(E\) comes from a gradient, we wish to define the energy associated to an electric field \(E\).

The reason for considering the electric field as the variable is that it will be the object on which we have compactness.

Definition 11.1. For any \(m \geq 0\), we say that an electric field \(E\) is compatible with \((\mathcal{C}, m)\) if it satisfies an equation of the form
\[
-\operatorname{div}\left(|y|^{\gamma} E\right)=\mathrm{c}_{\mathrm{d}, \mathrm{~s}}\left(\mathcal{C}-m \delta_{\mathbb{R}^{\mathrm{d}}}\right) \quad \text { in } \mathbb{R}^{\mathrm{d}+\mathrm{k}}
\]
where \(\mathcal{C} \in \mathcal{X}\left(\mathbb{R}^{\mathbf{d}}\right)\). We denote by \(\operatorname{Elec}(\mathcal{C}, m)\) the set of such vector fields, by \(\operatorname{Elec}_{m}\) the union over all configurations for fixed \(m\), and Elec \(=\cup_{m>0}\) Elec \(_{m}\).

The knowledge of \(E\) and \(m\) suffices to recover the configuration, via
\[
\sum_{p \in \mathcal{C}} \delta_{p}=\frac{1}{\mathrm{c}_{\mathrm{d}, \mathrm{~s}}}\left(m \delta_{\mathbb{R}^{\mathrm{d}}}-\operatorname{div}\left(|y|^{\gamma} E\right)\right),
\]
thus for any \(E \in \operatorname{Elec}_{m}\), there exists a unique underlying configuration \(\mathcal{C}\) such that \(E\) is compatible with \((\mathcal{C}, m)\). We denote it \(\operatorname{Conf}_{m}(E)\).

Note that if \(E \in \operatorname{Elec}(\mathcal{C}, m)\) then so does \(E+X\) whenever \(|y|^{\gamma} X\) is divergence-free. In other words, by formulating in terms of electric fields, we have not retained the information that \(E\) was a gradient. Also, when \(\gamma=0\) for instance, we can add to \(E\) any gradient of a harmonic function and still satisfy (11.2.1). In other words, when taking \(N \rightarrow \infty\), we have lost the "boundary conditions at infinity" or far field.

We now follow the same steps as in Chapter 4 and Chapter 7 to define an energy in this infinite volume setting. The difficulty is that the energy will be computed over growing cubes, and care needs to be taken near the boundary of the cubes: in order to provide an energy that is bounded below, the definition needs to avoid favoring accumulation of points near the boundary of the cubes.

Given a configuration \(\mathcal{C}\) of points in \(\mathbb{R}^{\mathrm{d}}\) and a density \(m>0\), we first define if \(\mathrm{s} \geq 0\)
\[
\mathbf{r}_{p}= \begin{cases}\frac{1}{4} \min _{q \in \mathcal{C}, q \neq p}\left(|q-p|, m^{-1 / \mathrm{d}}\right) & \text { if } p \text { is a simple point of } \mathcal{C} \text { or } \mathrm{s}<0 \\ 0 & \text { if } p \text { appears with multiplicity and } \mathrm{s} \geq 0\end{cases}
\]
the (truncated) minimal distance to nearest neighbors in the infinite configuration. Given a closed cube \(\square_{R}\), analogously to (7.1.26) we define the minimal distance relative to the cube
by
\[
\tilde{\mathrm{r}}_{p}= \begin{cases}\mathrm{r}_{p} & \text { if } p \in \square_{R}, \operatorname{dist}\left(p, \partial \square_{R}\right) \geq 2 m^{-1 / \mathrm{d}} \\ \frac{m^{-1 / \mathrm{d}}}{4} & \text { if } \operatorname{dist}\left(p, \partial \square_{R}\right) \leq m^{-1 / \mathrm{d}} \text { or } p \notin \square_{R} \\ \operatorname{tr}_{p}+(1-t) \frac{m^{-1 / \mathrm{d}}}{4} & \text { if } p \in \square_{R}, \operatorname{dist}\left(p, \partial \square_{R}\right)=(1+t) m^{-1 / \mathrm{d}}, t \in[0,1] .\end{cases}
\]
The reason for this definition is that, as in Chapter 7, it makes the energy superadditive over cells. The definition also makes \(\tilde{\mathrm{r}}\) a continuous function of the point configuration.

Let \(\mathcal{C}\) be a point configuration, for \(m \geq 0\) let \(E\) be in \(\operatorname{Elec}(\mathcal{C}, m)\). For any \(\vec{\eta}\), family of positive numbers indexed by \(\mathcal{C}\), we define the truncation of \(E\) with parameters \(\vec{\eta}\) as
\[
E_{\vec{\eta}}(x):=E(x)-\sum_{p \in \mathcal{C}} \nabla \mathrm{f}_{\eta_{p}}(x-p),
\]
where \(\mathrm{f}_{\eta}\) is as in (4.1.18). In particular we define \(E_{\mathrm{r}}\) to be \(E(x)-\sum_{p \in \mathcal{C}} \nabla \mathrm{f}_{\mathrm{r}_{p}}(x-p)\). Note that here there are contributions from points that lie outside \(\square_{R}\). We observe that
\[
-\operatorname{div}\left(|y|^{\gamma} E_{\mathrm{r}}\right)=\mathrm{c}_{\mathrm{d}}\left(\sum_{p \in \mathcal{C}} \delta_{p}^{\left(\mathrm{r}_{p}\right)}-m \delta_{\mathbb{R}^{\mathrm{d}}}\right) \quad \text { in } \mathbb{R}^{\mathrm{d}+\mathrm{k}} .
\]
This procedure is exactly the same, at the level of the electric fields, as the truncation procedure described in Chapter 4.
11.2.1. Monotonicity property and lower bound. For \(E \in \operatorname{Elec}(\mathcal{C}, m)\) and \(\square_{R}\) the closed cube centered at 0 and of sidelength \(R\), we let
\[
\begin{aligned}
& \begin{cases}11.2 .6) \quad \mathcal{F}^{\square_{R}}(E, m):= \\
\frac{1}{2 \mathrm{c}_{\mathrm{d}, \mathrm{~s}}} \int_{\square_{R} \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|E_{\breve{\Upsilon}}\right|^{2}-\frac{1}{2} \sum_{p \in \mathcal{C} \cap \square_{R}} \mathrm{~g}\left(\tilde{\mathrm{r}}_{p}\right)-m \sum_{p \in \mathcal{C} \cap \square_{R}} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{f}_{\tilde{\mathrm{r}}_{p}}(x-p) d x & \text { if all } \mathrm{r}_{p}>0 \text { for } p \in \square_{R} \\
+\infty & \text { or if } \mathrm{s}<0 \\
\text { otherwise }\end{cases}
\end{aligned}
\]
Let us emphasize that the contribution of points that lie on the boundary is counted in \(\sum \mathrm{g}\left(\tilde{\mathrm{r}}_{p}\right)\). This is meant to make \(\mathcal{F}^{\square_{R}}\) lower semi-continuous.

Let us next present a rewriting of Lemma 7.8 in this context.
Lemma 11.2 (Monotonicity). Let \(\square_{R}\) be a closed cube of size \(R\) and \(\tilde{\mathrm{r}}\) be the minimal distance of the configuration \(\mathcal{C}\) relative to \(\square_{R}\) as in (11.2.3). For any \(\vec{\eta}\) such that \(\eta_{p} \geq \tilde{\mathbf{r}}_{p}\) for all \(p\) with equality unless \(B\left(p, \eta_{p}\right) \subset \square_{R}\), we have
\[
\begin{aligned}
& \frac{1}{2} \sum_{\substack{p \neq q \in \mathcal{C} \square_{\square_{R}} \\
\operatorname{dist}\left(p, \partial \square_{R}\right) \geq \eta_{p}}}\left(\mathrm{~g}(p-q)-\mathrm{g}\left(\eta_{p}\right)\right)_{+} \\
+ & \frac{1}{2 \mathrm{c}_{\mathrm{d}, \mathrm{~s}}} \int_{\square_{R} \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|E_{\vec{\eta}}\right|^{2}-\frac{1}{2} \sum_{p \in \mathcal{C} \cap \square_{R}} \mathrm{~g}\left(\eta_{p}\right)-m \sum_{p \in \mathcal{C} \cap \square_{R}} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{f}_{\eta_{p}}(x-p) d x \leq \mathcal{F}^{\square_{R}}(E, m)
\end{aligned}
\]
with equality if \(\mathcal{C}\) is simple and all the \(B\left(p, \eta_{p}\right)\) 's are disjoint.
Proposition 11.3. For any simple configuration \(\mathcal{C}\), it holds that
\[
\sum_{p \in \mathcal{C} \cap \square_{R}} \mathrm{~g}\left(\tilde{\mathrm{r}}_{p}\right) \leq C_{1}\left(\mathcal{F}^{\square_{R}}(E, m)+\left(C_{0} m^{\frac{\mathrm{s}}{\mathrm{~d}}}+\left(\frac{1}{\mathrm{~d}} \log m\right) \mathbf{1}_{\mathrm{s}=0}\right) \mathcal{C}\left(\square_{R}\right)\right)
\]
and
\[
\int_{\square_{R} \times \mathbb{R}^{k}}|y|^{\gamma}\left|E_{\breve{r}}\right|^{2} \leq C\left(\mathcal{F}^{\square_{R}}(E, m)+\left(C_{0} m^{\frac{\mathrm{s}}{\mathrm{~d}}}+\left(\frac{1}{2 \mathrm{~d}} \log m\right) \mathbf{1}_{\mathrm{s}=0}\right) \mathcal{C}\left(\square_{R}\right)\right)
\]
for some \(C_{1}>0\) equal to 2 in the case \(\mathrm{s}=0\) and some \(C_{0}>0\) depending only on d and s.
We note in particular that
\[
\left.\mathcal{F}^{\square_{R}}(E, m)+\left(\left(\frac{1}{2 \mathrm{~d}} \log m\right) \mathbf{1}_{\mathrm{s}=0}+C_{0} m^{\frac{\mathrm{s}}{\mathrm{~d}}}\right) \mathcal{C}\left(\square_{R}\right)\right) \geq 0 .
\]

Proof. It follows the proof of Proposition 4.28. Let us choose \(\eta_{p}=\frac{1}{4} m^{-1 / \mathrm{d}}\) for all \(p\) in (11.2.7), and observe that for each \(p\) such that \(\operatorname{dist}\left(p, \partial \square_{R}\right) \geq \frac{1}{4} m^{-1 / \mathrm{d}}\), by definition (11.2.3) there exists \(q \neq p\) such that
\[
\left(\mathrm{g}(p-q)-\mathrm{g}\left(\frac{1}{4} m^{-1 / \mathrm{d}}\right)\right)_{+} \geq\left(\mathrm{g}\left(4 \mathrm{r}_{p}\right)-\mathrm{g}\left(\frac{1}{4} m^{-1 / \mathrm{d}}\right)\right)_{+} .
\]
Using that \(\int\left|\mathrm{f}_{\tilde{\mathrm{r}}}\right| \leq C_{\mathrm{s}, \mathrm{d}} \tilde{\mathrm{r}}_{p}^{\mathrm{d}-\mathrm{s}}\) by (4.2.3) and \(\tilde{\mathrm{r}}_{p} \leq m^{-1 / \mathrm{d}}\), we may thus write that
\[
\begin{aligned}
\frac{1}{2} \sum_{p \in \mathcal{C} \cap \square_{R}, \operatorname{dist}\left(p, \partial \square_{R}\right) \geq \frac{1}{4} m^{-1 / \mathrm{d}}}\left(\mathrm{~g}\left(4 \mathrm{r}_{p}\right)-\mathrm{g}\left(\frac{1}{4} m^{-1 / \mathrm{d}}\right)\right)_{+} & \leq \mathcal{F}^{\square_{R}}(E, m) \\
- & \frac{1}{2 \mathrm{c}_{\mathrm{d}, \mathrm{~s}}} \int_{\square_{R} \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|E_{\vec{\eta}}\right|^{2}+\frac{1}{2} \sum_{p \in \mathcal{C} \cap \square_{R}} \mathrm{~g}\left(\frac{1}{4} m^{-1 / \mathrm{d}}\right)+C m^{\frac{\mathrm{s}}{\mathrm{~d}}} \mathcal{C}\left(\square_{R}\right) .
\end{aligned}
\]
After rearranging terms, and adding back \(\mathrm{g}\left(\tilde{\mathrm{r}}_{p}\right)\) for the \(p\) 's such that \(\operatorname{dist}\left(p, \partial \square_{R}\right) \leq \frac{1}{4} m^{-1 / \mathrm{d}}\), we obtain (11.2.8). Inserting into the definition of \(\mathcal{F}^{\square_{R}}(E, m)\), we deduce (11.2.9). \(\square\)
11.2.2. The jellium energy. In the sequel, \(\square_{R}\) still denotes the closed cube \([-R / 2, R / 2]^{\mathrm{d}}\).

Definition 11.4 (Jellium renormalized energy for electric fields). Let \(C_{0}\) be the constant of (11.2.8) and (11.2.9). Let \(E \in \operatorname{Elec}_{m}\) i.e. satisfying (11.2.1). The Coulomb/Riesz renormalized energy of \(E\) with background \(m\) is defined by
\[
\mathcal{W}(E, m):=\limsup _{R \rightarrow \infty} \frac{1}{R^{\mathrm{d}}}\left(\mathcal{F}^{\square_{R}}(E, m)+\left(\left(\frac{1}{2 \mathrm{~d}} \log m\right) \mathbf{1}_{\mathrm{s}=0}+C_{0} m^{\frac{\mathrm{s}}{\mathrm{~d}}}\right)\left(\mathcal{C}\left(\square_{R}\right)-m R^{\mathrm{d}}\right)\right)
\]
where \(\mathcal{F}^{\square_{R}}\) is as in (11.2.6).
Note that the terms added to \(\mathcal{F}^{\square_{R}}(E, m)\) serve to control the number of points and use (11.2.10) but will eventually bring no contribution to the quantity as soon as we know that \(\mathcal{C}\left(\square_{R}\right) \sim m R^{\mathrm{d}}\), which we will show in Lemma 11.9 below.

Remark 11.5. We note that the renormalized energy controls both the electric field and the number of points. Indeed, in view of (11.2.8) and (11.2.9), there exists a constant \(C>0\) such that
\[
\limsup _{R \rightarrow \infty} \frac{1}{R^{\mathrm{d}}}\left(\int_{\square_{R} \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|E_{\breve{\mathrm{r}}}\right|^{2}+\mathcal{C}\left(\square_{R}\right)\right)<C\left(\mathcal{W}(E, m)+m\left(C_{0} m^{\frac{\mathrm{s}}{\mathrm{~d}}}+\left(\frac{1}{2 \mathrm{~d}} \log m\right) \mathbf{1}_{\mathrm{s}=0}\right)\right) .
\]
We also note that \(\mathcal{W}\) is insensitive to a compact perturbation of \(E\).

Definition 11.6 (Jellium renormalized energy for infinite point configurations). Let \(\mathcal{C}\) be a point configuration. We define the renormalized energy of \(\mathcal{C}\) with background \(m \geq 0\) as
\[
\mathbb{W}(\mathcal{C}, m):=\inf \{\mathcal{W}(E, m), E \in \operatorname{Elec}(\mathcal{C}, m), E \text { is a gradient }\}
\]
with the convention \(\inf (\varnothing)=+\infty\).
In view of (11.2.10) and the definition, we have
Remark 11.7. \(\mathcal{W}(\cdot, m)\) and \(\mathbb{W}(\cdot, m)\) are bounded below by a constant depending only on d, s and \(m\).

We have the following
Lemma 11.8. Let \(\mathcal{C}\) be fixed. Two elements of \(\operatorname{Elec}(\mathcal{C}, m)\) with finite energy which are gradients differ by a constant vector field. In particular the inf in (11.2.14) is a min.

Proof. The proof is borrowed from [LS17, Lemma 2.3] and relies on elliptic regularity theory. If \(E_{1}, E_{2}\) are two gradient vector fields in \(\operatorname{Elec}(\mathcal{C}, m)\) then \(E_{1}-E_{2}=\nabla u\) with \(u\) solving
\[
-\operatorname{div}\left(|y|^{\gamma} \nabla u\right)=0 \quad \text { in } \mathbb{R}^{\mathrm{d}+\mathrm{k}} .
\]
Moreover, the finiteness of \(\mathcal{W}\left(E_{1}, m\right)\) and \(\mathcal{W}\left(E_{2}, m\right)\) directly imply that
\[
\limsup _{R \rightarrow \infty} \frac{1}{R^{\mathrm{d}}} \int_{\square_{R} \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}|\nabla u|^{2}<\infty .
\]
The equation (11.2.15) is divergence form equation with weight \(|y|^{\gamma}\) that belongs to the socalled \(A_{2}\)-Muckenhoupt class, which makes it amenable to elliptic regularity theory. The result of [FKS82, Theorem 2.3.13] gives that there exists \(\lambda>0\) such that for any \(X \in \mathbb{R}^{\mathrm{d}+\mathrm{k}}\)
\[
\operatorname{osc}\left(\nabla_{\mathbb{R}^{\mathrm{d}}} u, B(X, r)\right) \leq C\left(\frac{1}{\int_{B(X, R)}|y|^{\gamma}} \int_{B(X, R)}|y|^{\gamma}\left|\nabla_{\mathbb{R}^{\mathrm{d}}} u\right|^{2}\right)^{\frac{1}{2}}\left(\frac{r}{R}\right)^{\lambda}
\]
where \(\operatorname{osc}(u, B(X, r))=\max _{B(X, r)} u-\min _{B(X, r)} u\). In the Coulomb case for which \(\mathrm{k}=0\) and \(\gamma=0\), this is just standard regularity estimates for harmonic functions. Inserting (11.2.16) and letting \(R \rightarrow+\infty\), we deduce that \(\operatorname{osc}\left(\nabla_{\mathbb{R}^{\mathrm{d}}} u, B(X, r)\right)=0\) which means that \(\nabla_{\mathbb{R}^{\mathrm{d}}} u\) is constant on every compact set of \(\mathbb{R}^{\mathrm{d}+\mathrm{k}}\). In the case \(\mathrm{k}=0\) this proves that \(u\) is affine, and that \(E_{1}\) and \(E_{2}\) differ by a constant vector. In the case \(\mathrm{k}=1\) this implies that \(u\) is an affine function of the \(\mathbb{R}^{\mathrm{d}}\) variables for each \(y\). Writing \(u(x, y)=a(y) \cdot x+b(y)\) and inserting back into (11.2.15), combining with the fact that \(\int_{\mathbb{R}}|y|^{\gamma}\left|\partial_{y} u\right|^{2} d y\) is convergent, finally yields that \(u\) is constant, hence the result. \(\square\)

Scaling. Let us now record some natural scaling relations. If \(E \in\) Elec \(_{m}\), we define \(\sigma_{m} E\) by
\[
\sigma_{m} E:=m^{-\frac{\mathrm{s}+1}{\mathrm{~d}}} E\left(\frac{\cdot}{m^{1 / \mathrm{d}}}\right) .
\]
We have \(\sigma_{m} E \in\) Elec \(_{1}\) and have
\[
\begin{cases}\mathcal{W}(E, m)=m^{1+\frac{\mathrm{s}}{\mathrm{~d}}} \mathcal{W}\left(\sigma_{m} E, 1\right) & \text { if } \mathrm{s} \neq 0 \\ \mathcal{W}(E, m)=m \mathcal{W}\left(\sigma_{m} E, 1\right)-\frac{1}{2 \mathrm{~d}} m \log m & \text { if } \mathrm{s}=0\end{cases}
\]
and in the same way
\[
\begin{cases}\mathbb{W}(\mathcal{C}, m)=m^{1+\frac{s}{\mathrm{~d}} \mathbb{W}\left(\sigma_{m} \mathcal{C}, 1\right)} & \text { if } \mathrm{s} \neq 0 \\ \mathbb{W}(\mathcal{C}, m)=m \mathbb{W}\left(\sigma_{m} \mathcal{C}, 1\right)-\frac{1}{2 \mathrm{~d}} m \log m & \text { if } \mathrm{s}=0 .\end{cases}
\]
11.2.3. Discrepancy and neutrality. The next property expresses that if the energy \(\mathcal{W}(E, m)\) is finite then we control well the discrepancy in large boxes of the underlying system \((\mathcal{C}, m)\), implying that the system is on average neutral and the density of points on large boxes converges to \(m\).

Lemma 11.9 (Asymptotic neutrality for configurations with finite energy). Assume \(\mathcal{W}(E, m)<\) \(\infty\) and let \(\mathcal{C}\) be associated via (11.2.1). There exists \(\varepsilon>0\) depending only on d and s , and \(C>0\) depending only on d , s and \(m\), such that
\[
\left|\mathcal{C}\left(\square_{R}\right)-m R^{\mathrm{d}}\right|^{2} \leq C R^{2 \mathrm{~d}-\varepsilon}(1+\mathcal{W}(E, m)) .
\]
In particular,
\[
\lim _{R \rightarrow+\infty} \frac{\mathcal{C}\left(\square_{R}\right)}{R^{\mathrm{d}}}=m .
\]

Proof. By scaling, it suffices to prove it for \(m=1\). We argue exactly as in Lemma 4.25 (with \(\mu\) instead of \(N \mu\) ). Recalling that \(\gamma=\mathrm{s}+2-\mathrm{k}-\mathrm{d}\) from (2.2.4), we have \(\gamma<1\), so we may find \(\varepsilon>0\) such that \(\gamma+2 \varepsilon<1\). Taking \(\delta=R^{\gamma+\varepsilon}\) in the proof of Lemma 4.25, we obtain that, letting \(D\left(\square_{R}\right)=\mathcal{C}\left(\square_{R}\right)-\left|\square_{R}\right|\),
\[
\left|D\left(\square_{R}\right)\right|^{2} \leq C R^{2(\mathrm{~d}-1+\gamma+\varepsilon)}+\frac{R^{\mathrm{d}+\gamma}}{R^{\gamma+\varepsilon}} \int_{\left(\square_{R+1} \backslash \square_{R-1}\right) \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|E_{\breve{\Upsilon}}\right|^{2} .
\]

In view of (11.2.13) we have
\[
\int_{\square_{R+1} \times \mathbb{R}^{\mathrm{d}+\mathrm{k}}}|y|^{\gamma}\left|E_{\breve{r}}\right|^{2} \leq C R^{\mathrm{d}}(\mathcal{W}(E, 1)+1) .
\]
Inserting this and \(\gamma+\varepsilon<1-\varepsilon\) into (11.2.21), we obtain
\[
\left|D\left(\square_{R}\right)\right|^{2} \leq C R^{2 \mathrm{~d}-\varepsilon}+C R^{2 \mathrm{~d}-\varepsilon} \mathcal{W}(E, 1) .
\]
Dividing by \(R^{\mathrm{d}}\) and letting \(R \rightarrow \infty\), we get (11.2.20) as well. \(\square\)

In view of the definition (11.2.12), we thus have
Corollary 11.10. If \(\mathcal{W}(E, m)<\infty\) then
\[
\mathcal{W}(E, m)=\limsup _{R \rightarrow \infty} \frac{1}{R^{\mathrm{d}}} \mathcal{F}^{\square_{R}}(E, m) .
\]

The work [GS21] presents criteria for \(\mathbb{W}\) to be finite in the case \(\mathrm{s}=0, \mathrm{~d}=2\). For instance, discrepancies in balls of radius \(R\) that grow less than \(R^{1-\varepsilon}\) suffice. Recently, [HL24] pushed the question further by examining, still in two dimensions, the link between hyperuniformity, finite \(\mathbb{W}\) and Wasserstein distance to the Lebesgue measure, for stationary point processes. In particular they show that finite \(\mathbb{W}\) is equivalent to a certain quantitative hyperuniformity property.

\subsection*{11.3. The case of periodic configurations}

For periodic configurations, \(\mathbb{W}\) can be computed and expressed as a sum of pairwise periodized Coulomb or Riesz interactions between the points. By periodic configuration, we mean a configuration on the fundamental cell of a torus, repeated periodically, which can be viewed as a configuration of \(N\) points on a torus (cf. Fig. 11.1).

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/3ed073c3-ea7d-4ae2-ad19-0e6af763acde-233.jpg?height=506&width=869&top_left_y=612&top_left_x=612}
\captionsetup{labelformat=empty}
\caption{Figure 11.1. Periodic configurations}
\end{figure}

Proposition 11.11 (Explicit form of the energy in the periodic case). Let \(a_{1}, \ldots, a_{N}\) be \(N\) points in a torus \(\mathbb{T}\) of volume \(n\) in \(\mathbb{R}^{\mathrm{d}}\). Let \(\mathcal{C}\) denote the infinite configuration on \(\mathbb{R}^{\mathrm{d}}\) obtained by reproducing periodically \(a_{1}, \ldots, a_{N}\). If \(\mathrm{s} \geq 0\) and there is a multiple point, then for any \(E \in \operatorname{Elec}(\mathcal{C}, 1)\), we have \(\mathcal{W}(E)=+\infty\). Otherwise, letting \(H\) be solution to
\[
-\operatorname{div}\left(|y|^{\gamma} \nabla H\right)=\mathrm{c}_{\mathrm{d}, \mathrm{~s}}\left(\sum_{i=1}^{N} \delta_{a_{i}}-\delta_{\mathbb{R}^{\mathrm{d}}}\right) \quad \text { in } \mathbb{T} \times \mathbb{R}^{\mathrm{k}}, \quad \int_{\mathbb{T}} H=0,
\]
then seen as a periodic function in \(\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{k}}\), any periodic \(E \in \operatorname{Elec}(\mathcal{C}, 1)\) satisfies
\[
\mathcal{W}(E, 1) \geq \mathcal{W}(\nabla H, 1)=\frac{\mathrm{c}_{\mathrm{d}, \mathrm{~s}}}{2 N} \sum_{i \neq j} G\left(a_{i}-a_{j}\right)+\frac{\mathrm{c}_{\mathrm{d}, \mathrm{~s}}}{2} \lim _{x \rightarrow 0}\left(G-\frac{\mathrm{g}}{\mathrm{c}_{\mathrm{d}, \mathrm{~s}}}\right)
\]
where \(G\), the fractional Green function of the torus, solves
\[
(-\Delta)^{\frac{\mathrm{d}-\mathrm{s}}{2}} G=\delta_{0}-\frac{1}{|\mathbb{T}|} \quad \text { over } \mathbb{T}, \quad \int_{\mathbb{T}} G=0 .
\]

Note the similarity with "doubly periodic" Coulomb gases such as studied in [For06].
Remark 11.12. 1) The limit appearing in this definition is called the Madelung constant of the torus.
2) In the case \(\mathrm{d}=1\) and \(\mathrm{s}=0\), an explicit formula for \(G\) is available (see for instance [BS13]):
\[
G(x)=-\frac{1}{2 \pi} \log \left|2 \sin \frac{\pi x}{N}\right| .
\]
For other values of s in \(\mathrm{d}=1\), we have (see [PS17])
\[
G(x)=2 \frac{N^{2 \alpha-1}}{(2 \pi)^{2 \alpha} \Gamma(2 \alpha)} \int_{0}^{\infty} \frac{t^{2 \alpha-1}\left(e^{t} \cos \left(\frac{2 \pi}{N} x\right)-1\right)}{1-2 e^{t} \cos \left(\frac{2 \pi}{N} x\right)+e^{2 t}} d t .
\]
3) One can expand \(G\) in Fourier series, then Eisenstein series appear, in particular there is a direct expression of \(\mathbb{W}\) for a lattice configuration \((N=1)\) in terms of the Eisenstein series of the lattice, see the proof of Theorem 11.2 below.

One can also use these formulae valid in the periodic situation and extend them to nonperiodic configurations in order to provide alternative definitions of a Coulomb / Riesz jellium energy, and compare them with the definition in \(\mathbb{W}\). This, and the comparison, is done in the context of random point processes [Leb16]. In [BS13] this is used to compute \(\mathbb{W}\) and its variants for some explicit point processes and use it as a measure of their rigidity.

Proof. It suffices to consider the case of simple points. The first inequality in (11.3.2) follows from the projection lemma, Lemma 7.1, adapted to the periodic setting: set \(X=\) \(E-\nabla H\) and observe that \(X\) satisfies \(\operatorname{div}\left(|y|^{\gamma} X\right)=0\). Then write
\[
\int_{\mathbb{T} \times \mathbb{R}^{k}}|y|^{\gamma}\left|E_{\mathrm{r}}\right|^{2}=\int_{\mathbb{T} \times \mathbb{R}^{k}}|y|^{\gamma}\left|\nabla H_{\mathrm{r}}+X\right|^{2}=\int_{\mathbb{T} \times \mathbb{R}^{k}}|y|^{\gamma}\left|\nabla H_{\mathrm{r}}\right|^{2}+|y|^{\gamma}|X|^{2}+2|y|^{\gamma} \nabla H_{\mathrm{r}} \cdot X
\]
and the last term in the right-hand side vanishes after integration by parts since \(\operatorname{div}\left(|y|^{\gamma} X\right)=\) 0.

Let us now turn to the proof of the equality in (11.3.2). Let \(\eta<\min _{i=1}^{n} \mathrm{r}_{i}\) and \(\vec{\eta}\) the vector in \(\mathbb{R}^{n}\) of entries all equal to \(\eta\). Let \(H\) be the solution of (11.3.1). As in Sections 2.2.1 and 4.1.3, the function \(G\) solving (11.3.3) also satisfies
\[
-\operatorname{div}\left(|y|^{\gamma} \nabla G\right)=\mathrm{c}_{\mathrm{d}, \mathrm{~s}}\left(\delta_{0}-\frac{1}{N} \delta_{\mathbb{R}^{\mathrm{d}}}\right) \quad \text { in } \mathbb{T} \times \mathbb{R}^{\mathrm{k}} .
\]
We then deduce that
\[
H(x)=c_{\mathrm{d}, \mathrm{~s}} \sum_{i=1}^{N} G\left(x-a_{i}\right)
\]
with \(G\) the Green function defined in the proposition, and thus
\[
H_{\vec{\eta}}(x)=\mathrm{c}_{\mathrm{d}, \mathrm{~s}} \sum_{i=1}^{N} G\left(x-a_{i}\right)-\sum_{i=1}^{N} \mathrm{f}_{\eta_{i}}\left(x-a_{i}\right) .
\]
Also \(G=\frac{1}{\mathrm{c}_{\mathrm{d}, \mathrm{s}}} \mathrm{g}+\phi\) with \(\phi\) a continuous function. Since the \(B\left(a_{i}, \mathrm{r}_{i}\right)\) are disjoint, by definition (11.2.12) and the equality case in (11.2.7), we have
\[
\begin{aligned}
\mathcal{W}(\nabla H, 1)=\frac{1}{|\mathbb{T}|} & \left(\frac{1}{2 \mathrm{c}_{\mathrm{d}, \mathrm{~s}}} \int_{\mathbb{T} \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|\nabla H_{\mathrm{r}}\right|^{2}-\frac{1}{2} \sum_{i=1}^{N} \mathrm{~g}\left(\mathrm{r}_{i}\right)-\sum_{i=1}^{N} \int \mathrm{f}_{\mathrm{r}_{i}}\left(x-a_{i}\right) d x\right) \\
& =\frac{1}{|\mathbb{T}|}\left(\frac{1}{2 \mathrm{c}_{\mathrm{d}, \mathrm{~s}}} \int_{\mathbb{T} \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|\nabla H_{\vec{\eta}}\right|^{2}-\frac{1}{2} \sum_{i=1}^{N} \mathrm{~g}(\eta)-\sum_{i=1}^{N} \int \mathrm{f}_{\eta}\left(x-a_{i}\right) d x\right) .
\end{aligned}
\]

Inserting the above and using Green's formula, we have on the other hand
\[
\begin{aligned}
& \int_{\mathbb{T} \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|\nabla H_{\vec{\eta}}\right|^{2}=-\int_{\mathbb{T} \times \mathbb{R}^{\mathrm{k}}} H_{\vec{\eta}} \operatorname{div}\left(|y|^{\gamma} \nabla H_{\vec{\eta}}\right) \\
& \quad=\mathrm{c}_{\mathrm{d}, \mathrm{~s}} \int_{\mathbb{T} \times \mathbb{R}^{\mathrm{k}}}\left(\mathrm{c}_{\mathrm{d}, \mathrm{~s}} \sum_{i=1}^{N} G\left(x-a_{i}\right)-\sum_{i=1}^{N} \mathrm{f}_{\eta}\left(x-a_{i}\right)\right)\left(\sum_{j=1}^{N} \delta_{a_{j}}^{(\eta)}-\frac{1}{n} \delta_{\mathbb{R}^{\mathrm{d}}}\right)(x) \\
& \quad \quad=\mathrm{c}_{\mathrm{d}, \mathrm{~s}} N\left(\mathrm{~g}(\eta)+\mathrm{c}_{\mathrm{d}, \mathrm{~s}} \phi(0)\right)+\mathrm{c}_{\mathrm{d}, \mathrm{~s}}^{2} \sum_{i \neq j} G\left(a_{i}-a_{j}\right)+\mathrm{c}_{\mathrm{d}, \mathrm{~s}} \int_{B(0, \eta)} \mathrm{f}_{\eta}+o_{\eta}(1)
\end{aligned}
\]
where we used the disjointness of the balls, that \(\mathrm{f}_{\eta}\) vanishes on \(\partial B(0, \eta)\) where \(\delta_{0}^{(\eta)}\) is supported, and that \(\int_{\mathbb{T}} G=0\). Letting \(\eta \rightarrow 0\), in view of (4.1.27), we obtain (11.3.2). \(\square\)

\subsection*{11.4. Existence of minimizers}

In Corollary 12.4 in the next chapter, we will prove that the minima of \(\mathcal{W}(\cdot, 1)\) and \(\mathbb{W}(\cdot, 1)\) are achieved and are equal. We now show the following, which relies on the screening procedure.

Proposition 11.13. For any \(m>0\), any \(\mathrm{s}, \mathrm{d}\) with \(\mathrm{s} \in[\mathrm{d}-2, \mathrm{~d}), \inf \mathcal{W}(\cdot, m)\) is finite. Moreover, F being as in (7.1.22), we have
\[
\lim _{R \rightarrow \infty}\left(\frac{1}{R^{\mathrm{d}}} \inf \mathrm{~F}\left(\cdot, m, \square_{R}\right)\right) \leq \min \mathcal{W}(\cdot, m)
\]
and
\[
\min \mathcal{W}(\cdot, m)=\lim _{R \rightarrow \infty E} \min _{(R \mathbb{Z})^{\mathrm{d}}-\text { periodic }} \mathcal{W}(E, m) \text {, }
\]
with the limits taken along sequences of \(R\) 's such that \(R^{\mathrm{d}} m\) are integers.
Proof. By scaling we reduce to the case \(m=1\). We note that the periodic case of Proposition 11.11 implies that \(\inf \mathcal{W}(\cdot, 1)<+\infty\).

Let \(\left(E_{k}\right)_{k \in \mathbb{N}}\) be a sequence such that
\[
\mathcal{W}\left(E_{k}, 1\right) \leq \inf \mathcal{W}(\cdot, 1)+\frac{1}{k}
\]
and let \(\left(\mathcal{C}_{k}\right)_{k}\) be the associated configurations. In view of (11.2.12) and Lemma 11.9 we must thus have that there exists \(C>0\) such that for all \(R>1\)
\[
\left|\mathcal{C}_{k}\left(\square_{R}\right)\right| \leq C R^{\mathrm{d}}
\]
and
\[
\mathcal{F}^{\square_{R}}\left(E_{k}, 1\right) \leq\left(\inf \mathcal{W}(\cdot, 1)+\frac{1}{k}+o_{R}(1)\right) R^{\mathrm{d}} .
\]

In the Coulomb case, we may now argue exactly as in the proof of Theorem 8.1 and apply the screening result of Proposition 7.18 in any cube \(\square_{R}\) of quantized volume. It provides us with a screened configuration \(X_{R}\) such that
\[
\mathrm{F}\left(X_{R}, 1, \square_{R}\right) \leq \mathcal{F}^{\square_{R}}\left(E_{k}, 1\right)+o\left(R^{\mathrm{d}}\right) \leq\left(\inf \mathcal{W}(\cdot, 1)+\frac{1}{k}+o_{R}(1)\right) R^{\mathrm{d}}
\]
where F is defined in (7.1.22) in terms of the solution to the Neumann potential (7.1.1) which we define by \(u_{k, R}\). This proves (11.4.1).

The configuration \(X_{R}\) can then be periodized into an infinite periodic configuration \(\mathcal{C}_{k, R}\) on \(\mathbb{R}^{\mathrm{d}}\), and \(\nabla u_{k, R}\) periodized into a periodic vector field \(E_{k, R} \in \operatorname{Elec}\left(\mathcal{C}_{k, R}, 1\right)\) over \(\mathbb{R}^{\mathrm{d}}\). By periodicity and definition (11.2.12) we have
\[
\mathcal{W}\left(E_{k, R}, 1\right)=\mathrm{F}\left(X_{R}, \square_{R}\right) .
\]
In view of (11.4.5), letting \(k \rightarrow \infty\) and \(R \rightarrow \infty\), we deduce the inequality
\[
\lim _{R \rightarrow \infty} \min _{E \text { is }(R \mathbb{Z})^{\mathrm{d}} \text {-periodic }} \mathcal{W}(E, 1) \leq \inf \mathcal{W}(\cdot, 1)
\]
while the converse inequality is trivial.
In the Riesz cases, we use instead the screening result of [PS17]. \(\square\)

Remark 11.14. In the definition (11.2.12) we have used cubes, where other shapes could be used (for instance balls, ellipsoids...). One may show, using screening and the method of the following chapter, that while the value of \(\mathcal{W}(E, m)\) may depend on the shape used, the minimum \(\min \mathcal{W}\) does not, as long as the shapes remain nondegenerate.

\subsection*{11.5. Minimization of \(\mathbb{W}\) and the crystallization conjecture}

We have seen that the minima of \(\mathbb{W}\) can be achieved as limits of the minima over periodic configurations (with respect to larger and larger tori). On the other hand, Proposition 11.11 provides a more explicit expression for periodic configurations. In the one-dimensional case only, we know how to use this expression (11.3.2) to identify the minimum over periodic configurations : a convexity argument, for which we refer to [SS15a, Prop. 2.3] and [Leb15], shows that the minimum is achieved when the points are equally spaced, in other words for the lattice or crystalline distribution \(\mathbb{Z}\). There is no uniqueness of minimizers since as we have seen, \(\mathbb{W}\) is unchanged under a compact perturbation of the configuration, however a uniqueness result can be proven when viewing \(\mathbb{W}\) as a function of stationary point processes, cf. [Leb15, EHL21].

In higher dimension, determining the value of min \(\mathbb{W}\) is a much more delicate question. The solution is known only in dimension 8 and 24, thanks to the resolution of the Cohn-Kumar conjecture by Cohn-Kumar-Miller-Radchenko-Viazovska [CKM \({ }^{+}\)22].

To describe this conjecture, let us define a point configuration \(\mathcal{C}\) to be a nonempty, discrete, closed subset of Euclidean space \(\mathbb{R}^{\mathrm{d}}\). For \(p: \mathbb{R}_{+} \rightarrow \mathbb{R}\) any function, let the (lower) \(p\)-energy of \(\mathcal{C}\) be
\[
E_{p}(\mathcal{C}):=\liminf _{R \rightarrow \infty} \frac{1}{\left|\mathcal{C} \cap B_{R}\right|} \sum_{x, y \in \mathcal{C} \cap B_{R}, x \neq y} p(|x-y|)
\]
where \(B_{R}\) is the ball of center 0 and radius \(R\) in \(\mathbb{R}^{\mathrm{d}}\). (Note this \(E_{p}\) has nothing to do with the electric field \(E\) encountered previously). Finding the minimum of \(E_{p}\) belongs to the wider class of (in general difficult) crystallization problems, see [BL15] for a review. Such questions are fundamental in order to understand the crystalline structure of matter. They also arise in the arrangement of Fekete points [SK97]. One should immediately stress that there are very few positive results in that direction in the literature, in fact it is very rare to have a proof that the solution to any minimization problem is periodic. Some exceptions include the two-dimensional sphere packing problem, for which Radin [Rad81] showed that the minimizer is the triangular lattice, and an extension of this by Theil [The06] for a class of very short range

Lennard-Jones potentials. The techniques used there do not apply to Coulomb interactions, which are much longer range. Another positive result from [BPT14] shows the optimality of the triangular lattice for the question of minimizing the (normalized) \(\left\|\sum_{p} \delta_{p}-1\right\|_{\text {Lip }^{*}}\) over point configurations.

