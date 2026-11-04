Proof. Step 1: proof of (2.5.6). We have seen that under (A4) (which is implied by (A5)), \(\inf \mathcal{E}_{\theta}<+\infty\) and \(\mu_{\theta}\) exists. Returning to (2.5.3) we have
\[
\begin{aligned}
\mathcal{E}_{\theta}\left(\mu_{\theta}\right)=\frac{1}{2} \iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}}\left(\mathrm{~g}(x-y)-\left(\mathrm{g}_{-}(x)+\mathrm{g}_{-}(y)\right)\right) d \mu_{\theta}(x) d \mu_{\theta}(y) & \\
& -\frac{1}{\theta} \log \bar{u}+\frac{1}{\theta} \int_{\mathbb{R}^{\mathrm{d}}} \mu_{\theta} \log \frac{\mu_{\theta}}{\rho},
\end{aligned}
\]
where \(\rho\) and \(\bar{u}\) are as in (2.5.2). As seen in the proof of Proposition 2.16 both nonconstant terms are bounded below and we deduce that
\[
\iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}}\left(\mathrm{~g}(x-y)-\left(\mathrm{g}_{-}(x)+\mathrm{g}_{-}(y)\right)\right) d \mu_{\theta}(x) d \mu_{\theta}(y)<+\infty
\]
and
\[
\int_{\mathbb{R}^{d}} \mu_{\theta} \log \frac{\mu_{\theta}}{\rho}<+\infty .
\]

By the Donsker-Varadhan lemma (which exploits the fact that the relative entropy and log of exponential moment are dual functions to each other), we can write that for any \(\epsilon>0\)
\[
\epsilon \int_{\mathbb{R}^{\mathrm{d}}}\left|\mathrm{~g}_{-}\right| d \mu_{\theta} \leq \log \int_{\mathbb{R}^{\mathrm{d}}} e^{\epsilon|\mathrm{g}-|} d \rho+\int_{\mathbb{R}^{\mathrm{d}}} \mu_{\theta} \log \frac{\mu_{\theta}}{\rho} .
\]
Since by (2.5.9) the relative entropy is bounded, by (A5) and definition of \(\rho\), we obtain (2.5.6).

Step 2: proof of (2.5.5). In the case \(\mathrm{s}>0, \mathrm{~g}_{-}=0\) so the desired result holds from (2.5.8). In the case \(\mathrm{s} \leq 0\), it follows from (2.5.8) that
\[
\iint \mathrm{g}(x-y) d \mu_{\theta}(x) d \mu_{\theta}(y)<+\infty .
\]
Let us show the corresponding lower bound. Using (2.1.1), we may write
\[
\begin{array}{r}
\iint\left(\mathrm{g}_{-}(x-y) d \mu_{\theta}(x) d \mu_{\theta}(y) \geq \iint\left(\mathrm{g}_{-}(x)+\mathrm{g}_{-}(y)\right) \mathbf{1}_{\mathrm{s}<0}+\mathrm{g}_{-}(x) \wedge \mathrm{g}_{-}(y) \mathbf{1}_{\mathrm{s}=0}\right) d \mu_{\theta}(x) d \mu_{\theta}(y) \\
\geq 2 \int \mathrm{~g}_{-}(x) d \mu_{\theta}(x)>-\infty
\end{array}
\]
in view of (2.5.6). In the case \(\mathrm{s}<0\) since g is negative we are done. In the case \(\mathrm{s}=0\), since
\[
\iint|\mathrm{g}(x-y)| d \mu_{\theta}(x) d \mu_{\theta}(y)=\iint \mathrm{g}(x-y) d \mu_{\theta}(x) d \mu_{\theta}(y)-2 \iint \mathrm{~g}_{-}(x-y) d \mu_{\theta}(x) d \mu_{\theta}(y)
\]
the desired result follows from combining (2.5.11) and (2.5.12). \(\square\)

As can be guessed formally, when \(\theta \rightarrow \infty, \mu_{\theta}\) converges to the (regular) equilibrium measure \(\mu_{V}\). This convergence is studied in detail and made quantitative in the Coulomb case in [AS22] and can serve to approximate the solution to the obstacle problem.

By contrast with \(\mu_{V}, \mu_{\theta}\) is regular and not compactly supported, but always positive in \(\mathbb{R}^{\mathrm{d}}\) with (typically) exponentially decaying tails. A boundary layer lengthscale equal to \(\frac{1}{\sqrt{\theta}}\) appears in the convergence, as can be seen in Theorem 2.2 below.

A decay rate in \(\exp \left(-\theta\left(V+\mathrm{g}_{-}\right)\right)\)can be proven by using the maximum-principle-based proof provided in [AS22] in the Coulomb case (which can be extended without too much difficulty to the Riesz case). The starting point of that argument is to exploit the Euler-Lagrange equation solved by \(\mu_{\theta}\) minimizing \(\mathcal{E}_{\theta}\), which we now derive.

Proposition 2.19 (Characterization of the thermal equilibrium measure). Assume \(V\) is locally bounded and (A1) - (A5) hold. Let \(\theta>0\). If \(\mu_{\theta}\) is a probability measure that minimizes \(\mathcal{E}_{\theta}\), then it is a measure with a density satisfying
\[
\mu_{\theta}>0 \text { in } \mathbb{R}^{\mathrm{d}} \quad \text { a.e. }
\]
and, for \(h^{\mu_{\theta}}=\mathrm{g} * \mu_{\theta}\), we have that \(h^{\mu_{\theta}} \in L_{\text {loc }}^{1}\left(\mathbb{R}^{\mathrm{d}}\right)\) and
\[
h^{\mu_{\theta}}+V+\frac{1}{\theta} \log \mu_{\theta}=c_{\theta} \quad \text { a.e. }
\]
for some constant \(c_{\theta}\). Moreover, the density \(\mu_{\theta}\) is bounded above and locally bounded below by positive constants. If in addition \(V \in C^{2}\), then \(\mu_{\theta}\) is continuous and we can get estimates for \(\left\|\mu_{\theta}\right\|_{L^{\infty}}\) in terms of \(\Delta V\).

Remark 2.20. As we will see in the proof, the Euler-Lagrange equation (2.5.13) takes an interesting PDE form when differentiated: taking the Laplacian of (2.5.13) we obtain
\[
-\frac{1}{\theta} \Delta \log \mu_{\theta}+\mathrm{c}_{\mathrm{d}, \mathrm{~s}}(-\Delta)^{1+\frac{\mathrm{s}-\mathrm{d}}{2}} \mu_{\theta}-\Delta V=0 .
\]
This is also called the Kirkwood-Monroe equation in physics, it is an elliptic PDE for \(\log \mu_{\theta}\), with a right-hand side of lower order of differentiation. It is however not a uniformly elliptic PDE, but once written in divergence form as
\[
-\frac{1}{\theta} \operatorname{div} \frac{\nabla \mu_{\theta}}{\mu_{\theta}}=-\mathrm{c}_{\mathrm{d}, \mathrm{~s}}(-\Delta)^{1+\frac{\mathrm{s}-\mathrm{d}}{2}} \mu_{\theta}+\Delta V,
\]
once can apply regularity theory for it in the set where \(\mu_{\theta}\) has good bounds from below (which will naturally be \(\Sigma\), the support of the equilibrium measure \(\mu_{V}\) ): this is the strategy of [AS22]. One should also point out that in the Coulomb cases, rewriting it as an equation for \(u_{\theta}=\log \mu_{\theta}\), leads to the elliptic PDE
\[
-\Delta u=-\mathrm{c}_{\mathrm{d}} \theta e^{u}+\theta \Delta V,
\]
which is a generalization of the Kazhdan-Warner equation for prescribed curvature, and coincides with it if \(\Delta V\) is constant.

Proof. Step 1: definition of the potential. We first check that \(h^{\mu_{\theta}} \in L_{\text {loc }}^{1}\left(\mathbb{R}^{\mathrm{d}}\right)\). Let \(U\) be a bounded set in \(\mathbb{R}^{\mathrm{d}}\), we have
\[
\int_{U} h^{\mu_{\theta}}=\int_{\mathbb{R}^{\mathrm{d}}} \int_{U} \mathrm{~g}(x-y) d x d \mu_{\theta}(y)
\]
If \(\mathrm{s}>0\) it is then straightforward, by integrability and boundedness of g , that the right-hand side is finite. If \(\mathrm{s} \leq 0\), this follows from (2.1.1) and (2.5.6).

Step 2: positivity. It is standard that the entropy functional is finite only if \(\mu\) is a measure which is absolutely continuous with respect to the Lebesgue measure. To show that \(\mu_{\theta}>0\), we follow [RSY14] and assume by contradiction that there exists a set \(S\) of nonzero Lebesgue measure on which \(\mu_{\theta}=0\) and set
\[
\nu=\frac{\mu_{\theta}+\varepsilon \mathbf{1}_{S}}{1+\varepsilon|S|} .
\]
Let us expand out
\[
\begin{aligned}
& \mathcal{E}_{\theta}\left(\frac{\mu_{\theta}+\varepsilon \mathbf{1}_{S}}{1+\varepsilon|S|}\right)=\mathcal{E}_{\theta}\left(\mu_{\theta}\right)-\varepsilon|S|\left(\iint \mathrm{g}(x-y) d \mu_{\theta}(x) d \mu_{\theta}(y)+\int V d \mu_{\theta}+\frac{1}{\theta} \mu_{\theta} \log \mu_{\theta}\right) \\
& \quad+\varepsilon \int_{S}\left(h^{\mu_{\theta}}+V\right)+\frac{|S|}{\theta} \varepsilon \log \varepsilon+O\left(\varepsilon^{2}\right) .
\end{aligned}
\]
By Step 1, since \(S\) can be taken as bounded and \(V\) takes finite values, we have that \(\int_{S} h^{\mu_{\theta}}+V<\) \(\infty\). We deduce that
\[
\mathcal{E}_{\theta}\left(\frac{\mu_{\theta}+\varepsilon \mathbf{1}_{S}}{1+\varepsilon|S|}\right) \leq \mathcal{E}_{\theta}\left(\mu_{\theta}\right)+C \varepsilon+\frac{|S|}{\theta} \varepsilon \log \varepsilon,
\]
a contradiction with the minimality of \(\mu_{\theta}\) if \(|S|>0\) when \(\varepsilon\) is chosen small enough.
Step 3: Euler-Lagrange equation. For every smooth compactly supported function \(f\) such that \(\int f d \mu_{\theta}=0\) and \(t \in \mathbb{R}\) with \(|t|\) sufficiently small, \((1+t f) \mu_{\theta}\) is a probability measure and we may expand
\[
\mathcal{E}_{\theta}\left(\mu_{\theta}\right) \leq \mathcal{E}_{\theta}\left((1+t f) \mu_{\theta}\right)
\]
to find
\[
t \int_{\mathbb{R}^{\mathrm{d}}}\left(h^{\mu_{\theta}}+V+\frac{1}{\beta} \log \mu_{\theta}\right) f d \mu_{\theta}+O\left(t^{2}\right) \geq 0
\]
where \(h^{\mu_{\theta}}\) may take infinite values. Since this is true for all small enough \(|t|\) and any smooth \(f\) with \(\int f d \mu_{\theta}=0\), and since \(\mu_{\theta}>0\) almost everywhere, it follows that (2.5.13) holds almost everywhere, for some constant \(c_{\theta}\).

Step 4: Boundedness from above and below. First, we claim that \(h^{\mu_{\theta}}+V\) is bounded below in \(\mathbb{R}^{d}\). Indeed, we may write
\[
h^{\mu_{\theta}}(x)+V(x)=\int_{\mathbb{R}^{\mathrm{d}}}\left(\mathrm{~g}(x-y)-\mathrm{g}_{-}(x)\right) d \mu_{\theta}(y)+\mathrm{g}_{-}(x)+V(x) .
\]
On the one hand \(\mathrm{g}_{-}+V\) is bounded below by (A2) and definition of g . On the other hand, using (2.1.1) we have
\[
\int_{\mathbb{R}^{\mathrm{d}}}\left(\mathrm{~g}(x-y)-\mathrm{g}_{-}(x)\right) d \mu_{\theta}(y) \geq \int_{\mathbb{R}^{\mathrm{d}}}\left(\mathrm{~g}(x) \wedge \mathrm{g}(y) \mathbf{1}_{\mathrm{s}=0}+(\mathrm{g}(x)+\mathrm{g}(y)) \mathbf{1}_{\mathrm{s}<0}-C-\mathrm{g}_{-}(x)\right) d \mu_{\theta}(y) .
\]
In the case \(\mathrm{s}=0\) we deduce that
\[
\int_{\mathbb{R}^{\mathrm{d}}}\left(\mathrm{~g}(x-y)-\mathrm{g}_{-}(x)\right) d \mu_{\theta}(y) \geq \int_{|y| \geq|x|}\left(\mathrm{g}(y)-\mathrm{g}_{-}(x)-C\right) d \mu_{\theta}(y) \geq \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~g}_{-}(y) d \mu_{\theta}(y)-C,
\]
and the right-hand side is bounded below in view of (2.5.6). In the case \(\mathrm{s}<0\), we find instead
\[
\int_{\mathbb{R}^{d}}\left(\mathrm{~g}(x-y)-\mathrm{g}_{-}(x)\right) d \mu_{\theta}(y) \geq \int_{\mathbb{R}^{d}}(\mathrm{~g}(y)-C) d \mu_{\theta}(y) \geq \int_{\mathbb{R}^{d}} \mathrm{~g}_{-}(y) d \mu_{\theta}(y)-C,
\]
and we conclude again by (2.5.6).

From the fact that \(h^{\mu_{\theta}}+V\) is bounded below and (2.5.13) it follows that \(\log \mu_{\theta}\), hence \(\mu_{\theta}\) is bounded above.

Next, we argue that \(h^{\mu_{\theta}}\) is bounded above. Using that \(\mu_{\theta}\) is bounded above, we may write
\[
\begin{aligned}
& h^{\mu_{\theta}}(x)=\int_{y \in B(x, 1)} \mathrm{g}(x-y) d \mu_{\theta}(y)+\int_{y \notin B(x, 1)} \mathrm{g}(x-y) d \mu_{\theta}(y) \\
& \leq\left\|\mu_{\theta}\right\|_{L^{\infty}\left(\mathbb{R}^{\mathrm{d}}\right)} \int_{y \in B(0,1)} \mathrm{g}(y) d y+\int_{y \notin B(x, 1)} \mathrm{g}_{+}(x-y) d \mu_{\theta}(y) \leq C\left\|\mu_{\theta}\right\|_{L^{\infty}\left(\mathbb{R}^{\mathrm{d}}\right)}+\frac{1}{\mathrm{~s}} \mathbf{1}_{\mathrm{s}>0} \int d \mu_{\theta}
\end{aligned}
\]
where we used that \(\mathbf{g}_{+}(x) \leq 1 / \mathbf{s} \mathbf{1}_{\mathbf{s}>0}\) for \(|x| \geq 1\) and g is integrable near the origin. We thus deduce that \(h^{\mu_{\theta}}+V\) is locally bounded above, hence in view of (2.5.13), \(\mu_{\theta}\) is locally bounded below.

Step 5: Continuity and upper bound. Here we give a sketch of how to deduce continuity of \(\mu_{\theta}\) and estimates for its maximum. If \(V\) has bounded second derivatives, we can take the Laplacian of (2.5.13) to find (2.5.14), and once we have shown that \(\mu_{\theta}\) is locally bounded above and below by positive constants, we may rewrite it as (2.5.15), a uniformly elliptic equation in divergence for \(\mu_{\theta}\). By standard elliptic regularity theory (for instance [GT01]) in the Coulomb case \(\mathrm{s}=\mathrm{d}-2\), or by fractional elliptic regularity theory otherwise, using that \(\mathrm{s}<\mathrm{d}\), we deduce that \(\mu_{\theta}\) is as regular as \(V\), in particular \(\mu_{\theta}\) is continuous.

Once \(\mu_{\theta}\) is continuous, let \(x_{0} \in B_{R}\) be a point where it achieves its maximum \(m_{\theta}\), evaluating (2.5.14) at \(x_{0}\), we obtain
\[
0 \geq \frac{1}{\theta} \Delta \log \mu_{\theta}\left(x_{0}\right)=\mathrm{c}_{\mathrm{d}, \mathrm{~s}}(-\Delta)^{1-\frac{\mathrm{d}-\mathrm{s}}{2}} \mu_{\theta}\left(x_{0}\right)-\Delta V\left(x_{0}\right) \geq C_{\mathrm{d}, \mathrm{~s}} m_{\theta}^{\frac{\mathrm{d}+2-(\mathrm{d}-\mathrm{s})}{\mathrm{d}}}-\max _{B_{R}} \Delta V
\]
by Constantin-Vicol's "nonlinear maximum principle" [CV12], hence we deduce an upper bound for \(m_{\theta}\) in terms of \(\Delta V\). \(\square\)

We now review the results obtained in [AS22] on the Coulomb \(\mathrm{d} \geq 2\) case (which extend without too much trouble to \(\mathrm{d}=1\) ). They were proven under additional assumptions.

We assume that (A1)-(A3) hold so that \(\mu_{V}\) exists. We assume in addition \(\partial \Sigma \in C^{1,1}\), where we recall \(\Sigma\) is the support of \(\mu_{V}\), and
\[
V \in C^{2},
\]
\[
\begin{cases}\int_{|x| \geq 1} \exp \left(-\frac{\theta}{2} V(x)\right) d x<\infty & \text { if } \mathrm{d} \geq 3 \\ \int_{|x| \geq 1}\left(\exp \left(-\frac{\theta}{2}(V(x)-\log |x|)\right)+\exp (-\theta(V(x)-\log |x|))|x| \log ^{2}|x|\right) d x<\infty & \text { if } \mathrm{d}=2\end{cases}
\]
\[
\Delta V \geq \alpha>0 \quad \text { in a neighborhood of } \Sigma .
\]
This last assumption (2.5.20) is placed to use standard results on the obstacle problem [Caf98] that ensure that
\[
\zeta(x) \geq \alpha \operatorname{dist}(x, \Sigma)^{2} \quad \text { in a neighborhood of } \Sigma,
\]
with \(\zeta\) the function of (2.1.12), and a corresponding upper bound also holds. In particular it implies that \(\omega=\Sigma\), i.e. the contact set and the droplet coincide. We now assume in addition that
\[
\zeta(x) \geq \alpha \min \left(\operatorname{dist}(x, \Sigma)^{2}, 1\right),
\]
which amounts, up to changing the constant \(\alpha>0\) if necessary, to assume that the solution to the obstacle problem never gets very close to the obstacle, outside of \(\Sigma\).

Under assumption (2.5.22), the convergence of \(\mu_{\theta}\) to \(\mu_{V}\) is shown to have a boundary layer of lengthscale \(\theta^{-\frac{1}{2}}\) near \(\partial \Sigma\) where \(\mu_{V}\) is generally discontinuous. This is what we consider as the lengthscale for macroscopic rigidity.

Theorem 2.2 (Convergence of \(\mu_{\theta}\) to \(\mu_{V}\), see [AS22]). Let \(\mathrm{d} \geq 2\) and \(\mathrm{s}=\mathrm{d}-2\). Assume (A1)-(A4) and (2.5.18)-(2.5.22). Then (2.0.3) has a unique minimizer \(\mu_{\theta}\). Moreover, there exists \(C(V, \mathrm{~d})>0\) such that, for every \(x \in \mathbb{R}^{\mathrm{d}}\) and \(\theta \in(2, \infty)\), we have
\[
\begin{gathered}
0<\mu_{\theta}(x) \leq \begin{cases}\min (C, C \exp (-\theta(V(x)-C)) & \text { if } \mathrm{d} \geq 3 \\
\min (C, C \exp (-\theta(V(x)-\log |x|-C)) & \text { if } \mathrm{d}=2\end{cases} \\
\mu_{\theta}(x)>\frac{1}{C}>0 \quad \text { for } x \in \Sigma,
\end{gathered}
\]
\[
\exp \left(-\frac{\theta}{C} \operatorname{dist}(x, \Sigma)^{2}-C\right) \leq \mu_{\theta}(x) \leq \exp \left(-\frac{\theta}{C} \operatorname{dist}(x, \Sigma)^{2}+C\right) \text { in a neighborhood of } \Sigma \text {, }
\]
\[
\left\|h^{\mu_{\theta}}-c_{\theta}-h^{\mu_{V}}+c_{\infty}\right\|_{L^{\infty}\left(\mathbb{R}^{d}\right)} \leq \frac{C}{\theta},
\]
where \(c_{\infty}\) is the constant in (2.1.9), and
\[
\left\|\nabla\left(h^{\mu_{V}}-h^{\mu_{\theta}}\right)\right\|_{L^{\infty}\left(\mathbb{R}^{\mathrm{d}}\right)} \leq \frac{C}{\sqrt{\theta}},
\]
\[
\mu_{\theta}\left(\Sigma^{c}\right) \leq \frac{C}{\sqrt{\theta}},
\]
and
\[
\left|\int_{\Sigma^{c}} \mu_{\theta} \log \mu_{\theta}\right| \leq \frac{C}{\sqrt{\theta}} .
\]

Let \(m\) be an integer \(\geq 2\) such that \(V \in C^{2 m, \gamma}\) for some \(\gamma \in(0,1]\) and letting \(f_{k}\) be defined iteratively by
\[
f_{0}=\frac{1}{\mathrm{c}_{\mathrm{d}}} \Delta V, \quad f_{k+1}=\frac{1}{\mathrm{c}_{\mathrm{d}}} \Delta V+\frac{1}{\theta \mathrm{c}_{\mathrm{d}}} \Delta \log f_{k},
\]
we have \(f_{k} \in C^{2(m-k-1), \gamma}(\Sigma)\) and for every even integer \(n \leq 2 m-4\) and \(0 \leq \gamma^{\prime} \leq \gamma\), if \(\theta\) is large enough depending on \(m\), we have
\[
\left\|\mu_{\theta}-f_{m-2-n / 2}\right\|_{C^{n, \gamma^{\prime}}(\Sigma)} \leq C \theta^{\frac{n+\gamma^{\prime}}{2}} \exp \left(-C \log ^{2}\left(\theta \operatorname{dist}(x, \partial \Sigma)^{2}\right)\right)+C \theta^{1+n-m+\frac{\gamma^{\prime}}{2}} .
\]

The functions \(f_{k}\) provide a sequence of improving approximations to \(\mu_{\theta}\) defined iteratively. Spelling out the iteration we easily find the expansion in powers of \(1 / \theta\)
\[
\mu_{\theta} \simeq \frac{1}{\mathrm{c}_{\mathrm{d}}} \Delta V+\frac{1}{\mathrm{c}_{\mathrm{d}} \theta} \Delta \log \frac{\Delta V}{\mathrm{c}_{\mathrm{d}}}+\frac{1}{\mathrm{c}_{\mathrm{d}} \theta^{2}} \Delta\left(\frac{\Delta \log \frac{\Delta V}{\mathrm{c}_{\mathrm{d}}}}{\Delta V}\right)+\ldots \quad \text { inside } \Sigma
\]
up to an order dictated by the regularity of \(V\) and the size of \(\theta\).

Remark 2.21. In the case \(\beta=2\) in the two-dimensional Coulomb case \(\mathrm{s}=0, \mathrm{~d}=2\), the large- \(N\) expansion of the one-point density \(\rho_{N}^{(1)}\) (as in (1.3.4)) in \(\Sigma\) is known (see [BF23] and references therein) to be
\[
\rho_{N}^{(1)}(x)=\frac{1}{\mathrm{c}_{\mathrm{d}}} \Delta V(x)+\frac{1}{\mathrm{c}_{\mathrm{d}} 2 N} \Delta \log \Delta V(x)+N^{-1} B_{2}(x)+\ldots
\]
Thus comparing with (2.5.32) shows that the thermal equilibrium measure with \(\theta=\beta N^{1-\frac{\mathrm{s}}{\mathrm{d}}}=\) \(\beta N\) provides, at least in that case, the correct next to leading order correction. In particular, the vanishing lengthscale \(\frac{1}{\sqrt{\theta}}\), which is the lengthscale of variation of \(\mu_{\theta}\) and of decay of its tails away from \(\Sigma\) (the support of \(\mu_{V}\) ), can be seen as corresponding to a lengthscale of macroscopic rigidity and localization near \(\Sigma\) for the Coulomb/Riesz gas (compare with Theorem 5.4 for the two-dimensional log case, in Section 5.3.3).

In view of (2.5.31), letting \(\hat{\Sigma}=\left\{x \in \Sigma, \operatorname{dist}(x, \partial \Sigma) \geq \theta^{\varepsilon-1 / 2}\right\}\) for some \(\varepsilon>0\), we have uniform bounds
\[
\forall \sigma \leq 2 m+\gamma-4, \quad\left\|\mu_{\theta}\right\|_{C^{0, \sigma}(\hat{\Sigma})} \leq C .
\]

The proof of the theorem relies on maximum principle arguments, and on observing that \(\frac{\mu_{\theta}}{f_{k}}-1\) solves a divergence form equation which is uniformly elliptic inside \(\Sigma\) then applying regularity theory for elliptic PDE.

\section*{CHAPTER 3}

\section*{The leading order behavior}

In this chapter, building on the results of the previous chapter we study the leading order or "mean-field" behavior of the Coulomb or Riesz gas energy (1.1.1) with g given by (2.0.1), and apply it to (1.1.5). The results are quite standard and in large part adapted from the literature. However, we try to give here a self-contained and general treatment, since results are a bit scattered between the potential theory literature, the probability and statistical mechanics literature and the analysis literature, and not all situations seem to be systematically covered.

The beginning of this chapter is devoted to the analysis of \(\mathcal{H}_{N}\) only, via \(\Gamma\)-convergence, leading to the mean-field description of its minimizers and their convergence to the equilibrium measure. Then, in Section 3.2.1 we apply these results to the statistical mechanics model, i.e. to characterizing the states with nonzero temperature under the law (1.1.5). This is done again in terms of the equilibrium or thermal equilibrium measure, and via a large deviations principle (LDP). We have tried to present the most general LDP result, handling all temperature regimes and all interactions \(\mathrm{d}-2 \leq \mathrm{s}<\mathrm{d}\) at once, under a minimal set of assumptions.

\subsection*{3.1. The case of zero temperature}

The energy \(\mathcal{H}_{N}\) is the sum of an interaction term \(\sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)\) and a potential term \(N \sum_{i=1}^{N} V\left(x_{i}\right)\). The first term pushes the points to repel and potentially escape to infinity, while the second one confines them. The sum of pairwise interactions is expected to scale like the number of pairs of points, i.e. \(N^{2}\), while the sum of the potential terms is expected to scale like \(N\) times the number of points, i.e. \(N^{2}\) again. The factor \(N\) in front of \(V\) in (1.1.1) is thus precisely so that the opposing effects of the repulsion and of the confinement balance each other. This is called the "mean-field scaling". It is the scaling in which the force acting on each particle is given in terms of the average field generated by the other particles. For general reference on mean-field theory, see statistical mechanics textbooks such as [Hua63].
3.1.1. \(\Gamma\)-convergence : general definition. The result we want to show about the leading order behavior of \(\mathcal{H}_{N}\) can be formalized in terms of the notion of \(\Gamma\)-convergence, in the sense of De Giorgi (see [Bra02] for an introduction, or [DM93] for an advanced reference). It is a notion of convergence for functions (or functionals) which ensures that minimizers tend to minimizers. This notion is popular in the calculus of variations literature and very used in the analysis of sharp-interface and fracture models, dimension reduction for variational problems, homogenization, evolution problems, etc [Bra02,Bra14]. Using this formalism here is convenient but not essential.

Let us first give the basic definitions.
Definition 3.1 ( \(\Gamma\)-convergence). We say that a sequence \(\left\{F_{N}\right\}_{N}\) of functions on a metric space \(X \Gamma\)-converges to a function \(F: X \rightarrow(-\infty,+\infty]\) if the following two inequalities hold :
\begin{itemize}
\item[(1)] \((\Gamma-\liminf )\) If \(x_{N} \rightarrow x\) in \(X\), then \(\liminf _{N \rightarrow+\infty} F_{N}\left(x_{N}\right) \geq F(x)\).
\item[(2)] ( \(\Gamma\)-lim sup) For all \(x\) in \(X\), there is a sequence \(\left\{x_{N}\right\}_{N}\) in \(X\) such that \(x_{N} \rightarrow x\) and \(\limsup _{N \rightarrow+\infty} F_{N}\left(x_{N}\right) \leq F(x)\). Such a sequence is called a recovery sequence.
\end{itemize}

The second inequality is saying that the first one is sharp, since it implies that there is a particular sequence \(x_{N} \rightarrow x\) for which the equality \(\lim _{N \rightarrow+\infty} F_{N}\left(x_{N}\right)=F(x)\) holds.

Remark 3.2. (1) In practice a compactness assumption is generally needed and sometimes added in the definition, requiring that if \(\left\{F_{N}\left(x_{N}\right)\right\}_{N}\) is bounded, then \(\left\{x_{N}\right\}_{N}\) has a convergent subsequence. A similar compactness requirement also appears in the definition of a good rate function in large deviations theory (see Definition 3.8 below).
\begin{itemize}
\item[(2)] The first inequality is usually proven by functional analysis methods, without making any "ansatz" on the precise form of \(x_{N}\), whereas the second one is usually obtained by an explicit construction, during which one constructs "by hand" the recovery sequence such that \(F_{N}\left(x_{N}\right)\) has asymptotically less energy than \(F(x)\). Note also that by a diagonal argument, one may often reduce to constructing a recovery sequence for a dense subset of \(x\) 's.
\item[(3)] A \(\Gamma\)-limit is always lower semi-continuous. (In particular, a function which is not l.s.c. is a bad candidate for being a \(\Gamma\)-limit.) Thus, a functional is not always its own \(\Gamma\)-limit : in general \(\Gamma-\lim F=\bar{F}\) where \(\bar{F}\) is the l.s.c. envelope of \(F\).
\item[(4)] The notion of \(\Gamma\)-convergence can be generalized to the situation where \(F_{N}\) and \(F\) are not defined on the same space. One may instead refer to a sense of convergence of \(x_{N}\) to \(x\) which is defined via the convergence of any specific function of \(x_{N}\) to \(x\), which may be a nonlinear function of \(x_{N}\), cf. [SS04,JS09] for instances of this.
\end{itemize}

We now state the most important property of \(\Gamma\)-convergence : \(\Gamma\)-convergence sends minimizers to minimizers.

Proposition 3.3 (Minimizers converge to minimizers under \(\Gamma\)-convergence). Assume \(F_{N} \Gamma\)-converges to \(F\) in the sense of Definition 3.1. If for every \(N, x_{N}\) minimizes \(F_{N}\), and if the sequence \(\left\{x_{N}\right\}_{N}\) converges to some \(x\) in \(X\), then \(x\) minimizes \(F\), and moreover, \(\lim _{N \rightarrow+\infty} \min _{X} F_{N}=\min _{X} F\).

Proof. Let \(y \in X\). By the \(\Gamma\)-lim sup inequality, there is a recovery sequence \(\left\{y_{N}\right\}_{N}\) converging to \(y\) such that \(F(y) \geq \limsup _{N \rightarrow+\infty} F_{N}\left(y_{N}\right)\). By minimality of \(x_{N}\), we have \(F_{N}\left(y_{N}\right) \geq\) \(F_{N}\left(x_{N}\right)\) for all \(N\) and by the \(\Gamma\)-lim inf inequality it follows that \(\liminf _{N \rightarrow+\infty} F_{N}\left(x_{N}\right) \geq F(x)\), hence \(F(y) \geq F(x)\). Since this is true for every \(y\) in \(X\), it proves that \(x\) is a minimizer of \(F\). The relation \(\lim _{N \rightarrow+\infty} \min F_{N}=\min F\) follows from the previous chain of inequalities applied with \(y=x\). \(\square\)

Remark 3.4. An additional compactness assumption as in Remark 3.2 ensures that if \(\left\{\min F_{N}\right\}_{N}\) is bounded then a sequence \(\left\{x_{N}\right\}_{N}\) of minimizers has a limit, up to extraction. That limit must then be a minimizer of \(F\). If moreover it happens that \(F\) has a unique minimizer, then the whole sequence \(\left\{x_{N}\right\}_{N}\) must converge to it.
3.1.2. \(\Gamma\)-convergence of the Coulomb gas energy. The example of \(\Gamma\)-convergence of interest to us here concerns the sequence of functions \(\left\{\frac{1}{N^{2}} \mathcal{H}_{N}\right\}_{N}\) defined as in (1.1.1). The space \(\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\) of Borel probability measures on \(\mathbb{R}^{\mathrm{d}}\) endowed with the topology of weak convergence (i.e. that of the dual of bounded continuous functions in \(\mathbb{R}^{\mathrm{d}}\) ), which is metrizable,
will play the role of the metric space \(X\) above. We may view \(\mathcal{H}_{N}\) as being defined on \(\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\) through the map
\[
i_{N}:\left\{\begin{array}{ccc}
\left(\mathbb{R}^{\mathbf{d}}\right)^{N} & \longrightarrow & \mathcal{P}\left(\mathbb{R}^{\mathbf{d}}\right) \\
X_{N} & \mapsto & \widehat{\mu_{N}}\left[X_{N}\right]:=\frac{1}{N} \sum_{i=1}^{N} \delta_{x_{i}}
\end{array}\right.
\]
which associates to any configuration of \(N\) points the probability measure \(\widehat{\mu_{N}}\) called the empirical measure, or spectral measure in the context of random matrices. More precisely, we can extend the function \(\mathcal{H}_{N}\) into a function defined for any \(\mu\) in \(\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\) by
\[
\mathcal{H}_{N}(\mu)=\left\{\begin{array}{cl}
\mathcal{H}_{N}\left(X_{N}\right) & \text { if } \mu \text { is of the form } \frac{1}{N} \sum_{i=1}^{N} \delta_{x_{i}} \\
+\infty & \text { otherwise }
\end{array}\right.
\]
The first main result that we prove here is that the sequence \(\left\{\frac{1}{N^{2}} \mathcal{H}_{N}\right\}_{N}\) has the functional \(\mathcal{E}\) as its \(\Gamma\)-limit.

Proposition 3.5 ( \(\Gamma\)-convergence of \(\frac{1}{N^{2}} \mathcal{H}_{N}\) ). If \(V\) satisfies (A1) and (A2), the sequence \(\left\{\frac{1}{N^{2}} \mathcal{H}_{N}\right\}_{N}\) of functions (defined on \(\mathcal{P}\left(\mathbb{R}^{\mathbf{d}}\right)\) as above) \(\Gamma\)-converges as \(N \rightarrow+\infty\) to the function \(\mathcal{E}\) defined in (2.0.2).

A statement and a proof with \(\Gamma\)-convergence in dimension 2 for \(V\) quadratic appeared in [SS07, Proposition 11.1]. It is not difficult to adapt them to higher dimensions and more general potentials. Similar arguments are also found in the large deviations proofs of [BAG97,BAZ98,CGZ14].

The proof of the lower bound uses the same ingredients as the proof of existence of a minimizer of \(\mathcal{E}\) in the previous section. The proof of the upper bound can be obtained by constructing a recovery sequence for each measure \(\mu\) in \(\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\). By density one may reduce to measures which are in \(L^{\infty}\left(\mathbb{R}^{\mathrm{d}}\right)\), supported in a cube \(K\) and such that the density \(\mu(x)\) is bounded below by \(\alpha>0\) in \(K\), one then cuts cubes into subcubes of size \(\ell, N^{-1 / \mathrm{d}} \ll \ell \ll 1\) and places the appropriate number of well distributed points in each subcube \(K_{i}\) in such a way that the difference between \(N \mu\left(K_{i}\right)\) and the number of points places does not exceed 1, so that \(\widehat{\mu_{N}}\) approximates \(\mu\). The difficult part is then to show that the contribution of nearby points (or near diagonal terms in \(\mathcal{E}\) ) is not large. This proof is given in full in [Ser15, Proposition 2.1]. Here we will use instead a probabilistic argument: the result follows from the existence of a whole set of approximating configurations deriving from the proof of the LDP Theorem 3.3 below in the case with temperature.

In the whole text, when considering sequences of configurations \(\left(x_{1}, \ldots, x_{N}\right)\) we will make the slight abuse of notation that consists in neglecting the dependency of the points \(\left(x_{1}, \ldots, x_{N}\right)\) on \(N\), while one should formally write \(\left(x_{1, N}, \ldots, x_{N, N}\right)\).

Proof of Proposition 3.5. Step 1. Lower bound. From now on, we denote the diagonal of \(\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}\) by △ and its complement by \(\triangle^{c}\).
We need to prove that if \(\frac{1}{N} \sum_{i=1}^{N} \delta_{x_{i}} \rightarrow \mu \in \mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\), then
\[
\liminf _{N \rightarrow+\infty} \frac{1}{N^{2}} \mathcal{H}_{N}\left(X_{N}\right) \geq \mathcal{E}(\mu) .
\]
Letting \(\widehat{\mu_{N}}\) denote the empirical measure \(\frac{1}{N} \sum_{i=1}^{N} \delta_{x_{i}}\), we may write
\[
\frac{1}{N^{2}} \mathcal{H}_{N}\left(\widehat{\mu_{N}}\right)=\frac{1}{2} \iint_{\triangle^{c}} \mathrm{~g}(x-y) d \widehat{\mu_{N}}(x) d \widehat{\mu_{N}}(y)+\int V(x) d \widehat{\mu_{N}}(x) .
\]

In order to handle the singularity of g, as in the proof of Lemma 2.4, let us truncate the singularity of g by writing
\[
\iint_{\triangle^{c}} \mathrm{~g}(x-y) d \widehat{\mu_{N}}(x) d \widehat{\mu_{N}}(y) \geq \iint(\mathrm{g}(x-y) \wedge M) d \widehat{\mu_{N}}(x) d \widehat{\mu_{N}}(y)-\frac{M}{N}
\]
where \(M>0\) and \(\wedge\) still denotes the minimum of two numbers. Indeed one has \(\widehat{\mu_{N}} \otimes \widehat{\mu_{N}}(\triangle)=\) \(\frac{1}{N}\) as soon as the points of the configuration \(\left(x_{1}, \ldots, x_{N}\right)\) are simple (i.e. \(x_{i} \neq x_{j}\) for \(i \neq j\) ). We may then write that
\[
\frac{1}{N^{2}} \mathcal{H}_{N}\left(X_{N}\right) \geq \frac{1}{2} \iint(\mathrm{~g}(x-y) \wedge M+V(x)+V(y)) d \widehat{\mu_{N}}(x) d \widehat{\mu_{N}}(y)-\frac{M}{N} .
\]

The function \((x, y) \mapsto \mathrm{g}(x-y) \wedge M\) is continuous hence the function \((x, y) \mapsto \mathrm{g}(x-y) \wedge\) \(M+V(x)+V(y)\) is l.s.c. Moreover, it is bounded below arguing as in Remark 2.3, and by taking the limit of (3.1.5) as \(N \rightarrow+\infty\) one gets, by weak convergence of \(\widehat{\mu_{N}}\) to \(\mu\) (hence of \(\widehat{\mu_{N}} \otimes \widehat{\mu_{N}}\) to \(\mu \otimes \mu\) ) that for every \(M>0\)
\[
\begin{aligned}
\liminf _{N \rightarrow+\infty} & \frac{1}{2} \iint_{\triangle^{c}}(\mathrm{~g}(x-y)+V(x)+V(y)) d \widehat{\mu_{N}}(x) d \widehat{\mu_{N}}(y) \\
& \geq \frac{1}{2} \iint(\mathrm{~g}(x-y) \wedge M+V(x)+V(y)) d \mu(x) d \mu(y)
\end{aligned}
\]

By the monotone convergence theorem, the (possibly infinite) limit of the right-hand side as \(M \rightarrow+\infty\) exists and equals \(\iint(\mathrm{g}(x-y)+V(x)+V(y)) d \mu(x) d \mu(y)\). Combining with (3.1.5), this concludes the proof of the \(\Gamma\)-lim inf convergence.

Step 2. Upper bound. Let \(\mu\) be a probability density such that \(\mathcal{E}(\mu)<+\infty\). As mentioned in Remark 3.2 it suffices to prove the upper bound inequality for a dense subset of probability measures. We may thus assume, without loss of generality, that \(\mu\) has compact support. Let us then evaluate
\[
\begin{aligned}
& \frac{1}{N^{2}} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \mathcal{H}_{N}\left(X_{N}\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right) \\
& =\frac{1}{N^{2}}\left(\frac{1}{2} \sum_{i \neq j} \iint_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \mathrm{~g}\left(x_{i}-x_{j}\right) d \mu^{\otimes N}\left(X_{N}\right)+N \sum_{i=1}^{N} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} V\left(x_{i}\right) d \mu^{\otimes N}\left(X_{N}\right)\right) \\
& =\frac{1}{N^{2}}\left(\frac{N(N-1)}{2} \iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)+N^{2} \int_{\mathbb{R}^{\mathrm{d}}} V d \mu\right) \\
& =\mathcal{E}(\mu)-\frac{1}{2 N} \iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d \mu(x) d \mu(y) \\
& \leq \mathcal{E}(\mu)-\frac{1}{2 N} \iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}-(x-y) d \mu(x) d \mu(y)
\end{aligned}
\]
Using the definition of g, (2.1.1) and the fact that \(\mu\) is compactly supported, we find that \(\iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{g}_{-}(x-y) d \mu(x) d \mu(y)>-\infty\). It follows that, \(\widehat{\mu_{N}}\) denoting the empirical measure of
\(X_{N}\), for any \(\varepsilon>0\),
\[
\begin{aligned}
\frac{1}{N^{2}} \int_{\widehat{\mu_{N}} \in B(\mu, \varepsilon)} \mathcal{H}_{N}\left(X_{N}\right) d \mu\left(x_{1}\right) & \ldots d \mu\left(x_{N}\right) \\
& \leq \mathcal{E}(\mu)+\frac{C}{N}-\frac{1}{N^{2}} \int_{\widehat{\mu_{N}} \notin B(\mu, \varepsilon)} \mathcal{H}_{N}\left(X_{N}\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right),
\end{aligned}
\]
where \(C>0\) depends on \(\mu\). Since \(\mathcal{H}_{N} \geq-C N^{2}\) as a consequence of the \(\Gamma\)-liminf and the fact that \(\inf \mathcal{E}>-\infty\) as seen in Lemma 2.4, we may bound
\[
-\frac{1}{N^{2}} \int_{\widehat{\mu_{N}} \notin B(\mu, \varepsilon)} \mathcal{H}_{N}\left(X_{N}\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right) \leq C \int_{\widehat{\mu_{N}} \notin B(\mu, \varepsilon)} d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right)
\]
while, by the law of large numbers,
\[
\int_{\widehat{\mu_{N}} \notin B(\mu, \varepsilon)} d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right)=o_{N}(1)
\]
Assembling all these relations, we have obtained that for any \(\varepsilon>0\)
\[
\frac{1}{N^{2}} \int_{\widehat{\mu_{N}} \in B(\mu, \varepsilon)} \mathcal{H}_{N}\left(X_{N}\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right) \leq \mathcal{E}(\mu)+o_{N}(1)
\]
Thus we may build a sequence of points such that \(\widehat{\mu_{N}} \rightarrow \mu\) as \(N \rightarrow \infty\) and
\[
\limsup _{N \rightarrow \infty} \frac{1}{N^{2}} \mathcal{H}_{N}\left(X_{N}\right) \leq \mathcal{E}(\mu)
\]
as desired. \(\square\)

Remark 3.6. Again we do not really need that g is a Coulombic (or Riesz) kernel, rather we only used (A1)-(A2) and the facts that g locally bounded below, locally integrable and l.s.c. away from the origin.

We next derive the consequence of the \(\Gamma\)-convergence Proposition 3.5 given by Proposition 3.3. In order to do so, we must prove the compactness of sequences with suitably bounded energy, as in Remark 3.4.

Lemma 3.7. Assume that \(V\) satisfies (A1)-(A2). Let \(\left\{X_{N}\right\}_{N}\) be a sequence of configurations in \(\left(\mathbb{R}^{\mathbf{d}}\right)^{N}\), and let \(\left\{\widehat{\mu_{N}}\right\}_{N}\) be the associated empirical measures. Assume \(\left\{\frac{1}{N^{2}} \mathcal{H}_{N}\left(\widehat{\mu_{N}}\right)\right\}_{N}\) is a bounded sequence. Then the sequence \(\left\{\widehat{\mu_{N}}\right\}_{N}\) is tight, and as \(N \rightarrow \infty\), it converges weakly in \(\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\) (up to extraction of a subsequence) to some probability measure \(\mu\).

Proof. The proof is completely analogous to that of Lemma 2.4. First, by assumption, there exists a constant \(C_{1}\) independent of \(N\) such that \(\mathcal{H}_{N}\left(X_{N}\right) \leq C_{1} N^{2}\), and in view of (3.1.3)-(3.1.5) we may write, for every \(M>0\),
\[
\begin{aligned}
C_{1} \geq \frac{1}{2} \iint(\mathrm{~g}(x-y) & \wedge M) d \widehat{\mu_{N}}(x) d \widehat{\mu_{N}}(y)-\frac{M}{N}+\int V d \widehat{\mu_{N}} \\
& =\frac{1}{2} \iint(\mathrm{~g}(x-y) \wedge M+V(x)+V(y)) d \widehat{\mu_{N}}(x) d \widehat{\mu_{N}}(y)-\frac{M}{N} .
\end{aligned}
\]
Using Remark 2.3, and arguing as in Lemma 2.4, we get the tightness. \(\square\)

To conclude, we will make the assumptions on \(V\) that ensure both the \(\Gamma\)-convergence result Proposition 3.5 and the existence result Theorem 2.1.

Theorem 3.1 (Convergence of minimizers and minima of \(\mathcal{H}_{N}\) ). Assume that \(V\) satisfies (A1)-(A3). Assume that for each \(N, X_{N}\) is a minimizer of \(\mathcal{H}_{N}\). Then, as \(N \rightarrow \infty\) we have
\[
\frac{1}{N} \sum_{i=1}^{N} \delta_{x_{i}} \rightarrow \mu_{V} \text { in the weak sense of probability measures }
\]
where \(\mu_{V}\) is the unique minimizer of \(\mathcal{E}\) as in Theorem 2.1, and
\[
\lim _{N \rightarrow+\infty} \frac{\mathcal{H}_{N}\left(X_{N}\right)}{N^{2}}=\mathcal{E}\left(\mu_{V}\right) .
\]

Proof. Applying the \(\Gamma\)-limsup part of the definition of \(\Gamma\)-convergence, for example to \(\mu_{V}\), ensures that \(\limsup _{N \rightarrow+\infty} \frac{1}{N^{2}} \min \mathcal{H}_{N}\) is bounded above (by \(\mathcal{E}\left(\mu_{V}\right)\) ), hence in particular sequences of minimizers of \(\mathcal{H}_{N}\) satisfy the assumptions of Lemma 3.7. It follows that, up to a subsequence, we have \(\widehat{\mu_{N}} \rightarrow \mu\) for some \(\mu \in \mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\). By Propositions 3.5 and 3.3, \(\mu\) must minimize \(\mathcal{E}\), hence, in view of Theorem 2.1, it must be equal to \(\mu_{V}\). This implies that the convergence must hold along the whole sequence. We also get (3.1.8) from Proposition 3.3. □

In the language of statistical mechanics or mean field theory, this result gives the meanfield behavior or average behavior of ground states, and the functional \(\mathcal{E}\) is called the meanfield energy functional. It tells us that points are macroscopically distributed according to the probability law \(\mu_{V}\) as their number tends to \(\infty\), and we have the leading order asymptotic expansion of the ground state energy
\[
\min \mathcal{H}_{N} \sim N^{2} \min \mathcal{E} \quad \text { as } N \rightarrow \infty .
\]
This is not very precise as it does not give information on the behavior at smaller scales and the patterns followed by the points. Understanding this and going beyond the leading order description is the object of the following chapters.

\subsection*{3.2. The case with temperature: Large Deviations Principle}

At this point, we have understood the mean-field behavior of ground states of the Coulomb/Riesz gas. In this section, we turn for the first time to states with temperature and derive rather easy consequences of the previous sections for the Gibbs measure (1.1.5), via the framework of large deviations which allows to characterize the probability of observing a rare event or a "non-typical" configuration.
3.2.1. Definitions. Let us first recall the basic definitions in the theory of large deviations, for more reference see the textbooks [dH00, DS89, DZ10,RAS09].

Definition 3.8 (Rate function). Let \(X\) be a metric space (or a topological space). A rate function is a l.s.c. function \(I: X \rightarrow[0,+\infty]\), it is called a good rate function if its sub-level sets \(\{x, I(x) \leq \alpha\}\) are compact (see Remark 3.2).

Definition 3.9 (Large deviations). Let \(\left\{P_{N}\right\}_{N}\) be a sequence of Borel probability measures on \(X\) and \(\left\{a_{N}\right\}_{N}\) a sequence of positive real numbers diverging to \(+\infty\). Let also \(I\) be a (good) rate function on \(X\). The sequence \(\left\{P_{N}\right\}_{N}\) is said to satisfy a large deviation principle (LDP) at speed \(a_{N}\) with (good) rate function \(I\) if for every Borel set \(E \subset X\) the following inequalities hold
\[
-\inf _{\stackrel{\circ}{E}} I \leq \liminf _{N \rightarrow+\infty} \frac{1}{a_{N}} \log P_{N}(E) \leq \limsup _{N \rightarrow+\infty} \frac{1}{a_{N}} \log P_{N}(E) \leq-\inf _{\bar{E}} I,
\]
where \(\stackrel{\circ}{E}\) (resp. \(\bar{E}\) ) denotes the interior (resp. the closure) of \(E\) for the topology of \(X\).
Formally, it means that \(P_{N}(E)\) behaves roughly like \(e^{-a_{N} \inf _{E} I}\). The rate function \(I\) is the rate of exponential decay of the probability of rare events, and the events with larger probability are the ones on which \(I\) is smaller. For this to make sense, \(\inf _{X} I\) must be zero, and the LDP then asserts that all states with \(I>\inf _{X} I\) have exponentially small probability, hence they are rare events and this quantifies their probability.

Definition 3.10 (Exponential tightness). We say that the sequence \(\left\{P_{N}\right\}_{N}\) is exponentially tight (at speed \(a_{N}\) ) if for every \(\varepsilon>0\) there exists a compact set \(K_{\varepsilon}\) such that
\[
\limsup _{N \rightarrow \infty} \frac{1}{a_{N}} \log P_{N}\left(K_{\varepsilon}^{c}\right) \leq-\varepsilon .
\]

Lemma 3.11. If \(\left\{P_{N}\right\}_{N}\) is exponentially tight at speed \(a_{N}\), then to prove it satisfies a LDP at speed \(a_{N}\) with rate function \(I\) it suffices to prove the upper bound in (3.2.1) for every compact set.

The proof is immediate. A corollary it suffices to prove (3.2.1) for balls if the space \(X\) is metrized.

Corollary 3.12. If \(\left\{P_{N}\right\}_{N}\) is exponentially tight at speed \(a_{N}\) and if \(X\) is metrizable, then \(P_{N}\) satisfies a LDP at speed \(a_{N}\) with (l.s.c.) rate function \(I\) if and only if for every \(x \in X\)
\[
-I(x) \leq \liminf _{\varepsilon \rightarrow 0} \liminf _{N \rightarrow \infty} \frac{1}{a_{N}} \log P_{N}(B(x, \varepsilon)) \leq \lim \sup _{\varepsilon \rightarrow 0} \limsup _{N \rightarrow \infty} \frac{1}{a_{N}} \log P_{N}(B(x, \varepsilon)) \leq-I(x) .
\]

This is a consequence of the fact that a compact set can be covered by a finite number of balls and also that a sum of exponentials is dominated by the one with the largest exponent (as in the Laplace or stationary phase method). This is left as an exercise (see also Definitions 2.18, 2.19 in [RAS09] and comments around them.)

Remark 3.13. At first sight, Definition 3.9 looks very close to the \(\Gamma\)-convergence
\[
\frac{\log p_{N}}{a_{N}} \stackrel{\Gamma}{\rightarrow}-I
\]
where \(p_{N}\) is the density of the measure \(P_{N}\). However, in general there is no equivalence between the two concepts. For example, in order to estimate the quantity
\[
\log P_{N}(E)=\log \int_{E} p_{N}(x) d x
\]
it is not sufficient to know the asymptotics of \(p_{N}\), one also needs to know the size of the volume element \(\int_{E} d x\), which plays a large role in large deviations and usually comes up as an entropy term in the rate function. There are however some rigorous connections between \(\Gamma\)-convergence and LDP (see [Mar18]).
3.2.2. Heuristics for the LDP of the Riesz gas. We now want to specialize to the Coulomb/Riesz gas ensemble (1.1.5). First, pushing \(\mathbb{P}_{N, \beta}\) forward by the map \(i_{N}\) of (3.1.1), we may view it as a probability measure on \(\mathcal{P}\left(\mathbb{R}^{d}\right)\).

To explain what LDP we can expect for it, let us start by recalling the Gibbs variational principle which states that a Gibbs measure minimizes the sum of the average energy and the entropy times the temperature, and whose proof is immediate.

Lemma 3.14 (Gibbs variational principle). Let \(d P_{\beta}(x)=\frac{1}{Z} \exp (-\beta F(x)) d \lambda(x)\) be a probability measure on a space \(X\), where \(\lambda\) is a reference measure on \(X\). Then \(P_{\beta}\) achieves
\[
\min _{P \in \mathcal{P}(X)} \int F(x) d P(x)+\frac{1}{\beta} \int d P(x) \log \frac{d P(x)}{d \lambda(x)}
\]
and the minimum is equal to \(-\frac{1}{\beta} \log Z\).
This principle can be applied directly to \(\mathbb{P}_{N, \beta}\) with \(\lambda\) the Lebesgue measure on \(\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\) and indicates that as \(N \rightarrow \infty\) the Gibbs measure concentrates on states that minimize the sum of a limit energy and an entropy.

Making this more rigorous is done via Large Deviations theory, using Sanov's theorem (see for instance [DZ10,DE97]), which we now recall in the version appropriate to our context.

Theorem 3.2 (Sanov). Assume \(X_{1}, \ldots, X_{N}\) are i.i.d. random variables with values in \(\mathbb{R}^{\mathrm{d}}\) defined on a Polish probability space \((X, \mathbb{P})\), with law \(\rho\), i.e. \(\mathbb{P}\left(X_{i} \in A\right)=\rho(A)\). Then, setting
\[
P_{N}(A)=\mathbb{P}\left(\frac{1}{N} \sum_{i=1}^{N} \delta_{X_{i}} \in A\right)
\]
for every \(A \subset \mathcal{P}(X),\left\{P_{N}\right\}_{N}\) satisfies a LDP at speed \(N\) with good rate function
\[
\operatorname{ent}[\mu \mid \rho]= \begin{cases}\int_{\mathbb{R}^{d}} \mu \log \frac{\mu}{\rho} & \text { if } \mu \ll \rho \\ +\infty & \text { otherwise }\end{cases}
\]

Here, \(\operatorname{ent}[\mu \mid \rho]\) is called the relative entropy of \(\mu\) with respect to \(\rho\). Informally, Sanov's theorem states that
\[
\mathbb{P}\left(\frac{1}{N} \sum_{i=1}^{N} \delta_{X_{i}} \simeq \mu\right) \simeq \exp \left(-N \int \mu \log \frac{\mu}{\rho}\right)
\]
if \(\mathbb{P}\) has law \(\rho\).
Let us now think of \(\mathbb{P}\) as corresponding to the normalized Lebesgue measure in the set \(\Sigma\), support of the equilibrium measure \(\mu_{V}\) and the \(X_{i}\) as the points \(x_{i}\). Then the right-hand side is just a multiple of the regular entropy. This would be the governing function in the case of \(\beta \rightarrow 0\) where the interaction between the particles disappear and they just become Poissonian (or Bernoulli). In the case with \(\beta\) nonzero, then the result of Proposition 3.5 says that \(H_{N} \simeq N^{2} \mathcal{E}\). If \(H_{N}\) were continuous one could conclude directly by "tilting" or "Varadhan's lemma" that
\[
\mathbb{P}_{N, \beta}\left(\widehat{\mu_{N}} \simeq \mu\right) \sim \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} N^{2} \mathcal{E}(\mu)-N \int_{\mathbb{R}^{\mathrm{d}}} \mu \log \mu\right) .
\]
Thus we see that the energy is in competition with the entropy, the two will be comparable in the regime where \(\beta N^{1-\frac{s}{d}}\) is proportional to 1, the energy will dominate as soon as \(\beta N^{1-\frac{s}{d}} \gg 1\) and the entropy will dominate when \(\beta N^{1-\frac{\mathrm{s}}{\mathrm{d}}} \ll 1\). This then leads us to defining an effective temperature that we will use throughout
\[
\theta:=\beta N^{1-\frac{\mathrm{s}}{\mathrm{~d}}} .
\]
With this new notation, the quantity to minimize is thus
\[
-N\left(\theta \mathcal{E}(\mu)+\int_{\mathbb{R}^{\mathrm{d}}} \mu \log \mu\right)=-N \theta \mathcal{E}_{\theta}(\mu),
\]
with \(\mathcal{E}_{\theta}\) as in (2.0.3). This shows that its minimizer \(\mu_{\theta}\) (the thermal equilibrium measure) is an even better mean-field approximation of the empirical measure: even when \(\theta \rightarrow+\infty\) as \(N \rightarrow \infty\), it provides a corrected description to \(\mu_{V}\).
3.2.3. Large Deviations Principle for the Riesz gas. We may now state the LDP for the Gibbs measure associated to the Coulomb or Riesz gas Hamiltonian. This result was proven in the regime of \(\beta\) independent of \(N\), in [HP00] (in dimension 1), [BAG97] (in dimension 1) and [BAZ98] (in dimension 2) for the particular case of a quadratic potential (and \(\beta=2\) ), see also [Ber14] for results in a more general (still determinantal) setting of multidimensional complex manifolds. The papers [CGZ14, LW20] recently treated more general singular g's and \(V\) 's, [LW20] containing a result for general \(k\)-point interactions. An LDP result for local empirical observables, in the Coulomb gas case, can be found in [PG23b].

The LDP implies as a corollary the earlier-known law of large numbers that the empirical measure converges to the equilibrium measure, as was for instance first proven in the determinantal case of random matrix ensembles in [BdMPS95].

We present here the proof for the Riesz gas in any dimension, general potential, and general \(\theta \geq 1\), which is not more difficult. We will work in the metric space \(\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\) equipped with any distance that metrizes weak convergence. The LDP is stated for the push-forward of the Gibbs measure by the map \(i_{N}\) of (3.1.1), which is a probability on \(\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\). We recall that the functionals \(\mathcal{E}\) and \(\mathcal{E}_{\theta}\) were introduced in (2.0.2) and (2.0.3).

Theorem 3.3 (Large deviations principle at leading order for the Riesz gas).
Let \(\mathbb{P}_{N, \beta}\) be as in (1.1.5) and \(\theta\) as in (3.2.4). Assume that \(V\) is finite-valued and satisfies (A1), (A2) and (A5) for \(N\) large enough.
\begin{itemize}
\item[-] Assume that \(\theta \rightarrow+\infty\) as \(N \rightarrow \infty\). Then the sequence \(\left\{i_{N} \# \mathbb{P}_{N, \beta}\right\}_{N}\) of probability measures on \(\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\) satisfies a large deviations principle at speed \(N \theta\) with good rate function \(\hat{\mathcal{E}}\) where \(\hat{\mathcal{E}}=\mathcal{E}-\min _{\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)} \mathcal{E}\). Moreover
\end{itemize}
\[
\lim _{N \rightarrow+\infty} \frac{1}{N \theta} \log Z_{N, \beta}=-\mathcal{E}\left(\mu_{V}\right)=-\min _{\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)} \mathcal{E} .
\]
\begin{itemize}
\item[-] Assume that \(\theta\) is independent of \(N\). Then the sequence \(\left\{i_{N} \# \mathbb{P}_{N, \beta}\right\}_{N}\) of probability measures on \(\mathcal{P}\left(\mathbb{R}^{\mathbf{d}}\right)\) satisfies a large deviations principle at speed \(N \theta\) with good rate function \(\hat{\mathcal{E}}_{\theta}\) where \(\hat{\mathcal{E}}_{\theta}=\mathcal{E}_{\theta}-\min _{\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)} \mathcal{E}_{\theta}\). Moreover
\end{itemize}
\[
\lim _{N \rightarrow+\infty} \frac{1}{N \theta} \log Z_{N, \beta}=-\mathcal{E}_{\theta}\left(\mu_{\theta}\right)=-\min _{\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)} \mathcal{E}_{\theta} .
\]

An analogous result for the case \(\theta \rightarrow 0\) with the entropy as a rate function also naturally holds, except that in order to state it one would have to reduce to a bounded subset.

The heuristic reading of the LDP is that
\[
\mathbb{P}_{N, \beta}(E) \approx e^{-N \theta\left(\min _{E} \mathcal{E}-\min \mathcal{E}\right)},
\]
respectively
\[
\mathbb{P}_{N, \beta}(E) \approx e^{-N \theta\left(\min _{E} \mathcal{E}_{\theta}-\min \mathcal{E}_{\theta}\right)} .
\]
As a consequence, if \(\theta \gg 1\), or equivalently \(\beta \gg N^{\frac{\mathrm{s}}{\mathrm{d}}-1}\), the only likely configurations of points (under \(\mathbb{P}_{N, \beta}\) ) are those for which the empirical measures \(\widehat{\mu_{N}}=\frac{1}{N} \sum_{i=1}^{N} \delta_{x_{i}}\) converge to \(\mu=\mu_{V}\), for otherwise \(\mathcal{E}(\mu)>\mathcal{E}\left(\mu_{V}\right)\) by uniqueness of the minimizer of \(\mathcal{E}\), and the probability decreases exponentially fast according to (3.2.7). Thus, \(\mu_{V}\) is not only the limiting distribution of
minimizers of \(\mathcal{H}_{N}\), but also the limiting distribution for all "typical" (or likely) configurations. Moreover, we can estimate the probability under \(\mathbb{P}_{N, \beta}\) of the non-typical configurations and see that it has exponential decay at speed \(\theta N\). The temperature plays no role in the rate function as long as \(\beta \gg N^{\frac{\mathrm{s}}{\mathrm{d}}-1}\).

The effect of the temperature is felt at the macroscopic scale only if \(\theta\) does not tend to \(+\infty\), i.e. \(\beta \leq C N^{\frac{\mathrm{s}}{\mathrm{d}}-1}\), which we can consider here a high temperature regime. Recall that the cases of the classic random matrix ensembles GOE, GUE and Ginibre all correspond to \(\mathrm{s}=0\) and \(\beta=1,2\), hence they all correspond to a low temperature regime from the criterion \(\beta \gg N^{\frac{\mathrm{s}}{\mathrm{d}}-1}=N^{-1}\).

Recalling the corresponding equilibrium measures were given in Example 2.12 in Chapter 2, as a consequence of Theorem 3.3, we have a proof of the law of large numbers, i.e. that the distribution of eigenvalues (more precisely the spectral or empirical measure) has to follow Wigner's semi-circle law \(\mu_{V}=\frac{1}{2 \pi} \sqrt{4-x^{2}} \mathbf{1}_{|x|<2}\) for the GUE and GOE, and the circle law \(\mu_{V}=\frac{1}{\pi} \mathbf{1}_{B_{1}}\) for the Ginibre ensemble, as a consequence of the stronger LDP result. These are the cases originally treated in [HP00,BAZ98,BAG97].

In addition, this theorem provides the leading order of the free energy.
The large deviations lower bound can be proven by showing that given a probability measure \(\mu \in \mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\), there is a sufficiently large volume of empirical measures which approach \(\mu\) and whose energy does not asymptotically exceed \(\mathcal{E}(\mu)\). This is the proof in the original papers, and can also be found in [Ser15]. Here, we present a more elegant proof based on Jensen's inequality, following [GZ19] and inspired from the works of Dupuis.

Proof. Let us introduce the same notation as in the proof of Proposition 2.16 in (2.5.2), i.e.
\[
u(x)=\exp \left(-\theta\left(V+\mathrm{g}_{-}\right)\right), \quad \bar{u}=\int_{\mathbb{R}^{\mathrm{d}}} u, \quad \rho=\frac{u}{\bar{u}} .
\]
This is well-defined by (A4). Also since (A4) holds for \(N\) large enough, in all cases there exists a \(\theta_{0}>0\) independent of \(N\) such that \(\int_{\mathbb{R}^{\mathrm{d}}} \exp \left(-\theta_{0}\left(V+\mathrm{g}_{-}\right)\right)<+\infty\) and thus we may also define
\[
u_{0}(x)=\exp \left(-\theta_{0}\left(V+\mathrm{g}_{-}\right)\right), \quad \bar{u}_{0}=\int_{\mathbb{R}^{\mathrm{d}}} u_{0}, \quad \rho_{0}=\frac{u_{0}}{\bar{u}_{0}} .
\]

Step 1: LDP lower bound. Let us consider \(\mu\) a probability measure with a density which is positive and continuous over \(\mathbb{R}^{d}\), such that for \(N\) large enough, \(\mu / \rho\) is bounded below independently of \(N\), and such that \(\int\left|\mathrm{g}_{-}\right| d \mu<\infty\).

Let us apply the Jensen-based argument. Starting from (1.1.5) and using (3.2.4), since \(\mu>0\) we may write
\[
\begin{aligned}
& 3.2 .9) \quad \mathbb{P}_{N, \beta}\left(\widehat{\mu_{N}} \in B(\mu, \varepsilon)\right) \\
& =\frac{1}{Z_{N, \beta}} \int_{\widehat{\mu_{N}} \in B(\mu, \varepsilon)} \exp \left(-\theta N^{-1} \mathcal{H}_{N}\left(X_{N}\right)-\sum_{i=1}^{N}\left(\log \frac{\mu}{\rho}\right)\left(x_{i}\right)-\sum_{i=1}^{N} \log \rho\left(x_{i}\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right) .
\end{aligned}
\]
Next we apply Jensen's inequality to the integral to obtain
\[
\begin{aligned}
& (3.2 .10) \quad \log \mathbb{P}_{N, \beta}\left(\widehat{\mu_{N}} \in B(\mu, \varepsilon)\right) \\
& \geq-\log Z_{N, \beta}+\int_{\widehat{\mu_{N}} \in B(\mu, \varepsilon)}\left(-\theta N^{-1} \mathcal{H}_{N}\left(X_{N}\right)-\sum_{i=1}^{N}\left(\log \frac{\mu}{\rho}\right)\left(x_{i}\right)-\sum_{i=1}^{N} \log \rho\left(x_{i}\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right) .
\end{aligned}
\]

We then observe that by definition of \(\mathcal{H}_{N}\),
\[
\begin{aligned}
& \int_{\widehat{\mu_{N}} \in B(\mu, \varepsilon)}\left(-\theta N^{-1} \mathcal{H}_{N}\left(X_{N}\right)-\sum_{i=1}^{N}\left(\log \frac{\mu}{\rho}\right)\left(x_{i}\right)-\sum_{i=1}^{N} \log \rho\left(x_{i}\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right) \\
& =-\theta \int_{\widehat{\mu_{N}} \in B(\mu, \varepsilon)}\left(\frac{1}{2 N} \sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)+\sum_{i=1}^{N} V\left(x_{i}\right)+\frac{1}{\theta} \sum_{i=1}^{N}\left(\log \frac{\mu}{\rho}\right)\left(x_{i}\right)+\frac{1}{\theta} \sum_{i=1}^{N} \log \rho\left(x_{i}\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right) \\
& =N \log \bar{u}-\theta \int_{\widehat{\mu_{N}} \in B(\mu, \varepsilon)}\left(\frac{1}{2 N} \sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)-\sum_{i=1}^{N} \mathrm{~g}_{-}\left(x_{i}\right)+\frac{1}{\theta} \sum_{i=1}^{N}\left(\log \frac{\mu}{\rho}\right)\left(x_{i}\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right) .
\end{aligned}
\]
We next rewrite the integral in the right-hand side as the difference between the integral over \(\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\) and the integral over \(\left\{\widehat{\mu_{N}} \notin B(\mu, \varepsilon)\right\}\). For the integral over the whole space, expanding all the terms in the sums, we find that
\[
\begin{aligned}
& -\theta \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}}\left(\frac{1}{2 N} \sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)-\sum_{i=1}^{N} \mathrm{~g}_{-}\left(x_{i}\right)+\frac{1}{\theta} \sum_{i=1}^{N}\left(\log \frac{\mu}{\rho}\right)\left(x_{i}\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right) \\
=- & \theta\left(\frac{N(N-1)}{2 N} \iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)-N \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~g}_{-} d \mu+\frac{N}{\theta} \int_{\mathbb{R}^{\mathrm{d}}} \mu \log \frac{\mu}{\rho}\right) \\
& =-\theta N \mathcal{E}_{\theta}(\mu)+\frac{\theta}{2} \iint \mathrm{~g}(x-y) d \mu(x) d \mu(y)+\theta N \int_{\mathbb{R}^{\mathrm{d}}}\left(V+\mathrm{g}_{-}\right) d \mu+N \int \mu \log \rho
\end{aligned}
\]
If \(\mathrm{s}>0\) we bound the term \(\iint \mathrm{g}(x-y) d \mu(x) d \mu(y)\) below by 0, while if \(\mathrm{s} \leq 0\), we use (2.1.1) and the assumption \(\int\left|\mathrm{g}_{-}\right| d \mu<\infty\) to bound it below by \(-N \theta \mathcal{E}_{\theta}(\mu)-C \theta\).

Using (2.1.1) we also find that
\[
\begin{aligned}
\theta \int_{\widehat{\mu_{N}} \notin B(\mu, \varepsilon)}\left(\frac{1}{2 N} \sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)-\sum_{i=1}^{N} \mathrm{~g}_{-}\left(x_{i}\right)+\frac{1}{\theta} \sum_{i=1}^{N}\left(\log \frac{\mu}{\rho}\right)\left(x_{i}\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right) \\
\quad \geq \theta \int_{\widehat{\mu_{N}} \notin B(\mu, \varepsilon)} \sum_{i=1}^{N}\left(-C+\frac{1}{\theta} \log \frac{\mu}{\rho}\right)\left(x_{i}\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right) \\
\quad \geq-C \theta N \int_{\widehat{\mu_{N}} \notin B(\mu, \varepsilon)} d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right),
\end{aligned}
\]
where we used that by assumption \(\mu / \rho\) is bounded below independently of \(N\). By the law of large numbers, we have
\[
\lim _{N \rightarrow \infty} \int_{\widehat{\mu_{N}} \notin B(\mu, \varepsilon)} d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right)=0
\]
hence the right-hand side is \(=o(N \theta)\).

Combining all the above elements, we have obtained that
\[
\begin{aligned}
& \log \mathbb{P}_{N, \beta}\left(\widehat{\mu_{N}} \in B(\mu, \varepsilon)\right) \\
& \quad \geq-\log Z_{N, \beta}-\theta N \mathcal{E}_{\theta}(\mu)+N \log \bar{u}+\theta N \int_{\mathbb{R}^{\mathrm{d}}}\left(V+\mathrm{g}_{-}\right) d \mu+N \int \mu \log \rho+o(\theta N) \\
& \quad=-\log Z_{N, \beta}-\theta N \mathcal{E}_{\theta}(\mu)+o(\theta N)
\end{aligned}
\]

We then retrace the same steps and use that \(\mu_{\theta}>0\) as proven in Proposition 2.19, as well as the result of Lemma 2.18, to rewrite
\[
Z_{N, \beta}=\int_{\left(\mathbb{R}^{d}\right)^{N}} \exp \left(-\theta N^{-1} \mathcal{H}_{N}\left(X_{N}\right)-\sum_{i=1}^{N}\left(\log \frac{\mu_{\theta}}{\rho}\right)\left(x_{i}\right)-\sum_{i=1}^{N} \log \rho\left(x_{i}\right)\right) d \mu_{\theta}\left(x_{1}\right) \ldots d \mu_{\theta}\left(x_{N}\right) .
\]
Using Jensen's inequality we obtain in lieu of (3.2.10)
\[
\log Z_{N, \beta} \geq \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}}\left(-\theta N^{-1} \mathcal{H}_{N}\left(X_{N}\right)-\sum_{i=1}^{N}\left(\log \frac{\mu_{\theta}}{\rho}\right)\left(x_{i}\right)-\sum_{i=1}^{N} \log \rho\left(x_{i}\right)\right) d \mu_{\theta}\left(x_{1}\right) \ldots d \mu_{\theta}\left(x_{N}\right) .
\]
Proceeding as above and using (3.2.11), we deduce that
\[
\log Z_{N, \beta} \geq-\theta N \mathcal{E}_{\theta}\left(\mu_{\theta}\right)+o(\theta N) .
\]

By minimality of \(\mu_{\theta}\) for \(\mathcal{E}_{\theta}\), we may also write that
\[
\mathcal{E}_{\theta}\left(\mu_{\theta}\right) \leq \mathcal{E}_{\theta}\left(\mu_{V}\right)=\mathcal{E}\left(\mu_{V}\right)+O\left(\theta^{-1}\right)
\]
hence we have obtained that if \(\theta \rightarrow+\infty\) as \(N \rightarrow \infty\),
\[
\log Z_{N, \beta} \geq-\theta N \mathcal{E}\left(\mu_{V}\right)+o(\theta N) .
\]

Step 2: large deviations upper bound. Let us start with the case \(\theta\) fixed. Let \(\mu \in \mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\) such that \(\mu / \rho\) is continuous and bounded below. By definition of \(\mathcal{H}_{N}\) and of \(\rho\), we may write
\[
\begin{aligned}
& (3.2 .15) \mathbb{P}_{N, \beta}\left(\widehat{\mu_{N}} \in B(\mu, \varepsilon)\right) \\
& \leq \frac{1}{Z_{N, \beta}} \int_{\widehat{\mu_{N}} \in B(\mu, \varepsilon)} \exp \left(-\theta\left(\frac{1}{2 N} \sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)+\sum_{i=1}^{N} V\left(x_{i}\right)+\frac{1}{\theta} \sum_{i=1}^{N} \log \mu\left(x_{i}\right)\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right) \\
& =\frac{1}{Z_{N, \beta}} \int_{\widehat{\mu_{N}} \in B(\mu, \varepsilon)} \exp \left(-\theta\left(\frac{1}{2 N} \sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)-\sum_{i=1}^{N} \mathrm{~g}_{-}\left(x_{i}\right)+\frac{1}{\theta} \sum_{i=1}^{N} \log \frac{\mu}{\bar{u} \rho}\left(x_{i}\right)\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right) .
\end{aligned}
\]
Applying Proposition 3.5 to the potential \(-\mathrm{g}_{-}+\frac{1}{\theta} \log \frac{\mu}{\rho}\) which is l.s.c. bounded below, and the lower semi-continuity of a \(\Gamma\)-liminf, we deduce that if \(\widehat{\mu_{N}} \in B(\mu, \varepsilon)\) we have
\[
\begin{aligned}
\liminf _{N \rightarrow \infty} & \frac{1}{N^{2}}\left(\frac{1}{2} \sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)+N \sum_{i=1}^{N}\left(-\mathrm{g}_{-}+\frac{1}{\theta} \log \frac{\mu}{\bar{u} \rho}\right)\left(x_{i}\right)\right) \\
\geq & \frac{1}{2} \iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)+\int_{\mathbb{R}^{\mathrm{d}}}\left(-\mathrm{g}_{-}+\frac{1}{\theta} \log \frac{\mu}{\bar{u} \rho}\right) d \mu+o_{\varepsilon}(1)=\mathcal{E}_{\theta}(\mu)+o_{\varepsilon}(1)
\end{aligned}
\]

Therefore,
\[
\begin{aligned}
& \log \mathbb{P}_{N, \beta}\left(\widehat{\mu_{N}} \in B(\mu, \varepsilon)\right) \\
& \quad \leq \log \left(\frac{1}{Z_{N, \beta}} \int_{\widehat{\mu_{N}} \in B(\mu, \varepsilon)} \exp \left(-\theta N\left(\mathcal{E}_{\theta}(\mu)+o_{\varepsilon, N}(1)\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right)\right)+\theta N o_{\varepsilon}(1)
\end{aligned}
\]
Applying Sanov's theorem (Theorem 3.2) for i.i.d. random variables of law \(\mu\) we have on the other hand that
\[
\limsup _{N \rightarrow \infty} \frac{1}{N} \log \left(\int_{\widehat{\mu_{N}} \in B(\mu, \varepsilon)} \mu\left(x_{1}\right) \ldots \mu\left(x_{N}\right)\right) \leq-\inf _{\nu \in \bar{B}(\mu, \varepsilon)} \int \nu \log \frac{\nu}{\mu} \leq 0,
\]
thus we conclude in that regime ( \(\theta\) fixed) that
\[
\log \mathbb{P}_{N, \beta}\left(\widehat{\mu_{N}} \in B(\mu, \varepsilon)\right) \leq-\log Z_{N, \beta}-\theta N \mathcal{E}_{\theta}(\mu)+o(N)+\theta N o_{\varepsilon}(1) .
\]

Let us now turn to the regime \(\theta \rightarrow+\infty\). Using (3.2.8), for any event \(E\), we may write
\[
\begin{aligned}
& \leq \frac{1}{Z_{N, \beta}} \int_{\widehat{\mu_{N}} \in E} \exp \left(-\theta\left(\frac{1}{2 N} \sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)+\sum_{i=1}^{N} V\left(x_{i}\right)+\frac{1}{\theta} \sum_{i=1}^{N} \log \rho_{0}\left(x_{i}\right)\right)\right) d \rho_{0}\left(x_{1}\right) \ldots d \rho_{0}\left(x_{N}\right) \\
& =\frac{\left(\bar{u}_{0}\right)^{N}}{Z_{N, \beta}} \int_{\widehat{\mu_{N}} \in E} \exp \left(-\theta\left(\frac{1}{2 N} \sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)+\sum_{i=1}^{N}\left(1-\frac{\theta_{0}}{\theta}\right) V\left(x_{i}\right)-\frac{\theta_{0}}{\theta} \mathrm{~g}_{-}\left(x_{i}\right)\right)\right) d \rho_{0}\left(x_{1}\right) \ldots d \rho_{0}\left(x_{N}\right) .
\end{aligned}
\]
Applying Proposition 3.5 to the potential \(\left(1-\frac{\theta_{0}}{\theta}\right) V\) (it depends on \(N\) but this is harmless in the proof) we deduce that if \(\widehat{\mu_{N}} \in E\) we have
\[
\begin{aligned}
\liminf _{N \rightarrow \infty} \frac{1}{N^{2}}\left(\frac{1}{2} \sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)\right. & \left.+\left(1-\frac{\theta_{0}}{\theta}\right) \sum_{i=1}^{N} V\left(x_{i}\right)\right) \\
& \geq \inf _{\mu \in \bar{E}} \frac{1}{2} \iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)+\int_{\mathbb{R}^{\mathrm{d}}} V d \mu=\inf _{\mu \in \bar{E}} \mathcal{E}(\mu)
\end{aligned}
\]
Therefore,
\[
\mathbb{P}_{N, \beta}\left(\widehat{\mu_{N}} \in E\right) \leq \frac{\left(\bar{u}_{0}\right)^{N}}{Z_{N, \beta}} \int_{\widehat{\mu_{N}} \in E} \exp \left(-\theta N\left(\inf _{\bar{E}} \mathcal{E}+o_{N}(1)\right)\right) d \rho_{0}\left(x_{1}\right) \ldots d \rho_{0}\left(x_{N}\right)
\]
Applying Sanov's theorem for i.i.d. random variables of law \(\rho_{0}\) we obtain on the other hand that
\[
\log \left(\int_{\widehat{\mu_{N}} \in E} d \rho_{0}\left(x_{1}\right) \ldots d \rho_{0}\left(x_{N}\right)\right) \leq-N \inf _{\mu \in \bar{E}} \int_{\mathbb{R}^{d}} \mu \log \frac{\mu}{\rho_{0}}+o(N) \leq O(N)=o(\theta N)
\]
since \(\theta \rightarrow+\infty\), and we conclude that
\[
\log \mathbb{P}_{N, \beta}\left(\widehat{\mu_{N}} \in E\right) \leq-\log Z_{N, \beta}-\theta N \inf _{\bar{E}} \mathcal{E}+o(\theta N) .
\]

Step 3: exponential tightness. Let us first consider the case \(\theta\) fixed. For any event \(E \subset \mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\), rewriting as above, we have
\[
\begin{aligned}
& \mathbb{P}_{N, \beta}\left(\widehat{\mu_{N}} \in E\right) \\
& =\frac{1}{Z_{N, \beta}} \int_{\widehat{\mu_{N}} \in E} \exp \left(-\theta N^{-1}\left(\frac{1}{2} \sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)+N \sum_{i=1}^{N} V\left(x_{i}\right)\right)-\sum_{i=1}^{N} \log \rho\left(x_{i}\right)\right) d \rho\left(x_{1}\right) \ldots d \rho\left(x_{N}\right) \\
& \quad=\frac{(\bar{u})^{N}}{Z_{N, \beta}} \int_{\widehat{\mu_{N}} \in E} \exp \left(-\theta\left(\frac{1}{2 N} \sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)-\sum_{i=1}^{N} \mathrm{~g}_{-}\left(x_{i}\right)\right)\right) d \rho\left(x_{1}\right) \ldots d \rho\left(x_{N}\right)
\end{aligned}
\]
In view of (2.1.1) we may find that
\[
\frac{1}{2 N} \sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)-\sum_{i=1}^{N} \mathrm{~g}_{-}\left(x_{i}\right) \geq \frac{1}{2 N} \sum_{i=1}^{N} \sum_{j=1}^{N} \mathrm{~g}\left(x_{i}-x_{j}\right)_{-}-\sum_{i=1}^{N} \mathrm{~g}_{-}\left(x_{i}\right) \geq-C N,
\]
so using (3.2.13) to bound \(Z_{N, \beta}\), we have obtained that
\[
\mathbb{P}_{N, \beta}\left(\widehat{\mu_{N}} \in E\right) \leq \exp (C N \theta) \int_{\widehat{\mu_{N}} \in E} d \rho\left(x_{1}\right) \ldots d \rho\left(x_{N}\right)
\]
By Sanov's theorem Theorem 3.2 applied to i.i.d. random variables of law \(\rho\) we may write that
\[
\limsup _{N \rightarrow \infty} \frac{1}{N} \log \int_{\widehat{\mu_{N}} \in E} d \rho\left(x_{1}\right) \ldots d \rho\left(x_{N}\right) \leq-\inf _{\nu \in \bar{E}} \int_{\mathbb{R}^{d}} \nu \log \frac{\nu}{\rho} .
\]
We know that the relative entropy is a good rate function in Sanov's theorem, hence its sublevel sets \(K_{M}=\left\{\nu \in \mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right), \int_{\mathbb{R}^{\mathrm{d}}} \nu \log \frac{\nu}{\rho} \leq M\right\}\) are compact. Applying to \(E=\left(K_{M}\right)^{c}\) we thus have that
\[
\limsup _{N \rightarrow \infty} \frac{1}{N} \log \mathbb{P}_{N, \beta}\left(\widehat{\mu_{N}} \in\left(K_{M}\right)^{c}\right) \leq-M+C
\]
which proves exponential tightness at speed \(N\) (or \(N \theta\) ) in this regime.
In the case \(\theta \rightarrow+\infty\), exponential tightness is in the same way a direct consequence of (3.2.18) since \(\mathcal{E}\) has compact sub-level sets, as seen in Lemma 2.4.

In view of Corollary 3.12, to get an LDP it thus suffices to prove the LDP lower and upper bounds for balls. It also suffices to prove it for balls centered on a dense set, which we take to be the \(\mu\) 's such that \(\mu>0\) is continuous, \(\frac{\mu}{\rho}\) is bounded below independently of \(N\) and \(\int\left|\mathrm{g}_{-}\right| d \mu<\infty\). The LDP upper and lower bound for balls thus follows from Steps 1 and 2.

Step 4. Conclusion. Let us first consider the case where \(\theta\) is fixed. In view of the exponential tightness, we can extend the results of Steps 1 and 2 to arbitrary sets, and not only balls. In particular, applying (3.2.16) to the whole space \(\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\) we obtain
\[
\log Z_{N, \beta} \leq-\theta N \inf \mathcal{E}_{\theta}+o(N)+o(\theta N) .
\]
Comparing with (3.2.13) we have
\[
\log Z_{N, \beta}=-\theta N \mathcal{E}_{\theta}\left(\mu_{\theta}\right)+o(N)+o(\theta N),
\]
which proves (3.2.6). Inserting into (3.2.12) and (3.2.16), we conclude the proof in this regime.
Let us now consider the case where \(\theta \rightarrow+\infty\) as \(N \rightarrow \infty\). Then we note that by definition of \(\mathcal{E}_{\theta}, \mathcal{E}_{\theta}(\mu)=\mathcal{E}(\mu)+o_{N}(1)\). We can then apply (3.2.18) to the whole space \(\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\) and obtain
\[
\log Z_{N, \beta} \leq-\theta N \min \mathcal{E}+o(\theta N) .
\]

Moreover (3.2.14) yields the converse inequality, hence (3.2.5) holds. Inserting again into (3.2.12) and (3.2.16) we conclude the proof in that regime. \(\square\)

\section*{Part 2 \\ Modulated electric energy}

\section*{CHAPTER 4}

\section*{The modulated electric energy}

In this chapter, we introduce and study the next order or "modulated energy" \(\mathrm{F}_{N}\left(X_{N}, \mu\right)\), which naturally appears in the study of Coulomb and Riesz gases, but also in dynamics questions, where it acquired its name "modulated." It will play a crucial role in the remainder of the text. \(\mathrm{F}_{N}\) corresponds to the total Coulomb/Riesz interaction of the system of points at \(X_{N}\) neutralized by the background charge \(N \mu\). It appears as a next-order energy after an exact "splitting" of \(\mathcal{H}_{N}\) that we present at the beginning of Chapter 5, for \(\mu\) equal to the equilibrium or thermal equilibrium measure. In this chapter, we focus on \(\mathrm{F}_{N}\) and study it for its own sake. Thanks to an electric rewriting as an integral of the form \(\int_{\mathbb{R}^{\mathrm{d}}}|\nabla h|^{2}\) (for some electric potential \(h\) ) similar to that of Section 2.2.2, we show the main results that \(\mathrm{F}_{N}\) is bounded below, behaves as an effective Riesz distance between the empirical measure and the reference measure \(\mu\), and controls discrepancies and fluctuations of linear statistics with respect to \(\mu\). Moreover, thanks to the electric rewriting, \(\mathrm{F}_{N}\) can be seen as an extensive quantity which can be localized, as opposed to a sum of pair interactions. The main tools, that we present in this chapter, are a renormalization by truncation of the electric formulation \(\int_{\mathbb{R}^{\mathrm{d}}}|\nabla h|^{2}\), and a monotonicity property with respect to the truncation parameters. The first applications to statistical mechanics will follow in the next chapter and applications to dynamics in Chapter 6.

For \(0<\alpha \leq 1\) we let \(|\varphi|_{C^{\alpha}}\) denote the Hölder semi-norm
\[
|\varphi|_{C^{\alpha}}=\sup _{x, y} \frac{|\varphi(x)-\varphi(y)|}{|x-y|^{\alpha}},
\]
which we will use in all the text.

\subsection*{4.1. Definition and electric representation}
4.1.1. Definition. In the whole chapter, we will consider a reference measure (most often a probability) \(\mu\) and assume that
\[
\iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}}|\mathrm{~g}(x-y)| d|\mu|(x) d|\mu|(y)<+\infty .
\]

