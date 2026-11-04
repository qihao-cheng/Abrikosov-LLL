\title{
LOCAL LAWS AND RIGIDITY FOR COULOMB GASES AT ANY TEMPERATURE
}

\author{
SCOTT ARMSTRONG AND SYLVIA SERFATY
}

\begin{abstract}
We study Coulomb gases in any dimension \(\mathrm{d} \geq 2\) and in a broad temperature regime. We prove local laws on the energy, separation and number of points down to the microscopic scale. These yield the existence of limiting point processes after extraction generalizing the Ginibre point process for arbitrary temperature and dimension. The local laws come together with a quantitative expansion of the free energy with a new explicit error rate in the case of a uniform background density. These estimates have explicit temperature dependence, allowing to treat regimes of very large or very small temperature, and exhibit a new minimal lengthscale for rigidity and screening depending on the temperature. They apply as well to energy minimizers (formally zero temperature). The method is based on a bootstrap on scales and reveals the additivity of the energy modulo surface terms, via the introduction of subadditive and superadditive approximate energies.
\end{abstract}

\section*{Contents}
1. Introduction ..... 1
2. Additional definitions ..... 15
3. Preliminary results ..... 21
4. Comparison of Neumann and Dirichlet problems by screening ..... 29
5. Main bootstrap and first conclusions ..... 40
6. Leveraging on the local laws: free energy estimates ..... 45
7. The Large Deviations Principle: the proof of Theorem 3 ..... 52
8. The case of energy minimizers ..... 56
Appendix A. Estimates on Green functions ..... 59
Appendix B. Auxiliary results on the energies ..... 62
Appendix C. Proof of the screening result ..... 69
References ..... 76

\section*{1. Introduction}
1.1. Statement of the problems. We are interested in the \(N\)-point canonical Gibbs measure for a d-dimensional Coulomb gas \((\mathrm{d} \geq 2)\) at inverse temperature \(\beta\), in a confining potential \(V\), defined by
\[
d \mathbb{P}_{N, \beta}\left(X_{N}\right)=\frac{1}{Z_{N, \beta}} \exp \left(-\beta N^{\frac{2}{\mathrm{~d}}-1} \mathcal{H}_{N}\left(X_{N}\right)\right) d X_{N},
\]

\footnotetext{
Date: November 16, 2021.
2010 Mathematics Subject Classification. 82B05, 60G55, 60F10, 49S05.
Key words and phrases. Coulomb gas, local laws, large deviations principle, point process, Gibbs measure, rigidity.
}
where \(X_{N}=\left(x_{1}, \ldots, x_{N}\right) \in\left(\mathbb{R}^{d}\right)^{N}\) and the Hamiltonian \(\mathcal{H}_{N}\left(X_{N}\right)\), which represents the energy of the system in state \(X_{N}\), is defined by
\[
\mathcal{H}_{N}\left(X_{N}\right):=\frac{1}{2} \sum_{1 \leq i \neq j \leq N} \mathrm{~g}\left(x_{i}-x_{j}\right)+N \sum_{i=1}^{N} V\left(x_{i}\right),
\]
where
\[
\mathrm{g}(x):= \begin{cases}-\log |x| & \text { if } \mathrm{d}=2, \\ |x|^{2-\mathrm{d}} & \text { if } \mathrm{d} \geq 3 .\end{cases}
\]
Thus \(\mathcal{H}_{N}\left(X_{N}\right)\) is the sum of the pairwise repulsive Coulomb interaction between the particles and the total potential energy of the particles due to the confining potential \(V\), the intensity of which is of order \(N\). The normalizing constant \(Z_{N, \beta}\) in the definition (1.1), called the partition function, is given by
\[
Z_{N, \beta}:=\int_{\left(\mathbb{R}^{d}\right)^{N}} \exp \left(-\beta N^{\frac{2}{d}-1} \mathcal{H}_{N}\left(X_{N}\right)\right) d X_{N} .
\]
We have chosen particular units of measuring the inverse temperature by writing \(\beta N^{\frac{2}{\mathrm{~d}}-1}\) instead of \(\beta\). As seen in [LS1], this turns out to be a natural choice due to scaling considerations as our \(\beta\) corresponds to the effective inverse temperature governing the microscopic scale behavior. This choice does not reduce the generality of our results since, as we will see, our estimates are explicit in their dependence on \(\beta\) and \(N\), which allows to let \(\beta\) depend on \(N\).

This Coulomb gas model, also called a "one-component plasma," is a standard ensemble of statistical mechanics which has attracted much attention in the physics literature: see for instance [Ma, AJ, CDR, SM, Ki, MS] and references therein. Its study in the two-dimensional case is more developed, thanks in particular to its connection with Random Matrix Theory (see [Dy, Me, Fo]): when \(\beta=2\) and \(V(x)=|x|^{2}\), the \(\mathbb{P}_{N, \beta}\) in (1.1) is the law of the (complex) eigenvalues of the Ginibre ensemble of \(N \times N\) matrices with normal Gaussian i.i.d. entries [Gin]. Several additional motivations come from quantum mechanics, in particular via the plasma analogy for the fractional quantum Hall effect [Gir, STG, La]. For all of these aspects one may consult to [Fo]. The Coulomb case with \(\mathrm{d}=3\), which can be seen as a toy model for matter, has been studied in [JLM, LiLe, LN]. The theory of higher-dimensional Coulomb systems is much less well-developed.

In such Coulomb systems, if \(\beta\) is not too small and if \(V\) grows fast enough at infinity, then the empirical measure
\[
\widehat{\mu}_{N}:=\frac{1}{N} \sum_{i=1}^{N} \delta_{x_{i}}
\]
converges, as \(N \rightarrow \infty\), to a deterministic equilibrium measure \(\mu_{V}\) with compact support, which can be identified as the unique minimizer among probability measures of the quantity
\[
\mathcal{E}(\mu)=\frac{1}{2} \int_{\mathbb{R}^{d} \times \mathbb{R}^{d}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)+\int_{\mathbb{R}^{d}} V(x) d \mu(x) .
\]
See for instance [Se1, Chap. 2] for the statement of such a result. As the length scale of \(\operatorname{supp} \mu_{V}\) is of order 1 (it is independent of \(N\) ), we will call this the macroscopic scale, while the typical interparticle distance is of order \(N^{-\frac{1}{\mathrm{~d}}}\), we will call this the microscopic scale, or microscale. Intermediate length scales will be called mesoscales.

In this paper, we work with a deterministic correction to the equilibrium measure which we call the thermal equilibrium measure, which is appropriate for all temperatures and defined as the probability density \(\mu_{\theta}\) minimizing
\[
\mathcal{E}_{\theta}(\mu):=\mathcal{E}(\mu)+\frac{1}{\theta} \int_{\mathbb{R}^{d}} \mu \log \mu
\]
where we set
\[
\theta:=\beta N^{\frac{2}{d}} .
\]
Let us point out that here and in all the paper we use alternatively the notation \(\mu\) both for the measure and for its density. By contrast with \(\mu_{V}, \mu_{\theta}\) is positive and regular in the whole of \(\mathbb{R}^{\mathrm{d}}\) with exponentially decaying tails. In fact the quantity \(\theta=\beta N^{\frac{2}{\mathrm{~d}}}\) corresponds to the inverse temperature that governs the macroscopic distribution of the particles. The precise dependence of \(\mu_{\theta}\) on \(\theta\) is studied in [ASe] where it is shown that when \(\theta \rightarrow \infty\), then \(\mu_{\theta}\) converges to \(\mu_{V}\), with quantitative estimates (see below).

The measure \(\mu_{\theta}\) is well-known to be the limiting density of the point distribution in the regime in which \(\theta\) is fixed independently of \(N\) and we send \(N \rightarrow \infty\), that is, for \(\beta \simeq N^{-\frac{2}{d}}\); see for instance [Ki, MS, CLMP, BodG]. In this paper we show that \(\mu_{\theta}\) is also a more precise description of the distribution of points, compared to the standard equilibrium measure, even in the case \(\theta \gg 1\). This allows us to obtain more precise quantitative results valid for the full range of \(\beta\) and \(N\) and, in particular, in the regime of very small \(\beta\).

One of the important goals in the study of Coulomb systems is to show concentration around the (thermal) equilibrium measure and estimates on the so-called linear statistics
\[
\int_{\mathbb{R}^{d}} \varphi\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\right)
\]
for (not necessarily smooth) test functions \(\varphi\) which may be supported in microscopic sized balls. The study of random variables such as (1.8) allows us to quantify the weak convergence of the empirical measure \(\widehat{\mu}_{N}\) to the deterministic thermal equilibrium measure \(\mu_{\theta}\). In particular, we can obtain estimates on the number of points in microscopic balls (local laws). If the fluctuations of (1.8) are much smaller than for a Poisson point cloud, one speaks of rigidity or hyperuniformity (see [To]).

In this paper, we prove explicit controls on these quantities, which then yield the existence of limiting point processes along subsequences of properly rescaled configurations. While we cannot rule out the possibility of several point processes arising as limits of different subsequences, we are able for the first time to show their existence by controlling the number of points in microscopic boxes. This also provides solutions to a number of widely used hierarchies and sum rules on correlation functions, in this important case of Coulomb interactions (see discussion below the statement of Corollary 1.1).

A second goal of this paper is to give an expansion in \(N\) for \(N \gg 1\) of the free energy \(-\frac{1}{\beta} \log Z_{N, \beta}\), which we will complete in the Neumann jellium case here (note that the mere existence of an order \(N\) term, in other words, a thermodynamic limit, has been known since [LN]). This opens the way to obtaining in the companion paper [Se3] an explicit error rate for the free energy expansion in the general case (in which \(\mu_{V}\) or \(\mu_{\theta}\) are not necessarily constant). This result is crucial to obtain, for the first time in [Se3], a Central Limit Theorem for the fluctuations of the type (1.8) in dimensions \(\mathrm{d} \geq 3\) (such a result was obtained in
dimension 2 in [LS2, BBNY2], but the method requires a more precise rate to be applicable in higher dimension). The third motivation is to formulate a local Large Deviations Principle (LDP) with microscopic averages for the limiting point processes, analogous to results of [LS1, Le2].

Such questions have recently attracted attention in two dimensions [BBNY1, BBNY2, Le2, RV, AHM, LS2, CHM], and to a much lesser extent in higher dimension: concentration bounds were given in [RS, CHM, GaZ1], free energy expansions in [LS1], and rigidity was described in [Ch] (in dimension 2) and [GS] (in general dimension) for a "hierarchical" Coulomb gas model (that is, a version of the model with a simplified interaction which essentially makes renormalization arguments easier), with estimates for the number variance in a set and for smooth linear statistics. Of course, much more is known in the well studied related problem of the one-dimensional log gas or \(\beta\)-ensemble, see [Jo, BEY1, BEY2, Shch, BorG1, BorG2, SS3, BLS, BL, LLW]. However, as far as we know none of these works consider the regime of large temperature.

The program we carry out in this paper was already partly accomplished in dimension 2 in [Le2, BBNY1], with local free energy expansions and local laws valid down to mesoscales \(\ell \geq N^{-\alpha}\) with \(\alpha<\frac{1}{2}\), via a bootsrap on the scales. The high-level approach of the proof is the same in particular as the one of [Le2], however by revisiting it thoroughly we bring in the following novelties:
\begin{itemize}
\item[-] We treat arbitrary dimension \(\mathrm{d} \geq 2\).
\item[-] We unveil the importance of the thermal equilibrium measure, even for large \(\theta\) and notice the existence of two effective temperatures, one that governs the macroscopic distribution of the points \((\theta)\) and one that governs their microscopic behavior \((\beta)\).
\item[-] The local laws are for the first time valid down to the microscale, giving for the first time access to the proof of existence of limiting point processes.
\item[-] The local laws are obtained with quantitative bounds in probability (exponential moments), and not just with high probability as in previous works.
\item[-] We obtain estimates with an explicit dependence in \(\beta\), as well as \(N\), allowing to consider very small or very large temperature regimes. These estimates reveal a new \(\beta\)-dependent minimal length scale \(\rho_{\beta}\) down to which the local laws hold. We prove that for \(\mathrm{d}=2,3,4\) this lengthscale is \(\sim N^{-\frac{1}{\mathrm{~d}}} \max \left(1, \beta^{-\frac{1}{2}}\right)\) which we believe to be optimal.
\item[-] We give an explicit rate of convergence for the free energy expansion in the constant background case.
\item[-] We introduce new sub- and superadditive energy quantities. It is by using estimates on their additivity defect, which are obtained by a bootstrap or renormalization-type argument, that we are able to quantify the convergence rate of the free energy and prove our main results.
\item[-] We revisit the "screening procedure" used in previous papers, turning it into a truly probabilistic procedure and tuning it in order to get explicit and optimal quantitative estimates. We optimize the screening lengthscale during the bootstrap procedure, showing it can be made as small as the minimal lengthscale \(\rho_{\beta}\).
\end{itemize}
1.2. Statement of main results. In all the paper we assume that
\[
\int_{\mathbb{R}^{d}} \exp (-\min (1, \theta) V)<\infty,
\]
and that
\[
V+\mathrm{g} \rightarrow+\infty \quad \text { as }|x| \rightarrow \infty,
\]
which ensures the existence of \(\mu_{V}\) and \(\mu_{\theta}\) (see [ASe]).
The local laws are more easily stated at the level of the "blown-up configurations": for any \(\left(x_{1}, \ldots, x_{N}\right)\) we let \(x_{i}^{\prime}=N^{\frac{1}{\mathrm{~d}}} x_{i}\) and we also let \(\mu=\mu_{\theta}^{\prime}\) be the push-forward of \(\mu_{\theta}\) under this rescaling, i.e. the measure with density \(\mu_{\theta}^{\prime}(x)=\mu_{\theta}\left(N^{-\frac{1}{\mathrm{~d}}} x\right)\). The local laws are proven in the "bulk" of \(\mu_{\theta}\). After a suitable "splitting" that removes the constant leading order term (see Section 2.1) we are led to computing local laws with respect to a generic background \(\mu\), hence our choice of notation here.

In dimension \(\mathrm{d} \geq 3\), we will not use any property of \(\mu\) besides the fact that it is bounded above and below in a set \(\Sigma\). In dimension \(\mathrm{d}=2\), we will use the same fact and only three additional ones:
\begin{itemize}
\item[-] \(\mu\) has sufficiently small tails, in the form of the assumption
\[
\mu\left(\Sigma^{c}\right) \leq \frac{C N}{\log N} \text { for some constant } C>0 .
\]
We comment after Theorem 2 on what is known in that respect, in particular the assumption is true if \(\beta\) is not too small;
\item[-] \(\mu\) satisfies
\[
\iint_{\mathbb{R}^{2} \times \mathbb{R}^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y) \geq-C N^{2} \log N,
\]
which holds with \(C=\frac{1}{2}\) as an immediate consequence of the fact that \(\mathcal{E}\left(\mu_{\theta}\right)\) is finite and the rescaling;
\item[-] \(\mu\) satisfies
\[
\int_{U} \log z d \mu(z)<\infty,
\]
which is also true here since since \(\mathcal{E}\left(\mu_{\theta}\right)<\infty\) implies \(\int_{\mathbb{R}^{d}} V d \mu_{\theta}<\infty\) which in view of (1.10) implies it.
\end{itemize}

Throughout the paper, \(C\) denote a constant which only depend on d, upper and lower bounds on \(\mu\) and the constants in (1.11)-(1.12) and may vary in each occurrence.

As we will see, the dependence of our estimates in \(\beta\) for \(\beta\) small is a bit different in dimension 2 than in higher dimensions. This is a manifestation of the fact that the Poisson point process has (or at least is expected to have) infinite Coulomb energy in dimension 2 (see [Le1] for a discussion). Reflecting this, throughout the paper, we will use the notation
\[
\chi(\beta)= \begin{cases}1 & \text { if } d \geq 3 \\ 1+\max (-\log \beta, 0) & \text { if } d=2,\end{cases}
\]
and emphasize that \(\chi(\beta)=1\) unless \(\mathrm{d}=2\) and \(\beta\) is small.
In all our formulas, we will have terms which appear only in dimension d , we denote them with a \(\mathbf{1}_{\mathrm{d}}\). The precise meaning of the next-order energy \(\mathrm{F}^{\square}(x)\) localized in a cube \(\square_{R}(x)\) of center \(x\) and radius \(R\) is alluded to below and defined precisely in Section 2.

Theorem 1 (Local laws). Assume \(\mu\) defined above satisfies \(0<m \leq \mu \leq \Lambda\) in a set \(\Sigma\), and in dimension \(\mathrm{d}=2\) assume also (1.11), (1.12), and (1.13). There exists a constant \(C>0\)
depending only on \(\mathrm{d}, m, \Lambda\) and in dimension 2 the constants of (1.11) and (1.12), such that the following holds. There exists \(\rho_{\beta}\) of the form
\[
\rho_{\beta}=C \max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}, \beta^{\frac{1}{d-2}-1} \mathbf{1}_{d \geq 5}\right)
\]
such that if \(\square_{R}(x)\) is a cube of size \(R \geq \rho_{\beta}\) centered at \(x\), with
\[
\operatorname{dist}\left(\square_{R}(x), \partial \Sigma\right) \geq C \max \left(\left(\frac{N^{\frac{1}{\mathrm{~d}}}}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}} N^{\frac{1}{\mathrm{~d}}}, N^{\frac{1}{\mathrm{~d}+2}}\right),
\]
we have
\begin{itemize}
\item[(1)] (Control of energy)
\[
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \left(\frac{1}{2} \beta \mathrm{~F}^{\square_{R}(x)}\right)\right)\right| \leq C \beta \chi(\beta) R^{\mathrm{d}}
\]
\item[(2)] (Control of fluctuations) Letting \(D\) denote \(\int_{\square_{R}(x)}\left(\sum_{i=1}^{N} \delta_{x_{i}^{\prime}}-d \mu\right)\) we have
\[
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \left(\frac{\beta}{C} R^{2(1-\mathrm{d})} \rho_{\beta}^{\mathrm{d}-1} D^{2}\right)\right)\right| \leq C \beta \chi(\beta) \rho_{\beta}^{\mathrm{d}}
\]
and
\[
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \left(\frac{\beta}{C} \frac{D^{2}}{R^{\mathrm{d}-2}} \min \left(1, \frac{|D|}{R^{\mathrm{d}}}\right)\right)\right)\right| \leq C \beta \chi(\beta) R^{\mathrm{d}} .
\]
\item[(3)] (Control of linear statistics) If \(\varphi\) is a 1-Lipschitz function supported in \(\square_{R}(x)\), then
\[
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \frac{\beta}{C R^{\mathrm{d}}}\left(\int_{\mathbb{R}^{\mathrm{d}}} \varphi\left(\sum_{i=1}^{N} \delta_{x_{i}^{\prime}}-\mu\right)\right)^{2}\right)\right| \leq C \beta \chi(\beta) R^{\mathrm{d}}\|\nabla \varphi\|_{L^{\infty}}^{2} .
\]
\item[(4)] (Minimal distance control) For any point \(x_{i}^{\prime}\) of the blown-up configuration satisfying the relation (1.16), denoting
\[
\mathrm{r}_{i}=\min \left(\min _{j \neq i}\left|x_{i}^{\prime}-x_{j}^{\prime}\right|, \frac{1}{4}\right)
\]
we have
\[
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \left(\frac{\beta}{2} \mathrm{~g}\left(\mathrm{r}_{i}\right)\right)\right)\right| \leq C \beta \chi(\beta) \rho_{\beta}^{\mathrm{d}} .
\]
\end{itemize}
Comments on the assumptions. The equilibrium measure \(\mu_{V}\) is caracterized by the fact that there exists a constant \(c\) such that \(\mathrm{g} * \mu_{V}+V-c\) is zero in the support of \(\mu_{V}\) and nonnegative outside. In [ASe] it is proven that if (1.9) and (1.10) hold, and if in addition
\[
\Delta V \geq \alpha>0 \text { in a neighborhood of } \operatorname{supp} \mu_{V}
\]
and the potential \(\mathrm{g} * \mu_{V}+V-c\) is bounded below by a positive constant uniformly away from the support of \(\mu_{V}\), then for \(x \in \operatorname{supp} \mu_{V}\) we have \(\mu_{V}(x) \geq m>0\). In particular, we can take \(\Sigma\) to be the blown-up of \(\operatorname{supp} \mu_{V}\) and the assumption \(\mu_{\theta}^{\prime} \geq m>0\) holds in \(\Sigma\). We note that if \(V\) is more regular [ASe] also provides an explicit expansion of \(\mu_{\theta}-\mu_{V}\) of the form
\[
\mu_{\theta} \simeq \mu_{V}+\frac{1}{\mathrm{c}_{\mathrm{d}} \theta} \Delta \log \Delta V+\frac{1}{\mathrm{c}_{\mathrm{d}} \theta^{2}} \Delta\left(\frac{\Delta \log \Delta V}{\Delta V}\right)+\ldots \quad \text { in } \quad \operatorname{supp} \mu_{V},
\]
see [ASe] for precise results. It is also proven in [ASe] that under the previous stated assumptions, we will have
\[
\mu_{\theta}^{\prime}\left(\Sigma^{c}\right) \leq \frac{C N}{\sqrt{\theta}}
\]
hence in dimension 2 the extra assumption (1.11) is verified as soon as
\[
\beta \geq \frac{\log ^{2} N}{N} .
\]
In view of (1.23) one may also substitute \(\mu\) by \(\mu_{V}^{\prime}=\mu_{V}\left(N^{-\frac{1}{\mathrm{~d}}} x\right)\) in the local laws above while making only a small error.

If \(\theta\) is fixed then the lower bound \(\mu_{\theta}^{\prime} \geq m>0\) is true on any compact subset of \(\mathbb{R}^{d}\). If \(\theta \ll 1\) then \(\mu_{\theta} \rightarrow 0\) pointwise as the measure \(\mu_{\theta}\) spreads to infinity, and one needs to give a stronger weight to the confining potential to confine the system, effectively making the interaction weaker and the points more independent, thus this is a situation that needs to be studied separately (see for instance [RSY] for a discussion of such a "thermal regime" in a radial situation).

Comments on the results. We note that we can always reduce to \(m=1\) by scaling in space and then obtain the explicit dependence on \(m\) of all the constants by a rescaling of the quantities.

An application of Markov's inequality easily allows to estimate the probability of deviations from these laws. For instance, the probability that the number of points in a cube deviates by more than \(o\left(R^{\mathrm{d}}\right)\) from \(N \int_{\square_{R}} \mu_{\theta}\) is very small, and (1.18) provides a bound on the variance of the number of points in \(\square_{R}\) by \(C \rho_{\beta} R^{2(\mathrm{~d}-1)}\). We note that (1.18) is stronger than even the results of [BBNY1, Le2] in dimension 2. The relation (1.20) can be improved using more involved techniques if \(\varphi\) is assumed to be more regular, this was shown in dimension 2 in [BBNY1, LS2, BBNY2] and this is the object of [Se3] in higher dimension.

A closely related setup to our Coulomb gas is that of the jellium model (see for instance [LLS, LewLi] and references therein) which is defined as follows. We are given \(N=R^{\mathrm{d}}\) points constrained to be in a cube of size \(R\) denoted by \(\square_{R}:=\left(-\frac{1}{2} R, \frac{1}{2} R\right)^{\mathrm{d}}\), neutralized by a uniform background of unit density, which has a law given by the Gibbs measure
\[
d \mathbb{Q}_{N, \beta}\left(X_{N}\right)=\frac{1}{Z_{R, \beta}^{\mathrm{jel}}} \exp \left(-\beta H_{N}^{\mathrm{jel}}\left(X_{N}\right)\right) d X_{N}
\]
where
\[
H^{\mathrm{jel}}\left(X_{N}\right)=\iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{d} \backslash \triangle} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mathbf{1}_{\square_{R}}\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mathbf{1}_{\square_{R}}\right)(y),
\]
the set \(\triangle:=\left\{(x, x): x \in \mathbb{R}^{\mathrm{d}}\right\}\) denotes the diagonal in \(\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}\) and \(\mathbf{1}_{S}\) the indicator of a set \(S\). This perspective is related to the analysis in the present paper: we consider a variant of (1.25) with g replaced by the Neumann Green function of the cube \(\square_{R}\), the partition function of which we denote by \(\mathrm{K}\left(\square_{R}\right)\) (see Theorem 2, below). As a byproduct of our analysis (we just apply the arguments verbatim with \(\mu=\mathbf{1}_{\square_{R}}\) and replacing \(\mathbb{P}_{N, \beta}\) by \(\mathbb{Q}_{N, \beta}\) ), we thereby obtain analogous quantitative local laws and free energy expansions for \(\mathbb{Q}_{N, \beta}\) as we do for \(\mathbb{P}_{N, \beta}\).

The minimal lengthscale and the temperature dependence. One of the main difficulties in handling the possibly large temperature regime is to obtain the factor \(\beta \chi(\beta)\) instead of 1 in the right-hand side of these estimates when \(\beta\) is small. This is made possible by the use of the thermal equilibrium measure instead of the usual equilibrium measure.

The other main difficulty is to get the local laws down to the minimal scale \(\rho_{\beta}\) of (1.15). We believe that the lengthscale \(\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)\) is optimal in all dimension (or optimal up to the logarithmic correction in dimension \(\mathrm{d}=2\) ). The conjectured scenario is that the Coulomb gas ressembles a Poisson process for lengthscales smaller than \(\beta^{-\frac{1}{2}} N^{-\frac{1}{d}}\) and becomes rigid (in the sense that the number of points in cubes become constrained by the size of the cube) only at lengthscales larger than \(\beta^{-\frac{1}{2}} N^{-\frac{1}{\mathrm{~d}}}\) as evidenced by Theorem 1. If \(\mathrm{d} \geq 5\) the additional condition in (1.15) makes the result most likely suboptimal, and is a limitation of the method due to boundary effects.

We are able to see the minimal lengthscale \(\beta^{-\frac{1}{2}}\) (viewed at the blown-up level) arise in our proof because when implementing the bootstrap procedure, we control the (free) energy errors by \(\beta \widetilde{\ell} R^{\mathrm{d}-1}\) while controlling at the same time the volume errors by \(R^{\mathrm{d}-1} / \widetilde{\ell}\) (we believe these errors to be optimal), where \(\widetilde{\ell}\) is the lengthscale that we need to screen the configurations. Optimizing the total error
\[
\beta \widetilde{\ell} R^{\mathrm{d}-1}+\frac{R^{\mathrm{d}-1}}{\widetilde{\ell}}
\]
leads to \(\widetilde{\ell}=\beta^{-\frac{1}{2}}\), and since we always need to keep \(\widetilde{\ell}<R\), the bootstrap terminates exactly for \(R\) and \(\widetilde{\ell}\) of order \(\beta^{-\frac{1}{2}}\). This way we can say that the configurations can effectively be screened with screening lengthscale \(\beta^{-\frac{1}{2}}\) and down to that scale.

Note that the maximal size of a set \(\Sigma\) in which \(\mu=\mu_{\theta}^{\prime}\) is bounded below by a positive constant independent of \(N\) is (of order) \(N^{\frac{1}{\mathrm{~d}}}\), hence the results of the theorem are nonempty if and only if \(\rho_{\beta} \ll N^{\frac{1}{\mathrm{~d}}}\) which is equivalent in dimension \(3 \leq \mathrm{d} \leq 5\) to \(\theta \gg 1\) (we expect the same to be true if \(\mathrm{d} \geq 5\) ). In the case \(\mathrm{d}=2\) the results are nonempty if and only if \(\beta \gg \frac{\log N}{N}\). Note that as soon as \(\theta \geq \theta_{0}>0\), the third item in (1.16) can be absorbed into the first one, up to a constant depending on \(\theta_{0}\).

As mentioned above, the effective temperature at the macroscale is \(\theta\) which gives rise to a natural lengthscale for variations of the macroscopic density \(\mu_{\theta}\) of \(\theta^{-\frac{1}{2}}=\beta^{-\frac{1}{2}} N^{-\frac{1}{\mathrm{~d}}}\). This strikingly coincides with the minimal lengthscale for microscopic ridigity \(\rho_{\beta}\).

It remains to understand more precisely what happens when \(\theta\) is fixed or \(\theta \rightarrow 0\). In the latter regime it would be more appropriate to strengthen the confinement, thus weakening the interaction.

The fact that (1.18) gives a bound on all the moments of the number of points in a compact set centered at \(x\) satisfying (1.16) immediately yields the following statement.

Corollary 1.1 (Limiting point processes). Under the same assumptions as in Theorem 1, for every \(\beta>0\) fixed independently of \(N\) and every point \(x \in \Sigma\) with
\[
\operatorname{dist}(x, \partial \Sigma) \geq C N^{\frac{1}{\mathrm{~d}+2}},
\]
the law of the point configuration \(\left\{x_{1}^{\prime}-x, \ldots, x_{N}^{\prime}-x\right\}\) converges as \(N \rightarrow \infty\), up to extraction of a subsequence, to a limiting point process with simple points and finite correlation functions of all order.

This is the first time that the existence of a limit point process is shown besides the particular determinantal case of \(\beta=2\) in \(\mathrm{d}=2\), for which the limit process is known to be the Ginibre point process, with an explicit correlation kernel. These processes can thus be thought of as \(\beta\)-Ginibre processes, at least in dimension \(\mathrm{d}=2\). We expect that they should satisfy a variational characterization as in Corollary 1.2.

In the 70's there was a large statistical mechanics literature (see [GLM1, GLM2, Ma] and references therein) on sum rules and various relations for correlation functions of interacting particle systems, in particular Kirkwood-Salzbourg, BBGKY, KMS, DLR equations. These can be shown to be equivalent relations in the case of regular interaction kernels but in the case of singular interactions like the Coulomb one, the existence of solutions to these hierarchies was not known. Corollary 1.1 takes a small step toward putting these ideas on firmer ground by showing, up to a subsequence, the existence of limiting point processes.

Our next main result gives a quantitative estimate of \(\log \mathrm{K}\left(\square_{R}\right)\) in the particular variant of the Neumann jellium mentioned after (1.25). Observe that the error term in (1.29), below, is negligible as soon as \(R \gg \rho_{\beta}\). Extending this to varying background measures is one of the main objects of [Se3].

Theorem 2 (Free energy expansion, Neumann jellium case). There exists a function \(f_{\mathrm{d}}\) : \((0, \infty) \rightarrow \mathbb{R}\) and a constant \(C>0\) depending only on d such that
\[
\begin{gathered}
-C \leq f_{\mathrm{d}}(\beta) \leq C \chi(\beta) \\
f_{\mathrm{d}} \text { is locally Lipschitz in }(0, \infty) \text { with }\left|f_{\mathrm{d}}^{\prime}(\beta)\right| \leq \frac{C \chi(\beta)}{\beta},
\end{gathered}
\]
and such that if \(R^{\mathrm{d}}\) is an integer we have
\[
\frac{\log \mathrm{K}\left(\square_{R}\right)}{\beta R^{\mathrm{d}}}=-f_{\mathrm{d}}(\beta)+O\left(\chi(\beta) \frac{\rho_{\beta}}{R}+\frac{\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{1-\frac{1}{\mathrm{~d}}}}{R} \log ^{\frac{1}{\mathrm{~d}}} \frac{R}{\rho_{\beta}}\right)
\]
where \(\rho_{\beta}\) is as in Theorem 1 and the \(O\) depends only on d .
The function \(f_{\mathrm{d}}\) which depends only on \(\beta\) (and d ) already implicitly appears in [LS1] (combine relations (1.16) and (1.18) in [LS1]) where it is given a variational interpretation :
\[
f_{\mathrm{d}}(\beta)=\min _{P}\left(\frac{1}{2} \widetilde{\mathbb{W}}(P)+\frac{1}{\beta} \operatorname{ent}\left[P \mid \boldsymbol{\Pi}^{1}\right]\right)
\]
where the minimum is taken over stationary point processes \(P\) of intensity 1, \(\widetilde{\mathbb{W}}(P)\) is the average with respect to \(P\) of the "Coulomb renormalized energy" (per unit volume) for an infinite point configuration with uniform background 1 (see for instance [RS, Se1], it is the \(\widetilde{\mathbb{W}}(\cdot, 1)\) of [LS1]), and ent \(\left[P \mid \boldsymbol{\Pi}^{1}\right]\) is the specific relative entropy (see [FV]) of the point process \(P\) with respect to the Poisson point process of intensity 1. Dimension \(\mathrm{d}=2\) is particular since it is the only one where \(f_{\mathrm{d}}\) is not expected to be bounded as \(\beta \rightarrow 0\), in fact we expect the bound we have in \(|\log \beta|\) to be optimal and to reflect the fact that the Poisson point process should have infinite Coulomb energy \(\widetilde{\mathbb{W}}\) in dimension 2, in contrast with dimension \(\mathrm{d} \geq 3\) where its energy is always finite as shown in [Le1]. Note that the formula (1.30) implies that \(f_{\mathrm{d}}\) is a convex function of \(\frac{1}{\beta}\).

The error term in \(1 / R\) in (1.29) corresponds exactly to a surface term. Such an error agrees with the predictions on the next order term that are found in the physics literature in
dimension \(\mathrm{d}=2\) [Sha, CFRW], which are made for a gas with quadratic confinement hence constant equilibrium measure, and which find a next order term in \(\sqrt{N}\) for \(N\) points ( \(\sqrt{N}\) corresponds to \(R\) in dimension 2).

Once these results are proven, we briefly explain how one can deduce a "local" large deviations principle, generalizing the macroscopic scale LDP of [LS1] and the two-dimension mesoscale LDP of [Le2] to arbitrary dimension and down to the smallest (microscopic) scale. More precisely, given \(x_{0}\) in \(\operatorname{supp} \mu_{V}\), for a configuration \(X_{N}\), defining its blown up version to be \(X_{N}^{\prime}=N^{\frac{1}{\mathrm{~d}}} X_{N}\) we define the "local empirical field" averaged in a cube of microscopic scale size \(R\) around \(x_{0} \in \operatorname{supp} \mu_{V}\) by
\[
i_{N}^{x_{0}, R}\left(X_{N}\right):=\int_{\square_{R}\left(N^{1 / \mathrm{d}} x_{0}\right)} \delta_{\left.T_{x} X_{N}^{\prime}\right|_{\square_{R}\left(N^{1 / \mathrm{d}} x_{0}\right)}} d x
\]
where \(T_{x}\) is the translation by \(x\) and \(\left.\right|_{\square_{R}\left(N^{1 / \mathrm{d}} x_{0}\right)}\) denotes the restriction of the configuration to \(\square_{R}\left(N^{1 / \mathrm{d}} x_{0}\right)\). In other words we look at a spatial average of the (deterministic) point process formed by the configuration. We denote by \(\mathfrak{P}_{N, \beta}^{x_{0}, R}\) the push-forward of \(\mathbb{P}_{N, \beta}\) by \(i_{N}^{x_{0}, R}\). Finally we introduce the rate function of [LS1] which is defined over the set of stationary point processes of intensity \(m\) (equipped with the topology of weak convergence) by
\[
\mathcal{F}_{\beta}^{m}(P):=\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]
\]
where \(\widetilde{\mathbb{W}}^{m}\) is the renormalized energy, precisely defined in this context in [LS1] (and originating in [SS1, SS2, RS]) \({ }^{1}, \Pi^{m}\) is the (law of the) Poisson process of intensity \(m\) over \(\mathbb{R}^{d}\), and ent is the specific relative entropy. We also have
\[
\min \mathcal{F}_{\beta}^{m}=\beta m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)-\left(\frac{\beta}{4} m \log m\right) \mathbf{1}_{\mathrm{d}=2}+m \log m
\]
where \(f_{\mathrm{d}}\) is as in the previous theorem, this is the scaled version of (1.30), and as already seen in [LS1], if \(\mathrm{d} \geq 3\) an effective temperature \(\beta m^{1-\frac{2}{\mathrm{~d}}}\) depending on the density of points appears here (as well as every time the density dependence is kept explicit).

We recall that in minimizing (1.32) there is a competition (depending on \(\beta\) ) between the energy term \(\widetilde{\mathbb{W}}^{m}\) which prefers ordered configurations (energy-minimizing configurations are expected to be crystalline in low enough dimensions) and the relative entropy term which favors disorder and configurations that are more Poissonnian. The choice of temperature scaling that we made in (1.1) is precisely the one for which these two competing effects are of comparable strength for fixed \(\beta\).

Theorem 3 (Local large deviations principle). Assume that, on its support, the equilibrium measure \(\mu_{V}\) is bounded below and belongs to \(C^{0, \kappa}\) for some \(\kappa>0\). Assume that \(N^{\frac{1}{\mathrm{~d}}} \gg R \gg \rho_{\beta}\) as \(N \rightarrow \infty\) and \(x_{0} \in \operatorname{supp} \mu_{V}\) satisfies, for some \(C>0\) depending only on d and \(\mu_{V}\),
\[
\begin{aligned}
& \operatorname{dist}\left(x_{0}, \partial \operatorname{supp} \mu_{V}\right) \\
& \quad \geq C \max \left(\left(\frac{N^{\frac{1}{\mathrm{~d}}}}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}}, N^{\frac{1}{\mathrm{~d}+2}-\frac{1}{\mathrm{~d}}}\right)+\frac{C}{\sqrt{\theta}} .
\end{aligned}
\]
Then we have the following:

\footnotetext{
\({ }^{1}\) it corresponds to the notation \(\widetilde{\mathbb{W}}(\cdot, m)\) in [LS1].
}
\begin{itemize}
\item[-] If \(\beta\) is independent of \(N\), the sequence \(\left\{\mathfrak{P}_{N, \beta}^{x_{0}, R}\right\}_{N}\) satisfies a LDP at speed \(R^{\mathrm{d}}\) with rate function \(\mathcal{F}_{\beta}^{\mu_{V}\left(x_{0}\right)}-\min \mathcal{F}_{\beta}^{\mu_{V}\left(x_{0}\right)}\).
\item[-] If \(\beta \rightarrow 0\) as \(N \rightarrow \infty\), then \(\left\{\mathfrak{P}_{N, \beta}^{x_{0}, R}\right\}_{N}\) satisfies a LDP at speed \(R^{\mathrm{d}}\) with rate function \(\operatorname{ent}\left[P \mid \Pi^{m}\right]\).
\item[-] If \(\beta \rightarrow \infty\) as \(N \rightarrow \infty\), then \(\left\{\mathfrak{P}_{N, \beta}^{x_{0}, R}\right\}_{N}\) satisfies a LDP at speed \(\beta R^{\mathrm{d}}\) with rate function \(\frac{1}{2}\left(\widetilde{\mathbb{W}}^{\mu_{V}}\left(x_{0}\right)-\min \widetilde{\mathbb{W}}^{\mu_{V}\left(x_{0}\right)}\right)\).
\end{itemize}

By Theorem 3, we recover for microscopic averages what was proven in [LS1] for limits of macroscopic averages and in [Le2] for mesoscopic averages in dimension 2, and extend it to general \(\beta\). We note that the regime with \(R \simeq N^{\frac{1}{\mathrm{~d}}}\) was treated in [LS1] for fixed \(\beta\) and can be extended without difficulty to the present setting of general \(\beta\). It is for simplicity that we present results only for mesoscopic and microscopic averages (i.e., by taking that assumption that \(N^{\frac{1}{\mathrm{~d}}} \gg R \gg \rho_{\beta}\) ).

Corollary 1.2. Under the assumptions of Theorem 3, we have the following:
\begin{itemize}
\item[-] If \(\beta\) is independent of \(N\), the point processes defined as subsequential limits of the push forward of \(\mathbb{P}_{N, \beta}\) by the map \(i_{N}^{x_{0}, R}\) of (1.31) must, after rescaling by \(\mu_{V}\left(x_{0}\right)^{\frac{1}{\mathrm{~d}}}\) and for almost every \(x_{0}\), achieve the minimum in (1.30) among stationary point processes of intensity 1.
\item[-] If \(\beta\) → 0, they must be equal to the Poisson point process of intensity 1.
\item[-] If \(\beta \rightarrow \infty\), they must minimize \(\widetilde{\mathbb{W}}^{1}\) among stationary point processes of intensity 1.
\end{itemize}

Note that the point processes considered here are not exactly the same as those of Corollary 1.1 since they are obtained by first averaging over cubes. Their stationarity is a simple consequence of that averaging (see [LS1] for a proof). Unfortunately we do not know whether a minimizer for (1.30) is unique (uniqueness has however been very recently proven for the 1-dimensional log gas analogue in [EHL]), it may very well not be, in particular if a phase transition happens at inverse temperature \(\beta\). If it were, then this would provide the existence of a unique possible limit point process along the whole sequence \(N \rightarrow \infty\).

Our results apply as well to minimizers of \(\mathcal{H}_{N}\) (formally the case \(\beta=\infty\) ), they then improve on the results obtained in two dimensions in [AOC] and [RNS], and their generalization to higher dimension in [PRN]. It shows (as for the related problem in [ACO]) that the rate of convergence of the next-order energy is in \(\frac{1}{R}\), and gives equidistribution of points and energy down to the microscales, see Theorem 4 in Section 8 for a precise statement.
1.3. Method of proof. As in [BBNY1, Le2] and as first introduced in this context in [RNS], the method relies on a renormalization procedure, namely a bootstrap on the length scales which couples the free energy expansion and the local law information: local laws at large (macroscopic scales) are used as a first input, and allow to get a first expansion of the free energy, which in turn yields local laws at a smaller scale, and then a better rate in the free energy expansion, etc, until one reaches the minimal scale \(\rho_{\beta}\).

The starting point of our approach is, as in the previous papers [SS2, RS, PS, LS1], the "electric" reformulation of the energy \(\mathcal{H}_{N}\), i.e. its rewriting in terms of the (suitably renormalized) Dirichlet energy of the Coulomb (or electric) potential generated by the points and the background \(\mu_{\theta}\), which really leverages on the Coulomb nature of the interaction and the fact that the Coulomb kernel is, up to a multiplicative factor, the fundamental solution to
a local differential operator, the Laplacian. More precisely, we will see that after removing some fixed leading order term from \(\mathcal{H}_{N}\), we reduce to
\[
d \mathbb{P}_{N, \beta}\left(X_{N}\right)=\frac{1}{N^{N} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right)} \exp \left(-\beta \mathrm{F}\left(X_{N}\right)\right) d \mu^{\otimes N}\left(X_{N}\right)
\]
where \(\mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right)\) is the normalization constant and F is a "next-order energy" of the form
\[
\mathrm{F}\left(X_{N}\right)=\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}|\nabla u|^{2}
\]
where
\[
u=\mathrm{g} *\left(\sum_{i=1}^{N} \delta_{x_{i}^{\prime}}-\mu_{\theta}^{\prime}\right)
\]
is the solution of
\[
-\Delta u=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}^{\prime}}-\mu_{\theta}^{\prime}\right),
\]
where \(\mathrm{c}_{\mathrm{d}}\) is such that \(-\Delta \mathrm{g}=\mathrm{c}_{\mathrm{d}} \delta_{0}\). Here \(x_{i}^{\prime}=N^{\frac{1}{\mathrm{~d}}} x_{i}\) and \(\mu=\mu_{\theta}^{\prime}(\cdot)=\mu_{\theta}\left(N^{\frac{1}{\mathrm{~d}}} \cdot\right)\) represent the blown-up system, and in (1.35) the integral needs to be understood in a "renormalized" sense, see Section 2 for more precise definitions. The quantity \(\mathrm{F}^{\square_{R}}\) encountered in Theorem 2 is then the analogue of \(\int_{\square_{R}}|\nabla u|^{2}\) here.

Our improvement of the scaling of the error in the free energy expansion is based on the idea of quantifying the additivity of the energy over subregions of the main domain. In the Coulomb gas setting, the additivity of the energy-once expressed in terms of the Coulomb potential-was already observed and used crucially in [SS1, SS2, LS1]. It was proven via a screening procedure inspired by the work of [ACO] on a related problem and introduced in the Coulomb context in [SS1], then improved in [RS, PS], which yielded non explicit error terms. In fact, this is the reason why the results of [Le2] were limited to two dimensions.

In this paper, we combine the screening procedure with the idea of using two different convergent quantities to quantify the additivity error in the free energy: the first quantity denoted \(\mathrm{F}\left(X_{N}, \square_{R}\right)\) is the equivalent of (1.35) with (1.36) solved over the cube with zero Neumann boundary condition, while the second one denoted \(\mathrm{G}\left(X_{N}, \square_{R}\right)\), which is smaller, is the equivalent of (1.35) where (1.36) is solved over the cube \(\square_{R}\) with zero Dirichlet boundary condition. The true energy is naturally bounded below by G and above by F, and we will obtain quantitative bounds on it indirectly, by estimating the difference between G and F. These quantities are the analogues of those used in [ACO] for the study of energy minimizers of a related problem. This idea of using two quantities which converge monotonically (after dividing by the volume) to the same limit was already present in [ACO] and is related to a classical technique for estimating eigenvalues of the Laplacian under various boundary conditions that goes by the name Dirichlet-Neumann bracketing. A similar idea also arose in a different context in the works [ASm, AKM1] on quantitative stochastic homogenization, and the central idea in these works of quantifying the additivity of the energy by a bootstrap (or renormalization) argument inspired the strategy of the present paper (see [AKM2] and references therein for more on these developments). The main difference here from previous works is that we must apply such ideas in a probabilistic setting, in the context of a Gibbs measure, rather than a deterministic variational problem.

This requires us to revisit and significantly revise the previous screening construction of [SS1, RS, PS]. We simplify it, optimize it and turn it into a probabilistic procedure by sampling the screening points from a given Gibbs measure instead of constructing them by hand. This allows to reduce the energy and volume errors to surface terms as explained in (1.26), which is crucial when treating the regime of small \(\beta\). In particular compared to [LS1] we dispense with the use of several parameters which needed to be sent to 0 with no explicit rates for the convergences. This is made possible by a new truncation approach borrowed from [LSZ, LS2] and improved here. The precisely quantified screening error allows to estimate the additivity error of the free energies associated to (a variant of G) and F. As in [ACO, ASm], in view of their monotonicity one then naturally obtains a rate of convergence to the limit.

Let us now give a more precise glimpse into the bootstrap argument used to prove the central estimate, which is (1.17). We denote \(\mathrm{K}(U)\) or \(\mathrm{K}^{\beta}(U)\) the partition function associated to the energy F in the set \(U \subseteq \mathbb{R}^{\mathrm{d}}\). We start by proving a first bound of the form
\[
|\log \mathrm{K}(U)| \leq C \beta \chi(\beta)|U|
\]
(modulo some additional error terms in dimension \(\mathrm{d} \geq 5\) ). The upper bound holds thanks to the general lower bound \(\mathrm{F}\left(X_{N}\right) \geq-C N\) where \(N\) is the number of points, equal to \(\mu(U)\) (see Lemma 3.7). The lower bound holds thanks to a Jensen argument inspired by [GaZ2] (see Proposition 3.8). Combining the lower bound for \(\beta\) and the upper bound for \(\beta / 2\) we obtain that the local law (1.17) holds at the largest scale \(N^{\frac{1}{\mathrm{~d}}}\). The result for smaller scales is then proved by a bootstrap: assuming it is true down to scale \(2 R\), we try to prove that it is true down to scale \(R\), as long as \(R \geq \rho_{\beta}\). Let us consider a hyperrectangle \(\Omega \subseteq \Sigma\) of sidelengths comparable to \(R\), such that \(\mu(\Omega)\) is an integer, and let us denote \(\mathrm{n}=\mu(\Omega)\).

For any configuration \(X_{N}\) of points in \(\mathbb{R}^{\mathrm{d}}\), let us denote by \(n\) the number of points it has in \(\Omega\). To control the left hand side of (1.17), we start by using (1.34) to write that
\[
\begin{aligned}
& \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \left(\frac{1}{2} \beta \mathrm{~F}^{\Omega}\left(X_{N}\right)\right)\right) \\
& \quad \leq \frac{\int_{\left(\mathbb{R}^{d}\right)^{N}} \exp \left(-\frac{1}{2} \beta \mathrm{~F}^{\Omega}\left(X_{N}\right)\right) \exp \left(-\beta \mathrm{F}^{\Omega^{c}}\left(X_{N}\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right)}{\int_{\left(\mathbb{R}^{d}\right)^{N}} \exp \left(-\beta \mathrm{F}\left(X_{N}\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right)} .
\end{aligned}
\]
We wish to bound from above the numerator and bound from below the denominator. To bound the numerator from above we use the comparison between Neumann-based and Dirichlet-based energies which easily yields
\[
\mathrm{F}^{\Omega}\left(X_{N}\right) \geq \mathrm{G}^{\Omega}\left(\left.X_{N}\right|_{\Omega}\right) \geq \mathrm{G}\left(\left.X_{N}\right|_{\Omega}, \Omega\right) \quad \mathrm{F}^{\Omega^{c}}\left(X_{N}\right) \geq \mathrm{G}^{\Omega^{c}}\left(\left.X_{N}\right|_{\Omega^{c}}\right) \geq \mathrm{G}\left(\left.X_{N}\right|_{\Omega^{c}}, \Omega^{c}\right)
\]
hence separating the integral according to the value of \(n\), we find
\[
\begin{aligned}
\int_{\left(\mathbb{R}^{d}\right)^{N}} & \exp \left(-\frac{1}{2} \beta \mathrm{G}^{\Omega}\left(X_{N}\right)\right) \exp \left(-\beta \mathrm{G}^{\Omega^{c}}\left(X_{N}\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right) \\
\leq & \sum_{n=0}^{N}\binom{N}{n} \int_{\Omega^{n}} \exp \left(-\frac{1}{2} \beta \mathrm{G}\left(X_{n}, \Omega\right)\right) d \mu^{\otimes n}\left(X_{n}\right) \\
& \times \int_{\left(\Omega^{c}\right)^{N-n}} \exp \left(-\beta \mathrm{G}\left(X_{N-n}, \Omega^{c}\right)\right) d \mu^{\otimes(N-n)}\left(X_{N-n}\right)
\end{aligned}
\]
On the other hand for the denominator we may use the subadditivity of F, which translates into a superadditivity of the associated partition function, to write that
\[
\begin{aligned}
& \int_{\left(\mathbb{R}^{d}\right)^{N}} \exp \left(-\beta \mathrm{F}\left(X_{N}\right)\right) d \mu\left(x_{1}\right) \ldots \mu\left(x_{N}\right) \\
& \geq\binom{ N}{\mathrm{n}} \int_{\Omega^{\mathrm{n}}} \exp \left(-\beta \mathrm{F}\left(X_{\mathrm{n}}, \Omega\right)\right) d \mu^{\otimes \mathrm{n}}\left(X_{\mathrm{n}}\right) \int_{\left(\Omega^{c}\right)^{N-\mathrm{n}}} \exp \left(-\beta \mathrm{F}\left(X_{N-\mathrm{n}}, \Omega^{c}\right)\right) d \mu^{\otimes(N-\mathrm{n})}\left(X_{N-\mathrm{n}}\right) .
\end{aligned}
\]
We can expect the sum above to concentrate near \(n \simeq \mathrm{n}\), because other terms correspond to a large discrepancy in the number of points in \(\Omega\), which we can show leads to a large energy in \(\Omega\). Reducing to such terms, in order to bound the left-hand side of (1.38) the next step is to bound from above the Dirichlet energy associated to G in terms of that associated to F. That is, we show that we may replace G with F in the right-hand side of (1.39), up to a suitably small error. Then there only remains \(\mathrm{K}^{\beta / 2}(\Omega) / \mathrm{K}^{\beta}(\Omega)\) in the right-hand side of (1.38), for which we have the desired bound (in \(C \beta \chi(\beta) R^{\mathrm{d}}\) ) thanks to (1.37). The core of the work is thus to prove that
\[
\int_{\Omega^{n}} \exp \left(-\beta \mathrm{G}\left(X_{n}, \Omega\right)\right) d \mu^{\otimes n}\left(X_{n}\right) \leq \int_{\Omega^{\mathrm{n}}} \exp \left(-\beta \mathrm{F}\left(X_{\mathrm{n}}, \Omega\right)\right) d \mu^{\otimes \mathrm{n}}\left(X_{\mathrm{n}}\right)
\]
and the same in \(\Omega^{c}\), up to a small error. This is accomplished thanks to the configuration-by-configuration screening procedure, which replaces each configuration \(X_{n}\) of \(n\) points by a configuration \(X_{\mathrm{n}}\) of the correct number of points n that coincides with \(X_{n}\) except on a thin boundary layer. The energy and volume errors associated to the procedure it are kept as the small surface errors mentioned in (1.26) by using the fact that the local laws hold at the slightly larger scale \(2 R\) which provides good energy controls.

The local law (1.17) also allows to show the additivity of the free energy itself, up to the surface error terms in \(\beta R^{\mathrm{d}-1}\) (roughly) for a cube of size \(R\). As in [ACO, AKM1], this is the best that one can hope with such a method. This implies the existence of the order \(N\) term in the free energy expansion as in [LiLe, LN], except now with an explicit convergence rate. In that sense, what we prove is a quantitative thermodynamic limit. Note that an expansion up to order \(N\) of the free energy with the variational interpretation (1.30) for the order \(N\) coefficient and an error \(o(N)\), was already obtained in all dimensions in [LS1], it came as a corollary of the LDP. In the two-dimensional case, an error term of \(N^{1-\varepsilon}\) for some small (explicit) \(\varepsilon>0\) was obtained in [BBNY2] by a Yukawa approximation argument.

In [PS, LS1], we treated Riesz interactions and one-dimensional logarithmic interactions as well as Coulomb interactions (with the important motivation of log gases). This introduced
some (not only notational) complications because Riesz kernels are kernels of nonlocal operators and a dimension extension is needed. This is why we leave the generalization to Riesz and one-dimensional log gases to future work.
1.4. Outline of the paper. The paper is organized as follows. In Section 2 we introduce the precise definitions of the sub and superadditive energies, the appropriate renormalizations (whose specifics are new), and of the corresponding partition functions. In Section 3 we give some preliminary results, including the sub and superadditivity of the energies, a priori bounds on the energies and partition functions. Estimates showing how the energies control the fluctuations of the configurations and adapted from previous work are gathered in Appendix B. In Section 4 we give the main newly optimized result of the screening procedure, that allows to bound from above the additivity error. The proof of the screening itself is postponed to Appendix C. Section 5 is the core of the proof that accomplishes the bootstrap procedure: starting from the a priori bounds on the largest scale, it shows how the screening allows to obtain energy controls on smaller and smaller scales. In Section 6 we investigate the consequences of the bootstrap procedure and deduce from the local laws the proof of the almost additivity of the free energy hence the free energy expansion with a rate, in the uniform background case. In Section 7 we describe the proof of the LDP result of Theorem 3. Finally in Section 8 we adapt our results to the case of energy minimizers to obtain Theorem 4.

Acknowledgements. We thank Thomas Leblé for helpful discussions and comments. The first author was supported by NSF grant DMS-1700329 and a grant of the NYU-PSL Global Alliance. The second author was supported by NSF grant DMS-1700278 and by a Simons Investigator grant.

\section*{2. Additional definitions}
2.1. Splitting formula and rescaling. We adapt here the splitting formula, introduced in [SS1, RS]. It is an exact formula that allows to separate the leading order term in the energy from the next order term, already giving the leading order coefficient in the free energy expansion. Here we provide a new formula by expanding the energy around the thermal equilibrium measure \(N \mu_{\theta}\), yielding more exact results and allowing to prove the local laws even when the temperature gets large.

We recall that \(\theta=\beta N^{\frac{2}{\mathrm{~d}}}\) and that the thermal equilibrium measure \(\mu_{\theta}\) minimizing (1.6) satisfies
\[
\mathrm{g} * \mu_{\theta}+V+\frac{1}{\theta} \log \mu_{\theta}=C \quad \text { in } \mathbb{R}^{\mathrm{d}}
\]
where \(C\) is a constant. We then define
\[
\zeta_{\theta}:=-\frac{1}{\theta} \log \mu_{\theta} .
\]

Lemma 2.1 (Splitting formula with the thermal equilibrium measure). For any configuration \(X_{N} \in\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\), we have
\[
\begin{aligned}
\mathcal{H}_{N}\left(X_{N}\right)=N^{2} \mathcal{E}_{\theta}\left(\mu_{\theta}\right) & +N \sum_{i=1}^{N} \zeta_{\theta}\left(x_{i}\right) \\
& +\frac{1}{2} \iint_{\triangle^{c}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\right)(y)
\end{aligned}
\]
where \(\mathcal{E}\) is as in (1.5), \(\zeta_{\theta}\) as in (2.2) and △ denotes the diagonal in \(\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}\).
Proof. It suffices to rewrite \(\mathcal{H}_{N}\left(X_{N}\right)\) as
\[
\mathcal{H}_{N}\left(X_{N}\right)=\iint_{\triangle^{c}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}\right)(y)+N \int_{\mathbb{R}^{d}} V(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}\right)(x),
\]
expand the integral after writing \(\sum_{i=1}^{N} \delta_{x_{i}}=N \mu_{\theta}+\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\right)\) and use (2.1). \(\square\)

Let us point out that as mentioned in the introduction, from this formula we see \(-\frac{1}{\theta} \log \mu_{\theta}\) appearing as an effective confining potential (in place of \(\zeta\) in the previous splitting formula of [SS3, RS]). We next rescale the coordinates by setting \(X_{N}^{\prime}\) to be the configuration \(\left(N^{\frac{1}{\mathrm{~d}}} x_{1}, \ldots, N^{\frac{1}{\mathrm{~d}}} x_{N}\right)\). The blown-up thermal equilibrium measure is \(\mu_{\theta}^{\prime}(x)=\mu_{\theta}\left(x N^{-\frac{1}{\mathrm{~d}}}\right)\), it is a measure of mass \(N\) which slowly varies. We also define the rescaling of \(\zeta_{\theta}\) to be \(\zeta_{\theta}^{\prime}(x)=N^{\frac{2}{\mathrm{~d}}} \zeta_{\theta}\left(x N^{-\frac{1}{\mathrm{~d}}}\right)\). By definition (2.2) we thus have
\[
\zeta_{\theta}^{\prime}(x)=-\frac{1}{\beta} \log \mu_{\theta}^{\prime}(x) .
\]
We also have the following scaling relation
\[
\begin{aligned}
& \iint_{\triangle^{c}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\right)(y) \\
& =N^{1-\frac{2}{\mathrm{~d}}} \iint_{\triangle^{c}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}^{\prime}}-\mu_{\theta}^{\prime}\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}^{\prime}}-\mu_{\theta}^{\prime}\right)(y)-\left(\frac{N}{2} \log N\right) \mathbf{1}_{\mathrm{d}=2} .
\end{aligned}
\]

We may now define for any point configuration \(X_{N}\) and density \(\mu\), the next-order energy to be
\[
\mathrm{F}\left(X_{N}, \mu\right):=\frac{1}{2} \iint_{\triangle^{c}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(y),
\]
and the next-order partition function to be
\[
\mathrm{K}(\mu):=N^{-N} \int_{\left(\mathbb{R}^{d}\right)^{N}} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mu\right)\right) d \mu^{\otimes N}\left(X_{N}\right)
\]

Inserting (2.3), (2.4) and (2.5) into (1.4), and using the change of variables \(X_{N}^{\prime}=N^{\frac{1}{d}} X_{N}\) and (1.6), we directly find
\[
Z_{N, \beta}=\exp \left(-\beta N^{1+\frac{2}{\mathrm{~d}}} \mathcal{E}_{\theta}\left(\mu_{\theta}\right)+\left(\frac{\beta}{4} N \log N\right) \mathbf{1}_{\mathrm{d}=2}\right) \mathrm{K}\left(\mu_{\theta}^{\prime}\right) .
\]

Note that a main difference with using the previous splitting formula is that here no effective confining potential term remains, and the reduced partition functions are defined with integrations against \(\mu^{\otimes N}\) instead of the Lebesgue measure, which makes handling the entropy terms much more convenient.

From now on we will thus be interested in expanding the logarithm of partition functions of the type (2.7) for generic densities \(\mu\) such that \(\int_{\mathbb{R}^{\mathrm{d}}} d \mu=N\).
2.2. Electric formulation and truncations. We now focus on reexpressing \(\mathrm{F}\left(X_{N}, \mu\right)\) in "electric form", i.e via the electric (or Coulomb) potential generated by the points. This is the crucial ingredient that exploits the Coulomb nature of the interaction and makes the energy additive. We rely here on a rewriting via truncations as in [RS, PS] but using as in [LSZ, LS2] the nearest neighbor distance as a specific truncation distance so that no error term is created. This technical improvement is crucial and in particular allows to dispense with the "regularization procedure" of [LS1].

We consider the potential \(h\) created by the configuration \(X_{N}\) and the background \(\mu\), defined by
\[
h(x):=\int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(y) .
\]
Since g is (up to the constant \(\mathrm{c}_{\mathrm{d}}\) ), the fundamental solution to Laplace's equation in dimension d, we have
\[
-\Delta h=c_{d}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) .
\]

We note that \(h\) tends to 0 at infinity because \(\int \mu=N\) and the "system" formed by the positive charges at \(x_{i}\) and the negative background charge \(N \mu\) is neutral. We would like to formally rewrite \(\mathrm{F}\left(X_{N}, \mu\right)\) defined in (2.6) as \(\int|\nabla h|^{2}\), however this is not correct due to the singularities of \(h\) at the points \(x_{i}\) which make the integral diverge. This is why we use a truncation procedure which allows to give a renormalized meaning to this integral.

For any number \(\eta>0\), we denote
\[
\mathbf{f}_{\eta}(x):=(\mathrm{g}(x)-\mathrm{g}(\eta))_{+},
\]
where \((\cdot)_{+}\)denotes the positive part of a number, and point out that \(\mathbf{f}_{\eta}\) is supported in \(B(0, \eta)\). This is a truncation of the Coulomb kernel. We also denote by \(\delta_{x}^{(\eta)}\) the uniform measure of mass 1 supported on \(\partial B(x, \eta)\), which is a smearing of the Dirac mass at \(x\) on the sphere of radius \(\eta\). We notice that
\[
\mathbf{f}_{\eta}=\mathrm{g} *\left(\delta_{0}-\delta_{0}^{(\eta)}\right)
\]
so that
\[
-\Delta \mathbf{f}_{\eta}=\mathrm{c}_{\mathrm{d}}\left(\delta_{0}-\delta_{0}^{(\eta)}\right) .
\]

For any \(\vec{\eta}=\left(\eta_{1}, \ldots, \eta_{N}\right) \in \mathbb{R}^{N}\), and any function \(h\) satisfying a relation of the form
\[
-\Delta h=c_{d}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)
\]
we then define the truncated potential
\[
h_{\vec{\eta}}=h-\sum_{i=1}^{N} \mathbf{f}_{\eta_{i}}\left(x-x_{i}\right) .
\]
We note that in view of (2.13) the function \(h_{\vec{\eta}}\) then satisfies
\[
-\Delta h_{\vec{\eta}}=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\eta_{i}\right)}-\mu\right) .
\]

We then define a particular choice of truncation parameters: if \(X_{N}=\left(x_{1}, \ldots, x_{N}\right)\) is a \(N\)-tuple of points in \(\mathbb{R}^{\mathrm{d}}\) we denote for all \(i=1, \ldots, N\),
\[
\mathrm{r}_{i}:=\frac{1}{4} \min \left(\min _{j \neq i}\left|x_{i}-x_{j}\right|, 1\right)
\]
which we will think of as the nearest-neighbor distance for \(x_{i}\). The following is proven in [LS2, Prop. 2.3] and [Se2, Prop 3.3] (here we just need to rescale it).

Lemma 2.2. Let \(X_{N}\) be in \(\left(\mathbb{R}^{\mathbf{d}}\right)^{N}\). If \(\left(\eta_{1}, \ldots, \eta_{N}\right)\) is such that \(0<\eta_{i} \leq \mathrm{r}_{i}\) for each \(i=\) \(1, \ldots, N\), we have
\[
\mathrm{F}\left(X_{N}, \mu\right)=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla h_{\vec{\eta}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\eta_{i}\right)\right)-\sum_{i=1}^{N} \int_{\mathbb{R}^{\mathrm{d}}} \mathbf{f}_{\eta_{i}}\left(x-x_{i}\right) d \mu(x),
\]
where \(h\) is as in (2.9).
This shows in particular that the expression in the right-hand side is independent of the truncation parameter, as soon as it is small enough. Choosing \(\eta_{i}=\mathrm{r}_{i}\) thus yields an exact (electric) representation for F. In Appendix B we provide monotonicity results which show that taking truncation parameters \(\eta_{i}\) larger than \(\mathrm{r}_{i}\) can only decrease the value of the right-hand side of (2.18).
2.3. Dirichlet and Neumann local problems. We now introduce new local versions of these problems, that will serve to define the sub and super additive energy approximations. Let us consider \(U\) a subset of \(\mathbb{R}^{\mathrm{d}}\) with piecewise \(C^{1}\) boundary, bounded or unbounded. Most often, \(U\) will be \(\mathbb{R}^{\mathrm{d}}\) or a hyperrectangle or the complement of a hyperrectangle. Although \(N\) originally denoted the number of points in \(\mathbb{R}^{\mathrm{d}}\) and defined the blown-up scale at which we are working, when ambiguous we will also use the notation \(N\) to denote the total number of points a system has in a generic set \(U\), which may not be the whole space.

The main quantity we will use is one obtained by solving a relation of the type (2.14) with a zero Neumann boundary condition. We need to introduce a new modified version of the minimal distance to make the energy subadditive: we let
\[
\widehat{\mathrm{r}}_{i}:=\frac{1}{4} \min \left(\min _{x_{j} \in U, j \neq i}\left|x_{i}-x_{j}\right|, \operatorname{dist}\left(x_{i}, \partial U\right), 1\right) .
\]
In order to have an energy which is always bounded from below, we need to add some energy to points that approach the boundary. To that effect we define
\[
\mathrm{h}\left(x_{i}\right):=\left(\mathrm{g}\left(\frac{1}{4} \operatorname{dist}\left(x_{i}, \partial U\right)\right)-\mathrm{g}\left(\frac{1}{4}\right)\right)_{+} .
\]

If \(\mu(U)=N\), an integer, for a configuration \(X_{N}\) of points in \(U\), we now define
\[
\mathrm{F}\left(X_{N}, \mu, U\right):=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{U}\left|\nabla u_{\widehat{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\widehat{\mathrm{r}}_{i}\right)\right)-\sum_{i=1}^{N} \int_{U} \mathrm{f}_{\widehat{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x)+\sum_{i=1}^{N} \mathrm{~h}\left(x_{i}\right)
\]
where \(u\) solves
\[
\begin{cases}-\Delta u=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) & \text { in } U \\ \frac{\partial u}{\partial \nu}=0 & \text { on } \partial U .\end{cases}
\]
Note that under the condition \(\mu(U)=N\) the solution of (2.22) exists and is unique up to addition of a constant. Unless ambiguous, we will denote \(\mathrm{F}\left(X_{N}, U\right)\) instead of \(\mathrm{F}\left(X_{N}, \mu, U\right)\). We note that from (2.18), \(\mathrm{F}\left(\cdot, \mathbb{R}^{\mathrm{d}}\right)\) coincides with F defined in (2.6).

We will use a localized version of this energy: if \(u\) solves (2.22) and \(\Omega\) is a strict (closed) subset of \(U\), we define
\[
\widetilde{\mathrm{r}}_{i}:=\frac{1}{4} \begin{cases}\min \left(\min _{x_{j} \in \Omega, j \neq i}\left|x_{i}-x_{j}\right|, \operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right), 1\right) & \text { if } \operatorname{dist}\left(x_{i}, \partial \Omega \backslash \partial U\right) \geq \frac{1}{2}, \\ \min \left(1, \operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right)\right) & \text { otherwise }\end{cases}
\]
and
\[
\begin{aligned}
& \mathrm{F}^{\Omega}\left(X_{N}, U\right) \\
& \quad:=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)\right)-\sum_{i, x_{i} \in \Omega} \int_{U} \mathrm{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right) d \mu(x)+\sum_{i, x_{i} \in \Omega} \mathrm{~h}\left(x_{i}\right)
\end{aligned}
\]
We will also use the following variant of \(\widetilde{\mathrm{r}}_{i}\) which only differs near \(\partial \Omega \backslash \partial U\) :
\[
\widetilde{\widetilde{r}}_{i}:=\frac{1}{4} \begin{cases}\min \left(\min _{x_{j} \in \Omega, j \neq i}\left|x_{i}-x_{j}\right|, \operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right), 1\right) & \text { if } \operatorname{dist}\left(x_{i}, \partial \Omega \backslash \partial U\right) \geq 1, \\ \min \left(1, \operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right)\right) & \text { otherwise. }\end{cases}
\]
Let us point out that when \(\Omega=U\) then \(\widetilde{\mathrm{r}}_{i}=\widetilde{\widetilde{\mathrm{r}}}_{i}=\widehat{\mathrm{r}}_{i}\).
Our second quantity is obtained by minimizing the energy with respect to all possible functions \(u\) compatible with the points in the sense of satisfying (2.14), it naturally leads to a Dirichlet problem and to a superadditive energy. For a configuration \(X_{N}\) of points in \(U\), imitating (2.18) we define the energy relative to the set \(U\) as
\[
\mathrm{G}\left(X_{N}, \mu, U\right):=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{U}\left|\nabla v_{\breve{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)\right)-\sum_{i=1}^{N} \int_{U} \mathrm{f}_{\widetilde{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x)
\]
where \(\widetilde{\mathrm{r}}\) is as in (2.23) with \(\varnothing\) in place of \(U\) and \(U\) in place of \(\Omega\), and
\[
\begin{cases}-\Delta v=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) & \text { in } U \\ v_{\breve{r}}=0 & \text { on } \partial U .\end{cases}
\]

We will often omit (unless ambiguous) the dependence in \(\mu\) in the notation and simply write \(\mathrm{G}\left(X_{N}, U\right)\). Using standard variational arguments, we may check that we have
\[
\begin{aligned}
\mathrm{G}\left(X_{N}, U\right)=\min \left\{\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{U}\left|\nabla u_{\breve{r}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)\right)\right. & -\sum_{i=1}^{N} \int_{U} \mathrm{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right) d \mu(x): \\
& \left.-\Delta u=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) \text { in } U\right\} .
\end{aligned}
\]
We will not use G very much but rather a variant (mixed version of the energy), for \(\Omega\) a subset of \(U\) that may touch \(\partial U\). For \(X_{N}\) a configuration of \(N\) points in \(\Omega \cap U\), imitating the definition of G we set
\[
\mathrm{H}_{U}\left(X_{N}, \Omega\right):=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega \cap U}\left|\nabla w_{\breve{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)\right)-\sum_{i=1}^{N} \int_{\Omega \cap U} \mathbf{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right) d \mu(x),
\]
where \(\widetilde{\mathrm{r}}\) is as in (2.23) and
\[
\begin{cases}-\Delta w=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) & \text { in } \Omega \cap U \\ \frac{\partial w}{\partial \nu}=0 & \text { on } \partial U \cap \Omega \\ w_{\breve{\Upsilon}}=0 & \text { on } \partial(\Omega \cap U) \backslash \partial U .\end{cases}
\]
We can check that
\[
\begin{aligned}
=\min & \left\{\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega \cap U}\left|\nabla w_{\breve{r}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)\right)-\sum_{i=1}^{N} \int_{\Omega \cap U} \mathrm{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right) d \mu(x):\right. \\
& \left.-\Delta w=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) \text { in } U \cap \Omega, \quad \frac{\partial w}{\partial \nu}=0 \text { on } \partial U \cap \Omega\right\}
\end{aligned}
\]
We then define a localized version: if \(\omega\) is a subset of \(\Omega\),
\[
\mathrm{H}_{U}^{\omega}\left(X_{N}, \Omega\right):=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\omega \cap U}\left|\nabla w_{\breve{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \omega} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)\right)-\sum_{i, x_{i} \in \omega} \int_{\Omega \cap U} \mathrm{f}_{\widetilde{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x),
\]
where \(\widetilde{\mathrm{r}}_{i}\) is now relative to \(\partial \omega\). We note that if \(U=\mathbb{R}^{\mathrm{d}}\) or if \(\Omega\) is a strict subset of \(U, \mathrm{H}_{U}\) coincides with G.
2.4. Partition functions. We next define a partition function relative to \(U\). If \(\mu(U)=N\), then we define
\[
\mathrm{K}(U, \mu):=N^{-N} \int_{U^{N}} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mu, U\right)\right) d \mu^{\otimes N}\left(X_{N}\right) .
\]
We also define the associated Gibbs measure by
\[
\mathbf{Q}(U, \mu):=\frac{1}{N^{N} \mathrm{~K}(U, \mu)} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mu, U\right)\right) d \mu^{\otimes N}\left(X_{N}\right) .
\]

We may also consider in the same way (although we will not give details)
\[
\mathrm{P}_{N}(U, \mu):=\frac{1}{N^{N} \mathrm{~L}_{N}(U, \mu)} \exp \left(-\beta \mathrm{G}\left(X_{N}, \mu, U\right)\right) d \mu^{\otimes N}\left(X_{N}\right) .
\]

We will assume without loss of generality that the points in \(X_{N}\) never intersect the boundary of the considered cubes, which is legitimate since this would correspond to a zero-measure set in the integrals defining K. As above, we will simply denote (unless ambiguous) these quantities by \(\mathrm{K}(U)\) and \(\mathrm{Q}(U)\). We note that \(\mathrm{K}\left(\mathbb{R}^{d}, \mu\right)\) coincides with \(\mathrm{K}(\mu)\) defined in (2.7), and that in view of the splitting formula (2.3) and (2.8), \(\mathrm{Q}\left(\mathbb{R}^{\mathrm{d}}\right)\) coincides with the original Gibbs measure \(\mathbb{P}_{N, \beta}\) defined in (1.1).

\section*{3. Preliminary results}
3.1. Partitioning into hyperrectangles with quantized mass. We will use throughout the paper the following definition.

Definition 3.1. For any \(R\) we let \(\mathcal{Q}_{R}\) be the set of hyperrectangles \(Q\) whose sidelengths belong to \([R, 2 R]\) and which are such that \(\mu(Q)\) is an integer.

Lemma 3.2. Assume \(\mu \geq m>0\) in a set \(U\). There exists a constant \(R_{0}>0\) depending only on d and \(m\) such that given any \(R>R_{0}\) there exists a collection \(\mathcal{K}_{R}\) of closed hyperrectangles with disjoint interiors belonging to \(\mathcal{Q}_{R}\), and such that
\[
\{x \in U: d(x, \partial U) \leq R\} \subseteq U \backslash \bigcup_{K \in \mathcal{K}_{R}} K \subseteq\{x \in U: d(x, \partial U) \leq 2 R\} .
\]
Moreover, if \(U\) is a hyperrectangle, we can require that \(\bigcup_{K \in \mathcal{K}_{R}} K=U\).
Proof. The proof can easily be adapted from [SS2, Lemma 7.5]. \(\square\)
3.2. Sub and superadditivity. Here, we show that F is subadditive, as desired (one can also easily check that G is superadditive). We will use various results on the monotonicity of the energy with respect to the truncation parameter, which are stated and proven in Appendix B. In the rest of the paper, when talking about "disjoint union of two sets", we mean the union of the closures of two sets whose interiors are disjoint.

Lemma 3.3. For any configuration \(X_{N}\) defined in \(U\) with \(N=\mu(U)\), if \(\Omega\) is a subset of \(U\) and \(\omega\) a subset of \(\Omega\), we have
\[
\mathrm{F}^{\Omega}\left(X_{N}, U\right) \geq \mathrm{H}_{U}\left(\left.X_{N}\right|_{\Omega}, \Omega\right) \quad \mathrm{H}_{U}^{\omega}\left(X_{N}, \Omega\right) \geq \mathrm{H}_{U}^{\omega}\left(\left.X_{N}\right|_{\omega}, \omega\right) .
\]
and if \(\omega\) is the disjoint union of \(\omega_{1}\) and \(\omega_{2}\),
\[
\mathrm{H}_{U}^{\omega}\left(X_{N}, \Omega\right) \geq \mathrm{H}_{U}^{\omega_{1}}\left(X_{N}, \Omega\right)+\mathrm{H}_{U}^{\omega_{2}}\left(X_{N}, \Omega\right) .
\]

