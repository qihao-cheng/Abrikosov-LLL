Step 1: reducing to good number of points and good energy. Since \(R\) is large enough, we may include \(\square_{R}\) in a hyperrectangle \(Q_{R}\) such that \(\overline{\mathrm{n}}=\mu\left(Q_{R}\right)\) is an integer and \(\left|Q_{R}\right|-\left|\square_{R}\right|=O\left(R^{\mathrm{d}-1}\right)=o\left(R^{\mathrm{d}}\right)\).

Let us denote by \(n\) the number of points a configuration has in \(Q_{R}\). Since we assume \(R \gg \rho_{\beta} \geq C \max \left(\beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}, 1\right)\), for \(\kappa\) small enough we have from (5.2.27) that \(R^{2-3 \kappa} \geq \chi(\beta)\) in all dimensions, hence in view of the local laws in the form (8.4.2) and (8.4.3) we may write that for some \(\kappa>0\)
\[
\mathbb{Q}_{N, \beta}\left(\mu_{N}\right)\left\{|n-\overline{\mathrm{n}}| \geq R^{\mathrm{d}-\kappa}\right\} \leq \exp \left(-C \beta R^{\mathrm{d}+\kappa}\right)
\]
and
\[
\mathbb{Q}_{N, \beta}\left(\mu_{N}\right)\left\{\sup _{x} \int_{\square_{R^{1+\kappa / \mathrm{d}}}}\left|\nabla u_{\tilde{\mathrm{r}}}\right|^{2} \geq C \chi(\beta) R^{\mathrm{d}+\kappa}\right\} \leq \exp \left(-\chi(\beta) \beta R^{\mathrm{d}+\kappa}\right)
\]
for some \(C\) large enough independent of \(R\) and \(\beta\). Hence we may restrict the study to the event
\[
\mathcal{B}=\left\{|n-\overline{\mathrm{n}}| \leq R^{\mathrm{d}-\kappa}, \sup _{x} \int_{\square_{R^{1+\kappa / \mathrm{d}}}}\left|\nabla u_{\tilde{\mathrm{r}}}\right|^{2} \leq \chi(\beta) R^{\mathrm{d}+\kappa}\right\},
\]
since the complement has a probability which is negligible in the speed we are interested in. In particular, such configurations are screenable.

Step 2: upper bound. We recall that \(P_{N}^{x_{0}^{N}, R}\) is defined in (12.1.2). Using (7.1.25) and Lemma 7.17 we have
\[
\begin{aligned}
& \mathfrak{P}_{N, \beta}^{x_{0}, R}\left(B(P, \varepsilon) \cap P_{N}^{x_{0}^{N}, R}[\mathcal{B}]\right) \\
& \quad=\frac{1}{N^{N} \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}\right)} \int_{\left\{P_{N}^{x_{0}^{N}}, R\right.} \exp \left(-\beta \mathrm{F}\left(X_{N}^{\prime}\right) \in B(P, \varepsilon)\right\} \cap \mathcal{B} \\
& \left.\left.\quad \leq \frac{1}{N^{N} \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}\right)}, \mathbb{R}^{\mathbf{d}}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes N}\left(X_{N}\right) \\
& \quad \int_{\left\{P_{N}^{x_{0}^{N}}, R\right.}{ }_{\left.\left[X_{N}\right] \in B(P, \varepsilon)\right\} \cap \mathcal{B}} \exp \left(-\beta \mathrm{G}_{\mathbb{R}^{\mathrm{d}}}^{\text {inn }}\left(\left.X_{N}^{\prime}\right|_{Q_{R}}, \mu_{N}^{\prime}, Q_{R}\right)-\beta \mathrm{G}_{\mathbb{R}^{\mathrm{d}}}^{\text {out }}\left(\left.X_{N}^{\prime}\right|_{Q_{R}^{c}}, \mu_{N}^{\prime}, Q_{R}^{c}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes N}\left(X_{N}\right)
\end{aligned}
\]
Splitting up the events as in the proof of Theorem 8.2 with \(n\) being the number of points of the configuration which belong to \(Q_{R}\), and using that \(P_{N}^{\left.x_{0}^{N}, R_{[ } X_{N}\right]}\) depends only on the configuration in \(\square_{R}\) hence in \(Q_{R}\), we may then write
\[
\begin{aligned}
& \mathfrak{P}_{N, \beta}^{x_{0}, R}\left(B(P, \varepsilon) \cap P_{N}^{x_{0}^{N}, R}[\mathcal{B}]\right) \\
& \leq \frac{1}{N^{N} \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}\right)} \sum_{n=\mathrm{n}-R^{\mathrm{d}-\kappa}}^{\mathrm{n}+R^{\mathrm{d}-\kappa}} \frac{N!}{n!(N-n)!} \int_{\mathcal{B}_{n} \cap\left(Q_{R}^{c}\right)^{N-n}} \exp \left(-\beta \mathrm{G}_{\mathbb{R}^{\mathrm{d}}}^{\text {out }}\left(\cdot, \mu_{N}^{\prime}, Q_{R}^{c}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes(N-n)} \\
& \quad \times \int_{\left(Q_{R}\right)^{n} \cap\left\{P_{N}^{x_{0}^{N}, R}{ }_{\left.\left[N^{-1 / \mathrm{d}} X_{n}\right] \in B(P, \varepsilon)\right\}}\right.} \exp \left(-\beta \mathrm{G}_{\mathbb{R}^{\mathrm{d}}}^{\text {inn }}\left(\cdot, \mu_{N}^{\prime}, Q_{R}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes n},
\end{aligned}
\]
where \(\mathcal{B}_{n}\) is \(\mathcal{B}\) intersected with the event that \(X_{N}^{\prime}\) has \(n\) points in \(Q_{R}\). Then, (8.3.20) applied with \(L\) such that \(R \gg L \gg \rho_{\beta}\) and combined with Remark 8.4 yields
\[
\begin{aligned}
& \int_{\mathcal{B}_{n} \cap\left(Q_{R}^{c}\right)^{N-n}} \exp \left(-\beta \mathrm{G}_{\mathbb{R}^{\mathrm{d}}}^{\text {out }}\left(\cdot, \mu_{N}^{\prime}, Q_{R}^{c}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes(N-n)} \\
& \quad \leq \frac{(N-n)!(N-\overline{\mathrm{n}})^{N-\overline{\mathrm{n}}}}{(N-\overline{\mathrm{n}})!} \mathrm{K}_{\beta}\left(\mu_{N}^{\prime}, Q_{R}^{c}\right) \exp \left(C(\beta \chi(\beta)+1) o\left(R^{\mathrm{d}}\right)\right),
\end{aligned}
\]
with \(C\) independent of \(\beta\).
We next apply Lemma 13.5 in \(Q_{R}\) with \(m=\mu\left(x_{0}\right)\) to obtain that
\[
\begin{aligned}
\frac{1}{\left|Q_{R}\right|} \log \left(\frac { 1 } { \overline { \mathrm { n } } ^ { n } } ( \mu _ { N } ^ { \prime } ) ^ { \otimes n } \left\{X_{n} \in\left(Q_{R}\right)^{n}, P_{N}^{x_{0}^{N}, R}\left[N^{-1 / \mathrm{d}}\right.\right.\right. & \left.\left.\left.X_{n}\right] \in B(P, \varepsilon)\right\}\right) \\
& =-\operatorname{ent}\left[P \mid \Pi^{\mu\left(x_{0}\right)}\right]+o_{\varepsilon}(1)+o_{N}(1) .
\end{aligned}
\]
Technically, we used that the restriction of \(\left(\mu_{N}^{\prime} / \int_{Q_{R}} \mu_{N}^{\prime}\right)^{\otimes n}\) to \(Q_{R}\) is asymptotic to an \(n\)-point Bernoulli process, the fact that \(\overline{\mathrm{n}}=\mu\left(Q_{R}\right)\) and \(|n-\overline{\mathrm{n}}|=o\left(R^{\mathrm{d}}\right)\). We may rewrite this as
\[
\begin{aligned}
\log \left(\mu_{N}^{\prime}\right)^{\otimes n}\left\{X_{n} \in\left(Q_{R}\right)^{n}, P_{N}^{x_{0}^{N}},\right. & \left.\left.R_{[ } N^{-1 / \mathrm{d}} X_{n}\right] \in B(P, \varepsilon)\right\} \\
& =-R^{\mathrm{d}} \operatorname{ent}\left[P \mid \Pi^{\mu\left(x_{0}\right)}\right]+n \log \overline{\mathrm{n}}+R^{\mathrm{d}}\left(o_{\varepsilon}(1)+o_{N}(1)\right) .
\end{aligned}
\]

Moreover, the same proof as that of Proposition 12.2 (applied to \(\mathrm{G}_{\mathbb{R}^{\mathrm{d}}}^{\text {inn }}\) instead of F) yields that
\[
\liminf _{N \rightarrow \infty} \frac{1}{\left|Q_{R}\right|} \mathrm{G}_{\mathbb{R}^{\mathrm{d}}}^{\operatorname{inn}}\left(X_{n}, \mu_{N}^{\prime}, Q_{R}\right) \geq \int \mathbb{W}\left(\mathcal{C}, \mu\left(x_{0}\right)\right) d P^{\prime}(\mathcal{C})
\]
where \(P^{\prime}\) is the limit, up to extraction, of \(P_{N}^{x_{0}^{N}, R_{[ }}\left[X_{n}\right]\). In addition, from the lower semicontinuity of Lemma 12.5, we deduce with the fact that \(\left|Q_{R}\right|=R^{\mathrm{d}}+o\left(R^{\mathrm{d}}\right)\), that if \(P_{N}^{x_{0}^{N}, R_{[ }}\left[X_{n}\right] \in\) \(B(P, \varepsilon)\) then
\[
\liminf _{N \rightarrow \infty} \frac{1}{R^{\mathrm{d}}} \mathrm{G}_{\mathbb{R}^{\mathrm{d}}}^{\operatorname{inn}}\left(X_{n}, \mu_{N}^{\prime}, Q_{R}\right) \geq \int \mathbb{W}\left(\mathcal{C}, \mu\left(x_{0}\right)\right) d P(\mathcal{C})-o_{\varepsilon}(1) .
\]
Denoting \(\mathbb{W}(P, m)\) for \(\int \mathbb{W}(\mathcal{C}, m) d P(\mathcal{C})\), combining this with (13.2.50) and inserting them into (13.2.48) leads to
\[
\begin{aligned}
& \mathfrak{P}_{N, \beta}^{x_{0}, R}\left(B(P, \varepsilon) \cap P_{N}^{x_{0}, R}(\mathcal{B})\right) \\
\leq & \exp \left(-R^{\mathrm{d}}\left(\beta \mathbb{W}\left(P, \mu\left(x_{0}\right)\right)+\operatorname{ent}\left[P \mid \Pi^{\mu\left(x_{0}\right)}\right]+(1+\beta) o_{\varepsilon, N}(1)+C \beta \chi(\beta) R^{-\kappa}\right)\right) \\
& \quad \times \sum_{n=\overline{\mathrm{n}}-R^{\mathrm{d}-\kappa}} \frac{1}{N^{N} \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}, \mathbb{R}^{\mathrm{d}}\right)} \frac{N!}{(N-\overline{\mathrm{n}})!} \frac{(N-\overline{\mathrm{n}})^{N-\overline{\mathrm{n}}} \overline{\mathrm{n}}^{n}}{n!} \mathrm{K}_{\beta}\left(\mu_{N}^{\prime}, Q_{R}^{c}\right) .
\end{aligned}
\]
On the other hand using (7.1.17), we have
\[
\mathrm{K}_{\beta}\left(\mu_{N}^{\prime}\right) \geq \frac{N!N^{-N}}{\mathrm{n}!(N-\mathrm{n})!\overline{\mathrm{n}}^{-\overline{\mathrm{n}}}(N-\overline{\mathrm{n}})^{-(N-\overline{\mathrm{n}})}} \mathrm{K}_{\beta}\left(Q_{R}, \mu_{N}^{\prime}\right) \mathrm{K}_{\beta}\left(\mu_{N}^{\prime}, Q_{R}^{c}\right),
\]
and inserting this into (13.2.51), we find
\[
\begin{aligned}
& \mathfrak{P}_{N, \beta}^{x_{0}, R}\left(B(P, \varepsilon) \cap P_{N}^{x_{0}^{N}, R}(\mathcal{B})\right) \\
& \quad \leq \sum_{n=\overline{\mathrm{n}}-R^{\mathrm{d}-\kappa}}^{\overline{\mathrm{n}}+R^{\mathrm{d}-\kappa}} \exp \left(-R^{\mathrm{d}}\left(\beta \mathbb{W}\left(P, \mu\left(x_{0}\right)\right)+\operatorname{ent}\left[P \mid \Pi^{\mu\left(x_{0}\right)}\right]+(1+\beta) o_{\varepsilon, N}(1)\right)\right) \frac{\overline{\mathrm{n}!}}{n!} \overline{\mathrm{n}}^{n-\overline{\mathrm{n}}} \frac{1}{\mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}, Q_{R}\right)} .
\end{aligned}
\]
We note that \(\log \overline{\mathrm{n}}^{n-\overline{\mathrm{n}}}=O\left(R^{\mathrm{d}-\kappa} \log R\right)=o\left(R^{\mathrm{d}}\right)\) and similarly \(\log \frac{\overline{\mathrm{n}}!}{n!}=o\left(R^{\mathrm{d}}\right)\) for \(|n-\overline{\mathrm{n}}| \leq\) \(R^{\mathrm{d}-\kappa}\), hence bounding the sum by the number of terms which is \(O\left(R^{\mathrm{d}-\kappa}\right)\) and reabsorbing this factor into the errors, we find the upper bound
\[
\begin{aligned}
\log \mathfrak{P}_{N, \beta}^{x_{0}, R} & \left(B(P, \varepsilon) \cap P_{N}^{x_{0}^{N}}, R[\mathcal{B}]\right) \\
& \leq-R^{\mathrm{d}}\left(\beta \mathbb{W}(P, m)+\operatorname{ent}\left[P \mid \Pi^{m}\right]+(1+\beta) o_{\varepsilon, N}(1)\right)-\log \mathrm{K}_{\beta}\left(\mu_{N}^{\prime}, Q_{R}\right)
\end{aligned}
\]
where we used that \(R \gg \rho_{\beta}\).
Step 3: lower bound. We claim that given any \(P\) such that \(\mathbb{W}\left(P, \mu\left(x_{0}\right)\right)+\operatorname{ent}\left[P \mid \Pi^{\mu\left(x_{0}\right)}\right]\) is finite, we can construct a family \(A\) of configurations \(X_{\overline{\mathrm{n}}}\) of \(\overline{\mathrm{n}}\) points in \(Q_{R}\) such that \(P_{N}^{x_{0}^{N}, R_{[ }}\left[X_{\overline{\mathrm{n}}}\right] \in B(P, \varepsilon)\),
\[
\mathrm{F}\left(X_{\overline{\mathrm{n}}}, \mu_{N}^{\prime}, Q_{R}\right) \leq R^{\mathrm{d}} \mathbb{W}\left(P, \mu\left(x_{0}\right)\right)+o\left(R^{\mathrm{d}}\right)
\]
uniformly in \(A\), and
\[
\log \left(\mu_{N}^{\prime}\right)^{\otimes \overline{\mathrm{n}}}(A)=-R^{\mathrm{d}} \operatorname{ent}\left[P \mid \Pi^{\mu\left(x_{0}\right)}\right]+\overline{\mathrm{n}} \log \overline{\mathrm{n}}+R^{\mathrm{d}}\left(o_{\varepsilon}(1)+o_{N}(1)\right) .
\]

This follows the same steps as the lower bound in the proof of Theorem 13.1, i.e. it is done by sampling configurations whose local empirical field \(P_{N}^{x_{0}^{N}, R}\) is close to \(P\) and screening them in \(Q_{R}\) which still keeps \(P_{N}^{x_{0}^{N}, R}\) close to \(P\). It is however an easier setting since we do not have to partition into rectangles.

We may thus write with the help of (7.1.29)
\[
\begin{aligned}
& \mathfrak{P}_{N, \beta}^{x_{0}^{N}, R}(B(P, \varepsilon)) \\
& \quad=\frac{1}{N^{N} \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}\right)} \int_{P_{N}^{x_{0}^{N}, R}\left(X_{N}\right) \in B(P, \varepsilon)} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mu_{N}^{\prime}, \mathbb{R}^{\mathrm{d}}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes N}\left(X_{N}\right) \\
& \quad \geq \frac{1}{N^{N} \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}\right)} \frac{N!}{\overline{\mathrm{n}!}(N-\overline{\mathrm{n}})!} \int_{\left(Q_{R}^{c}\right)^{N-\overline{\mathrm{n}}}} \exp \left(-\beta \mathrm{F}\left(\cdot, \mu_{N}^{\prime}, Q_{R}^{c}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes(N-\overline{\mathrm{n}})}\left(X_{N}\right) \\
& \quad \times \int_{A} \exp \left(-\beta \mathrm{F}\left(X_{\overline{\mathrm{n}}}, \mu_{N}^{\prime}, Q_{R}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes \overline{\mathrm{n}}}\left(X_{\overline{\mathrm{n}}}\right) \\
& \quad=\frac{\mathrm{K}_{\beta}\left(\mu_{N}^{\prime}, Q_{R}^{c}\right)}{N^{N} \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}\right)} \frac{N!}{\overline{\mathrm{n}!}(N-\overline{\mathrm{n}})!(N-\overline{\mathrm{n}})^{-(N-\overline{\mathrm{n}})}} \int_{A} \exp \left(-\beta \mathrm{F}\left(X_{\overline{\mathrm{n}}}, \mu_{N}^{\prime}, Q_{R}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes \overline{\mathrm{n}}}\left(X_{\overline{\mathrm{n}}}\right)
\end{aligned}
\]
But in view of (8.4.9) we have
\[
\log \mathrm{K}_{\beta}\left(\mu_{N}^{\prime}\right)=\log \mathrm{K}_{\beta}\left(\mu_{N}^{\prime}, Q_{R}\right)+\log \mathrm{K}_{\beta}\left(\mu_{N}^{\prime}, Q_{R}^{c}\right)+o\left((1+\beta \chi(\beta)) R^{\mathrm{d}}\right)
\]
so in view of (13.2.53) and (13.2.54) and using Stirling's formula, we conclude that
\[
\begin{aligned}
& \log \mathfrak{P}_{N, \beta}^{x_{0}, R}(B(P, \varepsilon)) \\
& \quad \geq-\log \mathrm{K}_{\beta}\left(\mu_{N}^{\prime}, Q_{R}\right)-R^{\mathrm{d}}\left(\beta \mathbb{W}\left(P, \mu\left(x_{0}\right)\right)+\operatorname{ent}\left[P \mid \Pi^{\mu\left(x_{0}\right)}\right]+(1+\beta) o_{\varepsilon, N}(1)\right) .
\end{aligned}
\]

Step 4: conclusion. Exponential tightness at speed \(R^{\mathrm{d}}\) follows from the fact that the number of points is essentially bounded by \(C R^{\mathrm{d}}\) by Theorem 8.2. Then by Corollary 3.12, we may upgrade the conclusions of the previous steps to a strong LDP result: for any Borel set \(E\), it holds that, as \(N \rightarrow \infty\),
\[
\begin{aligned}
& \log \mathfrak{P}_{N, \beta}^{x_{0}, R}(E) \\
& \quad \leq-R^{\mathbf{d}} \inf _{P \in \bar{E}}\left(\beta \mathbb{W}\left(P, \mu\left(x_{0}\right)\right)+\operatorname{ent}\left[P \mid \Pi^{\mu\left(x_{0}\right)}\right]\right)-\log \mathfrak{K}_{\beta}\left(\mu_{N}^{\prime}, Q_{R}\right)+(1+\beta) o\left(R^{\mathbf{d}}\right)
\end{aligned}
\]
and
\[
\begin{aligned}
& \log \mathfrak{P}_{N, \beta}^{x_{0}, R}(E) \\
& \geq-R^{\mathrm{d}} \inf _{P \in E}\left(\beta \mathbb{W}\left(P, \mu\left(x_{0}\right)\right)+\operatorname{ent}\left[P \mid \Pi^{\mu\left(x_{0}\right)}\right]\right)-\log \mathrm{K}_{\beta}\left(\mu_{N}^{\prime}, Q_{R}\right)+(1+\beta) o\left(R^{\mathrm{d}}\right)
\end{aligned} .
\]
Applying this relation to \(E\) equal the whole space, we find
\[
\log \mathbf{K}_{\beta}\left(\mu_{N}^{\prime}, Q_{R}\right)=-R^{\mathbf{d}} \inf _{P \in \mathcal{P}_{s}(\mathcal{X})}\left(\beta \mathbb{W}\left(P, \mu\left(x_{0}\right)\right)+\operatorname{ent}\left[P \mid \Pi^{\mu\left(x_{0}\right)}\right]\right)+(1+\beta) o\left(R^{\mathbf{d}}\right) .
\]
Reinserting into (13.2.56) and (13.2.57), the stated LDP result follows if \(\beta\) is fixed. The generalization to \(\beta \rightarrow 0\) or \(\beta \rightarrow \infty\) is straightforward from (13.2.52) and (13.2.55). This concludes the proof of Theorem 13.2. \(\square\)

\section*{APPENDIX A}

\section*{Proof of the screening result}

The goal of this appendix is to prove the screening result of Proposition 7.18, we follow here closely [AS21, Appendix C]. This follows from adapting and optimizing the procedure from [SS15b,RS15,PS17], in particular [PS17] simplified to the Coulomb case.

Let us first describe things informally, for the inner screening. Let \(w\) solve (7.2.5) and let \(E=\nabla w\) be the associated electric field, which satisfies a relation of the form
\[
\begin{cases}-\operatorname{div} E=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{n} \delta_{x_{i}}-\mu\right) & \text { in } \Omega^{\prime \prime} \\ E \cdot \nu=0 & \text { on } \partial U \cap \Omega^{\prime \prime} .\end{cases}
\]
Its truncated version of \(E\) is defined as in (7.1.27) by
\[
E_{\widehat{\mathrm{r}}}=E-\sum_{i=1}^{n} \nabla \mathrm{f}_{\mathfrak{r}_{i}}\left(x-x_{i}\right)
\]
where \(\hat{\mathrm{r}}_{i}\) is as in (7.1.24). The precise choice of truncation is unimportant, we may use r, \(\tilde{\mathrm{r}}\) or \(\hat{\mathrm{r}}\), since the configuration will be deleted in the boundary layer where the definitions differ.

Given a configuration \(X_{n}\) in \(\Omega^{\prime}\), together with its electric field \(E\), and assume roughly that we control well its energy near the boundary of a hyperrectangle \(Q_{t}\) with \(t\) close to \(R\). The goal of the screening is to modify the configuration \(X_{n}\) and the electric field \(E\) only outside of \(Q_{t-1}\) and to extend them to a screened configuration \(X^{0}\) and a screened electric field \(E^{\text {scr }}\) in \(\Omega=Q_{R} \cap U\) in such a way that
\[
\begin{cases}-\operatorname{div} E^{\mathrm{scr}}=\mathrm{c}_{\mathrm{d}}\left(\sum_{p \in X^{0}} \delta_{p}-\mu\right) & \text { in } \Omega \\ E^{\mathrm{scr}} \cdot \nu=0 & \text { on } \partial U \cap \Omega\end{cases}
\]
This implies in particular that the screened system is neutral, i.e the number of points of \(X^{0}\) must be equal to \(\mu(\Omega)\), an integer. We note that in the Neumann case where \(\Omega\) can intersect \(\partial U\), the desired boundary condition is already satisfied for the original field on \(\partial U\), so there is no need to modify it near \(\partial U\).

The screened electric field \(E^{\text {scr }}\) may not be a gradient, however thanks to Lemma 7.5 its energy provides an upper bound for computing \(\mathrm{F}\left(X^{0}, \Omega\right)\). The goal of the construction is to show that we can build \(E^{\text {scr }}\) and \(X^{0}\) without adding too much energy to that of the original configuration, which will allow to bound \(\mathrm{F}\left(X^{0}, \Omega\right)\) in terms of \(\mathrm{G}_{U}^{\text {inn }}(X, \Omega)\). In order to accomplish this, we will split the region to be filled into cells where we solve appropriate elliptic problems and estimate the energies by elliptic regularity estimates. In order to "absorb" and screen the effect of the possibly rough data on \(\partial Q_{t}\), we need a certain distance \(\ell\), which has to be large enough in terms of the energy of \(E\), this leads to the "screenability condition" bound on \(\ell\), as previously mentioned.
A.0.1. Finding a good boundary. We focus on the outer screening proof, the proof of the inner case is analogous (for details of what to do near the corners, one may refer to [RNS15]).

Assume then that \(\Omega=Q_{R} \cap U\). Since \(U\) is assumed to be a disjoint union of parallel hyperrectangles, \(\Omega\) is itself a hyperrectangle.

We are given \(\tilde{\ell} \geq \ell \geq C\), a configuration \(X_{n}\) in \(\Omega^{\prime}, E=\nabla w\) with the notation \(E_{\widehat{\mathfrak{r}}}\) defined in (A.0.2). We recall there are two variants of the construction depending on which term ensures the screenability condition is met.

In the first case, by a mean value argument we can find \(\Gamma=\partial Q_{t}\) for some \(t \in[R-2 \tilde{\ell}+\) \(2, R-\tilde{\ell}-2]\) such that
\[
\int_{\Gamma \cap U}\left|E_{\widehat{\mathrm{r}}}\right|^{2} \leq \frac{S\left(X_{n}\right)}{\tilde{\ell}}
\]
and
\[
\int_{\left(Q_{t+2} \backslash Q_{t-2}\right) \cap U}\left|E_{\hat{\gamma}}\right|^{2} \leq C \frac{S\left(X_{n}\right)}{\tilde{\ell}} .
\]

In the second case, using a mean-value argument we can find \(t \in[R-2 \tilde{\ell}, R-\tilde{\ell}-\ell]\) such that
\[
\int_{\left(Q_{t+\ell} \backslash Q_{t}\right) \cap U}\left|E_{\hat{\mathfrak{r}}}\right|^{2} \leq C \frac{S\left(X_{n}\right) \ell}{\tilde{\ell}}
\]
and then, by a covering argument and a mean-value argument in the strip \(Q_{t+\ell} \backslash Q_{t}\), we can find a piecewise affine boundary \(\Gamma\), included in \(Q_{t+\ell} \backslash Q_{t}\) for some \(t \in[R-2 \tilde{\ell}+\ell+1, R-\tilde{\ell}-1]\), with faces parallel to those of \(Q_{R}\), of sidelengths bounded above and below by constants times \(\ell\), such that
\[
\int_{\Gamma \cap U}\left|E_{\widehat{\mathrm{r}}}\right|^{2} \leq C \frac{S\left(X_{n}\right)}{\tilde{\ell}}, \quad \sup _{x} \int_{\Gamma \cap U \cap \square_{\ell}(x)}\left|E_{\widehat{\mathfrak{r}}}\right|^{2} \leq C S^{\prime}\left(X_{n}\right)
\]
and
\[
\int_{\Gamma_{1}}\left|E_{\hat{\mathfrak{r}}}\right|^{2} \leq C \frac{S\left(X_{n}\right)}{\tilde{\ell}},
\]
where \(\Gamma_{1}\) denotes the 1-neighborhood of \(\Gamma\).
In both cases, we let \(M=C \frac{S\left(X_{n}\right)}{\tilde{\ell}}\), and in the second case we let \(M_{\ell}=C S^{\prime}\left(X_{n}\right)\), for the largest \(C\) appearing in the right-hand side.

We note that as soon as \(\tilde{\ell}\) is large enough, we only consider regions at distance \(\geq 1\) from \(\partial \Omega\), so there is no difference between \(\hat{\mathrm{r}}\) and \(\tilde{\mathrm{r}}\) there.

We denote by \(\mathcal{O}\) (like "old") the part of \(\Omega\) delimited by \(\Gamma\) and \(\partial U\), and by \(\mathcal{N}\) (like "new") the set \(\Omega \backslash \mathcal{O}\). By construction, we have \(\mathcal{O} \subset \Omega^{\prime \prime}\). We keep \(X_{n}\) and \(E\) unchanged in \(\mathcal{O}\) and discard the points of \(X_{n}\) in \(\mathcal{O}^{c}\) to replace them by new ones. The good boundary \(\Gamma\) may intersect some \(B\left(x_{i}, \hat{\mathrm{r}}_{i}\right)\) balls centered at points of \(X_{n}\). These balls will need to be "completed", i.e., the contributions of \(\delta_{x_{i}}^{\left(\hat{\mathbf{r}}_{i}\right)} \mathbf{1}_{\mathcal{N}}\) retained.
A.0.2. Preliminary lemmas. We start with a series of preliminary results which will be the building blocks for the construction of \(E^{\text {scr }}\).
Lemma A. 1 (Correcting fluxes on rectangles). Let \(H\) be a hyperrectangle of \(\mathbb{R}^{\mathrm{d}}\) with sidelengths in \([\ell, C \ell]\) with \(C\) depending only on d . Let \(g \in L^{2}(\partial H)\). Then there exists a constant \(C\) depending only d such that the mean zero solution of
\[
\begin{cases}-\Delta h=\int_{\partial H} g & \text { in } H \\ \frac{\partial h}{\partial \nu}=g & \text { on } \partial H\end{cases}
\]
satisfies the estimate
\[
\int_{H}|\nabla h|^{2} \leq C \ell \int_{\partial H}|g|^{2} .
\]

Proof. This is [RS15, Lemma 5.8]. \(\square\)

The next lemma serves to complete the smeared charges which were cut into two pieces by the choice of the good boundary.

Lemma A. 2 (Completing charges near the boundary). Let \(\mathcal{R}\) be a hyperrectangle in \(\mathbb{R}^{\mathrm{d}}\) of center 0 and sidelengths in \([a, C a]\) with \(C\) depending only on d . Let \(F\) be a face of \(\mathcal{R}\). Let \(\left\{x_{i}\right\}_{i \in I}\) be points contained in an 1/4-neighborhood of \(F\). Let \(c\) be a constant such that
\[
c|F|=\mathrm{c}_{\mathrm{d}} \int_{\mathcal{R}} \sum_{i \in I} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)} .
\]
The mean-zero solution to
\[
\begin{cases}-\Delta h=\mathrm{c}_{\mathrm{d}} \sum_{i \in I} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)} & \text { in } \mathcal{R}, \\ \frac{\partial h}{\partial \nu}=0 & \text { on } \partial \mathcal{R} \backslash F, \\ \frac{\partial h}{\partial \nu}=c & \text { on } F\end{cases}
\]
satisfies
\[
\int_{\mathcal{R}}|\nabla h|^{2} \leq C\left((\# I)^{2} a^{2-\mathrm{d}}+\sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)+\sum_{i \in I} \mathrm{~g}\left(\hat{\mathrm{r}}_{i}\right)\right)
\]
where \(C\) depends only on d and \(a\).
Proof. Integrating (A.0.11) over \(\mathcal{R}\), we find that \(c|F| \leq \mathrm{c}_{\mathrm{d}} \# I\) hence \(c \leq C \# I a^{1-\mathrm{d}}\).
We then split \(h=u+v\) where
\[
\begin{cases}-\Delta u=\mathrm{c}_{\mathrm{d}} \sum_{i} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}-c \frac{|F|}{|\mathcal{R}|} & \text { in } \mathcal{R} \\ \frac{\partial u}{\partial \nu}=0 & \text { on } \partial \mathcal{R}\end{cases}
\]
and
\[
\left\{\begin{array}{rlrl}
-\Delta v & =c \frac{|F|}{|\mathcal{R}|} & & \text { in } \mathcal{R} \\
\frac{\partial v}{\partial \nu}=0 & & \text { on } \partial \mathcal{R} \backslash F \\
\frac{\partial v}{\partial \nu}=c & & \text { on } F .
\end{array}\right.
\]
The \(v\) part is explicitly computable and has energy bounded by \(C c^{2} a^{\mathrm{d}} \leq C(\# I)^{2} a^{2-\mathrm{d}}\). For the \(u\) part, we observe that
\[
u=\mathrm{c}_{\mathrm{d}} \sum_{i \in I} \int G_{\mathcal{R}}(x, y) \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}(y)
\]
where \(G_{\mathcal{R}}(x, y)\) is the Neumann Green function of the hyperrectangle with background 1. From [AS21, Proposition A.1], we have
\[
G_{\mathcal{R}}(x, y) \leq C \mathrm{~g}(x-y)
\]
hence we deduce the result. \(\square\)

\section*{A.0.3. Main proof.}

We let \(I_{\partial}\) be the indices corresponding to the points of \(X_{n}\) whose smeared charges touch \(\Gamma\), i.e.
\[
I_{\partial}=\left\{i \in[1, n]: B\left(x_{i}, \hat{r}_{i}\right) \cap \Gamma \neq \varnothing\right\}
\]
and define
\[
n_{\mathcal{O}}=\# I_{\partial}+\#\left(\left\{i, x_{i} \in \mathcal{O}\right\} \backslash I_{\partial}\right) .
\]
The goal of the construction is to place an additional \(\overline{\mathrm{n}}-n_{\mathcal{O}}\) points in \(\left(Q_{R} \cap U\right) \backslash \mathcal{O}\), where \(\overline{\mathrm{n}}=\mu\left(Q_{R} \cap U\right)\), while leaving a point-free zone of thickness \(\eta\).

By construction of \(\Gamma\), we may partition \(\left(Q_{R} \cap U\right) \backslash \mathcal{O}\) into hyperrectangles \(H_{k}\) with sidelengths \(\in[\ell / C, C \ell]\) for some positive constant \(C>0\), and given \(\eta \geq 0\), we let \(H_{k}^{\eta}\) denote \(\left\{x \in H_{k}, \operatorname{dist}(x, \Gamma) \geq \eta\right\}\). We build the \(H_{k}\) 's in such a way that, letting \(m_{k}\) be the constant such that
\[
m_{k}\left|H_{k}^{\eta}\right|=\frac{1}{\mathrm{c}_{\mathrm{d}}}\left(\int_{\Gamma \cap \partial H_{k}} E_{\widehat{\mathfrak{r}}} \cdot \nu-n_{k}\right)+\int_{H_{k} \backslash H_{k}^{\eta}} \mu,
\]
with \(\nu\) denoting the outer unit normal to \(\mathcal{O}\) and
\[
n_{k}:=\mathrm{c}_{\mathrm{d}} \int_{H_{k}} \sum_{i \in I_{\partial}} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)},
\]
we have \(\int_{H_{k}^{\eta}}\left(\mu+m_{k}\right) \in \mathbb{N}\). This is possible if \(\left|m_{k}\right|<\frac{1}{2} m\) (recall \(\mu \geq m\) ) and can be done by constructing successive strips as in Lemma 5.13, as soon as \(\ell>C>2 \eta\) for some \(C>0\) depending only on d and \(m\).

We will give below a condition for \(\left|m_{k}\right|<\frac{1}{2} m\). Now define
\[
\tilde{\mu}=\left(\mu \mathbf{1}_{\{\operatorname{dist}(x, \Gamma) \geq \eta\}}+\sum_{k} \mathbf{1}_{H_{k}^{\eta}} m_{k}\right) .
\]
It is a nonnegative density supported in \(\mathcal{N}_{\eta}\). Since
\[
n_{\mathcal{O}}=-\frac{1}{\mathrm{c}_{\mathrm{d}}} \int_{\Gamma} E_{\hat{\mathrm{r}}} \cdot \nu+\frac{1}{\mathrm{c}_{\mathrm{d}}} \sum_{k} n_{k}+\int_{\mathcal{O}} d \mu
\]
and \(\overline{\mathrm{n}}=\mu(\Omega)\), in view of (A.0.14) we may check that
\[
\int_{\mathcal{N}} \tilde{\mu}=\int_{\mathcal{N}_{\eta}} \tilde{\mu}=\overline{\mathrm{n}}-n_{\mathcal{O}} .
\]

Step 1: Defining \(E^{\text {scr }}\).
We define \(E^{\text {scr }}\) by adding to \(E\) a sum \(E_{1}+E_{2}+E_{3}\), some of these terms being zero except for \(H_{k}\) that has some boundary in common with \(\Gamma\), then denoted \(F_{k}\).

The first vector field contains the contribution of the completion of the smeared charges belonging to \(I_{\partial}\). We let
\[
E_{1}:=\sum_{k} \mathbf{1}_{H_{k}} \nabla h_{1, k}
\]
where \(h_{1, k}\) is the solution of
\[
\begin{cases}-\Delta h_{1, k}=\mathrm{c}_{\mathrm{d}} \sum_{i \in I_{\partial}} \delta_{x_{i}}^{\left(\hat{\mathbf{r}}_{i}\right)} & \text { in } H_{k}, \\ \frac{\partial h_{1, k}}{\partial \nu}=0 & \text { on } \partial H_{k} \backslash \Gamma, \\ \frac{\partial h_{1, k}}{\partial \nu}=\frac{-n_{k}}{\left|F_{k}\right|} & \text { on } F_{k},\end{cases}
\]
We note that the definition of \(n_{k}\) makes this equation solvable.
The second vector field is defined to be \(E_{2}=\sum_{k} \mathbf{1}_{H_{k}} \nabla h_{2, k}\) with
\[
\begin{cases}-\Delta h_{2, k}=\mathrm{c}_{\mathrm{d}} m_{k} & \text { in } H_{k}, \\ \frac{\partial h_{2, k}}{\partial \nu}=g_{k} & \text { on } \partial H_{k},\end{cases}
\]
where we let \(g_{k}=0\) if \(H_{k}\) has no face in common with \(\Gamma\) and otherwise
\[
g_{k}=-E_{\widehat{\mathfrak{r}}} \cdot \nu+\frac{n_{k}}{\left|F_{k}\right|}
\]
with \(E_{\hat{\Upsilon}} \cdot \vec{\nu}\) taken with respect to the outer normal to \(\mathcal{O}\). We note that this is solvable in view of (A.0.14).

The third vector field consists in the potential generated by a sampled configuration \(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\) in \(\mathcal{N}_{\eta}\) : we let \(E_{3}=\left(\nabla h_{3}\right) \mathbf{1}_{\mathcal{N}_{\eta}}\) where \(h_{3}\) solves
\[
\begin{cases}-\Delta h_{3}=\mathrm{c}_{\mathrm{d}}\left(\sum_{j=1}^{\overline{\mathrm{n}}-n_{\mathcal{O}}} \delta_{z_{j}}-\tilde{\mu}\right) & \text { in } \mathcal{N}_{\eta} \\ \frac{\partial h_{3}}{\partial \nu}=0 & \text { on } \partial \mathcal{N}_{\eta} .\end{cases}
\]

We note that this equation is solvable since (A.0.16) holds. We then define
\[
E^{\mathrm{scr}}=\left(E_{1}+E_{2}+E_{3}\right) \mathbf{1}_{\mathcal{N}}+E_{\hat{\mathrm{r}}} \mathbf{1}_{\mathcal{O}}+\sum_{i, B\left(x_{i}, \hat{\mathrm{r}}_{i}\right) \cap \mathcal{O} \neq \varnothing} \nabla \mathrm{f}_{\hat{\mathrm{r}}_{i}}\left(x-x_{i}\right)
\]
and \(Y_{\overline{\mathrm{n}}}=\left\{X_{n}, B\left(x_{i}, \hat{\mathrm{r}}_{i}\right) \cap \mathcal{O} \neq \varnothing\right\} \cup\left\{Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\right\}\).
We then let \(\overline{\mathrm{r}}_{i}\) are the minimal distances as in (7.1.21) of \(Y_{\overline{\mathrm{n}}}\). Note that for the points near \(\Gamma\), these may not correspond to the previous minimal distances for the configuration \(X_{n}\) or \(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\), which is why we use a different notation.

We note that the normal components are always constructed to be continuous across interfaces, so that no divergence is created there, and so, since \(\mathcal{O} \subset \Omega^{\prime \prime}\) where \(w\) satisfies (7.2.5), \(E^{\text {scr }}\) thus defined satisfies
\[
\begin{cases}-\operatorname{div} E^{\operatorname{scr}}=\mathrm{c}_{\mathrm{d}}\left(\sum_{i \in Y_{\overline{\mathrm{n}}}} \delta_{y_{i}}-\mu\right) & \text { in } \Omega \\ E^{\operatorname{scr}} \cdot \nu=0 & \text { on } \partial \Omega .\end{cases}
\]

Step 2: Controlling \(m_{k}\). First we control the \(n_{k}\). Note that
\[
n_{k} \leq n_{k}^{\prime}:=c_{\mathrm{d}} \#\left\{i, B\left(x_{i}, \hat{r}_{i}\right) \cap H_{k} \neq \varnothing\right\},
\]
and \(n_{k}^{\prime} \leq\left(n_{k}^{\prime}\right)^{2}\) since \(n_{k}^{\prime}\) is an integer. The results of Lemma 4.25 and (A.0.4) or (A.0.7) allow to show that
\[
n_{k}^{2} \leq\left(n_{k}^{\prime}\right)^{2} \leq C \int_{H_{k}}\left|E_{\widehat{\mathfrak{r}}}\right|^{2} \leq C M_{\ell}, \quad \sum_{k} n_{k} \leq \sum_{k}\left(n_{k}^{\prime}\right)^{2} \leq C M .
\]

We note that it follows that
\[
\# I_{\partial} \leq \sum_{k} n_{k}^{\prime} \leq C M \leq C \frac{S\left(X_{n}\right)}{\tilde{\ell}} .
\]
To control \(m_{k}\) we write that in view of (A.0.14),
\[
\left|m_{k}\right| \leq C \ell^{-\mathrm{d}} \int_{\Gamma \cap \partial H_{k}}\left|E_{\hat{\mathrm{r}}}\right|+\left|n_{k}\right| \ell^{-\mathrm{d}}+\eta \ell^{-1}\|\mu\|_{L^{\infty}} .
\]
Using the Cauchy-Schwarz inequality and (A.0.3) or (A.0.6), we bound
\[
\int_{\Gamma \cap \partial H_{k}}\left|E_{\widehat{r}}\right| \leq \ell^{\frac{\mathrm{d}-1}{2}} M_{\ell}^{\frac{1}{2}}, \quad \sum_{k} \int_{\Gamma \cap \partial H_{k}}\left|E_{\widehat{r}}\right| \leq R^{\frac{\mathrm{d}-1}{2}} M^{\frac{1}{2}} .
\]
Combining with (A.0.21), we conclude that
\[
\left|m_{k}\right| \leq C \ell^{-\frac{\mathrm{d}}{2}-\frac{1}{2}} M_{\ell}^{\frac{1}{2}}+C \ell^{-\mathrm{d}} M_{\ell}^{\frac{1}{2}}+C \eta \ell^{-1} .
\]
The condition \(\left|m_{k}\right|<\frac{1}{2} m\) is thus implied by
\[
C M_{\ell}^{\frac{1}{2}} \ell^{\frac{-\mathrm{d}-1}{2}}<\frac{1}{4} m \quad \text { and } \eta<\frac{1}{4\|\mu\|_{L^{\infty}}} \ell m .
\]
The first condition is the second case of the screenability condition (7.2.8). The second is the condition on \(\eta\).

As an alternate, starting from (A.0.15) and using (A.0.24), (A.0.21), we can also bound (A.0.26)
\[
\left|\int_{\mathcal{N}} \mu-\tilde{\mu}\right|=\frac{1}{\mathrm{c}_{\mathrm{d}}}\left|\sum_{k}\left(\int_{\Gamma \cap \partial H_{k}} E_{\hat{\mathrm{r}}} \cdot \nu-n_{k}\right)\right| \leq C R^{\frac{\mathrm{d}-1}{2}} M^{\frac{1}{2}}+C M \leq C R^{\mathrm{d}-1}+C \frac{S\left(X_{n}\right)}{\tilde{\ell}},
\]
using Young's inequality, (A.0.3) or (A.0.6), thus completing the proof of (7.2.15). In the same way, we have
\[
\int_{\mathcal{N}_{\eta}}(\mu-\tilde{\mu})^{2}=\sum_{k} m_{k}^{2}\left|H_{k}^{\eta}\right|,
\]
while, using Cauchy-Schwarz, we may also write that
\[
m_{k}^{2} \leq C \ell^{-2 \mathrm{~d}} \int_{\Gamma \cap \partial H_{k}}\left|E_{\hat{\mathrm{r}}}\right|^{2} \ell^{\mathrm{d}-1}+C n_{k}^{2} \ell^{-2 \mathrm{~d}}+C \eta^{2} \ell^{-2}
\]
and thus using again (A.0.21), (A.0.3) or (A.0.6), we obtain
\[
\int_{\mathcal{N}}(\mu-\tilde{\mu})^{2} \leq C \ell^{-1} \int_{\Gamma}\left|E_{\hat{\mathbf{r}}}\right|^{2}+M \ell^{-\mathrm{d}}+C \eta^{2} \ell^{\mathrm{d}-2} \frac{R^{\mathrm{d}-1}}{\ell^{\mathrm{d}-1}} \leq C \frac{S\left(X_{n}\right)}{\tilde{\ell} \ell}+C \eta^{2} \ell^{-1} R^{\mathrm{d}-1}
\]
thus proving (7.2.16).
Step 3: Estimating the energy of \(E^{\text {scr }}\). To estimate the energy of \(E^{\text {scr }}\) we need to evaluate \(\int_{\Omega}\left|E_{\hat{\mathrm{r}}}^{\mathrm{scr}}\right|^{2}\). First, for \(E_{1}\) we use Lemma A. 2 and combine it with (7.1.37) applied with \(\alpha_{i}=\frac{1}{4}\) to bound \(\sum_{p \neq q} \mathrm{~g}(p-q)\) by the energy in a slightly larger set, thus we are led to
\[
\int_{\mathcal{N}}\left|\left(E_{1}\right)_{\hat{\mathrm{r}}}\right|^{2} \leq C\left(\sum_{k}\left(n_{k}^{\prime}\right)^{2}+C M\right) \leq C M,
\]
where we have used (A.0.4) or (A.0.7), (A.0.21), and the geometric properties of \(H_{k}\).

For \(E_{2}\) we use Lemma A. 1 to get
\[
\int_{H_{k}}\left|E_{2}\right|^{2} \leq C \ell\left(\int_{\partial H_{k} \cap \Gamma}\left|E_{\widehat{\mathrm{r}}}\right|^{2}+C n_{k}^{2}\right) .
\]
Summing over \(k\) and using (A.0.3) and (A.0.21), we obtain
\[
\sum_{k} \int_{H_{k}}\left|E_{2}\right|^{2} \leq C \ell M .
\]
For \(E_{3}\) we use that, by definition of F and using (4.1.27),
\[
\int_{\mathcal{N}_{\eta}}\left|\nabla h_{3, \hat{\mathrm{r}}}\right|^{2} \leq 2 \mathrm{c}_{\mathrm{d}} \mathrm{~F}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}, \tilde{\mu}, \mathcal{N}_{\eta}\right)+\mathrm{c}_{\mathrm{d}} \sum_{j=1}^{\overline{\mathrm{n}}-n_{\mathcal{O}}} \mathrm{g}\left(\hat{\mathrm{r}}_{j}\right)+C\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)
\]
with the \(\hat{\mathrm{r}}_{j}\) defined relative to \(\mathcal{N}_{\eta}\). In view of (7.1.40), the inequality still holds when \(\hat{\mathrm{r}}_{j}\) are replaced by larger balls.

We deduce that
\[
\int_{\Omega}\left|E_{\hat{\mathrm{r}}}^{\mathrm{scr}}\right|^{2} \leq \int_{\mathcal{O}}\left|\nabla w_{\hat{\mathrm{r}}}\right|^{2}+C \ell M+2 \mathrm{c}_{\mathrm{d}} \mathrm{~F}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}, \tilde{\mu}, \mathcal{N}\right)+\mathrm{c}_{\mathrm{d}} \sum_{j=1}^{\overline{\mathrm{n}}-n_{\mathcal{O}}} \mathrm{g}\left(\hat{\mathrm{r}}_{j}\right)+C\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right) .
\]
To estimate \(\mathrm{F}\left(Y_{\overline{\mathrm{n}}}, \mu, \Omega\right)\) we use Lemma 7.5, the definition of F and (7.1.40), which tells us that to go from the \(\mathrm{r}_{i}\) and \(\hat{\mathrm{r}}_{j}\) which lead to possibly intersecting balls, to \(\overline{\mathrm{r}}\) the minimal distances of \(Y_{\overline{\mathrm{n}}}\), we just need to add the new interactions \(\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\). This yields
\[
\begin{aligned}
\mathrm{F}\left(Y_{\overline{\mathrm{n}}}, \Omega\right) \leq & \frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\mathcal{O}}\left|\nabla w_{\hat{\mathrm{r}}}\right|^{2}-\frac{1}{2} \sum_{i=1}^{\overline{\mathrm{n}}} \mathrm{~g}\left(\hat{\mathrm{r}}_{i}\right)-\sum_{i=1}^{\overline{\mathrm{n}}} \int_{\Omega} \mathrm{f}_{\overline{\mathrm{r}}_{i}}\left(y-y_{i}\right) d \mu(y)+C \sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right) \\
& +C \ell M+\mathrm{F}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}, \tilde{\mu}, \mathcal{N}\right)+\frac{1}{2} \sum_{j=1}^{\overline{\mathrm{n}}-n_{\mathcal{O}}} \mathrm{g}\left(\overline{\mathrm{r}}_{j}\right)+C\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)
\end{aligned}
\]

It follows that
\[
\begin{aligned}
& \mathrm{F}\left(Y_{\overline{\mathrm{n}}}, \mu, \Omega\right)-\left(\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\Omega^{\prime}}\left|\nabla w_{\hat{\mathrm{r}}}\right|^{2}-\frac{1}{2} \sum_{i=1}^{n} \mathrm{~g}\left(\hat{\mathrm{r}}_{i}\right)-\sum_{i=1}^{n} \int_{\Omega^{\prime}} \mathrm{f}_{\hat{r}_{i}}\left(x-x_{i}\right) d \mu(x)\right) \\
& \leq-\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\Omega^{\prime} \backslash \mathcal{O}}\left|\nabla w_{\hat{\mathrm{r}}}\right|^{2}+\frac{1}{2} \sum_{\left\{i \in\{1, \ldots, n\}: x_{i} \notin \mathcal{O}\right\}} \mathrm{g}\left(\hat{\mathrm{r}}_{i}\right)+C \sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)+C \ell M \\
& \quad+\mathrm{c}_{\mathrm{d}} \mathrm{~F}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}, \tilde{\mu}, \mathcal{N}\right)+C\left(n-n_{\mathcal{O}}\right)+C\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)
\end{aligned}
\]
On the other hand, since \(\mathcal{O}\) contains \(Q_{t-2} \cap \Omega\), we have in the first screening situation
\[
\begin{aligned}
& \frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(-\int_{\Omega^{\prime} \backslash \mathcal{O}}\left|\nabla w_{\hat{\mathrm{r}}}\right|^{2}+\mathrm{c}_{\mathrm{d}} \sum_{\left\{i \in\{1, \ldots, n\}: x_{i} \notin \mathcal{O}\right\}} \mathrm{g}\left(\hat{\mathrm{r}}_{i}\right)\right) \\
& \leq \frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\left(Q_{t+2} \backslash Q_{t-2}\right) \cap U}\left|\nabla w_{\tilde{\mathrm{r}}}\right|^{2}+\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\mathrm{c}_{\mathrm{d}} \sum_{\left\{i \in\{1, \ldots, n\}: x_{i} \notin \mathcal{O}\right\}} \mathrm{g}\left(\hat{\mathrm{r}}_{i}\right)-\int_{\Omega^{\prime} \backslash Q_{t-2}}\left|\nabla w_{\hat{\mathrm{r}}}\right|^{2}\right) \\
& \leq \frac{M}{2 \mathrm{c}_{\mathrm{d}}}+C\left(n-n_{\mathcal{O}}\right),
\end{aligned}
\]
where we bounded the second term in the right-hand side by using (7.1.40) to change \(\hat{\mathrm{r}}\) into \(\frac{1}{4}\) and then bounded \(\sum \mathrm{g}\left(\frac{1}{4}\right)\) for \(x_{i} \notin \mathcal{O}\) by the number of points not in \(\mathcal{O}\). In the second situation, we replace \(Q_{t+2} \backslash Q_{t-2}\) by \(Q_{t+\ell} \backslash Q_{t}\) and use (A.0.5) instead.

Inserting (A.0.30) into (A.0.29) and using (A.0.4), we find in all cases that
\[
\begin{aligned}
\mathrm{F}\left(Y_{\overline{\mathrm{n}}}, \mu, \Omega\right) & -\left(\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\Omega^{\prime}}\left|\nabla w_{\hat{\mathrm{r}}}\right|^{2}-\frac{1}{2} \sum_{i=1}^{n} \mathrm{~g}\left(\hat{\mathrm{r}}_{i}\right)-\sum_{i=1}^{n} \int_{\Omega^{\prime}} \mathrm{f}_{\hat{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x)\right) \\
& \leq C \ell \frac{S\left(X_{n}\right)}{\tilde{\ell}}+C \mathrm{~F}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}, \tilde{\mu}, \mathcal{N}\right)+C \sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)+C\left(|n-\overline{\mathrm{n}}|+\left|\overline{\mathrm{n}}-n_{\mathcal{O}}\right|\right)
\end{aligned}
\]
Using (7.2.15) and \(\mu(\mathcal{N}) \leq C \tilde{\ell} R^{\mathrm{d}-1}\) allows to bound the last term on the right side, and then we get (7.2.17).

\section*{Index}
\(\beta\)-ensembles, 9
Abrikosov lattice, 13, 236
almost additivity, 184
Berezinski-Kosterlitz-Thouless phase transition, 16
capacity, 32
central limit theorem, 99, 208, 210
Cohn-Kumar conjecture, 14, 24, 237
commutator estimates, 126, 132, 193, 212
concentration, 116
correlation functions, 20
crystallization, 14, 20, 204, 209, 236, 241
determinantal point process, 12, 19, 199, 203
discrepancy, 18, 91, 107, 116, 121, 183
dynamics, 132
Dyson Brownian motion, 10
electric formulation, 22, 38, 76, 79, 147
empirical field, 24, 241, 261
energy minimizers, 14, 61, 165, 241, 253
equilibrium measure, 22, 29
Fekete points, 15, 21
fluctuations, 88, 117, 184, 189, 203
fractional obstacle problem, 47
fractional quantum Hall effect, 10, 11, 17
free energy expansion, 112, 187, 198
functional inequality, 125
Gaussian free field, 24
Gaussian orthogonal ensemble, 11
Gaussian unitary ensemble, 11
Gibbs measure, 8
Ginibre ensemble, 19
Ginibre point process, 19, 263
Ginzburg-Landau energy, 13, 239
hyperuniformity, 20, 224, 232
isotropic averaging, 119
jellium energy, 166, 227, 230, 231, 241
large deviations principle, 62, 65, 256, 261
limit point process, 19, 120, 184, 241
local laws, 116, 169
mean-field limits, 132
minimal scale, 163, 169, 204
modulated energy, 22, 75, 78, 135
modulated free energy, 137
monotonicity, 83, 229
Neumann energy, 16, 143
obstacle problem, 43
overcrowding, 120
random matrices, 11
Sanov's theorem, 64, 256
screening, 23, 143, 155, 279
separation, 119, 184
sine- \(\beta\) point process, 19, 263
specific relative entropy, 255
splitting, 100
thermal equilibrium measure, 29, 49, 65, 115
transport method, 189, 212
truncation radii, 77, 79, 87, 95, 107, 147
two-component plasma, 16
Vandermonde determinant, 12, 15

