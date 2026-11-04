Proposition 9.8 (Variation of free energy - Neumann cube case). Assume \(\rho_{\beta} N^{-1 / \mathrm{d}} \leq\) \(\ell \leq C\). Let \(\mu_{0}, \mu_{1}\) be two Lipschitz densities bounded above and below by positive constants in \(Q_{\ell}\), a hyperrectangle of sidelengths in \([\ell, 2 \ell]\) with \(N \mu_{0}\left(Q_{\ell}\right)=N \mu_{1}\left(Q_{\ell}\right)=\overline{\mathrm{n}}\) an integer. Then
\[
\begin{aligned}
& \left|\log \mathrm{K}_{N, \beta}\left(Q_{\ell}, \mu_{1}\right)-\log \mathrm{K}_{N, \beta}\left(Q_{\ell}, \mu_{0}\right)\right| \\
& \quad \leq C \beta \chi(\beta) N \ell^{\mathrm{d}}\left(\ell^{2}\left(\left|\mu_{0}\right|_{C^{1}}+\left|\mu_{1}-\mu_{0}\right|_{C^{1}}\right)\left|\mu_{1}-\mu_{0}\right|_{C^{1}}+\ell\left|\mu_{1}-\mu_{0}\right|_{C^{1}}\right),
\end{aligned}
\]
where \(C\) depends only on d and a lower bound for \(\mu_{0}\) and \(\mu_{1}\).
Proof. Since we are working with the Neumann energy in a cube, we need to find a transport that preserves the cube and solves (9.2.3). For that we let \(\xi\) solve
\[
\begin{cases}-\Delta \xi=\mu_{1}-\mu_{0} & \text { in } Q_{\ell} \\ \frac{\partial \xi}{\partial \nu}=0 & \text { on } \partial Q_{\ell} .\end{cases}
\]
By elliptic regularity and scaling we have
\[
|\xi|_{C^{1}} \leq C \ell^{2}\left|\mu_{1}-\mu_{0}\right|_{C^{1}}, \quad|\xi|_{C^{2}} \leq C \ell\left|\mu_{1}-\mu_{0}\right|_{C^{1}} .
\]
Consider, for \(0 \leq s \leq 1\), the linear interpolant \(\mu_{s}=(1-s) \mu_{0}+s \mu_{1}\). Setting
\[
\psi_{s}:=\frac{\nabla \xi}{\mu_{s}},
\]
we have
\[
-\operatorname{div}\left(\psi_{s} \mu_{s}\right)=\mu_{1}-\mu_{0},
\]
i.e. (9.2.3) is satisfied, and
\[
\begin{aligned}
\left|\psi_{s}\right|_{C^{1}} \leq C\left(\left\|\frac{1}{\mu_{s}}\right\|_{L^{\infty}}^{2}\right. & \left.\left|\mu_{s}\right|_{C^{1}}|\xi|_{C^{1}}+\left\|\frac{1}{\mu_{s}}\right\|_{L^{\infty}}|\xi|_{C^{2}}\right) \\
& \leq C\left(\ell^{2}\left(\left|\mu_{0}\right|_{C^{1}}+\left|\mu_{1}-\mu_{0}\right|_{C^{1}}\right)\left|\mu_{1}-\mu_{0}\right|_{C^{1}}+\ell\left|\mu_{1}-\mu_{0}\right|_{C^{1}}\right),
\end{aligned}
\]
where \(C\) depends only on d and a lower bound for \(\mu_{0}\) and \(\mu_{1}\). The rest of the proof is identical to the previous one. \(\square\)

\subsection*{9.3. Free energy expansions for inhomogeneous density}

The results of Proposition 8.10 allowed to evaluate \(\log \mathrm{K}_{N, \beta}(\mu)\) by almost addivity, cutting the region into cells in which \(\mu\) is almost constant. Since the only available formula (8.4.18) is for uniform densities (provided by Theorem 8.3 where the function \(f_{\mathrm{d}}(\beta)\) was introduced), in each cell we need to compare \(\log \mathrm{K}_{N, \beta}\left(\mu, Q_{\ell}\right)\) with \(\log \mathrm{K}_{N, \beta}\left(f_{Q_{\ell}} \mu, Q_{\ell}\right)\) where \(f \mu\) is the average of \(\mu\). This can be done via Proposition 9.8. In order to have a good precision, we need the cells of the partition to be small, while in order to have small additivity errors in Proposition 8.10, we need them to be large. Optimizing the effect of these two types of error (additivity error and approximation error) over the size of the partitioning cells leads to choosing cells of size \(N^{\frac{1}{2 \mathrm{~d}}}\) in blown up scale, and we get after some direct but tedious computations (for which we refer to [Ser20a, Section 6]) the following result.

Proposition 9.9 (Free energy expansion for general density in a hyperrectangle). Assume \(\mathrm{s}=\mathrm{d}-2\). Let \(R\) be such that \(R N^{1 / \mathrm{d}}\) satisfies (8.4.8). Let \(Q\) be a hyperrectangle of sidelengths in \((R, 2 R)\). Let \(\mu\) be a Lipschitz density bounded above and below by positive constants in \(Q\), and assume \(N \int_{Q} \mu=\overline{\mathrm{n}}\) is an integer. Then,
\[
\begin{aligned}
\log \mathrm{K}_{N, \beta}(\mu, Q)=-\beta N \int_{Q} \mu^{1+\frac{\mathrm{s}}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta \mu^{\frac{\mathrm{s}}{\mathrm{~d}}}\right)-\frac{\beta}{2 \mathrm{~d}} N\left(\int_{Q} \mu \log \mu\right) & \mathbf{1}_{\mathrm{s}=0}+\left(\frac{\beta}{2 \mathrm{~d}} \overline{\mathrm{n}} \log N\right) \mathbf{1}_{\mathrm{s}=0} \\
& +O\left(\beta \chi(\beta) N R^{\mathrm{d}} \mathcal{R}(N, R, \mu)\right)
\end{aligned}
\]
where we let
\[
\mathcal{R}(N, R, \mu):=\max \left(x(1+|\log x|),\left(y^{\frac{1}{2}}+y\right)\left(1+|\log y|^{\frac{1}{\mathrm{~d}}}\right)\right)
\]
after setting
\[
x:=\frac{\rho_{\beta}}{R N^{\frac{1}{\mathrm{~d}}}}, \quad y:=\frac{\rho_{\beta}|\mu|_{C^{1}}}{N^{\frac{1}{\mathrm{~d}}}},
\]
and the \(O\) depends only on d and the upper and lower bounds for \(\mu\).
What is important here is that we get an explicit error rate, valid for broad temperature regimes. The quantity \(x\) is small by (8.4.8), the estimate is interesting when \(y\) is small too. If \(\beta\) is fixed then so is \(\rho_{\beta}\) and the error rate obtained is \(R^{\mathrm{d}} N^{1-\frac{1}{2 \mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} N\).

We deduce the following.
Corollary 9.10 (Relative expansion, local version). Let \(\mu_{0}\) and \(\mu_{1}\) be two nonnegative Lipschitz densities bounded above and below by positive constants in a set \(\Lambda\), and coinciding outside \(Q_{\ell}\), a hyperrectangle included in \(\Lambda\) of sidelengths in \((\ell, 2 \ell)\) with \(C \geq \ell \geq \rho_{\beta} N^{-1 / \mathrm{d}}\) that satisfies \(\operatorname{dist}\left(Q_{\ell}, \partial \Lambda\right) \geq \bar{d}_{0}\). Assume \(N \int_{Q_{\ell}} \mu_{0}=N \int_{Q_{\ell}} \mu_{1}=\overline{\mathrm{n}}\) is an integer. We have
\[
\begin{aligned}
\log \mathrm{K}_{N, \beta}\left(\mu_{1}, \mathbb{R}^{\mathrm{d}}\right)- & \log \mathrm{K}_{N, \beta}\left(\mu_{0}, \mathbb{R}^{\mathrm{d}}\right)=-\beta N \int_{Q_{\ell}} \mu^{1+\frac{\mathrm{s}}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta \mu_{1}^{\frac{\mathrm{s}}{\mathrm{~d}}}\right)-\frac{\beta}{2 \mathrm{~d}} N\left(\int_{Q_{\ell}} \mu_{1} \log \mu_{1}\right) \mathbf{1}_{\mathrm{s}=0} \\
+\beta N \int_{Q_{\ell}} \mu_{0}^{1+\frac{\mathrm{s}}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta \mu_{0}^{\frac{\mathrm{s}}{\mathrm{~d}}}\right)+ & \frac{\beta}{2 \mathrm{~d}} N\left(\int_{Q_{\ell}} \mu_{0} \log \mu_{0}\right) \mathbf{1}_{\mathrm{s}=0} \\
& +O\left(\beta \chi(\beta) N \ell^{\mathrm{d}}\left(\mathcal{R}\left(N, \ell, \mu_{0}\right)+\mathcal{R}\left(N, \ell, \mu_{1}\right)\right)\right)
\end{aligned}
\]
where \(\mathcal{R}\) is as in Proposition 9.9, and the \(O\) depends only on d and the upper and lower bounds for \(\mu_{1}\) and \(\mu_{0}\) in \(Q_{\ell}\).

Proof. We may apply (8.4.9) (in rescaled form) to both \(\mu_{0}\) and \(\mu_{1}\) and subtract the obtained relations to get that
\[
\begin{aligned}
\log \mathrm{K}_{N, \beta}\left(\mu_{1}, \mathbb{R}^{\mathrm{d}}\right)- & \log \mathrm{K}_{N, \beta}\left(\mu_{0}, \mathbb{R}^{\mathrm{d}}\right)=\log \mathrm{K}_{N, \beta}\left(\mu_{1}, Q_{\ell}\right)-\log \mathrm{K}_{N, \beta}\left(\mu_{0}, Q_{\ell}\right) \\
& \quad+O\left(N^{1-\frac{1}{\mathrm{~d}}} \beta \ell^{\mathrm{d}-1} \rho_{\beta} \chi(\beta)+N^{1-\frac{1}{\mathrm{~d}}} \beta^{1-\frac{1}{\mathrm{~d}}} \chi(\beta)^{1-\frac{1}{\mathrm{~d}}}\left(\log \frac{\ell N^{\frac{1}{\mathrm{~d}}}}{\rho_{\beta}}\right)^{\frac{1}{\mathrm{~d}}} \ell^{\mathrm{d}-1}\right) .
\end{aligned}
\]
Inserting the result of (9.3.1) applied to \(\mu_{0}\) and \(\mu_{1}\), we deduce
\[
\begin{gathered}
\log \mathrm{K}_{N, \beta}\left(\mu_{1}\right)-\log \mathrm{K}_{N, \beta}\left(\mu_{0}\right)=-\beta N \int_{Q} \mu_{1}^{1+\frac{\mathrm{s}}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta \mu_{1}^{\frac{\mathrm{s}}{\mathrm{~d}}}\right)-\frac{\beta}{2 \mathrm{~d}}\left(N \int_{Q} \mu_{1} \log \mu_{1}\right) \mathbf{1}_{\mathrm{s}=0} \\
+\beta N \int_{Q} \mu_{0}^{1+\frac{\mathrm{s}}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta \mu_{0}^{\frac{\mathrm{s}}{\mathrm{~d}}}\right)+\frac{\beta}{2 \mathrm{~d}} N\left(\int_{Q} \mu_{0} \log \mu_{0}\right) \mathbf{1}_{\mathrm{s}=0} \\
+O\left(\beta \chi(\beta) N \ell^{\mathrm{d}}\left(\mathcal{R}\left(N, \ell, \mu_{0}\right)+\mathcal{R}\left(N, \ell, \mu_{1}\right)+N^{-\frac{1}{\mathrm{~d}}} \ell^{-1} \rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}}\left(\log \frac{\ell N^{\frac{1}{\mathrm{~d}}}}{\rho_{\beta}}\right)^{\frac{1}{\mathrm{~d}}} \ell^{-1} N^{-\frac{1}{\mathrm{~d}}}\right)\right) .
\end{gathered}
\]
Checking that \(\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \leq \rho_{\beta}\) by (8.0.2) and (5.2.27), by definition of \(x\) we see that we may absorb the last error terms into \(\mathcal{R}\). \(\square\)

Remark 9.11. A crucial point here, that will be used in the proof of the CLT in Chapter 10 is that for \(\mathrm{s}=0\), the terms \(-\beta N \int_{Q} \mu_{1}^{1+\frac{\mathrm{s}}{\mathrm{d}}} f_{\mathrm{d}}\left(\beta \mu_{1}^{\frac{\mathrm{s}}{\mathrm{d}}}\right)\) and \(\beta N \int_{Q} \mu_{0}^{1+\frac{\mathrm{s}}{\mathrm{d}}} f_{\mathrm{d}}\left(\beta \mu_{0}^{\frac{\mathrm{s}}{\mathrm{d}}}\right)\) simply cancel out. This is a manifestation of the conformal invariance of the Coulomb operator in two dimensions. In contrast, for all other dimensions, a density-dependent effective temperature \(\beta \mu^{\mathrm{s} / \mathrm{d}}\) appears.

Returning to the splitting formula (5.1.9), we may now obtain a general expansion for the free energy or minimal energy. For this it suffices to partition the space into regions with quantized mass, use the almost additivity of the free energy of Proposition 8.10, the expansion just obtained, and control the contributions of the tails by the cruder bounds of (7.1.54).

The result is given in the Coulomb case, but let us emphasize that the same formula is proven for all Riesz cases \(\mathrm{s} \in[\mathrm{d}-2, \mathrm{~d})\), albeit with a less precise error term, see [LS17]. This provides the precise next order term (order \(N\) term) in the (free) energy expansion, with an explicit power error rate. In the one-dimensional logarithmic case, free energy expansions formulae are known, even up to arbitrary order, for quadratic potential \(V\) thanks to Selberg's formula, or for regular enough \(V\) 's, see in particular [BG13,BG24,Shc13]. Other than this one-dimensional setting, prior results are restricted to the \(\beta=2\) two-dimensional Coulomb case: the most recent results obtain expansions to all order in radial situations including the possibility of a multi-connected droplet [BKS23, ACC23a]. Wiegmann and Zabrodin [ZW06] made a prediction for the order 1 term in the free energy expansion in the general \(\beta\) two-dimensional case, another derivation via formal free field (or path integral) computations can be found in [Kle16]. A more precise prediction is also made in [Sha11, CFTW15] for \(\beta\) equal to 2 and nearing 2, the next order term being of order \(\sqrt{N}\), and predicted to be independent of \(\mu_{V}\). Recently, this has been proved in the \(\beta=2\) case for some specific
non radially symmetric potential [BSY24], see also [Kle14,KMMW17] in the Riemannian setup. Finally [TF99,JGP94] provide finite effect corrections to the free energy. Assembling all the above predictions, the prediction for formula (1.3.5) in the two-dimensional Coulomb case is
\[
\log Z_{N, \beta}=A_{\beta} N^{2}+\frac{1}{4} N \log N+B_{\beta} N+C_{\beta} \sqrt{N}+D_{\beta} \log N+E_{\beta}+o(1)
\]
with
\[
\begin{aligned}
A_{\beta} & =-\beta N^{2} \mathcal{E}\left(\mu_{V}\right) \\
B_{\beta} & =\beta f_{\mathrm{d}}(\beta)+\left(1-\frac{\beta}{4} \mathbf{1}_{\mathrm{s}=0}\right) \int_{\Sigma} \mu_{V} \log \mu_{V} \\
C_{\beta} & =k \frac{4}{3 \sqrt{\pi}} \log \frac{\beta}{2} \\
D_{\beta} & =\frac{1}{2}-\frac{\chi}{12} \\
E_{\beta} & =-\frac{1}{2} \log \left(\frac{\operatorname{det}_{\zeta}\left(-\Delta_{\mathbb{R}^{2}} \backslash \Sigma\right)}{\operatorname{det}_{\zeta}\left(-\Delta_{\mathbb{R}^{2}}\right)}\right)+c(\beta)+d(\beta) \int_{\partial \Sigma} \frac{\partial \log \Delta V}{\partial \nu} \\
& +\frac{\left(\frac{\beta}{4}-1\right)^{2}}{\beta}\left(\frac{1}{4 \pi} \int_{\mathbb{R}^{2}}\left|\nabla(\log \Delta V)^{\Sigma}\right|^{2}\right)
\end{aligned}
\]
where \(k\) is the number of connected components of \(\Sigma, \chi\) is the Euler characteristic of \(\Sigma, B_{\beta}\) involves an entropy term called in this context Mabuchi functional, \(E_{\beta}\) from [ZW06] is based on the zeta regularized determinant of the Laplacian and involves a Liouville functional from conformal field theory, where \(f^{\Sigma}\) denotes the harmonic extension of \(f\) outside \(\Sigma\), and \(c\) and \(d\) are unknown functions.

We are here confirming the next-to-leading order, or order \(N\), term \(B_{\beta}\) (Note that we are expressing it via the thermal equilibrium measure but we could as well express it via the usual equilibrium measure, as was done in [LS17]. The reader interested in this can refer to that paper or use the definition (2.0.3) and the results of Theorem 2.2.

In the general Riesz case, other than [LS17] there are few results as well, except results in [BHS12] on Riesz-energy minimizers on the torus. In contrast to all the results in the literature, we emphasize that the errors in the formulas below are independent of \(\beta\) as long as \(\theta>\theta_{0}\) where \(\theta\) is as in (3.2.4), which allows to reach very high temperature regimes. The formula for the general Riesz case proven in [LS17] takes the same form, but is expressed in terms of \(\mu_{V}\) and a quantitative error rate is not provided.

Theorem 9.1 (Free energy / minimal energy expansion). Assume \(\mathrm{s}=\mathrm{d}-2\) with \(\mathrm{d} \geq 2\). Assume (A1)-(A5), \(\theta \geq \theta_{0}>0\), and that the equilibrium measure \(\mu_{V}\) is Lipschitz on its support (if \(\beta=\infty\) ), resp. that the thermal equilibrium measure is Lipschitz. We have
\[
\begin{aligned}
\min \mathcal{H}_{N}\left(X_{N}\right)=N^{2} \mathcal{E}\left(\mu_{V}\right)-\frac{1}{2 \mathrm{~d}}(N \log N) \mathbf{1}_{\mathrm{s}=} & +\frac{N}{2 \mathrm{~d}}\left(\int \mu_{V} \log \mu_{V}\right) \mathbf{1}_{\mathrm{s}=0} \\
& +N^{1+\frac{\mathrm{s}}{\mathrm{~d}}} f_{\mathrm{d}}(\infty) \int_{\mathbb{R}^{\mathrm{d}}} \mu_{V}^{1+\frac{\mathrm{s}}{\mathrm{~d}}}+O\left(N^{1+\frac{\mathrm{s}}{\mathrm{~d}}-\gamma}\right)
\end{aligned}
\]
and
\[
\begin{aligned}
\log Z_{N, \beta}=-\beta N^{2-\frac{\mathrm{s}}{\mathrm{~d}}} \mathcal{E}_{\theta}\left(\mu_{\theta}\right)+\frac{\beta}{2 \mathrm{~d}}(N \log N) \mathbf{1}_{\mathrm{s}=0} & -N \frac{\beta}{2 \mathrm{~d}}\left(\int_{\mathbb{R}^{\mathrm{d}}} \mu_{\theta} \log \mu_{\theta}\right) \mathbf{1}_{\mathrm{s}=0} \\
& -N \beta \int_{\mathbb{R}^{\mathrm{d}}} \mu_{\theta}^{1+\frac{\mathrm{s}}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta \mu_{\theta}^{\frac{\mathrm{s}}{\tilde{d}}}\right)+O\left(\beta \chi(\beta) N^{1-\gamma}\right)
\end{aligned}
\]
where \(\gamma>0\) depends only on d , and the \(O\) depends on d , upper and lower bounds for \(\mu_{V}\) in \(\Sigma\) and \(\left|\mu_{V}\right|_{C^{1}(\Sigma)}\), respectively \(\theta_{0}\), an upper bound for \(\mu_{\theta}\), and a lower bound for \(\mu_{\theta}\) and control for the Lipschitz norm of in \(\left\{x \in \Sigma, \operatorname{dist}(x, \partial \Sigma) \geq \max \left(\theta^{\varepsilon-\frac{1}{2}}, \bar{d}_{0}\right)\right\}\) (provided for instance by (2.5.33)) and in dimension 2 a bound like (2.5.29).

We also recall that it will be proven in Corollary 12.7, that
\[
f_{\mathrm{d}}(\infty)=\min \mathbb{W}(\cdot, 1)
\]
while a variational formula will be given for \(f_{\mathrm{d}}(\beta)\) in Corollary 13.9
\[
\beta f_{\mathrm{d}}(\beta)=\min \mathcal{I}_{\beta}^{1} .
\]

Proof. We give the proof for the case with temperature, the case of minimizers is similar, working with \(\mu_{V}\) instead of \(\mu_{\theta}\). First, as verified after (5.2.29), the thermal equilibrium measure \(\mu_{\theta}\) satisfies (5.2.28) and (5.2.29) for \(\Lambda=\Sigma\), the support of the equilibrium measure \(\mu_{V}\) and \(\mu_{\theta}\left(\Sigma^{c}\right) \leq C \beta^{-1 / 2} N^{-1 / \mathrm{d}}\) by Theorem 2.2. Let us define
\[
\hat{\Sigma}=\left\{x \in \Sigma, \operatorname{dist}(x, \partial \Sigma) \geq \bar{d}_{0}\right\} .
\]
One may check that \(\theta^{\varepsilon-\frac{1}{2}}\) can be made smaller than \(\bar{d}_{0}\) thus by (2.5.33) we have uniform bounds for \(\left|\mu_{\theta}\right|_{C^{1}(\hat{\Sigma})}\) and we also have that the local laws hold in \(\hat{\Sigma}\). Using Lemma 5.13, we then partition most of \(\hat{\Sigma}\) into hyperrectangles \(Q_{i}\) of sidelengths of order \(\rho_{\beta} N^{-1 / \mathrm{d}} \leq r \leq \bar{d}_{0}\), such that \(N \int_{Q_{i}} \mu_{\theta}=\overline{\mathrm{n}}_{i}\) is an integer. We keep only the hyperrectangles that are inside \(\hat{\Sigma}\). This way the local laws are satisfied in \(U:=\cup_{i} Q_{i}\) and (8.4.9) applies. Moreover
\[
\mu_{\theta}\left(\mathbb{R}^{\mathrm{d}} \backslash U\right) \leq C\left(r+\beta^{-1 / 2} N^{-1 / \mathrm{d}}\right) .
\]

We apply (8.4.9) to \(\mu_{\theta}\) and combine it with the result of Proposition 9.9 in each \(Q_{i}\) to obtain
\[
\begin{aligned}
& \log \mathrm{K}_{N, \beta}\left(\mu_{\theta}\right)=-\beta N \int_{U} \mu_{\theta}^{1+\frac{\mathrm{s}}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta \mu_{\theta}^{\frac{\mathrm{s}}{\mathrm{~d}}}\right)-\frac{\beta}{2 \mathrm{~d}} N\left(\int_{U} \mu_{\theta} \log \mu_{\theta}\right) \mathbf{1}_{\mathrm{s}=0} \\
& \quad-\frac{\beta}{2 \mathrm{~d}} N \mu_{\theta}(U)(\log N) \mathbf{1}_{\mathrm{s}=0}+\log \mathrm{K}_{N, \beta}\left(\mu_{\theta}, \mathbb{R}^{\mathrm{d}} \backslash U\right)+O\left(\beta \chi(\beta) N|U| \mathcal{R}\left(N, r, \mu_{\theta}\right)\right)
\end{aligned}
\]
where we can absorb the errors in (8.4.9) into the \(\mathcal{R}\). To bound \(\log \mathrm{K}_{N, \beta}\left(\mathbb{R}^{\mathrm{d}} \backslash U, \mu_{\theta}\right)\) we use (7.1.54) and obtain (after rescaling)
\[
\begin{aligned}
\left\lvert\, \log \mathrm{K}_{N, \beta}\left(\mu_{\theta}, \mathbb{R}^{\mathrm{d}} \backslash U\right)+\frac{\beta}{4} N \mu_{\theta}\left(U^{c}\right)( \right. & \log N) \mathbf{1}_{\mathrm{d}=2} \mid \\
& \leq C \beta \chi(\beta) N \mu_{\theta}\left(\mathbb{R}^{\mathrm{d}} \backslash U\right) \leq C \beta \chi(\beta)\left(r+\beta^{-1 / 2} N^{-1 / \mathrm{d}}\right) .
\end{aligned}
\]

It remains to bound
\[
-\beta N \int_{U^{c}} \mu_{\theta}^{1+\frac{\mathrm{s}}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta \mu_{\theta}^{\frac{\mathrm{s}}{\mathrm{~d}}}\right)-\frac{\beta}{4} N\left(\int_{U^{c}} \mu_{\theta} \log \mu_{\theta}\right) \mathbf{1}_{\mathrm{d}=2},
\]
for this we may use the bound for \(f_{\mathrm{d}}\) given in (8.4.15) and (9.3.8).
In dimension \(\mathrm{d}=2\) we bound \(\int_{U^{c}} \mu_{\theta} \log \mu_{\theta}\) by a bound provided for instance by (2.5.29). We conclude that
\[
\begin{aligned}
& -\beta N \int_{\cup_{i} Q_{i}} \mu_{\theta}^{1+\frac{\mathrm{s}}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta \mu_{\theta}^{\frac{\mathrm{s}}{\mathrm{~d}}}\right)-\frac{\beta}{4} N\left(\int_{\cup_{i} Q_{i}} \mu_{\theta} \log \mu_{\theta}\right) \mathbf{1}_{\mathrm{d}=2} \\
& =-\beta N \int_{\mathbb{R}^{\mathrm{d}}} \mu_{\theta}^{1+\frac{\mathrm{s}}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta \mu_{\theta}^{\frac{\mathrm{s}}{\mathrm{~d}}}\right)-\frac{\beta}{4} N\left(\int_{\mathbb{R}^{\mathrm{d}}} \mu_{\theta} \log \mu_{\theta}\right) \mathbf{1}_{\mathrm{d}=2}+O\left(N \beta \chi(\beta)\left(r+\beta^{-1 / 2} N^{-1 / \mathrm{d}}\right)\right) .
\end{aligned}
\]
Inserting this into (9.3.9), there remains to optimize over \(r\) to obtain the result. \(\square\)

\section*{CHAPTER 10}

\section*{Analysis of fluctuations}

In this chapter, we return to our initial purpose in the previous one which is to analyze the fluctuations via the Laplace transform as in (9.0.2). In the general Coulomb case, this will lead us to improved controls of fluctuations, compared to Corollary 5.21, which are sharp in two dimensions. In the one and two-dimensional (Coulomb) case, by comparing two ways of estimating the ratio of partition functions in (9.0.2), one via almost additivity and approximation, and one by transport, we are able to deduce a better error on the expansion, which allows to precisely evaluate the terms in (9.0.2). This leads to a full central limit theorem for fluctuations in that case, where we show that the fluctuations of smooth test functions converge to a specific Gaussian, and the electric field converges to the Gaussian free field.

Prior to this such results were known in the extensively-studied one dimensional logarithmic case \(\mathrm{d}=1, \mathrm{~s}=0\), under various regularity assumptions on \(V\), for test functions that live at the macroscale [Joh98, BG13, BG24, Shc13, BLS18, LLW19] and at mesoscales [BL18, BMP22, Pei24a], see also [Bou23b] for the \(\mathrm{d}=1\) Riesz case on the circle. In dimension \(\mathrm{d}=2\), it was first proven in [RV07] in the determinantal case where \(\beta=2\), with \(V\) quadratic, and in [AHM11, AHM15] still for \(\beta=2\) but for \(V\) analytic. This was extended to all \(\beta\) and all mesoscales \(\ell \geq N^{-\alpha}, \alpha<\frac{1}{2}\) in [LS18] (which includes the boundary case) and in [BBNY19].

We will describe the result from [Ser20a] valid for all \(\beta\) provided \(\theta \gg 1\) i.e. \(\beta \gg N^{-1+\frac{\mathrm{s}}{\mathrm{d}}}\), and valid down to the microscale, more precisely to the minimal scale, i.e. for \(\ell \gg \rho_{\beta}\). Such very large (and also very small) temperature regimes were not treated before. An exception is the one-dimensional \(\beta\)-ensemble case in the borderline regime \(\beta=c N^{-1}\) for which the limit point process is Poissonian [AD14, NT18, NT20, HL21, Lam21].

The result we will present for the one-dimensional Coulomb case \(\mathrm{d}=1, \mathrm{~s}=-1\) is new.

\subsection*{10.1. Improved control of fluctuations}

To deduce the convergence of the Laplace transform of (9.0.1) from (9.0.2), the correct scaling is to choose a \(t\) which depends on \(N\) and tends to 0 as \(t \rightarrow 0\) (for instance \(t=1 / N\) if \(\mathrm{s}=0\) ), thus it will be important to think in terms of linearization as \(t \rightarrow 0\).

To understand the ratio of partition functions \(Z_{N, \beta}\left(V_{t}\right) / Z_{N, \beta}(V)\) in (9.0.2), we proceed by using the splitting, either with respect to the thermal equilibrium measure as in (5.1.14) (this is what is done in [Ser20a]), or with respect to the usual equilibrium measure as in (5.1.11) (this is what was originally done in [LS18]). The former has the advantage of working for a broad temperature regime, including for small \(\beta\) and of giving the simple expressions of Proposition 9.2, without volume change terms. The disadvantage compared to the latter is that the transformation of the thermal equilibrium measure under perturbation of \(V\) is less simple than that of the regular equilibrium measure, a problem which will be
solved by making an approximation, and that it requires more regularity of \(V\) as well as appealing to the estimates for \(\left|\mu_{\theta}\right|_{C^{\sigma}}\) provided by Theorem 2.2. The approach with the regular equilibrium measure has the disadvantage of the volume change terms in Proposition 9.5, but the advantage that the equilibrium measure change is completely explicit in the bulk and that there are no approximation errors related to it.

Here the Coulomb and Riesz cases differ a lot: indeed in the Coulomb case the perturbed equilibrium measure \(\mu_{V}\) is easy to compute when \(\xi\) is supported in \(\Sigma\) (the support of \(\mu_{V}\) ) : it is \(\mu_{V_{t}}=\mu_{V}+\frac{t}{\mathrm{c}_{\mathrm{d}}} \Delta \xi\) (see (2.1.16)). In the Riesz case, the perturbed equilibrium measure depends on the perturbation \(\xi\) in a nonlocal way, and thus the construction of an appropriate transport is much more delicate, this is done in [PS].

The Coulomb case where \(\xi\) is not supported in \(\Sigma\) i.e. has a support intersecting \(\partial \Sigma\) is also much more delicate: one needs to understand how \(\partial \Sigma\) is displaced under the perturbation. This is described precisely (in all dimensions) in [SS18]. The PDE approach used there replaces Sakai's theory used in [AHM11], which is restricted to the two-dimensional analytic setting. Doing so allowed us to treat the case where the support of \(\xi\) may overlap \(\partial \Sigma\) (the first instance was in [AHM11] in the case of \(V\) analytic and \(\beta=2\) ), we refer to [LS18]. To treat that case, the use of the regular equilibrium measure is much more convenient.

We note the very interesting physics results of [CSA21] that show that the edge behavior of the Coulomb gas is different from the bulk one: they predict "freezing at the edge" and observe much stronger oscillation of the density near the edge, as if the effective temperature was larger there than in the bulk. Related are predictions of slow decay of correlations at the boundary made in [FJ96] and justified in the determinantal case \(\beta=2\) with Szegö kernel formulae in [AC22, ACC22, ACC23b].

We start here by presenting the proof with the thermal equilibrium measure, and explain how to use the approach via the regular equilibrium measure in Section 10.2.3.
10.1.1. Assumptions. We assume \(\mathrm{s}=\mathrm{d}-2\), and continue to assume (A1)-(A5), \(\theta>\theta_{0}\). We assume in addition that \(V \in C^{5}\) or even \(C^{8}\) (here we are not trying to minimize the regularity assumption) and (2.5.21) holds, so that the results of Theorem 2.2 hold.

The result will be valid down to the (temperature dependent) microscale, i.e. for test functions supported in a cube of size \(\ell\) which may depend on \(N\), such that
\[
\rho_{\beta} N^{-\frac{1}{\mathrm{~d}}} \ll \ell \leq C \quad \text { as } N \rightarrow \infty
\]
where \(\rho_{\beta}\) is as in (8.0.2). In view of (3.2.4) and since \(\rho_{\beta} \geq C \beta^{-1 / 2}\) by (8.0.2), this implies in particular that \(C \geq \ell \gg \theta^{-1 / 2}\) hence \(\theta \gg 1\).

They will also be valid away from a boundary layer (we recall we treat here only the interior case and refer to [LS18] otherwise), i.e. where the local laws of Chapter 8 hold:
\[
\hat{\Sigma}:=\left\{x \in \Sigma, \operatorname{dist}(x, \partial \Sigma) \geq \bar{d}_{0}\right\}
\]
with \(\Sigma\) the support of \(\mu_{V}\) and \(\bar{d}_{0}\) is as in (9.2.2).
We recall that from (2.5.33) we have uniform bounds on \(\mu_{\theta}\) in \(C^{k}\) in \(\hat{\Sigma}\), provided \(V \in C^{k+4}\), and \(\mu_{\theta}\) is bounded below in \(\hat{\Sigma}\) by a constant \(m>0\) depending only on \(\mu_{V}\) and \(\theta_{0}>0\).
10.1.2. Preliminary results. As explained above, we assume that \(\xi\) is supported in \(\hat{\Sigma}\).

We do not have an exact formula for the perturbed thermal equilibrium measure \(\mu_{\theta}^{V_{t}}\) with perturbed potential \(V_{t}\), however [AS22] provides an expansion up to arbitrary inverse powers of \(\theta\) (the large effective temperature of (3.2.4)) already stated in (2.5.32). It will suffice for
our purposes to retain only the leading order term in \(1 / \theta\), however a more precise description, requiring more regularity of \(\xi\) can be obtained by using next order terms, we refer to [Ser20a] for that treatment.

Our first step is thus to replace \(\mu_{\theta}^{V_{t}}\) by the approximation
\[
\nu_{\theta}^{t}:=\mu_{\theta}+\frac{t}{\mathrm{c}_{\mathrm{d}}} \Delta \xi .
\]
Observe that if \(\xi\) is supported in \(\hat{\Sigma}\) where \(\mu_{\theta} \geq m>0, \nu_{\theta}^{t}\) is also a probability density, as long as \(|t||\xi|_{C^{2}}\) is smaller than a constant depending only on d and \(m\).

Instead of splitting the energy with respect to \(\mu_{\theta}^{V_{t}}\) we can provide a splitting with respect to \(\nu_{\theta}^{t}\). The proof of the following lemma is presented below in Section 10.2.4.

Lemma 10.1. If \(t|\xi|_{C^{2}}\) is small enough (depending on \(m>0\) above), we have
\[
\begin{aligned}
& \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(e^{-t \beta N^{1-\frac{\mathrm{s}}{\mathrm{~d}}} \sum_{i=1}^{N} \xi\left(x_{i}\right)}\right) \\
& \quad=e^{-\beta N^{2-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\mathcal{E}_{\theta}\left(\nu_{\theta}^{t}\right)-\mathcal{E}_{\theta}\left(\mu_{\theta}\right)\right)} \frac{\mathrm{K}_{N, \beta}\left(\nu_{\theta}^{t}\right)}{\mathrm{K}_{N, \beta}\left(\mu_{\theta}\right)} \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\nu_{\theta}^{t}\right)}\left(\exp \left(-\theta \operatorname{Fluct}_{\nu_{\theta}^{t}}\left(\varepsilon_{t}\right)\right)\right)
\end{aligned}
\]
where
\[
\varepsilon_{t}:=\mathrm{g} * \nu_{\theta}^{t}+V+t \xi+\frac{1}{\theta} \log \nu_{\theta}^{t}-c_{\theta}
\]
with \(c_{\theta}\) as in (5.1.8), we have that \(\varepsilon_{t}\) is supported in the support of \(\xi\) and if \(V \in C^{4}\),
\[
\left\|\varepsilon_{t}\right\|_{L^{\infty}} \leq C \frac{t}{\theta}|\xi|_{C^{2}},
\]
and if in addition \(V \in C^{5}\),
\[
\left|\varepsilon_{t}\right|_{C^{1}} \leq C \frac{t}{\theta}\left(|\xi|_{C^{2}}+|\xi|_{C^{3}}\right),
\]
where \(C>0\) depends only on \(\mathrm{d}, \mathrm{s}, m\) and the norms of \(V\).
Examining (10.1.4), three things thus need to be done:
\begin{itemize}
\item[1)] evaluate the limit as \(t \rightarrow 0\) of \(\exp \left(-\beta N^{2-\frac{\mathrm{s}}{\mathrm{d}}}\left(\mathcal{E}_{\theta}\left(\nu_{\theta}^{t}\right)-\mathcal{E}_{\theta}\left(\mu_{\theta}\right)\right)\right)\), this is done in Lemma 10.2
\item[2)] control \(\frac{\mathrm{K}_{N, \beta}\left(\nu_{\theta}^{t}\right)}{\mathrm{K}_{N, \beta}\left(\mu_{\theta}\right)}\) by Proposition 9.7
\item[3)] show that the last expectation, really the approximation error, is close to 1 by a priori rough estimates on fluctuations from Chapter 4.
\end{itemize}

For the first item we will prove in Section 10.2.4 the following, by explicit computations.
Lemma 10.2. We have
\[
\mathcal{E}_{\theta}\left(\nu_{\theta}^{t}\right)-\mathcal{E}_{\theta}\left(\mu_{\theta}\right)-t \int_{\mathbb{R}^{\mathrm{d}}} \xi d \mu_{\theta}=-\frac{t^{2}}{2 \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}|\nabla \xi|^{2}+\frac{t^{2}}{2 \theta \mathrm{c}_{\mathrm{d}}^{2}} \int_{\mathbb{R}^{\mathrm{d}}} \frac{|\Delta \xi|^{2}}{\mu_{\theta}}+O\left(\frac{t^{3}}{\theta} \int_{\mathbb{R}^{\mathrm{d}}} \frac{|\Delta \xi|^{3}}{\mu_{\theta}^{2}}\right)
\]
and
\[
\left|\mathcal{E}_{\theta}\left(\nu_{\theta}^{t}\right)-\mathcal{E}_{\theta}\left(\mu_{\theta}\right)-t \int_{\mathbb{R}^{d}} \xi d \mu_{\theta}\right| \leq C t^{2}|\operatorname{supp} \nabla \xi|\left(|\xi|_{C^{1}}^{2}+\frac{|\xi|_{C^{2}}^{2}}{\theta}\right),
\]
where \(O\) and \(C\) are universal.

For the second item we observe that by (10.1.3) and Proposition 9.7 we have
\[
\left|\log \frac{\mathrm{K}_{N, \beta}\left(\nu_{\theta}^{t}\right)}{\mathrm{K}_{N, \beta}\left(\mu_{\theta}\right)}\right| \leq C \beta \chi(\beta) N \ell^{\mathrm{d}}\left(\left(\left|\mu_{\theta}\right|_{C^{1}\left(Q_{\ell}\right)}+|t||\xi|_{C^{3}}\right)|t||\xi|_{C^{1}}+|t||\xi|_{C^{2}}\right) .
\]

For the third item we have the following, whose proof relies on the local laws and its consequence (8.4.6), see proof in Section 10.2.4.

Lemma 10.3. If \(t|\xi|_{C^{2}}\) is small enough (depending on \(m>0\) above), we have
\[
\left|\log \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\nu_{\theta}^{t}\right)}\left(\exp \left(-\theta \operatorname{Fluct}_{\nu_{\theta}^{t}}\left(\varepsilon_{t}\right)\right)\right)\right| \leq C \sqrt{\chi(\beta)} \beta N^{1+\frac{1}{\mathrm{~d}}} \ell^{\mathrm{d}}\left|\varepsilon_{t}\right|_{C^{1}}+C \theta N \ell^{\mathrm{d}}\left|\varepsilon_{t}\right|_{C^{1}}^{2}
\]
and
\[
\left|\log \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\nu_{\theta}^{t}\right)}\left(\exp \left(-\theta \operatorname{Fluct}_{\nu_{\theta}^{t}}\left(\varepsilon_{t}\right)\right)\right)\right| \leq C\left\|\varepsilon_{t}\right\|_{L^{\infty}} \theta N \ell^{\mathrm{d}}+C\left\|\varepsilon_{t}\right\|_{L^{\infty}}^{2} \theta N \ell^{\mathrm{d}-2} .
\]
10.1.3. Main result on fluctuations control. Inserting the result of (10.1.6), (10.1.9), (10.1.10) and (10.1.12) into (10.1.4), we have proven the following result from [Ser20a].

Theorem 10.1 (Control of fluctuations, general Coulomb case). Let \(\mathrm{s}=\mathrm{d}-2\). Assume \(V \in C^{5}\), (A1)-(A5), (2.5.21) hold, \(\theta>\theta_{0}>0\), and \(\xi \in C^{3}\). Assume that a hyperrectangle \(Q_{\ell} \subset \hat{\Sigma}\), with \(\ell\) satisfying (10.1.1), contains a \(2 N^{-1 / \mathrm{d}}\)-neighborhood of \(\operatorname{supp} \xi\) (if it does not hold that \(\ell \ll 1\), assume only \(Q_{\ell} \subset \Sigma\) ). Then, letting \(\operatorname{Fluct}_{\mu_{\theta}}(\xi)=\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\), for any \(t \in \mathbb{R}\) such that \(|t||\xi|_{C^{2}}\) is smaller than a positive constant depending only on d and \(m\), we have
\[
\begin{aligned}
& \left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(e^{\left.\beta t N^{1-\frac{\mathrm{s}}{\mathrm{~d}} \operatorname{Fluct}_{\mu_{\theta}}(\xi)}\right)}\right)\right| \\
\leq & C|t| N \ell^{\mathrm{d}}\left(|\xi|_{C^{2}}+\beta \chi(\beta)\left(|\xi|_{C^{1}}+|\xi|_{C^{2}}\right)\right)+C t^{2} N \ell^{\mathrm{d}}\left(\beta N^{\frac{2}{\mathrm{~d}}}|\xi|_{C^{1}}^{2}+\beta \chi(\beta)|\xi|_{C^{3}}|\xi|_{C^{1}}\right),
\end{aligned}
\]
where the constants depend only on the constants in the assumptions and upper and lower bounds for \(\mu_{\theta}\) in \(Q_{\ell}\), but not on \(N, \beta, \xi\) or \(t\).

Proof. We insert all the announced elements into (10.1.4) to find
\[
\begin{aligned}
&10.1 .14) \left\lvert\, \log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\left.\exp \left(-\beta t N^{1-\frac{\mathrm{s}}{\mathrm{~d}}} \operatorname{Fluct}_{\mu_{\theta}}(\xi)\right) \right\rvert\,\right.\right. \\
& \leq C \beta N^{2-\frac{\mathrm{s}}{\mathrm{~d}}}\left(t^{2} \ell^{\mathrm{d}}\left(|\xi|_{C^{1}}^{2}+\frac{|\xi|_{C^{2}}^{2}}{\theta}\right)\right)+C \beta \chi(\beta) N \ell^{\mathrm{d}}\left(\left(\left|\mu_{\theta}\right|_{C^{1}\left(Q_{\ell}\right)}+|t||\xi|_{C^{3}}\right)|t||\xi|_{C^{1}}+|t||\xi|_{C^{2}}\right) \\
&+C|t||\xi|_{C^{2}} N \ell^{\mathrm{d}}+C t^{2}|\xi|_{C^{2}}^{2} \frac{N \ell^{\mathrm{d}-2}}{\theta} .
\end{aligned}
\]
Using that \(|t||\xi|_{C^{2}}\) is smaller than a constant and \(\ell \leq C\) to absorb some terms, inserting \(\mathrm{s}=\mathrm{d}-2\), using (3.2.4), \(\mathrm{s}=\mathrm{d}-2\) and (10.1.1) to find \(\theta \ell^{2} \geq \chi(\beta) \max (1, \beta) \geq 1\), we obtain
\[
\begin{aligned}
& \left\lvert\, \log \mathbb{E}\left(\left.\exp \left(-\beta|t| N^{1-\frac{\mathrm{s}}{\mathrm{~d}}} \operatorname{Fluct}_{\mu_{\theta}}(\xi)\right) \right\rvert\,\right.\right. \\
\leq & C t^{2} \beta N^{2-\frac{\mathrm{s}}{\mathrm{~d}} \ell^{\mathrm{d}}}|\xi|_{C^{1}}^{2}+C|t| N \ell^{\mathrm{d}}|\xi|_{C^{2}}+C \beta \chi(\beta) N \ell^{\mathrm{d}}\left(\left(1+|t||\xi|_{C^{3}}\right)|t||\xi|_{C^{1}}+|t||\xi|_{C^{2}}\right)
\end{aligned}
\]
hence the result. \(\square\)

We may then optimize over \(t\) and as an illustration, we give the following corollary in the macroscopic case \(\ell=1\), obtained with \(t=-\min \left(N^{-1}, N^{-\frac{1}{2}-\frac{1}{\mathrm{~d}}}\right)\). This allows to treat the case where \(\xi(x)=\xi_{0}\left(x \ell^{-1}\right)\) for some fixed \(\xi_{0}\).

Corollary 10.4 (Macroscopic scale). Under the same assumptions, if \(\mathrm{d} \geq 2\), we have
\[
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(e^{\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left|\operatorname{Fluct}_{\mu_{\theta}}(\xi)\right|}\right)\right| \leq C\left(|\xi|_{C^{2}}+|\xi|_{C^{1}}+N^{\frac{2}{\mathrm{~d}}-1}|\xi|_{C^{1}}^{2}+N^{-1}|\xi|_{C^{1}}|\xi|_{C^{3}}\right),
\]
while if \(\mathrm{d}=1\), we have
\[
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(e^{\beta N^{\frac{1}{2}}\left|\operatorname{Fluct}_{\mu_{\theta}}(\xi)\right|}\right)\right| \leq C\left(N^{-\frac{1}{2}}\left(|\xi|_{C^{2}}+|\xi|_{C^{1}}\right)+|\xi|_{C^{1}}^{2}+N^{-2}|\xi|_{C^{1}}|\xi|_{C^{3}}\right),
\]
where the constant depends on \(\mathrm{d}, \mu_{\theta}\) and \(\beta\), but not on \(N\) or \(\xi\).
In the meso/microscales, we apply instead to \(\left.t=-\ell^{2} \min \left(\left(N \ell^{\mathbf{d}}\right)^{-1},\left(N \ell^{\mathbf{d}}\right)^{-\frac{1}{2}-\frac{1}{\mathbf{d}}}\right)\right)\) and obtain

Corollary 10.5 (Mesoscopic and microscopic scale). Let \(\mathrm{s}=\mathrm{d}-2\). Assume \(V \in C^{5}\), (A1)- (A5), (2.5.21) hold, \(\theta>\theta_{0}>0\). Assume that \(\xi \in C^{3}\) is supported in a ball of radius \(\ell\) included in \(\hat{\Sigma}\) and \(|\xi|_{C^{k}} \leq M \ell^{-k}\) for all \(k \leq 3\). If \(\mathrm{d} \geq 2\) we have
\[
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(e^{\beta\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{-\mathrm{s}}\left|\operatorname{Fluct}_{\mu_{\theta}}(\xi)\right|}\right)\right| \leq C\left(M+M^{2}\right),
\]
while if \(\mathrm{d}=1\), we have
\[
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(e^{\beta(N \ell)^{\frac{1}{2}}\left|\operatorname{Fluct}_{\mu_{\theta}}(\xi)\right|}\right)\right| \leq C\left(M+M^{2}\right),
\]
where \(C\) depends only on \(\mathrm{d}, \mu_{\theta}\) and \(\beta\), but not on \(N\) or \(\xi\).
These results express a strong form of rigidity of the Coulomb gas: when \(\beta\) is fixed the fluctuations are much smaller than those of a Poisson point process, since they do not need to be normalized by \(\sqrt{N}\). Note that a control under the sole assumption that \(\nabla \xi \in L^{2}\), but valid only for \(\beta \leq 2\), is obtained in [Ber19].

The results are particularly simple in the two-dimensional Coulomb case for which \(\mathrm{s}=0\), they say that fluctuations of functions living at any scale larger than the microscale are bounded. This turns out to be sharp as we will see in the next sections. We already can see that the order of fluctuations in other dimension is more subtle, and we do not claim that the bounds obtained here are optimal.

In the physics literature, the papers [JLM93,Leb83] (see also [Mar88,MY80]) contain a well-known prediction of an order \(N^{1-1 / d}\) for the variance of the number of points in a domain (see Section 10.3 below), however there is no prediction for the order of fluctuations of smooth linear statistics. On the other hand [Cha19, GS20] obtained bounds on the number of points and linear statistics for the hierarchical Coulomb gas model, a simplified model introduced by Dyson, and the full Jancovici-Lebowitz-Manificat law was established for that model in [NY24]. In [Cha19] the order of fluctuations of smooth linear statistics was speculated upon ( \(N^{1 / 3}\) vs. \(N^{1 / 6}\) ) with supporting arguments from the example of orthogonal polynomial ensemble treated in [BH20] in favor of \(N^{1 / 3}\), and finally it was shown in [GS20] to be in \(N^{1-2 / \mathrm{d}}\), again still for the hierarchical model instead of the full model and for \(\beta\) of order \(N^{1 / 3}\).

\subsection*{10.2. Central limit theorem in the one and two-dimensional Coulomb cases}

To go beyond and really understand the limit of Laplace transform of fluctuations, we need to return to the identity obtained in (10.1.4). The variance term already appears explicitly
in the quadratic term of the right-hand side of (10.1.4) as can be seen in (10.1.8). That term indicates that in order to have a finite limiting variance, one should take \(t=\tau N^{-1+\frac{\mathrm{s}}{2 \mathrm{~d}}}\), with \(\tau\) of order 1, thus a small \(t\) as \(N \rightarrow \infty\). In the mesoscales, we will consider that \(\xi=\xi_{0}(\dot{\bar{\ell}})\) for some fixed \(\xi_{0}\). Then one should take \(t=\tau N^{-1+\frac{\mathrm{s}}{2 \mathrm{~d}} \ell^{-\frac{\mathrm{s}}{2}}}=\tau \ell^{\mathrm{d}-\mathrm{s}}\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{\frac{\mathrm{s}}{2}-\mathrm{d}}\). The question is then to understand more precisely the term \(\log \frac{\mathrm{K}_{N, \beta}\left(\nu_{\theta}^{t}\right)}{\mathrm{K}_{N, \beta}\left(\mu_{\theta}\right)}\) that appeared in (10.1.4), since the other terms appearing there have precise enough expansions or bounds. A first interpretation of this ratio is via (9.2.6), which already allowed in the previous chapter to bound the term with the help of the commutator estimate, but a second one is provided by the expansion (9.3.1) which was obtained by leveraging the almost additivity. Since neither of these estimates is sufficient on its own, the idea is to compare them to obtain a stronger estimate.
10.2.1. Statement of results. Let us now state the main results, starting with the two-dimensional case. The two-dimensional case is special as the order \(N\) term in the relative expansion of (9.3.3) does not involve the function \(f_{\mathrm{d}}\), as seen in Remark 9.11. This makes it so that the relatively unknown function \(f_{\mathrm{d}}\) does not appear at all in the proof or in the limiting quantities.

Theorem 10.2 (CLT in dimension 2 for possibly small \(\beta\) ). Let \(\mathrm{d}=2, \mathrm{~s}=0\). Assume \(V \in C^{8}\), (A1)-(A5), \(\theta>\theta_{0}>0\) and (2.5.21) hold, assume that \(\xi \in C^{6}\), and \(Q_{\ell} \subset \hat{\Sigma}\) is a hypercube of sidelength \(\ell\) which contains a \(2 N^{-1 / \mathrm{d}}\) neighborhood of the support of \(\xi\) (if it does not hold that \(\ell \ll 1\) then only assume \(Q_{\ell} \subset \Sigma\) ). Assume also that \(\xi\) takes the form \(\xi_{0}\left(\frac{x-\bar{x}}{\ell}\right)\) for some fixed function \(\xi_{0} \in C^{6}\left(\mathbb{R}^{\mathrm{d}}\right)\). Assume \(N^{\frac{1}{\mathrm{~d}}} \ell \rho_{\beta}^{-1} \rightarrow \infty\) as \(N \rightarrow \infty^{1}\), and \({ }^{2}\)
\[
\beta^{\frac{1}{2}} \ll\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{\frac{5}{4}-\frac{\mathrm{d}}{2}} \log ^{-\frac{1}{2 \mathrm{~d}}}\left(N^{\frac{1}{\mathrm{~d}}} \ell\right) .
\]
Then for any fixed \(\tau\), we have
\[
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \left(-\tau \beta^{\frac{1}{2}} \operatorname{Fluct}_{\mu_{\theta}}(\xi)\right)\right)+\tau \operatorname{mean}(\xi)-\frac{\tau^{2}}{2} \operatorname{var}(\xi)\right| \rightarrow 0 \quad \text { as } \frac{N^{\frac{1}{\mathrm{~d}} \ell}}{\rho_{\beta}} \rightarrow \infty
\]
with
\[
\operatorname{var}(\xi)=\frac{1}{c_{d}} \int_{\mathbb{R}^{d}}\left|\nabla \xi_{0}\right|^{2}
\]
and
\[
\operatorname{mean}(\xi)=-\frac{\beta^{\frac{1}{2}}}{4 \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}} \log \mu_{\theta} \Delta \xi .
\]

Note that the convergence rates are independent of \(\beta\), which means that \(\beta\) can be dependent on \(N\), the only condition being \(N^{\frac{1}{\mathrm{~d}}} \ell \gg \rho_{\beta}\) and (10.2.1). The covariance structure found in (10.2.3) characterizes the convergence to a Gaussian free field, see [KM13] for definitions and reference on this conformal field theory context. More precisely we have shown the following.
Corollary 10.6. Under the same assumptions, \(\beta^{1 / 2}\left(\operatorname{Fluct}_{\mu_{\theta}}(\xi)+\frac{1}{4 \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}(\Delta \xi) \log \mu_{\theta}\right)\) converges \({ }^{3}\) as \(N \rightarrow \infty\) to a Gaussian of mean 0 and variance \(\frac{1}{\mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{2}}\left|\nabla \xi_{0}\right|^{2}\). Moreover, letting

\footnotetext{
\({ }^{1}\) which implies \(\theta \gg 1\).
\({ }^{2}\) the assumption allows \(\beta\) to tend to \(+\infty\) as \(N \rightarrow \infty\) but not at too fast of a rate
\({ }^{3}\) The convergence is in the sense of convergence of the Laplace transforms, which implies convergence in law but is in fact a bit stronger.
}
\(h_{N}=\mathrm{g} *\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\right)\) as in (4.1.4), we have that \(\beta^{\frac{1}{2}} h_{N}\) converges to the Gaussian free field as \(N \rightarrow \infty\).

These results were first shown for fixed \(\beta\) (independent of \(N\) ) and for mesoscales \(\ell \geq N^{-\alpha}\), \(\alpha<\frac{1}{2}\), in [LS18, BBNY19]. It is important in all such results that \(\xi\) is supported in one connected component of the droplet \(\Sigma\), for otherwise testing the fluctuations against \(\xi\) would allow to count the number of particles in each component, while that number may fluctuate by an \(O(1)\). The correct result in such a case must then include an extra discrete Gaussian in the limit, as seen in the one-dimensional "multi-cut" log gas case in [Shc13,BG24] as well as in the two dimensional Coulomb gas case [ACC22].

The case where \(\Sigma\) has one connected component (to avoid the subtlety mentioned just above) but the support of \(\xi\) may intersect \(\partial \Sigma\) was only treated in [AHM11,AHM15] in the case \(\beta=2\) and in [LS18] for all \(\beta\) (we refer the interested reader to that paper) and one gets instead a limiting variance \(\frac{1}{\mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{2}}\left|\nabla \xi^{\Sigma}\right|^{2}\) where \(\xi^{\Sigma}\) denotes the harmonic extension of \(\xi\) outside \(\Sigma\). This was also recently extended to fractal contours in the context of determinantal point processes in [Lin23].

The extension to all \(\ell \gg N^{-1 / 2} \rho_{\beta}\) and to possibly small \(\beta\) was obtained in [Ser20a]. Further corrections to the variance (10.2.3), in power of \(1 / \theta\), are provided there. The assumptions of regularity on \(V\) and especially on \(\xi\) are certainly not optimal, it is an interesting open question to find what the minimal regularity on \(\xi\) needed is for the result to hold. The application of the second order commutator estimates (6.1.35) is the main bottleneck. In [Ser20a], we only required \(V \in C^{7}\) and \(\xi \in C^{4}\) because we used a different version of (6.1.35), the new version allows for a slightly simpler proof and can better generalize to higher dimension.

In radial setups, one may hope to compute more things: for instance there are physics predictions on next order cumulants [BDMS23], and studies of fluctuations in the case \(\beta=2\) when \(\Sigma\) has more than one connected component [AC22, ACC22, ACC23b]. This shows that the soft edge situation ( \(V\) smooth) is quite different from the hard edge ( \(V=\infty\) outside \(\Sigma)\) one, in particular fluctuations may be non-Gaussian even though the droplet is connected.

When \(\beta\) is so large that (10.2.1) fails, it is likely that the CLT is not true as one expects crystallization and fluctuations near a lattice rather than GFF-like fluctuations, see Chapters 11 and 12. Instead we can normalize \(\operatorname{Fluct}(\xi)\) differently to obtain a convergence result.

Theorem 10.3 (Low temperature and minimizers in dimension 2). Let \(\mathrm{d}=2, \mathrm{~s}=0\). Assume the same as in the previous theorem on \(V, \xi, \ell\). Assume that \(\beta \gg 1\) and \(N^{\frac{1}{\mathrm{~d}}} \ell \gg 1\) as \(N \rightarrow \infty\). Then we have (in the sense of convergence of the Laplace transforms)
\[
\lim _{N \rightarrow \infty}\left(\operatorname{Fluct}_{\mu_{\theta}}(\xi)+\frac{1}{4 \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}\left(\log \mu_{\theta}\right) \Delta \xi\right)=0 .
\]

The case of minimizers of \(\mathcal{H}_{N}\) corresponds to \(\beta=\infty\) and can be obtained by simply letting \(\beta \rightarrow \infty\) in the case with temperature since the constants are independent of \(\beta\).
Corollary 10.7. Under the same assumption, assume that \(X_{N}\) minimizes \(\mathcal{H}_{N}\) and \(N^{\frac{1}{\mathrm{~d}}} \ell \gg 1\) as \(N \rightarrow \infty\). Then we have
\[
\lim _{N \rightarrow \infty} \operatorname{Fluct}_{\mu_{V}}(\xi)=-\frac{1}{4} \int_{\mathbb{R}^{d}} \frac{\Delta \xi}{\mathrm{c}_{d}} \log \mu_{V} .
\]

Note that this generalizes [LS18] and also completements the results on minimizers in [AOC12,RNS15,PS17,PRN18], see Theorem 8.1.

In the one-dimensional Coulomb case, the function \(f_{\mathrm{d}}(\beta)\) appears in the relative free energy expansion (9.3.3). We are able to use the analyticity of \(f_{\mathrm{d}}\) proven in [Kun74] to still deduce a similar result for fixed \(\beta\). The fact that the bounds on derivatives of \(f_{\mathrm{d}}\) may degenerate as \(\beta \rightarrow 0\) is the reason why we do not treat the high temperature regime in this setting.

Theorem 10.4 (CLT in dimension 1). Let \(\mathrm{d}=1, \mathrm{~s}=-1\). Assume \(V \in C^{5}\), (A1)-(A5), \(\beta>\beta_{0}>0\) and (2.5.21) hold, assume that \(\xi \in C^{3}\), and \(Q_{\ell} \subset \hat{\Sigma}\) is a hypercube of sidelength \(\ell\) which contains a \(2 N^{-1 / \mathrm{d}}\) neighborhood of the support of \(\xi\) (if it does not hold that \(\ell \ll 1\) then only assume \(Q_{\ell} \subset \Sigma\) ). Assume also that \(\xi\) takes the form \(\xi_{0}\left(\frac{x-\bar{x}}{\ell}\right)\) for some fixed function \(\xi_{0} \in C^{4}\left(\mathbb{R}^{\mathrm{d}}\right)\). Assume \(N^{\frac{1}{\mathrm{~d}}} \ell \rightarrow \infty\) as \(N \rightarrow \infty\) and
\[
\beta^{\frac{1}{2}} \ll\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{\frac{5}{4}-\frac{\mathrm{d}}{2}} \log ^{-\frac{1}{2 \mathrm{~d}}}\left(N^{\frac{1}{\mathrm{~d}}} \ell\right) .
\]
Then for any fixed \(\tau\), we have
\[
\lim _{N^{1 / \mathrm{d}} \ell \rightarrow+\infty} \log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \left(-\tau \beta^{\frac{1}{2}}(N \ell)^{\frac{1}{2}} \operatorname{Fluct}_{\mu_{\theta}}(\xi)\right)\right)=\frac{\tau^{2}}{2 \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla \xi_{0}\right|^{2} .
\]
In other words, \(\beta^{\frac{1}{2}}(N \ell)^{\frac{1}{2}} \operatorname{Fluct}_{\mu_{\theta}}(\xi)\) converges to a Gaussian of mean zero and variance \(\frac{1}{c_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla \xi_{0}\right|^{2}\).

Theorem 10.5 (Low temperature and minimizers in dimension 1). Let \(\mathrm{d}=1, \mathrm{~s}=-1\). Assume \(V \in C^{5}\), (A1)-(A5) and (2.5.21) hold. Assume that \(\xi \in C^{3}\), and \(Q_{\ell} \subset \hat{\Sigma}\) is a hypercube of sidelength \(\ell\) which contains a \(2 N^{-1 / \mathrm{d}}\) neighborhood of the support of \(\xi\), with \(\ell\) satisfying \(N^{-1 / \mathrm{d}} \leq \ell \leq C\), and (10.2.11) holds. Assume \(\beta \gg 1\) and \(N^{\frac{1}{\mathrm{~d}} \ell \gg 1}\) as \(N \rightarrow \infty\). Then we have (in the sense of convergence of the Laplace transforms)
\[
\lim _{N \rightarrow \infty}(N \ell)^{\frac{1}{2}} \operatorname{Fluct}_{\mu_{\theta}}(\xi)=0 .
\]
10.2.2. Proof of the CLT results. In view of (9.1.8) going further to obtain the CLT requires to precisely estimate \(\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{\theta}\right)}\left(\mathrm{A}_{1}\right)\), which is what was called in [LS18] the anisotropy term. We do it by comparing with a second way of estimating \(\log \mathrm{K}\left(\nu_{\theta}^{t}\right)-\log \mathrm{K}\left(\mu_{\theta}\right)\) which is by almost additivity estimates as in Chapter 8. The core of the proof is an improvement of (9.2.4), which relies on comparing that relation with the result (9.3.3) obtained by almost additivity.

For that we write that Corollary 9.10 provides an expansion of the form
\[
\log \mathrm{K}_{N, \beta}\left(\mu_{t}\right)-\log \mathrm{K}_{N, \beta}\left(\mu_{0}\right)=N \beta\left(\mathcal{Z}\left(\beta, \mu_{t}\right)-\mathcal{Z}\left(\beta, \mu_{0}\right)\right)+O\left(\beta \chi(\beta) N \ell^{\mathrm{d}} \mathcal{R}_{t}\right)
\]
where \(\mathcal{R}_{t}\) is the rate that corresponds to the error rate in (9.3.1) for the measure \(\mu_{t}\), to which we add that for the measure \(\mu_{0}\). The form of \(\mathcal{Z}\) is
\[
\mathcal{Z}(\beta, \mu)=-\int_{\mathbb{R}^{d}} \mu^{1+\frac{\mathrm{s}}{d}} f_{d}\left(\beta \mu^{\frac{\mathrm{s}}{d}}\right)-\frac{1}{2 \mathrm{~d}}\left(\int_{\mathbb{R}^{d}} \mu \log \mu\right) \mathbf{1}_{\mathrm{s}=0} .
\]
We will also denote by \(\mathcal{B}\left(\beta, \mu_{0}, u\right)\) the derivative at \(t=0\) of the function \(\mathcal{Z}\left(\beta, \mu_{t}\right)\) when \(\left.\frac{d}{d t}\right|_{t=0} \mu_{t}=u\). For instance in view of (10.2.7), we compute that if \(\mathrm{d}=2\),
\[
\mathcal{B}\left(\beta, \mu_{0}, u\right)=-\frac{1}{4} \int_{\mathbb{R}^{d}} u \log \mu_{0}
\]
while if \(\mathrm{d}=1\),
\[
\mathcal{B}\left(\beta, \mu_{0}, u\right)=\int_{\mathbb{R}^{d}} u \frac{f_{d}^{\prime}\left(\beta \mu_{0}^{-1}\right)}{\mu_{0}^{2}} .
\]
We also need to assume a quantitative differentiation property of the form
\[
\mathcal{Z}\left(\beta, \mu_{t}\right)-\mathcal{Z}\left(\beta, \mu_{0}\right)=\mathcal{B}\left(\beta, \mu_{0}, u\right)+O\left(t^{2} \ell^{\mathrm{d}}\|u\|_{L^{\infty}}^{2}\right)
\]
when \(t \ell^{-2} \leq \frac{1}{2 \mathrm{c}_{\mathrm{d}}} m\), with \(O\) depending only on d and s. By straighforward computation this condition holds for \(\mathrm{d}=2\). It holds in other dimensions if we know a bound for \(f_{\mathrm{d}}^{\prime \prime}\). This is in turn only known in one dimension, uniformly for \(\beta>\beta_{0}\), thanks to the work of [Kun74] that proves that \(f_{\mathrm{d}}\) is in fact analytic. In higher dimensions, \(f_{\mathrm{d}}\) may not always be twice differentiable, values of \(\beta\) for which is fails to be correspond to phase-transitions.

Proposition 10.8 (Improved relative expansion and exponential moments of \(\mathrm{A}_{1}\) ). Assume \(\mathrm{s}=\mathrm{d}-2\). Assume that \(\mu_{0}\) is a \(C^{4}\) probability density over \(\mathbb{R}^{\mathrm{d}}, \xi \in C^{6}\) (or \(\mu_{0} \in C^{1}\) and \(\xi \in C^{3}\) if \(\mathrm{d}=1\) ), \(Q_{\ell}\) is a ball of radius \(\ell \geq N^{-1 / \mathrm{d}}\) contaning a \(2 N^{-1 / \mathrm{d}}\)-neighborhood of the support of \(\xi\) and \(\mu_{0} \in C^{2}\left(Q_{\ell}\right)\) with \(\mu_{0} \geq m>0\) in \(Q_{\ell}\). Assume also that there exists a constant \(M\) such that for \(k \in[0,6]\), we have
\[
|\xi|_{C^{k}} \leq M \ell^{-k} .
\]
Let then
\[
\mu_{t}=\mu_{0}+\frac{t}{\mathrm{c}_{\mathrm{d}}} \Delta \xi .
\]
Assume that (10.2.10) holds with \(u=\frac{1}{\mathrm{c}_{\mathrm{d}}} \Delta \xi\), and that the local laws (8.3.3) hold for \(\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)\) in \(Q_{\ell}\). Let \(\alpha=\left(\max _{|s| \leq \ell^{2}} \mathcal{R}_{s}\right)^{\frac{1}{2}}\). For every \(t\) such that \(|t| \ell^{-2} \leq \frac{1}{2} \alpha\) and \(|t| \leq \frac{\mathrm{c}_{\mathrm{d}} m}{\|\Delta \xi\|_{L^{\infty}}}\), we have
\[
\begin{aligned}
\log \frac{\mathrm{K}_{N, \beta}\left(\mu_{t}\right)}{\mathrm{K}_{N, \beta}\left(\mu_{0}\right)}=t N \beta \mathcal{B}\left(\beta, \mu_{0},\right. & \left.\frac{1}{\mathrm{c}_{\mathrm{d}}} \Delta \xi\right) \\
& +O\left(t^{2} \beta \chi(\beta) N \ell^{\mathrm{d}-4}+|t| \beta \chi(\beta) N \ell^{\mathrm{d}-2}\left(\max _{|s| \leq \ell^{2}} \mathcal{R}_{s}\right)^{\frac{1}{2}}\right)
\end{aligned}
\]
and
\[
\begin{aligned}
& \left\lvert\, \log \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)}\left(\operatorname { e x p } \left(t \beta N^{-\frac{s}{d}} A_{1}\left(X_{N}, \mu_{0}, \frac{1}{c_{d}} \frac{\nabla \xi}{\mu_{0}}\right)\right.\right.\right.\left.\left.-t \beta N \mathcal{B}\left(\beta, \mu_{0}, \frac{1}{c_{d}} \Delta \xi\right)\right)\right) \mid \\
& \leq C|t| \ell^{-2} \beta \chi(\beta) N \ell^{d}\left(\max _{|s| \leq \ell^{2}} \mathcal{R}_{s}\right)^{\frac{1}{2}} .
\end{aligned}
\]
with constants that depend on \(\mathrm{d}, M\), the bounds on \(\mu_{0}, \beta_{0}\) if \(\mathrm{d}=1\), but not \(N, \ell, t\).
The main point here is that compared to (10.2.6) we have gained a factor of \(t\) in the error terms, which will be very small when \(t\) is very small.

\section*{Proof. Step 1. Pushing the expansion to next order.}

Let us revisit the proof of Lemma 9.7. For \(|s| \leq|t|\), we define \(\psi_{s}=-\frac{1}{\mathrm{c}_{\mathrm{d}}} \frac{\nabla \xi}{\mu_{s}}\) where \(\mu_{s}=\)
\(\mu_{0}+\frac{s}{c_{\mathrm{d}}} \Delta \xi\), and let \(\Phi_{s}\) be given by (9.1.2). The assumptions \(\mu_{0} \geq m\) and \(|t| \leq \frac{\mathrm{c}_{\mathrm{d}} m}{\|\Delta \xi\|_{L^{\infty}}}\) ensure that \(\mu_{s}\) remains a probability density.

By Lemma 9.6, we have \(\mu_{t}=\Phi_{t} \# \mu_{0}\). Applying the change of variables (or transport) (9.1.13) with \(\mu=\mu_{0}\) and \(\phi_{h}=\Phi_{t}\), we find
\[
\frac{\mathrm{K}_{N, \beta}\left(\mu_{t}\right)}{\mathrm{K}_{N, \beta}\left(\mu_{0}\right)}=\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)}\left(\exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\mathrm{~F}_{N}\left(\Phi_{t}\left(X_{N}\right), \Phi_{t} \# \mu_{0}\right)-\mathrm{F}_{N}\left(X_{N}, \mu_{0}\right)\right)\right) .\right.
\]
Previously we have estimated this by the integral of \(\mathrm{A}_{1}\) (using (9.1.5)) and the commutator estimate, Theorem 6.1. In order to go beyond, we can get a more precise estimate by using Taylor's integral formula to second order, and writing in view of (9.1.5) and (9.1.6), that
\[
\mathrm{F}_{N}\left(\Phi_{t}\left(X_{N}\right), \Phi_{t} \# \mu_{0}\right)-\mathrm{F}_{N}\left(X_{N}, \mu_{0}\right)=t \mathrm{~A}_{1}\left(X_{N}, \mu_{0}, \psi_{0}\right)+\int_{0}^{t}(t-s) \mathrm{A}_{2}\left(\Phi_{s}\left(X_{N}\right), \mu_{s}, \psi_{s}\right) d s
\]
Using the explicit form of \(\psi_{s}\) and the linearity of \(\mathrm{A}_{1}\) in its last variable, we obtain
\[
\mathrm{F}_{N}\left(\Phi_{t}\left(X_{N}\right), \Phi_{t} \# \mu_{0}\right)-\mathrm{F}_{N}\left(X_{N}, \mu_{0}\right)=-t \mathrm{~A}_{1}\left(X_{N}, \mu_{0}, \frac{1}{\mathrm{c}_{\mathrm{d}}} \frac{\nabla \xi}{\mu_{0}}\right)+\int_{0}^{t}(t-s) \mathrm{A}_{2}\left(\Phi_{s}\left(X_{N}\right), \mu_{s}, \psi_{s}\right) d s
\]

Step 2. Inserting the second order commutator estimate. If \(\mathrm{d} \geq 2\), the second order commutator estimate (6.1.35) bounds \(\mathrm{A}_{2}\left(\Phi_{s}\left(X_{N}\right), \mu_{s}, \psi_{s}\right)\) by the energy, with factors depending on the norms of \(\psi_{s}\) and \(\mu_{s}\). If \(\mathrm{d}=1\) and \(\mathrm{s}=-1, \mathrm{~A}_{2}\) is simply zero by definition (6.1.3), as remarked after Proposition 6.2, so no further regularity of \(\xi\) is needed. To estimate these factors for \(\mathrm{d} \geq 2\) we observe that for \(k \leq 4\), we have
\[
\left|\psi_{s}\right|_{C^{k}} \leq C \ell^{-k-1}
\]
where \(C\) depends on \(M\), the lower bound \(m\) for \(\mu_{\theta}\) in \(\hat{\Sigma}\), and the bounds on norms on \(\mu_{\theta}\) in (2.5.33). Indeed, we first observe that by definition of \(\mu_{s}\), we have for \(\sigma \leq 4\),
\[
\left|\mu_{s}\right|_{C^{\sigma}} \leq C\left(1+|s||\xi|_{C^{\sigma+2}}\right) \leq C\left(1+|t| \ell^{-\sigma-2}\right) \leq C \ell^{-\sigma}
\]
where we used that \(|t| \ell^{-2} \leq 1\). Arguing as for (9.2.5), by definition of \(\psi_{s}\) we then easily deduce (10.2.18). With this and the assumption \(\ell \geq N^{-1 / \mathrm{d}}\) we find that the factor in the right-hand side of (6.1.35) applied to \(v=\psi_{s}\) is bounded by \(C \ell^{-4}\) and we thus obtain
\[
\left|\int_{0}^{t}(t-s) \mathrm{A}_{2}\left(\Phi_{s}\left(X_{N}\right), \mu_{s}, \psi_{s}\right) d s\right| \leq C t \ell^{-4} \int_{0}^{t} \Xi(s) d s
\]
where \(\Xi\) is as in (9.1.18). To bound \(\Xi(s)\) we use Corollary 9.4, (10.2.18) and \(|t| \ell^{-2} \leq C\), and conclude that
\[
\left|\int_{0}^{t}(t-s) \mathrm{A}_{2}\left(\Phi_{s}\left(X_{N}\right), \mu_{s}, \psi_{s}\right) d s\right| \leq C t^{2} \ell^{-4} \Xi(0) .
\]
Inserting into (10.2.17), we have obtained
\[
\mathrm{F}_{N}\left(\Phi_{t}\left(X_{N}\right), \Phi_{t} \# \mu_{0}\right)-\mathrm{F}_{N}\left(X_{N}, \mu_{0}\right)=-t \mathrm{~A}_{1}\left(X_{N}, \mu_{0}, \frac{1}{\mathrm{c}_{\mathrm{d}}} \frac{\nabla \xi}{\mu_{0}}\right)+O\left(t^{2} \ell^{-4} \Xi(0)\right)
\]
and inserting into (10.2.15) yields
\[
\frac{\mathrm{K}_{N, \beta}\left(\mu_{t}\right)}{\mathrm{K}_{N, \beta}\left(\mu_{0}\right)}=\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)}\left(\exp \left(\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left(t \mathrm{~A}_{1}\left(X_{N}, \mu_{0}, \frac{1}{\mathrm{c}_{\mathrm{d}}} \frac{\nabla \xi}{\mu_{0}}\right)+O\left(t^{2} \ell^{-4} \Xi(0)\right)\right)\right)\right) .
\]

Inserting next the local laws (8.3.3) that hold in \(Q_{\ell}\), this can be rewritten
\[
\frac{\mathrm{K}_{N, \beta}\left(\mu_{t}\right)}{\mathrm{K}_{N, \beta}\left(\mu_{0}\right)}=\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)}\left(\exp \left(\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} t \mathrm{~A}_{1}\left(X_{N}, \mu_{0}, \frac{1}{\mathrm{c}_{\mathrm{d}}} \frac{\nabla \xi}{\mu_{0}}\right)+O\left(t^{2} \beta \chi(\beta) N \ell^{\mathrm{d}-4}\right)\right)\right) .
\]

\section*{Step 3. Comparison of the two formulas by Hölder trick and control of exponential moments of \(A_{1}\).}

The measures \(\mu_{t}\) and \(\mu_{0}\) differ only in \(Q_{\ell}\) and their difference integrates to 0, moreover since their densities are bounded below, up to changing \(\ell\) by at most \(O\left(N^{-1 / \mathrm{d}}\right)\), we may without loss of generality assume that \(N \int_{Q_{\ell}} \mu_{0}=N \int_{Q_{\ell}} \mu_{t}\) is an integer, so we may apply Corollary 9.10 to find (10.2.6). Inserting (10.2.10), we obtain
\[
\log \frac{\mathrm{K}_{N, \beta}\left(\mu_{t}\right)}{\mathrm{K}_{N, \beta}\left(\mu_{0}\right)}=t \beta N \mathcal{B}\left(\beta, \mu_{0}, \frac{1}{\mathrm{c}_{\mathrm{d}}} \Delta \xi\right)+O\left(\beta N \ell^{\mathrm{d}} t^{2}|\xi|_{C^{2}}^{2}\right)+O\left(\beta \chi(\beta) N \ell^{\mathrm{d}} \mathcal{R}_{t}\right),
\]
where \(O\) depends on \(m\) and also on \(\beta_{0}\) such that \(\beta>\beta_{0}\) if \(\mathrm{d}=1\). We can now compare the two relations (10.2.20) and (10.2.21). The right-hand side of (10.2.21) consisting of constants, using (10.2.11) to absorb one error term into the other, the comparison implies that
\[
\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)}\left(\exp \left(t L+O\left(\beta \chi(\beta) N \ell^{\mathrm{d}}\left(\mathcal{R}_{t}+t^{2} \ell^{-4}\right)\right)\right)\right)=1 .
\]
where we let
\[
L:=\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~A}_{1}\left(X_{N}, \mu_{0}, \frac{1}{\mathrm{c}_{\mathrm{d}}} \frac{\nabla \xi}{\mu_{0}}\right)-\beta N \mathcal{B}\left(\beta, \mu_{0}, \frac{1}{\mathrm{c}_{\mathrm{d}}} \Delta \xi\right) .
\]
We wish to identify the terms of order \(t\), in the regime where \(t \ell^{-2}\) is small. To do so, let us see this relation in the form
\[
\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)}\left(e^{t L+\text { Error }}\right)=1 .
\]
Using the Cauchy-Schwarz inequality, we may write
\[
\begin{aligned}
& \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)}\left(e^{\frac{1}{2} t L}\right)=\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)}\left(e^{\frac{1}{2}(t L+\text { Error })-\frac{1}{2} \text { Error }}\right) \\
& \quad \leq\left(\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)}\left(e^{t L+\text { Error }}\right)\right)^{\frac{1}{2}}\left(\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)}\left(e^{- \text {Error }}\right)\right)^{\frac{1}{2}}=\left(\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)}\left(e^{- \text {Error }}\right)\right)^{\frac{1}{2}}=e^{-\frac{1}{2} \text { Error }} .
\end{aligned}
\]
We thus deduce that for all \(t\) such that \(t \ell^{-2}\) is small enough, we have
\[
\log \left(\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)}\left(e^{\frac{1}{2} t L}\right)\right) \leq O\left(\beta \chi(\beta) N \ell^{\mathrm{d}}\left(\mathcal{R}_{t}+t^{2} \ell^{-4}\right)\right) .
\]
The idea is now to apply this relation to \(t\) as large as possible, then deduce information for smaller \(t\) by Hölder's inequality.

First, we apply (10.2.23) to \(t= \pm \alpha \ell^{2}\) with \(\alpha\) chosen such that
\[
\alpha=\left(\max _{|s| \leq \ell^{2}} \mathcal{R}_{s}\right)^{\frac{1}{2}} .
\]
Without loss of generality we may always assume \(\alpha\) is small enough that \(\alpha \ell^{2} \leq \frac{\mathrm{c}_{\mathrm{d}} m}{\|\Delta \xi\|_{L^{\infty}}}\). This way, we find
\[
\log \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)}\left(e^{ \pm \frac{1}{2} \alpha \ell^{2} L}\right) \leq O\left(\beta \chi(\beta) N \ell^{\mathrm{d}} \max _{|s| \leq \ell^{2}} \mathcal{R}_{s}\right) .
\]

Then by Hölder's inequality, we deduce that for \(|t| \leq \frac{1}{2} \alpha \ell^{2}\) we must have
\[
\begin{aligned}
\log \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)}\left(e^{t L}\right) \leq \frac{2|t|}{\alpha \ell^{2}} \log \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)}\left(e^{ \pm \frac{1}{2} \alpha \ell^{2} L}\right) & \\
& \leq C|t| \ell^{-2} \beta \chi(\beta) N \ell^{\mathrm{d}}\left(\max _{|s| \leq \ell^{2}} \mathcal{R}_{s}\right)^{\frac{1}{2}} .
\end{aligned}
\]
In order to obtain a reverse inequality we may observe that by Hölder's inequality we have
\[
1 \leq \mathbb{E}\left(e^{t L}\right) \mathbb{E}\left(e^{-t L}\right)
\]
thus applying (10.2.24) to \(-t\), we obtain the converse inequality and reinserting (10.2.22) we can assert that for \(|t| \leq \frac{1}{2} \alpha \ell^{2}\), we have
\[
\begin{aligned}
& \left\lvert\, \log \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{0}\right)}\left(\operatorname { e x p } \left(t \beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~A}_{1}\left(X_{N}, \mu_{0}, \frac{1}{\mathrm{c}_{\mathrm{d}}} \frac{\nabla \xi}{\mu_{0}}\right)\right.\right.\right.\left.\left.-t \beta N \mathcal{B}\left(\beta, \mu_{0}, \frac{1}{\mathrm{c}_{\mathrm{d}}} \frac{\nabla \xi}{\mu_{0}}\right)\right)\right) \mid \\
& \leq C|t| \ell^{-2} \beta \chi(\beta) N \ell^{\mathrm{d}}\left(\max _{|s| \leq \ell^{2}} \mathcal{R}_{s}\right)^{\frac{1}{2}} .
\end{aligned}
\]
The main gain here is that we have been able to multiple the error rate \(\mathcal{R}\) by the small factor \(t\). Thus we know the exponential moments of \(\mathrm{A}_{1}\) with good precision.

Inserting this relation back into (10.2.20) and using Hölder's inequality again to separate terms, we obtain the expansion (10.2.13). \(\square\)

Proof of the main theorems. We will run the proof for the one-dimensional and two-dimensional cases together as they only differ in localized places.

To obtain the main CLT, the proper choice of \(t\) in (10.1.4) is
\[
t=\tau \ell^{2} \beta^{-\frac{1}{2}}\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{-1-\frac{\mathrm{d}}{2}}
\]
for high temperatures (Theorems 10.2 and 10.4) and
\[
t=\tau \ell^{2} \beta^{-1}\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{-1-\frac{\mathrm{d}}{2}}
\]
for low temperatures (Theorems 10.3 and 10.5). We always assume that \(|t| \leq \frac{\mathrm{c}_{\mathrm{d}} m}{\|\Delta \xi\|_{L^{\infty}}}\), so that \(\nu_{\theta}^{t}\) remains a probability density.

We note that by assumption on the form of \(\xi\), (10.2.11) holds. This is the only fact about \(\xi\) that we will use, except for rephrasing the variance at the very end.

We may now return to (10.1.4) and insert (10.2.13) applied to \(\mu_{0}=\mu_{\theta}\) and \(\mu_{t}=\nu_{\theta}^{t}\), (10.1.11) and (10.1.8), this yields
\[
\begin{aligned}
& \log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(e^{-t \beta N^{1-\frac{\mathrm{s}}{\mathrm{~d}}} \sum_{i=1}^{N} \xi\left(x_{i}\right)}\right)=t \beta N^{2-\frac{\mathrm{s}}{\mathrm{~d}}} \int_{\mathbb{R}^{\mathrm{d}}} \xi d \mu_{\theta}+\frac{\beta N^{2-\frac{\mathrm{s}}{\mathrm{~d}} t^{2}}}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\mathbb{R}^{\mathrm{d}}}|\nabla \xi|^{2}-\frac{1}{\theta \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}} \frac{|\Delta \xi|^{2}}{\mu_{\theta}}\right) \\
& +\frac{t N \beta}{\mathrm{c}_{\mathrm{d}}}\left(-\frac{1}{4}\left(\int_{\mathbb{R}^{\mathrm{d}}} \Delta \xi \log \mu_{\theta}\right) \mathbf{1}_{\mathrm{d}=2}+\left(\int_{\mathbb{R}^{\mathrm{d}}} \Delta \xi \frac{f_{\mathrm{d}}^{\prime}\left(\beta \mu_{\theta}^{-1}\right)}{\mu_{\theta}^{2}}\right) \mathbf{1}_{\mathrm{d}=1}\right)+\text { Error }_{1}+\text { Error }_{2}+\text { Error }_{3} .
\end{aligned}
\]

Here Error \({ }_{1}\) is the error term in (10.1.8), with our assumption (10.2.11) it is \(O\left(t^{3} \beta N^{2-\frac{\mathrm{s}}{\mathrm{d}}} \theta^{-1} \ell^{\mathrm{d}-6}\right)\), Error \(_{2}\) is the error term in (10.1.11), using (10.1.7) it is
\[
\text { Error }_{2}=O\left(t \sqrt{\chi(\beta)} \beta N^{1+\frac{1}{\mathrm{~d}}} \ell^{\mathrm{d}-3} \theta^{-1}+t^{2} \theta^{-1} N \ell^{\mathrm{d}-6}\right) .
\]
Finally Error \({ }_{3}\) is the error term in (10.2.13). We now insert \(\theta=\beta N^{1-\frac{\mathrm{s}}{\mathrm{d}}}\), (10.2.26) and (9.3.2). We check that the choice of \(t\) of (10.2.26) satisfies \(|t| \ell^{-2} \leq \frac{1}{2} \alpha\), for \(N\) large enough, under the assumption \(\ell N^{1 / \mathrm{d}} \rho_{\beta}^{-1} \rightarrow \infty\) (which is stronger than \(\ell N^{\frac{1}{\mathrm{~d}}} \rightarrow \infty\) ). Indeed, in this regime, \(x, y\) in (9.3.2) tend to 0 , and \(\mathcal{R} \rightarrow 0\) at an algebraic rate, more precisely, we can bound
\[
\max _{|s| \leq \ell^{2}} \mathcal{R}_{s} \leq C\left(\frac{N^{\frac{1}{\mathrm{~d}} \ell}}{\rho_{\beta}}\right)^{-\frac{1}{2}}\left(\log \frac{N^{\frac{1}{\mathrm{~d}} \ell}}{\rho_{\beta}}\right)^{\frac{1}{\mathrm{~d}}} .
\]

We then obtain that, in that limit,
\[
\text { Error }_{1}=O\left(\tau^{3} \ell^{\mathrm{d}} N \beta^{-\frac{3}{2}}\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{-3-\frac{3 \mathrm{~d}}{2}}\right)=O\left(\tau^{3}\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{\mathrm{d}-3-\frac{3 \mathrm{~d}}{2}} \beta^{-\frac{3}{2}}\right) .
\]
We note that in view of (5.2.27) for both \(\mathrm{d}=1\) and \(\mathrm{d}=2\) (and \(\mathrm{s}=\mathrm{d}-2\) ) the assumption \(\ell N^{1 / \mathrm{d}} \rho_{\beta}^{-1} \rightarrow \infty\) implies \(N^{1 / \mathrm{d}} \ell \beta^{3 / 4} \rightarrow \infty\) in dimension 1, and \(N^{1 / \mathrm{d}} \ell \beta^{1 / 2}\) in dimension 2, and
\[
\text { Error }_{1} \leq \begin{cases}O\left(\left(\ell N^{1 / \mathrm{d}} \rho_{\beta}^{-1}\right)^{-\frac{7}{2}}\right) & \text { if } \mathrm{d}=1 \\ O\left(\left(\ell N^{1 / \mathrm{d}} \rho_{\beta}^{-1}\right)^{-4}\right) & \text { if } \mathrm{d}=2 .\end{cases}
\]

For the second term, we use that \(\chi(\beta) \beta^{-1} \leq \rho_{\beta}^{2}\) and \(\mathrm{s}=\mathrm{d}-2\) to obtain
\[
\begin{aligned}
& \text { Error }_{2}=O\left(\sqrt{\chi(\beta)} N^{\left.\frac{\mathrm{s}}{\mathrm{~d}}+\frac{1}{\mathrm{~d}} \ell^{\mathrm{d}-3}\left(\tau \ell^{2} \beta^{-\frac{1}{2}}\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{-1-\frac{\mathrm{d}}{2}}\right)+C N^{\frac{\mathrm{s}}{\mathrm{~d}}} \ell^{\mathrm{d}-6} \beta^{-1}\left(\tau \ell^{2} \beta^{-\frac{1}{2}}\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{-1-\frac{\mathrm{d}}{2}}\right)^{2}\right)}\right. \\
& \qquad=O\left(\tau \rho_{\beta}\left(N^{\frac{1}{\mathrm{~d}} \ell}\right)^{\frac{\mathrm{d}}{2}-2}+C \tau^{2}\left(\frac{N^{\frac{1}{\mathrm{~d}} \ell}}{\rho_{\beta}}\right)^{-4}\right)=o(1) .
\end{aligned}
\]
For the third error term, using (10.2.29), we obtain
\[
\begin{array}{r}
\text { Error }_{3}=O\left(\tau^{2} \beta^{-1}\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{-2-\mathrm{d}} \beta \chi(\beta) N \ell^{\mathrm{d}}+\tau \beta^{-\frac{1}{2}}\left(N^{\frac{1}{\mathrm{~d}} \ell}\right)^{-1-\frac{\mathrm{d}}{2}} \beta \chi(\beta) N \ell^{\mathrm{d}}\left(\max _{|s| \leq \ell^{2}} \mathcal{R}_{s}\right)^{\frac{1}{2}}\right) \\
=O\left(\tau^{2} \beta \rho_{\beta}^{2}\left(N^{\frac{1}{\mathrm{~d}}} \ell\right)^{-2}+\tau \beta^{\frac{1}{2}} \chi(\beta)\left(\rho_{\beta}\right)^{\frac{\mathrm{d}}{2}-1}\left(\frac{N^{\frac{1}{\mathrm{~d}} \ell}}{\rho_{\beta}}\right)^{\frac{\mathrm{d}}{2}-\frac{5}{4}}\left(\log \frac{N^{\frac{1}{\mathrm{~d}} \ell}}{\rho_{\beta}}\right)^{\frac{1}{2 \mathrm{~d}}}\right) .
\end{array}
\]
When \(\mathrm{d} \leq 2\), this tends to 0 algebraically as soon as \(\beta \leq 1\), and if \(\beta \geq 1\) (then \(\rho_{\beta}=1\) ) we use the assumption (10.2.1). This is where we change the definition of \(t\) to get convergence in the high \(\beta\) regime.

We thus see that all error terms tend to 0 at an algebraic rate when \(\tau\) is fixed and \(N^{\frac{1}{\mathrm{~d}}} \ell \gg \rho_{\beta}\), if \(\mathrm{d} \leq 2\). The limitation to convergence in higher dimension is only due to the poor precision of \(\mathcal{R}_{s}\).

