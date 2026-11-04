Let \(\Omega^{\prime \prime} \subset \Omega^{\prime} \subset \Omega\) and \(Q_{R-\tilde{\ell}} \cap U \subset \Omega^{\prime \prime}\) in the inner case, respectively \(U \backslash Q_{R+\tilde{\ell}} \subset \Omega^{\prime \prime}\) in the outer case. Let \(X_{n}\) be a configuration of points in \(\Omega^{\prime}\) and let \(w\) solve
\[
\begin{cases}-\Delta w=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{n} \delta_{x_{i}}-\mu\right) & \text { in } \Omega^{\prime \prime} \\ \frac{\partial w}{\partial \nu}=0 & \text { on } \partial U \cap \Omega^{\prime \prime} .\end{cases}
\]
We denote if \(\Omega=Q_{R} \cap U\),
\[
S\left(X_{n}, w\right)=\int_{\left(Q_{R-\tilde{\ell}} \backslash Q_{R-2 \tilde{\ell}}\right) \cap U}\left|\nabla w_{\hat{\mathfrak{r}}}\right|^{2} \quad S^{\prime}\left(X_{n}, w\right)=\sup _{x} \int_{\left(Q_{R-\tilde{\ell}} \backslash Q_{R-2 \tilde{\ell}}\right) \cap \square_{\ell}(x) \cap U}\left|\nabla w_{\hat{\mathfrak{r}}}\right|^{2},
\]
respectively if \(\Omega=U \backslash Q_{R}\),
\[
S\left(X_{n}, w\right)=\int_{\left(Q_{R+2 \tilde{\ell}} \backslash Q_{R+\tilde{\ell}}\right) \cap U}\left|\nabla w_{\hat{\mathbf{r}}}\right|^{2} \quad S^{\prime}\left(X_{n}, w\right)=\sup _{x} \int_{\left(Q_{R+2 \tilde{\ell}} \backslash Q_{R+\tilde{\ell}}\right) \cap \square_{\ell}(x) \cap U}\left|\nabla w_{\hat{\mathfrak{r}}}\right|^{2},
\]
where \(\hat{\mathbf{r}}\) is defined as in (7.1.24). We say that w is inner screenable (resp. outer screenable) if
\[
\ell^{\mathrm{d}+1} \geq C \min \left(\frac{S\left(X_{n}, w\right)}{\tilde{\ell}}, S^{\prime}\left(X_{n}, w\right)\right),
\]
for some \(C>0\) depending only on d and \(m\).
We can now define the best screenable potential and its energy. There are two complications in the definition compared to the formal definition of the Dirichlet energy in Section 1.2. The first one is that we have to retain the Neumann boundary condition on \(\partial U\) when we treat the case of Neumann partition functions (as in item 2) of Remark 7.12). The second is that we have to add to the definition the condition of being screenable. During the bootstrap proof of the local laws, the bounds on the energy obtained at prior scales are sufficient to ensure inner screenability in small boxes, however we cannot know for certain that outer screenability also holds on the sole basis of these energy controls (because the needed screenability is in terms of the boundary size of \(U \backslash Q_{R}\) which when \(R\) is relatively small is much smaller than the volume of \(U \backslash Q_{R}\) ).

We may now define the appropriate notion of the quantity G.

Definition 7.15 (Best screenable potential and energy). With the same notation as above and \(\hat{r}\) as in (7.1.24), given a configuration \(X_{n}\) of points in \(\Omega\), we let
\[
\mathrm{G}_{U}^{\operatorname{inn}}\left(X_{n}, \mu, \Omega\right)=\min \left\{\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega}\left|\nabla w_{\hat{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{n} \mathrm{~g}\left(\hat{\mathrm{r}}_{i}\right)\right)-\sum_{i=1}^{n} \int_{\Omega} \mathrm{f}_{\hat{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x),\right.
\]
\(w\) inner screenable satisfying a relation of the form
\[
\begin{cases}-\Delta w=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{n} \delta_{x_{i}}-\mu+\sum_{j} \delta_{x_{j}}^{\left(\eta_{j}\right)}\right) & \text { in } \Omega \cap U \\ \frac{\partial w}{\partial \nu}=0 & \text { on } \partial U \cap \partial \Omega\end{cases}
\]
where \(x_{j} \notin \Omega, \eta_{j} \leq \frac{1}{4} \min \left(1, \operatorname{dist}\left(x_{j}, \partial U\right)\right), w_{\hat{\mathbf{r}}}=w-\sum_{i=1}^{n} \mathrm{f}_{\hat{\mathrm{r}}_{i}}\left(\cdot-x_{i}\right), \hat{\mathbf{r}}\) as in (7.1.24) \(\}\), respectively,
\[
\mathrm{G}_{U}^{\text {out }}\left(X_{n}, \mu, \Omega\right)=\min \left\{\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega}\left|\nabla w_{\hat{\mathbf{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{n} \mathrm{~g}\left(\hat{\mathrm{r}}_{i}\right)\right)-\sum_{i=1}^{n} \int_{\Omega} \mathrm{f}_{\hat{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x),\right.
\]
\(w\) outer screenable satisfying a relation of the same form in \(\Omega\}\).
By the direct method in the calculus of variations, one may check that the minima are achieved. We also define
\[
\begin{aligned}
& \bar{S}\left(X_{n}\right)=\inf \left\{S\left(X_{n}, w\right), w \text { achieving the min in } \mathrm{G}_{U}^{\text {inn }}\left(X_{n}, \Omega\right), \text { resp. } \mathrm{G}_{U}^{\text {out }}\left(X_{n}, \Omega\right)\right\} \\
& \bar{S}^{\prime}\left(X_{n}\right)=\inf \left\{S^{\prime}\left(X_{n}, w\right), w \text { achieving the min in } \mathrm{G}_{U}^{\text {inn }}\left(X_{n}, \Omega\right), \text { resp. } \mathrm{G}_{U}^{\text {out }}\left(X_{n}, \Omega\right)\right\} .
\end{aligned}
\]

Remark 7.16. The introduction of \(\sum_{j} \delta_{x_{j}}^{\left(\eta_{j}\right)}\) in the equation solved by \(w\) is meant to account for the possibility of points outside \(\Omega\) whose smeared charges could overlap \(\Omega\). That additional charge can only be supported in a layer of distance \(\leq \frac{1}{4}\) from \(\partial \Omega\), so that \(w\) solves (7.2.5) in \(\Omega^{\prime \prime}=\Omega \backslash\left\{x, \operatorname{dist}(x, U \backslash \Omega) \leq \frac{1}{4}\right\}\), which allows to apply the screening procedure to \(w\) in \(\Omega\). Note also that the radii \(\hat{\mathrm{r}}_{i}\) depend only on the points in \(\Omega\), i.e. are determined by \(X_{n}\) only, so \(\mathrm{G}_{U}^{\text {inn/out }}\) is a well-defined function of \(X_{n}\).

When \(u\) is inner/outer screenable, it is a competitor in the definition of \(\mathrm{G}_{U}^{\text {inn/out }}\), thus we have the following.

Lemma 7.17. Let \(u\) be the solution of (7.1.1) used in the definition of (7.1.23). If \(u\) is inner screenable, resp. outer screenable, then
\[
\mathrm{F}^{\Omega}\left(X_{N}, \mu, U\right) \geq \mathrm{G}_{U}^{\text {inn } / \text { out }}\left(\left.X_{N}\right|_{\Omega}, \mu, \Omega\right) .
\]

The following proposition is proved in the appendix.
Proposition 7.18 (Screening). Let us use the same assumptions and notation as in Definition 7.14. Given \(\eta \geq 0\) such that
\[
\eta \leq \ell \frac{m}{4\|\mu\|_{L^{\infty}}},
\]
there exists \(C>5\) depending only on \(\mathrm{d}, m\) and \(\|\mu\|_{L^{\infty}}\) such that the following holds. Let \(X_{n}\) be a configuration of points in \(\Omega^{\prime}\) and let \(w\) solve (7.2.5) in \(\Omega^{\prime \prime} \subset \Omega^{\prime}\) and be screenable in the sense of (7.2.8). There exists a set \(\mathcal{O}\) such that \(Q_{R-2 \tilde{\ell}} \cap U \subset \mathcal{O} \subset Q_{R-\tilde{\ell}} \cap U\) in the case of inner screening (resp. \(U \backslash Q_{R+2 \tilde{\ell}} \subset \mathcal{O} \subset U \backslash Q_{R+\tilde{\ell}}\) for outer screening), a subset \(I_{\partial} \subseteq\{1, \ldots, n\}\)
and a positive measure \(\tilde{\mu}\) supported in \(\mathcal{N}_{\eta}:=\{x \in \mathcal{N}, \operatorname{dist}(x, \mathcal{O}) \geq \eta\}\) with \(\mathcal{N}:=\Omega \backslash \mathcal{O}\) (all depending on \(X_{n}\) ) such that the following holds:
\begin{itemize}
\item[-] \(n_{\mathcal{O}}\) being the number of points of \(X_{n}\) such that \(B\left(x_{i}, \hat{r}_{i}\right)\) intersects \(\mathcal{O}\), we have
\[
\begin{gathered}
\tilde{\mu}(\mathcal{N})=\tilde{\mu}\left(\mathcal{N}_{\eta}\right)=\overline{\mathrm{n}}-n_{\mathcal{O}}, \quad|\mu(\mathcal{N})-\tilde{\mu}(\mathcal{N})| \leq C\left(R^{\mathrm{d}-1}+\frac{S\left(X_{n}, w\right)}{\tilde{\ell}}\right) \\
\|\mu-\tilde{\mu}\|_{L^{\infty}\left(\mathcal{N}_{\eta}\right)} \leq \frac{m}{2}, \quad \int_{\mathcal{N}_{\eta}}(\tilde{\mu}-\mu)^{2} \leq C \frac{S\left(X_{n}, w\right)}{\ell \tilde{\ell}}+C \frac{\eta^{2}}{\ell} R^{\mathrm{d}-1}
\end{gathered}
\]
\item[-] we have \(\# I_{\partial} \leq C \frac{S\left(X_{n}, w\right)}{\tilde{\ell}}\)
\item[-] for any configuration \(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\) of \(\overline{\mathrm{n}}-n_{\mathcal{O}}\) points in \(\mathcal{N}_{\eta}\), the configuration \(Y_{\overline{\mathrm{n}}}\) in \(\Omega\) equal to the union of the points \(x_{i}\) of \(X_{n}\) such that \(B\left(x_{i}, \hat{r}_{i}\right)\) intersects \(\mathcal{O}\) and the points \(z_{i}\) of \(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\) (which thus has \(\overline{\mathrm{n}}\) points) satisfies
\[
\begin{aligned}
& \mathrm{F}\left(Y_{\overline{\mathrm{n}}}, \mu, \Omega\right) \leq \frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega^{\prime}}\left|\nabla w_{\hat{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{n} \mathrm{~g}\left(\hat{\mathrm{r}}_{i}\right)\right)-\sum_{i=1}^{n} \int_{\Omega^{\prime}} \mathrm{f}_{\hat{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x) \\
& \quad+C\left(\frac{\ell S\left(X_{n}, w\right)}{\tilde{\ell}}+R^{\mathrm{d}-1} \tilde{\ell}+\mathrm{F}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}, \tilde{\mu}, \mathcal{N}_{\eta}\right)+|\overline{\mathrm{n}}-n|+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)
\end{aligned}
\]
where the index set \(J=J\left(X_{n}\right)\) in the sum is given by
\[
J:=\left\{(i, j) \in I_{\partial} \times\left\{1, \ldots, \overline{\mathrm{n}}-n_{\mathcal{O}}\right\}:\left|x_{i}-z_{j}\right| \leq \hat{\mathrm{r}}_{i}\right\} .
\]
\end{itemize}
Moreover, if \(\ell^{\mathrm{d}+1}>C \frac{S\left(X_{n}, w\right)}{\tilde{\ell}}\) in (7.2.8), we can take \(\mathcal{O}\) to be equal to \(Q_{t} \cap U\) for some \(t \in[R-2 \tilde{\ell}, R-\tilde{\ell}]\) (resp. \(U \backslash Q_{t}\) for some \(t \in[R+\tilde{\ell}, R+2 \tilde{\ell}]\) ), while if not, the boundary of \(\mathcal{O}\) is in general piecewise affine and made of facets parallel to the faces of \(Q_{R}\) of sidelengths bounded above and below by constants times \(\ell\), all included in some \(Q_{t+\ell} \backslash Q_{t}\) for \(t \in[R-2 \tilde{\ell}, R-\tilde{\ell}-\ell]\), resp. \(t \in[R+\tilde{\ell}, R+2 \tilde{\ell}-\ell]\).

Applying the proposition to \(w\) achieving the min in (7.2.9), resp. (7.2.10), we directly obtain the upper bound
\[
\begin{aligned}
& \mathrm{F}\left(Y_{\overline{\mathrm{n}}}, \mu, \Omega\right)-\mathrm{G}_{U}^{\text {inn } / \text { out }}\left(X_{n}, \mu, \Omega^{\prime}\right) \\
& \quad \leq C\left(\frac{\ell S\left(X_{n}, w\right)}{\tilde{\ell}}+R^{\mathrm{d}-1} \tilde{\ell}+\mathrm{F}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}, \tilde{\mu}, \mathcal{N}_{\eta}\right)+|n-\overline{\mathrm{n}}|+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)
\end{aligned}
\]
with the right-hand side equal to the various screening errors (boundary energy, new added energy, interactions of points near the boundary of \(\mathcal{O}\) ).

Once this result is established one may tune the parameters \(\ell, \tilde{\ell}\) to obtain the best results. For instance, at the beginning we may only know that \(\int_{Q_{R}}\left|\nabla w_{\hat{\mathrm{r}}}\right|^{2}\) is bounded by \(O\left(R^{\mathrm{d}}\right)\), we then bound \(S\left(X_{n}, w\right)\) and \(S^{\prime}\left(X_{n}, w\right)\) by \(O\left(R^{\mathrm{d}}\right)\), optimize the right-hand side of (7.2.17) and choose \(\ell \leq \tilde{\ell}\) satisfying the constraints and obtain
\[
\mathrm{F}\left(Y_{\overline{\mathrm{n}}}, \Omega\right) \leq \mathrm{G}_{U}\left(X_{n}, \Omega\right)+C\left(R^{\mathrm{d}-\sigma}+|n-\overline{\mathrm{n}}|\right),
\]
for some \(\sigma>0\), i.e. we get an error which is smaller than the order of the energy. The error \(|n-\overline{\mathrm{n}}|\) can be controlled via the energy on a slightly larger domain, and shown to be negligible as well.

At the end of the bootstrap argument in the next chapter, we will know that the energy and points are well distributed down to say, scale \(C\). This means that we then know that (for good configurations) \(\bar{S}^{\prime}\left(X_{n}\right)\) is controlled by \(\tilde{\ell}^{\mathrm{d}}\) and \(\bar{S}\left(X_{n}\right)\) by \(R^{\mathrm{d}-1} \tilde{\ell}\). The condition (7.2.8) is then automatically satisfied and we can thus take \(\ell=C, \tilde{\ell}=C\), and we may also control \(|n-\overline{\mathrm{n}}|\) by \(O\left(R^{\mathrm{d}-1}\right)\) to obtain a bound
\[
\mathrm{F}\left(Y_{\overline{\mathrm{n}}}, \Omega\right) \leq \mathrm{G}_{U}\left(X_{n}, \Omega\right)+C R^{\mathrm{d}-1}
\]
i.e. with an error only proportional to the surface, the best one can hope to achieve by this approach.

Remark 7.19. If one is not interested in obtaining \(\beta\)-independent estimates, one may simply choose \(\eta=1\) in the above, then since \(\hat{\mathrm{r}}_{i} \leq \frac{1}{4}\), the point-free zone \(\mathcal{N} \backslash \mathcal{N}_{\eta}\) guarantees that the set \(J\) is empty.

The screening is also possible in the Riesz cases \(\mathrm{d}-2<\mathrm{s}<\mathrm{d}\) using the dimension extension procedure, it was first done in [PS17]. The extension involves additional technical difficulties in the construction.

The screening procedure is instrumental to show the local laws of Chapter 8, and also free energy expansions and CLT results for fluctuations of linear statistics in Chapters 9 and (10).

\section*{CHAPTER 8}

\section*{Local laws and almost additivity of the free energy}

In this chapter, we continue to focus on the Coulomb case. The goal is twofold:
(i) prove the almost additivity of the free energy as outlined in the previous chapter, thanks to the screening procedure.
(ii) provide analogues of the concentration bounds of (5.2.59) but localized at mesoscopic and microscopic scales, i.e. prove that
\[
\left|\log \mathbb{E}_{\mathbb{Q}_{\beta}(U, \mu)}\left(\exp \frac{\beta}{2} \mathrm{~F}^{\square_{R}}\left(X_{N}, \mu, U\right)\right)\right| \leq \mathcal{C} \beta \chi(\beta) R^{\mathrm{d}}
\]
where \(\mathbb{Q}_{\beta}\) is as in (5.1.13) and \(\mathrm{F}^{\square_{R}}\) as in (7.1.23). This means that the share of the energy in a cube \(\square_{R}\) of size \(R\) is controlled by the volume of that cube, as long as \(\rho_{\beta} \leq R \leq N^{1 / \mathrm{d}}\) with
\[
\rho_{\beta}=C \max \left(1, \sqrt{\frac{\chi(\beta)}{\beta}}\right)
\]
the minimal scale or Debye length scale already alluded to at the end of the previous chapter. Since we are discussing things in blown-up coordinates, this corresponds to a control down to the (temperature-dependent) microscale \(\rho_{\beta} N^{-1 / \mathrm{d}}\) in original coordinates.

This local law will allow to control the number of points that can fall in a small cube and provide discrepancy estimates, and the local energy control will also be crucial in conjunction with the use of Theorem 6.1 to obtain control of fluctuations in the next chapter. Such controls can be viewed as a manifestation of rigidity of the Coulomb gas down to the minimal scale.

The local law down to microscale allows to deduce that the energy in a boundary layer of microscopic size around \(\partial \square_{R}\) is proportional to the surface \(\rho_{\beta} R^{\mathrm{d}-1}\) which gives an optimal screening error of that order, and in view of the heuristics given in the previous chapter, yields almost additivity of the free energy up to such boundary terms, see Proposition 8.10, and in particular, as announced in the previous chapter, that \(\frac{\log \mathrm{K}_{\beta}\left(\square_{R}, 1\right)}{\beta R^{\mathrm{d}}}\) converges to a limit at speed \(R^{\mathrm{d}-1}\), see Theorem 8.3, with the correction due to \(\rho_{\beta}\) blowing up when \(\beta\) gets small.

These local laws, first obtained in [AS21], extend to Coulomb interactions in arbitrary dimension some results obtained for the two-dimensional Coulomb case at fixed \(\beta\) and down to mesoscales in [Leb17] (for electric energy and point discrepancy) and [BBNY17] (for point discrepancy), it also extends them down to the microscale and to possibly \(N\)-dependent \(\beta\). We recall that better local laws on the number of points (but not on the energy F) valid up to the boundary in all Coulomb cases, were recently proven by Eric Thoma in [Tho24], see Section 5.3.2.

The extension of the local laws (8.0.1) to general Riesz cases (1.1.2) are to be found in [PS]. The one-dimensional logarithmic case, or \(\beta\)-ensembles case, has on the other hand been much studied. Local laws for the electric energy (down to microscale) can be found
in [Pei24a]. Local laws concerning the number of points, Stieltjes transform, as well as description of particle spacings, local statistics and their universality, have been the object of many papers, we refer to [Joh98,Shc13,BG13,BG24,BMP22,BFG15,BEY14,BEY12, LLW19,BL18,BLS18] and references therein.

\subsection*{8.1. Method and heuristics}

The goals stated above are accomplished jointly by a procedure of bootstrap on scales, originally introduced in this context in the case \(\mathrm{d}=2\) in [Leb17], also taking inspiration from [AS16], which is akin to a renormalization argument in statistical physics. The result of [BBNY17] also relied on a bootstrap on scales, but using loop equations in place of the screening procedure.

At the largest scale \(R=N^{1 / \mathrm{d}}\), the law (8.0.1) is already known from (5.2.59). Assuming it is true down to some scale \(2 R\), we wish to show it is also true for scale \(R\), without any deterioration of the constant \(\mathcal{C}\) in (8.0.1). The control at scale \(2 R\) ensures that configurations have a well-controlled energy and that most of them are thus screenable, and it will allow to control the screening errors and show that they are \(\ll R^{\mathrm{d}}\). This will allow to show that the two free energy quantities \(\log \mathrm{K}_{\beta}\left(\square_{R}\right)\) and \(\log \mathrm{L}_{\beta}\left(\square_{R}\right)\) of the previous chapter are very close, which in turn will imply the desired estimate (8.0.1) at scale \(R\). The closeness of the free energy quantities will also naturally imply the almost additivity of the free energy, as hinted to in the previous chapter. The bootstrap procedure has to stop at scale \(\rho_{\beta}\), the Debye length, that we call minimal scale (by analogy with [AS16]), below which the screening errors become as large as the volume, thus deteriorating \(\mathcal{C}\).

We note that at the regular scale \(\rho_{\beta}\) becomes \(\rho_{\beta} N^{-1 / \mathrm{d}}\), which is \(\chi(\beta)^{1 / 2} \beta^{-1 / 2} N^{-1 / \mathrm{d}}=\) \(\chi(\beta)^{1 / 2} \theta^{-1 / 2}\), with \(\theta\) as in (3.2.4). Thus the same lengthscale for rigidity as the macroscopic one in Section 2.5 appears (they are exactly equal if \(\mathrm{d} \geq 3\) for which \(\chi(\beta)=1\) ). We conjecture that this lengthscale is sharp and that (8.0.1) is optimal, in particular that local laws do not hold below \(\rho_{\beta}\) because particle numbers behave in a Poissonian way below that scale.

Again we are in the situation of Remark 7.12. In the first situation of that remark, the screening procedure requires a bit of "buffer space" to be executed and the local laws will only be valid in the bulk, at a distance (still much smaller than \(N^{1 / \mathrm{d}}\) ) from the boundary of the "essential support of \(\mu\) " (a set where \(\mu \geq m>0\) ). In the second situation where we consider a hyperrectangle with Neumann boundary condition, results are valid up to the boundary.

Let us now get into more detail of the heuristics. We wish to obtain the local law (8.0.1), where \(\square_{R}\) denotes a closed cube of radius \(R\) (not necessarily centered at the origin). We know from (5.2.59) that this holds at the largest scale \(R=N^{\frac{1}{\mathrm{~d}}}\). Assume we know it holds for all cubes of size \(\geq 2 R\) sufficiently far from the boundary, with the same constant \(\mathcal{C}\), and let us try to show it holds for down to \(R\) with the same constant \(\mathcal{C}\).

To do so let us try to estimate
\[
\mathbb{E}_{\mathbb{Q}_{\beta}(U, \mu)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{\square_{R}}\left(X_{N}, \mu\right)\right)\right)=\frac{\int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mu\right)+\frac{\beta}{2} \mathrm{~F}^{\square_{R}}\left(X_{N}, \mu\right)\right) d \mu^{\otimes N}}{\int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mu\right)\right) d \mu^{\otimes N}} .
\]
In the numerator we will bound below \(\mathrm{F}^{\square_{R}}\left(X_{N}, \mu\right)\) by \(\mathrm{G}^{\text {inn }}\left(\left.X_{N}\right|_{\square_{R}}, \square_{R}\right)\) by simple comparison as in Lemma 7.17 and the same for \(\mathrm{F}^{\square}\left(X_{N}, \mu\right)\) (we omit the \(\mu\)-dependence in the notation).

We bound from below the denominator by the integral over configurations obtained by gluing together configurations in \(\square_{R}\) and \(\square_{R}^{c}\) with Neumann boundary conditions. Let us denote by \(\overline{\mathrm{n}}\) the optimal number of points in \(\square_{R}\) that is \(\overline{\mathrm{n}}=\int_{\square_{R}} \mu\) (assumed to be an integer), and for a configuration \(X_{N}\) in \(\mathbb{R}^{\mathrm{d}}\), let us denote by \(n\) the actual number of points that fall in \(\square_{R}\). Using for now the notation (7.1.15), we thus bound
\[
\begin{aligned}
& 1.2) \mathbb{E}_{\mathbb{Q}_{\beta}(U, \mu)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{\square_{R}}\left(X_{N}, \mu\right)\right)\right) \\
& \leq \frac{\sum_{n=0}^{N}\binom{N}{n} \int_{\left(\mathbb{R}^{d}\right)^{N}} \exp \left(-\frac{1}{2} \beta \mathrm{G}^{\mathrm{inn}}\left(\left.X_{N}\right|_{\square_{R}}, \square_{R}\right)\right) \exp \left(-\beta \mathrm{G}^{\mathrm{out}}\left(\left.X_{N}\right|_{\square_{R}^{c}}, \square_{R}^{c}\right)\right) d \mu^{\otimes N}\left(X_{N}\right)}{\binom{N}{\overline{\mathrm{n}}} \int_{\left(\square_{R}\right)^{\overline{\mathrm{n}}}} \exp \left(-\beta \mathrm{F}\left(\cdot, \mu, \square_{R}\right)\right) d \mu^{\otimes \overline{\mathrm{n}}} \int_{\left(\square_{R}^{c}\right)^{N-\overline{\mathrm{n}}}} \exp \left(-\beta \mathrm{F}\left(\cdot, \mu, \square_{R}^{c}\right)\right) d \mu^{\otimes(N-\overline{\mathrm{n}})}} \\
& \quad \leq \frac{\sum_{n=0}^{N}\binom{N}{n} \mathrm{~L}_{n, \beta / 2}\left(\mu, \square_{R}\right) \mathrm{L}_{N-n, \beta}\left(\mu, \square_{R}^{c}\right)}{\binom{N}{\overline{\mathrm{n}}} \mathrm{~K}_{\beta}\left(\mu, \square_{R}\right) \mathrm{K}_{\beta}\left(\mu, \square_{R}^{c}\right)} .
\end{aligned}
\]
Heuristically, the sum in the numerator concentrates near \(n=\overline{\mathrm{n}}\), otherwise the cube is very unbalanced and the energy is too large by discrepancy estimates such as (5.2.20)-(5.2.21) in view of the law (8.0.1) at scale \(2 R\). We are left with having to evaluate
\[
\frac{\mathrm{L}_{\overline{\mathrm{n}}, \beta / 2}\left(\mu, \square_{R}\right)}{\mathrm{K}_{\beta / 2}\left(\mu, \square_{R}\right)} \frac{\mathrm{L}_{N-\overline{\mathrm{n}}, \beta}\left(\mu, \square_{R}^{c}\right)}{\mathrm{K}_{\beta}\left(\mu, \square_{R}^{c}\right)} \frac{\mathrm{K}_{\beta / 2}\left(\mu, \square_{R}\right)}{\mathrm{K}_{\beta}\left(\mu, \square_{R}\right)} .
\]
To evaluate the last ratio, we may make use of the Neumann free energy bounds (7.1.54). On the other hand, the first two ratios can be shown to be close to 1 by screening since screening precisely allows to compare \(\mathrm{L}_{\beta}\) and \(\mathrm{K}_{\beta}\). Moreover, the local law (8.0.1) at scale \(2 R\) provides the bounds needed for the screening (by providing good energy bounds for most configurations). We will then obtain
\[
\log \mathbb{E}_{\mathbb{Q}_{\beta}(U, \mu)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{\square_{R}}\left(X_{N}, \mu\right)\right)\right) \leq C \beta \chi(\beta) R^{\mathrm{d}}+o\left(R^{\mathrm{d}}\right)
\]
which yields the desired estimate if \(\mathcal{C}\) was chosen large enough to start with. Once this is obtained, we know that local laws hold down to scale \(\rho_{\beta}\) and we can use this to find that the difference between \(\log \mathrm{L}_{\beta}\) and \(\log \mathrm{K}_{\beta}\) is only a surface error, hence the almost additivity of \(\log \mathrm{K}_{\beta}\) up to this surface error.

\subsection*{8.2. The case of minimizers}

Let us now present rigorous results, starting with the case of energy minimizers (or \(\beta=\infty\) ) as an easier illustration of the method. We will treat in parallel the two situations described in Remark 7.12.

The idea is a simple comparison: let \(\nabla h\) be the electric field for a minimizer \(X_{N}^{0}\) of \(\mathrm{F}\left(\cdot, \mu, \mathbb{R}^{\mathrm{d}}\right)\), i.e. achieving \(\mathrm{E}_{\infty}\left(\mu, \mathbb{R}^{\mathrm{d}}\right)\) as in (7.1.56), and let \(\square_{R}\) be a cube of size \(R\) included in the (blown-up) essential support of the measure \(\mu\) (a bit far from the boundary) then if the energy in \(\square_{2 R}\) can be well bounded in terms of \(R\), we can perform inner screening relative to \(\square_{R}\) and replace it by the electric field associated to a minimizer of \(\mathrm{F}\left(\cdot, \mu, \square_{R}\right)\) inside \(\square_{R}\)
while adding only \(O\left(R^{\mathrm{d}-1}\right)\) to the energy. Comparison then allows to deduce a bound on \(\mathrm{F}^{\square}{ }_{R}\left(X_{N}^{0}, \mu, \mathbb{R}^{\mathrm{d}}\right)\).

Thanks to the comparison between the sub and superadditive energies, we can get a convergence with a rate in the case of the uniform density \(\mu=1\), second case in Remark 7.12.

Theorem 8.1 (Uniform distribution of energy and points down to microscale for minimizers). Assume \(\mathrm{d} \geq 1\) and \(\mathrm{s}=\mathrm{d}-2\).
\begin{itemize}
\item[(1)] (Neumann problems in cubes) Let \(\square_{R}\) be a closed cube of size \(R\) with \(R^{\mathrm{d}}\) an integer. There exists \(C>0\) depending only on d such that
\[
\left|\frac{\mathrm{E}_{\infty}\left(1, \square_{R}\right)}{R^{\mathrm{d}}}-f_{\mathrm{d}}(\infty)\right| \leq \frac{C}{R}
\]
where \(f_{\mathrm{d}}(\infty) \in \mathbb{R}\) and moreover, if \(X_{R^{\mathrm{d}}}\) is a minimizer for \(\mathrm{E}_{\infty}\left(\square_{R}, 1\right)\), for any cube \(\square_{L}(x) \subset \square_{R}\) such that \(L \geq C\), we have
\[
\left|\int_{\square_{L}(x)} \sum_{i=1}^{R^{\mathrm{d}}} \delta_{x_{i}}-\left|\square_{L}\right|\right| \leq C L^{\mathrm{d}-1}
\]
and the energy is uniformly distributed in the sense that
\[
\mathrm{F}^{\square}{ }_{L}(x)\left(X_{R^{\mathrm{d}}}, 1, \square_{R}\right)=L^{\mathrm{d}} f_{\mathrm{d}}(\infty)+O\left(L^{\mathrm{d}-1}\right) .
\]
\item[(2)] (Minimizers of the Coulomb energy at the usual scale). Assume that \(\mu\) is a bounded probability density supported in some compact set \(\Sigma\) and satisfies \(\mu \geq m>0\) in \(\Sigma\) (resp. let \(\mu=\mu_{V}\) ). There exists \(C>0\) depending only on \(\mathrm{d}, m,\|\mu\|_{L^{\infty}}\) such that the following holds.
Let \(X_{N}^{0}\) minimize \(\mathrm{F}_{N}\left(X_{N}, \mu\right)\) (resp. minimize \(\mathcal{H}_{N}\) ). Let \(R \geq C N^{-1 / \mathrm{d}}\) and \(Q_{R}(x)\) be a hyperrectangle of sidelengths in \([R, 2 R]\) centered at \(x\) satisfying \(N \int_{Q_{R}} \mu \in \mathbb{N}\), and
\[
\operatorname{dist}\left(Q_{R}(x), \partial \Sigma\right) \geq C N^{\frac{-2}{\mathrm{~d}(\mathrm{~d}+2)}}
\]
we have
\[
\left|\int_{Q_{R}(x)} \sum_{i=1}^{N} \delta_{x_{i}}-N \int_{Q_{R}(x)} d \mu\right| \leq C\left(N^{\frac{1}{\mathrm{~d}}} R\right)^{\mathrm{d}-1}
\]
and
\[
\left|\mathrm{F}^{Q_{R N^{1 / \mathrm{d}}}(x)}\left(\left(X_{N}^{0}\right)^{\prime}, \mu^{\prime}\right)-N f_{\mathrm{d}}(\infty)\right| Q_{R}| | \leq C\left(N^{\frac{1}{\mathrm{~d}}} R\right)^{\mathrm{d}-1} .
\]
\end{itemize}

Remark 8.1. We will give in Corollary 12.7 a variational interpretation for \(f_{\mathrm{d}}(\infty)\)
\[
f_{\mathrm{d}}(\infty)=\min \mathbb{W}(\cdot, 1)
\]
where \(\mathbb{W}\) is the "jellium renormalized energy".
The explicit rate in (8.2.3) is an improvement compared to [RNS15,PRN18]. As in [RNS15], we can also prove with the same method the same results on minimizers and the minimum of the renormalized energy \(\mathbb{W}(\cdot, 1)\) of [SS12, RS15, PS17]. For instance the limit as \(R \rightarrow \infty\) that defines \(\mathbb{W}(\cdot, 1)\) can be shown to be \(f_{\mathrm{d}}(\infty)\) with rate \(1 / R\) : the upper bound is by periodization of a minimizer for \(\mathrm{E}_{\infty}\) while the lower bound is obtained as in (8.2.12) to be combined with (8.2.1).

Proof. Step 1: bootstrap. In order to accommodate both situations of the theorem, we work at the blown up scale, and consider that \(\mu\) satisfies \(0<m \leq \mu\) in \(\Sigma\), and let \(X_{N}^{0}\) be a minimizer of \(\mathrm{F}(\cdot, \mu, U)\) among configurations with \(N=\mu(U)\) points, where \(U\) is either a cube \(\square_{R}\) or \(\mathbb{R}^{\mathrm{d}}\). Let \(u\) be the electric potential satisfying (7.1.1). We claim that if \(L \geq C\) then
\[
\mathrm{F}^{\square_{L}(x)}\left(X_{N}^{0}, \mu, U\right)+C_{0} \# I_{\square_{L}(x)} \leq C L^{\mathrm{d}}
\]
for some \(C>0\) depending only on d and \(\mu\), and \(C_{0}\) the constant in (7.1.36).
This is proven by a bootstrap. First we may reduce to proving this for hypercubes with faces parallel to the boundary of \(U\) in instance (1). We know that (8.2.7) is true for the maximal scale \(L=R\) in instance (1) or \(L=N^{1 / \mathrm{d}}\) in instance (2) by (7.1.57). Assume this is true for some \(\tilde{L}\) i.e. assume
\[
\mathrm{F}^{\square} \tilde{L}(x)\left(X_{N}^{0}, U\right)+C_{0} \# I_{\square_{\tilde{L}}(x)} \leq \mathcal{C} \tilde{L}^{\mathrm{d}},
\]
we need to show it is true for \(\frac{3}{4} \tilde{L} \geq L \geq \tilde{L} / 2\). We have emphasized the constant \(\mathcal{C}\) which must be independent of \(L\), so we need to prove that the same result holds for \(L\) with the same constant \(\mathcal{C}\). Let us reduce to \(Q_{L}\) such that \(\overline{\mathrm{n}}:=\int_{Q_{L} \cap U} \mu\) is an integer, and denote by \(n=\# I_{Q_{L}}\).

First by (8.2.8), we have from (7.1.36), (5.2.20)-(5.2.21) that
\[
|n-\overline{\mathrm{n}}| \leq C L^{\mathrm{d}-1}+C \sqrt{\mathcal{C}} L^{\mathrm{d}-\frac{1}{2}},
\]
and moreover that
\[
\int_{\square_{\tilde{L}}}\left|\nabla u_{\tilde{\mathrm{r}}}\right|^{2} \leq 4 \mathrm{c}_{\mathrm{d}}\left(\mathrm{~F}^{\square_{\tilde{L}}(x)}\left(X_{N}^{0}, U\right)+C_{0} \# I_{\square_{\tilde{L}}(x)}\right) \leq 4 \mathrm{c}_{\mathrm{d}} \mathcal{C} \tilde{L}^{\mathrm{d}} .
\]
We then apply the outer screening (with respect to \(Q_{L}\) ) of Proposition 7.18 with \(S\left(X_{N}^{0}, u\right) \leq\) \(\mathcal{C} \tilde{L}^{\mathrm{d}}\), and we make the choices of \(\ell \leq \tilde{\ell} \leq L\) that are the smallest possible to satisfy (7.2.8) \({ }^{1}\) and obtain small errors in (7.2.17). For instance we choose \(\ell=L^{\frac{\mathrm{d}}{\mathrm{d}+2}}, \tilde{\ell}=M L^{\frac{\mathrm{d}}{\mathrm{d}+2}}\), with \(M \geq 1\) large enough. The condition \(\ell \leq \tilde{\ell} \leq L\) is satisfied as long as \(L\) is larger than some constant depending on \(M\). The separation from the boundary conditions will be satisfied by assumption (see below). The screenability condition (7.2.8) is satisfied for the potential \(u\) since \(\tilde{\ell} \ell^{\mathrm{d}+1}=M \ell^{\mathrm{d}+2} \geq S\left(X_{N}^{0}, u\right)\) in view of (8.2.8) and \(\tilde{L} \leq 2 L\), if \(M\) is chosen sufficiently large in terms of \(\mathcal{C}\). This implies that the best inner and outer screenable potentials have an even smaller energy (7.2.9) and (7.2.10), and are thus screenable as well.

We use Proposition 7.18 with \(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\) minimizing \(\mathrm{F}(\cdot, \tilde{\mu}, \mathcal{N})\) where \(\tilde{\mu}\) is given by the result of the proposition (recall that that minimum is bounded by the order of the volume, see (7.1.57)). The proposition or (7.2.18) applied to minimizers of (7.2.9) and (7.2.10) thus yields in view of (8.2.9) and (8.2.8)
\[
\mathrm{E}_{\infty}\left(\mu, Q_{L}^{c}\right) \leq \mathrm{G}_{U}^{\text {out }}\left(\left.X_{N}^{0}\right|_{Q_{L}^{c}}, Q_{L}^{c}\right)+C\left(\frac{\mathcal{C}}{M} L^{\mathrm{d}}+M L^{\mathrm{d}-1} L^{\frac{\mathrm{d}}{\mathrm{~d}+2}}+\sqrt{\mathcal{C}} L^{\mathrm{d}-\frac{1}{2}}\right) .
\]
Choosing \(M\) large enough, the error in the right-hand side can be made \(\leq \frac{1}{2} \mathcal{C} L^{\mathrm{d}}\) when \(L\) is large enough, and thus combining (7.1.58), and (8.2.10), it follows that
\[
\mathrm{F}\left(X_{N}^{0}, U\right)=\mathrm{E}_{\infty}(\mu, U) \leq \mathrm{E}_{\infty}\left(\mu, Q_{L}\right)+\mathrm{E}_{\infty}\left(\mu, Q_{L}^{c}\right) \leq \mathrm{E}_{\infty}\left(\mu, Q_{L}\right)+\mathrm{G}_{U}^{\text {out }}\left(\left.X_{N}^{0}\right|_{Q_{L}^{c}}, Q_{L}^{c}\right)+\frac{1}{2} \mathcal{C} L^{\mathrm{d}} .
\]

\footnotetext{
\({ }^{1}\) Note that in the definition of \(S\left(X_{n}, w\right), w_{\hat{\mathrm{r}}}\) can be changed into \(w_{\tilde{\mathrm{r}}}\) as in (7.1.26) since \(\hat{\mathrm{r}}\) and \(\tilde{\mathrm{r}}\) coincide in the region of integration
}

On the other hand, by (7.1.25) and Lemma 7.17 (which applies since \(u\) is screenable), we have
\[
\mathrm{F}^{Q_{L}}\left(X_{N}^{0}, U\right)+\mathrm{G}_{U}^{\text {out }}\left(\left.X_{N}^{0}\right|_{Q_{L}^{c}}, Q_{L}^{c}\right) \leq \mathrm{F}\left(X_{N}^{0}, U\right) .
\]
Hence, combining the two, we deduce that if \(L\) is large enough (depending on \(\mathcal{C}\) )
\[
\mathrm{F}^{Q_{L}}\left(X_{N}^{0}, \mu, U\right) \leq \mathrm{E}_{\infty}\left(\mu, Q_{L}\right)+\frac{1}{2} \mathcal{C} L^{\mathrm{d}} .
\]
In view of (8.2.9) we have as well \(n \leq \frac{1}{2} \mathcal{C} L^{\mathrm{d}}\) if \(L\) is large enough. With (7.1.57) applied in \(Q_{L}\), this concludes the proof of (8.2.7).

Let us examine the distance condition to the boundary which the screening proposition requires. If \(\Sigma\) is a proper subset of \(U\), at each step we need a safety distance \(\tilde{\ell}\). But we chose \(\tilde{\ell}=M L^{\frac{\mathrm{d}}{\mathrm{d}+2}}\). At the first iteration \(L\) is of order \(R\), respectively \(N^{1 / \mathrm{d}}\), so \(\tilde{\ell}=M R^{\frac{\mathrm{d}}{\mathrm{d}+2}}\). At further iterations, we need \(Q_{L+\tilde{\ell}}\) to be included in \(Q_{\tilde{L}}\) so we need a further distance \(C L^{-\frac{\mathrm{d}}{\mathrm{d}+2}}\), and since \(L\) gets multiplied by a factor \(\in\left[\frac{1}{2}, \frac{3}{4}\right]\) at each step, summing the distances over the iteration still gives a condition of the form dist \(\geq M R^{\frac{\mathrm{d}}{\mathrm{d}+2}}\) at the blow-up scale, hence condition (8.2.4) at the original scale.

In the case where \(U=\square_{R}\) and we can take \(\Sigma=\mathbb{R}^{\mathrm{d}}\), we need that \(Q_{L}(x)\) has sides parallel to those of \(\square_{R}\), satisfying that the faces of \(\partial\left(\square_{L}(x) \cap \square_{R}\right)\) not belonging to \(\partial \square_{R}\) are at a distance \(\geq C R^{\frac{\mathrm{d}}{\mathrm{d}+2}}\) from the parallel faces of \(\partial \square_{R}\) for some \(C>0\). This condition is however not really restrictive, as in the first step we can always include a given \(Q_{L}\) into one satisfying the required condition and \(L \in\left(\frac{7}{8}, \frac{1}{4}\right)\). We can then repeat the argument during the bootstrap and obtain the result up the boundary.

Step 2: local laws. Now that we know (8.2.7) down to scale \(C\), we can use it to obtain
\[
|n-\overline{\mathrm{n}}| \leq C L^{\mathrm{d}-1} .
\]
Following the relations after (8.2.10), we find the improvement
\[
\mathrm{F}^{Q_{L}}\left(X_{N}^{0}, \mu, U\right) \leq \mathrm{E}_{\infty}\left(\mu, Q_{L}\right)+C L^{\mathrm{d}-1}
\]
and also that (8.2.11) holds. By screening, i.e. by Proposition 7.18 applied in \(Q_{L}\) to \(\left.X_{N}^{0}\right|_{Q_{L}}\) and \(u\), we also have
\[
\mathrm{E}_{\infty}\left(\mu, Q_{L}\right) \leq \mathrm{F}^{Q_{L}}\left(X_{N}^{0}, \mu, U\right)+C L^{\mathrm{d}-1},
\]
so we conclude that
\[
\mathrm{F}^{Q_{L}}\left(X_{N}^{0}, \mu, U\right)=\mathrm{E}_{\infty}\left(\mu, Q_{L}\right)+O\left(L^{\mathrm{d}-1}\right),
\]
with the \(O\) depending only on \(\mathrm{d}, m\) and \(\|\mu\|_{L^{\infty}}\).
Step 3: Conclusion. Let \(U=\square_{2 R}\) with \(R^{\mathrm{d}}\) an integer, and \(\mu=1\), and \(X_{\bar{N}}^{0}\) be a minimizer of \(\mathrm{F}\left(\cdot, 1, \square_{2 R}\right)\), splitting \(U\) into \(2^{\mathrm{d}}\) cubes of size \(R\), denoted \(\square_{R}^{i}\), and using (7.1.25), we have
\[
\mathrm{E}_{\infty}\left(1, \square_{2 R}\right)=\mathrm{F}\left(X_{\bar{N}}^{0}, 1, \square_{2 R}\right) \geq \sum_{i} \mathrm{~F}^{\square_{R}^{i}}\left(X_{\bar{N}}^{0}, 1, \square_{2 R}\right) .
\]
Inserting the result (8.2.13), it follows that
\[
\mathrm{E}_{\infty}\left(1, \square_{2 R}\right) \geq 2^{\mathrm{d}} \mathrm{E}_{\infty}\left(1, \square_{R}\right)+O\left(R^{\mathrm{d}-1}\right)
\]
and combining with (7.1.58), we arrive at
\[
\frac{\mathrm{E}_{\infty}\left(1, \square_{2 R}\right)}{\left|\square_{2 R}\right|}=\frac{\mathrm{E}_{\infty}\left(1, \square_{R}\right)}{\left|\square_{R}\right|}+O\left(R^{-1}\right) .
\]

Applying this iteratively to \(2^{k} R\) and summing the series, we deduce that
\[
f_{\mathrm{d}}(\infty):=\lim _{R \rightarrow \infty} \frac{\mathrm{E}_{\infty}\left(1, \square_{R}\right)}{\left|\square_{R}\right|}
\]
exists and that (8.2.1) holds. We also then obtain (8.2.3) from (8.2.13) and (8.2.2) from (8.2.11).

For the case of (2), we apply the results of the previous steps with \(U=\mathbb{R}^{\mathrm{d}}, \mu=\mu^{\prime}\), and then a blow-down, using (5.2.8). The relation (8.2.6) is a rewriting of (8.2.13) and (8.2.5) follows from (8.2.11). \(\square\)

\subsection*{8.3. Local laws with temperature}
8.3.1. Statement. We now turn to the question of proving (8.0.1) with temperature \(\beta>0\). This is more difficult since we have to deal with many configurations at once. The following statement is meant again to either be applied with \(U=\mathbb{R}^{\mathrm{d}}\), giving information on the Gibbs measure \(\mathbb{Q}_{\beta}\left(\mathbb{R}^{\mathrm{d}}, \mu\right)\), or to \(U\) a hyperrectangle and \(\Lambda=\mathbb{R}^{\mathrm{d}}\) (in which case condition (8.3.1) is empty) giving the local law for the Neumann Gibbs measure \(\mathbb{Q}_{\beta}(U, \mu)\) in a hyperrectangle. Since we have made some simplifications compared to [AS21], we obtain a better result than in that paper, in particular some assumption is removed and \(\rho_{\beta}\) (defined in (8.0.2)) is improved, and the result is valid for \(\mathrm{d}=1\).

In the theorem, we place the same assumptions as in Proposition 7.10 to ensure the a priori bound (7.1.54). We recall that by (5.1.11) the original Coulomb gas Gibbs measure is equal to \(\mathbb{Q}_{\beta}\left(\mathbb{R}^{\mathrm{d}}, \mu_{\theta}^{\prime}\right)\) for \(\mu_{\theta}^{\prime}\) the blown-up thermal equilibrium measure, and that as discussed after (5.2.28)-(5.2.29), these assumptions are satisfied for \(\mu_{\theta}^{\prime}\) in \(\Lambda=\Sigma^{\prime}\) provided (A5) holds and \(\theta \geq \theta_{0}>0\). Thus the theorem below applies to (1.1.5) as soon as \(\theta>\theta_{0}\) and (A1)-(A5) hold.

Theorem 8.2 (Local laws). Assume \(\mathrm{d} \geq 1\) and \(\mathrm{s}=\mathrm{d}-2\). Let \(U\) be an open subset of \(\mathbb{R}^{\mathrm{d}}\) with bounded and piecewise \(C^{1}\) boundary and \(\mu\) be a bounded nonnegative density such that \(\mu(U)=N\) is an integer. Assume that \(\mu \geq m>0\) in a set \(\Lambda\). If \(\mathrm{s} \leq 0\) and \(U\) is unbounded, assume in addition that (5.2.28), (5.2.29) and (5.2.37) hold. There exists a constant \(C>0\) depending only on \(\mathrm{d}, m,\|\mu\|_{L^{\infty}}\) and the constants in the assumptions, such that the following holds.

Let \(\square_{R}(x)\) be a closed a cube of size \(R \geq \rho_{\beta}\) centered at \(x\) (where \(\rho_{\beta}\) as is in (8.0.2)) with
\[
\operatorname{dist}\left(\square_{R}(x), \partial \Lambda \cap U\right) \geq d_{0}
\]
where
\[
d_{0}:=C \max \left(\left(\frac{N^{\frac{1}{\mathrm{~d}}}}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}} N^{\frac{1}{\mathrm{~d}}}, N^{\frac{1}{\mathrm{~d}+2}}\right),
\]
we have, for \(C_{0}\) the constant in (7.1.36),
\[
\left|\log \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{1}{2} \beta\left(\mathrm{~F}^{\square_{R}(x)}(\cdot, \mu, U)+C_{0} \# I_{\square_{R}(x)}\right)\right)\right)\right| \leq C \beta \chi(\beta) R^{\mathrm{d}} .
\]
8.3.2. Proof of the local laws with temperature. When studying Gibbs measures, we need to show that given a set of configurations with well-controlled energy, we may screen them and sample new points in \(\mathcal{N}\) to obtain a set with large enough volume in which (7.2.17) holds. This is possible and yields comparison of partition functions (reduced to screenable configurations) as stated in the following proposition from [AS21].

Here the quantity \(\varepsilon_{e}\) corresponds to the energy error while \(\varepsilon_{v}\) corresponds to the volume error. We want the volume errors to be bounded by \(O(\beta)\) times the volume, which is more difficult to obtain when \(\beta\) is small.

Proposition 8.2. With the same assumptions and notation as in Proposition 7.18, assume in addition that \(\tilde{\ell} \geq \max \left(\beta^{-\frac{1}{\mathrm{~d}-\mathrm{s}}} \mathbf{1}_{\mathrm{s} \leq 0}, 1\right)\). Let us define the set \(\mathcal{D}_{s, z}\) to be
\[
\mathcal{D}_{s, z}=\left\{X_{n} \in \Omega^{n}, \bar{S}\left(X_{n}\right) \leq s \text { and } \bar{S}^{\prime}\left(X_{n}\right) \leq z\right\}
\]
where \(\bar{S}, \bar{S}^{\prime}\) are as in (7.2.11), resp. (7.2.12), relative to \(\Omega\). For any number \(s\) such that
\[
\ell^{\mathrm{d}+1} \geq C \min \left(\frac{s}{\tilde{\ell}}, z\right),
\]
and
\[
s<c \tilde{\ell}^{2} R^{\mathrm{d}-1}
\]
for some \(c>0\) small enough (depending only on \(\mathrm{d}, m,\|\mu\|_{L^{\infty}}\) ), there exists \(\alpha, \alpha^{\prime}\) satisfying \(\alpha+n-\overline{\mathrm{n}} \geq 1\),
\[
\left|\frac{\alpha^{\prime}}{\alpha}-1\right| \leq C\left(\frac{1}{\tilde{\ell}}+\frac{s}{\tilde{\ell}^{2} R^{\mathrm{d}-1}}\right), \quad \frac{1}{C} \tilde{\ell} R^{\mathrm{d}-1} \leq \alpha \leq C \tilde{\ell} R^{\mathrm{d}-1}
\]
such that letting
\[
\varepsilon_{e}:=C\left(\frac{s \ell}{\tilde{\ell}}+R^{\mathrm{d}-1} \tilde{\ell} \chi(\beta)+|n-\overline{\mathrm{n}}|\right)
\]
and
\begin{itemize}
\item[-] if \(\ell^{\mathrm{d}+1} \geq C \frac{s}{\tilde{\ell}}\) in (8.3.5)
\end{itemize}
\[
\begin{aligned}
& \varepsilon_{v}:=C\left(\frac{s}{\ell \tilde{\ell}}+\eta R^{\mathrm{d}-1}+\log \frac{\tilde{\ell}}{\eta}\right) \\
+ & \overline{\mathrm{n}}-n+\alpha-\alpha^{\prime}+(\overline{\mathrm{n}}-n-\alpha) \log \frac{\alpha}{\alpha^{\prime}}-\left(\alpha+n-\overline{\mathrm{n}}+\frac{1}{2}\right) \log \left(1+\frac{n-\overline{\mathrm{n}}}{\alpha}\right)+\frac{1}{2} \log \frac{n}{\overline{\mathrm{n}}}
\end{aligned}
\]
\begin{itemize}
\item[-] otherwise
\end{itemize}
\[
\begin{aligned}
& \varepsilon_{v}:=C\left(\frac{s}{\ell \tilde{\ell}}+\eta R^{\mathrm{d}-1}+\log \frac{\tilde{\ell}}{\ell}+\frac{\ell}{\eta} \log \frac{R}{\ell}\right) \\
+ & \overline{\mathrm{n}}-n+\alpha-\alpha^{\prime}+(\overline{\mathrm{n}}-n-\alpha) \log \frac{\alpha}{\alpha^{\prime}}-\left(\alpha+n-\overline{\mathrm{n}}+\frac{1}{2}\right) \log \left(1+\frac{n-\overline{\mathrm{n}}}{\alpha}\right)+\frac{1}{2} \log \frac{n}{\overline{\mathrm{n}}}
\end{aligned}
\]
we have that if \(\eta\) satisfies (7.2.14)
\[
\begin{aligned}
& \frac{1}{n!} \int_{\mathcal{D}_{s, z}} \exp \left(-\beta \mathrm{G}_{U}^{\text {inn } / \text { out }}\left(X_{n}, \mu, \Omega\right)\right) d \mu^{\otimes n}\left(X_{n}\right) \\
& \quad \leq C \exp \left(\beta \varepsilon_{e}+\varepsilon_{v}\right) \frac{\overline{\mathrm{n}}^{\overline{\mathrm{n}}}}{\overline{\mathrm{n}}!} \mathrm{K}_{\beta}(\mu, \Omega) \int_{\Omega^{\overline{\mathrm{n}}}} \exp \left(-\beta \mathrm{F}\left(Y_{\overline{\mathrm{n}}}, \Omega\right)\right) d \mu^{\otimes \overline{\mathrm{n}}}\left(Y_{\overline{\mathrm{n}}}\right),
\end{aligned}
\]
where \(\mathrm{G}_{U}^{\mathrm{inn} / \text { out }}\) is as in Definition 7.15 and \(\mathrm{K}_{\beta}\) as in (7.1.13). Here \(C>0\) depends only on \(\mathrm{d}, m,\|\mu\|_{L^{\infty}}\).

Proof. Again, we consider the inner screening case, the outer case being parallel. The set \(\mathcal{D}_{s, z}\) consists of configurations with controlled energy, which satisfy the screenability condition (7.2.8) as soon as (8.3.5) holds. Let us first consider the first situation in which (7.2.8) is satisfied with \(S\left(X_{n}, w\right) / \tilde{\ell}\). In that case, the set \(\mathcal{O}\left(X_{n}\right)\) (we emphasize here for a moment the dependence on \(X_{n}\) ) is of the form \(Q_{t} \cap U\). We may split \(\mathcal{D}_{s, z}\) into a disjoint union \(\cup_{k} \mathcal{E}_{k}\) where
\[
\mathcal{E}_{k}=\left\{X_{n} \in \mathcal{D}_{s, z}, \mathcal{O}\left(X_{n}\right)=Q_{t}, t \in[R-2 \tilde{\ell}+k \eta, R-2 \tilde{\ell}+(k+1) \eta)\right\} .
\]
There are \(O(\tilde{\ell} / \eta)\) such sets that are nonempty. Thus, for each \(X_{n} \in \mathcal{D}_{s, z} \cap \mathcal{E}_{k}\) with \(s, z\) satisfying (8.3.5), the screening construction of Proposition 7.18 can be applied to the best screenable potential achieving the minimum in (7.2.11). This provides a number \(n_{\mathcal{O}}\left(X_{n}\right)\) and a set \(\mathcal{O}\left(X_{n}\right)\) (we emphasize again their dependence on \(X_{n}\) ). When screening, we delete \(n-n_{\mathcal{O}}\) points in the configuration, those that fell outside of \(\mathcal{O}\), there are \(\binom{n}{n_{\mathcal{O}}}\) ways of choosing the indices of the points that get deleted. In terms of volume of configurations, this loses at most \(\mu(\mathcal{N})^{n-n_{\mathcal{O}}}\) volume. In addition we glue each \(\left.X_{n}\right|_{\mathcal{O}}\) with \(\overline{\mathrm{n}}-n_{\mathcal{O}}\) points of \(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}=\) \(\left(z_{1}, \ldots, z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\right)\) in \(\mathcal{N}_{\eta}\), there are \(\binom{\overline{\mathrm{n}}}{n_{\mathcal{O}}}\) ways of choosing the indices for the gluing, resulting in configurations \(Y_{\overline{\mathrm{n}}}\) in \(\Omega\) satisfying (7.2.17) and coinciding with \(X_{n}\) in \(\mathcal{O}\). Since there is an \(\eta\)-sized point-free layer in \(\mathcal{N}\) near \(\partial \mathcal{O}\), this guarantees that two configurations in each \(\mathcal{E}_{k}\) have their \(\partial \mathcal{O}\) at distance \(\leq \eta\) of each other, hence for each \(k\) the same configuration \(Y_{\overline{\mathrm{n}}}\) cannot be produced twice from configurations in \(\mathcal{E}_{k}\) (this is the reason for this point-free zone).

We then integrate the choices of \(\left(z_{1}, \ldots, z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\right)\) with respect to the measure \(\mu\) restricted to \(\mathcal{N}\), and after summing over the \(O\left(\frac{\tilde{\ell}}{\eta}\right)\) possible values of \(k\), we deduce that
\[
\begin{aligned}
& \int_{\Omega^{\overline{\mathrm{n}}}} \exp \left(-\beta \mathrm{F}\left(Y_{\overline{\mathrm{n}}}, \mu, \Omega\right)\right) d \mu^{\otimes \overline{\mathrm{n}}}\left(Y_{\overline{\mathrm{n}}}\right) \\
& \quad \geq \frac{\eta}{C \tilde{\ell}} \int_{\mathcal{D}_{s, z}} \int_{\mathcal{N}_{\eta}\left(X_{n}\right)^{\overline{\mathrm{n}}-n_{\mathcal{O}}}} \exp \left[-\beta \mathrm{G}_{U}^{\text {inn } / \text { out }}\left(X_{n}, \Omega\right)-C \beta\left(\frac{s \ell}{\tilde{\ell}}+R^{\mathrm{d}-1} \tilde{\ell}+\mathrm{F}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}, \tilde{\mu}\left(X_{n}\right), \mathcal{N}_{\eta}\left(X_{n}\right)\right)\right.\right. \\
& \left.\left.\quad+|\overline{\mathrm{n}}-n|+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)\right] \\
& \quad \times\left.\frac{\binom{\bar{n}}{n_{\mathcal{O}}}}{\binom{n}{n_{\mathcal{O}}}} \frac{1}{\mu(\mathcal{N})^{n-n_{\mathcal{O}}}} d \mu\right|_{\mathcal{N}_{\eta}} ^{\otimes\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\right) d \mu^{\otimes n}\left(X_{n}\right)
\end{aligned}
\]
We will need the following that controls the free energy added in the screening layer in the same spirit as the free energy a priori bounds of Lemma 5.12 and Proposition 7.10.

Lemma 8.3. For each \(X_{n} \in \mathcal{D}_{s, z}\), we have
\[
\begin{aligned}
& \left.\int_{\mathcal{N}_{\eta}^{\overline{\mathrm{n}}-n_{\mathcal{O}}}} \exp \left(-C \beta\left(\mathrm{~F}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}, \tilde{\mu}, \mathcal{N}_{\eta}\right)+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)\right) d \mu\right|_{\mathcal{N}_{\eta}} ^{\otimes\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\right) \\
& \quad \geq\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)^{\overline{\mathrm{n}}-n_{\mathcal{O}}} \exp \left(\mu\left(\mathcal{N}_{\eta}\right)-\tilde{\mu}\left(\mathcal{N}_{\eta}\right)-C\left(\beta \chi(\beta) R^{\mathrm{d}-1} \tilde{\ell}+\frac{s}{\ell \tilde{\ell}}+\frac{\eta^{2}}{\ell} R^{\mathrm{d}-1}\right)\right) .
\end{aligned}
\]

Before giving the proof of (8.3.13), let us use it to obtain the proposition. By Stirling's formula, we have
\[
\begin{aligned}
& \log \left(\frac{\left(n-n_{\mathcal{O}}\right)!}{\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)!} \frac{\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)^{\overline{\mathrm{n}}-n_{\mathcal{O}}}}{\mu(\mathcal{N})^{n-n_{\mathcal{O}}}}\right) \\
& \quad \geq \overline{\mathrm{n}}-n+\left(n-n_{\mathcal{O}}\right) \log \frac{n-n_{\mathcal{O}}}{\mu(\mathcal{N})}+\frac{1}{2} \log \frac{\overline{\mathrm{n}}\left(n-n_{\mathcal{O}}\right)}{n\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)}-C .
\end{aligned}
\]
Combining (8.3.13)-(8.3.14) and inserting into (8.3.12), we obtain, for a constant \(C\) depending only on \(\mathrm{d}, m\) and \(\|\mu\|_{L^{\infty}}\),
\[
\begin{aligned}
& \frac{1}{\overline{\mathrm{n}}!} \int_{\Omega^{\overline{\mathrm{n}}}} \exp \left(-\beta \mathrm{F}\left(Y_{\overline{\mathrm{n}}}, \mu, \Omega\right)\right) d \mu^{\otimes \overline{\mathrm{n}}}\left(Y_{\overline{\mathrm{n}}}\right) \\
& \quad \geq \exp \left(-C \beta\left(\frac{s \ell}{\tilde{\ell}}+R^{\mathrm{d}-1} \tilde{\ell} \chi(\beta)+|\overline{\mathrm{n}}-n|\right)-C \frac{s}{\ell \tilde{\ell}}-C \frac{\eta^{2}}{\ell} R^{\mathrm{d}-1}-\log \frac{\tilde{\ell}}{\eta}\right) \\
& \quad \times \frac{1}{n!} \int_{\mathcal{D}_{s, z}}\left[\exp \left(-\beta \mathrm{G}_{U}^{\text {inn/out }}\left(X_{n}, \Omega\right)+\overline{\mathrm{n}}-n+\mu\left(\mathcal{N}_{\eta}\right)-\tilde{\mu}\left(\mathcal{N}_{\eta}\right)\right)\right. \\
& \left.\quad \times \exp \left(\left(n-n_{\mathcal{O}}\right) \log \frac{n-n_{\mathcal{O}}}{\mu(\mathcal{N})}+\frac{1}{2} \log \frac{\overline{\mathrm{n}}\left(n-n_{\mathcal{O}}\right)}{n\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)}-C\right)\right] d \mu^{\otimes n}\left(X_{n}\right)
\end{aligned}
\]
We may next use a mean-value argument to obtain, for some configuration \(X_{n}^{0} \in \Omega^{n}\),
\[
\begin{aligned}
& \frac{1}{\overline{\mathrm{n}!}} \int_{\Omega^{\overline{\mathrm{n}}}} \exp \left(-\beta \mathrm{F}\left(Y_{\overline{\mathrm{n}}}, \Omega\right)\right) d \mu^{\otimes \overline{\mathrm{n}}}\left(Y_{\overline{\mathrm{n}}}\right) \\
& \geq \exp \left[\overline{\mathrm{n}}-n+\mu\left(\mathcal{N}_{\eta}\left(X_{n}^{0}\right)\right)-\tilde{\mu}\left(\mathcal{N}_{\eta}\left(X_{n}^{0}\right)\right)+\left(n-n_{\mathcal{O}}\left(X_{n}^{0}\right)\right) \log \frac{n-n_{\mathcal{O}}\left(X_{n}^{0}\right)}{\mu\left(\mathcal{N}\left(X_{n}^{0}\right)\right)}\right. \\
& \left.\quad+\frac{1}{2} \log \frac{\overline{\mathrm{n}}\left(n-n_{\mathcal{O}}\left(X_{n}^{0}\right)\right)}{n\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\left(X_{n}^{0}\right)\right)}-C-C \beta\left(\frac{s \ell}{\tilde{\ell}}+R^{\mathrm{d}-1} \tilde{\ell} \chi(\beta)+|\overline{\mathrm{n}}-n|\right)-C \frac{s}{\ell \tilde{\ell}}-C \frac{\eta^{2}}{\ell} R^{\mathrm{d}-1}-\log \frac{\tilde{\ell}}{\eta}\right] \\
& \quad \times \frac{1}{n!} \int_{\mathcal{D}_{s, z}} \exp \left(-\beta \mathrm{G}_{U}^{\text {inn } / \text { out }}\left(X_{n}, \Omega\right)\right) d \mu^{\otimes n}\left(X_{n}\right)
\end{aligned}
\]
We then let \(\alpha=\tilde{\mu}\left(\mathcal{N}\left(X_{n}^{0}\right)\right)\) and \(\alpha^{\prime}=\mu\left(\mathcal{N}\left(X_{n}^{0}\right)\right)\). We note that in view of (7.2.15), we have \(\alpha+n-\overline{\mathrm{n}}=n-n_{\mathcal{O}\left(X_{n}^{0}\right)} \geq 0\) and we may even reduce to the situation where this is \(\geq 1\) otherwise the corresponding term in Stirling's formula should be 0. We also note that by construction of \(\tilde{\mu}, \mu\left(\mathcal{N}_{\eta}\left(X_{n}^{0}\right)\right)-\tilde{\mu}\left(\mathcal{N}_{\eta}\left(X_{n}^{0}\right)\right)=\alpha^{\prime}-\alpha-\int_{\mathcal{N} \backslash \mathcal{N}_{\eta}} \mu=\alpha^{\prime}-\alpha+O\left(\eta R^{\mathrm{d}-1}\right)\). In view of (7.2.15), we have that (8.3.7) holds and we may rewrite the first exponential terms as
\[
\begin{aligned}
& \exp \left(\overline{\mathrm{n}}-n+\alpha^{\prime}-\alpha+O\left(\eta R^{\mathrm{d}-1}\right)+(n-\overline{\mathrm{n}}+\alpha) \log \frac{n-\overline{\mathrm{n}}+\alpha}{\alpha^{\prime}}+\frac{1}{2} \log \frac{\overline{\mathrm{n}}(n-\overline{\mathrm{n}}+\alpha)}{n \alpha}\right) \\
= & \exp \left(\overline{\mathrm{n}}-n+\alpha^{\prime}-\alpha+O\left(\eta R^{\mathrm{d}-1}\right)+(n-\overline{\mathrm{n}}+\alpha) \log \frac{\alpha}{\alpha^{\prime}}+\left(n-\overline{\mathrm{n}}+\alpha+\frac{1}{2}\right) \log \left(1+\frac{n-\overline{\mathrm{n}}}{\alpha}\right)\right) .
\end{aligned}
\]
Rearranging terms and recalling that \(\eta \leq \ell\), we obtain the proposition in that case.
Finally, we consider the second case where (7.2.8) is not satisfied with \(\frac{S\left(X_{n}, w\right)}{\tilde{\ell}}\). In that case, there are \(O\left(\frac{\tilde{\ell}}{\ell}\right)\) choices of strips of the form \(Q_{t+\ell} \backslash Q_{t}\) where \(\partial \mathcal{O}\) can lie. For each of them, there are \(O\left(\frac{R^{\mathrm{d}-1}}{\ell^{\mathrm{d}-1}}\right)\) facets forming \(\partial \mathcal{O}\), and \(O(\ell / \eta)\) choices for each so that we know
their location up to an error \(\eta\). This allows to partition \(\mathcal{D}_{s, z}\) into \(O\left(\frac{\tilde{\ell}}{\ell}\left(\frac{R^{\mathrm{d}-1}}{\ell^{\mathrm{d}-1}}\right)^{\ell / \eta}\right)\) sets \(\mathcal{E}_{k}\), such that two configurations in each \(\mathcal{E}_{k}\) have their \(\partial \mathcal{O}\) at distance \(\leq \eta\) of each other (this then ensures thanks to the point-free \(\eta\)-layer that two such configurations cannot be screened into the same configuration). The rest of the proof is identical as in the first case, except for the factor \(\frac{\tilde{\ell}}{\ell}\left(\frac{R^{\mathrm{d}-1}}{\ell^{\mathrm{d}-1}}\right)^{\ell / \eta}\) replacing \(\frac{\eta}{\tilde{\ell}}\). This adds an extra \(\log \frac{\tilde{\ell}}{\ell}+C \frac{\ell}{\eta} \log \frac{R}{\ell}\) to the volume error, and the proof is complete. \(\square\)

Proof of Lemma 8.3. Applying Jensen's inequality, we find
\[
\begin{aligned}
& \left.\int_{\mathcal{N}_{\eta}^{\overline{\mathrm{n}}-n_{\mathcal{O}}}} \exp \left(-C \beta\left(\mathrm{~F}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}, \tilde{\mu}, \mathcal{N}_{\eta}\right)+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)\right) d \mu\right|_{\mathcal{N}_{\eta}} ^{\otimes\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\right) \\
& =\int_{\mathcal{N}_{\eta}^{\overline{\mathrm{n}}-n_{\mathcal{O}}}} \exp \left[-C \beta\left(\mathrm{~F}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}, \tilde{\mu}, \mathcal{N}_{\eta}\right)+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)+\sum_{i=1}^{\overline{\mathrm{n}}-n_{\mathcal{O}}} \log \frac{\mu}{\tilde{\mu}}\left(z_{i}\right)\right] d \tilde{\mu}^{\otimes\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\right) \\
& \geq \tilde{\mu}\left(\mathcal{N}_{\eta}\right)^{\overline{\mathrm{n}}-n_{\mathcal{O}}} \exp \left[\tilde { \mu } ( \mathcal { N } _ { \eta } ) ^ { n _ { \mathcal { O } } - \overline { \mathrm { n } } } \int _ { \mathcal { N } _ { \eta } ^ { \overline { \mathrm { n } } - n _ { \mathcal { O } } } } \left(-C \beta\left(\mathrm{~F}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}, \tilde{\mu}, \mathcal{N}_{\eta}\right)+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)\right.\right. \\
& \left.\left.+\sum_{i=1}^{\overline{\mathrm{n}}-n_{\mathcal{O}}} \log \frac{\mu}{\tilde{\mu}}\left(z_{i}\right)\right) d \tilde{\mu}^{\otimes\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\right)\right]
\end{aligned}
\]
where we recall that \(\tilde{\mu}\left(\mathcal{N}_{\eta}\right)=\overline{\mathrm{n}}-n_{\mathcal{O}}\). We then use the same proof as in Lemma 5.12, Proposition 5.14 and Proposition 7.10. The term \(\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\) adds a contribution
\[
-C \beta\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)^{\overline{\mathrm{n}}-n_{\mathcal{O}}} \sum_{i \in I_{\partial}} \int_{\left|z-x_{i}\right| \leq \tilde{\mathrm{r}}_{i}} \mathrm{~g}\left(x_{i}-z\right) d \tilde{\mu}(z) \geq-C \beta\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)^{\overline{\mathrm{n}}-n_{\mathcal{O}}} \# I_{\partial}
\]
and, by \(\# I_{\partial} \leq C s / \tilde{\ell}\) and (8.3.6), we conclude that
\[
\begin{aligned}
& \left.\int_{\mathcal{N}_{\eta}^{\overline{\mathrm{n}}-n_{\mathcal{O}}}} \exp \left(-C \beta\left(\mathrm{~F}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}, \tilde{\mu}, \mathcal{N}_{\eta}\right)+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)\right) d \mu\right|_{\mathcal{N}} ^{\otimes\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\right) \\
& \quad \geq\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)^{\overline{\mathrm{n}}-n_{\mathcal{O}}} \exp \left(\int_{\mathcal{N}_{\eta}} \tilde{\mu} \log \frac{\mu}{\tilde{\mu}}-C \beta R^{\mathrm{d}-1} \tilde{\ell}\left(1+|\mathrm{g}(R)| \mathbf{1}_{\mathrm{s} \leq 0}\right)\right)
\end{aligned}
\]
In the case \(\mathrm{s} \leq 0\) i.e. \(\mathrm{d}=1,2\), in view of the fact that \(\tilde{\ell} \geq \beta^{-\frac{1}{\mathrm{~d}-\mathrm{s}}}\), we see from its construction that \(\mathcal{N}_{\eta}\) can be partitioned into disjoint nondegenerate cells of size \(\max \left(1, \beta^{-\frac{1}{\mathrm{~d}-\mathrm{s}}}\right)\) in which \(\tilde{\mu}\) integrates to an integer. Using superadditivity as in the proof of Propositions 5.14 and 7.10, we can improve this into
\[
\begin{array}{r}
\left.\int_{\mathcal{N}_{\eta}^{\overline{\mathrm{n}}-n_{\mathcal{O}}}} \exp \left(-C \beta\left(\mathrm{~F}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}, \tilde{\mu}, \mathcal{N}_{\eta}\right)+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)\right) d \mu\right|_{\mathcal{N}_{\eta}} ^{\otimes\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\right) \\
\geq\left(\overline{\mathrm{n}}-n_{\mathcal{O}}\right)^{\overline{\mathrm{n}}-n_{\mathcal{O}}} \exp \left(\int_{\mathcal{N}_{\eta}} \tilde{\mu} \log \frac{\mu}{\tilde{\mu}}-C \beta \chi(\beta) R^{\mathrm{d}-1} \tilde{\ell}\right) .
\end{array}
\]

Using then (7.2.16), (8.3.6) and (7.2.15) we have \(\left|\frac{\mu}{\tilde{\mu}}-1\right|<\frac{1}{2}\) in \(\mathcal{N}_{\eta}\) if \(c\) is chosen small enough and thus by Taylor expansion
\[
\int_{\mathcal{N}_{\eta}} \tilde{\mu} \log \frac{\mu}{\tilde{\mu}}=\int_{\mathcal{N}_{\eta}} \mu-\tilde{\mu}+O\left(\int_{\mathcal{N}_{\eta}} \frac{|\mu-\tilde{\mu}|^{2}}{\tilde{\mu}}\right)=\mu\left(\mathcal{N}_{\eta}\right)-\tilde{\mu}\left(\mathcal{N}_{\eta}\right)+O\left(\frac{s}{\ell \tilde{\ell}}+\frac{\eta^{2}}{\ell} R^{\mathrm{d}-1}\right) .
\]
Together with (7.2.15) and (8.3.15) this concludes the proof. \(\square\)

Remark 8.4. When summing the contributions over \(\Omega\) where \(n\) points fall and \(U \backslash \Omega\) where \(N-n\) points fall, the errors of (8.3.9) compensate and add up to a well bounded error. More precisely, if \(\alpha, \alpha^{\prime}\), respectively \(\gamma, \gamma^{\prime}\) satisfy (8.3.7) then for every \(n\) we have
\[
\begin{aligned}
& \alpha-\alpha^{\prime}+(\overline{\mathrm{n}}-n-\alpha) \log \frac{\alpha}{\alpha^{\prime}}-\left(\alpha+n-\overline{\mathrm{n}}+\frac{1}{2}\right) \log \left(1+\frac{n-\overline{\mathrm{n}}}{\alpha}\right)+\frac{1}{2} \log \frac{n}{\overline{\mathrm{n}}} \\
+ & \gamma^{\prime}-\gamma+(n-\overline{\mathrm{n}}-\gamma) \log \frac{\gamma}{\gamma^{\prime}}-\left(\gamma+\overline{\mathrm{n}}-n+\frac{1}{2}\right) \log \left(1+\frac{\overline{\mathrm{n}}-n}{\gamma}\right)+\frac{1}{2} \log \frac{N-n}{N-\overline{\mathrm{n}}} \\
& \leq C\left(\frac{R^{\mathrm{d}-1}}{\tilde{\ell}}+\frac{s^{2}}{\tilde{\ell}^{3} R^{\mathrm{d}-1}}\right) .
\end{aligned}
\]

Proof. First we notice that since the expressions arising here originate in Stirling's formula, they can be restricted to the case of \(\alpha+n-\overline{\mathrm{n}} \geq 1, \gamma+\overline{\mathrm{n}}-n \geq 1, n \geq 1\) and \(N-n \geq 1\) (all the quantities involved are integers).

We then study the expression in the left-hand side of (8.3.17) as a function of the real variable \(n\) (with the above constraints). Differentiating in \(n\), we find that it achieves its maximum when
\[
\begin{aligned}
\log \frac{\gamma \alpha^{\prime}}{\gamma^{\prime} \alpha}-\log \left(1+\frac{n-\overline{\mathrm{n}}}{\alpha}\right)+\frac{1}{2(\alpha+n-\overline{\mathrm{n}})}+\log \left(1+\frac{\overline{\mathrm{n}}-n}{\gamma}\right)- & \frac{1}{2(\gamma+\overline{\mathrm{n}}-n)} \\
& +\frac{1}{2 n}-\frac{1}{2(N-n)}=0 .
\end{aligned}
\]
Using \(\alpha+n-\overline{\mathrm{n}} \geq 1, \gamma+\overline{\mathrm{n}}-n \geq 1, n \geq 1, N-n \geq 1\) and (8.3.7) we deduce that
\[
\left|\log \left(1+\frac{\overline{\mathrm{n}}-n}{\gamma}\right)-\log \left(1+\frac{n-\overline{\mathrm{n}}}{\alpha}\right)\right| \leq C
\]
and thus
\[
\frac{1+\frac{\overline{\mathrm{n}}-n}{\gamma}}{1+\frac{n-\overline{\mathrm{n}}}{\alpha}} \text { is bounded above and below }
\]
and it follows easily in view of (8.3.7) that \(|n-\overline{\mathrm{n}}| \leq C \tilde{\ell} R^{\mathrm{d}-1}\). To find the maximum of (8.3.17) it thus suffices to maximize it for such \(n\) 's. But for such \(n\) 's we may check that \(\frac{1}{2} \log \left(1+\frac{n-\overline{\mathrm{n}}}{\alpha}\right), \frac{1}{2} \log \left(1+\frac{\overline{\mathrm{n}}-n}{\gamma}\right), \log \frac{n}{\overline{\mathrm{n}}}\) and \(\log \frac{N-n}{N-\overline{\mathrm{n}}}\) are all bounded by a constant depending only on \(\mathrm{d}, m,\|\mu\|_{L^{\infty}}\), hence it suffices to obtain a bound for
\[
\begin{aligned}
\alpha-\alpha^{\prime}+(\overline{\mathrm{n}}-n-\alpha) & \log \frac{\alpha}{\alpha^{\prime}}-(\alpha+n-\overline{\mathrm{n}}) \log \left(1+\frac{n-\overline{\mathrm{n}}}{\alpha}\right) \\
& +\gamma^{\prime}-\gamma+(n-\overline{\mathrm{n}}-\gamma) \log \frac{\gamma}{\gamma^{\prime}}-(\gamma+\overline{\mathrm{n}}-n) \log \left(1+\frac{\overline{\mathrm{n}}-n}{\gamma}\right) .
\end{aligned}
\]

Differentiating in \(n\), we find that this expression is maximal exactly for
\[
1+\frac{\overline{\mathrm{n}}-n}{\gamma}=\frac{\gamma^{\prime} \alpha}{\gamma \alpha^{\prime}}\left(1+\frac{n-\overline{\mathrm{n}}}{\alpha}\right) \Leftrightarrow n=\overline{\mathrm{n}}+\frac{\frac{\gamma}{\gamma^{\prime}}-\frac{\alpha}{\alpha^{\prime}}}{\frac{1}{\gamma^{\prime}}+\frac{1}{\alpha^{\prime}}}
\]
Inserting this into (8.3.18) we find that the expression is then equal to
\[
\begin{aligned}
\alpha-\alpha^{\prime}-\alpha \log \frac{\alpha}{\alpha^{\prime}}-\alpha \log \left(1+\frac{n-\overline{\mathrm{n}}}{\alpha}\right)-\gamma \log \left(1+\frac{\overline{\mathrm{n}}-n}{\gamma}\right)+(\overline{\mathrm{n}} & -n) \log \frac{\gamma^{\prime}}{\gamma} \\
& =O\left(\frac{R^{\mathrm{d}-1}}{\tilde{\ell}}+\frac{s^{2}}{\tilde{\ell}^{3} R^{\mathrm{d}-1}}\right)
\end{aligned}
\]
where we used a Taylor expansion and (8.3.7). \(\square\)

The next corollary allows to compare the Neumann partition function to the "Dirichlet" partition function reduced to good (and screenable) configurations.

Corollary 8.5. With the same assumptions and notation as in the previous proposition and Definition 7.14, there exists \(C>0\) depending only on \(\mathrm{d}, m,\|\mu\|_{L^{\infty}}\) such that the following holds. Let \(M \geq 1\) and
\[
\mathcal{B}_{n}=\left\{X_{n} \in \Omega^{n}, \sup _{x} \int_{\left\{(\partial \Omega)_{-2 \tilde{\ell}} \cap \square_{L}(x)\right.}\left|\nabla w_{\tilde{\mathrm{r}}}\right|^{2} \leq M \chi(\beta) L^{\mathrm{d}}\right\}
\]
where \(w\) is a minimizer for (7.2.9), resp. (7.2.10), relative to \(\Omega\), and \((\partial \Omega)_{-2 \tilde{\ell}}\) denotes \(Q_{R-\tilde{\ell}} \backslash Q_{R-2 \tilde{\ell}} \cap U\) if \(\Omega=Q_{R} \cap U\) and \(Q_{R+2 \tilde{\ell}} \backslash Q_{R+\tilde{\ell}} \cap U\) if \(\Omega=U \backslash Q_{R}\). If
\[
R>L>C M \max \left(\chi(\beta), \beta^{-\frac{1}{\mathrm{~d}-\mathrm{s}}} \mathbf{1}_{\mathrm{s} \leq 0}\right),
\]
and \(\operatorname{dist}\left(Q_{R}, \partial \Lambda \cap U\right) \geq L\), we have
\[
\begin{aligned}
& \frac{1}{n!} \int_{\mathcal{B}_{n}} \exp \left(-\beta \mathrm{G}_{U}^{\text {inn/out }}\left(X_{n}, \Omega\right)\right) d \mu^{\otimes n}\left(X_{n}\right) \\
\leq & C \frac{\overline{\mathrm{n}}^{\mathrm{n}}}{\overline{\mathrm{n}}!} \mathrm{K}_{\beta}(\Omega, \mu) \exp \left[\beta\left(C R^{\mathrm{d}-1} L \chi(\beta) M+|n-\overline{\mathrm{n}}|\right)+\frac{C M \chi(\beta) R^{\mathrm{d}-1}}{L}-\log \min (1, \beta)\right. \\
+ & \left.\overline{\mathrm{n}}-n+\alpha-\alpha^{\prime}+(\overline{\mathrm{n}}-n-\alpha) \log \frac{\alpha}{\alpha^{\prime}}-\left(\alpha+n-\overline{\mathrm{n}}+\frac{1}{2}\right) \log \left(1+\frac{n-\overline{\mathrm{n}}}{\alpha}\right)+\frac{1}{2} \log \frac{n}{\overline{\mathrm{n}}}\right],
\end{aligned}
\]
with \(\alpha, \alpha^{\prime}\) satisfying
\[
\left|\frac{\alpha^{\prime}}{\alpha}-1\right| \leq C \frac{\chi(\beta)}{L}, \quad \frac{1}{C} L R^{\mathrm{d}-1} \leq \alpha \leq C L R^{\mathrm{d}-1} .
\]

Proof. If \(X_{n}\) in \(\mathcal{B}_{n}\) then
\[
\bar{S}\left(X_{n}\right) \leq \frac{R^{\mathrm{d}-1}}{L^{\mathrm{d}-1}} M \chi(\beta) L^{\mathrm{d}}, \quad \bar{S}^{\prime}\left(X_{n}\right) \leq M \chi(\beta) L^{\mathrm{d}} .
\]
using the definition (7.2.11) or (7.2.12). We check that setting \(\ell=\tilde{\ell}=L\) and \(s=M \frac{R^{\mathrm{d}-1}}{L^{\mathrm{d}-1}} \chi(\beta) L^{\mathrm{d}}\) and \(z=M \chi(\beta) L^{\mathrm{d}}\) we have that if (8.3.19) holds, then up to making the constant larger in (8.3.19), in view of (5.2.27), (8.3.5) and (8.3.6) hold. Choosing then \(\eta=\frac{\min (1, \beta) L m}{4\|\mu\|_{L^{\infty}}}\), (7.2.14) is satisfied and the result follows by applying the result of Proposition 8.2. \(\square\)

The next goal is to select \(s, \ell, \tilde{\ell}\) to optimize the errors made in Proposition 8.2. This way we obtain the main result of this section, which implements the heuristic idea described in the first section of this chapter, and shows that one can run the bootstrap procedure and show that if one has good energy controls at some scale, one can deduce control at half scales.

In all the rest of the paper, we will denote the event that \(X_{N}\) has \(n\) points in \(\Omega\) by
\[
\mathcal{A}_{n}:=\left\{X_{N} \in U^{N}, \# I_{\Omega}=n\right\} .
\]
The next proposition allows to leverage on the screening for a given number of points \(n\) falling in \(\Omega\). The work in the main proof will then consist in conditioning on \(n\).

Proposition 8.6 (Bootstrap). Assume \(U\) is either \(\mathbb{R}^{\mathrm{d}}\) or a finite disjoint union of disjoint hyperrectangles all included in \(\Lambda\) with parallel sides belonging to \(\mathcal{Q}_{\rho}\) for some \(\rho \geq\) \(\max \left(1, \beta^{-\frac{1}{\mathrm{~d}-\mathrm{s}}} \mathbf{1}_{\mathrm{d} \leq 2}\right)\), or the complement of such a set. Let \(\mu\) be a density such that \(\mu \geq m>0\) in the set \(\Lambda\) and \(\mu(U)=N\) is an integer. Let \(C_{0}\) be the constant of (7.1.36).

There exists a constant \(C>0\) depending only on \(\mathrm{d}, m\) and \(\|\mu\|_{L^{\infty}}\) such that the following holds. Assume that \(Q_{R}\) is a hyperrectangle of sidelengths in \([R, 2 R]\) with sides parallel to those of \(U\), that \(\mu\left(Q_{R} \cap U\right)=\overline{\mathrm{n}}\) and \(Q_{R} \cap U \subset \Lambda\). Assume that there exists a cube \(\square_{L}\) of size \(L\) such that
\[
\left.\left\lvert\, \log \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\square_{L}}(\cdot, \mu, U)+C_{0} \# I_{\square_{L}}\right)\right)\right)\right.\right) \mid \leq \mathcal{C} \beta \chi(\beta) L^{\mathrm{d}}
\]
with \(\mathcal{C}>1\), and assume that \(\square_{L}\) contains \(Q_{R+2 \tilde{\ell}} \cap U\) with
\[
\begin{gathered}
L \geq R \geq \frac{1}{2} L, \\
R>C^{\prime} \max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)
\end{gathered}
\]
and
\[
\tilde{\ell}=C^{\prime \prime} \max \left(\left(\frac{R}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}} R, R^{1-\frac{2}{\mathrm{~d}+2}}\right)
\]
for some \(C^{\prime}, C^{\prime \prime}\) large enough, both depending only on \(\mathrm{d}, m,\|\mu\|_{L^{\infty}}\) and \(\mathcal{C}\). Assume in addition that
\[
\operatorname{dist}\left(Q_{R} \cap U, \partial \Lambda \cap U\right) \geq \tilde{\ell} .
\]
Then there exists a sequence \(\gamma_{n}\) satisfying
\[
\sum_{n=0}^{N} \gamma_{n} \leq \exp \left(-\mathcal{C} \beta \chi(\beta) R^{\mathrm{d}}\right)
\]
such that we have
\[
\begin{aligned}
\mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{Q_{R-2 \tilde{\ell}}}\left(X_{N}, \mu, U\right)\right) \mathbf{1}_{\mathcal{A}_{n}}\right)\right) & \\
& \leq \gamma_{n}+\frac{\mathrm{K}_{\beta / 2}\left(\mu, Q_{R}\right)}{\mathrm{K}_{\beta}\left(\mu, Q_{R}\right)} \exp \left(\beta\left(\frac{\mathcal{C}}{4} \chi(\beta) R^{\mathrm{d}}+|n-\overline{\mathrm{n}}|+\frac{C_{0}}{2} n\right)\right) .
\end{aligned}
\]

Once one has obtained local laws down to the minimal scale \(\rho_{\beta}\), Corollary 8.5 will allow to improve the error term and bound it by \(R^{\mathrm{d}-1}\).

